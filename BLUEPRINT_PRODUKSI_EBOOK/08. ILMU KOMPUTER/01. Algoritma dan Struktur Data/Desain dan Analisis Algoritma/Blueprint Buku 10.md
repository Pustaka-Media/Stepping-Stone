<h1>Backtracking: N-Queens dan Sudoku</h1>
<h2>Daftar Bab Buku 10</h2>
<p><strong>Batas Cakupan:</strong> Paradigma pencarian kombinatorial Backtracking (pohon ruang keadaan, choose-explore-unchoose, pembangkitan subset/permutasi/kombinasi, pruning kelayakan dan simetri, N-Queens bitmask, Sum of Subsets, formulasi CSP beserta Forward Checking, AC-3, MRV/LCV, Sudoku Exact Cover dan Dancing Links/Algorithm X, pencarian jalur grid 2D, m-Coloring dan Hamiltonian Cycle, puzzle/cryptarithmetic, Game Trees Minimax/Alpha-Beta, Branch-and-Bound LC-Search/TSP/15-Puzzle, Meet-in-the-Middle dan IDA*, serta transisi ke algoritma graf). TIDAK membahas bukti Teorema Master (Buku 06), Divide and Conquer umum (Buku 07), tabel rekurensi Dynamic Programming penuh (Buku 08), optimasi rakus tanpa undo (Buku 09), atau algoritma graf BFS/DFS, Shortest Path, MST, SCC, dan Max-Flow secara utuh di Buku 11.</p>
<details>
<summary><h2>Bab 1: Fondasi Paradigma Backtracking & Pohon Ruang Keadaan</h2></summary>
<p><strong>Catatan:</strong> Membangun kerangka mental Backtracking sebagai penelusuran Depth-First Search pada pohon ruang keadaan dengan langkah choose-explore-unchoose dan pemangkasan dini.</p>
<details>
<summary><h3>A. Anatomi Backtracking: Choose, Explore, Unchoose & Pohon Ruang Keadaan</h3></summary>
<p><strong>Catatan:</strong> Memperkenalkan rekursi tiga langkah dan pemetaan masalah optimasi serta keputusan ke pohon ruang keadaan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu memetakan pencarian kombinatorial ke pohon ruang keadaan dan menulis kerangka rekursif choose-explore-unchoose.</p>
<h4>Poin bahasan</h4><ul><li>Backtracking membangun solusi parsial x_1, ..., x_k secara bertahap sambil memeriksa kelayakan sebelum melangkah lebih dalam.</li><li>Pohon ruang keadaan (State Space Tree) memodelkan tiap keputusan di kedalaman k sebagai simpul dan pilihan kandidat sebagai cabang.</li><li>Langkah unchoose wajib mengembalikan kondisi variabel bersama ke keadaan sebelum cabang dicoba.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Backtracking adalah penelusuran sistematis berbasis DFS pada pohon ruang keadaan T = (V, E), di mana setiap simpul u menyimpan vektor solusi parsial x[1..k] yang memenuhi predikat pembatas B_k(x[1..k]).</p>
<h4>Rumus &amp; prosedur</h4><p>backtrack(k): jika k == n catat solusi; untuk tiap c in kandidat(k): jika layak(x, c): x[k] = c (choose); backtrack(k + 1) (explore); hapus x[k] (unchoose).</p>
<h4>Contoh &amp; latihan</h4><p>Cari pasangan (x_1, x_2) dari {1, 2, 3} dengan x_1 + x_2 = 4 dan x_1 &lt; x_2. Kedalaman 1 pilih x_1 = 1 -> kedalaman 2 coba x_2 = 2 (jumlah 3, gagal), x_2 = 3 (jumlah 4, solusi (1,3)!). Unchoose x_1 = 1, coba x_1 = 2 -> x_2 = 3 (jumlah 5, pangkas). Unchoose x_1 = 2, coba x_1 = 3 -> tidak ada x_2 &gt; 3 (pangkas). Latihan: Gambar pohon ruang keadaan untuk x_1 + x_2 + x_3 = 6 pada {1, 2, 3}.</p>
<h4>Batas Cakupan</h4><p>Fokus pada kerangka dasar pohon ruang keadaan; pemangkasan lanjutan dan bitmask dibahas di Bab 3 dan Bab 4.</p>
<h4>Keterkaitan</h4><p>Menyambung jembatan Greedy menuju Backtracking di Buku 09 Bab 18.E, lalu membedakan representasi tupel di 1.B. Sumber: Horowitz dkk., Fundamentals of Computer Algorithms Ed. 2 (2008) §7.1; Skiena, Algorithm Design Manual Ed. 3 (2020) §9.1.</p>
<h4>Kesalahan umum</h4><p>Lupa membatalkan perubahan struktur data global (unchoose), sehingga cabang berikutnya membaca sisa keadaan cabang gagal.</p>
</details>
<details>
<summary><h3>B. Representasi Tupel Tetap (Fixed-Tuple) vs Tupel Variabel (Variable-Tuple)</h3></summary>
<p><strong>Catatan:</strong> Membandingkan dua pengodean solusi (x_1, ..., x_n) pada pohon ruang keadaan berdasarkan panjang vektor solusi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu memilih formulasi tupel tetap atau variabel sesuai sifat himpunan solusi.</p>
<h4>Poin bahasan</h4><ul><li>Tupel tetap (Fixed-Tuple) memakai panjang vektor n yang konstan, umumnya x_i in {0, 1} untuk keputusan inklusi-eksklusi.</li><li>Tupel variabel (Variable-Tuple) hanya menyimpan indeks elemen terpilih sehingga panjang solusi berbeda-beda antar daun.</li><li>Formulasi tupel variabel sering menghasilkan pohon lebih dangkal saat ukuran solusi optimal jauh lebih kecil dari n.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Pada masalah berukuran n, formulasi tupel tetap mencari vektor biner x in {0,1}^n, sedangkan tupel variabel mencari himpunan indeks terurut (i_1, ..., i_m) dengan 1 ≤ i_1 &lt; ... &lt; i_m ≤ n dan m bervariasi.</p>
<h4>Rumus &amp; prosedur</h4><p>Tupel tetap menghasilkan pohon biner penuh berukuran 2^n daun; tupel variabel menghasilkan pohon berakar dengan jumlah simpul internal ∑_{j=0}^{m} C(n, j).</p>
<h4>Contoh &amp; latihan</h4><p>Untuk himpunan S = {10, 20, 30} dan target jumlah 30: tupel tetap mencoba x = (1, 1, 0) [ambil 10+20=30] dan (0, 0, 1) [ambil 30] dengan kedalaman tetap 3; tupel variabel langsung bercabang dari akar ke indeks 1 (10 -> 10+20=30!), indeks 2 (20 -> 20+30=50 pangkas), dan indeks 3 (30!). Latihan: Bandingkan jumlah simpul yang dikunjungi kedua formulasi pada S = {2, 4, 6, 8}, target 8.</p>
<h4>Batas Cakupan</h4><p>Fokus pada bentuk pohon ruang keadaan; optimasi Sum of Subsets dibahas di Bab 5.A.</p>
<h4>Keterkaitan</h4><p>Melanjutkan anatomi 1.A sebelum menganalisis kompleksitas eksponensial pohon di 1.C. Sumber: Horowitz dkk., Fundamentals of Computer Algorithms Ed. 2 (2008) §7.1 & §7.3; Laaksonen, Competitive Programmer's Handbook (2018) §5.1.</p>
<h4>Kesalahan umum</h4><p>Mengabaikan batas bawah start_idx pada indeks iterasi tupel variabel, sehingga kombinasi yang sama dibangkitkan berulang.</p>
</details>
<details>
<summary><h3>C. Kompleksitas Waktu & Memori Pohon Pencarian Eksponensial</h3></summary>
<p><strong>Catatan:</strong> Menaksir batas atas simpul yang dikunjungi Backtracking dari faktor percabangan dan kedalaman maksimum.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu menaksir kompleksitas waktu O(b^d) atau O(n!) serta ruang O(d) pada Backtracking.</p>
<h4>Poin bahasan</h4><ul><li>Kompleksitas waktu sebanding dengan jumlah total simpul pohon yang dikunjungi dikalikan biaya kerja per simpul.</li><li>Kompleksitas ruang hanya sebanding dengan kedalaman maksimum d (tumpukan rekursi dan salinan state aktif), jauh lebih hemat dari BFS.</li><li>Penyalinan array solusi berukuran n di tiap daun menambah faktor O(n) pada biaya total pencatatan.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Jika pohon ruang keadaan memiliki kedalaman d dan faktor percabangan maksimum b, batas atas jumlah simpul adalah ∑_{i=0}^{d} b^i = (b^{d+1} - 1)/(b - 1) = O(b^d) (untuk b &gt; 1).</p>
<h4>Rumus &amp; prosedur</h4><p>Waktu: T(n) = O(jumlah_simpul_terkunjungi × biaya_simpul); misal subset O(n · 2^n), permutasi O(n · n!). Ruang bantu: S(n) = O(d) tanpa menghitung penyimpanan semua solusi.</p>
<h4>Contoh &amp; latihan</h4><p>Pada pembangkitan semua permutasi n = 8, jumlah daun adalah 8! = 40.320 dan total simpul pohon adalah ∑_{k=0}^{8} 8!/k! = 109.601 simpul. Memori tumpukan rekursi hanya menyimpan 8 frame aktif (sekitar &lt; 1 KB), sedangkan menyalin hasil ke daftar keluaran butuh 8 × 40.320 = 322.560 elemen. Latihan: Hitung jumlah total simpul pohon biner penuh untuk pembangkitan subset n = 10.</p>
<h4>Batas Cakupan</h4><p>Fokus pada kasus terburuk tanpa pemangkasan; faktor percabangan efektif b* dibahas di Bab 3.E.</p>
<h4>Keterkaitan</h4><p>Mengukur biaya formal model 1.B sebelum membandingkan implementasi rekursi dan iterasi di 1.D. Sumber: Erickson, Algorithms (2019) §2.1; Cormen dkk., Intro. Algorithms Ed. 4 (2022) Bab 34.</p>
<h4>Kesalahan umum</h4><p>Menganggap ruang Backtracking O(2^n) karena jumlah solusi, padahal ruang kerja aktif sepanjang satu jalur akar-ke-daun hanya O(d).</p>
</details>
<details>
<summary><h3>D. Rekursi vs Iterasi Eksplisit dengan Tumpukan (Explicit Stack)</h3></summary>
<p><strong>Catatan:</strong> Membandingkan rekursi standar dengan simulasi tumpukan iteratif untuk kedalaman tinggi atau kontrol jeda.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu mengubah Backtracking rekursif menjadi loop iteratif berbasis tumpukan eksplisit untuk menghindari batas stack sistem.</p>
<h4>Poin bahasan</h4><ul><li>Rekursi memanfaatkan call stack OS secara otomatis sehingga kode choose-explore-unchoose ringkas dan minim bug.</li><li>Iterasi eksplisit menyimpan pasangan (kedalaman, indeks_kandidat, aksi_undo) di heap sehingga bebas dari Stack Overflow.</li><li>Tumpukan eksplisit memudahkan mekanisme pause-resume atau pembatasan waktu (time-sliced search) pada solver industri.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Transformasi rekursi-ke-iterasi memetakan setiap stack frame fungsi backtrack(k) ke objek frame F = (k, next_choice, state_delta) di dalam struktur LIFO di memori heap.</p>
<h4>Rumus &amp; prosedur</h4><p>Loop iteratif: selama stack tidak kosong: intip puncak (k, idx); jika idx == len(kandidat): undo(k-1) dan pop(); selain itu majukan idx, jika layak: apply(c) dan push(k+1, 0).</p>
<h4>Contoh &amp; latihan</h4><p>Untuk membangkitkan subset {1, 2} secara iteratif: push (k=0, step=0). Step 0 (eksklusi 1) -> push (k=1, step=0) -> step 0 catat [], step 1 pilih 2 -> push (k=2) catat [2] lalu pop dan undo 2 -> pop k=1 -> step 1 pada k=0 pilih 1 -> menghasilkan [1] dan [1, 2]. Total tepat 4 subset. Latihan: Telusuri isi stack eksplisit untuk permutasi [A, B] dengan kedalaman 2.</p>
<h4>Batas Cakupan</h4><p>Fokus pada konversi rekursi ke iterasi LIFO; pencegahan stack overflow lanjutan dibahas di Bab 15.E.</p>
<h4>Keterkaitan</h4><p>Menindaklanjuti analisis memori tumpukan 1.C sebelum membandingkan Backtracking terhadap Greedy dan DP di 1.E. Sumber: Horowitz dkk., Fundamentals of Computer Algorithms Ed. 2 (2008) §7.1; Sedgewick & Wayne, Algorithms Ed. 4 (2011) §1.3.</p>
<h4>Kesalahan umum</h4><p>Menumpuk kandidat ke stack tanpa menandai titik unchoose, sehingga aksi undo tidak dijalankan saat mundur.</p>
</details>
<details>
<summary><h3>E. Perbandingan Backtracking (Undo) dengan Greedy (Buku 09) dan DP (Buku 08)</h3></summary>
<p><strong>Catatan:</strong> Membedakan keputusan permanen Greedy, memoization submasalah DP, dan eksplorasi-undo Backtracking.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu menentukan kapan persoalan memerlukan Backtracking, bukan Greedy atau Dynamic Programming.</p>
<h4>Poin bahasan</h4><ul><li>Greedy (Buku 09) memilih satu cabang terbaik secara lokal tanpa pernah mundur, berjalan cepat namun gagal jika sifat pilihan rakus tidak berlaku.</li><li>Dynamic Programming (Buku 08) mensyaratkan submasalah tumpang tindih dengan ruang keadaan cukup kecil agar bisa ditabelkan.</li><li>Backtracking (Buku 10) dipakai saat seluruh solusi layak harus ditemukan atau tidak ada substruktur optimal yang bebas dari riwayat jalur.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Keputusan paradigma: pilih Greedy bila pilihan lokal aman terbukti; pilih DP bila jumlah keadaan berbeda polynomial/terbatas; pilih Backtracking bila solusi bergantung pada kombinasi unik konstrain atau seluruh konfigurasi diminta.</p>
<h4>Rumus &amp; prosedur</h4><p>Urutan efisiensi tipikal: Greedy O(n log n) &lt; DP O(|State| · transisi) &lt; Backtracking O(b^d ter-pruning). Backtracking bisa ditingkatkan menjadi Branch-and-Bound memakai batas Greedy.</p>
<h4>Contoh &amp; latihan</h4><p>Pada masalah koin {1, 3, 4} target 6: Greedy memberi 4+1+1 = 3 koin (salah!), DP memberi 3+3 = 2 koin dalam O(6·3) = 18 langkah, sedangkan Backtracking mampu mencetak seluruh kombinasi jumlah 6 yaitu [4,1,1], [3,3], [3,1,1,1], dan [1,1,1,1,1,1] jika daftar konfigurasi diminta. Latihan: Mengapa masalah N-Queens berukuran n=8 tidak cocok diselesaikan dengan Greedy murni?</p>
<h4>Batas Cakupan</h4><p>Fokus pada perbandingan paradigma; pohon keputusan terpadu dirangkum di Bab 18.C.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 1 dan merujuk Buku 08 serta Buku 09, sebelum masuk pembangkitan kombinatorial dasar di Bab 2.A. Sumber: Skiena, Algorithm Design Manual Ed. 3 (2020) §9.1; Cormen dkk., Intro. Algorithms Ed. 4 (2022) Bab 14–15.</p>
<h4>Kesalahan umum</h4><p>Memakai Backtracking eksponensial untuk nilai minimum/maksimum pada masalah ber-substruktur optimal, seperti 0/1 Knapsack kecil yang seharusnya diselesaikan dengan DP.</p>
</details>
</details>
<details>
<summary><h2>Bab 2: Pembangkitan Kombinatorial Dasar (Subsets, Permutations, Combinations)</h2></summary>
<p><strong>Catatan:</strong> Menguasai blok bangunan utama Backtracking untuk membangkitkan seluruh subset, kombinasi k-dari-n, serta permutasi dengan atau tanpa elemen duplikat.</p>
<details>
<summary><h3>A. Pembangkitan Semua Himpunan Bagian (Subsets): Pohon Biner Inklusi-Eksklusi</h3></summary>
<p><strong>Catatan:</strong> Membangkitkan 2^n himpunan bagian melalui keputusan biner (ambil atau lewati) maupun pola start-index.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu menulis dua varian pembangkitan power set dan memahami urutan keluaran pohon inklusi-eksklusi.</p>
<h4>Poin bahasan</h4><ul><li>Varian inklusi-eksklusi bercabang dua di tiap indeks i: sertakan A[i] atau lewati A[i], dan mencatat hasil di daun i == n.</li><li>Varian start-index mencatat solusi parsial di setiap simpul yang dikunjungi dan hanya melompat ke indeks j ≥ start.</li><li>Kedua varian membangkitkan tepat 2^n himpunan bagian berbeda ketika seluruh elemen masukan unik.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Untuk himpunan S beranggotakan n elemen berbeda, power set P(S) memuat seluruh 2^n himpunan bagiannya termasuk himpunan kosong ∅.</p>
<h4>Rumus &amp; prosedur</h4><p>Inklusi-eksklusi: T(n) = 2T(n-1) + O(1) = O(2^n) panggilan rekursif, plus O(n · 2^n) waktu salin semua subset; ruang bantu O(n).</p>
<h4>Contoh &amp; latihan</h4><p>Input S = [1, 2, 3]. Dengan start-index: root catat []. Pilih 1 -> [1] -> pilih 2 -> [1,2] -> pilih 3 -> [1,2,3]; backtrack ke [1], pilih 3 -> [1,3]; backtrack ke [], pilih 2 -> [2] -> pilih 3 -> [2,3]; backtrack ke [], pilih 3 -> [3]. Total 8 subset unik! Latihan: Telusuri urutan keluaran varian inklusi-eksklusi jika cabang 'ambil' dipanggil lebih dulu daripada 'lewati'.</p>
<h4>Batas Cakupan</h4><p>Fokus pada masukan tanpa duplikat; elemen kembar dibahas di 2.B dan 2.D.</p>
<h4>Keterkaitan</h4><p>Menerapkan pola tupel tetap dan variabel dari 1.B sebelum membatasi ukuran subset menjadi k di 2.B. Sumber: Skiena, Algorithm Design Manual Ed. 3 (2020) §9.2.1; Laaksonen, Competitive Programmer's Handbook (2018) §5.1.</p>
<h4>Kesalahan umum</h4><p>Menambahkan referensi list sementara (path) ke hasil tanpa menyalin isinya dengan path.copy(), sehingga semua hasil akhir berubah menjadi kosong.</p>
</details>
<details>
<summary><h3>B. Pembangkitan Kombinasi k-dari-n dan Masalah Duplikat Input</h3></summary>
<p><strong>Catatan:</strong> Membangkitkan subset berukuran tepat k, dengan memangkas cabang jika sisa elemen tidak mencukupi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu membangkitkan seluruh C(n, k) kombinasi dan memangkas cabang saat elemen tersisa kurang dari kebutuhan.</p>
<h4>Poin bahasan</h4><ul><li>Kombinasi k-dari-n menjaga indeks i bergerak naik agar urutan [1, 2] dan [2, 1] tidak pernah terhitung dua kali.</li><li>Pemangkasan batas atas loop: i tidak perlu melebihi n - (k - len(path)) + 1 karena sisa elemen tidak cukup melengkapi k slot.</li><li>Bila masukan memuat duplikat, pengurutan awal ditambah syarat i &gt; start and A[i] == A[i-1] menghilangkan kombinasi ganda.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Kombinasi k dari n elemen adalah himpunan bagian berukuran tetap k dengan total C(n, k) = n! / (k!(n-k)!) konfigurasi unik.</p>
<h4>Rumus &amp; prosedur</h4><p>Batas loop terpangkas (1-indexed): untuk i dari start sampai n - (k - len(path)) + 1. Kompleksitas waktu O(k · C(n, k)).</p>
<h4>Contoh &amp; latihan</h4><p>Cari kombinasi k = 3 dari [1, 2, 3, 4, 5] (n = 5). Pada akar (len=0), butuh 3 elemen: i maksimal = 5 - 3 + 1 = 3! Jadi cabang i = 4 dan i = 5 langsung dipangkas karena [4, 5] hanya punya 2 elemen. Hasil: 10 kombinasi ([1,2,3] s.d. [3,4,5]). Latihan: Hitung berapa banyak panggilan rekursif yang dihemat untuk n = 6, k = 4 dengan pemangkasan batas loop.</p>
<h4>Batas Cakupan</h4><p>Fokus pada kombinasi berukuran tetap; penjumlahan target Sum of Subsets dibahas di Bab 5.A.</p>
<h4>Keterkaitan</h4><p>Menyempurnakan pembangkitan subset 2.A dengan batasan ukuran, lalu beralih ke permutasi berurutan di 2.C. Sumber: Laaksonen, Competitive Programmer's Handbook (2018) §5.1; Halim dkk., Competitive Programming 4 Book 1 (2020) §3.2.</p>
<h4>Kesalahan umum</h4><p>Mengulang hingga n tanpa membatasi sisa elemen, sehingga cabang buntu yang pasti kekurangan elemen ikut dieksplorasi.</p>
</details>
<details>
<summary><h3>C. Pembangkitan Permutasi: Swap In-Place vs Array Penanda (Used)</h3></summary>
<p><strong>Catatan:</strong> Membandingkan dua metode pembangkitan n! permutasi berdasarkan memori ekstra dan urutan leksikografis.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu membangkitkan permutasi dengan array penanda boolean atau pertukaran elemen di tempat (in-place swap).</p>
<h4>Poin bahasan</h4><ul><li>Metode array penanda used[0..n-1] mempertahankan urutan leksikografis asli jika masukan sudah terurut menaik.</li><li>Metode swap in-place menukar A[idx] dengan A[i] (i ≥ idx) lalu menukar kembali saat unchoose, hemat alokasi list bantu.</li><li>Swap in-place tidak secara otomatis menghasilkan urutan leksikografis penuh karena pertukaran memutus urutan sisa elemen.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Permutasi dari n elemen unik adalah bijeksi posisi π: {1..n} -> {1..n}, menghasilkan tepat n! susunan berurutan yang berbeda.</p>
<h4>Rumus &amp; prosedur</h4><p>Kompleksitas waktu O(n · n!) untuk menyalin n! permutasi; jumlah total simpul pohon e · n! ≈ 2.718 · n!.</p>
<h4>Contoh &amp; latihan</h4><p>Input [1, 2, 3]. Metode used: pilih 1 (used=[T,F,F]) -> pilih 2 -> pilih 3 => [1,2,3]; backtrack -> [1,3,2], lalu mulai 2 => [2,1,3], [2,3,1], [3,1,2], [3,2,1] (urut leksikografis). Metode swap pada idx=0: swap(0,2) langsung memberi awalan [3, 2, 1] sebelum [3, 1, 2]! Latihan: Telusuri metode swap pada [A, B, C] untuk melihat urutan hasil keenam permutasi.</p>
<h4>Batas Cakupan</h4><p>Fokus pada masukan unik; elemen kembar pada permutasi dibahas di 2.D.</p>
<h4>Keterkaitan</h4><p>Mengontraskan urutan bebas kombinasi 2.B dengan susunan sensitif-urutan, sebelum menangani duplikat di 2.D. Sumber: Skiena, Algorithm Design Manual Ed. 3 (2020) §9.2.2; Laaksonen, Competitive Programmer's Handbook (2018) §5.2.</p>
<h4>Kesalahan umum</h4><p>Melakukan swap(idx, i) tanpa mengembalikannya setelah pemanggilan rekursif selesai.</p>
</details>
<details>
<summary><h3>D. Penanganan Elemen Kembar: Sortir & Lompati Duplikat Berurutan</h3></summary>
<p><strong>Catatan:</strong> Mencegah permutasi atau subset ganda pada multiset tanpa struktur HashSet yang boros memori.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu merumuskan kondisi lompatan duplikat berbasis urutan (used[i-1]) pada multiset.</p>
<h4>Poin bahasan</h4><ul><li>Mengurutkan array masukan di awal menyatukan seluruh nilai kembar secara bersebelahan dalam O(n log n).</li><li>Pada permutasi, syarat lompat if i &gt; 0 and A[i] == A[i-1] and not used[i-1] memastikan elemen kembar selalu diambil dari kiri ke kanan.</li><li>Memakai used[i-1] jauh lebih cepat dan hemat memori daripada menyaring hasil akhir dengan HashSet.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Untuk multiset berukuran n dengan frekuensi masing-masing nilai c_1, ..., c_m, jumlah permutasi unik berkurang dari n! menjadi koefisien multinomial n! / (c_1! c_2! ... c_m!).</p>
<h4>Rumus &amp; prosedur</h4><p>Kondisi pemangkasan permutasi unik: lewati indeks i jika i &gt; 0 dan A[i] == A[i-1] dan not used[i-1]. Alternatif counter frekuensi: iterasi hanya atas kunci unik.</p>
<h4>Contoh &amp; latihan</h4><p>Input [1, 1, 2] (3!/2! = 3 permutasi unik). Setelah urut [1_a, 1_b, 2]: di kedalaman 0, i=0 (1_a) dipakai -> [1_a, 1_b, 2] dan [1_a, 2, 1_b]. Saat kembali ke kedalaman 0, i=1 (1_b) melihat A[1]==A[0] dan not used[0], sehingga langsung dilewati! Lalu i=2 (2) memberi [2, 1_a, 1_b]. Total tepat 3 permutasi: [1,1,2], [1,2,1], [2,1,1]. Latihan: Mengapa syarat 'not used[i-1]' tetap menghasilkan permutasi unik yang benar jika dibalik menjadi 'used[i-1]'?</p>
<h4>Batas Cakupan</h4><p>Fokus pada deduplikasi di cabang pohon pencarian; pemangkasan simetri struktur umum dibahas di Bab 3.B.</p>
<h4>Keterkaitan</h4><p>Menyelesaikan cacat duplikasi pada metode 2.C, sebelum membandingkannya dengan iterasi Next Permutation di 2.E. Sumber: Skiena, Algorithm Design Manual Ed. 3 (2020) §9.2.2; Erickson, Algorithms (2019) §2.1.</p>
<h4>Kesalahan umum</h4><p>Memakai swap in-place sambil mengecek A[i] == A[i-1] tanpa memperhitungkan perubahan urutan array akibat swap sebelumnya.</p>
</details>
<details>
<summary><h3>E. Permutasi Leksikografis Berikutnya (Next Permutation) vs Rekursi</h3></summary>
<p><strong>Catatan:</strong> Membandingkan Next Permutation (Narayana Pandita), algoritma iteratif beruang O(1), dengan Backtracking rekursif.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu menjalankan 4 langkah Next Permutation secara manual dan memilihnya dibanding rekursi.</p>
<h4>Poin bahasan</h4><ul><li>Next Permutation menemukan suksesor leksikografis tepat berikutnya secara in-place dalam waktu teramortisasi O(1) per permutasi.</li><li>Kelebihan utama: dapat dimulai dari permutasi awal mana saja, bebas tumpukan rekursi, dan otomatis menangani elemen kembar.</li><li>Kelemahan: tidak dapat memangkas cabang berdasarkan batasan parsial di tengah jalan seperti Backtracking.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Algoritma Next Permutation mengubah barisan A[0..n-1] menjadi permutasi leksikografis terkecil yang lebih besar dari A, atau mengembalikan false jika A sudah terurut menurun penuh.</p>
<h4>Rumus &amp; prosedur</h4><p>4 langkah: (1) cari indeks terbesar i dengan A[i] &lt; A[i+1]; (2) cari j &gt; i terbesar dengan A[j] &gt; A[i]; (3) tukar A[i] dan A[j]; (4) balikkan A[i+1..n-1].</p>
<h4>Contoh &amp; latihan</h4><p>Cari permutasi setelah [1, 3, 5, 4, 2]. (1) Dari kanan, 3 &lt; 5 -> i = 1 (nilai 3). (2) Dari kanan, elemen &gt; 3 paling kanan adalah 4 (j = 3). (3) Tukar 3 dan 4 -> [1, 4, 5, 3, 2]. (4) Balikkan [5, 3, 2] -> [1, 4, 2, 3, 5]! Bandingkan: jika ada syarat 'elemen ke-2 tidak boleh 4', Next Permutation tetap membangkitkan seluruh 4!=24 cabang di bawah awalan [1, 4], sedangkan Backtracking membuangnya dalam O(1). Latihan: Terapkan 4 langkah pada [2, 4, 3, 1].</p>
<h4>Batas Cakupan</h4><p>Fokus pada generasi iteratif versus rekursif; pemangkasan cabang dibahas di Bab 3.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 2 dengan alternatif iteratif atas 2.C–D, lalu masuk ke strategi Search Pruning di Bab 3.A. Sumber: Laaksonen, Competitive Programmer's Handbook (2018) §5.2; Knuth, TAOCP Vol. 4A (2011) §7.2.1.2.</p>
<h4>Kesalahan umum</h4><p>Memakai Next Permutation untuk kendala ketat seperti N-Queens n=12, yang tidak memungkinkan pemangkasan parsial.</p>
</details>
</details>
<details>
<summary><h2>Bab 3: Pemangkasan Pencarian (Search Pruning) & Strategi Branching</h2></summary>
<p><strong>Catatan:</strong> Mengubah penelusuran eksponensial mentah menjadi solver cepat melalui fungsi pembatas, eliminasi simetri, dan pengaturan urutan percabangan.</p>
<details>
<summary><h3>A. Fungsi Pembatas (Bounding Function): Kelayakan vs Optimalitas</h3></summary>
<p><strong>Catatan:</strong> Membedakan pemangkasan cabang yang melanggar aturan dan cabang yang pasti kalah dari solusi terbaik saat ini.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu merancang dua lapisan fungsi pembatas untuk memangkas pohon ruang keadaan sejak dini.</p>
<h4>Poin bahasan</h4><ul><li>Pembatas kelayakan (Feasibility Pruning) memutus cabang saat solusi parsial sudah melanggar syarat masalah atau mustahil mencapai target.</li><li>Pembatas optimalitas (Optimality Pruning) memutus cabang saat batas terbaik teoretis subpohonnya tidak lebih baik dari best_so_far.</li><li>Kedua fungsi harus bersifat aman (sound): tidak boleh pernah membuang cabang yang memuat solusi sah atau optimal.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Fungsi pembatas B_k(x[1..k]) bernilai false jika untuk seluruh pelengkapan (x_{k+1}, ..., x_n), vektor lengkapnya dijamin tidak layak atau bernilai objektif lebih buruk dari batas terbaik incumbent.</p>
<h4>Rumus &amp; prosedur</h4><p>Syarat keamanan optimasi minimasi: LowerBound(state) &gt; best_cost ⇒ pangkas. Untuk masalah keputusan: IsFeasible(state) == False ⇒ pangkas.</p>
<h4>Contoh &amp; latihan</h4><p>Cari subset {3, 5, 7, 10} dengan jumlah tepat 11: setelah memilih 3 + 5 = 8, ketika melihat sisa terkecil 7 (atau total sisa), 8 + 7 = 15 &gt; 11 ⇒ pangkas kelayakan! Pada TSP mencari rute termurah: jika best_cost = 40, dan rute parsial saat ini sudah berjarak 36 dengan 3 kota tersisa berbiaya minimal 2 per langkah (LB = 36 + 6 = 42 &gt; 40) ⇒ pangkas optimalitas! Latihan: Rumuskan syarat kelayakan minimum dan maksimum untuk Sum of Subsets.</p>
<h4>Batas Cakupan</h4><p>Fokus pada prinsip umum fungsi pembatas; Branch-and-Bound untuk optimasi dibahas di Bab 13.</p>
<h4>Keterkaitan</h4><p>Mengembangkan kerangka 1.A dengan mekanisme potong cabang, sebelum membahas pemangkasan simetri di 3.B. Sumber: Horowitz dkk., Fundamentals of Computer Algorithms Ed. 2 (2008) §7.1; Skiena, Algorithm Design Manual Ed. 3 (2020) §9.3.</p>
<h4>Kesalahan umum</h4><p>Memakai estimasi batas terlalu agresif (tidak admissible), sehingga cabang yang menyimpan solusi optimal terpotong.</p>
</details>
<details>
<summary><h3>B. Pemangkasan Awal (Early Pruning) & Eliminasi Simetri (Symmetry Breaking)</h3></summary>
<p><strong>Catatan:</strong> Mengenali keadaan ekuivalen akibat permutasi wadah kosong atau pencerminan geometri, lalu mengeksplorasi satu wakil saja.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu menerapkan pengurutan kanonik dan aturan wadah identik untuk memangkas faktor simetri k! atau 2x–8x.</p>
<h4>Poin bahasan</h4><ul><li>Early Pruning memeriksa konstrain langsung di dalam loop sebelum panggilan rekursif terjadi (menghemat overhead stack frame).</li><li>Simetri wadah identik (misal partisi ke k bucket): jika dua bucket kosong bernilai 0, mencoba bucket kedua menghasilkan subpohon yang persis identik.</li><li>Simetri geometris (rotasi/pencerminan papan) dapat dikunci di langkah pertama dengan membatasi kandidat separuh papan.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Symmetry Breaking menambahkan konstrain pemecah simetri (misalnya x_1 ≤ x_2 atau lewati bucket[j] == bucket[j-1]) untuk memilih tepat satu wakil kanonik dari tiap kelas ekuivalensi.</p>
<h4>Rumus &amp; prosedur</h4><p>Aturan bucket identik: untuk j dari 0..k-1, jika j &gt; 0 dan bucket[j] == bucket[j-1], lewati j (memangkas faktor hingga k!).</p>
<h4>Contoh &amp; latihan</h4><p>Menempatkan 3 bola berbeda ke 3 kotak identik berkapasitas 5: tanpa symmetry breaking, bola pertama dicoba masuk Kotak 1, Kotak 2, dan Kotak 3 (3 cabang identik, total 3^3 = 27 daun). Dengan aturan 'bola baru hanya boleh masuk kotak berisi atau paling awal yang kosong', bola 1 hanya masuk Kotak 1 (1 cabang!), bola 2 hanya coba Kotak 1 atau 2 (2 cabang!). Total cabang turun drastis menjadi 5 partisi unik (Bilangan Bell B_3 = 5)! Latihan: Berapa banyak pemangkasan untuk 4 bola ke 4 kotak identik?</p>
<h4>Batas Cakupan</h4><p>Fokus pada simetri kombinatorial dan wadah; simetri grup dihedral D_4 pada N-Queens dibahas di Bab 4.D.</p>
<h4>Keterkaitan</h4><p>Melanjutkan fungsi pembatas 3.A dengan pemangkasan struktural, lalu beralih ke urutan variabel di 3.C. Sumber: Skiena, Algorithm Design Manual Ed. 3 (2020) §9.3; Laaksonen, Competitive Programmer's Handbook (2018) §5.4.</p>
<h4>Kesalahan umum</h4><p>Menerapkan symmetry breaking saat menghitung seluruh solusi berlabel (misalnya kotak berbeda) tanpa mengalikan kembali faktor simetri.</p>
</details>
<details>
<summary><h3>C. Urutan Evaluasi Variabel & Nilai (Variable/Value Ordering)</h3></summary>
<p><strong>Catatan:</strong> Mengurutkan cabang agar kegagalan terdeteksi dekat akar (fail-first) dan solusi pertama cepat ditemukan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu menerapkan fail-first pada pemilihan variabel dan pengurutan nilai kandidat untuk memperkecil pohon pencarian.</p>
<h4>Poin bahasan</h4><ul><li>Prinsip Fail-First memilih variabel yang paling ketat batasannya terlebih dahulu agar cabang buntu langsung gugur di kedalaman dangkal.</li><li>Pada masalah optimasi atau partisi angka, mengurutkan kandidat dari terbesar ke terkecil (descending) memicu pelanggaran kapasitas lebih cepat.</li><li>Urutan nilai (value ordering) memengaruhi kecepatan menemukan solusi pertama, sedangkan urutan variabel memengaruhi total ukuran pohon jika mencari semua solusi.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Variable ordering menentukan permutasi penugasan variabel (X_{π(1)}, ..., X_{π(n)}), sedangkan value ordering menentukan urutan eksplorasi nilai d ∈ D(X_i) di tiap simpul.</p>
<h4>Rumus &amp; prosedur</h4><p>Aturan emas: Fail-First (pilih variabel ber-domain terkecil / derajat tertinggi) untuk pembuktian tak layak; Succeed-First (nilai paling fleksibel) saat butuh satu solusi cepat.</p>
<h4>Contoh &amp; latihan</h4><p>Mencoba mengisi kotak berkapasitas 10 dari angka [1, 2, 3, 9]: jika mulai dari angka kecil [1, 2, 3, ...], banyak kombinasi 1+2+3=6 lalu gagal saat 9 masuk; jika diurutkan menurun [9, 3, 2, 1], begitu 9 dipilih maka 9+3=12 &gt; 10 dan 9+2=11 &gt; 10 langsung gugur di kedalaman 2! Pada papan grid, mengisi baris yang sudah terisi paling banyak angka lebih dulu menghemat ribuan langkah. Latihan: Mengapa Fail-First tidak mengubah ukuran pohon jika semua daun valid harus dicetak pada masalah tanpa konstrain?</p>
<h4>Batas Cakupan</h4><p>Fokus pada heuristik urutan statis dan dinamis dasar; MRV/LCV pada CSP dibahas di Bab 6.D.</p>
<h4>Keterkaitan</h4><p>Menjembatani eliminasi simetri 3.B menuju teknik pencarian berbatas kedalaman di 3.D. Sumber: Russell & Norvig, AI: A Modern Approach Ed. 4 (2020) §6.3.1; Skiena, Algorithm Design Manual Ed. 3 (2020) §9.3.</p>
<h4>Kesalahan umum</h4><p>Mengurutkan ulang kandidat dengan biaya O(n log n) di setiap simpul rekursi, padahal pengurutan statis sekali di awal cukup.</p>
</details>
<details>
<summary><h3>D. Batas Kedalaman, Iterative Deepening (IDS), & Pemangkasan Dominasi</h3></summary>
<p><strong>Catatan:</strong> Menangani pohon pencarian sangat dalam atau tak terhingga dengan membatasi kedalaman dan membuang keadaan terdominasi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu menerapkan Depth-Limited Search, Iterative Deepening DFS, dan Dominance Pruning pada ruang keadaan dalam.</p>
<h4>Poin bahasan</h4><ul><li>Depth-Limited Search (DLS) membatasi penelusuran hingga kedalaman L agar DFS tidak terjebak di cabang tak terhingga.</li><li>Iterative Deepening (IDS) menjalankan DLS untuk L = 1, 2, 3, ... hingga solusi terpendek ditemukan dengan memori tetap O(L).</li><li>Dominance Pruning membuang keadaan parsial A bila sudah ada keadaan B yang pasti lebih baik atau sama di semua kriteria.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Iterative Deepening Search menjamin penemuan solusi berjarak minimum d (seperti BFS) dengan biaya memori linear O(bd) menggunakan serangkaian Backtracking berbatas kedalaman L = 0..d.</p>
<h4>Rumus &amp; prosedur</h4><p>Overhead IDS pada faktor cabang b ≥ 2: total simpul N_IDS ≈ N_BFS · b / (b - 1). Untuk b = 4, overhead hanya 4/3 = 1,33× (33% ekstra)!</p>
<h4>Contoh &amp; latihan</h4><p>Pada pohon terner bercabang b = 3 dan solusi berada di kedalaman d = 4: BFS mengunjungi 1+3+9+27+81 = 121 simpul dan menyimpan 81 simpul di antrean. IDS menjalankan kedalaman 0 (1), 1 (4), 2 (13), 3 (40), 4 (121) -> total 179 simpul (sekitar 1,48× saja) namun memori puncak hanya 4 simpul di stack! Contoh dominasi: di teka-teki langkah, jika keadaan yang sama dicapai pada langkah ke-8 padahal pernah dicapai di langkah ke-5, pangkas cabang ini. Latihan: Hitung rasio jumlah simpul IDS terhadap BFS untuk b = 5, d = 3.</p>
<h4>Batas Cakupan</h4><p>Fokus pada pencarian berbatas kedalaman tanpa heuristik jarak; IDA* dibahas di Bab 14.C.</p>
<h4>Keterkaitan</h4><p>Menyempurnakan kendali cabang 3.C sebelum mengukur pengurangan percabangan efektif secara empiris di 3.E. Sumber: Russell & Norvig, AI: A Modern Approach Ed. 4 (2020) §3.4.5; Korf (1985), Artificial Intelligence 27(1).</p>
<h4>Kesalahan umum</h4><p>Memakai IDS pada pohon dengan faktor cabang b ≈ 1, seperti lintasan garis lurus, sehingga biaya total membengkak menjadi kuadratik O(d^2).</p>
</details>
<details>
<summary><h3>E. Analisis Empiris Pengurangan Faktor Percabangan Efektif (b*)</h3></summary>
<p><strong>Catatan:</strong> Mengukur efektivitas pemangkasan melalui penghitung simpul (node counter) dan faktor percabangan efektif.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu menghitung faktor percabangan efektif b* dari jumlah simpul terukur untuk membandingkan strategi pruning secara objektif.</p>
<h4>Poin bahasan</h4><ul><li>Kompleksitas teoretis O(b^d) sering terlalu pesimis karena pemangkasan memangkas sebagian besar subpohon di kedalaman awal.</li><li>Faktor percabangan efektif b* adalah faktor cabang rata-rata pohon seragam berkedalaman d yang memiliki jumlah simpul N sama dengan hasil eksperimen.</li><li>Menurunkan b* dari 4 menjadi 2 pada kedalaman d = 20 memangkas ruang pencarian dari 10^12 menjadi hanya 10^6 simpul.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Faktor percabangan efektif b* dari pencarian dengan N total simpul dan kedalaman d adalah solusi real positif persamaan N + 1 = 1 + b* + (b*)^2 + ... + (b*)^d.</p>
<h4>Rumus &amp; prosedur</h4><p>Aproksimasi cepat saat N besar: b* ≈ N^{1/d}. Rasio percepatan pruning = (b_awal / b*)^d.</p>
<h4>Contoh &amp; latihan</h4><p>Pada masalah N-Queens berukuran n = 8: pencarian naif menempatkan 8 ratu di 64 petak butuh C(64,8) ≈ 4,4 × 10^9; menaruh 1 ratu per baris tetap butuh 8^8 ≈ 1,67 × 10^7 daun; Backtracking dasar dengan uji kolom & diagonal hanya mengunjungi N = 15.720 simpul (untuk mencari semua 92 solusi)! Di sini b* ≈ 15.720^{1/8} ≈ 3,34, turun drastis dari b = 8. Latihan: Hitung b* jika optimasi bitmask ditambah simetri pada N-Queens n = 8 hanya mengunjungi 7.860 simpul.</p>
<h4>Batas Cakupan</h4><p>Fokus pada metrik empiris pruning; profiling detail dibahas di Bab 16.C.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 3 dengan alat ukur kuantitatif untuk masuk ke studi kasus utama pertama, N-Queens, di Bab 4.A. Sumber: Russell & Norvig, AI: A Modern Approach Ed. 4 (2020) §3.6.2; Laaksonen, Competitive Programmer's Handbook (2018) §5.4.</p>
<h4>Kesalahan umum</h4><p>Membandingkan algoritma pruning hanya berdasarkan waktu pada input sangat kecil (n ≤ 5), ketika noise alokasi mendominasi.</p>
</details>
</details>
<details>
<summary><h2>Bab 4: Masalah Klasik N-Queens & Optimasi Bitmask</h2></summary>
<p><strong>Catatan:</strong> Membedah masalah N-Queens dari formulasi permutasi dasar hingga akselerasi operasi bitwise dan reduksi simetri papan catur.</p>
<details>
<summary><h3>A. Formulasi N-Queens sebagai Permutasi Kolom & Aturan Diagonal</h3></summary>
<p><strong>Catatan:</strong> Mereduksi ruang pencarian n×n menjadi satu ratu per baris sehingga konflik horizontal otomatis terhindari.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu memodelkan N-Queens sebagai vektor permutasi Q[0..n-1] dan merumuskan syarat konflik diagonal.</p>
<h4>Poin bahasan</h4><ul><li>Karena tepat ada n ratu di n baris, setiap baris r pasti berisi tepat 1 ratu di kolom Q[r].</li><li>Syarat bebas konflik kolom: Q[i] ≠ Q[j] untuk semua i ≠ j (sehingga solusi valid adalah subhimpunan permutasi).</li><li>Syarat bebas konflik diagonal: |r_1 - r_2| ≠ |c_1 - c_2| untuk setiap pasangan ratu berbeda.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Masalah N-Queens meminta penempatan n ratu pada papan catur n × n sebagai vektor Q[0..n-1] ∈ {0..n-1}^n sehingga untuk setiap i &lt; j berlaku Q[i] ≠ Q[j] dan |i - j| ≠ |Q[i] - Q[j]|.</p>
<h4>Rumus &amp; prosedur</h4><p>Reduksi ruang keadaan: dari C(n^2, n) → n^n (1 per baris) → n! (permutasi kolom) → pemangkasan diagonal dini.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk n = 4, vektor Q = [1, 3, 0, 2] berarti ratu di (0,1), (1,3), (2,0), dan (3,2). Uji pasangan (0,1) dan (2,0): |0-2| = 2 ≠ |1-0| = 1 (aman!). Uji (1,3) dan (3,2): |1-3| = 2 ≠ |3-2| = 1 (aman!). Sebaliknya, [0, 2, 1, 3] gagal karena (1,2) dan (2,1) memiliki |1-2| = 1 == |2-1| = 1! Latihan: Verifikasi apakah Q = [2, 0, 3, 1] merupakan solusi sah kedua untuk n = 4.</p>
<h4>Batas Cakupan</h4><p>Fokus pada pemodelan dan syarat matematis N-Queens; cek konflik O(1) dan bitmask dibahas di 4.B dan 4.C.</p>
<h4>Keterkaitan</h4><p>Menerapkan permutasi Bab 2.C dan pruning Bab 3 pada contoh klasik pertama, sebelum mengoptimalkan uji konflik di 4.B. Sumber: Horowitz dkk., Fundamentals of Computer Algorithms Ed. 2 (2008) §7.2; Erickson, Algorithms (2019) §2.1.</p>
<h4>Kesalahan umum</h4><p>Menempatkan ratu di sembarang sel (r, c) dari n^2 sel, sehingga dua ratu dapat berada pada baris yang sama.</p>
</details>
<details>
<summary><h3>B. Uji Konflik O(1) Memakai Array Penanda Baris dan Diagonal (r-c, r+c)</h3></summary>
<p><strong>Catatan:</strong> Mengganti loop pengecekan O(n) terhadap ratu sebelumnya dengan tiga array boolean berindeks konstan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu menurunkan indeks konstan r + c dan r - c + (n - 1) untuk menguji konflik diagonal dalam O(1).</p>
<h4>Poin bahasan</h4><ul><li>Setiap sel pada diagonal utama (kiri-atas ke kanan-bawah) memiliki selisih konstan r - c ∈ [-(n-1), n-1].</li><li>Setiap sel pada diagonal sekunder (kanan-atas ke kiri-bawah) memiliki jumlah konstan r + c ∈ [0, 2n-2].</li><li>Menggunakan array col[n], diag1[2n-1], dan diag2[2n-1] memangkas biaya per simpul dari O(n) menjadi O(1).</li></ul>
<h4>Definisi &amp; notasi</h4><p>Pemetaan diagonal konstan adalah fungsi hash sempurna atas koordinat papan (r, c): d_1(r, c) = r - c + (n - 1) dan d_2(r, c) = r + c, masing-masing memetakan n×n sel ke 2n - 1 indeks.</p>
<h4>Rumus &amp; prosedur</h4><p>Uji aman O(1): aman = not col[c] and not diag1[r - c + n - 1] and not diag2[r + c]. Saat unchoose, set ketiganya kembali ke False.</p>
<h4>Contoh &amp; latihan</h4><p>Pada papan 4×4 (n = 4, ukuran diag = 7), tempatkan ratu di (r=1, c=3): col[3] = T, diag1[1 - 3 + 3] = diag1[1] = T, diag2[1 + 3] = diag2[4] = T. Saat mencoba (r=2, c=2): cek diag1[2 - 2 + 3] = diag1[3] (F), tapi diag2[2 + 2] = diag2[4] sudah T! Langsung ditolak dalam O(1) tanpa memeriksa ratu di baris 0 dan 1 satu per satu. Latihan: Tentukan nilai (r+c) dan (r-c+n-1) untuk keempat sudut papan 8×8.</p>
<h4>Batas Cakupan</h4><p>Fokus pada array boolean penanda O(1); kompresi ke satu register CPU dibahas di 4.C.</p>
<h4>Keterkaitan</h4><p>Mengoptimalkan uji konflik 4.A menjadi O(1), lalu memadatkannya menjadi operasi bitwise di 4.C. Sumber: Laaksonen, Competitive Programmer's Handbook (2018) §5.3; Halim dkk., Competitive Programming 4 Book 1 (2020) §3.2.</p>
<h4>Kesalahan umum</h4><p>Lupa menambahkan offset (n - 1) pada r - c, sehingga terjadi akses indeks negatif yang salah pada bahasa dengan array statis.</p>
</details>
<details>
<summary><h3>C. Akselerasi N-Queens Menggunakan Operasi Bitwise (Bitmask Backtracking)</h3></summary>
<p><strong>Catatan:</strong> Memadatkan status kolom dan kedua diagonal ke tiga integer bitmask dengan trik isolasi bit paling kanan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu menulis solver N-Queens ultra-cepat berbasis bitmask, tanpa array atau iterasi atas kolom terisi.</p>
<h4>Poin bahasan</h4><ul><li>Tiga integer mask (cols, ld, rd) masing-masing merepresentasikan kolom dan dua diagonal yang sudah terancam di baris saat ini.</li><li>Posisi legal langsung dihitung melalui satu operasi: avail = all_ones & ~(cols | ld | rd).</li><li>Menggeser ld << 1 dan rd >> 1 saat turun ke baris r + 1 otomatis memperbarui proyeksi ancaman diagonal!</li></ul>
<h4>Definisi &amp; notasi</h4><p>Bitmask N-Queens adalah representasi keadaan papan dengan bit ke-c bernilai 1 jika kolom c sedang terancam di baris aktif, di mana all_ones = (1 << n) - 1.</p>
<h4>Rumus &amp; prosedur</h4><p>Iterasi hanya bit legal: selama avail &gt; 0: p = avail & -avail (ambil bit 1 terendah); avail -= p; rekursi(cols | p, (ld | p) << 1, (rd | p) >> 1).</p>
<h4>Contoh &amp; latihan</h4><p>Untuk n = 4, all_ones = 1111_2 (15). Baris 0: cols=0, ld=0, rd=0, avail=1111_2. Pilih kolom 1 (p = 0010_2): turun ke baris 1 dengan cols'=0010_2, ld'=(0010<<1)=0100_2, rd'=(0010>>1)=0001_2. Gabungan ancaman = 0111_2, sehingga avail = 1111_2 & ~0111_2 = 1000_2 (hanya kolom 3 yang legal!). Loop hanya berjalan 1 kali alih-alih 4 kali! Latihan: Lanjutkan pelacakan bitmask dari kolom 3 di baris 1 menuju baris 2 dan 3.</p>
<h4>Batas Cakupan</h4><p>Fokus pada N-Queens untuk n ≤ 32 (atau integer 64-bit); bitmask umum pada graf/grid dibahas di Bab 15.C.</p>
<h4>Keterkaitan</h4><p>Memadatkan array boolean 4.B ke tingkat register bit, sebelum mengurangi cabang lewat simetri papan di 4.D. Sumber: Somers (2002), The N-Queens Problem: A Study in Optimization; Richards (1997), Backtracking Algorithms in MCPL.</p>
<h4>Kesalahan umum</h4><p>Lupa menerapkan masking '& all_ones' pada ld << 1 saat memakai integer bertanda atau lebar 32/64-bit dalam pengecekan kondisi akhir.</p>
</details>
<details>
<summary><h3>D. Pemangkasan Simetri Lipat & Rotasi Papan Catur pada N-Queens</h3></summary>
<p><strong>Catatan:</strong> Memanfaatkan grup simetri bujur sangkar D_4 untuk mengurangi setengah hingga seperdelapan ruang pencarian saat menghitung solusi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu menggunakan simetri pencerminan horizontal pada baris pertama dan memahami pengelompokan solusi fundamental N-Queens.</p>
<h4>Poin bahasan</h4><ul><li>Setiap solusi N-Queens untuk n ≥ 2 dapat dicerminkan secara kiri-kanan menjadi solusi baru dengan posisi Q[0] berlawanan.</li><li>Dengan hanya mencoba kolom 0 hingga ⌊n/2⌋ - 1 di baris pertama lalu mengalikan hasil dengan 2 (plus kolom tengah bila n ganjil), ruang pencarian langsung terpotong 50%.</li><li>Pemanfaatan penuh 8 simetri dihedral D_4 menghasilkan daftar solusi fundamental (fundamental solutions) yang jauh lebih ringkas.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Grup simetri D_4 pada papan n×n terdiri dari 8 transformasi isometri (4 rotasi 0°, 90°, 180°, 270° dan 4 refleksi) yang memetakan solusi valid ke solusi valid lainnya.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk n genap: Total(n) = 2 · ∑_{c=0}^{n/2 - 1} Sol(baris 0 di c). Untuk n ganjil: tambah 1 · Sol(baris 0 di ⌊n/2⌋) dengan pemangkasan simetri lanjut di baris 1.</p>
<h4>Contoh &amp; latihan</h4><p>Pada n = 8, total solusi adalah 92 (terdiri dari hanya 12 solusi fundamental di bawah D_4). Menggunakan simetri kiri-kanan di baris 0: hanya perlu menelusuri c ∈ {0, 1, 2, 3} yang masing-masing menghasilkan [4, 8, 16, 18] = 46 solusi! Dikalikan 2 menjadi tepat 92 solusi tanpa pernah mengeksekusi c ∈ {4, 5, 6, 7}. Latihan: Pada n = 5 (total 10 solusi), hitung solusi untuk c=0, c=1, dan kolom tengah c=2 di baris 0.</p>
<h4>Batas Cakupan</h4><p>Fokus pada simetri untuk menghitung semua solusi atau mencari satu solusi; klasifikasi lanjutan solusi fundamental di luar cakupan.</p>
<h4>Keterkaitan</h4><p>Menerapkan Symmetry Breaking 3.B pada solver bitmask 4.C, sebelum membandingkan mode all-solutions vs first-solution di 4.E. Sumber: Rivin, Vardi, & Zimmermann (1994), American Mathematical Monthly 101(7); Bell & Stevens (2009), Discrete Mathematics 309(1).</p>
<h4>Kesalahan umum</h4><p>Mengalikan 2 untuk kolom tengah c = ⌊n/2⌋ saat n ganjil, sehingga solusi simetris terhitung dua kali.</p>
</details>
<details>
<summary><h3>E. Menghitung Jumlah Solusi vs Mencari Satu Solusi (All-Solutions vs First-Solution)</h3></summary>
<p><strong>Catatan:</strong> Membedakan kebutuhan algoritmik untuk mencari satu konfigurasi sah dan mencacah seluruh konfigurasi sah.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu membandingkan pencarian satu solusi, termasuk konstruksi eksplisit O(n) N-Queens, dengan pencacahan seluruh solusi.</p>
<h4>Poin bahasan</h4><ul><li>Mencari semua solusi (All-Solutions) wajib menelusuri seluruh pohon terpangkas (O(n!) tanpa jaminan polinomial; n=27 adalah rekor komputasi terdistribusi).</li><li>Mencari satu solusi dapat langsung berhenti (early exit) saat daun pertama tercapai, atau memakai heuristik konflik minimum.</li><li>Khusus N-Queens standar, terdapat pola konstruksi deterministik O(n) untuk n ≥ 4 tanpa Backtracking sama sekali!</li></ul>
<h4>Definisi &amp; notasi</h4><p>Masalah pencarian keputusan (First-Solution) selesai saat |solusi| = 1 (bisa memakai flag boolean berhenti), sedangkan pencacahan (#N-Queens) menghitung |{Q valid}| untuk semua kemungkinan.</p>
<h4>Rumus &amp; prosedur</h4><p>Rumus konstruksi O(n) satu solusi (untuk n mod 6 ≠ 2, 3): daftar genap [2, 4, ..., n] diikuti daftar ganjil [1, 3, ...].</p>
<h4>Contoh &amp; latihan</h4><p>Untuk n = 4 (4 mod 6 = 4 ≠ 2, 3): gabungkan genap [2, 4] lalu ganjil [1, 3] (dalam 1-indexed) → (1,2), (2,4), (3,1), (4,3), tepat sama dengan Q = [1, 3, 0, 2] pada 0-indexed dalam waktu O(n)! Namun untuk n = 8, pencacahan penuh tetap butuh Backtracking bitmask karena harus menemukan seluruh 92 posisi, sedangkan untuk n = 1.000.000 hanya metode konstruksi atau local search yang layak. Latihan: Gunakan rumus genap-ganjil untuk menghasilkan satu solusi N-Queens pada n = 6.</p>
<h4>Batas Cakupan</h4><p>Fokus pada mode pencarian N-Queens; local search penuh (Min-Conflicts) dibahas di Bab 6 atau AI.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 4 dengan kontras antara keputusan tunggal dan pencacahan, lalu masuk ke Sum of Subsets di Bab 5.A. Sumber: Hoffman, Loessi, & Moore (1969), Mathematics Magazine 42(2); Sosic & Gu (1990), IEEE Trans. SMC 20(3).</p>
<h4>Kesalahan umum</h4><p>Lupa meneruskan sinyal return True ke atas tumpukan rekursi pada mode First-Solution, sehingga solver tetap mencari sisa pohon.</p>
</details>
</details>
<details>
<summary><h2>Bab 5: Sum of Subsets, Partitioning, & Pemangkasan Batas Jumlah</h2></summary>
<p><strong>Catatan:</strong> Menguasai variasi masalah penjumlahan dan partisi himpunan dengan syarat batas sisa jumlah serta penanganan elemen berulang.</p>
<details>
<summary><h3>A. Sum of Subsets dengan Urutan Menaik & Syarat Batas Sisa (Remaining Sum)</h3></summary>
<p><strong>Catatan:</strong> Memangkas pohon ruang keadaan biner Sum of Subsets dengan dua ketaksamaan batas di setiap simpul.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu memakai invarian jumlah berjalan (current_sum) dan sisa total (remaining_sum) untuk memangkas cabang gagal.</p>
<h4>Poin bahasan</h4><ul><li>Mengurutkan himpunan bilangan positif W[0..n-1] secara menaik memungkinkan penolakan instan bila s + W[k] &gt; M.</li><li>Jika seluruh sisa elemen tidak cukup mencapai M (s + rem &lt; M), cabang juga langsung dipangkas meski elemen masih ada.</li><li>Kombinasi kedua syarat batas ini sangat drastis memangkas cabang pada kasus input tersebar.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Sum of Subsets mencari seluruh vektor biner x[0..n-1] ∈ {0, 1}^n sedemikian sehingga ∑_{i=0}^{n-1} w_i x_i = M, dengan w_i &gt; 0 terurut menaik.</p>
<h4>Rumus &amp; prosedur</h4><p>Syarat pangkas pada kedalaman k (jumlah saat ini s, total sisa r = ∑_{i=k}^{n-1} w_i): cabang kiri (ambil w_k) layak jika s + w_k ≤ M; cabang kanan (lewati w_k) layak jika s + (r - w_k) ≥ M.</p>
<h4>Contoh &amp; latihan</h4><p>Input W = [5, 10, 12, 13, 15, 18], target M = 30, total awal r = 73. Di k=0 (w_0=5): ambil 5 -> s=5, r=68. Di k=1 (w_1=10): ambil 10 -> s=15, r=58. Di k=2 (w_2=12): ambil 12 -> s=27, r=46; pada k=3 (w_3=13): 27+13=40 &gt; 30 (pangkas ambil!), dan sisa setelah lewati 13 adalah 46-13=33 ≥ 30-27=3 -> lanjut; lewati 13, 15, 18 hingga s+r &lt; 30 (pangkas!). Solusi ditemukan: [5,10,15], [5,12,13], [12,18]. Latihan: Telusuri pohon terpangkas untuk W = [3, 4, 5, 6], M = 9.</p>
<h4>Batas Cakupan</h4><p>Fokus pada bilangan positif dengan pemangkasan Backtracking; bilangan negatif dan batas n besar dibahas di 5.E.</p>
<h4>Keterkaitan</h4><p>Menerapkan fungsi pembatas 3.A pada masalah klasik Sum of Subsets, sebelum masuk ke Combination Sum di 5.B. Sumber: Horowitz dkk., Fundamentals of Computer Algorithms Ed. 2 (2008) §7.3; Erickson, Algorithms (2019) §2.3.</p>
<h4>Kesalahan umum</h4><p>Menerapkan pemangkasan s + W[k] &gt; M saat W masih memuat bilangan negatif, padahal elemen negatif berikutnya dapat menurunkan jumlah.</p>
</details>
<details>
<summary><h3>B. Combination Sum: Pemakaian Ulang Elemen vs Sekali Pakai</h3></summary>
<p><strong>Catatan:</strong> Membedakan transisi indeks rekursif untuk kombinasi tanpa batas pengulangan (unbounded) dan sekali pakai.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu mengatur indeks berikutnya (i atau i + 1) dan menangani duplikat kandidat pada Combination Sum.</p>
<h4>Poin bahasan</h4><ul><li>Saat elemen boleh dipakai berkali-kali, panggilan rekursif mempertahankan indeks i (bukan i + 1) untuk cabang yang sama.</li><li>Saat tiap elemen hanya boleh dipakai sekali dan input berisi duplikat, wajib urutkan array lalu lompati A[i] == A[i-1] pada i &gt; start.</li><li>Memutus loop lebih awal (break, bukan continue) ketika array terurut menaik dan rem - A[i] &lt; 0 menghemat sisa iterasi loop.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Combination Sum I mencari multiset dari kandidat unik untuk target T (indeks berulang i → i), sedangkan Combination Sum II mencari subhimpunan dari array berduplikat (indeks maju i → i + 1).</p>
<h4>Rumus &amp; prosedur</h4><p>Break dini (untuk A terurut &gt; 0): jika A[i] &gt; sisa_target: break. Kompleksitas kasus terburuk Combination Sum I: O(N^{T/min(A) + 1}).</p>
<h4>Contoh &amp; latihan</h4><p>Kandidat [2, 3, 6, 7], target T = 7 (boleh berulang). Mulai i=0 (2): [2] -> [2,2] -> [2,2,2] (sisa 1 &lt; 2 -> break!) -> backtrack ke [2,2], coba i=1 (3) -> [2,2,3] (sisa 0 -> solusi!). Backtrack ke akar, i=1 (3): [3,3] -> sisa 1 (break); i=2 (6): sisa 1 (break); i=3 (7): [7] (solusi!). Latihan: Terapkan Combination Sum II pada [1, 1, 2, 5, 6], target 8.</p>
<h4>Batas Cakupan</h4><p>Fokus pada pembangkitan daftar kombinasi; untuk menghitung jumlah cara tanpa daftar, gunakan DP (Buku 08).</p>
<h4>Keterkaitan</h4><p>Memperluas 5.A dengan pemakaian ulang dan deduplikasi 2.B, sebelum mengkaji partisi banyak bucket di 5.C. Sumber: Laaksonen, Competitive Programmer's Handbook (2018) §5.1; Skiena, Algorithm Design Manual Ed. 3 (2020) §9.2.</p>
<h4>Kesalahan umum</h4><p>Memakai indeks start=0 di setiap kedalaman, sehingga permutasi [2, 2, 3] dan [2, 3, 2] dianggap hasil berbeda.</p>
</details>
<details>
<summary><h3>C. Partition to k Equal Sum Subsets: Pemangkasan Bucket Kosong & Simetri</h3></summary>
<p><strong>Catatan:</strong> Menyelesaikan partisi menjadi k himpunan bagian berjumlah sama dengan pengurutan menurun dan pemangkasan simetri bucket.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu memadukan penempatan elemen ke bucket dan pengisian bucket satu per satu untuk k-Partition.</p>
<h4>Poin bahasan</h4><ul><li>Syarat perlu awal: total(nums) % k == 0 dan max(nums) ≤ target (di mana target = total / k).</li><li>Perspektif elemen-ke-bucket mewajibkan aturan symmetry breaking: jika bucket[j] == 0 dan gagal diisi elemen ini, hentikan loop bucket (break) karena bucket kosong selanjutnya identik.</li><li>Mengurutkan nums secara menurun (descending) menempatkan angka besar terlebih dahulu agar cabang gagal cepat terdeteksi.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Masalah k-Partition (NP-Complete untuk k variabel) menanyakan apakah multiset A dapat dipartisi menjadi k subhimpunan saling lepas A_1, ..., A_k yang masing-masing berjumlah tepat T = (∑ A) / k.</p>
<h4>Rumus &amp; prosedur</h4><p>Pemangkasan bucket identik: pada langkah mengisi elemen x ke bucket[0..k-1], jika j &gt; 0 dan bucket[j] == bucket[j-1] ⇒ continue; dan setelah unchoose, jika bucket[j] == 0 ⇒ break.</p>
<h4>Contoh &amp; latihan</h4><p>Input [4, 3, 2, 3, 5, 2, 1], k = 4. Total = 20, target = 5. Urutkan menurun: [5, 4, 3, 3, 2, 2, 1]. Elemen 5 masuk B0 (penuh 5). Elemen 4 masuk B1; untuk B2, B3 yang masih 0 tidak dicoba oleh 4. Elemen 3 masuk B2. Elemen 3 tidak muat di B1 (4+3=7>5) maupun B2 (3+3=6>5), langsung masuk B3! Lalu 2 ke B2, 2 ke B3, 1 ke B1 -> tiap bucket tepat 5! Latihan: Uji [2, 2, 2, 2, 3, 4, 5], k = 4 dan lihat kapan B0..B3 gagal.</p>
<h4>Batas Cakupan</h4><p>Fokus pada Backtracking k-Partition; Bitmask DP O(n · 2^n) untuk n ≤ 16 tersedia di Buku 08.</p>
<h4>Keterkaitan</h4><p>Mengaplikasikan langsung Symmetry Breaking 3.B dan Fail-First 3.C pada partisi angka, sebelum beralih ke string partitioning di 5.D. Sumber: Skiena, Algorithm Design Manual Ed. 3 (2020) §9.3; Garey & Johnson, Computers and Intractability (1979) Bab 3.</p>
<h4>Kesalahan umum</h4><p>Mencoba semua k bucket kosong di setiap cabang, memicu ledakan waktu k! meski elemen jelas tak dapat membentuk target.</p>
</details>
<details>
<summary><h3>D. Split Array & Palindrome Partitioning (Kombinasi Cek Lokal + Backtracking)</h3></summary>
<p><strong>Catatan:</strong> Mempartisi string atau barisan menjadi potongan yang memenuhi predikat lokal di tiap titik potong.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu menggabungkan pra-komputasi cek lokal, seperti tabel palindrom atau validasi prefix, dengan Backtracking partisi.</p>
<h4>Poin bahasan</h4><ul><li>Pada Palindrome Partitioning, Backtracking memotong string S[start..end] hanya jika S[start..end] adalah palindrom.</li><li>Menghitung tabel boolean is_pal[i][j] lebih dulu dalam O(n^2) mencegah pengecekan ulang palindrom di dalam rekursi.</li><li>Pola serupa berlaku untuk pemecahan angka Fibonacci (Split Array into Fibonacci Sequence) dengan batas overflow 32-bit.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Partisi berpredikat mencari seluruh pemecahan barisan S[0..n-1] menjadi potongan berurutan (S[i_0..i_1-1], ..., S[i_{m-1}..n-1]) sedemikian sehingga tiap potongan memenuhi P(potongan) == True.</p>
<h4>Rumus &amp; prosedur</h4><p>Kompleksitas Palindrome Partitioning: maksimal ada 2^{n-1} partisi (misal 'aaaa...a'), waktu total O(n · 2^n) dengan tabel O(n^2).</p>
<h4>Contoh &amp; latihan</h4><p>Input S = 'aab'. Dari start=0: potong 'a' (palindrom) -> start=1 potong 'a' -> start=2 potong 'b' => ['a','a','b']. Backtrack ke start=1: potong 'ab' (bukan palindrom -> pangkas!). Backtrack ke start=0: potong 'aa' (palindrom) -> start=2 potong 'b' => ['aa','b']. Potong 'aab' (bukan palindrom -> pangkas!). Hasil: 2 partisi. Latihan: Tentukan jumlah seluruh partisi palindrom untuk S = 'abba'.</p>
<h4>Batas Cakupan</h4><p>Fokus pada pembangkitan semua partisi valid; jumlah minimum potongan (Palindrome Partitioning II) cukup diselesaikan dengan DP O(n^2) di Buku 08.</p>
<h4>Keterkaitan</h4><p>Menjembatani partisi angka 5.C dengan pengolahan string di Bab 10, sebelum meninjau batas skala Backtracking di 5.E. Sumber: Cormen dkk., Intro. Algorithms Ed. 4 (2022) §14.3; Laaksonen, Competitive Programmer's Handbook (2018) §5.3.</p>
<h4>Kesalahan umum</h4><p>Membuat slicing string berulang kali di setiap cabang tanpa meneruskan indeks batas atau memakai tabel pra-komputasi.</p>
</details>
<details>
<summary><h3>E. Batas Efisiensi Backtracking vs Meet-in-the-Middle & DP Subset Sum (Buku 08)</h3></summary>
<p><strong>Catatan:</strong> Memetakan ukuran n dan target M untuk memilih Backtracking, Meet-in-the-Middle, atau Dynamic Programming.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu menganalisis batas skala tiap metode pada masalah Subset Sum.</p>
<h4>Poin bahasan</h4><ul><li>Backtracking murni efektif untuk n ≤ 25 (atau n lebih besar jika nilai elemen tersebar sangat jarang sehingga pruning aktif).</li><li>DP Subset Sum (Buku 08) unggul saat target M kecil (O(nM) polinomial semu, misal n ≤ 500 dan M ≤ 10^5).</li><li>Meet-in-the-Middle (Bab 14.A) memecah n = 40 dengan M = 10^{12} menjadi dua bagian berukuran 20 berbiaya O(2^{n/2}).</li></ul>
<h4>Definisi &amp; notasi</h4><p>Peta kompleksitas Subset Sum: T_BT = O(2^n) (terpangkas), T_DP = O(n · M), dan T_MitM = O(n · 2^{n/2}).</p>
<h4>Rumus &amp; prosedur</h4><p>Aturan batas pilih: jika n · M ≤ 10^7 → DP; jika n ≤ 40 dan M &gt; 10^7 (hanya cek ada/jumlah) → MitM; jika seluruh daftar himpunan bagian diminta → Backtracking.</p>
<h4>Contoh &amp; latihan</h4><p>Uji 3 skenario: (1) n=100, M=1.000: DP hanya butuh 100.000 operasi (menang telak dari 2^{100}). (2) n=36, M=10^9: DP gagal memori/waktu, Backtracking 2^{36} ≈ 6,8 × 10^{10} lambat, sedangkan MitM butuh 2 × 2^{18} ≈ 524.288 operasi (< 0,05 detik!). (3) n=20, cetak semua subset jumlah M: wajib Backtracking. Latihan: Tentukan metode terbaik untuk n=24, w_i ∈ [-10^9, 10^9], M=0 jika diminta apakah ada solusi tak-kosong.</p>
<h4>Batas Cakupan</h4><p>Fokus pada perbandingan batas rezim; implementasi lengkap Meet-in-the-Middle dibahas di Bab 14.A–B.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 5 dengan batas tegas terhadap DP Buku 08, lalu beranjak ke kerangka umum Constraint Satisfaction Problems di Bab 6.A. Sumber: Laaksonen, Competitive Programmer's Handbook (2018) §5.5; Cormen dkk., Intro. Algorithms Ed. 4 (2022) §34.5 & §35.5.</p>
<h4>Kesalahan umum</h4><p>Memaksakan Backtracking untuk menjawab Ya/Tidak pada n = 100 dengan target M = 5.000.</p>
</details>
</details>
<details>
<summary><h2>Bab 6: Constraint Satisfaction Problems (CSP) & Propagasi Batasan</h2></summary>
<p><strong>Catatan:</strong> Menggeneralisasi Backtracking menjadi kerangka formal Constraint Satisfaction Problems (CSP) yang dipercepat oleh inferensi domain dan heuristik cerdas.</p>
<details>
<summary><h3>A. Formulasi Formal CSP: Variabel, Domain, dan Konstrain (X, D, C)</h3></summary>
<p><strong>Catatan:</strong> Memformalkan teka-teki, pewarnaan, dan penjadwalan melalui tiga komponen CSP baku serta graf konstrain.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu menerjemahkan masalah dunia nyata menjadi tupel CSP (X, D, C) dan graf konstrain.</p>
<h4>Poin bahasan</h4><ul><li>Variabel X = {X_1, ..., X_n} adalah slot keputusan yang harus diisi (misal 81 sel Sudoku atau n ratu).</li><li>Domain D = {D_1, ..., D_n} memuat himpunan nilai kandidat sah bagi tiap variabel.</li><li>Konstrain C = {C_1, ..., C_m} membatasi kombinasi nilai yang diperbolehkan antar variabel (unari, biner, atau global seperti Alldiff).</li></ul>
<h4>Definisi &amp; notasi</h4><p>Sebuah CSP didefinisikan sebagai triplet (X, D, C). Penugasan konsisten berarti tidak melanggar konstrain di C; penugasan lengkap berarti setiap X_i ∈ X telah diberi nilai dari D_i.</p>
<h4>Rumus &amp; prosedur</h4><p>Graf konstrain G = (X, E): simpul adalah variabel X_i, dan sisi (X_i, X_j) ada jika X_i dan X_j muncul bersama dalam satu konstrain C_k.</p>
<h4>Contoh &amp; latihan</h4><p>Pewarnaan peta 3 wilayah {WA, NT, SA} bertetangga segitiga dengan warna {Merah, Hijau}: X = {WA, NT, SA}, D_i = {M, H}, C = {WA≠NT, NT≠SA, WA≠SA}. Penugasan WA=M, NT=H memaksa SA ≠ M dan SA ≠ H (domain kosong -> tak ada solusi untuk 2 warna!). Jika ditambah warna Biru, SA=B memenuhi seluruh C. Latihan: Tuliskan triplet (X, D, C) untuk masalah N-Queens n = 4 dengan variabel per baris.</p>
<h4>Batas Cakupan</h4><p>Fokus pada CSP diskret berdomain hingga; CSP kontinu dan optimasi numerik di luar cakupan buku ini.</p>
<h4>Keterkaitan</h4><p>Mengangkat pola Backtracking Bab 1–5 ke tingkat abstraksi CSP, sebelum memperkenalkan Forward Checking di 6.B. Sumber: Russell & Norvig, AI: A Modern Approach Ed. 4 (2020) §6.1; Rossi dkk., Handbook of Constraint Programming (2006) Bab 2.</p>
<h4>Kesalahan umum</h4><p>Memeriksa konstrain unari berulang kali dalam pencarian, padahal konstrain seperti 'sel (1,1) harus 5' dapat memangkas domain awal.</p>
</details>
<details>
<summary><h3>B. Forward Checking (FC): Menghapus Nilai Tak Konsisten Saat Penugasan</h3></summary>
<p><strong>Catatan:</strong> Menambahkan inferensi ringan pada tiap penugasan variabel untuk mendeteksi domain kosong lebih dini.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu menjalankan Forward Checking saat menugaskan variabel dan memulihkan domain saat mundur.</p>
<h4>Poin bahasan</h4><ul><li>Setiap kali X_i = v ditetapkan, FC memeriksa semua tetangga X_j yang belum terisi dan menghapus nilai di D_j yang tidak konsisten dengan v.</li><li>Jika domain D_j suatu tetangga menjadi kosong (|D_j| == 0), FC langsung melakukan backtrack tanpa perlu turun ke kedalaman berikutnya.</li><li>Saat unchoose, daftar nilai yang dihapus pada langkah ke-k harus dikembalikan (restore) ke domain masing-masing.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Forward Checking adalah bentuk inferensi 1-langkah (arc consistency terbatas pada variabel yang baru ditetapkan) yang menjaga konsistensi langsung antara variabel terisi dan tetangga yang belum terisi.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk tiap X_j ∈ tetangga(X_i) yang belum terisi: D_j ← {u ∈ D_j : konsisten(X_i=v, X_j=u)}. Jika D_j == ∅ ⇒ gagal segera.</p>
<h4>Contoh &amp; latihan</h4><p>Misal graf segitiga (A, B, C) beserta sisi (A, D) dengan 2 warna {M, H}: tetapkan A = M. FC menghapus M dari tetangga A yaitu B, C, D -> D(B)={H}, D(C)={H}, D(D)={H}. Berikutnya tetapkan B = H -> FC menghapus H dari tetangga B yaitu C -> D(C) = ∅! Gagal langsung di langkah ke-2 tanpa pernah mencoba C atau D. Latihan: Lacak isi domain tiap sel N-Queens n=4 ketika R0=0 ditetapkan dengan Forward Checking.</p>
<h4>Batas Cakupan</h4><p>Fokus pada inferensi searah dari variabel yang baru diisi; propagasi berantai antarvariabel belum terisi dibahas di 6.C.</p>
<h4>Keterkaitan</h4><p>Menyisipkan inferensi ke model CSP 6.A, lalu memperluasnya ke propagasi penuh AC-3 di 6.C. Sumber: Russell & Norvig, AI: A Modern Approach Ed. 4 (2020) §6.2 & §6.3.2; Haralick & Elliott (1980), Artificial Intelligence 14(3).</p>
<h4>Kesalahan umum</h4><p>Menghapus elemen domain D_j secara permanen tanpa mencatatnya dalam undo-log tiap tingkat rekursi.</p>
</details>
<details>
<summary><h3>C. Arc Consistency (AC-3): Propagasi Batasan Biner Sebelum & Saat Pencarian</h3></summary>
<p><strong>Catatan:</strong> Memperkenalkan AC-3, yang merambatkan penyusutan domain hingga mencapai titik tetap (fixed point).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu menelusuri antrean busur AC-3 dan memahami kegagalan yang dideteksi propagasi berantai tetapi luput dari Forward Checking.</p>
<h4>Poin bahasan</h4><ul><li>Sebuah busur berarah (X_i, X_j) disebut arc-consistent jika untuk setiap nilai x ∈ D_i terdapat minimal satu nilai y ∈ D_j yang memenuhi konstrain(X_i, X_j).</li><li>Jika suatu x ∈ D_i tidak punya pasangan sah di D_j, hapus x dari D_i dan masukkan kembali seluruh busur masuk (X_k, X_i) ke antrean.</li><li>Versi integrasi di dalam Backtracking dikenal sebagai MAC (Maintaining Arc Consistency).</li></ul>
<h4>Definisi &amp; notasi</h4><p>Algoritma AC-3 menjaga antrean seluruh busur berarah antar variabel dan memprosesnya berulang kali dengan operasi Revise(X_i, X_j) sampai tidak ada domain yang menyusut lagi.</p>
<h4>Rumus &amp; prosedur</h4><p>Kompleksitas waktu AC-3 untuk c konstrain biner dan ukuran domain maksimum d: setiap busur masuk antrean paling banyak d kali, total O(c · d^3).</p>
<h4>Contoh &amp; latihan</h4><p>Tiga variabel A, B, C membentuk segitiga dengan domain awal: D(A)={1, 2}, D(B)={1}, D(C)={1, 2} dan konstrain ≠. Forward Checking belum aktif sebelum penugasan, tapi AC-3 langsung memproses busur (A, B) -> hapus 1 dari D(A) sehingga D(A)={2}. Kemudian busur (C, B) -> D(C)={2}. Karena D(A) dan D(C) berubah, AC-3 mengecek (A, C): untuk A=2 tidak ada nilai ≠ 2 di D(C)={2}! D(A) menjadi ∅ -> terbukti tak punya solusi sebelum Backtracking dimulai! Latihan: Jalankan AC-3 pada X &lt; Y, Y &lt; Z dengan domain awal {1, 2, 3}.</p>
<h4>Batas Cakupan</h4><p>Fokus pada konsistensi busur biner (2-consistency); konsistensi jalur (k-consistency) tingkat tinggi di luar cakupan.</p>
<h4>Keterkaitan</h4><p>Meningkatkan daya inferensi 6.B menjadi propagasi penuh, sebelum memadukannya dengan heuristik urutan 6.D. Sumber: Russell & Norvig, AI: A Modern Approach Ed. 4 (2020) §6.2.2; Mackworth (1977), Artificial Intelligence 8(1).</p>
<h4>Kesalahan umum</h4><p>Lupa memasukkan kembali busur (X_k, X_i) saat domain D_i menyusut, padahal penyusutan itu dapat menghilangkan dukungan bagi nilai di X_k.</p>
</details>
<details>
<summary><h3>D. Heuristik MRV (Minimum Remaining Values), Degree, & LCV (Least Constraining Value)</h3></summary>
<p><strong>Catatan:</strong> Merumuskan tiga heuristik inti CSP untuk memilih variabel berikutnya dan mengurutkan nilai kandidat.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu membedakan MRV, Degree heuristic, dan LCV serta menggabungkannya dengan tepat.</p>
<h4>Poin bahasan</h4><ul><li>MRV (Fail-First): pilih variabel yang belum terisi dengan jumlah nilai legal tersisa paling sedikit (memicu cabang buntu tercepat).</li><li>Degree Heuristic (pemecah seri MRV): jika dua variabel punya ukuran domain sama, pilih yang terhubung ke paling banyak variabel belum terisi.</li><li>LCV (Succeed-First untuk nilai): coba lebih dulu nilai yang paling sedikit menghapus pilihan legal di variabel tetangga.</li></ul>
<h4>Definisi &amp; notasi</h4><p>MRV memilih argmin_{X_i belum terisi} |D_i|; Degree memilih argmax derajat_sisa(X_i); LCV mengurutkan nilai v ∈ D_i berdasarkan jumlah nilai yang tetap tersisa pada domain tetangga.</p>
<h4>Rumus &amp; prosedur</h4><p>Kombinasi standar: (1) Pilih variabel via MRV + tie-break Degree; (2) Urutkan nilai variabel terpilih via LCV (jika mencari 1 solusi) atau urutkan natural (jika mencari semua solusi).</p>
<h4>Contoh &amp; latihan</h4><p>Pada pewarnaan peta 4 simpul (A-B, B-C, C-D, B-D) dengan {M, H, B}: A sudah diberi M, B={H, B} (sisa 2), C={M, H, B} (sisa 3), D={M, H, B} (sisa 3). MRV memilih B (domain terkecil 2!). Seandainya B dan C sama-sama sisa 2, Degree memilih B (derajat ke belum terisi = 2, yaitu C dan D) dibanding C (derajat ke belum terisi = 1). LCV pada B menghindari warna yang paling membatasi C dan D. Latihan: Mengapa LCV tidak berguna saat mencari seluruh solusi CSP?</p>
<h4>Batas Cakupan</h4><p>Fokus pada heuristik CSP umum; penerapan MRV pada Sudoku dibahas di Bab 7.C.</p>
<h4>Keterkaitan</h4><p>Menyempurnakan Bab 3.C dalam kerangka CSP bersama AC-3 6.C, sebelum mempelajari Backjumping di 6.E. Sumber: Russell & Norvig, AI: A Modern Approach Ed. 4 (2020) §6.3.1; Dechter, Constraint Processing (2003) Bab 5.</p>
<h4>Kesalahan umum</h4><p>Memakai prinsip Fail-First (memilih nilai paling membatasi) saat memilih nilai, sehingga nilai yang paling cepat gagal dicoba lebih dahulu saat mencari satu solusi.</p>
</details>
<details>
<summary><h3>E. Backjumping & Conflict-Directed Backjumping: Melompati Punca Kegagalan</h3></summary>
<p><strong>Catatan:</strong> Menghindari thrashing pada Backtracking kronologis dengan melompat ke variabel penyebab konflik.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu membedakan Backtracking kronologis dan Conflict-Directed Backjumping melalui himpunan konflik (conflict set).</p>
<h4>Poin bahasan</h4><ul><li>Backtracking kronologis selalu mundur tepat 1 tingkat (ke X_{k-1}), meski kegagalan di X_k sebenarnya murni disebabkan oleh X_1.</li><li>Conflict-Directed Backjumping (CBJ) mencatat conflict set conf(X_k): himpunan variabel terdahulu yang pernah bertabrakan dengan nilai di D_k.</li><li>Saat semua nilai X_k gagal, CBJ langsung melompat mundur ke variabel terbaru dalam conf(X_k) dan menggabungkan himpunan konfliknya.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Thrashing adalah pengulangan pencarian sia-sia di subpohon antara variabel penyebab kegagalan dan variabel buntu. CBJ memelihara himpunan konflik C_k dan saat mundur ke X_j ∈ C_k memperbarui C_j ← C_j ∪ (C_k \ {X_j}).</p>
<h4>Rumus &amp; prosedur</h4><p>Loncatan mundur CBJ: j = max {i : X_i ∈ conf(X_k)}, melewati seluruh variabel X_{j+1}..X_{k-1} yang tidak berinteraksi dengan konflik.</p>
<h4>Contoh &amp; latihan</h4><p>Misal variabel X_1 (warna {M, H}), X_2 (independen, warna {M, H, B}), X_3 (independen), dan X_4 harus sama dengan X_1 namun juga berkonflik dengan X_1 (atau X_4 ≠ X_1 dan domain X_4={M}). Jika X_1 = M, maka X_4 gagal karena conf(X_4) = {X_1}. Backtracking kronologis akan mencoba seluruh 3×3 = 9 kombinasi X_2 dan X_3 yang tak ada hubungannya dengan X_4! CBJ langsung melompat dari X_4 melewati X_3 dan X_2 menuju X_1 = H! Latihan: Tunjukkan bagaimana conf(X_3) diperbarui jika X_4 melompat ke X_3 lalu X_3 juga gagal.</p>
<h4>Batas Cakupan</h4><p>Fokus pada mekanisme dasar CBJ; pembelajaran klausa penuh (CDCL) pada SAT Solver modern di luar cakupan.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 6 tentang kerangka CSP, lalu langsung menerapkannya pada studi kasus utama Sudoku Solver di Bab 7.A. Sumber: Russell & Norvig, AI: A Modern Approach Ed. 4 (2020) §6.3.3; Prosser (1993), Computational Intelligence 9(3).</p>
<h4>Kesalahan umum</h4><p>Lupa menggabungkan conf(X_k) ke conf(X_j) saat melompat mundur, sehingga X_j kehilangan informasi konflik yang memicu kegagalan di kedalaman lebih bawah.</p>
</details>
</details>
<details>
<summary><h2>Bab 7: Sudoku Solver: Pemodelan CSP, Bitmask, & Exact Cover</h2></summary>
<p><strong>Catatan:</strong> Mengimplementasikan solver Sudoku 9×9 dari Backtracking dasar hingga teknik tercepat berbasis bitmask, MRV, propagasi manusia, dan Dancing Links (DLX).</p>
<details>
<summary><h3>A. Pemodelan Sudoku 9×9 sebagai Masalah Konstrain Baris-Kolom-Blok 3×3</h3></summary>
<p><strong>Catatan:</strong> Memetakan papan Sudoku 81 sel ke tiga konstrain Alldiff (baris, kolom, kotak 3×3) dan indeks blok.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memetakan koordinat (r, c) ke indeks blok 3×3 dan merumuskan Backtracking Sudoku dasar.</p>
<h4>Poin bahasan</h4><ul><li>Sudoku 9×9 memiliki 81 variabel X_{r,c} dengan domain awal {1..9} bagi sel kosong dan domain tunggal bagi petunjuk awal (givens).</li><li>Setiap penempatan angka d di (r, c) harus unik pada baris r, kolom c, dan subkotak 3×3 ke-b = (r // 3) * 3 + (c // 3).</li><li>Mengumpulkan daftar sel kosong (empty_cells) di awal mencegah pemindaian ulang sel yang sudah terisi.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Sudoku 9×9 adalah CSP dengan 81 variabel berdomain {1..9} dan 27 konstrain Alldiff (9 baris, 9 kolom, 9 blok 3×3) yang membentuk 810 konstrain biner unik.</p>
<h4>Rumus &amp; prosedur</h4><p>Indeks blok 3×3 (0-indexed): box(r, c) = (r // 3) * 3 + (c // 3). Tiap sel (r, c) terhubung ke tepat 20 sel tetangga berbeda (8 sebaris + 8 sekolom + 4 sisa seblok).</p>
<h4>Contoh &amp; latihan</h4><p>Pada sel (r=4, c=7), indeks bloknya adalah (4 // 3) * 3 + (7 // 3) = 1 * 3 + 2 = 5 (blok tengah-kanan, mencakup baris 3..5 dan kolom 6..8). Jika baris 4 sudah berisi {1, 3, 5, 9}, kolom 7 berisi {2, 5, 8}, dan blok 5 berisi {4, 5, 7}, maka kandidat sah untuk (4, 7) hanyalah {1..9} \ {1,2,3,4,5,7,8,9} = {6}! Latihan: Hitung koordinat sudut kiri-atas dari blok ke-7 (0-indexed) pada papan 9×9.</p>
<h4>Batas Cakupan</h4><p>Fokus pada papan 9×9; generalisasi Sudoku N×N (N = k^2) merupakan masalah NP-Complete.</p>
<h4>Keterkaitan</h4><p>Menerapkan formulasi CSP Bab 6.A ke studi kasus utama kedua buku ini, sebelum mempercepat cek kandidat dengan bitmask di 7.B. Sumber: Skiena, Algorithm Design Manual Ed. 3 (2020) §9.4; Russell & Norvig, AI: A Modern Approach Ed. 4 (2020) §6.2.</p>
<h4>Kesalahan umum</h4><p>Mengiterasi ulang 9+9+9 sel baris, kolom, dan blok pada setiap percobaan angka, sehingga konstanta waktu membengkak 27×.</p>
</details>
<details>
<summary><h3>B. Akselerasi Cek Kandidat Sudoku Memakai Tiga Array Bitmask 9-Bit</h3></summary>
<p><strong>Catatan:</strong> Mengganti pemeriksaan loop O(9) dengan operasi bitwise O(1) melalui tiga array mask: row[9], col[9], box[9].</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghitung kandidat sah sel Sudoku dalam satu operasi bitwise AND/OR/NOT.</p>
<h4>Poin bahasan</h4><ul><li>Tiga array integer 9-bit: row[r], col[c], box[b], di mana bit ke-(d-1) bernilai 1 jika angka d sudah terpakai.</li><li>Angka-angka terlarang di (r, c) adalah gabungan bit: used = row[r] | col[c] | box[b].</li><li>Kandidat sah langsung diperoleh lewat cand = (~used) & 0x1FF, lalu diekstrak satu per satu memakai p = cand & -cand.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Representasi bitmask Sudoku memampatkan status keterpakaian angka 1..9 pada tiap unit menjadi integer 9-bit (rentang 0 hingga 511 = 0x1FF).</p>
<h4>Rumus &amp; prosedur</h4><p>Toggle penempatan/pembatalan bit b = 1 << (d - 1) memakai XOR: row[r] ^= b; col[c] ^= b; box[idx] ^= b.</p>
<h4>Contoh &amp; latihan</h4><p>Misal row[4] = 100010101_2 (angka 1,3,5,9 terpakai), col[7] = 010010010_2 (2,5,8), dan box[5] = 001011000_2 (4,5,7). Operasi OR memberi used = 111011111_2. Komplemen 9-bit (~used) & 0x1FF menghasilkan 000100000_2 = 32 (bit ke-5, artinya hanya angka 6 yang legal!). Pengujian dan pemilihan kandidat selesai dalam beberapa siklus CPU. Latihan: Jika angka 6 jadi ditempatkan, tuliskan nilai biner baru row[4] setelah XOR.</p>
<h4>Batas Cakupan</h4><p>Fokus pada bitmask 9-bit untuk Sudoku 9×9; Sudoku 16×16 memakai integer 16-bit (0xFFFF).</p>
<h4>Keterkaitan</h4><p>Mengadaptasi teknik bitmask 4.C dari N-Queens ke Sudoku 7.A, lalu memadukannya dengan MRV di 7.C. Sumber: Skiena, Algorithm Design Manual Ed. 3 (2020) §9.4; Laaksonen, Competitive Programmer's Handbook (2018) §10.1.</p>
<h4>Kesalahan umum</h4><p>Menggunakan angka 1..9 langsung sebagai pergeseran bit (1 << d) dengan mask 0x1FF, sehingga bit ke-9 (512) untuk angka 9 terpotong.</p>
</details>
<details>
<summary><h3>C. Integrasi Heuristik MRV (Sel dengan Kandidat Paling Sedikit) pada Sudoku</h3></summary>
<p><strong>Catatan:</strong> Memilih sel kosong dengan bit 1 paling sedikit (popcount minimum), sehingga sel dengan satu pilihan langsung terisi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menggabungkan MRV dan bitmask 9-bit untuk memangkas simpul pencarian Sudoku hingga ribuan kali lipat.</p>
<h4>Poin bahasan</h4><ul><li>Urutan scan baris-demi-baris naif sering menebak sel dengan 5–6 kandidat di awal, memicu percabangan lebar sebelum menemukan sel buntu.</li><li>Dengan MRV, di setiap kedalaman kita memindai sel tersisa dan memilih sel dengan popcount((~(row|col|box)) & 0x1FF) terkecil.</li><li>Jika ditemukan sel kosong dengan popcount == 0, cabang langsung gugur; jika popcount == 1, sel langsung terisi secara deterministik!</li></ul>
<h4>Definisi &amp; notasi</h4><p>Heuristik MRV pada Sudoku memilih sel (r*, c*) = argmin_{(r,c) kosong} popcount(cand(r, c)), memprioritaskan sel paling terkekang terlebih dahulu.</p>
<h4>Rumus &amp; prosedur</h4><p>Trik penukaran daftar kosong O(1): tukar sel terpilih dengan elemen di posisi depth pada list empty_cells agar tidak perlu menghapus elemen di tengah array.</p>
<h4>Contoh &amp; latihan</h4><p>Pada papan Sudoku 'AI Escargot' (salah satu teka-teki tersulit), solver baris-demi-baris tanpa MRV mengunjungi ratusan ribu hingga jutaan simpul, sementara kombinasi bitmask + MRV memangkasnya menjadi beberapa ribu simpul saja (< 5 milidetik)! Bila sel A punya cand=000100100_2 (popcount 2) dan sel B punya cand=000001000_2 (popcount 1), MRV langsung memilih sel B. Latihan: Mengapa menukar posisi sel MRV dengan empty[depth] tidak merusak kebenaran saat unchoose?</p>
<h4>Batas Cakupan</h4><p>Fokus pada MRV dinamis dalam Backtracking; deduksi lanjut (X-Wing, Swordfish) dibahas singkat di 7.D.</p>
<h4>Keterkaitan</h4><p>Mengimplementasikan MRV dari 6.D di atas struktur bitmask 7.B, sebelum menambahkan deduksi Naked/Hidden Singles di 7.D. Sumber: Norvig (2006), Solving Every Sudoku Puzzle; Russell & Norvig, AI: A Modern Approach Ed. 4 (2020) §6.3.1.</p>
<h4>Kesalahan umum</h4><p>Menghitung popcount berulang tanpa mendeteksi dini sel dengan cand == 0, sehingga sel lain tetap dipindai.</p>
</details>
<details>
<summary><h3>D. Teknik Deduksi Manusia sebagai Propagasi: Naked Singles & Hidden Singles</h3></summary>
<p><strong>Catatan:</strong> Mempercepat solver dengan menerapkan dua inferensi logika Sudoku sebelum percabangan tebakan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membedakan Naked Single dan Hidden Single serta menerapkannya sebagai propagasi dalam Backtracking.</p>
<h4>Poin bahasan</h4><ul><li>Naked Single terjadi ketika sebuah sel hanya menyisakan tepat 1 kandidat sah (otomatis terdeteksi oleh MRV dengan popcount == 1).</li><li>Hidden Single terjadi ketika sebuah angka d hanya muncul sebagai kandidat di tepat 1 sel dalam suatu baris, kolom, atau blok (meski sel itu sendiri punya banyak kandidat lain!).</li><li>Menjalankan iterasi Naked & Hidden Singles secara berulang mampu menyelesaikan mayoritas Sudoku koran tanpa satu pun tebakan.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Naked Single adalah |cand(r,c)| = 1; Hidden Single pada unit U adalah kondisi |{(r,c) ∈ U : d ∈ cand(r,c)}| = 1 untuk suatu angka d ∈ {1..9}.</p>
<h4>Rumus &amp; prosedur</h4><p>Deteksi Hidden Single unit U via bitmask: track bit muncul_sekali dan muncul_lebih_dari_sekali; angka d dengan (muncul_sekali & ~muncul_dua_kali) langsung dipaksa masuk ke sel tunggalnya.</p>
<h4>Contoh &amp; latihan</h4><p>Di Baris 0, sel (0,2) punya kandidat {2, 4, 7}, sel (0,5) punya {2, 4}, dan sel (0,8) punya {2, 4}. Angka 7 tidak mungkin ada di (0,5) maupun (0,8) dan seluruh sel lain di Baris 0 sudah terisi. Meskipun (0,2) punya 3 kandidat (bukan Naked Single), angka 7 hanya muncul di (0,2) sehingga (0,2) = 7 adalah Hidden Single! Latihan: Mengapa Hidden Single sering terlewat oleh Forward Checking dan AC-3 standar?</p>
<h4>Batas Cakupan</h4><p>Fokus pada Naked Singles dan Hidden Singles (penguatan Alldiff); X-Wing/XY-Wing di luar kebutuhan solver kompetitif standar.</p>
<h4>Keterkaitan</h4><p>Menjembatani inferensi CSP 6.B–C dengan deduksi domain Sudoku 7.C, sebelum memformulasikan Exact Cover di 7.E. Sumber: Norvig (2006), Solving Every Sudoku Puzzle; Skiena, Algorithm Design Manual Ed. 3 (2020) §9.4.</p>
<h4>Kesalahan umum</h4><p>Melakukan propagasi deduksi tanpa memulihkan seluruh sel yang terisi otomatis ketika cabang tebakan gagal.</p>
</details>
<details>
<summary><h3>E. Formulasi Sudoku sebagai Masalah Exact Cover (Matriks 729 × 324)</h3></summary>
<p><strong>Catatan:</strong> Mengubah aturan Sudoku 9×9 menjadi matriks biner 0/1 seragam untuk solver Exact Cover umum.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menurunkan dimensi matriks Exact Cover Sudoku secara tepat: 729 baris pilihan dan 324 kolom konstrain.</p>
<h4>Poin bahasan</h4><ul><li>Masalah Exact Cover mencari subhimpunan baris dari matriks biner sehingga setiap kolom memiliki tepat satu angka 1.</li><li>Setiap kemungkinan penempatan (r, c, d) — 9 × 9 × 9 = 729 kemungkinan — menjadi satu baris matriks.</li><li>Empat aturan Sudoku (Cell, Row, Col, Box) masing-masing menghasilkan 81 konstrain → total 4 × 81 = 324 kolom, dan tiap baris punya tepat empat angka 1.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Exact Cover atas semesta kolom U (|U| = 324) dan keluarga baris S (|S| = 729) mencari C ⊆ S yang mempartisi U secara tepat (saling lepas dan gabungannya sama dengan U).</p>
<h4>Rumus &amp; prosedur</h4><p>4 kolom bernilai 1 untuk baris (r, c, d): [0..80]: 9r+c (Sel terisi); [81..161]: 81 + 9r+(d-1) (Angka d di baris r); [162..242]: 162 + 9c+(d-1) (Angka d di kolom c); [243..323]: 243 + 9·box(r,c)+(d-1) (Angka d di blok).</p>
<h4>Contoh &amp; latihan</h4><p>Penempatan angka d = 5 di sel (r=0, c=2, box=0) menjadi satu baris dengan tepat empat angka 1 pada kolom: (1) Cell index 0·9+2 = 2; (2) Row-Digit 81 + 0·9+4 = 85; (3) Col-Digit 162 + 2·9+4 = 184; (4) Box-Digit 243 + 0·9+4 = 247. Jika petunjuk awal sudah menetapkan (0,2)=5, kita cukup memilih baris itu dan menutup keempat kolomnya sebelum pencarian dimulai! Latihan: Hitung dimensi matriks Exact Cover untuk Sudoku berukuran 4×4.</p>
<h4>Batas Cakupan</h4><p>Fokus pada reduksi Sudoku ke Exact Cover; penyelesaian matriks (Algorithm X & DLX) dibahas di 7.F.</p>
<h4>Keterkaitan</h4><p>Menyusun representasi matriks dari konstrain 7.A sebagai masukan langsung bagi Algorithm X di 7.F. Sumber: Knuth (2000), Dancing Links (Millennial Perspectives in Computer Science); Knuth, TAOCP Vol. 4B (2022) §7.2.2.1.</p>
<h4>Kesalahan umum</h4><p>Tidak menonaktifkan baris angka lain pada sel petunjuk awal (givens), padahal hanya satu baris yang perlu tersisa atau di-cover sejak awal.</p>
</details>
<details>
<summary><h3>F. Algoritma X & Dancing Links (DLX) oleh Donald Knuth untuk Sudoku</h3></summary>
<p><strong>Catatan:</strong> Mempelajari tautan ganda toroidal (doubly-linked toroidal matrix) untuk menghapus dan memulihkan node dalam O(1).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menjelaskan operasi cover/uncover Dancing Links dan kecepatan Algorithm X + MRV pada Sudoku.</p>
<h4>Poin bahasan</h4><ul><li>Algorithm X adalah Backtracking rekursif pada matriks Exact Cover: pilih kolom c dengan jumlah 1 paling sedikit (MRV bawaan!), coba tiap baris r di kolom c, cover semua kolom yang disentuh r.</li><li>Knuth (2000) mengamati penghapusan elemen x dari doubly-linked list (L[R[x]]=L[x]; R[L[x]]=R[x]) meninggalkan pointer L[x] dan R[x] utuh.</li><li>Memulihkan x saat backtrack (uncover) cukup menjalankan R[L[x]]=x; L[R[x]]=x dalam urutan terbalik secara tepat O(1)!</li></ul>
<h4>Definisi &amp; notasi</h4><p>Dancing Links (DLX) adalah implementasi Algorithm X menggunakan matriks jarang (sparse matrix) berbasis linked-list melingkar 4-arah (L, R, U, D) dengan simpul header kolom yang menyimpan ukuran S[c].</p>
<h4>Rumus &amp; prosedur</h4><p>Cover(c): putus header c (L[R[c]]=L[c], R[L[c]]=R[c]); untuk tiap baris i ke bawah di c, putus tiap node j ke kanan dari kolomnya (U[D[j]]=U[j], D[U[j]]=D[j], S[C[j]]--). Uncover(c) membalik tepat urutan loop dan pointer.</p>
<h4>Contoh &amp; latihan</h4><p>Pada matriks kecil 3 kolom (A, B, C) dan 2 baris R1=(1,1,0), R2=(0,0,1): Algorithm X memilih kolom C (S[C]=1, terkecil!) → pilih R2 → cover(C) menghapus R2 dan kolom C. Tersisa kolom A(S=1) dan B(S=1). Pilih kolom A → pilih R1 → cover(A) dan cover(B). Header kosong -> solusi {R2, R1} ditemukan! Pada Sudoku 9×9, DLX menyelesaikan teka-teki tersulit rata-rata dalam &lt; 0,5 milidetik. Latihan: Mengapa Uncover(c) wajib menelusuri baris dari bawah ke atas dan kolom dari kiri ke kanan (kebalikan persis dari Cover)?</p>
<h4>Batas Cakupan</h4><p>Fokus pada Exact Cover dan DLX; aplikasi DLX untuk pentomino tiling diulas di Bab 11.C.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 7 dengan puncak algoritma Sudoku atas matriks 7.E, sebelum beralih ke Backtracking pada grid 2D di Bab 8.A. Sumber: Knuth (2000), Dancing Links (arXiv:cs/0011047); Knuth, TAOCP Vol. 4B (2022) §7.2.2.1.</p>
<h4>Kesalahan umum</h4><p>Melakukan Uncover searah dengan Cover, sehingga pointer ganda saling menimpa saat beberapa baris dalam satu kolom terhapus bersamaan.</p>
</details>
</details>
<details>
<summary><h2>Bab 8: Backtracking pada Grid 2D & Pencarian Jalur Papan</h2></summary>
<p><strong>Catatan:</strong> Menguasai navigasi grid dua dimensi dengan penandaan visited in-place, integrasi Trie pada Word Search, hingga heuristik Warnsdorff pada Knight's Tour.</p>
<details>
<summary><h3>A. Pola Navigasi Grid 4-Arah/8-Arah & Penandaan Visited In-Place</h3></summary>
<p><strong>Catatan:</strong> Mengelola perpindahan antarsel matriks 2D dengan vektor arah (dr, dc) dan penandaan sementara karakter di tempat.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menulis navigasi grid dengan array arah serta memulihkan karakter sel saat unchoose.</p>
<h4>Poin bahasan</h4><ul><li>Gunakan array arah konstan dr = [-1, 1, 0, 0] dan dc = [0, 0, -1, 1] untuk menghindari pengulangan 4 blok kode identik.</li><li>Alih-alih mengalokasi matriks boolean visited[R][C], karakter grid[r][c] dapat ditimpa sementara dengan sentinel '#' lalu dipulihkan saat mundur.</li><li>Berbeda dengan DFS graf biasa yang menjaga visited secara permanen, Backtracking jalur wajib membuka kembali visited saat keluar dari sel.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Navigasi jalur sederhana pada grid R × C menelusuri lintasan tanpa simpul berulang dengan memelihara invarian bahwa setiap sel berstatus '#' tepat saat ia berada di jalur aktif saat ini.</p>
<h4>Rumus &amp; prosedur</h4><p>Kompleksitas jalur sederhana dari 1 titik awal pada grid R×C (4-arah, cabang efektif ≤ 3 setelah langkah pertama): O(R · C · 3^L) untuk panjang kata/jalur L.</p>
<h4>Contoh &amp; latihan</h4><p>Grid 2×3: [['A','B','C'], ['S','F','E']], cari kata 'ABCES'. Mulai di (0,0)='A' -> simpan orig='A', set grid[0][0]='#'. Cek 4 arah: kanan (0,1)='B' cocok! Set '#' -> kanan (0,2)='C' cocok! Set '#' -> bawah (1,2)='E' cocok! Set '#' -> tidak ada 'S' di tetangga (1,2) -> unchoose (1,2)='E', (0,2)='C', (0,1)='B', (0,0)='A'. Latihan: Mengapa pencarian kata 'ABFS' berhasil pada grid di atas?</p>
<h4>Batas Cakupan</h4><p>Fokus pada pencarian jalur sederhana di grid; jarak terpendek tanpa larangan kunjungan ulang diselesaikan dengan BFS di Buku 11.</p>
<h4>Keterkaitan</h4><p>Menerapkan pola choose-explore-unchoose Bab 1.A ke ruang grid 2D, sebelum mempercepat pencarian banyak kata dengan Trie di 8.B. Sumber: Skiena, Algorithm Design Manual Ed. 3 (2020) §9.2.3; Halim dkk., Competitive Programming 4 Book 1 (2020) §3.2.</p>
<h4>Kesalahan umum</h4><p>Membiarkan penanda '#' setelah cabang gagal sehingga sel tertutup bagi lintasan valid lain.</p>
</details>
<details>
<summary><h3>B. Word Search I & II: Integrasi Backtracking Grid dengan Struktur Trie</h3></summary>
<p><strong>Catatan:</strong> Menggabungkan Backtracking grid 2D dan pohon prefiks (Trie) untuk mencari ribuan kata kamus dalam satu penelusuran papan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memangkas pencarian banyak kata secara simultan dengan menelusuri pointer simpul Trie.</p>
<h4>Poin bahasan</h4><ul><li>Menjalankan Word Search I satu per satu untuk K kata berbiaya O(K · R · C · 3^L) terlalu lambat bila K = 30.000.</li><li>Memasukkan seluruh K kata ke dalam Trie menggabungkan semua awalan bersama, sehingga papan hanya dijelajahi satu kali.</li><li>Optimasi krusial: hapus daun Trie yang kata-nya sudah ditemukan (Trie pruning) dan kosongkan is_word agar kata tidak tercatat ganda.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Integrasi Grid + Trie memelihara pasangan keadaan (r, c, node_trie): cabang ke tetangga (nr, nc) hanya diambil jika karakter grid[nr][nc] ada pada children[node_trie].</p>
<h4>Rumus &amp; prosedur</h4><p>Kompleksitas turun dari O(K · R · C · 3^L) menjadi O(∑|kata| + R · C · 3^{L_max}), dengan faktor pemangkasan sangat besar berkat shared prefix.</p>
<h4>Contoh &amp; latihan</h4><p>Kamus = ['oath', 'pea', 'eat', 'rain'] di papan 4×4. Saat berdiri di sel 'o' -> cek anak akar Trie: hanya ada cabang 'o' (menuju 'a'-'t'-'h') dan 'p', 'e', 'r'. Sel 'x' di papan bahkan tidak memulai rekursi karena tidak ada di anak akar! Begitu 'oath' ditemukan, simpul 'h' tidak punya anak lain sehingga dipangkas dari Trie sehingga kata 'oath' tak pernah dikunjungi lagi. Latihan: Apa yang terjadi jika kamus berisi ['oa', 'oath'] dan kita memutus rekursi terlalu dini setelah menemukan 'oa'?</p>
<h4>Batas Cakupan</h4><p>Fokus pada Trie + Backtracking grid; Trie umum dibahas di Buku 04/05.</p>
<h4>Keterkaitan</h4><p>Mengoptimalkan pencarian pola tunggal 8.A menjadi pencarian kamus paralel, sebelum mengkaji cakupan semua sel di 8.C. Sumber: Sedgewick & Wayne, Algorithms Ed. 4 (2011) §5.2; Skiena, Algorithm Design Manual Ed. 3 (2020) §9.3.</p>
<h4>Kesalahan umum</h4><p>Berhenti setelah menemukan kata awalan seperti 'oa', sehingga kata lanjutan 'oath' pada simpul Trie yang sama tidak ditemukan.</p>
</details>
<details>
<summary><h3>C. Rat in a Maze & Unique Paths III (Mengunjungi Semua Sel Kosong)</h3></summary>
<p><strong>Catatan:</strong> Mencari jalur yang mengunjungi tepat sekali seluruh sel kosong sebelum mencapai tujuan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghitung sel tersisa (remain) dan memakai uji konektivitas dini untuk memangkas jalan buntu pada Unique Paths III.</p>
<h4>Poin bahasan</h4><ul><li>Pada Rat in a Maze standar, setiap jalur dari (0,0) ke (N-1,N-1) dicatat; pada Unique Paths III, jalur hanya sah jika remain == 0 tepat saat tiba di sel akhir.</li><li>Jika tiba di sel akhir lebih awal (remain &gt; 0), cabang langsung dipangkas karena sel akhir tidak boleh dilewati dua kali.</li><li>Pemangkasan lanjutan: bila sel kosong terpisah menjadi dua komponen tak terhubung akibat jalur aktif (dead-end pocket), cabang pasti gagal.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Masalah Unique Paths III pada grid R × C ekuivalen dengan mencari seluruh lintasan Hamilton (Hamiltonian Path) dari simpul start ke end pada subgraf grid sel yang dapat dilalui.</p>
<h4>Rumus &amp; prosedur</h4><p>Invarian: total_walkable = 1 (start) + jumlah_sel_kosong. Syarat sampai di end: if (r, c) == end: return 1 if remain == 0 else 0.</p>
<h4>Contoh &amp; latihan</h4><p>Grid 3×4 dengan 1 rintangan di (2,3), start=(0,0), end=(2,2): terdapat 9 sel kosong biasa + 1 sel end + 1 sel start = 11 sel dapat dilalui (sehingga setelah start ditandai, tersisa remain = 10 langkah perpindahan). Jika tikus langsung berjalan (0,0)→(0,1)→(0,2)→(1,2)→(2,2)=end dengan remain=6 &gt; 0, cabang langsung dipangkas! Total lintasan Hamilton valid untuk contoh ini tepat 2. Latihan: Tunjukkan pada grid 2×3 tanpa rintangan mengapa start=(0,0) ke end=(1,0) punya tepat 1 lintasan Hamilton.</p>
<h4>Batas Cakupan</h4><p>Fokus pada grid kecil (R·C ≤ 20) dengan Backtracking; penghitungan jalur grid berarah tanpa halangan dibahas dengan DP/Kombinatorik di Buku 08.</p>
<h4>Keterkaitan</h4><p>Memperluas 8.A dengan syarat cakupan penuh grid (lintasan Hamilton grid), sebelum masuk ke papan catur Knight's Tour di 8.D. Sumber: Horowitz dkk., Fundamentals of Computer Algorithms Ed. 2 (2008) §7.5; Skiena, Algorithm Design Manual Ed. 3 (2020) §9.5.</p>
<h4>Kesalahan umum</h4><p>Tidak menghitung sel start dalam jumlah awal atau mengizinkan jalur melewati sel tujuan lalu kembali.</p>
</details>
<details>
<summary><h3>D. Knight's Tour: Pohon Pencarian Papan Catur & Heuristik Warnsdorff</h3></summary>
<p><strong>Catatan:</strong> Mencari Knight's Tour yang mengunjungi tepat sekali seluruh 64 petak dengan mengurutkan langkah berdasarkan derajat keluar minimum.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menerapkan 8 langkah kuda dan aturan Warnsdorff untuk menemukan Knight's Tour dalam waktu linear O(N^2).</p>
<h4>Poin bahasan</h4><ul><li>Kuda catur di (r, c) memiliki maksimal 8 lompatan berbentuk L: (±2, ±1) dan (±1, ±2).</li><li>Backtracking tanpa heuristik pada papan 8×8 mudah terjebak di cabang buntu berjam-jam karena kedalaman 64 dan percabangan ~3–6.</li><li>Aturan Warnsdorff (1823): selalu melompat lebih dulu ke petak sah berikutnya yang memiliki jumlah tetangga belum dikunjungi paling sedikit (onward degree minimum).</li></ul>
<h4>Definisi &amp; notasi</h4><p>Knight's Tour pada papan N × N adalah lintasan Hamilton (atau siklus Hamilton jika petak ke-N^2 dapat melompat kembali ke petak awal) pada graf langkah kuda.</p>
<h4>Rumus &amp; prosedur</h4><p>Skor Warnsdorff(nr, nc) = |{(x, y) tetangga kuda dari (nr, nc) : dalam papan dan belum dikunjungi}|. Urutkan kandidat menaik menurut skor ini.</p>
<h4>Contoh &amp; latihan</h4><p>Pada papan 5×5 mulai dari sudut (0, 0): kandidat legal pertama adalah (2, 1) dan (1, 2). Dari (2, 1) jumlah petak lanjutan legal ada 5; dari (1, 2) juga 5. Misal pilih (2, 1), lalu di antara petak menuju sudut (0, 4) vs tengah (3, 3): petak dekat tepi hanya punya derajat lanjut 2 (misal (0, 2) atau (4, 0)) sementara petak tengah punya 6–7! Warnsdorff memaksa kuda membereskan pinggiran papan terlebih dahulu sehingga menemukan solusi 64 langkah pada 8×8 nyaris tanpa mundur! Latihan: Mengapa aturan Warnsdorff secara intuitif sejalan dengan prinsip Fail-First / mencegah petak terisolasi?</p>
<h4>Batas Cakupan</h4><p>Fokus pada pencarian satu jalur dengan Warnsdorff; pembuktian eksistensi tour tertutup oleh teorema Schwenk di luar cakupan.</p>
<h4>Keterkaitan</h4><p>Menyempurnakan lintasan grid 8.C dengan heuristik derajat keluar pada papan catur, sebelum membandingkan Backtracking grid dengan DFS graf di 8.E. Sumber: Skiena, Algorithm Design Manual Ed. 3 (2020) §9.5; Conrad dkk. (1994), Discrete Applied Mathematics 50(2).</p>
<h4>Kesalahan umum</h4><p>Memilih petak berderajat lanjut 0 saat masih tersisa &gt; 1 langkah (kecuali langkah ke-N^2 terakhir) tanpa melakukan backtrack.</p>
</details>
<details>
<summary><h3>E. Island Counting vs Backtracking Jalur: Kapan Cukup DFS Graf (Buku 11)</h3></summary>
<p><strong>Catatan:</strong> Membedakan penjelajahan komponen terhubung DFS/BFS sekali kunjung dari Backtracking yang membatalkan penanda visited.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membedakan masalah grid yang cukup diselesaikan DFS/BFS graf dalam O(R·C) dari yang memerlukan Backtracking.</p>
<h4>Poin bahasan</h4><ul><li>Jika masalah hanya bertanya keterjangkauan, luas komponen (Number of Islands), atau jarak terpendek tanpa larangan mengulang jalur lain, cukup tandai visited permanen sekali untuk O(R·C).</li><li>Backtracking (dengan unchoose visited) hanya wajib ketika jawaban bergantung pada urutan kunjungan spesifik atau meminta seluruh lintasan berbeda.</li><li>Memakai Backtracking pada masalah penghitungan komponen menyebabkan kompleksitas meledak dari O(R·C) menjadi eksponensial.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Kriteria pemisah: DFS Graf (Buku 11) berorientasi pada simpul (tiap sel dikunjungi tepat 1 kali secara global, O(V + E)); Backtracking (Buku 10) berorientasi pada lintasan/keadaan (tiap sel bisa dikunjungi ulang di cabang berbeda).</p>
<h4>Rumus &amp; prosedur</h4><p>Number of Islands / Flood Fill / Shortest Path Grid: O(R · C). Word Search / Unique Paths III / Knight's Tour: O(b^{R·C}) via Backtracking.</p>
<h4>Contoh &amp; latihan</h4><p>Pada matriks 100×100 berisi seluruh angka '1': menghitung jumlah pulau (Number of Islands) dengan DFS graf hanya butuh 10.000 kunjungan sel (< 1 ms). Jika keliru melakukan unchoose visited di setiap sel, algoritma mencoba seluruh lintasan sederhana di grid 100×100 dan langsung Time Limit Exceeded! Sebaliknya, mencari kata 'HELLO' di grid yang sama wajib melakukan unchoose karena cabang gagal dari 'H' bisa memakai sel 'E' yang dibutuhkan cabang lain. Latihan: Tentukan apakah masalah 'Surrounded Regions' dan 'All Paths from Source to Target' memakai DFS graf atau Backtracking.</p>
<h4>Batas Cakupan</h4><p>Fokus pada pemilihan paradigma untuk grid; algoritma DFS/BFS graf lengkap dibahas di Buku 11.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 8 dengan batas tegas terhadap DFS Graf Buku 11, lalu beralih ke Backtracking pada graf umum di Bab 9.A. Sumber: Skiena, Algorithm Design Manual Ed. 3 (2020) §7.6 & §9.2.3; Halim dkk., Competitive Programming 4 Book 1 (2020) §3.2 & §4.2.</p>
<h4>Kesalahan umum</h4><p>Menjadikan sel visited permanen dalam pencarian lintasan kata atau jalur, sehingga jalur sah lain yang berbagi simpul perantara gagal ditemukan.</p>
</details>
</details>
<details>
<summary><h2>Bab 9: Backtracking pada Graf: Pewarnaan & Siklus Hamilton</h2></summary>
<p><strong>Catatan:</strong> Menerapkan Backtracking untuk masalah NP-Complete klasik pada graf tak-berarah maupun berarah: pewarnaan m-warna dan pencarian Siklus Hamilton.</p>
<details>
<summary><h3>A. Masalah m-Coloring Graf: Penugasan Warna Simpul & Uji Tetangga</h3></summary>
<p><strong>Catatan:</strong> Menentukan apakah simpul graf dapat diwarnai dengan maksimal m warna tanpa simpul bertetangga berwarna sama.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memformulasikan m-Coloring sebagai pohon ruang keadaan berderajat m dan menulis fungsi NextValue(k).</p>
<h4>Poin bahasan</h4><ul><li>Variabel keputusan x[1..n] menyimpan nomor warna {1..m} bagi setiap simpul 1..n.</li><li>Pada langkah ke-k, warna c hanya layak jika tidak ada tetangga j &lt; k (atau tetangga yang sudah diwarnai) yang memiliki x[j] == c.</li><li>Jika m = 2, masalah 2-Coloring (graf bipartit) tidak butuh Backtracking dan cukup diselesaikan O(V + E) dengan BFS/DFS (Buku 11); Backtracking dibutuhkan untuk m ≥ 3.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Masalah m-Coloring pada graf G = (V, E) mencari fungsi c: V → {1, ..., m} sehingga untuk setiap sisi (u, v) ∈ E berlaku c(u) ≠ c(v).</p>
<h4>Rumus &amp; prosedur</h4><p>Kompleksitas kasus terburuk m-Coloring: O(n · m^n) atau lebih ketat O(m^n) bila dioptimalkan; dengan pruning tetangga, hanya cabang warna legal yang dieksplorasi.</p>
<h4>Contoh &amp; latihan</h4><p>Graf 4 simpul dengan sisi (1,2), (2,3), (3,4), (4,1), (1,3) (dua segitiga menempel di diagonal 1-3) dengan m = 3 warna {1, 2, 3}. Simpul 1=1 -> simpul 2 coba 1 (tabrak 1), pilih 2 -> simpul 3 coba 1 (tabrak 1), coba 2 (tabrak 2), pilih 3 -> simpul 4 coba 1 (tabrak 1), pilih 2 (aman terhadap tetangga 1 dan 3!). Solusi [1, 2, 3, 2]! Jika dicoba m = 2, simpul 3 langsung buntu karena bertetangga dengan 1 dan 2. Latihan: Tentukan banyaknya solusi berbeda untuk graf C_4 (siklus 4 simpul) dengan m = 3.</p>
<h4>Batas Cakupan</h4><p>Fokus pada Backtracking eksak untuk m ≥ 3; pemeriksaan graf bipartit (m = 2) dalam waktu linear dibahas di Buku 11.</p>
<h4>Keterkaitan</h4><p>Menindaklanjuti kerangka pewarnaan peta CSP Bab 6.A secara algoritmik, sebelum memangkas simetri permutasi warna di 9.B. Sumber: Horowitz dkk., Fundamentals of Computer Algorithms Ed. 2 (2008) §7.4; Cormen dkk., Intro. Algorithms Ed. 4 (2022) §34.5.3.</p>
<h4>Kesalahan umum</h4><p>Menjalankan Backtracking eksponensial untuk m = 2, padahal pengecekan bipartit cukup O(V + E).</p>
</details>
<details>
<summary><h3>B. Pemangkasan Simetri Warna & Bilangan Kromatik pada m-Coloring</h3></summary>
<p><strong>Catatan:</strong> Menghapus duplikasi permutasi label warna (m!) dan mencari bilangan kromatik χ(G) lewat pencarian bertahap atau batas atas.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memangkas faktor m! pada m-Coloring dan mengurutkan simpul menurut derajat (Welsh-Powell) untuk mempercepat pencarian.</p>
<h4>Poin bahasan</h4><ul><li>Karena label warna bersifat simetris, simpul ke-1 selalu boleh dikunci ke warna 1, dan simpul ke-k hanya perlu mencoba warna 1 .. min(m, max_warna_terpakai + 1).</li><li>Mengurutkan simpul dari derajat tertinggi (atau memakai aturan saturasi DSATUR) memangkas cabang gagal jauh lebih awal.</li><li>Bilangan kromatik χ(G) adalah nilai m terkecil yang menghasilkan penugasan sah, dibatasi bawah oleh ukuran clique terbesar ω(G).</li></ul>
<h4>Definisi &amp; notasi</h4><p>Bilangan kromatik χ(G) adalah jumlah warna minimum yang diperlukan untuk mewarnai graf G secara valid. Pemangkasan simetri membatasi pilihan di simpul k pada {1, ..., min(m, used_colors + 1)}.</p>
<h4>Rumus &amp; prosedur</h4><p>Pengurangan percabangan simetri awal: alih-alih m! cara menukar label warna, hanya 1 wakil kanonik yang dieksplorasi (menghemat hingga 6× untuk m=3 dan 24× untuk m=4).</p>
<h4>Contoh &amp; latihan</h4><p>Pada graf lengkap K_3 (segitiga 1-2-3) dengan m = 4 warna: tanpa pemangkasan simetri, solver mencoba 4 × 3 × 2 = 24 penugasan berbeda. Dengan syarat hanya boleh memakai warna paling besar (used_colors + 1): simpul 1 wajib pakai warna 1 (1 cabang), simpul 2 hanya boleh coba warna 1 atau 2 (pakai 2, 1 cabang), simpul 3 hanya boleh coba 1, 2, atau 3 (pakai 3, 1 cabang)! Total langsung 1 solusi kanonik [1, 2, 3] tanpa mencoba warna ke-4 sama sekali! Latihan: Hitung penghematan cabang pada graf lintasan P_4 untuk m = 4.</p>
<h4>Batas Cakupan</h4><p>Fokus pada pemangkasan simetri dan estimasi χ(G) skala kecil; heuristik graf besar di luar cakupan.</p>
<h4>Keterkaitan</h4><p>Menerapkan Symmetry Breaking 3.B dan Fail-First 3.C ke algoritma 9.A, sebelum beralih ke Siklus Hamilton di 9.C. Sumber: Horowitz dkk., Fundamentals of Computer Algorithms Ed. 2 (2008) §7.4; Brélaz (1979), Communications of the ACM 22(4).</p>
<h4>Kesalahan umum</h4><p>Menggunakan batas max_warna_terpakai + 1 tanpa mereset atau meneruskan nilai max_warna_terpakai yang benar saat mundur.</p>
</details>
<details>
<summary><h3>C. Siklus Hamilton (Hamiltonian Cycle) & Lintasan Hamilton Berbasis Backtracking</h3></summary>
<p><strong>Catatan:</strong> Mencari siklus yang mengunjungi tepat sekali seluruh n simpul graf lalu kembali ke simpul awal.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menulis NextValue(k) untuk Siklus Hamilton dan memahami syarat sisi penutup ke simpul asal.</p>
<h4>Poin bahasan</h4><ul><li>Karena siklus bisa dimulai dari simpul mana saja, kita selalu mengunci x[0] = simpul 0 untuk membuang simetri rotasi faktor n.</li><li>Pada langkah k (1 ≤ k ≤ n - 1), simpul kandidat v harus: (a) bertetangga dengan x[k-1], dan (b) belum ada di x[0..k-1].</li><li>Khusus di langkah terakhir k = n - 1, simpul x[n-1] juga wajib memiliki sisi kembali ke x[0] agar membentuk siklus tertutup.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Siklus Hamilton pada graf G = (V, E) (|V| = n) adalah permutasi simpul (x_0, x_1, ..., x_{n-1}) dengan x_0 = 0, setiap (x_i, x_{i+1}) ∈ E untuk 0 ≤ i ≤ n - 2, dan (x_{n-1}, x_0) ∈ E.</p>
<h4>Rumus &amp; prosedur</h4><p>Kompleksitas Backtracking: O((n - 1)!) pada kasus terburuk graf hampir lengkap tanpa siklus; jauh lebih kecil pada graf jarang berderajat rendah.</p>
<h4>Contoh &amp; latihan</h4><p>Graf 5 simpul {0,1,2,3,4} dengan sisi (0,1), (1,2), (2,3), (3,4), (4,0), (1,3), (1,4). Kunci x[0]=0. Langkah 1: pilih 1 (ada sisi 0-1). Langkah 2: coba tetangga 1 yang belum dikunjungi yaitu {2, 3, 4}: coba 2 -> langkah 3 dari 2 hanya ke 3 -> langkah 4 dari 3 ke 4 -> cek penutup (4,0) ∈ E (ada!). Solusi: 0-1-2-3-4-0! Jika di langkah 2 memilih 3 -> ke 2 (buntu karena 2 hanya bertetangga dengan 1 dan 3 yang sudah dikunjungi!). Latihan: Temukan satu Siklus Hamilton lain dengan arah berlawanan dari contoh di atas.</p>
<h4>Batas Cakupan</h4><p>Fokus pada Backtracking eksak; Held-Karp Bitmask DP O(n^2 · 2^n) untuk graf berbobot (TSP) dibahas di Buku 08.</p>
<h4>Keterkaitan</h4><p>Memperluas pencarian lintasan 8.C ke graf umum, sebelum menambahkan deteksi jalan buntu dini di 9.D. Sumber: Horowitz dkk., Fundamentals of Computer Algorithms Ed. 2 (2008) §7.5; Cormen dkk., Intro. Algorithms Ed. 4 (2022) §34.5.2.</p>
<h4>Kesalahan umum</h4><p>Mencoba semua n simpul sebagai titik awal x[0] untuk Siklus Hamilton, sehingga siklus yang sama dicari hingga n×.</p>
</details>
<details>
<summary><h3>D. Pemangkasan Derajat & Jembatan (Dead-End Detection) pada Siklus Hamilton</h3></summary>
<p><strong>Catatan:</strong> Mempercepat pencarian Siklus Hamilton dengan mendeteksi simpul belum dikunjungi yang terisolasi atau hanya memiliki ≤ 1 jalan keluar.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menerapkan uji derajat sisa dan deteksi sederhana titik potong/jembatan untuk memangkas cabang buntu Siklus Hamilton.</p>
<h4>Poin bahasan</h4><ul><li>Pra-cek instan: jika ada simpul berderajat &lt; 2 pada graf tak-berarah (n ≥ 3), Siklus Hamilton mustahil ada.</li><li>Selama pencarian, tiap simpul belum dikunjungi v ≠ x[0] harus masih memiliki minimal 2 tetangga aktif (atau terhubung ke ujung jalur/asal), jika tinggal 0 atau 1 (dan bukan penutup langsung), cabang gagal!</li><li>Pada graf tak-berarah, memaksa arah langkah pertama (tetangga lebih kecil di x[1] &lt; x[n-1]) memangkas simetri pembalikan siklus sebesar 2×.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Dead-End Detection pada posisi x[k] memeriksa apakah terdapat simpul belum dikunjungi w yang kehilangan keterhubungan atau menyisakan derajat sisa &lt; 2 terhadap subgraf yang masih aktif.</p>
<h4>Rumus &amp; prosedur</h4><p>Syarat wajib simpul sisa w ∉ jalur_aktif: sisa_tetangga_belum_dikunjungi(w) + [1 jika bertetangga dengan x[k]] + [1 jika bertetangga dengan x[0]] ≥ 2.</p>
<h4>Contoh &amp; latihan</h4><p>Pada contoh 9.C, jika dari 0→1 lalu kita melompat ke 4, maka tetangga 2 hanyalah {1, 3}. Karena 1 sudah dikunjungi, simpul 2 kini hanya terhubung ke 3 (derajat sisa = 1, dan 2 tidak bertetangga dengan x[k]=4 maupun x[0]=0!). Simpul 2 tidak akan pernah bisa dimasuki sekaligus ditinggalkan dalam siklus! Cabang 0→1→4 langsung dipangkas seketika tanpa melangkah ke 3! Latihan: Mengapa syarat x[1] &lt; x[n-1] aman untuk memangkas separuh cabang pada graf tak-berarah?</p>
<h4>Batas Cakupan</h4><p>Fokus pada pemangkasan lokal derajat sisa dalam Backtracking; deteksi jembatan Tarjan O(V + E) dibahas di Buku 11.</p>
<h4>Keterkaitan</h4><p>Menyempurnakan algoritma dasar 9.C dengan pruning topologis, sebelum mengontraskannya dengan Siklus Euler di 9.E. Sumber: Rubin (1974), Journal of the ACM 21(4); Skiena, Algorithm Design Manual Ed. 3 (2020) §9.3 & §18.5.</p>
<h4>Kesalahan umum</h4><p>Menerapkan syarat x[1] &lt; x[n-1] pada graf berarah, meskipun lintasan terbalik belum tentu memiliki sisi berarahnya.</p>
</details>
<details>
<summary><h3>E. Perbandingan Kompleksitas Siklus Hamilton (NP-Complete) vs Siklus Euler (Buku 11)</h3></summary>
<p><strong>Catatan:</strong> Membedakan kunjungan tepat sekali ke tiap simpul (Hamilton) dari lintasan tepat sekali pada tiap sisi (Euler).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menjelaskan bahwa Siklus Euler dapat diselesaikan dalam O(V + E), sedangkan Siklus Hamilton bersifat NP-Complete.</p>
<h4>Poin bahasan</h4><ul><li>Siklus Euler mensyaratkan tiap SISI dikunjungi tepat sekali (boleh mengulang simpul); syarat perlu dan cukupnya lokal: graf terhubung dan semua simpul berderajat genap.</li><li>Siklus Hamilton mensyaratkan tiap SIMPUL dikunjungi tepat sekali (boleh melewati sisi); tidak ada karakterisasi lokal berwaktu polinomial yang diketahui (NP-Complete).</li><li>Algoritma Hierholzer untuk Siklus Euler berjalan linear O(E) di Buku 11 tanpa Backtracking.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Siklus Euler melintasi setiap e ∈ E tepat satu kali (kelas P, O(V + E)), sedangkan Siklus Hamilton melintasi setiap v ∈ V tepat satu kali (NP-Complete, eksponensial).</p>
<h4>Rumus &amp; prosedur</h4><p>Uji Euler tak-berarah: terhubung ∧ (∀v ∈ V, deg(v) mod 2 == 0). Uji Hamilton: NP-Complete (reduksi dari 3-SAT / Vertex Cover).</p>
<h4>Contoh &amp; latihan</h4><p>Graf lengkap K_4 (4 simpul, semua simpul bertetangga satu sama lain): derajat tiap simpul adalah 3 (ganjil) → TIDAK memiliki Siklus Euler! Namun K_4 sangat mudah memiliki Siklus Hamilton (misal 0-1-2-3-0). Sebaliknya, graf 'dasi kupu-kupu' (dua segitiga bertemu di satu simpul tengah bersama, 5 simpul 6 sisi): semua derajatnya genap (2 atau 4) → PUNYA Siklus Euler, tetapi TIDAK punya Siklus Hamilton karena simpul tengah harus dilewati dua kali! Latihan: Berikan contoh graf berderajat semua genap namun tak punya Siklus Hamilton.</p>
<h4>Batas Cakupan</h4><p>Fokus pada perbandingan kompleksitas dan karakterisasi; implementasi Hierholzer untuk Eulerian Circuit dibahas di Buku 11.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 9 sekaligus mempertegas batas dengan algoritma graf polinomial Buku 11, sebelum masuk ke manipulasi string kombinatorial di Bab 10.A. Sumber: Cormen dkk., Intro. Algorithms Ed. 4 (2022) §34.5.2 & Bab 20 Soal; Skiena, Algorithm Design Manual Ed. 3 (2020) §18.4–§18.5.</p>
<h4>Kesalahan umum</h4><p>Menganggap kondisi Euler menjamin Siklus Hamilton atau mencari Siklus Euler dengan Backtracking eksponensial.</p>
</details>
</details>
<details>
<summary><h2>Bab 10: String, Ekspresi, & Parsing Kombinatorial</h2></summary>
<p><strong>Catatan:</strong> Mengaplikasikan Backtracking terstruktur pada pembangkitan kurung seimbang, segmentasi IP, kombinasi tombol, evaluasi ekspresi, dan penyuntingan string minimum.</p>
<details>
<summary><h3>A. Generate Parentheses: Konstrain Keseimbangan Kurung Buka-Tutup</h3></summary>
<p><strong>Catatan:</strong> Membangkitkan semua string kurung valid berukuran 2n (Bilangan Catalan) dengan menjaga jumlah tutup ≤ buka pada setiap cabang.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memelihara penghitung (open, close) untuk menghasilkan tepat C_n string valid tanpa penyaringan.</p>
<h4>Poin bahasan</h4><ul><li>Dari 2^{2n} string biner '(' dan ')', hanya himpunan bagian berukuran Bilangan Catalan C_n = C(2n, n)/(n+1) yang seimbang.</li><li>Aturan cabang: boleh tambah '(' selama open &lt; n; boleh tambah ')' selama close &lt; open.</li><li>Karena setiap cabang selalu dijamin bisa dilengkapi menjadi solusi valid, faktor pemborosan (dead branches) tepat 0!</li></ul>
<h4>Definisi &amp; notasi</h4><p>String kurung seimbang sepanjang 2n adalah barisan dari {'(', ')'}^{2n} yang pada setiap prefiks memiliki jumlah '(' ≥ jumlah ')', dan pada akhir string berjumlah tepat n masing-masing.</p>
<h4>Rumus &amp; prosedur</h4><p>Jumlah solusi adalah Bilangan Catalan C_n = (1/(n+1)) · C(2n, n) ≈ 4^n / (n^{3/2}√π). Kompleksitas waktu O(n · C_n).</p>
<h4>Contoh &amp; latihan</h4><p>Untuk n = 3 (C_3 = 5): mulai ('', 0, 0). Buka -> '(((' (open=3, tidak bisa tambah '(' lagi) -> tutup 3× -> '((()))'. Mundur ke '((' -> tutup -> '(()' (open=2, close=1) -> buka -> '(()(' -> tutup 2× -> '(()())'; atau dari '(()' tutup lagi -> '(())' -> buka & tutup -> '(())()'. Cabang berikutnya dari '(' menghasilkan '()(())' dan '()()()'. Total tepat 5 string tanpa satu pun cabang buntu! Latihan: Hitung C_4 dan tuliskan 3 string pertama urutan leksikografisnya.</p>
<h4>Batas Cakupan</h4><p>Fokus pada pembangkitan semua string kurung valid; penghitungan C_n cukup dengan rumus/DP di Buku 08.</p>
<h4>Keterkaitan</h4><p>Mengawali Bab 10 dengan pembangkitan string bebas cabang buntu, sebelum masuk ke segmentasi string berbatas panjang di 10.B. Sumber: Laaksonen, Competitive Programmer's Handbook (2018) §5.3; Cormen dkk., Intro. Algorithms Ed. 4 (2022) §14.4 Soal.</p>
<h4>Kesalahan umum</h4><p>Membangkitkan semua 2^{2n} string sebelum memvalidasinya dengan stack di daun, sehingga waktu yang terpakai jauh melampaui C_n.</p>
</details>
<details>
<summary><h3>B. Restore IP Addresses & Pemecahan String Berbatas Segmen</h3></summary>
<p><strong>Catatan:</strong> Mempartisi digit menjadi 4 oktet IPv4 valid dengan memangkas panjang segmen (1..3), nilai maksimum 255, dan leading zero.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Merumuskan tiga syarat validasi oktet dan memangkas cabang berdasarkan sisa panjang string dan segmen.</p>
<h4>Poin bahasan</h4><ul><li>Setiap alamat IPv4 memiliki tepat 4 segmen, masing-masing sepanjang 1 sampai 3 digit dengan nilai integer ∈ [0, 255].</li><li>Aturan leading zero: segmen sepanjang &gt; 1 digit dilarang diawali karakter '0' (misal '01' tidak sah, tetapi '0' sah).</li><li>Pemangkasan panjang sisa: jika sisa panjang string rem &lt; sisa_segmen atau rem &gt; 3 × sisa_segmen, cabang langsung gugur.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Restore IP Addresses mencari seluruh partisi string digit S menjadi 4 sub-string (s_1, s_2, s_3, s_4) di mana tiap s_k memenuhi 1 ≤ |s_k| ≤ 3, int(s_k) ≤ 255, dan (|s_k| == 1 atau s_k[0] ≠ '0').</p>
<h4>Rumus &amp; prosedur</h4><p>Batas percabangan sangat kecil: maksimal 3^4 = 81 daun terlepas dari panjang string awal (karena S valid pasti berpanjang 4 ≤ |S| ≤ 12).</p>
<h4>Contoh &amp; latihan</h4><p>Input S = '25525511135' (panjang 11). Segmen 1 bisa '2' (sisa 10 &gt; 3×3=9 -> pangkas!), '25' (sisa 9 ≤ 9, sah!), atau '255' (sisa 8, sah!). Dari '25': segmen 2 tidak bisa '5' (sisa 8 &gt; 6), tidak bisa '52' (sisa 7 &gt; 6), wajib '525' (> 255 -> pangkas!). Jadi cabang '25' mati total! Dari '255': segmen 2 coba '255' (sisa 5) -> segmen 3 coba '11' -> segmen 4 '135' -> '255.255.11.135'; atau segmen 3 '111' -> segmen 4 '35' -> '255.255.111.35'! Latihan: Telusuri semua IP sah dari '101023'.</p>
<h4>Batas Cakupan</h4><p>Fokus pada partisi dengan jumlah segmen tetap (IPv4); partisi palindrom dengan segmen bebas dibahas di Bab 5.D.</p>
<h4>Keterkaitan</h4><p>Menerapkan pola partisi 5.D pada validasi sintaks IPv4, lalu membandingkannya dengan produk Kartesius pemetaan digit di 10.C. Sumber: Skiena, Algorithm Design Manual Ed. 3 (2020) §9.2; Halim dkk., Competitive Programming 4 Book 1 (2020) §3.2.</p>
<h4>Kesalahan umum</h4><p>Mengabaikan aturan leading zero sehingga menghasilkan alamat tak valid seperti '192.168.01.1' atau menerima '00'.</p>
</details>
<details>
<summary><h3>C. Letter Combinations & Pemetaan Telepon T9 (Produk Kartesius Terkendali)</h3></summary>
<p><strong>Catatan:</strong> Membangkitkan produk Kartesius himpunan karakter tiap digit dan menyaring kombinasinya dengan kamus (T9 predictive text).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memetakan kombinasi posisi tetap ke pohon produk Kartesius dan memangkasnya dengan Trie kamus.</p>
<h4>Poin bahasan</h4><ul><li>Setiap digit pada indeks i memilih tepat 1 karakter dari daftar mapping[digits[i]] (panjang 3 atau 4 huruf).</li><li>Berbeda dengan kombinasi subset, ukuran kedalaman selalu tepat sama dengan len(digits) sehingga hanya daun pada i == n yang dicatat.</li><li>Pada sistem T9 nyata, integrasi dengan Trie memangkas cabang kombinasi huruf yang bukan merupakan awalan kata kamus mana pun.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Untuk barisan digit d_0 d_1 ... d_{n-1}, himpunan kombinasinya adalah produk Kartesius L(d_0) × L(d_1) × ... × L(d_{n-1}) berukuran ∏ |L(d_i)|.</p>
<h4>Rumus &amp; prosedur</h4><p>Kompleksitas waktu dan ruang: O(n · 4^n) di mana 4 adalah jumlah huruf maksimum pada digit '7' ('pqrs') dan '9' ('wxyz').</p>
<h4>Contoh &amp; latihan</h4><p>Input digits = '23' ('2'→'abc', '3'→'def'). Pohon berakar bercabang 3 di kedalaman 0 ('a', 'b', 'c') dan 3 lagi di kedalaman 1 → 3 × 3 = 9 kombinasi: ['ad','ae','af','bd','be','bf','cd','ce','cf']. Jika disaring kamus T9 yang hanya memuat {'be', 'bed', 'cat'}, maka di kedalaman 0 cabang 'a' langsung dipangkas sebelum menyentuh digit '3' karena tidak ada kata di kamus berawalan 'a'! Latihan: Hitung jumlah total kombinasi untuk '79' tanpa kamus.</p>
<h4>Batas Cakupan</h4><p>Fokus pada produk Kartesius berurutan; operator aritmetika di antara digit dibahas di 10.D.</p>
<h4>Keterkaitan</h4><p>Menjembatani segmentasi string 10.B dengan penyisipan operator aritmetika 10.D. Sumber: Sedgewick & Wayne, Algorithms Ed. 4 (2011) §5.2; Skiena, Algorithm Design Manual Ed. 3 (2020) §9.2.</p>
<h4>Kesalahan umum</h4><p>Mengembalikan [''] untuk input string kosong '' alih-alih list kosong [] sesuai kontrak umum fungsi.</p>
</details>
<details>
<summary><h3>D. Expression Add Operators: Evaluasi Precedence Perkalian saat Backtracking</h3></summary>
<p><strong>Catatan:</strong> Menyisipkan operator +, -, * di antara digit dan mengevaluasi ekspresi bertahap tanpa membangun ulang parser.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Melacak nilai terakhir (prev_operand) agar perkalian '*' dapat membatalkan penjumlahan sebelumnya dalam O(1).</p>
<h4>Poin bahasan</h4><ul><li>Di antara dua potongan angka, terdapat 3 pilihan operator (+, -, *) ditambah kemungkinan menggabungkan digit (multi-digit operand) asal tanpa leading zero.</li><li>Operator '+' dan '-' langsung memperbarui nilai berjalan (eval + cur, prev = cur), namun '*' punya precedence lebih tinggi!</li><li>Untuk mengevaluasi '*' seketika di tengah Backtracking, batalkan prev terakhir lalu tambahkan hasil kali: eval_baru = (eval - prev) + (prev * cur), dengan prev_baru = prev * cur!</li></ul>
<h4>Definisi &amp; notasi</h4><p>Ekspresi beroperator mengevaluasi barisan token secara on-the-fly dengan membawa state (idx, eval_sejauh_ini, prev_suku) di setiap langkah rekursi.</p>
<h4>Rumus &amp; prosedur</h4><p>Transisi perkalian '*': eval' = eval - prev + (prev * cur); prev' = prev * cur. Kompleksitas kasus terburuk O(n · 4^n) (4 pilihan antar digit: gabung, +, -, *).</p>
<h4>Contoh &amp; latihan</h4><p>Input num = '232', target = 8. Ambil '2' (eval=2, prev=2). Tambah '+' dan '3' → ekspresi '2+3': eval=5, prev=3. Sekarang coba '*' dengan '2': karena 2+3*2 harus bernilai 2+6 = 8 (bukan 5*2=10!), rumus menghitung eval' = (5 - 3) + (3 * 2) = 2 + 6 = 8, dengan prev' = 6! Jika ada '*4' lagi sesudahnya: eval'' = (8 - 6) + (6 * 4) = 26! Latihan: Lacak nilai (eval, prev) untuk ekspresi '1+2*3*4-5'.</p>
<h4>Batas Cakupan</h4><p>Fokus pada operator +, -, * ber-precedence; ekspresi umum berkurung dievaluasi dengan Shunting-Yard di Buku 04/05.</p>
<h4>Keterkaitan</h4><p>Meningkatkan penyisipan pemisah 10.B–C dengan evaluasi aritmetika on-the-fly, sebelum menutup bab pada Remove Invalid Parentheses di 10.E. Sumber: Skiena, Algorithm Design Manual Ed. 3 (2020) §9.2; Knuth, TAOCP Vol. 4A (2011) §7.2.</p>
<h4>Kesalahan umum</h4><p>Tidak memperbarui prev menjadi prev * cur saat menerapkan rumus perkalian, sehingga perkalian berantai seperti 2+3*4*5 salah dihitung.</p>
</details>
<details>
<summary><h3>E. Remove Invalid Parentheses: Menghitung Kuota Hapus Minimum (BFS vs DFS)</h3></summary>
<p><strong>Catatan:</strong> Menghapus jumlah minimum tanda kurung tak valid agar string seimbang melalui kuota hapus awal dan Backtracking.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghitung kuota (left_rem, right_rem) dalam O(n), lalu membangkitkan semua hasil unik dengan Backtracking.</p>
<h4>Poin bahasan</h4><ul><li>Sebelum Backtracking, pindai string satu kali untuk menghitung tepat berapa '(' berlebih (left_rem) dan ')' berlebih (right_rem) yang wajib dibuang.</li><li>Backtracking hanya membuang '(' jika left_rem &gt; 0 dan membuang ')' jika right_rem &gt; 0, plus melacak selisih kurung aktif (pair) agar ')' tak melebihi '('.</li><li>Pendekatan DFS berkuota jauh lebih hemat memori (O(n)) dibanding BFS level-by-level (O(2^n) antrean string) dan menghindari karakter duplikat berurutan.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Pra-komputasi kuota hapus: untuk tiap karakter s[i], jika '(': l++; jika ')': jika l &gt; 0 maka l--, else r++. Nilai (l, r) tepat merupakan jumlah minimum karakter yang harus dihapus.</p>
<h4>Rumus &amp; prosedur</h4><p>Aturan anti-duplikat saat menghapus: bila banyak '(' berurutan, cukup izinkan penghapusan pada kemunculan pertama atau lakukan deduplikasi berurutan; kompleksitas waktu O(2^n).</p>
<h4>Contoh &amp; latihan</h4><p>Input '()())()'. Pindai awal: '('→l=1; ')'→l=0; '('→l=1; ')'→l=0; ')'→r=1; '('→l=1; ')'→l=0. Jadi kuota wajib: left_rem = 0, right_rem = 1! Artinya tepat satu ')' harus dibuang dan tidak ada '(' yang boleh dibuang. Membuang ')' di indeks 1 menghasilkan '(())()'; membuang ')' di indeks 3 atau 4 sama-sama menghasilkan '()()()' (cukup ambil satu!). Latihan: Hitung (left_rem, right_rem) untuk string ')(()('. </p>
<h4>Batas Cakupan</h4><p>Fokus pada pembangkitan semua hasil unik dengan kuota minimum; panjang/jumlah hapus minimum saja cukup dihitung dengan loop O(n), tanpa Backtracking.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 10 dengan kombinasi teknik kurung 10.A dan deduplikasi 2.D, sebelum memasuki puzzle klasik di Bab 11.A. Sumber: Laaksonen, Competitive Programmer's Handbook (2018) §5.4; Skiena, Algorithm Design Manual Ed. 3 (2020) §9.3.</p>
<h4>Kesalahan umum</h4><p>Menggunakan BFS tanpa visited set sehingga string yang sama berulang kali masuk antrean dan menyebabkan kehabisan memori.</p>
</details>
</details>
<details>
<summary><h2>Bab 11: Puzzle Klasik, Cryptarithmetic, & Crossword Filling</h2></summary>
<p><strong>Catatan:</strong> Memecahkan teka-teki logika terkenal (Cryptarithmetic, Crossword, Polyomino, Matchsticks) melalui pemodelan konstrain dan urutan evaluasi cerdas.</p>
<details>
<summary><h3>A. Cryptarithmetic (SEND + MORE = MONEY): Penugasan Digit Unik & Carry Kolom</h3></summary>
<p><strong>Catatan:</strong> Memecahkan persamaan aritmetika huruf dengan menjumlahkan kolom dari kanan ke kiri (LSB ke MSB).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memangkas ruang 10! penugasan huruf menjadi beberapa puluh langkah dengan carry per kolom.</p>
<h4>Poin bahasan</h4><ul><li>Mencoba semua permutasi 8–10 huruf ke digit {0..9} baru memeriksa jumlah di akhir memakan waktu hingga 10! = 3.628.800 langkah.</li><li>Dengan memproses kolom dari kanan ke kiri (satuan, puluhan, ratusan, ...), setiap kolom k langsung menentukan digit hasil dan carry c_{k+1} = ⌊jumlah/10⌋!</li><li>Konstrain tambahan wajib: huruf paling depan tiap kata (leading letters seperti S dan M) tidak boleh bernilai 0.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Cryptarithmetic adalah CSP penugasan injektif huruf → {0..9} yang memenuhi persamaan aritmetika kolom: (a_k + b_k + c_k) mod 10 = res_k dan c_{k+1} = ⌊(a_k + b_k + c_k) / 10⌋.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk SEND + MORE = MONEY: karena panjang hasil 5 digit dari penjumlahan dua angka 4 digit, carry ke kolom paling kiri memaksa M = 1 segera, lalu S ∈ {8, 9} dan O = 0!</p>
<h4>Contoh &amp; latihan</h4><p>Kolom paling kiri: S + M + c_3 = 10·M + O. Karena c_3 ≤ 1 dan M ≥ 1, maka M = 1! Lalu 10 + O = S + 1 + c_3 ≤ 9 + 1 + 1 = 11 ⇒ O ∈ {0, 1}. Karena 1 sudah dipakai M, wajib O = 0 dan S ∈ {8, 9}. Melanjutkan kolom kanan ke kiri (D+E=Y+10c_1, N+R+c_1=E+10c_2, E+0+c_2=N+10c_3) memaksa E+1=N (c_2=1) dan menghasilkan solusi tunggal: 9567 + 1085 = 10652! Latihan: Tentukan nilai maksimum yang mungkin untuk huruf awal hasil pada penjumlahan dua bilangan 3-digit.</p>
<h4>Batas Cakupan</h4><p>Fokus pada teka-teki penjumlahan verbal; sistem persamaan linear umum diselesaikan dengan eliminasi Gauss (Buku 01/Matematika).</p>
<h4>Keterkaitan</h4><p>Menerapkan CSP Bab 6 dan Fail-First Bab 3.C pada domain digit, sebelum membahas penempatan kata di Crossword pada 11.B. Sumber: Russell & Norvig, AI: A Modern Approach Ed. 4 (2020) §6.1.2; Horowitz dkk., Fundamentals of Computer Algorithms Ed. 2 (2008) Bab 7.</p>
<h4>Kesalahan umum</h4><p>Membolehkan leading letter bernilai 0 atau tidak memeriksa bentrokan digit hasil kolom dengan huruf lain.</p>
</details>
<details>
<summary><h3>B. Pemecahan Teka-Teki Silang (Crossword Puzzle): Slot Horizontal-Vertikal</h3></summary>
<p><strong>Catatan:</strong> Mengisi grid teka-teki silang dari kamus dengan memperlakukan setiap slot kata sebagai variabel CSP.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memodelkan persimpangan huruf (intersections) pada Crossword agar cabang yang tidak cocok segera gugur.</p>
<h4>Poin bahasan</h4><ul><li>Alih-alih mengisi per huruf, jadikan setiap slot kata (Across/Down) berpanjang L sebagai satu variabel yang domainnya adalah kata kamus berpanjang L.</li><li>Konstrain persimpangan antara slot horizontal H dan vertikal V di sel (r, c) adalah kesamaan huruf: H[c - c_H] == V[r - r_V].</li><li>Mengisi slot yang paling panjang atau paling banyak berpersimpangan lebih dulu (MRV + Degree) memotong ribuan cabang salah.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Crossword CSP memiliki variabel berupa slot kata S_1..S_k, domain D_i = {w ∈ Kamus : |w| == len(S_i)}, dan konstrain biner kesamaan karakter pada setiap sel persimpangan.</p>
<h4>Rumus &amp; prosedur</h4><p>Pra-indeks kamus menurut (panjang, posisi, huruf) memungkinkan penarikan daftar kandidat kata yang cocok dengan huruf silang terisi dalam O(1).</p>
<h4>Contoh &amp; latihan</h4><p>Grid 3×3 berbentuk '+' dengan slot horizontal H1 (baris 1, panjang 3) dan vertikal V1 (kolom 1, panjang 3) bersimpangan di (1, 1); kamus = ['CAT', 'DOG', 'CAR', 'BAT']. Jika H1 diisi 'CAT', huruf tengahnya 'A'. Saat mengisi V1, huruf tengahnya wajib 'A': 'DOG' langsung ditolak, 'BAT' dan 'CAR' lolos! Jika setiap kata hanya boleh dipakai sekali, 'CAT' dihapus dari domain sementara. Latihan: Mengapa lebih baik menjadikan slot kata sebagai variabel daripada tiap sel huruf sebagai variabel?</p>
<h4>Batas Cakupan</h4><p>Fokus pada pengisian grid menggunakan kamus tetap; pembangkitan tata letak kotak hitam crossword di luar cakupan.</p>
<h4>Keterkaitan</h4><p>Mengontraskan pengisian slot kata di papan terhadap pencarian kata Word Search 8.B, sebelum masuk ke Polyomino Tiling di 11.C. Sumber: Russell & Norvig, AI: A Modern Approach Ed. 4 (2020) §6.1–§6.3; Ginsberg dkk. (1990), Artificial Intelligence 42(2).</p>
<h4>Kesalahan umum</h4><p>Menimpa huruf grid tanpa mencatat mask huruf yang baru ditulis slot saat ini, sehingga unchoose dapat menghapus huruf milik slot silang.</p>
</details>
<details>
<summary><h3>C. Polyomino & Pentomino Tiling dengan Exact Cover / Backtracking</h3></summary>
<p><strong>Catatan:</strong> Menutupi papan 2D (misalnya kotak 6×10 atau 8×8 berlubang) dengan kepingan poligon yang dapat diputar dan dicerminkan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menormalisasi orientasi rotasi-refleksi kepingan polyomino dan memodelkan penyusunannya sebagai Exact Cover.</p>
<h4>Poin bahasan</h4><ul><li>Satu keping Pentomino (5 petak) memiliki maksimal 8 orientasi unik (4 rotasi × 2 refleksi), misalnya keping 'F' punya 8 orientasi sedangkan 'X' hanya punya 1.</li><li>Setiap kepingan dinormalisasi koordinatnya (geser sudut paling kiri-atas ke (0,0)) dan dideduplikasi dengan Set sebelum pencarian.</li><li>Dengan menambahkan 12 kolom identitas kepingan dan 60 kolom petak papan (total 72 kolom), Pentomino Tiling langsung diselesaikan oleh DLX (7.F)!</li></ul>
<h4>Definisi &amp; notasi</h4><p>Exact Cover Pentomino Tiling (12 keping bebas atas 60 petak papan) membentuk matriks biner dengan 72 kolom (12 keping + 60 sel papan) dan baris sebanyak seluruh posisi penempatan sah tiap orientasi.</p>
<h4>Rumus &amp; prosedur</h4><p>Pemangkasan Backtracking non-DLX: selalu pilih sel kosong paling kiri-atas (first-empty-cell) yang wajib tertutup, serta pangkas jika ada wilayah kosong tak terhubung berukuran bukan kelipatan 5!</p>
<h4>Contoh &amp; latihan</h4><p>Menyusun 12 Pentomino di papan 6×10 memiliki 2.339 solusi unik (di luar simetri rotasi/cermin papan). Jika menempatkan keping 'L' di pojok (0,0) menyisakan kantong terisolasi seluas 3 petak (3 mod 5 ≠ 0), maka seluruh cabang di bawahnya mustahil diselesaikan oleh keping Pentomino berukuran 5! Uji flood-fill kecil kelipatan 5 memangkas 90%+ cabang buntu. Latihan: Berapa orientasi unik (rotasi dan refleksi) yang dimiliki keping Pentomino berbentuk huruf 'T' dan 'I'?</p>
<h4>Batas Cakupan</h4><p>Fokus pada tiling keping diskret skala kecil; teori pengubinan tak-periodik (Penrose) di luar cakupan.</p>
<h4>Keterkaitan</h4><p>Mengaplikasikan langsung Algorithm X / DLX dari 7.F ke masalah geometri diskret, sebelum membahas Matchsticks to Square di 11.D. Sumber: Knuth (2000), Dancing Links; Golomb, Polyominoes Ed. 2 (1994) Bab 2.</p>
<h4>Kesalahan umum</h4><p>Menguji 8 orientasi keping simetris seperti 'X' atau 'I' tanpa deduplikasi, sehingga solusi identik terhitung hingga 8×.</p>
</details>
<details>
<summary><h3>D. Matchsticks to Square: Pengurutan Menurun & Pemangkasan Sisi Identik</h3></summary>
<p><strong>Catatan:</strong> Menentukan apakah batang korek api dapat membentuk persegi sempurna dengan pengurutan menurun dan pemangkasan sisi ekuivalen.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menyelesaikan varian khusus 4-Partition dengan cepat melalui pemangkasan sisi identik dan panjang &gt; target.</p>
<h4>Poin bahasan</h4><ul><li>Masalah Matchsticks to Square adalah kasus khusus Partition to k = 4 Equal Sum Subsets (5.C) dengan target sisi S = sum(matchsticks) / 4.</li><li>Cek cepat awal: sum % 4 == 0, len ≥ 4, dan setelah diurutkan menurun, matchsticks[0] ≤ S.</li><li>Pemangkasan sisi identik: jika sides[j] == sides[j-1] atau sides[j] + m &gt; S, lewati sisi j; dan bila mencoba batang pertama di sisi kosong gagal, hentikan semua sisi kosong lainnya.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Matchsticks to Square menguji apakah multiset bilangan bulat positif M = {m_1, ..., m_n} dapat dipartisi menjadi 4 himpunan bagian saling lepas dengan jumlah masing-masing tepat S = (∑ m_i) / 4.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk n ≤ 15, kombinasi pengurutan menurun + pemangkasan sisi identik selesai dalam mikrodetik; alternatifnya Bitmask DP O(n · 2^n) juga layak (Buku 08).</p>
<h4>Contoh &amp; latihan</h4><p>Batang [1, 1, 2, 2, 2] (total 8, target sisi S = 2). Urut menurun: [2, 2, 2, 1, 1]. Batang 2 pertama langsung masuk Sisi 0 (=2). Batang 2 kedua melewati Sisi 0 (>2), masuk Sisi 1 (=2). Batang 2 ketiga masuk Sisi 2 (=2). Batang 1 pertama melewati Sisi 0..2, masuk Sisi 3 (=1). Batang 1 terakhir masuk Sisi 3 (=2) -> semua sisi bernilai 2, kembalikan True! Jika input [3, 3, 3, 3, 4], total 16, S = 4: 4 masuk Sisi 0, lalu 3 masuk Sisi 1, 2, 3, dan 3 terakhir gagal masuk Sisi 1..3 (3+3=6>4) → langsung False! Latihan: Mengapa pengurutan menaik (ascending) membuat kasus [1, 1, 1, ..., 100] jauh lebih lambat daripada pengurutan menurun?</p>
<h4>Batas Cakupan</h4><p>Fokus pada optimasi Backtracking 4-sisi; partisi k umum dibahas di Bab 5.C.</p>
<h4>Keterkaitan</h4><p>Menghubungkan k-Partition 5.C dengan aplikasi puzzle geometri 11.C, sebelum memperumum Generalized Exact Cover di 11.E. Sumber: Skiena, Algorithm Design Manual Ed. 3 (2020) §9.3; Laaksonen, Competitive Programmer's Handbook (2018) §5.4.</p>
<h4>Kesalahan umum</h4><p>Tidak memeriksa sum(matchsticks) % 4 != 0 atau membiarkan batang melebihi S masuk ke rekursi.</p>
</details>
<details>
<summary><h3>E. Generalized Exact Cover & Optimasi Penempatan Blok 2D</h3></summary>
<p><strong>Catatan:</strong> Memperluas Exact Cover dengan kolom sekunder (opsional, maksimal 1 kali) untuk batasan seperti N-Queens dan penempatan blok fleksibel.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membedakan kolom primer (tepat satu 1) dan sekunder (paling banyak satu 1) dalam pemodelan Exact Cover.</p>
<h4>Poin bahasan</h4><ul><li>Pada N-Queens, setiap baris dan kolom wajib terisi tepat 1 ratu (kolom primer), sedangkan setiap diagonal boleh kosong atau berisi 1 ratu (kolom sekunder!).</li><li>Pada Generalized Exact Cover (Knuth), header kolom sekunder tidak perlu dihubungkan ke lingkaran header utama, atau dikecualikan dari syarat harus ter-cover di daun.</li><li>Kolom sekunder tetap di-cover dan di-uncover saat suatu baris memilihnya sehingga bentrokan antar dua baris di diagonal yang sama tetap dicegah O(1).</li></ul>
<h4>Definisi &amp; notasi</h4><p>Generalized Exact Cover mempartisi himpunan kolom menjadi kolom primer P (harus dicakup tepat 1 kali) dan kolom sekunder S (boleh dicakup 0 atau 1 kali).</p>
<h4>Rumus &amp; prosedur</h4><p>Pada N-Queens berukuran n: |P| = 2n (n baris + n kolom), |S| = 2 · (2n - 3) diagonal non-trivial (mengabaikan 4 sudut berpanjang 1).</p>
<h4>Contoh &amp; latihan</h4><p>Modelkan 4-Queens ke Generalized Exact Cover: 8 kolom primer (R0..R3, C0..C3) dan 10 kolom sekunder diagonal (5 diagonal utama berpanjang ≥ 2, dan 5 diagonal sekunder berpanjang ≥ 2). Setiap sel (r, c) membentuk 1 baris dengan 1 di R_r, C_c, dan maksimal dua diagonalnya. Ketika (0,1) dipilih, R0, C1, D1(0-1), D2(0+1) ditutup; saat seluruh 8 kolom primer habis tertutup, solusi sah tercapai meski masih ada diagonal sekunder yang tidak terpakai! Latihan: Hitung jumlah kolom primer dan sekunder untuk 8-Queens.</p>
<h4>Batas Cakupan</h4><p>Fokus pada kolom primer dan sekunder di Exact Cover; variasi 'color-controls' pada Algorithm C Knuth di luar cakupan.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 11 dengan unifikasi N-Queens (Bab 4), Sudoku (Bab 7), dan Tiling (11.C) dalam satu kerangka Exact Cover, sebelum beralih ke Game Trees di Bab 12.A. Sumber: Knuth (2000), Dancing Links; Knuth, TAOCP Vol. 4B (2022) §7.2.2.1.</p>
<h4>Kesalahan umum</h4><p>Memasukkan kolom diagonal N-Queens sebagai kolom primer, sehingga solver menuntut setiap diagonal ditempati ratu.</p>
</details>
</details>
<details>
<summary><h2>Bab 12: Pohon Permainan (Game Trees), Minimax, & Alpha-Beta Pruning</h2></summary>
<p><strong>Catatan:</strong> Memperluas Backtracking ke permainan berlawanan (adversarial search) dua pemain, pemangkasan Alpha-Beta, urutan langkah, dan Transposition Tables.</p>
<details>
<summary><h3>A. Formulasi Pohon Permainan Dua Pemain Zero-Sum (Max vs Min)</h3></summary>
<p><strong>Catatan:</strong> Memodelkan permainan deterministik bergantian (Tic-Tac-Toe, Catur, Nim) sebagai pohon permainan dengan pemain Max dan Min.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memetakan state awal, aksi legal, fungsi transisi, uji terminal, dan utilitas ke pohon permainan.</p>
<h4>Poin bahasan</h4><ul><li>Permainan zero-sum berarti keuntungan pemain Max (+v) persis sama dengan kerugian pemain Min (-v), sehingga cukup satu skor skalar.</li><li>Lapisan pohon (ply) bergantian antara giliran Max (memaksimalkan skor) dan giliran Min (meminimalkan skor).</li><li>Pada permainan berujung jauh seperti catur, kedalaman pohon dipotong di batas d dan daun dinilai oleh fungsi evaluasi heuristik Eval(s).</li></ul>
<h4>Definisi &amp; notasi</h4><p>Pohon permainan berhingga dua pemain zero-sum didefinisikan oleh keadaan awal s_0, aksi Actions(s), transisi Result(s, a), predikat Terminal(s), dan utilitas Utility(s) ∈ ℝ pada simpul terminal.</p>
<h4>Rumus &amp; prosedur</h4><p>Ukuran pohon permainan Tic-Tac-Toe maksimal ≤ 9! = 362.880 keadaan; pada Catur rata-rata b ≈ 35 dan d ≈ 80 sehingga pohon penuh berukuran ~35^{80}.</p>
<h4>Contoh &amp; latihan</h4><p>Pada akhir permainan Tic-Tac-Toe tersisa 3 petak kosong, giliran Max (X): terdapat 3 cabang aksi untuk Max. Salah satu cabang langsung menghasilkan 3 'X' sejajar (Terminal = True, Utility = +1). Dua cabang lainnya tidak menang langsung sehingga diteruskan ke giliran Min (O) yang masing-masing punya 2 pilihan; jika Min menang di salah satu cabang, Utility = -1, atau seri = 0. Latihan: Mengapa satu kedalaman penuh langkah Max diikuti langkah Min disebut 2 ply (1 move penuh)?</p>
<h4>Batas Cakupan</h4><p>Fokus pada permainan deterministik berinformasi sempurna tanpa dadu atau kartu tersembunyi; Expectiminimax untuk permainan acak di luar cakupan.</p>
<h4>Keterkaitan</h4><p>Membuka aplikasi Backtracking pada teori permainan berlawanan, sebelum menurunkan algoritma Minimax di 12.B. Sumber: Erickson, Algorithms (2019) §2.2; Russell & Norvig, AI: A Modern Approach Ed. 4 (2020) §5.1.</p>
<h4>Kesalahan umum</h4><p>Menggunakan evaluasi statis tanpa fungsi terminal yang jelas, sehingga kemenangan segera dan kemenangan 5 giliran lagi mendapat skor sama.</p>
</details>
<details>
<summary><h3>B. Algoritma Minimax Rekursif sebagai Backtracking Nilai Evaluasi</h3></summary>
<p><strong>Catatan:</strong> Menghitung nilai optimal permainan (Minimax value) bottom-up melalui DFS-Backtracking pada pohon permainan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menelusuri nilai Minimax pada pohon permainan dan menyederhanakannya dengan formulasi Negamax.</p>
<h4>Poin bahasan</h4><ul><li>Simpul Max mengambil nilai maksimum dari seluruh anaknya; simpul Min mengambil nilai minimum dari seluruh anaknya.</li><li>Backtracking Minimax menjalankan langkah (make_move), mengevaluasi subpohon secara rekursif, lalu membatalkan langkah (unmake_move).</li><li>Dengan sifat zero-sum, dua fungsi terpisah (max_value dan min_value) dapat disatukan menjadi satu fungsi ringkas Negamax: val = -negamax(child).</li></ul>
<h4>Definisi &amp; notasi</h4><p>Nilai Minimax(s) adalah utilitas terbaik yang dijamin dapat diraih Max jika kedua pemain bermain optimal: max_a Minimax(Result(s,a)) pada giliran Max, dan min_a Minimax(Result(s,a)) pada giliran Min.</p>
<h4>Rumus &amp; prosedur</h4><p>Negamax: negamax(s, depth) = Eval_relatif(s) jika terminal/depth==0; selain itu max_{a} (-negamax(Result(s,a), depth-1)). Kompleksitas waktu O(b^m) dan ruang O(b·m) atau O(m).</p>
<h4>Contoh &amp; latihan</h4><p>Misal akar (Max) punya 2 anak Min: B dan C. Anak B punya daun [3, 12, 8] → nilai Min(B) = min(3, 12, 8) = 3. Anak C punya daun [2, 4, 6] → nilai Min(C) = min(2, 4, 6) = 2. Maka Max di akar memilih cabang B dengan nilai max(3, 2) = 3! Dengan Negamax (sudut pandang pemegang giliran): pada B (Min), daun relatifnya [-3, -12, -8], max = -3, dikembalikan ke Max sebagai -(-3) = +3! Latihan: Hitung nilai Minimax akar jika daun anak C bernilai [14, 5, 2].</p>
<h4>Batas Cakupan</h4><p>Fokus pada Minimax dan Negamax dasar; pemangkasan Alpha-Beta dibahas di 12.C.</p>
<h4>Keterkaitan</h4><p>Menurunkan mekanisme evaluasi 12.A ke dalam Backtracking rekursif, sebelum memangkas cabang tak relevan dengan Alpha-Beta di 12.C. Sumber: Russell & Norvig, AI: A Modern Approach Ed. 4 (2020) §5.2; Erickson, Algorithms (2019) §2.2.</p>
<h4>Kesalahan umum</h4><p>Tidak membalik tanda fungsi evaluasi daun pada Negamax ketika pemain kedua mendapat giliran.</p>
</details>
<details>
<summary><h3>C. Alpha-Beta Pruning: Pemangkasan Cabang Terjamin Tanpa Mengubah Hasil</h3></summary>
<p><strong>Catatan:</strong> Memangkas subpohon yang tak mungkin dipilih pemain rasional tanpa mengubah nilai akhir Minimax.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Melacak jendela [alpha, beta] pada tiap simpul serta menentukan kapan beta-cutoff dan alpha-cutoff terjadi.</p>
<h4>Poin bahasan</h4><ul><li>Parameter alpha menyimpan skor terbaik (tertinggi) yang sudah dijamin bagi Max di sepanjang jalur akar; beta menyimpan skor terbaik (terendah) yang sudah dijamin bagi Min.</li><li>Pada simpul Max: jika nilai v ≥ beta, hentikan loop anak segera (beta-cutoff) karena Min di atas tak akan pernah mengizinkan cabang ini.</li><li>Pada simpul Min: jika nilai v ≤ alpha, hentikan loop anak segera (alpha-cutoff) karena Max di atas sudah punya pilihan yang lebih baik.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Alpha-Beta Pruning memelihara interval kelayakan [α, β] pada Backtracking Minimax dan memangkas sisa anak suatu simpul segera setelah kondisi α ≥ β terpenuhi.</p>
<h4>Rumus &amp; prosedur</h4><p>Kompleksitas Alpha-Beta: kasus terburuk tetap O(b^m); dengan pengurutan langkah optimal (best-move first), kompleksitas turun drastis menjadi O(b^{m/2}) — menggandakan kedalaman pencarian!</p>
<h4>Contoh &amp; latihan</h4><p>Akar Max punya dua anak Min (B dan C). Di B, daun [3, 12, 8] memberi Min(B) = 3, sehingga di akar alpha menjadi max(-∞, 3) = 3 (jendela [3, +∞]). Sekarang turun ke Min(C) membawa [α=3, β=+∞]: anak pertama C bernilai 2! Karena Min(C) akan memilih ≤ 2 dan 2 ≤ α = 3 (α ≥ β setelah β = min(+∞, 2) = 2), Max di akar TIDAK AKAN PERNAH memilih C! Kedua daun C berikutnya (4 dan 6) langsung dipangkas tanpa dievaluasi! Latihan: Pada C = [5, 1, 9], daun mana yang dipangkas bila alpha akar = 3?</p>
<h4>Batas Cakupan</h4><p>Fokus pada pemangkasan eksak Alpha-Beta; heuristik seperti Null-Move Pruning di luar cakupan.</p>
<h4>Keterkaitan</h4><p>Mengoptimalkan Minimax 12.B dengan fungsi pembatas jendela [α, β], lalu memperkuatnya lewat urutan langkah di 12.D. Sumber: Russell & Norvig, AI: A Modern Approach Ed. 4 (2020) §5.3; Knuth & Moore (1975), Artificial Intelligence 6(4).</p>
<h4>Kesalahan umum</h4><p>Memperbarui alpha milik parent langsung di simpul anak Min (atau sebaliknya), sehingga batas pemangkasan bocor ke cabang saudara.</p>
</details>
<details>
<summary><h3>D. Urutan Langkah (Move Ordering) & Quiescence Search untuk Efek Horizon</h3></summary>
<p><strong>Catatan:</strong> Meningkatkan efektivitas Alpha-Beta dengan mengevaluasi langkah terbaik lebih dahulu dan menstabilkan posisi tak tenang di daun.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menjelaskan pengaruh Move Ordering terhadap efisiensi O(b^{m/2}) serta penggunaan Quiescence Search untuk mengatasi efek horizon.</p>
<h4>Poin bahasan</h4><ul><li>Tanpa pengurutan langkah yang baik, Alpha-Beta gagal memangkas banyak cabang; mencoba langkah terkuat (tangkapan bernilai tinggi, killer move) paling awal mendekatkan ke O(b^{m/2}).</li><li>Iterative Deepening pada game tree memakai hasil pencarian kedalaman d - 1 (PV-move) untuk mengurutkan cabang di kedalaman d!</li><li>Efek Horizon terjadi saat kedalaman berhenti tepat sebelum pertukaran besar (misal kuda memakan pion, lalu ratu lawan siap memakan kuda di langkah d+1); Quiescence Search memperpanjang cabang 'berisik' (captures) sampai posisi tenang.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Move Ordering mengurutkan anak simpul sebelum rekursi Alpha-Beta; Quiescence Search adalah ekstensi kedalaman terbatas di daun pohon yang hanya menelusuri langkah tak-tenang (tactical captures/checks).</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk b = 36 dan kedalaman d = 6: tanpa ordering butuh ~36^6 ≈ 2,1 × 10^9 simpul; dengan ordering optimal hanya ~2 · 36^3 ≈ 93.312 simpul!</p>
<h4>Contoh &amp; latihan</h4><p>Pada posisi catur di kedalaman batas d = 4, ratu Putih baru saja memakan pion di petak yang dijaga pion Hitam: jika evaluasi statis berhenti di d = 4, Putih tampak unggul +1 pion (salah besar!). Quiescence Search melanjutkan hanya langkah tangkapan pada kedalaman ekstra → Hitam memakan ratu Putih (-9) → evaluasi tenang memberi -8! Mesin langsung menyadari jebakan tersebut. Latihan: Mengapa melakukan Quiescence Search untuk SEMUA langkah (termasuk langkah tenang) akan menyebabkan ledakan pohon?</p>
<h4>Batas Cakupan</h4><p>Fokus pada konsep Move Ordering dan Quiescence Search; teknik mesin catur lanjut (NNUE, bitboards) di luar cakupan.</p>
<h4>Keterkaitan</h4><p>Menyempurnakan Alpha-Beta 12.C agar mencapai batas teoretis O(b^{m/2}), sebelum mencegah evaluasi ulang posisi identik lewat Transposition Tables di 12.E. Sumber: Russell & Norvig, AI: A Modern Approach Ed. 4 (2020) §5.3.1 & §5.4.2; Marsland (1986), ACM Computing Surveys 18(4).</p>
<h4>Kesalahan umum</h4><p>Menggunakan evaluasi statis mentah di tengah pertukaran tangkapan tanpa Quiescence Search.</p>
</details>
<details>
<summary><h3>E. Transposition Tables & Zobrist Hashing (Menghindari Keadaan Berulang)</h3></summary>
<p><strong>Catatan:</strong> Menyimpan evaluasi posisi papan yang tercapai lewat urutan langkah berbeda menggunakan sidik jari bit acak Zobrist.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memperbarui Zobrist Hash dalam O(1) dan menyimpan batas nilai Alpha-Beta di Transposition Table.</p>
<h4>Poin bahasan</h4><ul><li>Dua urutan langkah berbeda (misal 1.e4 e5 2.Nf3 vs 1.Nf3 e5 2.e4) menghasilkan posisi papan identik (transposisi).</li><li>Zobrist Hashing menetapkan bilangan acak 64-bit R[petak][jenis_bidak] di awal; memperbarui hash saat bidak bergerak cukup memakai dua operasi XOR dalam O(1)!</li><li>Transposition Table (hash table) menyimpan (hash_key, depth, flag [EXACT/LOWER/UPPER], value, best_move) agar posisi yang sama tidak dievaluasi ulang.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Zobrist Hash H(s) adalah XOR dari seluruh kunci acak 64-bit milik bidak yang menempati papan pada keadaan s: H(s) = ⊕_{(p, t) ∈ s} Z[p][t].</p>
<h4>Rumus &amp; prosedur</h4><p>Update incremental O(1) saat bidak t pindah dari petak a ke petak b: H' = H ⊕ Z[a][t] ⊕ Z[b][t]. Karena sifat x ⊕ x = 0, unmake_move memakai rumus persis sama!</p>
<h4>Contoh &amp; latihan</h4><p>Misal papan mini 2 petak dengan kunci Z[0][X]=1010_2, Z[1][X]=0110_2, Z[1][O]=1100_2. Keadaan awal X di 0 dan O di 1 → H = 1010 ⊕ 1100 = 0110_2. Jika X pindah ke petak 1 memakan O: cukup XOR dengan Z[0][X] (hapus X dari 0), Z[1][O] (hapus O dari 1), dan Z[1][X] (taruh X di 1) → H' = 0110 ⊕ 1010 ⊕ 1100 ⊕ 0110 = 0110_2! Hasilnya tepat sama dengan Z[1][X] tanpa memindai seluruh papan! Latihan: Mengapa tabel transposisi wajib menyimpan field 'depth' bersama 'value'?</p>
<h4>Batas Cakupan</h4><p>Fokus pada Zobrist Hashing dan caching nilai pada Game Trees; struktur hash table umum dibahas di Buku 04.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 12 dengan caching keadaan pada pohon permainan, sebelum beralih ke optimasi Branch-and-Bound di Bab 13.A. Sumber: Zobrist (1970), Univ. of Wisconsin Tech Report 88; Russell & Norvig, AI: A Modern Approach Ed. 4 (2020) §5.3.1.</p>
<h4>Kesalahan umum</h4><p>Menganggap nilai Transposition Table sebagai EXACT meskipun entri berasal dari cabang cutoff dan hanya merupakan LOWER atau UPPER bound.</p>
</details>
</details>
<details>
<summary><h2>Bab 13: Branch-and-Bound: Dari Kelayakan ke Optimasi Global</h2></summary>
<p><strong>Catatan:</strong> Memperluas Backtracking menjadi kerangka Branch-and-Bound untuk persoalan optimasi global menggunakan batas optimistik dan strategi Least-Cost Search.</p>
<details>
<summary><h3>A. Konsep Branch-and-Bound: Batas Bawah (Lower Bound) & Batas Atas (Upper Bound)</h3></summary>
<p><strong>Catatan:</strong> Merumuskan batas optimistik di tiap simpul pohon pencarian untuk memangkas cabang yang tak dapat mengalahkan solusi terbaik.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membedakan bound untuk minimasi dan maksimasi serta menjamin admissibility.</p>
<h4>Poin bahasan</h4><ul><li>Backtracking standar berfokus mencari solusi layak, sedangkan Branch-and-Bound (B&B) mencari solusi dengan biaya minimum atau nilai maksimum.</li><li>Pada minimasi, tiap simpul u menghitung Lower Bound LB(u) ≤ biaya terbaik sesungguhnya di subpohon u; jika LB(u) ≥ best_cost, subpohon u dipangkas!</li><li>Pada maksimasi, tiap simpul u menghitung Upper Bound UB(u) ≥ nilai terbaik di subpohon u; jika UB(u) ≤ best_val, subpohon u dipangkas.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Branch-and-Bound adalah metode pencarian pohon yang memelihara nilai terbaik incumbent U (untuk minimasi) serta fungsi batas optimistik c_hat(u) pada simpul aktif u, dan membunuh simpul u bila c_hat(u) ≥ U.</p>
<h4>Rumus &amp; prosedur</h4><p>Syarat keamanan: untuk minimasi wajib LB(u) ≤ min_{x ∈ subpohon(u)} f(x); untuk maksimasi wajib UB(u) ≥ max_{x ∈ subpohon(u)} f(x).</p>
<h4>Contoh &amp; latihan</h4><p>Pada masalah penugasan 3 pekerjaan ke 3 pekerja dengan matriks biaya baris [(9,2,7), (6,4,3), (5,8,1)]: batas bawah cepat didapat dari jumlah nilai minimum tiap baris = 2 + 3 + 1 = 6. Jika suatu solusi lengkap memberi biaya U = 10, dan cabang pekerja 1 mengambil pekerjaan 0 (biaya 9) sehingga LB cabang itu = 9 + 3 + 1 = 13 ≥ 10, maka seluruh subpohon cabang itu langsung dibunuh tanpa diekspansi! Latihan: Mengapa memakai batas atas pada masalah minimasi dapat menyebabkan solusi optimal ikut terpangkas?</p>
<h4>Batas Cakupan</h4><p>Fokus pada batas optimistik B&B; relaksasi linier penuh (LP Relaxation) di luar cakupan buku ini.</p>
<h4>Keterkaitan</h4><p>Mengembangkan Optimality Pruning Bab 3.A menjadi arsitektur optimasi formal, sebelum membandingkan tiga strategi antrean simpul di 13.B. Sumber: Horowitz dkk., Fundamentals of Computer Algorithms Ed. 2 (2008) §8.1; Lawler & Wood (1966), Operations Research 14(4).</p>
<h4>Kesalahan umum</h4><p>Memperbarui incumbent U dari estimasi batas simpul internal, padahal U hanya diperbarui oleh simpul daun yang layak.</p>
</details>
<details>
<summary><h3>B. Strategi Penelusuran: FIFO, LIFO (DFS), dan Least-Cost (LC-Search)</h3></summary>
<p><strong>Catatan:</strong> Membandingkan urutan ekspansi simpul hidup (live nodes) dengan antrean FIFO, tumpukan LIFO, dan Min-Heap Least-Cost.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memilih LIFO-B&B yang hemat memori atau LC-Search yang paling agresif memangkas simpul, sesuai kendala RAM.</p>
<h4>Poin bahasan</h4><ul><li>LIFO (DFS Branch-and-Bound) memakai memori O(d) dan cepat menemukan satu incumbent awal di daun untuk segera memangkas cabang lain.</li><li>FIFO (BFS Branch-and-Bound) menelusuri level demi level sehingga boros memori O(b^d) dan lambat memperbarui incumbent U.</li><li>Least-Cost (LC-Search) memakai Priority Queue (Min-Heap) berdasarkan c_hat(u): ia selalu mengekspansi simpul paling menjanjikan terlebih dahulu!</li></ul>
<h4>Definisi &amp; notasi</h4><p>LC-Search (Least-Cost Search) adalah strategi Best-First Branch-and-Bound yang mengekstrak simpul hidup E dengan nilai fungsi peringkat c_hat(E) terkecil dari Min-Heap hingga simpul tujuan terekstrak.</p>
<h4>Rumus &amp; prosedur</h4><p>Aturan berhenti LC-Search (minimasi): ketika simpul yang diekstrak dari puncak Min-Heap adalah simpul jawaban (daun lengkap) dengan biaya c, dijamin c optimal global (karena semua simpul hidup di heap punya c_hat ≥ c).</p>
<h4>Contoh &amp; latihan</h4><p>Misal akar (LB=4) bercabang ke A (LB=5) dan B (LB=8). Di bawah A ada daun A1 (biaya=6) dan A2 (LB=9). LIFO bisa saja kebetulan masuk ke B dulu sebelum menemukan A1=6. Sebaliknya, LC-Search mengekstrak A(5) lebih dulu dari Min-Heap, mendorong A1(6) dan A2(9), lalu mengekstrak A1(6) sebagai daun → langsung berhenti! Simpul B(8) dan A2(9) tidak pernah diekspansi! Latihan: Apa risiko utama LC-Search dibanding LIFO ketika pohon pencarian sangat lebar?</p>
<h4>Batas Cakupan</h4><p>Fokus pada pemilihan simpul hidup; konvergensi ke A* Search dibahas di 13.E.</p>
<h4>Keterkaitan</h4><p>Menindaklanjuti kerangka 13.A dengan urutan ekspansi simpul, lalu menerapkannya pada 0/1 Knapsack di 13.C. Sumber: Horowitz dkk., Fundamentals of Computer Algorithms Ed. 2 (2008) §8.1.1 & §8.1.3; Skiena, Algorithm Design Manual Ed. 3 (2020) §9.6.</p>
<h4>Kesalahan umum</h4><p>Menghentikan LC-Search saat simpul daun baru dimasukkan (push), bukan saat diekstrak (pop), padahal daun itu belum tentu terkecil di heap.</p>
</details>
<details>
<summary><h3>C. 0/1 Knapsack dengan Branch-and-Bound (Relaksasi Fractional Greedy Buku 09)</h3></summary>
<p><strong>Catatan:</strong> Menggunakan Fractional Knapsack Greedy untuk menghitung Upper Bound optimistik di tiap simpul pohon keputusan 0/1 Knapsack.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghitung Upper Bound Fractional Knapsack dan memangkas cabang 0/1 Knapsack saat bobot W raksasa.</p>
<h4>Poin bahasan</h4><ul><li>Ketika kapasitas W = 10^9 dan n = 50, DP O(nW) dari Buku 08 mustahil dijalankan karena melebihi memori dan waktu.</li><li>Setelah barang diurutkan menurun berdasarkan rasio v_i / w_i (Buku 09 Bab 5.A), nilai pecahan memberi UB yang selalu ≥ nilai 0/1 terbaik pada subpohon yang sama.</li><li>Cabang kiri (ambil barang ke-k) mewarisi UB yang sama jika sisa kapasitas masih memuat pecahan tersebut; cabang kanan (lewati barang ke-k) menghitung ulang UB dari k+1.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Pada simpul level k dengan total nilai v dan berat w ≤ W, Upper Bound Fractional adalah UB(k, v, w) = v + ∑_{i=k}^{m-1} v_i + (W - w - ∑_{i=k}^{m-1} w_i) · (v_m / w_m), di mana m adalah indeks barang pertama yang melampaui W.</p>
<h4>Rumus &amp; prosedur</h4><p>Karena setiap solusi 0/1 sah juga merupakan solusi Fractional sah, pasti OPT_{0/1} ≤ OPT_{Frac} = UB. Pangkas cabang jika w &gt; W atau UB ≤ best_value.</p>
<h4>Contoh &amp; latihan</h4><p>Barang terurut rasio: [(w=4,v=40), (w=7,v=42), (w=5,v=25), (w=3,v=12)], kapasitas W = 10, rasio [10, 6, 5, 4]. Di akar: UB = 40 + (6/7)·42 = 76. Cabang ambil barang 1 (w=4, v=40, UB=76) → ambil barang 3 (w=4+5=9, v=65, best=65!). Cabang lewati barang 1 (w=0, v=0): ambil barang 2 (w=7, v=42) + sisa 3 dari barang 3 (3·5=15) → UB = 42 + 15 = 57 ≤ best (65)! Seluruh subpohon kanan langsung dipangkas! Latihan: Hitung UB cabang kiri setelah barang 1 diambil dan barang 2 dilewati.</p>
<h4>Batas Cakupan</h4><p>Fokus pada 0/1 Knapsack berbobot besar via B&B; untuk kapasitas W kecil, gunakan DP (Buku 08).</p>
<h4>Keterkaitan</h4><p>Menghubungkan Fractional Greedy Buku 09 Bab 5.A dengan LC-Search 13.B dan jembatan Penutup Buku 09 Bab 18.E, sebelum membahas TSP di 13.D. Sumber: Horowitz dkk., Fundamentals of Computer Algorithms Ed. 2 (2008) §8.2; Martello & Toth, Knapsack Problems (1990) Bab 2.</p>
<h4>Kesalahan umum</h4><p>Tidak mengurutkan barang berdasarkan rasio v_i/w_i sebelum B&B sehingga rumus Upper Bound Fractional tidak berlaku.</p>
</details>
<details>
<summary><h3>D. Traveling Salesperson Problem (TSP) dengan Reduced Cost Matrix</h3></summary>
<p><strong>Catatan:</strong> Memecahkan TSP eksak dengan reduksi baris-kolom matriks biaya untuk memperoleh Lower Bound ketat pada LC Branch-and-Bound.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Melakukan reduksi baris-kolom dan menghitung Lower Bound transisi sisi (i, j) pada TSP.</p>
<h4>Poin bahasan</h4><ul><li>Jika setiap baris dikurangi nilai minimumnya r_i dan setiap kolom dikurangi minimumnya c_j, setiap tur valid pasti berkurang sebesar R = ∑ r_i + ∑ c_j.</li><li>Jumlah pengurangan R ini menjadi Lower Bound awal yang sah pada akar pohon pencarian TSP!</li><li>Saat memilih sisi (i → j) dari simpul u, set seluruh baris i dan kolom j ke ∞ serta set M[j][0] = ∞ (mencegah sub-tur prematur), lalu reduksi ulang dengan tambahan biaya r'.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Reduced Cost Matrix adalah matriks M' di mana setiap baris dan kolom memiliki minimal satu elemen 0 dan semua elemen ≥ 0. Lower Bound simpul anak v dari transisi (i → j) adalah LB(v) = LB(u) + M_u[i][j] + cost_reduksi(M_v).</p>
<h4>Rumus &amp; prosedur</h4><p>Penghapusan subtour dini: ketika bergerak dari akar 0 menempuh jalur hingga simpul j, set M[j][0] = ∞ selama panjang jalur &lt; n - 1.</p>
<h4>Contoh &amp; latihan</h4><p>Matriks 4 kota: baris 0=[∞,10,15,20] (min 10), baris 1=[10,∞,35,25] (min 10), baris 2=[15,35,∞,30] (min 15), baris 3=[20,25,30,∞] (min 20). Reduksi baris mengurangkan 10+10+15+20 = 55 → sisa kolom 2 dan 3 masih punya minimum 5 dan 10 → reduksi kolom +15! Total LB akar = 70. Saat cabang dari kota 0 memilih kota 1 (M'[0][1]=0): set baris 0=∞, kolom 1=∞, M'[1][0]=∞, reduksi ulang baris 1 (+5) dan kolom 2 (+5) → total reduksi +10, sehingga LB(0→1) = 70 + 0 + 10 = 80. Latihan: Mengapa kita juga harus menyetel M[j][0] = ∞ di setiap langkah?</p>
<h4>Batas Cakupan</h4><p>Fokus pada TSP simetris/asimetris kecil (n ≤ 20) via LC-B&B; Held-Karp DP O(n^2 · 2^n) dibahas di Buku 08.</p>
<h4>Keterkaitan</h4><p>Mengaplikasikan LC-Search 13.B pada graf berbobot lengkap, sebelum membandingkannya dengan A* pada 15-Puzzle di 13.E. Sumber: Horowitz dkk., Fundamentals of Computer Algorithms Ed. 2 (2008) §8.3; Little dkk. (1963), Operations Research 11(6).</p>
<h4>Kesalahan umum</h4><p>Hanya mereduksi baris, bukan kolom, sehingga Lower Bound longgar dan pohon membengkak.</p>
</details>
<details>
<summary><h3>E. 15-Puzzle & A* Search: Heuristik Admissible (Manhattan Distance)</h3></summary>
<p><strong>Catatan:</strong> Memecahkan 15-Puzzle dengan LC-Search / A* menggunakan f(n) = g(n) + h(n) dan uji paritas keterpecahan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghitung Manhattan Distance dan menguji paritas inversi untuk mendeteksi papan 15-Puzzle yang mustahil diselesaikan.</p>
<h4>Poin bahasan</h4><ul><li>Tidak semua permutasi 15-Puzzle dapat diselesaikan: tepat separuh (16!/2) konfigurasi tidak memiliki solusi karena invarian paritas!</li><li>Fungsi evaluasi A* menjumlahkan kedalaman langkah g(n) dan estimasi sisa langkah h(n) = ∑ |r_i - r_target| + |c_i - c_target| (Manhattan Distance).</li><li>Karena tiap geseran memindahkan tepat 1 ubin sejauh 1 petak, Manhattan Distance selalu admissible (h(n) ≤ h*(n)) dan konsisten.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Pada 15-Puzzle (grid 4×4), jumlah inversi I adalah banyaknya pasangan ubin (a, b) dengan a &gt; b yang muncul terbalik dalam urutan baris. Papan 4×4 layak diselesaikan jika dan hanya jika (I + baris_kotak_kosong_dari_bawah) konsisten dengan keadaan tujuan (genap/ganjil).</p>
<h4>Rumus &amp; prosedur</h4><p>f(n) = g(n) + h(n), dengan h_Manhattan = ∑_{k=1}^{15} (|r(k) - r*(k)| + |c(k) - c*(k)|). A* adalah bentuk LC-Search dengan c_hat = g + h.</p>
<h4>Contoh &amp; latihan</h4><p>Pada papan 8-Puzzle (3×3, syarat solvable: I genap), keadaan [1, 2, 3, 4, 5, 6, 8, 7, 0]: pasangan terbalik hanyalah (8, 7) → I = 1 (ganjil!). Keadaan tujuan [1..8, 0] punya I = 0 (genap). Karena 1 ≠ 0 (mod 2), papan ini MUSTAHIL diselesaikan dalam berapa pun langkah! Untuk papan [1, 2, 3, 4, 5, 0, 7, 8, 6]: hanya ubin 6 yang bergeser 1 petak ke bawah dari posisi tujuan (1,2) ke (2,2) → h_Manhattan = 1. Latihan: Hitung h_Manhattan untuk ubin 1..8 pada [1, 2, 3, 0, 4, 6, 7, 5, 8].</p>
<h4>Batas Cakupan</h4><p>Fokus pada heuristik A* untuk puzzle geser; penghematan memori O(d) lewat IDA* dibahas di Bab 14.C.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 13 dengan menjembatani LC-Search 13.B ke pencarian heuristik A*, sebelum mengatasi batas memorinya lewat IDA* dan MitM di Bab 14.A. Sumber: Horowitz dkk., Fundamentals of Computer Algorithms Ed. 2 (2008) §8.1.2; Skiena, Algorithm Design Manual Ed. 3 (2020) §9.7.</p>
<h4>Kesalahan umum</h4><p>Menjalankan pencarian pada 15-Puzzle acak tanpa memeriksa invarian paritas, sehingga program berputar hingga kehabisan RAM.</p>
</details>
</details>
<details>
<summary><h2>Bab 14: Teknik Penelusuran Lanjutan: Meet-in-the-Middle & IDA*</h2></summary>
<p><strong>Catatan:</strong> Memperdalam dua teknik penelusuran berdaya tinggi untuk mengatasi batas eksponensial O(2^n) dan keterbatasan memori heap O(b^d).</p>
<details>
<summary><h3>A. Meet-in-the-Middle (MitM): Memecah Ruang 2^n Menjadi 2^(n/2)</h3></summary>
<p><strong>Catatan:</strong> Membagi input menjadi dua separuh berukuran n/2, membangkitkan semua kombinasi tiap separuh, lalu mencocokkan pasangan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menurunkan kompleksitas ruang pencarian eksponensial dari O(2^n) menjadi O(2^{n/2}) dengan membagi ruang.</p>
<h4>Poin bahasan</h4><ul><li>Jika n = 40, ruang 2^{40} ≈ 10^{12} mustahil dijelajahi dalam 1 detik, tetapi 2^{20} = 1.048.576 sangat cepat (< 20 ms).</li><li>Bagi input menjadi paruh kiri A[0..n/2-1] dan paruh kanan A[n/2..n-1]; bangkitkan semua jumlah/keadaan L dari kiri dan R dari kanan.</li><li>Urutkan daftar R (atau simpan dalam Hash Map) lalu untuk setiap elemen x ∈ L, cari pasangan target - x di R via Binary Search atau hash lookup O(1).</li></ul>
<h4>Definisi &amp; notasi</h4><p>Meet-in-the-Middle adalah strategi dekomposisi ruang pencarian yang menggantikan satu penelusuran kedalaman n menjadi dua penelusuran terpisah kedalaman n/2 ditambah fase penggabungan.</p>
<h4>Rumus &amp; prosedur</h4><p>Kompleksitas waktu: O(n/2 · 2^{n/2}) untuk generasi + O(2^{n/2} log 2^{n/2}) = O(n · 2^{n/2}) untuk sorting/pencarian. Memori: O(2^{n/2}).</p>
<h4>Contoh &amp; latihan</h4><p>Input S = [1, 2, 3, 4], target M = 5. Belah jadi kiri [1, 2] → himpunan jumlah L = [0, 1, 2, 3]; dan kanan [3, 4] → R = [0, 3, 4, 7] (terurut). Untuk x=0 ∈ L, cari 5-0=5 di R (tak ada); untuk x=1, cari 4 ∈ R (ada: [1] + [4]!); untuk x=2, cari 3 ∈ R (ada: [2] + [3]!); untuk x=3, cari 2 ∈ R (tak ada). Pada n = 40, cara ini memotong jumlah operasi sekitar 1.000.000× lebih cepat! Latihan: Mengapa teknik ini tidak membantu jika kita tetap wajib mencetak seluruh daftar subset berjumlah 2^{39}?</p>
<h4>Batas Cakupan</h4><p>Fokus pada masalah aditif atau reversibel; penerapan konkret dibahas di 14.B.</p>
<h4>Keterkaitan</h4><p>Merealisasikan metode yang dirujuk pada perbandingan Bab 5.E, sebelum diaplikasikan pada Subset Sum besar dan 4-Sum di 14.B. Sumber: Laaksonen, Competitive Programmer's Handbook (2018) §5.5; Horowitz & Sahni (1974), Journal of the ACM 21(2).</p>
<h4>Kesalahan umum</h4><p>Menggunakan Hash Map ber-overhead memori besar untuk 2^{20} entri, padahal sorted array + two-pointers lebih hemat RAM.</p>
</details>
<details>
<summary><h3>B. Aplikasi MitM pada Subset Sum Besar (n = 40) & 4-Sum</h3></summary>
<p><strong>Catatan:</strong> Menyelesaikan variasi Subset Sum dengan n = 40 serta k-Sum / Closest Subsequence Sum memakai Binary Search atau Two Pointers.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memilih Hash Map, Binary Search, atau Two Pointers untuk pencocokan dalam implementasi MitM.</p>
<h4>Poin bahasan</h4><ul><li>Untuk menghitung jumlah cara (count) pada Subset Sum n = 40 dengan elemen duplikat, simpan frekuensi atau gunakan upper_bound - lower_bound pada R terurut.</li><li>Pada Closest Subsequence Sum (meminimalkan |sum - goal|), setelah L dan R diurutkan, teknik Two Pointers (i naik di L, j turun di R) berjalan dalam O(|L| + |R|) tanpa logaritma.</li><li>Pada 4-Sum (A+B+C+D = 0 untuk n ≤ 200), MitM membagi menjadi pasangan (A+B) dan (C+D) sehingga kompleksitas turun dari O(n^4) ke O(n^2)!</li></ul>
<h4>Definisi &amp; notasi</h4><p>Dekomposisi 4-Sum memetakan ∑_{i=1}^4 a_i = 0 menjadi pencarian kesamaan a_1 + a_2 = -(a_3 + a_4) antara dua himpunan pasangan berukuran n^2.</p>
<h4>Rumus &amp; prosedur</h4><p>4-Sum MitM: waktu O(n^2) (dengan hash map) atau O(n^2 log n) (dengan sorting + two pointers). Subset Sum Closest: O(2^{n/2} · n/2) waktu dengan penggabungan linear.</p>
<h4>Contoh &amp; latihan</h4><p>Cari apakah ada subset dari [12, -5, 7, 19, 3, -8] mendekati goal = 10 (Closest Sum). Kiri [12, -5, 7] → L terurut = [-5, 0, 2, 7, 7, 12, 14, 19]. Kanan [19, 3, -8] → R terurut = [-8, -5, 0, 3, 11, 14, 19, 22]. Two Pointers (i=0 di L, j=7 di R): -5 + 22 = 17 (>10, geser j kiri) → -5 + 19 = 14 → -5 + 14 = 9 (selisih 1!) → lanjut hingga menemukan 7 + 3 = 10 (selisih tepat 0!). Latihan: Hitung jumlah entri yang disimpan untuk 4-Sum berukuran n = 500.</p>
<h4>Batas Cakupan</h4><p>Fokus pada dekomposisi dua arah MitM; IDA* sebagai pencarian heuristik hemat ruang dibahas di 14.C.</p>
<h4>Keterkaitan</h4><p>Menindaklanjuti teori MitM 14.A pada dua aplikasi terkenal, sebelum masuk ke IDA* di 14.C. Sumber: Laaksonen, Competitive Programmer's Handbook (2018) §5.5; Cormen dkk., Intro. Algorithms Ed. 4 (2022) §35.5.</p>
<h4>Kesalahan umum</h4><p>Menggunakan indeks yang sama dua kali pada 4-Sum tanpa memeriksa keunikan indeks atau membagi himpunan.</p>
</details>
<details>
<summary><h3>C. Iterative Deepening A* (IDA*): Menggabungkan Memori O(d) DFS dengan Heuristik A*</h3></summary>
<p><strong>Catatan:</strong> Mengganti batas kedalaman statis IDS dengan batas biaya f(n) = g(n) + h(n) agar 15-Puzzle dan Rubik's Cube dapat diselesaikan tanpa kehabisan RAM.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menelusuri pembaruan threshold IDA* dan membuktikan optimalitasnya dengan memori O(d).</p>
<h4>Poin bahasan</h4><ul><li>A* standar (13.E) wajib menyimpan seluruh simpul terbuka di heap sehingga sering kehabisan RAM (O(b^d)) pada 15-Puzzle dengan kedalaman d = 50.</li><li>IDA* (Korf, 1985) melakukan Backtracking DFS biasa dengan memangkas cabang bila f(n) = g(n) + h(n) &gt; threshold.</li><li>Jika solusi belum ditemukan, threshold iterasi berikutnya dinaikkan ke nilai minimum f(n) yang baru saja melampaui threshold lama!</li></ul>
<h4>Definisi &amp; notasi</h4><p>IDA* adalah serangkaian Depth-First Search yang memangkas cabang pada batas biaya f(n) ≤ T, dengan T_0 = h(start) dan T_{k+1} = min {f(n) : f(n) &gt; T_k pada iterasi k}.</p>
<h4>Rumus &amp; prosedur</h4><p>Kebutuhan memori: hanya O(d) untuk tumpukan rekursi (beberapa kilobyte untuk 15-Puzzle!), sekaligus tetap menjamin jalur optimal jika h(n) admissible.</p>
<h4>Contoh &amp; latihan</h4><p>Pada suatu posisi 15-Puzzle, h(start) = 12 → mulai iterasi 1 dengan threshold T = 12. Cabang A memiliki g=1, h=11 (f=12 ≤ 12, jelajahi!) lalu turun ke anak g=2, h=12 (f=14 &gt; 12, pangkas dan catat min_exceed=14). Cabang B memiliki g=1, h=12 (f=13 &gt; 12, pangkas dan catat min_exceed=min(14,13)=13). Setelah iterasi 1 selesai tanpa solusi, iterasi 2 langsung memakai threshold T = 13! Latihan: Mengapa menaikkan threshold hanya +1 pada tiap iterasi tidak selalu aman untuk graf berbobot real?</p>
<h4>Batas Cakupan</h4><p>Fokus pada IDA* di ruang keadaan pohon/grid; untuk graf umum dengan banyak jalur berulang ke keadaan sama, A* atau Bidirectional Search lebih cocok (14.D).</p>
<h4>Keterkaitan</h4><p>Menyatukan IDS Bab 3.D dan heuristik A* Bab 13.E untuk memecahkan keterbatasan RAM LC-Search, sebelum membahas Bidirectional Search di 14.D. Sumber: Korf (1985), Artificial Intelligence 27(1); Russell & Norvig, AI: A Modern Approach Ed. 4 (2020) §3.5.3.</p>
<h4>Kesalahan umum</h4><p>Tidak melarang langkah langsung kembali ke keadaan induk (misalnya kanan lalu kiri), sehingga DFS berputar.</p>
</details>
<details>
<summary><h3>D. Bidirectional Search pada Ruang Keadaan Berbasis Aturan Transisi</h3></summary>
<p><strong>Catatan:</strong> Menelusuri serentak dari keadaan awal dan tujuan jika keadaan akhir serta transisi balik diketahui eksplisit.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menganalisis kapan Bidirectional Search menurunkan biaya dari O(b^d) menjadi O(b^{d/2}) dan memahami syaratnya.</p>
<h4>Poin bahasan</h4><ul><li>Jika pohon bercabang b berjarak d, satu arah mengunjungi ~b^d simpul; dua arah yang bertemu di tengah hanya mengunjungi ~2 · b^{d/2} simpul!</li><li>Syarat mutlak: keadaan tujuan (goal state) harus tunggal dan diketahui eksplisit, serta setiap operator transisi harus dapat dibalik (reversible).</li><li>Pada pencarian tanpa bobot (seperti Rubik's Cube atau Word Ladder), arah ekspansi selalu memilih frontier yang ukurannya lebih kecil terlebih dahulu.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Bidirectional Search menjalankan dua frontier pencarian (maju dari s_0, mundur dari s_goal) dan berhenti segera setelah sebuah keadaan s muncul di kedua frontier secara bersamaan.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk b = 10, d = 6: pencarian satu arah = 10^6 simpul; dua arah = 2 · 10^3 = 2.000 simpul (500× lebih hemat!). Memori: O(b^{d/2}).</p>
<h4>Contoh &amp; latihan</h4><p>Pada masalah Word Ladder dari 'hit' ke 'cog' (ubah 1 huruf per langkah lewat kamus): dari 'hit' menyebar ke {'hot'}, dari 'cog' mundur ke {'dog', 'log'}. Di langkah ke-2, 'hot' menghasilkan {'dot', 'lot'} yang langsung bertabrakan dengan tetangga {'dog', 'log'} ('dot' ↔ 'dog')! Pertemuan di kedalaman 2 dari kedua sisi jauh lebih cepat daripada menelusuri 4 lapis penuh dari satu sisi. Latihan: Mengapa Bidirectional Search sulit diterapkan langsung pada N-Queens atau Sudoku?</p>
<h4>Batas Cakupan</h4><p>Fokus pada pertemuan dua arah di ruang keadaan; Bidirectional BFS/Dijkstra pada graf berbobot dibahas di Buku 11.</p>
<h4>Keterkaitan</h4><p>Melengkapi MitM 14.A dalam ruang transisi keadaan sebelum merangkum pemilihan strategi penelusuran di 14.E. Sumber: Russell & Norvig, AI: A Modern Approach Ed. 4 (2020) §3.4.4; Pohl (1971), Machine Intelligence 6.</p>
<h4>Kesalahan umum</h4><p>Menghentikan pencarian berbobot saat frontier bersentuhan tanpa memeriksa kemungkinan jalur persimpangan lain yang lebih murah.</p>
</details>
<details>
<summary><h3>E. Pemilihan Strategi: Backtracking Murni vs MitM vs IDA*</h3></summary>
<p><strong>Catatan:</strong> Menyusun panduan objektif untuk memilih Backtracking ber-pruning, Meet-in-the-Middle, IDA*, atau Bidirectional Search.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memetakan struktur masalah ke teknik penelusuran lanjutan yang sesuai.</p>
<h4>Poin bahasan</h4><ul><li>Backtracking murni + Pruning/CSP (Bab 3–7): cocok bila konstrain lokal ketat dan solusi berupa konfigurasi variabel (Sudoku, N-Queens, CSP).</li><li>Meet-in-the-Middle (14.A–B): unggul jika n ≈ 30..44, tidak ada konstrain lokal kuat, dan kontribusi dua separuh elemen bisa digabung lewat penjumlahan/himpunan.</li><li>IDA* (14.C): terbaik untuk mencari jalur terpendek optimal pada ruang keadaan sangat besar (15-Puzzle, Rubik) yang memiliki heuristik admissible.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Matriks seleksi penelusuran: (Ada konstrain lokal padat? → CSP/Backtracking); (Dekomposisi himpunan n ≤ 44? → MitM); (Optimasi jalur ber-heuristik dengan memori ketat? → IDA*).</p>
<h4>Rumus &amp; prosedur</h4><p>Batas skala 1 detik rata-rata: Backtracking CSP (bergantung kepadatan konstrain); MitM (n ≤ 42 → 2^{21} ≈ 2·10^6); IDA* (kedalaman solusi hingga ~50–80 jika h(n) akurat).</p>
<h4>Contoh &amp; latihan</h4><p>Bandingkan 3 masalah: (1) Susun jadwal 20 mata kuliah dengan syarat bentrok ruang → CSP + MRV + Forward Checking; (2) Pilih subhimpunan dari 38 bilangan bulat acak 64-bit agar jumlahnya = 0 → MitM (2^{19} = 524.288 per sisi, mustahil dengan DP maupun IDA*); (3) Cari gerakan minimum menyelesaikan Rubik's Cube 3×3×3 → IDA* dengan pattern database sebagai h(n)! Latihan: Tentukan strategi terbaik untuk mencari jumlah cara membagi 34 angka menjadi dua kelompok berjumlah sama.</p>
<h4>Batas Cakupan</h4><p>Fokus pada sintesis pemilihan teknik Bab 14; integrasi memoization dan kompresi state dibahas di Bab 15.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 14 dengan peta keputusan tiga teknik lanjutan, sebelum beralih ke integrasi Memoization dan Struktur Data di Bab 15.A. Sumber: Laaksonen, Competitive Programmer's Handbook (2018) §5.4–§5.5; Russell & Norvig, AI: A Modern Approach Ed. 4 (2020) Bab 3 & 6.</p>
<h4>Kesalahan umum</h4><p>Menerapkan Meet-in-the-Middle pada masalah dengan kendala erat antar separuh, seperti Sudoku, sehingga keadaan perantara terlalu besar disimpan.</p>
</details>
</details>
<details>
<summary><h2>Bab 15: Integrasi Backtracking dengan Memoization & Struktur Data</h2></summary>
<p><strong>Catatan:</strong> Menghubungkan Backtracking dengan caching submasalah (Memoization), kompresi bitmask, serta pencatatan perubahan inkremental (Undo Log) untuk state berukuran besar.</p>
<details>
<summary><h3>A. Top-Down Memoization (Word Break II & Partition) vs Backtracking Murni</h3></summary>
<p><strong>Catatan:</strong> Menghindari penghitungan ulang sufiks saat Backtracking membangkitkan semua solusi string.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menambahkan kamus memo[idx] pada Backtracking pencacahan/konstruksi, seperti Word Break II.</p>
<h4>Poin bahasan</h4><ul><li>Pada Word Break II, posisi indeks start yang sama bisa dicapai lewat pemecahan prefiks berbeda (misal 'cat sand' vs 'cats and' sama-sama tiba di indeks 7).</li><li>Backtracking murni akan menelusuri ulang seluruh pohon sufiks S[7..n-1] berkali-kali hingga meledak secara eksponensial pada string seperti 'aaaa...ab'.</li><li>Dengan memo[start] menyimpan daftar seluruh kalimat valid dari S[start..n-1] (termasuk daftar kosong [] jika gagal!), submasalah gagal langsung dihindari O(1).</li></ul>
<h4>Definisi &amp; notasi</h4><p>Memoized Backtracking memetakan indeks keadaan murni (tanpa ketergantungan jalur sebelumnya) ke seluruh daftar solusi sufiks atau boolean kegagalan.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk Word Break I (Ya/Tidak): waktu turun dari O(2^n) ke O(n^2) (Buku 08). Untuk Word Break II (cetak semua kalimat): memo menghilangkan cabang gagal, waktu sebanding jumlah total kalimat valid.</p>
<h4>Contoh &amp; latihan</h4><p>Input S = 'catsanddog', kamus = {'cat', 'cats', 'and', 'sand', 'dog'}. Dari indeks 0: 'cat' (sisa 'sanddog') → 'sand' (sisa 'dog') → 'dog' => memo[7] = ['dog'], memo[3] = ['sand dog']. Saat mencoba cabang kedua 'cats' (indeks 4, sisa 'anddog') → 'and' tiba di indeks 7! Alih-alih mengecek 'dog' lagi, langsung baca memo[7] = ['dog']! Pada input jebakan 'aaaaaab' tanpa 'b' di kamus, memo[i]=[] menghentikan seluruh cabang dalam O(n^2). Latihan: Mengapa menyimpan daftar kalimat di memo[start] memakan lebih banyak memori dibanding menyimpan indeks potong saja?</p>
<h4>Batas Cakupan</h4><p>Fokus pada caching hasil konstruksi berdasarkan indeks sufiks; DP murni tanpa konstruksi lengkap dibahas di Buku 08.</p>
<h4>Keterkaitan</h4><p>Menjembatani Backtracking partisi 5.D dan DP top-down Buku 08, sebelum mengkaji kapan memoization gagal di 15.B. Sumber: Cormen dkk., Intro. Algorithms Ed. 4 (2022) §14.3; Skiena, Algorithm Design Manual Ed. 3 (2020) §10.1.</p>
<h4>Kesalahan umum</h4><p>Memakai memoization dengan kunci start saja, padahal validitas sufiks bergantung pada kata yang telah dipakai (misalnya tiap kata maksimal sekali).</p>
</details>
<details>
<summary><h3>B. Kapan Memoization Gagal: Ketergantungan Jalur (Path-Dependent State)</h3></summary>
<p><strong>Catatan:</strong> Mengidentifikasi sifat Markov (memoryless) pada keadaan agar caching tidak keliru saat riwayat jalur memengaruhi masa depan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menentukan apakah variabel keadaan cukup sebagai kunci cache atau perlu memuat informasi jalur yang telah dilalui.</p>
<h4>Poin bahasan</h4><ul><li>Memoization hanya sah jika dua jalur berbeda yang tiba di kunci keadaan K memiliki himpunan kelanjutan valid yang persis sama (sifat Markov).</li><li>Pada Word Search atau Siklus Hamilton, tiba di sel/simpul u lewat jalur A vs jalur B membuat sel yang terpakai berbeda — kunci u saja TIDAK cukup!</li><li>Jika riwayat yang memengaruhi masa depan hanya berupa himpunan simpul terkunjungi pada graf kecil (n ≤ 20), barulah ia bisa diringkas menjadi Bitmask State (15.C).</li></ul>
<h4>Definisi &amp; notasi</h4><p>Suatu fungsi rekursif bersifat path-independent jika keluaran f(state) hanya ditentukan oleh state saat ini, bukan urutan transisi menuju state tersebut.</p>
<h4>Rumus &amp; prosedur</h4><p>Uji kelayakan memo: apakah future_valid(jalur_1) == future_valid(jalur_2) untuk semua jalur menuju kunci K? Jika TIDAK, jangan cache hanya dengan kunci K!</p>
<h4>Contoh &amp; latihan</h4><p>Pada masalah Unique Paths III (8.C), tikus tiba di sel (1, 1) melalui jalur A yang sudah mengunjungi (0, 1) dan jalur B yang belum mengunjungi (0, 1). Jika kita melakukan memo[(1, 1)], maka jalur B akan salah mewarisi hasil kegagalan atau keberhasilan jalur A! Kunci keadaan sejati adalah ((1, 1), bitmask_sel_terkunjungi). Latihan: Pada masalah koin di mana tiap koin boleh dipakai maksimal 1 kali, apakah kunci memo(sisa_target) saja cukup tanpa indeks?</p>
<h4>Batas Cakupan</h4><p>Fokus pada analisis ketergantungan jalur; kompresi riwayat menjadi bitmask dibahas di 15.C.</p>
<h4>Keterkaitan</h4><p>Membatasi penggunaan memoization 15.A secara aman, lalu memformalkan pengkodean riwayat ke bitmask di 15.C. Sumber: Skiena, Algorithm Design Manual Ed. 3 (2020) §10.2; Erickson, Algorithms (2019) §2.3 & §3.6.</p>
<h4>Kesalahan umum</h4><p>Menambahkan @lru_cache(None) tanpa pertimbangan pada Backtracking yang membaca atau mengubah array global visited[].</p>
</details>
<details>
<summary><h3>C. Bitmask State Compression untuk Graf/Grid Kecil (n ≤ 20)</h3></summary>
<p><strong>Catatan:</strong> Mengemas elemen atau simpul yang telah dikunjungi ke bilangan bulat n-bit untuk di-hash, dibandingkan, atau di-memo.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memampatkan himpunan visited berukuran n ≤ 20 menjadi integer bitmask dan melakukan operasi keanggotaan dalam O(1).</p>
<h4>Poin bahasan</h4><ul><li>Sebuah set boolean beranggotakan n ≤ 20 elemen menempati tepat 1 integer 32-bit (2^{20} = 1.048.576 keadaan unik).</li><li>Operasi himpunan menjadi instruksi mesin tunggal: cek anggota (mask >> i) & 1, tambah elemen mask | (1 << i), hapus mask ^ (1 << i).</li><li>Pada Backtracking dengan visited bitmask (seperti TSP kecil atau Unique Paths III), mem-pass integer mask sebagai parameter nilai menghilangkan kebutuhan unchoose manual!</li></ul>
<h4>Definisi &amp; notasi</h4><p>Bitmask State Compression adalah bijeksi dari himpunan bagian S ⊆ {0, ..., n-1} ke bilangan bulat M = ∑_{i ∈ S} 2^i ∈ [0, 2^n - 1].</p>
<h4>Rumus &amp; prosedur</h4><p>Semua n elemen sudah terpakai jika mask == (1 << n) - 1. Menggabungkan (pos, mask) memungkinkan memoization pada masalah path-dependent berukuran n ≤ 20.</p>
<h4>Contoh &amp; latihan</h4><p>Pada masalah 'Can I Win' (memilih angka 1..N tanpa pengulangan hingga jumlah ≥ target): status angka terpakai untuk N = 15 muat dalam satu 15-bit integer mask (maks 32.768 keadaan!). Dua urutan pilihan (ambil 1 lalu 3 vs ambil 3 lalu 1) sama-sama menghasilkan mask = 0101_2 = 5 dan total = 4! Karena urutan tidak memengaruhi sisa angka, memo[mask] langsung sah dan memangkas pohon 15! ≈ 1,3 × 10^{12} menjadi hanya ≤ 32.768 keadaan! Latihan: Tuliskan ekspresi bitwise untuk mengecek apakah elemen ke-4 belum dipakai dan menandainya.</p>
<h4>Batas Cakupan</h4><p>Fokus pada bitmask sebagai kunci state Backtracking/Memoization (n ≤ 20); Bitmask DP bottom-up dibahas di Buku 08.</p>
<h4>Keterkaitan</h4><p>Menyelesaikan kebuntuan 15.B melalui kompresi riwayat, sebelum menangani keadaan besar yang tak muat di bitmask lewat Undo Log di 15.D. Sumber: Laaksonen, Competitive Programmer's Handbook (2018) §10.1–§10.2; Halim dkk., Competitive Programming 4 Book 1 (2020) §3.2.</p>
<h4>Kesalahan umum</h4><p>Menggunakan bitmask dan memoization untuk n = 30 (2^{30} entri = gigabyte memori), melampaui RAM yang tersedia.</p>
</details>
<details>
<summary><h3>D. Incremental State Update (Undo Log / Delta Stack) untuk State Besar</h3></summary>
<p><strong>Catatan:</strong> Menghindari penyalinan papan atau domain O(N) tiap kedalaman dengan mencatat hanya perubahan kecil (trail/delta).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menerapkan Trail / Undo Log agar biaya membuat dan membatalkan cabang sebanding dengan jumlah perubahan.</p>
<h4>Poin bahasan</h4><ul><li>Menyalin seluruh struktur domain CSP (81 set Sudoku) di setiap tingkat rekursi membuang memori dan waktu O(81) per langkah.</li><li>Dengan Undo Log (Trailing), sebelum memodifikasi sel/variabel apa pun, dorong pasangan (alamat_variabel, nilai_lama) beserta penanda batas frame (checkpoint) ke satu tumpukan trail.</li><li>Saat backtrack dari kedalaman k, cukup pop trail hingga kembali ke checkpoint kedalaman k dan pulihkan nilai lamanya.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Trailing (Undo Log) adalah mekanisme pemulihan state in-place yang mencatat tuple perubahan Δ = (var_id, old_val) pada stack terpisah sehingga waktu undo proporsional terhadap |Δ|, bukan ukuran total state |S|.</p>
<h4>Rumus &amp; prosedur</h4><p>Biaya per simpul turun dari O(|State|) penyalinan penuh menjadi O(|Δ|) pembaruan inkremental — penting bagi DSU with Rollback dan CSP Solver.</p>
<h4>Contoh &amp; latihan</h4><p>Pada Sudoku dengan Forward Checking (6.B), penempatan angka di (0,0) mungkin hanya menghapus kandidat pada 4 dari 20 sel tetangga. Alih-alih menyalin 81 domain set sebelum rekursi, kita dorong 4 entri ((r,c), bit_dihapus) ke undo_stack dengan mark = len(undo_stack). Saat backtrack, cukup jalankan while len(undo_stack) &gt; mark: restore(undo_stack.pop()) — hanya 4 operasi alih-alih 81! Latihan: Mengapa DSU (Disjoint Set Union) dalam Backtracking wajib memakai rollback stack alih-alih path compression?</p>
<h4>Batas Cakupan</h4><p>Fokus pada undo log untuk state besar; DSU with Rollback untuk Dynamic Connectivity dibahas di Buku 11.</p>
<h4>Keterkaitan</h4><p>Mengatasi ukuran state besar yang tak muat dalam bitmask 15.C dan memformalkan restore Forward Checking 6.B, sebelum membahas batas kedalaman rekursi di 15.E. Sumber: Russell & Norvig, AI: A Modern Approach Ed. 4 (2020) §6.2; Rossi dkk., Handbook of Constraint Programming (2006) Bab 14.</p>
<h4>Kesalahan umum</h4><p>Memulihkan Undo Log secara FIFO, bukan LIFO, sehingga nilai rusak jika variabel sama diubah dua kali dalam satu langkah.</p>
</details>
<details>
<summary><h3>E. Manajemen Memori Rekursi & Pencegahan Stack Overflow pada Kedalaman Tinggi</h3></summary>
<p><strong>Catatan:</strong> Mengelola batas call stack, seperti 1.000 frame di Python atau 8 MB di C++, serta mengoptimalkan ukuran stack frame.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghitung kedalaman rekursi yang aman dan memilih stack eksplisit atau pengurangan variabel lokal saat kedalaman mencapai 10^4+.</p>
<h4>Poin bahasan</h4><ul><li>Bahasa seperti Python memiliki batas rekursi default 1.000 frame (sys.getrecursionlimit()), sedangkan C++/Java dibatasi ukuran thread stack OS (1–8 MB).</li><li>Setiap variabel lokal dan parameter yang dibawa dalam fungsi rekursif memperbesar ukuran tiap frame di call stack.</li><li>Untuk kedalaman &gt; 5.000 (misal graf rantai atau puzzle panjang), konversi ke tumpukan eksplisit di heap (1.D) jauh lebih aman daripada sekadar menaikkan recursionlimit.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Stack Overflow terjadi ketika kedalaman rekursi d dikalikan ukuran stack frame F melebihi kapasitas segmen stack yang dialokasikan oleh runtime atau sistem operasi.</p>
<h4>Rumus &amp; prosedur</h4><p>Kedalaman maksimum aman ≈ Stack_Limit_Bytes / Frame_Size_Bytes. Misal stack 8 MB dan frame 64 byte → batas teoretis ~125.000 frame.</p>
<h4>Contoh &amp; latihan</h4><p>Pada masalah Unique Paths grid 100×100 (kedalaman hingga 10.000 langkah) di Python: rekursi langsung melempar RecursionError pada langkah ke-1.000! Meski sys.setrecursionlimit(20000) bisa menunda galat, tiap frame Python memakan ~200–500 byte dan bisa memicu segfault di batas OS. Solusi paling tangguh: pindahkan state kunjungan ke heap stack eksplisit (1.D) yang mampu menampung jutaan frame dalam memori RAM biasa. Latihan: Mengapa memindahkan array state dari parameter fungsi menjadi variabel global/class memperkecil ukuran stack frame?</p>
<h4>Batas Cakupan</h4><p>Fokus pada memori eksekusi Backtracking; pengujian dan profiling dibahas di Bab 16.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 15 dan melengkapi konversi tumpukan eksplisit 1.D, sebelum masuk ke teknik pengujian dan debugging di Bab 16.A. Sumber: Sedgewick & Wayne, Algorithms Ed. 4 (2011) §1.3; Laaksonen, Competitive Programmer's Handbook (2018) §5.3.</p>
<h4>Kesalahan umum</h4><p>Menaikkan sys.setrecursionlimit(10**6) tanpa mempertimbangkan ukuran stack OS, sehingga program dapat crash dengan segmentation fault.</p>
</details>
</details>
<details>
<summary><h2>Bab 16: Pengujian, Debugging, & Analisis Performa Backtracking</h2></summary>
<p><strong>Catatan:</strong> Membekali pembaca dengan teknik praktis melacak bug rekursi, menghindari jebakan mutasi referensi, melakukan profiling pruning, serta memverifikasi kebenaran solver.</p>
<details>
<summary><h3>A. Visualisasi & Pelacakan Pohon Rekursi (Indentasi Kedalaman & Node Counter)</h3></summary>
<p><strong>Catatan:</strong> Menambahkan log berindentasi sesuai kedalaman rekursi dan penghitung simpul untuk memvisualisasikan Backtracking.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menulis trace logger berindentasi pada instans kecil untuk menemukan cabang gagal atau pruning yang terlewat.</p>
<h4>Poin bahasan</h4><ul><li>Mencetak log dengan indentasi '  ' * depth menampilkan persis struktur pohon panggilan, nilai kandidat yang dicoba, dan titik backtrack.</li><li>Menambahkan parameter debug seperti node_count dan prune_count mengungkap apakah suatu teknik pruning benar-benar memangkas cabang.</li><li>Selalu lakukan tracing hanya pada instans mini (n ≤ 4) agar keluaran konsol tetap terbaca manusia.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Recursion Tree Tracing adalah instrumentasi sementara pada fungsi Backtracking yang mencetak entri (choose), alasan pemangkasan (prune), solusi daun, dan keluar (unchoose) per tingkat kedalaman d.</p>
<h4>Rumus &amp; prosedur</h4><p>Format log efektif: print(f"{'  '*d}[d={d}] try={c} state={state} -> {status}"). Hitung rasio efisiensi pruning = 1 - (nodes_pruned_tree / nodes_raw_tree).</p>
<h4>Contoh &amp; latihan</h4><p>Pada Sum of Subsets [3, 5, 7], target 8 dengan trace berindentasi: '[d=0] try 3 sum=3' -> '[d=1] try 5 sum=8 => SOLUSI!', lalu '[d=1] unchoose 5', '[d=1] try 7 sum=10 => PRUNE (>8)', '[d=0] unchoose 3', '[d=0] try 5 sum=5' -> '[d=1] try 7 sum=12 => PRUNE'. Dari 7 baris log singkat langsung terlihat apakah 'unchoose' bekerja benar dan berapa simpul yang terpangkas. Latihan: Rancang log indentasi 2 level untuk permutasi [1, 2].</p>
<h4>Batas Cakupan</h4><p>Fokus pada instrumentasi debugging lokal; profiler tingkat sistem di luar cakupan buku ini.</p>
<h4>Keterkaitan</h4><p>Mengawali Bab 16 dengan teknik observasi pohon rekursi Bab 1, sebelum membedah tiga bug paling sering terjadi di 16.B. Sumber: Skiena, Algorithm Design Manual Ed. 3 (2020) §9.1; Sedgewick & Wayne, Algorithms Ed. 4 (2011) §1.1.</p>
<h4>Kesalahan umum</h4><p>Menjalankan print trace di dalam loop untuk instans besar (n = 15), sehingga I/O terminal memperlambat program ribuan kali.</p>
</details>
<details>
<summary><h3>B. Jebakan Klasik Backtracking: Lupa Undo, Mutasi Referensi, & Shallow Copy</h3></summary>
<p><strong>Catatan:</strong> Mengidentifikasi tiga sumber bug fatal pada kode Backtracking di berbagai bahasa modern.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mendiagnosis dan memperbaiki referensi list bersama, undo yang terlupa saat early return, serta shallow copy matriks 2D.</p>
<h4>Poin bahasan</h4><ul><li>Mutasi Referensi (Aliasing): res.append(path) hanya menyimpan pointer ke list path yang sama; saat path.pop() dieksekusi sampai kosong, seluruh isi res ikut menjadi [[]]!</li><li>Lupa Undo saat Early Return: jika ada return True/False di tengah blok setelah memodifikasi state global, baris unchoose di bawahnya tidak ikut tereksekusi.</li><li>Shallow Copy Grid 2D: grid.copy() di Python/Java hanya menyalin baris luar sehingga baris-baris di dalamnya tetap merujuk ke memori yang sama.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Reference Aliasing Bug pada Backtracking terjadi ketika dua simpul atau daftar hasil berbagi alamat memori objek mutable yang sama akibat tidak melakukan salinan dalam (deep/slice copy).</p>
<h4>Rumus &amp; prosedur</h4><p>Perbaikan baku: gunakan path[:] / list(path) saat menyimpan solusi 1D; gunakan [row[:] for row in board] untuk papan 2D; dan letakkan unchoose di semua jalur keluar atau pakai blok try-finally.</p>
<h4>Contoh &amp; latihan</h4><p>Kode salah: if idx == n: ans.append(curr); return. Untuk input [1, 2], ans seharusnya [[1,2],[1],[2],[]], tetapi kode salah menghasilkan [[],[],[],[]] karena curr terus di-pop hingga kosong di akhir rekursi! Demikian pula pada N-Queens, menyimpan papan memakai board.copy() membuat semua solusi terlihat identik dengan kondisi papan terakhir yang sudah bersih kembali menjadi '.'! Latihan: Tunjukkan cara aman mengembalikan status visited sebelum melakukan return True pada mode First-Solution.</p>
<h4>Batas Cakupan</h4><p>Fokus pada bug bahasa imperatif/berreferensi; manajemen memori tingkat kompiler di luar cakupan.</p>
<h4>Keterkaitan</h4><p>Menindaklanjuti pelacakan 16.A dengan daftar bug paling umum, sebelum mengukur metrik kinerja pruning di 16.C. Sumber: Skiena, Algorithm Design Manual Ed. 3 (2020) §9.1; Laaksonen, Competitive Programmer's Handbook (2018) §5.3.</p>
<h4>Kesalahan umum</h4><p>Menyalin list 2D dengan [[0]*n]*n sehingga semua baris merujuk ke objek list yang sama.</p>
</details>
<details>
<summary><h3>C. Pengukuran Faktor Percabangan Efektif & Profiling Titik Pemangkasan</h3></summary>
<p><strong>Catatan:</strong> Mengukur apakah aturan pruning benar-benar mengurangi waktu atau justru memperlambat karena overhead pemeriksaan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghitung trade-off biaya cek pruning per simpul dan jumlah simpul yang berhasil dipangkas.</p>
<h4>Poin bahasan</h4><ul><li>Tidak semua pruning menguntungkan: sebuah uji kelayakan berbiaya O(n^2) yang hanya memangkas 5% simpul justru memperlambat total waktu eksekusi.</li><li>Waktu total eksekusi adalah T = N_simpul × T_per_simpul; pruning menguntungkan hanya jika penurunan rasio N_simpul lebih besar dari kenaikan T_per_simpul.</li><li>Gunakan penghitung per kedalaman (nodes_at_depth[d]) untuk melihat di kedalaman mana ledakan cabang paling banyak terjadi.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Pruning Trade-off Ratio adalah perbandingan (N_lama · t_lama) / (N_baru · t_baru), di mana teknik pruning layak dipertahankan jika rasio &gt; 1 secara konsisten pada kasus sulit.</p>
<h4>Rumus &amp; prosedur</h4><p>Overhead batas impas: jika pruning mengurangi jumlah simpul sebesar p (0 &lt; p &lt; 1), biaya per simpul t_baru tidak boleh melebihi t_lama / (1 - p).</p>
<h4>Contoh &amp; latihan</h4><p>Misal pada Sudoku tanpa MRV, t_lama = 1 μs/simpul dengan N_lama = 500.000 simpul → T_lama = 500 ms. Menambahkan pengecekan MRV + bitmask menaikkan t_baru sedikit menjadi 1,5 μs/simpul, namun N_baru anjlok menjadi 2.000 simpul → T_baru = 3 ms (166× lebih cepat!). Sebaliknya, jika seseorang menjalankan AC-3 penuh O(81·9^3) di tiap simpul Sudoku mudah di mana N hanya turun dari 100 ke 40, waktu total justru membengkak! Latihan: Jika pruning memangkas 75% simpul (p=0,75), berapa kali lipat maksimal kenaikan t_per_simpul yang masih impas?</p>
<h4>Batas Cakupan</h4><p>Fokus pada trade-off empiris N_simpul vs biaya per simpul; teori faktor percabangan b* dirumuskan di Bab 3.E.</p>
<h4>Keterkaitan</h4><p>Mengukur dampak kuantitatif bug-free solver 16.B bersama metrik 3.E, sebelum menguji kebenaran terhadap Brute-Force Oracle di 16.D. Sumber: Russell & Norvig, AI: A Modern Approach Ed. 4 (2020) §3.6 & §6.3; Hooker (1995), Journal of Heuristics 1(1).</p>
<h4>Kesalahan umum</h4><p>Menambahkan pruning kompleks, seperti flood-fill berulang, tanpa mengukur dampaknya pada waktu eksekusi.</p>
</details>
<details>
<summary><h3>D. Uji Kebenaran via Brute-Force Oracle pada Instans Kecil (n ≤ 8)</h3></summary>
<p><strong>Catatan:</strong> Memastikan pruning dan symmetry breaking tidak membuang solusi valid melalui stress-testing otomatis.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membangun kerangka stress-testing (Brute-Force Oracle) untuk memvalidasi solver Backtracking teroptimasi pada ribuan kasus acak kecil.</p>
<h4>Poin bahasan</h4><ul><li>Pemangkasan agresif dan symmetry breaking sangat rentan mengalami off-by-one yang diam-diam membuang sebagian solusi valid.</li><li>Tulis versi Brute-Force murni (tanpa pruning sama sekali) yang lambat tetapi pasti benar sebagai Oracle pada n ≤ 8.</li><li>Jalankan generator kasus acak ribuan kali untuk membandingkan himpunan keluaran Oracle dan solver teroptimasi hingga ditemukan kasus penyangkal terkecil!</li></ul>
<h4>Definisi &amp; notasi</h4><p>Differential / Oracle Testing menjalankan pasangan (Solver_Naif(input), Solver_Pruned(input)) pada ribuan input acak berukuran kecil dan menguji kesamaan keluaran (set/jumlah solusi) di setiap iterasi.</p>
<h4>Rumus &amp; prosedur</h4><p>Loop stress-test: untuk i = 1..10.000: X = random_instance(n ≤ 8); assert sorted(oracle(X)) == sorted(fast_solver(X)).</p>
<h4>Contoh &amp; latihan</h4><p>Saat menguji N-Queens bitmask + simetri (4.D) untuk n = 1..10: Oracle permutasi sederhana menghasilkan jumlah solusi [1, 0, 0, 2, 10, 4, 40, 92, 352, 724]. Jika solver simetri kita lupa aturan khusus kolom tengah pada n ganjil dan menghasilkan [1, 0, 0, 2, 12, 4, ...], Oracle langsung menangkap bug tepat pada n = 5 dalam &lt; 0,1 detik! Latihan: Rancang generator kasus acak kecil untuk menguji solver Partition to k Equal Sum Subsets.</p>
<h4>Batas Cakupan</h4><p>Fokus pada pengujian diferensial otomatis; pembuktian formal perangkat lunak di luar cakupan.</p>
<h4>Keterkaitan</h4><p>Memastikan seluruh optimasi 16.C tetap menjaga kebenaran 100%, sebelum menerapkan optimasi konstanta level kode di 16.E. Sumber: Laaksonen, Competitive Programmer's Handbook (2018) §1.3; Skiena, Algorithm Design Manual Ed. 3 (2020) §1.4.</p>
<h4>Kesalahan umum</h4><p>Menguji solver hanya pada 1–2 contoh, sehingga bug kasus tepi seperti n=1, input kosong, atau duplikat penuh lolos ke produksi.</p>
</details>
<details>
<summary><h3>E. Optimasi Konstanta: Pre-alokasi Array, Inlining, & Early Exit</h3></summary>
<p><strong>Catatan:</strong> Mengurangi faktor konstanta dalam inner loop rekursi yang dipanggil jutaan kali per detik.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengidentifikasi dan menghilangkan alokasi heap berulang dalam fungsi rekursif Backtracking.</p>
<h4>Poin bahasan</h4><ul><li>Setiap pembuatan list/set baru (new ArrayList / set()) di dalam fungsi rekursif memicu alokasi heap dan Garbage Collection jutaan kali.</li><li>Pre-alokasi array hasil sementara berukuran tetap path[0..n-1] dan array penanda di luar fungsi, lalu kirim hanya indeks kedalaman depth.</li><li>Hentikan loop atau keluar seketika (Early Exit) saat target tercapai atau batas gagal terdeteksi sebelum memanggil fungsi rekursif.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Zero-Allocation Backtracking menjaga agar di sepanjang seluruh panggilan rekursif dari akar hingga daun tidak ada alokasi memori dinamis (kecuali saat menyalin solusi final di daun).</p>
<h4>Rumus &amp; prosedur</h4><p>Penghematan: bila pohon punya 10^6 simpul dan 10^2 daun, memindahkan alokasi dari simpul internal ke daun memangkas jumlah alokasi hingga 10.000× lipat!</p>
<h4>Contoh &amp; latihan</h4><p>Pada masalah Permutasi atau N-Queens (n = 12, ~856 ribu simpul): versi yang membuat salinan `used | {i}` (set baru di tiap simpul) memakan waktu ~1,2 detik di Python, sedangkan versi yang memakai pre-allocated boolean array `used[i] = True / False` (atau integer bitmask) berjalan dalam ~0,15 detik — 8× lebih cepat dengan kompleksitas asimtotik yang persis sama! Latihan: Identifikasi alokasi tersembunyi pada ekspresi `backtrack(idx + 1, path + [nums[idx]])`.</p>
<h4>Batas Cakupan</h4><p>Fokus pada optimasi konstanta yang independen dari bahasa; tuning arsitektur CPU (SIMD) di luar cakupan.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 16 dengan penyempurnaan performa tingkat implementasi setelah validasi 16.D, sebelum beralih ke studi kasus rekayasa NP-Complete di Bab 17.A. Sumber: Laaksonen, Competitive Programmer's Handbook (2018) §5.3–§5.4; Bentley, Programming Pearls Ed. 2 (1999) Kolom 9.</p>
<h4>Kesalahan umum</h4><p>Menggunakan `path + [x]` pada tiap rekursi, yang diam-diam menyalin seluruh array O(d) di setiap simpul.</p>
</details>
</details>
<details>
<summary><h2>Bab 17: Studi Kasus Terpadu Rekayasa & Kompleksitas NP-Complete</h2></summary>
<p><strong>Catatan:</strong> Menghubungkan Backtracking dengan teori NP-Completeness, memodelkan sistem nyata (penjadwalan & routing), serta membandingkannya dengan SAT/CSP Solver.</p>
<details>
<summary><h3>A. Pemetaan Masalah NP-Complete ke Kerangka Backtracking & Batas Skala n</h3></summary>
<p><strong>Catatan:</strong> Memetakan masalah NP-Complete klasik (3-SAT, Clique, Vertex Cover, Graph Coloring) ke Backtracking dan menelaah batas skala n praktis.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menaksir nilai maksimum n yang layak untuk Backtracking eksak berdasarkan kompleksitas cabang masalah.</p>
<h4>Poin bahasan</h4><ul><li>Hampir seluruh masalah NP-Complete (Buku 08/11) di dunia nyata tidak memiliki algoritma polinomial, sehingga dipecahkan secara eksak memakai Backtracking ter-pruning atau Branch-and-Bound.</li><li>Batas skala n dalam ~1 detik (~10^8 operasi): O(2^n) layak untuk n ≤ 25; O(n!) layak untuk n ≤ 11 (atau n ≤ 15 dengan pruning kuat seperti N-Queens); O(3^n) layak untuk n ≤ 16.</li><li>Pada 3-SAT (algoritma DPLL), propagasi unit clause dan pure literal adalah bentuk khusus Forward Checking (6.B) atas variabel boolean.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Algoritma DPLL (Davis-Putnam-Logemann-Loveland, 1962) adalah kerangka Backtracking kanonik untuk masalah SAT yang memadukan percabangan literal dengan Unit Propagation dan Pure Literal Elimination.</p>
<h4>Rumus &amp; prosedur</h4><p>Estimasi batas waktu 10^8 operasi/detik: 2^{25} ≈ 3,3·10^7 (aman); 11! ≈ 3,99·10^7 (aman); 12! ≈ 4,79·10^8 (rawan TLE tanpa pruning).</p>
<h4>Contoh &amp; latihan</h4><p>Uji formula 3-SAT: (x_1 ∨ x_2 ∨ x_3) ∧ (¬x_1 ∨ x_2) ∧ (¬x_2). Unit clause (¬x_2) langsung memaksa x_2 = False (Unit Propagation!). Menyisipkan x_2 = False ke klausa kedua (¬x_1 ∨ False) menghasilkan unit clause baru (¬x_1), memaksa x_1 = False! Terakhir klausa pertama menjadi (False ∨ False ∨ x_3), memaksa x_3 = True. Seluruh formula terpecahkan dalam 0 percabangan tebakan! Latihan: Taksir batas n maksimum untuk kompleksitas O(4^n) dalam batas 10^8 operasi.</p>
<h4>Batas Cakupan</h4><p>Fokus pada pemetaan NP-Complete ke Backtracking dan DPLL dasar; reduksi Cook-Levin serta aproksimasi polinomial dibahas di Buku 09/11.</p>
<h4>Keterkaitan</h4><p>Menghubungkan teori NP-Completeness (Cormen Bab 34) dengan arsitektur CSP Bab 6, sebelum merancang solver penjadwalan nyata di 17.B. Sumber: Cormen dkk., Intro. Algorithms Ed. 4 (2022) §34.4; Davis, Logemann, & Loveland (1962), Comm. ACM 5(7).</p>
<h4>Kesalahan umum</h4><p>Menganggap masalah NP-Complete mustahil dipecahkan eksak, padahal Backtracking + pruning sering efektif pada skala bisnis nyata.</p>
</details>
<details>
<summary><h3>B. Desain Solver Penjadwalan Ujian / Ruangan Berbasis CSP + Backtracking</h3></summary>
<p><strong>Catatan:</strong> Merancang penjadwalan universitas dengan memisahkan hard constraints (wajib) dari soft constraints (preferensi).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memodelkan penjadwalan ujian/ruangan sebagai CSP bertingkat dan menyelesaikannya dengan MRV + Forward Checking.</p>
<h4>Poin bahasan</h4><ul><li>Hard constraints (wajib terpenuhi): dua ujian dengan mahasiswa irisan tidak boleh se-slot waktu, kapasitas ruang ≥ peserta, dan 1 ruang maksimal 1 ujian per slot.</li><li>Soft constraints (dioptimalkan lewat Branch-and-Bound): meminimalkan mahasiswa yang ujian dua kali berturut-turut di hari yang sama.</li><li>Pemodelan variabel tiap ujian E_i → pasangan (slot_waktu, ruang) dengan MRV memilih ujian ber-peserta terbanyak atau ber-konflik terbanyak lebih dulu.</li></ul>
<h4>Definisi &amp; notasi</h4><p>University Timetabling CSP adalah pemetaan ujian E = {E_1..E_n} ke (t, r) ∈ T × R yang memenuhi seluruh hard constraints dan meminimalkan penalti soft constraints.</p>
<h4>Rumus &amp; prosedur</h4><p>Graf konflik ujian G_C: simpul adalah ujian E_i, sisi (E_i, E_j) ada jika ada minimal 1 mahasiswa mengambil keduanya (reduksi langsung ke m-Coloring 9.A untuk T slot waktu!).</p>
<h4>Contoh &amp; latihan</h4><p>Empat ujian E1(80 mhs), E2(40 mhs), E3(30 mhs), E4(20 mhs) pada 2 ruang (R_besar=100, R_kecil=50) dan 2 slot waktu (Pagi, Siang); konflik: E1-E2, E1-E3, E2-E4. E1 hanya muat di R_besar (domain hanya 2 pilihan: (Pagi, R_besar) atau (Siang, R_besar) → MRV memilih E1!). Tetapkan E1=(Pagi, R_besar). FC menghapus (Pagi, R_besar) dari semua ujian dan menghapus slot Pagi dari E2 & E3. Maka E2 wajib ke Siang (R_besar atau R_kecil), dst., selesai dalam beberapa langkah! Latihan: Jika E2 dan E3 tidak boleh di slot sama karena ruang besar sudah penuh, bagaimana FC mendeteksinya?</p>
<h4>Batas Cakupan</h4><p>Fokus pada desain CSP + B&B untuk skala kecil-menengah; Simulated Annealing untuk ribuan ujian di luar cakupan.</p>
<h4>Keterkaitan</h4><p>Menggabungkan m-Coloring 9.A, CSP 6.B–D, dan B&B 13.A ke studi kasus rekayasa pertama, sebelum membahas Facility Location di 17.C. Sumber: Russell & Norvig, AI: A Modern Approach Ed. 4 (2020) Bab 6; Carter & Laporte (1996), PATAT Proceedings.</p>
<h4>Kesalahan umum</h4><p>Memodelkan slot waktu × ruang per mahasiswa sehingga variabel membengkak menjadi ribuan, bukan sebanyak mata kuliah.</p>
</details>
<details>
<summary><h3>C. Optimasi Penempatan Fasilitas & Routing Skala Kecil via Branch-and-Bound</h3></summary>
<p><strong>Catatan:</strong> Memecahkan Vehicle Routing / Capacitated Facility Location skala kecil dengan batas bawah optimistik dan pemangkasan kapasitas.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menurunkan Lower Bound cepat untuk penempatan gudang dan pengiriman kendaraan berkapasitas (CVRP) skala kecil.</p>
<h4>Poin bahasan</h4><ul><li>Pada Capacitated Facility Location (pilih subset gudang buka F_open ⊆ F dengan biaya buka f_i + biaya kirim c_{ij}), cabang memutuskan apakah gudang i dibuka atau ditutup.</li><li>Lower Bound di simpul parsial: biaya gudang yang sudah pasti dibuka + untuk tiap pelanggan j, jarak minimum ke gudang yang masih mungkin dibuka.</li><li>Pada Vehicle Routing (CVRP, n ≤ 15 pelanggan), tambahan kapasitas kendaraan Q memicu pemangkasan dini saat muatan melebihi Q.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Capacitated Facility Location B&B mencari vektor biner y_i ∈ {0, 1} untuk meminimalkan ∑ f_i y_i + ∑_{j} min_{i: y_i=1} c_{ij} dengan tetap memenuhi batas kapasitas gudang.</p>
<h4>Rumus &amp; prosedur</h4><p>Lower Bound cepat di simpul k (keputusan y_1..y_k sudah tetap): LB = ∑_{i≤k} f_i y_i + ∑_{j} min_{i ∈ (buka ∪ belum_diputuskan)} c_{ij}.</p>
<h4>Contoh &amp; latihan</h4><p>Dua kandidat gudang G1 (biaya buka 10), G2 (biaya buka 12) melayani 2 toko T1, T2 dengan biaya kirim G1→[2, 8] dan G2→[7, 3]. Di akar: min kirim ke T1 adalah 2 (dari G1), ke T2 adalah 3 (dari G2), plus minimal buka 1 gudang (10) → LB = 15. Cabang buka hanya G1: biaya = 10 + 2 + 8 = 20 (incumbent U = 20). Cabang buka G1 dan G2: biaya buka saja sudah 10 + 12 = 22 &gt; 20 → langsung dipangkas! Cabang tutup G1, buka G2: 12 + 7 + 3 = 22 &gt; 20 → dipangkas! Optimal: buka G1 saja (biaya 20)! Latihan: Hitung biaya optimal jika biaya buka G2 turun menjadi 6.</p>
<h4>Batas Cakupan</h4><p>Fokus pada solusi eksak skala kecil via B&B; formulasi MILP untuk ribuan pelanggan di luar cakupan.</p>
<h4>Keterkaitan</h4><p>Memperluas aplikasi B&B Bab 13 ke masalah logistik diskret, sebelum membandingkan solver custom dengan SAT/CSP solver umum di 17.D. Sumber: Lawler & Wood (1966), Operations Research 14(4); Toth & Vigo, Vehicle Routing (2014) Bab 2.</p>
<h4>Kesalahan umum</h4><p>Tidak memasukkan biaya tetap minimum pembukaan 1 gudang pada Lower Bound awal, sehingga cabang tutup-semua tidak terdeteksi.</p>
</details>
<details>
<summary><h3>D. Perbandingan Empiris Solver Backtracking Custom vs SAT/CSP Solver Umum</h3></summary>
<p><strong>Catatan:</strong> Menentukan kapan Backtracking khusus lebih cepat daripada reduksi masalah ke SAT/CP-SAT Solver, seperti OR-Tools / MiniSat.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menimbang biaya pemodelan, kecepatan eksekusi, dan fleksibilitas solver custom versus solver deklaratif modern.</p>
<h4>Poin bahasan</h4><ul><li>Solver Backtracking custom (seperti DLX Sudoku atau N-Queens bitmask) menang telak pada konstanta kecepatan dan zero-dependency karena mengeksploitasi struktur domain secara langsung.</li><li>SAT/CSP Solver modern (CDCL + nogood learning) unggul drastis ketika konstrain heterogen kompleks (misal 15 aturan jadwal bisnis berbeda yang terus berubah).</li><li>Mengubah 50 aturan penjadwalan menjadi klausa SAT/CP-SAT memakan waktu pemodelan jauh lebih singkat dan tahan terhadap perubahan syarat bisnis.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Pendekatan Imperatif (Custom Backtracking) mengodekan algoritma pencarian dan pruning secara manual, sedangkan pendekatan Deklaratif (CP-SAT/SAT) hanya memodelkan variabel dan konstrain lalu menyerahkan strategi cabang ke mesin solver.</p>
<h4>Rumus &amp; prosedur</h4><p>Aturan rekayasa: pakai Custom Backtracking jika struktur seragam & butuh latensi mikrodetik; pakai CP-SAT/SAT jika aturan bisnis kompleks, heterogen, dan sering berubah.</p>
<h4>Contoh &amp; latihan</h4><p>Pada teka-teki Sudoku standar 9×9: solver DLX custom di C++ menyelesaikannya dalam ~0,1 ms, sedangkan mereduksinya ke 11.988 klausa CNF dan memanggil solver SAT butuh ~5–15 ms (termasuk parsing). Namun, pada kasus penjadwalan 200 perawat rumah sakit dengan 25 aturan cuti, lembur, dan sertifikasi yang berubah tiap kuartal, CP-SAT menyelesaikannya dengan ~100 baris model deklaratif, sementara Backtracking custom membutuhkan ribuan baris kode pruning rapuh! Latihan: Mengapa solver CDCL mampu belajar dari konflik (clause learning) yang tidak dimiliki Backtracking kronologis biasa?</p>
<h4>Batas Cakupan</h4><p>Fokus pada perbandingan arsitektural; arsitektur internal solver CDCL modern di luar cakupan.</p>
<h4>Keterkaitan</h4><p>Menyandingkan seluruh teknik buku ini terhadap ekosistem solver industri, sebelum membahas pola rekonstruksi vs pencacahan di 17.E. Sumber: Russell & Norvig, AI: A Modern Approach Ed. 4 (2020) §6.5 & §7.6; Rossi dkk., Handbook of Constraint Programming (2006) Bab 1.</p>
<h4>Kesalahan umum</h4><p>Menulis ulang solver Backtracking besar untuk penjadwalan industri dengan aturan ad-hoc, padahal masalah cukup dimodelkan dalam CP-SAT.</p>
</details>
<details>
<summary><h3>E. Pola Rekonstruksi Solusi vs Pencacahan Jumlah Solusi (Counting)</h3></summary>
<p><strong>Catatan:</strong> Membedakan struktur keluaran untuk tiga tugas: cek keberadaan (Decision), temukan semua konfigurasi (All-Solutions), dan hitung jumlahnya (Counting).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menyesuaikan nilai kembalian fungsi rekursif dan pemangkasan simetri dengan tiap mode keluaran.</p>
<h4>Poin bahasan</h4><ul><li>Mode Decision (boolean): langsung return True segera setelah solusi pertama ditemukan (early exit) dan boleh memakai LCV.</li><li>Mode All-Solutions (list): wajib menyalin solusi parsial di daun, tidak boleh early exit, dan harus memulihkan simetri jika ingin mencacah konfigurasi berlabel.</li><li>Mode Counting (integer): tidak perlu menyalin list path sama sekali (cukup tambah counter += 1 di daun), dan dapat memanfaatkan simetri dengan faktor pengali (misal 2× di N-Queens 4.D).</li></ul>
<h4>Definisi &amp; notasi</h4><p>Kontrak keluaran Backtracking menentukan arsitektur kontrol rekursi: f_decision → bool (short-circuit), f_count → int (akumulasi + faktor simetri), dan f_enum → List[Solution] (deep copy di daun).</p>
<h4>Rumus &amp; prosedur</h4><p>Penghematan memori Counting vs All-Solutions: Counting butuh O(d) ruang total terlepas dari jumlah solusi S, sedangkan All-Solutions butuh O(S · d) memori keluaran.</p>
<h4>Contoh &amp; latihan</h4><p>Pada N-Queens n = 14, terdapat 365.596 solusi valid. Menyimpan seluruh 365.596 array berukuran 14 di memori memakan puluhan megabyte dan alokasi objek masif; mode Counting hanya mengembalikan integer 365596 menggunakan memori konstan &lt; 1 KB dan 2× lebih cepat berkat simetri baris 0! Sementara mode Decision berhenti pada solusi pertama dalam hitungan mikrodetik (< 100 simpul). Latihan: Modifikasilah fungsi Counting agar juga mendukung mode 'K solusi pertama saja' tanpa membangkitkan sisa pohon.</p>
<h4>Batas Cakupan</h4><p>Fokus pada antarmuka tiga mode Backtracking; pencacahan eksak polinomial pada graf planar (FKT) di luar cakupan.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 17 dengan memperluas kontras 4.E ke semua masalah Backtracking, lalu masuk ke sintesis arsitektur akhir di Bab 18.A. Sumber: Knuth, TAOCP Vol. 4B (2022) §7.2.2; Skiena, Algorithm Design Manual Ed. 3 (2020) §9.1–§9.2.</p>
<h4>Kesalahan umum</h4><p>Menyimpan semua solusi dalam array raksasa padahal soal hanya meminta jumlah total, yang bisa mencapai jutaan.</p>
</details>
</details>
<details>
<summary><h2>Bab 18: Sintesis Arsitektur & Transisi ke Algoritma Graf (Buku 11)</h2></summary>
<p><strong>Catatan:</strong> Menyintesis seluruh pola desain, teknik pemangkasan, serta memetakan transisi alami dari pohon ruang keadaan Backtracking menuju algoritma graf umum di Buku 11.</p>
<details>
<summary><h3>A. Daftar Periksa Desain Backtracking 5-Langkah untuk Soal Baru</h3></summary>
<p><strong>Catatan:</strong> Menyusun protokol lima langkah, dari pemodelan tupel keputusan hingga verifikasi batas skala, sebelum menulis kode.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengikuti alur baku 5 langkah untuk merancang solver Backtracking yang benar, ringkas, dan cepat.</p>
<h4>Poin bahasan</h4><ul><li>Langkah 1 — Modelkan Keputusan & Tupel: tentukan apa yang dipilih di kedalaman k (tupel tetap vs variabel, ukuran kedalaman d).</li><li>Langkah 2 — Tentukan Pilihan & Konstrain: tulis daftar kandidat di tiap tingkat dan syarat kelayakan parsial.</li><li>Langkah 3 — Pasang Pemangkasan & Urutan: tambahkan Early Pruning, Symmetry Breaking, serta pengurutan Fail-First / Descending.</li><li>Langkah 4 — Pilih Struktur State & Undo: putuskan apakah cukup parameter nilai (bitmask), in-place array + unchoose, atau Undo Log.</li><li>Langkah 5 — Uji Skala & Oracle: pastikan kompleksitas sesuai batas n dan verifikasi dengan Brute-Force Oracle pada n ≤ 8.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Protokol 5-Langkah Desain Backtracking adalah alur kerja sistematis untuk menerjemahkan spesifikasi masalah kombinatorial menjadi kode rekursif berpemangkasan optimal.</p>
<h4>Rumus &amp; prosedur</h4><p>Rumus cepat kesiapan implementasi: State_Size + (Choose + Constraint + Explore + Unchoose) + Pruning_Checks + Base_Case.</p>
<h4>Contoh &amp; latihan</h4><p>Terapkan pada masalah 'Word Pattern II' (cocokkan pola 'abab' ke string 'redblueredblue'): (1) Kedalaman k = indeks karakter pola; (2) Pilihan = panjang substring 1..sisa; (3) Early Pruning: jika karakter pola sudah dipetakan ke string w, wajib cocok tepat dengan prefix saat ini tanpa bercabang, plus cek sisa panjang minimum! (4) State = dua map (char→word, word→char) + unchoose; (5) Uji pada 'abba' / 'dogcatcatdog' (True). Latihan: Terapkan 5 langkah tersebut pada masalah 'Additive Number'.</p>
<h4>Batas Cakupan</h4><p>Fokus pada metodologi desain Backtracking; daftar periksa Greedy dibahas di Buku 09 Bab 18.A.</p>
<h4>Keterkaitan</h4><p>Menyintesis seluruh Bab 1–17 menjadi prosedur siap pakai, sebelum memetakan pemilihan teknik pemangkasan di 18.B. Sumber: Skiena, Algorithm Design Manual Ed. 3 (2020) §9.1–§9.3; Erickson, Algorithms (2019) §2.1–§2.3.</p>
<h4>Kesalahan umum</h4><p>Menulis fungsi rekursif sebelum menentukan apakah pemetaan state memerlukan undo manual atau cukup diteruskan sebagai parameter nilai.</p>
</details>
<details>
<summary><h3>B. Pemilihan Teknik Pemangkasan Paling Berdampak per Tipe Masalah</h3></summary>
<p><strong>Catatan:</strong> Memetakan kelas masalah kombinatorial ke dua atau tiga teknik optimasi yang paling mempercepat penyelesaian.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memilih teknik pruning dan representasi data yang tepat tanpa trial-and-error.</p>
<h4>Poin bahasan</h4><ul><li>Masalah Penempatan Papan (N-Queens, Sudoku): Bitmask + MRV + Exact Cover / DLX.</li><li>Masalah Partisi & Jumlah (Sum of Subsets, Matchsticks): Urut Menurun + Remaining Sum Bound + Symmetry Breaking Bucket Identik.</li><li>Masalah Grid & Kamus (Word Search II, Crossword): Trie Prefix Pruning + In-Place Sentinel '#' + Slot Ordering.</li><li>Masalah Optimasi & Puzzle Jalur (Knapsack Besar, TSP, 15-Puzzle): Relaksasi Bound (B&B) + LC-Search / IDA* + Paritas.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Taksonomi Optimasi Backtracking mengaitkan setiap kelas struktur masalah dengan kombinasi struktur data dan aturan pemangkasan dominannya.</p>
<h4>Rumus &amp; prosedur</h4><p>Dampak percepatan umum: Symmetry Breaking (hingga k!×), MRV + Bitmask (10^3–10^6× pada CSP), Trie Pruning (K× pada multi-kata), IDA*/B&B (menekan eksponensial efektif).</p>
<h4>Contoh &amp; latihan</h4><p>Jika menghadapi masalah 'Susun keping L-tetromino menutupi papan berlubang': langsung kenali sebagai kelas Tiling/Exact Cover → jangan tulis loop cek papan naif, melainkan pakai sel kosong kiri-atas pertama + flood-fill kelipatan 4 (atau DLX)! Jika menghadapi 'Bagi 16 tugas ke 4 pekerja identik dengan beban merata': kenali kelas k-Partition → urut menurun + lompati pekerja bernilai sama + hentikan jika pekerja kosong gagal! Latihan: Tentukan pasangan teknik utama untuk masalah 'Boggle Multi-Bahasa'.</p>
<h4>Batas Cakupan</h4><p>Fokus pada taksonomi teknik Backtracking; perbandingan antarparadigma dibahas di 18.C.</p>
<h4>Keterkaitan</h4><p>Merangkum teknik Bab 3–15 dari kerangka 18.A, sebelum menyandingkan posisi Backtracking terhadap Greedy dan DP di 18.C. Sumber: Laaksonen, Competitive Programmer's Handbook (2018) §5.4; Russell & Norvig, AI: A Modern Approach Ed. 4 (2020) Bab 6.</p>
<h4>Kesalahan umum</h4><p>Menerapkan teknik yang tidak sesuai kelas masalah, seperti MRV pada Sum of Subsets atau Remaining Sum pada N-Queens.</p>
</details>
<details>
<summary><h3>C. Pohon Keputusan Paradigma: Greedy (Buku 09) vs DP (Buku 08) vs Backtracking (Buku 10)</h3></summary>
<p><strong>Catatan:</strong> Menyatukan paradigma desain algoritma utama (Buku 08, 09, 10) dalam satu pohon keputusan pemilihan algoritma.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memilih paradigma efisien (Greedy, DP, atau Backtracking) berdasarkan optimalitas, tumpang tindih submasalah, dan format keluaran.</p>
<h4>Poin bahasan</h4><ul><li>Langkah 1: Apakah pilihan lokal aman terbukti (Stays Ahead / Exchange / Matroid)? Jika YA → pilih Greedy (Buku 09, O(n log n)).</li><li>Langkah 2: Jika tidak, apakah hanya nilai optimal/jumlah cara yang diminta dan ruang keadaan submasalah cukup kecil untuk ditabelkan? Jika YA → pilih DP (Buku 08).</li><li>Langkah 3: Jika seluruh konfigurasi valid diminta, atau konstrain saling mengikat tanpa substruktur bebas riwayat, atau W/skala nilai raksasa → pilih Backtracking / B&B / MitM (Buku 10).</li></ul>
<h4>Definisi &amp; notasi</h4><p>Triad Desain Algoritma Optimasi memisahkan masalah berdasarkan sifat keputusannya: sekali jalan (Greedy), tabulasi submasalah tumpang tindih (DP), atau eksplorasi ter-pruning dengan undo (Backtracking).</p>
<h4>Rumus &amp; prosedur</h4><p>Hirarki pilihan efisiensi: Greedy (polinomial rendah) ≺ Dynamic Programming (polinomial/pseudo-polinomial pada ruang keadaan) ≺ Backtracking/B&B (eksponensial terpangkas).</p>
<h4>Contoh &amp; latihan</h4><p>Bandingkan 3 masalah Knapsack yang mirip bunyinya: (1) Fractional Knapsack (barang boleh dipecah) → Greedy rasio O(n log n) [Buku 09]; (2) 0/1 Knapsack dengan n = 100, W = 10.000 → DP 1D O(nW) = 10^6 operasi [Buku 08]; (3) 0/1 Knapsack dengan n = 40, W = 10^{12} → Branch-and-Bound memakai batas atas Fractional Knapsack atau Meet-in-the-Middle [Buku 10]! Latihan: Tentukan paradigma yang tepat untuk Interval Scheduling vs Weighted Interval Scheduling vs Semua Jadwal Interval Valid.</p>
<h4>Batas Cakupan</h4><p>Fokus pada pemilihan paradigma antar Buku 08–10; algoritma graf terstruktur dibahas di Buku 11.</p>
<h4>Keterkaitan</h4><p>Menyintesis Buku 08, Buku 09, dan Buku 10 secara utuh dari dasar 1.E, sebelum menganalisis transisi struktur pohon ke graf di 18.D. Sumber: Cormen dkk., Intro. Algorithms Ed. 4 (2022) Bab 14–15; Skiena, Algorithm Design Manual Ed. 3 (2020) Bab 9–10.</p>
<h4>Kesalahan umum</h4><p>Memilih Backtracking tanpa menyadari adanya substruktur optimal DP, atau memilih Greedy yang gagal pada kasus penyangkal kecil.</p>
</details>
<details>
<summary><h3>D. Dari Pencarian Pohon ke Graf Umum: Kapan Keadaan Berulang Membentuk Siklus</h3></summary>
<p><strong>Catatan:</strong> Memahami perubahan ruang pencarian dari pohon berakar (DAG/Tree) menjadi graf umum bersiklus dan berjalur ganda.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengenali perubahan pohon ruang keadaan menjadi graf yang memerlukan himpunan visited global.</p>
<h4>Poin bahasan</h4><ul><li>Pada N-Queens atau pembangkitan subset, setiap langkah menambah variabel baru sehingga keadaan tidak pernah berulang dan tidak mungkin membentuk siklus (pohon murni).</li><li>Pada 15-Puzzle, Word Ladder, atau navigasi peta, serangkaian langkah dapat mengembalikan kita ke keadaan sebelumnya — ruang pencarian adalah GRAF bersiklus!</li><li>Tanpa pencatatan keadaan yang sudah dikunjungi (visited set / Zobrist hash) atau batas kedalaman, DFS pada graf ruang keadaan akan berputar selamanya dalam siklus.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Graf Keadaan (Configuration Graph / State Graph) adalah graf berarah G = (S, T) di mana simpul adalah konfigurasi unik dan sisi (u, v) adalah transisi legal; berbeda dari pohon pencarian yang memisahkan jalur berbeda ke simpul duplikat.</p>
<h4>Rumus &amp; prosedur</h4><p>Aturan transisi: jika aksi bersifat monoton (kedalaman selalu maju ke variabel berikutnya) → Pohon Pencarian (unchoose saja); jika aksi dapat memutar kembali posisi → Graf Keadaan (butuh visited/hash atau BFS).</p>
<h4>Contoh &amp; latihan</h4><p>Perhatikan dua masalah: (1) Mengisi sel Sudoku dari 81 sel ke depan selalu mengisi 1 sel kosong baru → kedalaman maksimal 81, mustahil ada siklus! (2) Mencari langkah minimum mengubah string '0000' ke '0202' dengan memutar 4 roda angka (Open the Lock): memutar roda 0 naik lalu turun kembali ke '0000' membentuk siklus! Di sini kita wajib berpindah dari Backtracking murni ke BFS graf keadaan (Buku 11) dengan visited set. Latihan: Mengapa Game Tree catur (yang punya aturan pengulangan langkah 3 kali) sebenarnya adalah graf berarah dengan siklus?</p>
<h4>Batas Cakupan</h4><p>Fokus pada transisi konseptual dari pohon ke graf keadaan; BFS/DFS graf dibahas di Buku 11.</p>
<h4>Keterkaitan</h4><p>Menjelaskan landasan struktural antara 8.E dan 14.D, sebagai jembatan langsung menuju pembukaan Buku 11 di 18.E. Sumber: Erickson, Algorithms (2019) §2.2 & Bab 5; Russell & Norvig, AI: A Modern Approach Ed. 4 (2020) §3.3.</p>
<h4>Kesalahan umum</h4><p>Menjalankan DFS tanpa visited global pada graf transisi yang dapat kembali ke keadaan lama, sehingga terjadi loop hingga Stack Overflow.</p>
</details>
<details>
<summary><h3>E. Jembatan ke Buku 11: Transisi dari State-Space DFS ke BFS/DFS Graf, Shortest Path, & Flow</h3></summary>
<p><strong>Catatan:</strong> Merangkum perkembangan DFS Backtracking menjadi algoritma graf berwaktu polinomial di Buku 11.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memetakan DFS Backtracking dan pencarian graf keadaan ke topik inti Buku 11 (BFS, DFS, Dijkstra, MST, & Max-Flow).</p>
<h4>Poin bahasan</h4><ul><li>Jika DFS Backtracking membongkar visited saat kembali (eksplorasi semua jalur eksponensial), DFS Graf (Buku 11) mempertahankan visited permanen untuk menelusuri seluruh struktur graf dalam O(V + E)!</li><li>Pohon rekursi DFS pada graf menghasilkan klasifikasi sisi (Tree, Back, Forward, Cross Edge) yang menjadi mesin Topological Sort, pendeteksian siklus, serta SCC Tarjan/Kosaraju.</li><li>Pencarian jalur terpendek tanpa bobot (Bidirectional Search 14.D) dan ber-heuristik (A* 13.E) berakar pada mekanisme relaksasi BFS dan Dijkstra di Buku 11, sementara Exact Cover dan pencocokan graf terhubung ke Bipartite Matching & Max-Flow.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Transisi Backtracking ke Algoritma Graf menandai pergeseran dari eksplorasi ruang keputusan kombinatorial (umumnya eksponensial / NP-Complete) menuju eksploitasi struktur topologi graf G = (V, E) dalam waktu polinomial.</p>
<h4>Rumus &amp; prosedur</h4><p>Peta lompatan kompleksitas: Backtracking DFS Graf Keadaan O(b^d) → Graf Eksplisit DFS/BFS O(V + E) → Dijkstra O((V + E) log V) → Max-Flow / Bipartite Matching O(E √V).</p>
<h4>Contoh &amp; latihan</h4><p>Masalah 'Course Schedule' (memeriksa apakah N mata kuliah berprasyarat dapat diselesaikan): jika keliru didekati dengan Backtracking mencoba semua permutasi jadwal, kompleksitasnya O(N!) — mustahil untuk N = 2.000! Dengan mengubahnya menjadi deteksi siklus / Topological Sort berbasis DFS permanen di Buku 11, seluruh 2.000 mata kuliah terselesaikan dalam O(V + E) ≈ 1 milidetik! Teknik lengkap graf tersebut dibahas tuntas di Buku 11. Latihan: Jelaskan perbedaan peran array visited pada Backtracking Siklus Hamilton (9.C) dibanding Topological Sort berbasis DFS (Buku 11).</p>
<h4>Batas Cakupan</h4><p>Fokus pada jembatan konseptual menuju Buku 11; implementasi BFS, DFS, Dijkstra, MST, dan Flow dibahas di Buku 11.</p>
<h4>Keterkaitan</h4><p>Menutup Buku 10 dengan menyambungkan fondasi State-Space DFS langsung menuju pembukaan Buku 11 (Graph Algorithms: BFS, DFS, dan Dijkstra). Sumber: Cormen dkk., Intro. Algorithms Ed. 4 (2022) Bab 20–24; Skiena, Algorithm Design Manual Ed. 3 (2020) Bab 7–8.</p>
<h4>Kesalahan umum</h4><p>Menggunakan Backtracking eksponensial pada masalah graf yang dapat direduksi langsung ke BFS, Topological Sort, atau Bipartite Matching di Buku 11.</p>
</details>
</details>
