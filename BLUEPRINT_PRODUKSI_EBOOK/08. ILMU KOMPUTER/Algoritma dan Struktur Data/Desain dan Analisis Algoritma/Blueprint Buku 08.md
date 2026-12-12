<h1>Dynamic Programming: LCS hingga Knapsack</h1>
<h2>Daftar Bab Buku 08</h2>
<p><strong>Batas Cakupan:</strong> Paradigma desain algoritma Dynamic Programming (substruktur optimal, overlapping subproblems, memoization top-down, tabulation bottom-up, DAG ketergantungan, model 1D/2D/grid, Coin Change, penjadwalan berbobot, LIS, 0/1 dan Bounded Knapsack, LCS, Edit Distance &amp; bioinformatika, string DP, Interval DP, Tree DP, Bitmask &amp; SOS DP, State Machine &amp; Digit DP, graf DAG/Bellman-Ford/Floyd-Warshall, serta optimasi Monotonic Queue, CHT, Li Chao, dan Knuth). TIDAK membahas bukti formal Teorema Master (Buku 06), paradigma Divide and Conquer umum (Buku 07), algoritma Greedy murni &amp; matroid (Buku 09), Backtracking penuh (Buku 10), atau Max-Flow/MST di Buku 11.</p>
<details>
<summary><h2>Bab 1: Fondasi Dynamic Programming: Substruktur Optimal dan Submasalah Tumpang Tindih</h2></summary>
<p><strong>Catatan:</strong> Membedah dua syarat mutlak Dynamic Programming, mekanisme top-down vs bottom-up, DAG ketergantungan, serta rekonstruksi solusi optimal.</p>
<details>
<summary><h3>A. Prinsip Optimalitas Bellman dan Substruktur Optimal</h3></summary>
<p><strong>Catatan:</strong> Merumuskan syarat substruktur optimal serta membuktikan kebenaran dekomposisi via teknik cut-and-paste.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menguji apakah suatu masalah optimasi memenuhi substruktur optimal sebelum merancang relasi rekurensi DP.</p>
<h4>Poin bahasan</h4><ul><li>Prinsip Optimalitas Bellman: sub-kebijakan dari kebijakan optimal harus tetap optimal.</li><li>Metode pembuktian kontradiksi cut-and-paste pada jalur terpendek vs jalur terpanjang sederhana.</li><li>Mengapa kendala ketergantungan antarpilihan (seperti jalur terpanjang tanpa siklus) merusak substruktur optimal.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Suatu masalah memiliki substruktur optimal apabila solusi optimal instans berukuran n dapat disusun langsung dari solusi optimal satu atau lebih submasalah independen yang lebih kecil.</p>
<h4>Rumus &amp; prosedur</h4><p>1) Nyatakan nilai optimal OPT(P) sebagai fungsi pilihan pertama c dan sisa submasalah P'(c). 2) Uji dengan cut-and-paste: andai P'(c) memiliki solusi lebih baik S*, mengganti bagian P'(c) di solusi awal harus menghasilkan solusi P yang lebih baik, sehingga kontradiksi.</p>
<h4>Contoh &amp; latihan</h4><p>Pada jalur terpendek dari A ke D melalui graf berbobot positif: jika A→B→D berbobot 3+4=7 dan A→C→D berbobot 2+6=8, subjalur optimal B→D wajib 4; mengganti B→D dengan jalur lain berbobot 3 akan menurunkan total menjadi 6. Sebaliknya, pada jalur sederhana terpanjang di graf tak-berarah segitiga A-B-C-A berbobot 1, subjalur terpanjang A→B→C (panjang 2) tidak dapat digabung dengan C→A tanpa mengulang simpul A. Latihan: Buktikan mengapa masalah jarak terpendek tanpa batas panjang memenuhi substruktur optimal.</p>
<h4>Batas Cakupan</h4><p>Fokus pada kriteria teoretis substruktur optimal; pembuktian formal notasi asimtotik dibahas di Buku 06.</p>
<h4>Keterkaitan</h4><p>Menyambung kerangka berpikir rekursif Buku 07, subbab ini meletakkan syarat substruktur optimal sebelum menguji tumpang tindih submasalah di 1.B. Sumber: Bellman, Dynamic Programming (1957) Bab 3; Cormen dkk., Intro. Algorithms Ed. 4 (2022) §14.3.</p>
<h4>Kesalahan umum</h4><p>Mengasumsikan semua masalah optimasi memiliki substruktur optimal tanpa memeriksa apakah pilihan submasalah saling mengunci sumber daya yang sama.</p>
</details>
<details>
<summary><h3>B. Overlapping Subproblems vs Independensi Divide and Conquer</h3></summary>
<p><strong>Catatan:</strong> Membedakan submasalah berulang pada Dynamic Programming dari submasalah saling lepas pada Divide and Conquer.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu memetakan pohon rekursi untuk membedakan masalah yang cukup memakai D&C dari masalah yang menuntut DP.</p>
<h4>Poin bahasan</h4><ul><li>Karakteristik overlapping subproblems: ukuran ruang keadaan polinomial namun jumlah pemanggilan pohon rekursi eksponensial.</li><li>Perbandingan pohon rekursi Merge Sort (Buku 07) vs koefisien binomial C(n, k).</li><li>Dampak memoization terhadap pemangkasan jumlah evaluasi simpul.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Masalah memiliki submasalah tumpang tindih (overlapping subproblems) apabila algoritma rekursif naif mengunjungi keadaan (state) yang sama berulang kali di berbagai cabang pohon rekursi.</p>
<h4>Rumus &amp; prosedur</h4><p>1) Hitung jumlah total simpul pohon rekursi T_naif(n). 2) Hitung jumlah state unik |S| pada ruang parameter. 3) Jika |S| polinomial sedangkan T_naif(n) eksponensial, terapkan DP untuk menekan kompleksitas menjadi O(|S| · biaya_transisi).</p>
<h4>Contoh &amp; latihan</h4><p>Menghitung koefisien binomial C(6, 3) lewat rekurensi C(n, k) = C(n-1, k-1) + C(n-1, k): rekursi naif melakukan 2·C(6,3) - 1 = 39 pemanggilan, padahal terdapat 28 pasangan (i, j) dengan 0 ≤ j ≤ i ≤ 6 (dan hanya 16 state yang benar-benar terjangkau dari C(6, 3)), dengan C(4, 2) dipanggil 2 kali serta C(2, 1) dipanggil 6 kali. Dengan DP tabel Pascal, C(6, 3) = 20 dihitung cukup dalam 9 penjumlahan pada sub-tabel terjangkau (atau 15 penjumlahan pada segitiga Pascal penuh hingga baris 6). Latihan: Hitung berapa kali F(1) dipanggil pada rekursi Fibonacci naif untuk F(7).</p>
<h4>Batas Cakupan</h4><p>Membatasi bahasan pada kriteria pengenalan tumpang tindih; strategi D&C murni dipelajari di Buku 07.</p>
<h4>Keterkaitan</h4><p>Melanjutkan syarat substruktur optimal 1.A dan memisahkan batas dengan Buku 07, subbab ini memotivasi pemilihan mekanisme penyimpanan hasil pada 1.C. Sumber: Kleinberg & Tardos, Algorithm Design (2005) §6.2; Cormen dkk., Intro. Algorithms Ed. 4 (2022) §14.3.</p>
<h4>Kesalahan umum</h4><p>Memaksakan memoization pada algoritma Divide and Conquer seperti Merge Sort yang seluruh submasalahnya unik sehingga tabel hanya memboroskan memori.</p>
</details>
<details>
<summary><h3>C. Pendekatan Top-Down (Memoization) vs Bottom-Up (Tabulation)</h3></summary>
<p><strong>Catatan:</strong> Membandingkan eksekusi rekursif bercache top-down dengan pengisian tabel iteratif bottom-up.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu mengonversi relasi rekurensi DP menjadi implementasi top-down dan bottom-up serta memilih pendekatan terbaik sesuai kepadatan state.</p>
<h4>Poin bahasan</h4><ul><li>Mekanisme top-down: rekursi alami + tabel memo untuk menyimpan state yang sudah dihitung.</li><li>Mekanisme bottom-up: loop iteratif dari basis kecil ke target besar tanpa overhead stack.</li><li>Trade-off: keterjangkauan state jarang (sparse) pada top-down vs kecepatan cache dan rolling array pada bottom-up.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Memoization adalah evaluasi rekursif top-down yang mencatat hasil tiap state saat pertama kali dihitung, sedangkan tabulation adalah evaluasi iteratif bottom-up yang mengisi tabel secara terstruktur dari kasus dasar.</p>
<h4>Rumus &amp; prosedur</h4><p>Top-Down: jika memo[s] ≠ ⊥ kembalikan memo[s]; hitung via rekursi, simpan ke memo[s]. Bottom-Up: inisialisasi basis dp[0]; iterasikan state sesuai urutan ketergantungan, isi dp[s] dari state pendahulunya.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk Rod Cutting n = 4 dengan harga p = [1, 5, 8, 9]: top-down memanggil solve(4) → solve(3), solve(2), solve(1), solve(0) dengan 11 pemanggilan total (vs 16 tanpa memo), menghasilkan r[4] = 10 (potong 2+2). Bottom-up mengisi r[0]=0, r[1]=1, r[2]=5, r[3]=8, r[4]=10 dalam 1+2+3+4 = 10 iterasi loop tanpa stack rekursi. Latihan: Kapan top-down mengunjungi lebih sedikit state daripada bottom-up pada kasus pencarian lintasan grid berlubang?</p>
<h4>Batas Cakupan</h4><p>Fokus pada perbandingan struktur kontrol eksekusi; optimasi rolling array dibahas rinci di Bab 2 dan Bab 6.</p>
<h4>Keterkaitan</h4><p>Berangkat dari pengenalan tumpang tindih 1.B, pemilihan mode evaluasi di sini bergantung pada bentuk DAG ketergantungan yang diformalkan pada 1.D. Sumber: Cormen dkk., Intro. Algorithms Ed. 4 (2022) §14.1 & §14.3; Kleinberg & Tardos, Algorithm Design (2005) §6.2.</p>
<h4>Kesalahan umum</h4><p>Memakai pendekatan top-down pada kedalaman rekursi 10⁵ di bahasa pemrograman berbatas stack kecil hingga memicu stack overflow.</p>
</details>
<details>
<summary><h3>D. DAG Ketergantungan Submasalah dan Urutan Topologis Evaluasi</h3></summary>
<p><strong>Catatan:</strong> Memodelkan relasi transisi DP sebagai Directed Acyclic Graph (DAG) untuk menjamin tidak adanya siklus ketergantungan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu memvisualisasikan graf ketergantungan state DP dan menentukan urutan iterasi loop yang valid dari urutan topologisnya.</p>
<h4>Poin bahasan</h4><ul><li>Pemetaan tiap state DP menjadi simpul dan tiap transisi menjadi sisi berarah pada DAG.</li><li>Mengapa keberadaan siklus berarah pada graf state menggagalkan DP standar.</li><li>Menentukan arah loop (naik, turun, atau menurut panjang interval) langsung dari urutan topologis DAG.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Graf submasalah G_sub = (V_sub, E_sub) adalah graf berarah tak-bersiklus (DAG) di mana simpul mewakili state unik dan sisi (u, v) berarti nilai state u bergantung langsung pada hasil state v.</p>
<h4>Rumus &amp; prosedur</h4><p>1) Tetapkan himpunan state S. 2) Identifikasi dependensi dp[s] ← {dp[t]}. 3) Pastikan ukuran/indeks berkurang monoton atau tidak membentuk siklus. 4) Urutkan loop bottom-up agar setiap dependensi t selalu dievaluasi sebelum s.</p>
<h4>Contoh &amp; latihan</h4><p>Pada DP grid 3×3 di mana sel (i, j) bergantung pada (i-1, j) dan (i, j-1), jumlah simpul |V_sub| = 9 dan sisi berarah selalu menurunkan i+j. Urutan topologis valid dapat berupa baris-demi-baris (i naik, j naik) maupun diagonal-demi-diagonal (i+j naik dari 0 ke 4). Sebaliknya, jika transisi mengizinkan pindah ke kiri (i, j-1) dan ke kanan (i, j+1) dengan biaya negatif tanpa batasan langkah, terbentuk siklus (i,j) ↔ (i,j+1). Latihan: Gambar DAG ketergantungan untuk rekurensi dp[i][j] = min(dp[i-1][j], dp[i][j+1]) dan tentukan arah loop j yang benar.</p>
<h4>Batas Cakupan</h4><p>Membatasi bahasan pada graf state DP; algoritma pengurutan topologis graf umum dipelajari di Buku 11.</p>
<h4>Keterkaitan</h4><p>Menyambung pemilihan mode evaluasi 1.C, pemahaman DAG ketergantungan ini menjadi syarat sebelum merekonstruksi keputusan optimal pada 1.E. Sumber: Dasgupta, Papadimitriou, & Vazirani, Algorithms (2008) §6.1; Erickson, Algorithms (2019) Bab 3.</p>
<h4>Kesalahan umum</h4><p>Menulis urutan loop bottom-up yang membaca sel dp[t] sebelum sel itu diisi, misalnya iterasi j naik padahal transisi bergantung pada j+1.</p>
</details>
<details>
<summary><h3>E. Rekonstruksi Solusi Optimal melalui Tabel Backpointer</h3></summary>
<p><strong>Catatan:</strong> Melacak kembali pilihan keputusan dari tabel DP menggunakan pointer induk atau penelusuran balik nilai.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menyusun kembali urutan keputusan optimal (bukan sekadar nilai skalar maksimum/minimum) dalam waktu O(n) hingga O(mn).</p>
<h4>Poin bahasan</h4><ul><li>Penyimpanan tabel keputusan choice[s] atau parent[s] saat melakukan transisi optimal.</li><li>Rekonstruksi tanpa tabel tambahan lewat penelusuran mundur persamaan transisi DP.</li><li>Penanganan kasus beberapa solusi optimal (tie-breaking leksikografis).</li></ul>
<h4>Definisi &amp; notasi</h4><p>Tabel backpointer adalah larik tambahan choice[s] yang merekam argumen k* (keputusan lokal) yang menghasilkan nilai optimal pada state s sehingga solusi utuh dapat ditelusuri mundur dari state tujuan ke basis.</p>
<h4>Rumus &amp; prosedur</h4><p>1) Saat memperbarui dp[s] = min_k (cost(k) + dp[next(s, k)]), simpan choice[s] = k*. 2) Mulai dari s = target; selama s bukan basis, catat choice[s] lalu perbarui s ← next(s, choice[s]).</p>
<h4>Contoh &amp; latihan</h4><p>Pada Rod Cutting n = 5 dengan harga p = [1, 5, 8, 9, 10]: tabel nilai optimal menghasilkan r = [0, 1, 5, 8, 10, 13] dan tabel potongan pertama s = [0, 1, 2, 3, 2, 2]. Penelusuran mundur dari n = 5: ambil s[5] = 2 → sisa 5 - 2 = 3; ambil s[3] = 3 → sisa 3 - 3 = 0. Solusi optimal ialah potongan panjang 2 dan 3 dengan total nilai 5 + 8 = 13. Latihan: Tunjukkan cara merekonstruksi potongan yang sama hanya dari larik r tanpa menyimpan larik s.</p>
<h4>Batas Cakupan</h4><p>Membatasi rekonstruksi pada tabel standar; rekonstruksi hemat-ruang Hirschberg O(m+n) dibahas di Bab 10.D.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 1 dari DAG evaluasi 1.D, teknik backpointer ini langsung dipakai pada pemodelan state 1D di Bab 2. Sumber: Cormen dkk., Intro. Algorithms Ed. 4 (2022) §14.1–§14.2; Laaksonen, Competitive Programmer's Handbook (2018) Bab 7.</p>
<h4>Kesalahan umum</h4><p>Hanya mencetak nilai akhir dp[target] atau salah memajukan indeks saat menelusuri mundur ketika ada dua cabang bernilai seri.</p>
</details>
</details>
<details>
<summary><h2>Bab 2: Pemodelan State 1D dan Relasi Rekurensi Linear</h2></summary>
<p><strong>Catatan:</strong> Menguasai konstruksi state satu dimensi, penghematan memori O(1) dengan rolling variables, serta pemisahan status keputusan.</p>
<details>
<summary><h3>A. Fibonacci, Climbing Stairs, dan Reduksi Ruang O(1) Rolling Variables</h3></summary>
<p><strong>Catatan:</strong> Mengubah rekurensi 1D berorde tetap k dari memori O(n) menjadi O(1) menggunakan variabel bergulir.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menyusun relasi rekurensi 1D sederhana dan mengompresi larik DP menjadi beberapa variabel konstan.</p>
<h4>Poin bahasan</h4><ul><li>Basis dan transisi Climbing Stairs: f(i) = f(i-1) + f(i-2) serta varian langkah k.</li><li>Pengamatan jendela dependensi: f(i) hanya membaca 2 nilai terakhir.</li><li>Teknik rolling variables (prev2, prev1, curr) untuk ruang O(1) dengan waktu O(n).</li></ul>
<h4>Definisi &amp; notasi</h4><p>Reduksi ruang rolling variables adalah teknik mengganti larik dp[0..n] dengan k variabel penyimpan apabila transisi dp[i] hanya bergantung pada dp[i-1], ..., dp[i-k] untuk k konstan.</p>
<h4>Rumus &amp; prosedur</h4><p>1) Basis: prev2 = dp[0] = 1, prev1 = dp[1] = 1. 2) Untuk i = 2..n: curr = prev1 + prev2; prev2 = prev1; prev1 = curr. 3) Kembalikan prev1 (atau prev2 jika n = 0).</p>
<h4>Contoh &amp; latihan</h4><p>Pada Climbing Stairs n = 5 (boleh naik 1 atau 2 anak tangga): dp = [1, 1, 2, 3, 5, 8]. Memakai rolling variables: i=2 → curr=2 (prev2=1, prev1=2); i=3 → curr=3 (prev2=2, prev1=3); i=4 → curr=5 (prev2=3, prev1=5); i=5 → curr=8. Terdapat 8 cara mencapai tangga ke-5 hanya dengan 3 variabel int. Latihan: Perluas menjadi 3 variabel untuk tangga dengan langkah 1, 2, atau 3 dan hitung f(6).</p>
<h4>Batas Cakupan</h4><p>Membatasi bahasan pada optimasi O(n) waktu dan O(1) ruang; percepatan eksponensiasi matriks O(log n) dibahas di Buku 07 Bab 7.C.</p>
<h4>Keterkaitan</h4><p>Menerapkan teknik dasar DP dari Bab 1 pada rekurensi 1D paling sederhana, lalu memperluasnya ke pilihan keputusan bersyarat di 2.B. Sumber: Cormen dkk., Intro. Algorithms Ed. 4 (2022) §14.3; Laaksonen, Competitive Programmer's Handbook (2018) Bab 7.</p>
<h4>Kesalahan umum</h4><p>Tertukar urutan pembaruan variabel (memperbarui prev1 sebelum menyalinnya ke prev2) sehingga nilai lama tertimpa.</p>
</details>
<details>
<summary><h3>B. House Robber dan Pemilihan Non-Berdekatan</h3></summary>
<p><strong>Catatan:</strong> Merumuskan state DP 1D untuk memilih himpunan bagian bernilai maksimum tanpa dua elemen bersebelahan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu memodelkan larangan elemen berdekatan ke dalam transisi biner (ambil vs lewati) dan varian melingkar (circular).</p>
<h4>Poin bahasan</h4><ul><li>Definisi state dp[i]: nilai maksimum dari indeks 0 hingga i (tidak harus mengambil i).</li><li>Transisi dp[i] = max(dp[i-1], dp[i-2] + A[i]).</li><li>Adaptasi larik melingkar (House Robber II): memisahkan kasus [0..n-2] dan [1..n-1].</li></ul>
<h4>Definisi &amp; notasi</h4><p>Masalah House Robber mencari sub-himpunan indeks I ⊆ {0..n-1} dengan syarat tidak ada i, i+1 ∈ I sekaligus yang memaksimumkan ∑_{i∈I} A[i].</p>
<h4>Rumus &amp; prosedur</h4><p>1) Basis: dp[0] = A[0], dp[1] = max(A[0], A[1]). 2) Untuk i = 2..n-1: dp[i] = max(dp[i-1], dp[i-2] + A[i]). 3) Untuk circular (n ≥ 2): jawabannya max(solve(A[0..n-2]), solve(A[1..n-1])).</p>
<h4>Contoh &amp; latihan</h4><p>Pada larik rumah A = [2, 7, 9, 3, 1]: dp[0] = 2; dp[1] = max(2, 7) = 7; dp[2] = max(7, 2 + 9) = 11; dp[3] = max(11, 7 + 3) = 11; dp[4] = max(11, 11 + 1) = 12 (rumah indeks 0, 2, 4: 2+9+1=12). Jika melingkar, solve([2,7,9,3]) = 11 dan solve([7,9,3,1]) = 10, sehingga hasil melingkar = 11. Latihan: Cari hasil House Robber untuk A = [6, 7, 1, 3, 8, 2, 4].</p>
<h4>Batas Cakupan</h4><p>Membatasi pilihan pada larik linear dan melingkar; versi pohon biner (House Robber III) dibahas pada Tree DP di Bab 13.B.</p>
<h4>Keterkaitan</h4><p>Menyambung reduksi memori 2.A dengan menambahkan cabang keputusan maks/min, yang diperumum ke dekomposisi panjang pada 2.C. Sumber: Erickson, Algorithms (2019) Bab 3; Skiena, Algorithm Design Manual Ed. 3 (2020) §10.1.</p>
<h4>Kesalahan umum</h4><p>Menggunakan Greedy memilih nilai terbesar lebih dulu atau memakai dp[i] sebagai 'harus mengambil indeks i' tanpa mengambil maks di akhir.</p>
</details>
<details>
<summary><h3>C. Rod Cutting Problem: Memotong Batang dan Dekomposisi Panjang</h3></summary>
<p><strong>Catatan:</strong> Memecah batang panjang n menjadi potongan bilangan bulat untuk memaksimumkan total harga jual.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu memodelkan dekomposisi partisi integer tak-terbatas dengan transisi O(n) per state dan total kompleksitas O(n²).</p>
<h4>Poin bahasan</h4><ul><li>Formulasi rekurensi r[j] = max_{1 ≤ i ≤ j} (p[i] + r[j - i]).</li><li>Mengapa jumlah partisi komposisi adalah 2^(n-1) sehingga brute force gagal.</li><li>Menghitung r[j] dalam waktu Θ(n²) dan menyimpan pilihan potongan pertama s[j].</li></ul>
<h4>Definisi &amp; notasi</h4><p>Diberikan panjang batang n dan daftar harga p[1..n], Rod Cutting mencari partisi n = i₁ + i₂ + ... + i_k dengan i_m ≥ 1 yang memaksimumkan ∑ p[i_m].</p>
<h4>Rumus &amp; prosedur</h4><p>1) r[0] = 0. 2) Untuk j = 1..n: r[j] = -∞; untuk i = 1..j: jika p[i] + r[j-i] &gt; r[j], perbarui r[j] = p[i] + r[j-i] dan s[j] = i.</p>
<h4>Contoh &amp; latihan</h4><p>Harga p[1..6] = [1, 5, 8, 9, 10, 17]: r[0]=0, r[1]=1, r[2]=5 (2), r[3]=8 (3), r[4]=10 (2+2), r[5]=13 (2+3), r[6]=max(17, 1+13, 5+10, 8+8, 9+5, 10+1) = 17 (potong utuh 6). Terdapat 2⁵ = 32 komposisi untuk n = 6, namun tabel DP cukup mengevaluasi 6·7/2 = 21 pasangan (j, i). Latihan: Jika ada biaya tetap c = 1 setiap kali memotong, hitung ulang r[6].</p>
<h4>Batas Cakupan</h4><p>Fokus pada partisi panjang 1D; pemotongan dua dimensi (2D Guillotine Cutting) berada di luar cakupan bab ini.</p>
<h4>Keterkaitan</h4><p>Menyambung DP 1D 2.B dengan memperluas jumlah pilihan transisi dari 2 menjadi j pilihan, lalu diterapkan pada pencacahan string di 2.D. Sumber: Cormen dkk., Intro. Algorithms Ed. 4 (2022) §14.1; Erickson, Algorithms (2019) Bab 3.</p>
<h4>Kesalahan umum</h4><p>Membagi dua batang di tengah (kiri dan kanan) sekaligus dalam loop hingga mengulang perhitungan pasangan simetris; cukup pilih potongan pertama i di kiri dan gunakan r[j-i].</p>
</details>
<details>
<summary><h3>D. Decode Ways dan Penghitungan Kombinatorial Berbatas</h3></summary>
<p><strong>Catatan:</strong> Menghitung banyaknya cara mendekode string angka menjadi huruf A–Z dengan pemeriksaan validitas 1-digit dan 2-digit.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menangani aturan validitas karakter nol ('0') dan batas rentang ('10'–'26') dalam DP pencacahan (counting DP).</p>
<h4>Poin bahasan</h4><ul><li>Pemetaan '1'..'26' → 'A'..'Z' dan alasan '0' tidak bisa berdiri sendiri.</li><li>Transisi bersyarat: tambah dp[i-1] jika s[i-1] ≠ '0', tambah dp[i-2] jika 10 ≤ int(s[i-2..i-1]) ≤ 26.</li><li>Kompresi ruang ke O(1) dan deteksi dini string tak valid ('00' atau '30').</li></ul>
<h4>Definisi &amp; notasi</h4><p>Untuk string digit s[0..n-1], dp[i] menyatakan jumlah cara mendekode prefiks s[0..i-1] menjadi barisan huruf kapital {'A'..'Z'} yang valid.</p>
<h4>Rumus &amp; prosedur</h4><p>1) Jika s[0] == '0' kembalikan 0. 2) dp[0] = 1, dp[1] = 1. 3) Untuk i = 2..n: dp[i] = 0; jika s[i-1] ≠ '0' maka dp[i] += dp[i-1]; jika '10' ≤ s[i-2..i-1] ≤ '26' maka dp[i] += dp[i-2].</p>
<h4>Contoh &amp; latihan</h4><p>Pada s = '226' (n = 3): dp[0]=1, dp[1]=1. Untuk i=2 ('2'): '2'≠'0' (+1), '22' valid (+1) → dp[2] = 2 ('BB', 'V'). Untuk i=3 ('6'): '6'≠'0' (+dp[2]=2), '26' valid (+dp[1]=1) → dp[3] = 3 ('BBF', 'VF', 'BZ'). Pada s = '206': i=2 ('0') → dp[2] = dp[0] = 1 ('T'), i=3 ('6') → '06' tidak valid sebagai 2-digit, sehingga dp[3] = dp[2] = 1 ('TF'). Latihan: Hitung Decode Ways untuk s = '11106'.</p>
<h4>Batas Cakupan</h4><p>Membatasi bahasan pada string digit deterministik; varian wildcard '*' ditangani lewat perluasan faktor pengali 9 atau 6.</p>
<h4>Keterkaitan</h4><p>Menerapkan pencacahan bersyarat setelah optimasi nilai 2.C, lalu menutup Bab 2 dengan state ekstrem sub-larik di 2.E. Sumber: Laaksonen, Competitive Programmer's Handbook (2018) Bab 7; Skiena, Algorithm Design Manual Ed. 3 (2020) §10.9.</p>
<h4>Kesalahan umum</h4><p>Menganggap angka '06' sebagai dua digit yang valid atau lupa menginisialisasi dp[0] = 1 sebagai identitas perkalian jumlah cara.</p>
</details>
<details>
<summary><h3>E. Kadane vs DP 1D pada Sub-Larik Maksimum dan Produk Maksimum</h3></summary>
<p><strong>Catatan:</strong> Memformulasikan algoritma Kadane sebagai DP 1D beruang O(1) serta memperluasnya ke produk sub-larik yang rentan bilangan negatif.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menurunkan relasi DP untuk Maximum Subarray dan melacak pasangan (max_prod, min_prod) pada Maximum Product Subarray.</p>
<h4>Poin bahasan</h4><ul><li>State DP Kadane: end_here[i] = max(A[i], end_here[i-1] + A[i]).</li><li>Mengapa Maximum Product Subarray gagal jika hanya melacak nilai maksimum.</li><li>Pemeliharaan dua state serentak (max_dp, min_dp) untuk membalik tanda perkalian negatif.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Untuk larik A[0..n-1], Kadane mendefinisikan dp[i] sebagai jumlah terbesar dari sub-larik tak-kosong yang wajib berakhir tepat di indeks i, dan jawaban globalnya adalah max_{0 ≤ i &lt; n} dp[i].</p>
<h4>Rumus &amp; prosedur</h4><p>Sum: dp[i] = max(A[i], dp[i-1] + A[i]). Product: cur_max = max(A[i], prev_max·A[i], prev_min·A[i]); cur_min = min(A[i], prev_max·A[i], prev_min·A[i]); ans = max(ans, cur_max).</p>
<h4>Contoh &amp; latihan</h4><p>Pada A = [2, 3, -2, 4, -2] untuk Maximum Product: i=0: max=2, min=2; i=1: max=6, min=2; i=2 (A[2]=-2): max=-2, min=-12; i=3 (A[3]=4): max=4, min=-48; i=4 (A[4]=-2): max = max(-2, 4·(-2), (-48)·(-2)) = 96! Produk sub-larik maksimum seluruh larik adalah 96. Latihan: Jalankan kedua state pada A = [-2, 0, -1] dan verifikasi hasilnya adalah 0.</p>
<h4>Batas Cakupan</h4><p>Fokus pada formulasi DP O(n); pendekatan Divide and Conquer O(n log n) untuk Maximum Subarray dibahas di Buku 07 Bab 13.A.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 2 dengan state 1D ganda (mengontraskan D&C Buku 07 Bab 13.A), sebelum masuk ke variasi Coin Change di Bab 3. Sumber: Bentley, Programming Pearls (1986) Kolom 8; Cormen dkk., Intro. Algorithms Ed. 4 (2022) §14.3.</p>
<h4>Kesalahan umum</h4><p>Memperbarui cur_max lalu langsung memakai cur_max yang sudah berubah untuk menghitung cur_min pada iterasi yang sama tanpa variabel sementara.</p>
</details>
</details>
<details>
<summary><h2>Bab 3: Masalah Penukaran Koin (Coin Change) dan Varian Kombinatorial</h2></summary>
<p><strong>Catatan:</strong> Membedah variasi jumlah koin minimum, pencacahan kombinasi vs permutasi, batas kegagalan Greedy, koin terbatas, dan arah iterasi 1D.</p>
<details>
<summary><h3>A. Minimum Coin Change (Unbounded Min-Cost) dan Kasus Tak-Layak (∞)</h3></summary>
<p><strong>Catatan:</strong> Menghitung jumlah koin minimum untuk membentuk nominal S dengan pasokan tiap denominasi tak terbatas.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu memodelkan Min-Coin Change dengan sentinel tak hingga (∞) untuk membedakan nominal yang mustahil dibentuk.</p>
<h4>Poin bahasan</h4><ul><li>Definisi dp[x]: jumlah minimum koin untuk nominal tepat x, dengan basis dp[0] = 0.</li><li>Inisialisasi dp[1..S] = ∞ (misalnya S + 1) agar terhindar dari integer overflow.</li><li>Transisi dp[x] = min_{c ∈ C, c ≤ x} (dp[x - c] + 1) dalam waktu O(n·S).</li></ul>
<h4>Definisi &amp; notasi</h4><p>Diberikan himpunan denominasi koin C = {c₁, ..., c_n} dan target S ≥ 0, Minimum Coin Change mencari nilai dp[S] = min {∑ k_i : ∑ k_i·c_i = S, k_i ∈ ℤ_{≥0}}, atau -1 jika himpunan solusi kosong.</p>
<h4>Rumus &amp; prosedur</h4><p>1) Set dp[0] = 0 dan dp[1..S] = S + 1. 2) Untuk x = 1..S: untuk tiap c ∈ C jika c ≤ x: dp[x] = min(dp[x], dp[x - c] + 1). 3) Jika dp[S] &gt; S kembalikan -1, selain itu dp[S].</p>
<h4>Contoh &amp; latihan</h4><p>Dengan C = {2, 5, 7} dan target S = 11: dp = [0, ∞, 1, ∞, 2, 1, 3, 1, 4, 2, 2, 3]. Pada dp[11]: lewat c=2 memberi dp[9]+1 = 3 koin (7+2+2 = 11); lewat c=5 memberi dp[6]+1 = 4; lewat c=7 memberi dp[4]+1 = 3 koin (2+2+7). Hasil minimum tepat 3 koin. Pada S = 3, dp[3] tetap ∞ (&gt; 3) hingga dikembalikan -1. Latihan: Hitung dp[0..10] untuk C = {3, 5} dan tandai mana saja yang bernilai -1.</p>
<h4>Batas Cakupan</h4><p>Membatasi pasokan koin tak terbatas untuk optimasi jumlah minimum; penghitungan banyaknya cara dibahas di 3.B.</p>
<h4>Keterkaitan</h4><p>Memperluas partisi panjang Rod Cutting 2.C ke himpunan ukuran koin terbatas dengan fungsi minimisasi, lalu beralih ke penghitungan cara di 3.B. Sumber: Laaksonen, Competitive Programmer's Handbook (2018) Bab 7; Dasgupta, Papadimitriou, & Vazirani, Algorithms (2008) §6.4.</p>
<h4>Kesalahan umum</h4><p>Memakai INT_MAX sebagai sentinel lalu menambahkan +1 hingga memicu signed integer overflow menjadi bilangan negatif besar.</p>
</details>
<details>
<summary><h3>B. Counting Coin Combinations (Urutan Tak-Penting) vs Permutations (Urutan Penting)</h3></summary>
<p><strong>Catatan:</strong> Membedakan efek pertukaran urutan loop luar dan loop dalam terhadap penghitungan kombinasi vs permutasi koin.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu mengatur urutan loop (koin di luar vs nominal di luar) secara sadar untuk menghindari penghitungan ganda.</p>
<h4>Poin bahasan</h4><ul><li>Permutasi (urutan penting, e.g. 1+2 ≠ 2+1): loop nominal x di luar, loop koin c di dalam.</li><li>Kombinasi (urutan tak-penting, e.g. 1+2 ≡ 2+1): loop koin c di luar, loop nominal x di dalam.</li><li>Interpretasi kombinatorial mengapa loop koin di luar memaksakan urutan koin non-menurun.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Coin Combinations menghitung banyaknya multiset koin berjumlah S, sedangkan Coin Permutations menghitung banyaknya tupel berurut (c_{i₁}, ..., c_{i_k}) yang jumlahnya tepat S.</p>
<h4>Rumus &amp; prosedur</h4><p>Kombinasi: for c in C: for x in c..S: dp[x] += dp[x - c]. Permutasi: for x in 1..S: for c in C: if x ≥ c: dp[x] += dp[x - c]. Keduanya dimulai dari dp[0] = 1.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk C = {1, 2, 5} dan S = 5: Loop koin di luar (Kombinasi): setelah c=1, dp=[1,1,1,1,1,1]; setelah c=2, dp=[1,1,2,2,3,3]; setelah c=5, dp=[1,1,2,2,3,4] → 4 kombinasi ({5}, {2,2,1}, {2,1,1,1}, {1,1,1,1,1}). Loop nominal di luar (Permutasi): dp[0]=1, dp[1]=1, dp[2]=2, dp[3]=3, dp[4]=5, dp[5] = dp[4]+dp[3]+dp[0] = 5+3+1 = 9 permutasi! Latihan: Verifikasi secara manual ke-9 permutasi penjumlahan untuk S = 5 dari C = {1, 2, 5}.</p>
<h4>Batas Cakupan</h4><p>Membatasi bahasan pada penghitungan tanpa batasan jumlah koin; kasus koin berbatas dibahas pada 3.D.</p>
<h4>Keterkaitan</h4><p>Mengubah fungsi min pada 3.A menjadi penjumlahan kombinatorial dan menyoroti sensitivitas urutan loop, sebelum mengontraskannya dengan Greedy di 3.C. Sumber: Laaksonen, Competitive Programmer's Handbook (2018) Bab 7; Erickson, Algorithms (2019) Bab 3.</p>
<h4>Kesalahan umum</h4><p>Menaruh loop nominal di luar saat soal meminta banyaknya himpunan kombinasi hingga hasilnya membengkak oleh permutasi berulang.</p>
</details>
<details>
<summary><h3>C. Kegagalan Algoritma Greedy pada Sistem Koin Non-Kanonik</h3></summary>
<p><strong>Catatan:</strong> Menunjukkan batas tegas kapan algoritma Greedy gagal pada penukaran koin dan mengapa DP tetap wajib dipakai.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu membangun contoh penyangkal (counterexample) untuk sistem koin non-kanonik serta mengenali kondisi sistem kanonik.</p>
<h4>Poin bahasan</h4><ul><li>Definisi sistem koin kanonik (seperti USD/IDR {1, 5, 10, 25} atau {1, 2, 5, 10}).</li><li>Contoh penyangkal klasik: C = {1, 3, 4} untuk target S = 6.</li><li>Mengapa bukti Greedy membutuhkan properti pertukaran (exchange property) yang tidak dipenuhi koin sembarang.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Sistem koin C bersifat kanonik apabila untuk setiap target S ≥ 1, pemilihan berulang koin terbesar c ≤ sisa selalu menghasilkan jumlah koin minimum yang identik dengan solusi DP.</p>
<h4>Rumus &amp; prosedur</h4><p>Kriteria 3 koin c₁=1 &lt; c₂ &lt; c₃ (Kozen &amp; Zaks; Magazine dkk.): nyatakan q = ⌈c₃/c₂⌉ dan r = q·c₂ - c₃; algoritma Greedy gagal pada S = q·c₂ apabila 1 + r &gt; q (yaitu q·c₂ - c₃ ≥ q). Contoh: untuk {1, 5, 8}, q = ⌈8/5⌉ = 2 dan r = 10 - 8 = 2 ≥ q, sehingga Greedy gagal di S = 10 (8+1+1 = 3 koin vs DP 5+5 = 2 koin).</p>
<h4>Contoh &amp; latihan</h4><p>Pada C = {1, 3, 4} dan S = 6: Greedy mengambil koin terbesar ≤ 6 yaitu 4 (sisa 2), lalu 1 + 1 → total 3 koin (4+1+1). DP menghitung dp[6] = min(dp[5]+1, dp[3]+1, dp[2]+1) = min(2+1, 1+1, 2+1) = 2 koin (3+3). Contoh lain: C = {1, 5, 6, 9} pada S = 11 memberi Greedy = 9+1+1 (3 koin) vs DP = 6+5 (2 koin). Latihan: Cari target S terkecil di mana Greedy gagal pada sistem koin C = {1, 4, 5}.</p>
<h4>Batas Cakupan</h4><p>Fokus pada batas kegagalan Greedy sebagai motivasi DP; desain algoritma Greedy pada sistem kanonik dan matroid dibahas di Buku 09.</p>
<h4>Keterkaitan</h4><p>Menegaskan batas cakupan antara Bab 3 Buku 08 dan Buku 09 melalui contoh penyangkal nyata, lalu melanjutkan ke batasan stok koin di 3.D. Sumber: Magazine, Nemhauser, & Trotter (1975) J. ACM 22(2); Cormen dkk., Intro. Algorithms Ed. 4 (2022) §15.2.</p>
<h4>Kesalahan umum</h4><p>Menggunakan logika Greedy pada soal penukaran koin umum hanya karena berhasil pada sistem pecahan mata uang standar.</p>
</details>
<details>
<summary><h3>D. Bounded Coin Change (Jumlah Koin Terbatas per Denominasi)</h3></summary>
<p><strong>Catatan:</strong> Menghitung minimum koin atau jumlah cara ketika setiap denominasi c_i hanya tersedia sebanyak m_i keping.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu memodelkan batas stok m_i lewat pengulangan terikat maupun pemecahan biner agar tidak melebihi kuota koin.</p>
<h4>Poin bahasan</h4><ul><li>Perbedaan status stok: unbounded (m_i = ∞) vs 0/1 (m_i = 1) vs bounded (m_i ≥ 1).</li><li>Pendekatan naif O(S · ∑ m_i) dan potensi TLE saat m_i besar.</li><li>Konsep reduksi biner m_i menjadi paket berukuran 1, 2, 4, ..., sisa untuk Min-Coin Change.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Bounded Coin Change membatasi koefisien k_i pada kombinasi linear ∑ k_i·c_i = S sehingga 0 ≤ k_i ≤ m_i untuk setiap jenis koin i = 1..n.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk Min-Coin Change: pecah m_i menjadi ⌈log₂(m_i)⌉ bundel koin bernilai (2^t·c_i) berbobot biaya 2^t, lalu jalankan DP 0/1 (iterasi x mundur dari S ke v). Untuk Counting DP: simpan tabel 2D atau gunakan prefix sum modulo c_i pada dp_lama.</p>
<h4>Contoh &amp; latihan</h4><p>Koin C = {2 (stok 2), 5 (stok 1)}, target S = 9: memecah koin 2 (stok 2) menjadi bundel (nilai 2, biaya 1) dan (nilai 2, biaya 1); koin 5 (stok 1) tetap (nilai 5, biaya 1). Dengan iterasi mundur pada dp[0..9]: setelah bundel (2, 1) → dp[2]=1; setelah bundel (2, 1) kedua → dp[4]=2; setelah (5, 1) → dp[9] = dp[4]+1 = 3 koin (5+2+2). Untuk S = 10, hasilnya tetap ∞ (-1) karena stok total hanya 9. Latihan: Pecah stok m = 13 menjadi bundel biner dan pastikan setiap jumlah 0..13 dapat dibentuk.</p>
<h4>Batas Cakupan</h4><p>Membatasi bahasan pada pemodelan koin terbatas; teknik optimasi Monotonic Queue O(nS) dibahas khusus di Bab 7.C.</p>
<h4>Keterkaitan</h4><p>Memperluas 3.A–3.B dari stok tak-terbatas menjadi stok terbatas m_i, yang mekanisme iterasi mundurnya dirumuskan lebih umum pada 3.E. Sumber: Kellerer, Pferschy, & Pisinger, Knapsack Problems (2004) Bab 3; Laaksonen, Competitive Programmer's Handbook (2018) Bab 7.</p>
<h4>Kesalahan umum</h4><p>Menggunakan pemecahan biner untuk Counting Combinations (menghitung banyaknya cara) karena beberapa cara berbeda bisa memetakan bundel biner yang sama atau ganda.</p>
</details>
<details>
<summary><h3>E. Optimasi Memori 1D dan Arah Iterasi Forward vs Backward</h3></summary>
<p><strong>Catatan:</strong> Menjelaskan aturan baku arah loop dalam (maju vs mundur) saat mengompresi tabel DP 2D ke larik 1D.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menentukan arah iterasi kapasitas/nominal yang benar tanpa menimbulkan bug penggunaan ulang item yang dilarang.</p>
<h4>Poin bahasan</h4><ul><li>Mengapa kompresi 2D dp[i][x] → 1D dp[x] hanya aman jika hanya baris i-1 yang dibaca.</li><li>Iterasi maju (x = c..S): membaca nilai baru pada baris i (mengizinkan pemakaian ulang / unbounded).</li><li>Iterasi mundur (x = S..c): membaca nilai lama dari baris i-1 (memaksa maksimal satu kali pakai / 0-1).</li></ul>
<h4>Definisi &amp; notasi</h4><p>Pada kompresi ruang 1D, arah iterasi (forward vs backward) menentukan apakah state dp[x - c] yang dibaca berasal dari generasi baris yang sama (i) atau generasi sebelumnya (i - 1).</p>
<h4>Rumus &amp; prosedur</h4><p>Unbounded (pakai berkali-kali): for x = c to S: dp[x] = opt(dp[x], dp[x-c] + w). 0/1 (pakai maksimal 1 kali): for x = S downto c: dp[x] = opt(dp[x], dp[x-c] + w).</p>
<h4>Contoh &amp; latihan</h4><p>Misal c = 3, biaya 1, S = 6, awal dp = [0, ∞, ∞, ∞, ∞, ∞, ∞]. Jika iterasi maju (x = 3..6): dp[3] = dp[0]+1 = 1, lalu saat x = 6 membaca dp[3] yang baru hingga dp[6] = 2 (koin 3 dipakai dua kali). Jika iterasi mundur (x = 6..3): saat x = 6, dp[3] masih ∞ hingga dp[6] = ∞; baru saat x = 3, dp[3] = 1 (koin 3 hanya terpakai sekali). Latihan: Telusuri isi larik dp[0..7] untuk satu koin c = 2 dengan iterasi maju vs mundur.</p>
<h4>Batas Cakupan</h4><p>Membatasi bahasan pada kompresi 2D → 1D; penerapan penuh pada 0/1 Knapsack dibahas di Bab 6.B.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 3 dengan aturan arah iterasi 1D dari 3.D, menjadi bekal wajib sebelum masuk ke penjadwalan berbobot di Bab 4 dan Knapsack di Bab 6. Sumber: Laaksonen, Competitive Programmer's Handbook (2018) Bab 7; Kleinberg & Tardos, Algorithm Design (2005) §6.4.</p>
<h4>Kesalahan umum</h4><p>Membalik arah loop pada masalah 0/1 menjadi maju sehingga satu item yang seharusnya tunggal ikut dihitung berkali-kali.</p>
</details>
</details>
<details>
<summary><h2>Bab 4: Penjadwalan Berbobot dan Pilihan Multi-Arah (Segmented Least Squares)</h2></summary>
<p><strong>Catatan:</strong> Menjembatani interval tanpa bobot (Greedy) ke interval berbobot (DP), penggunaan Binary Search predecessor, serta regresi garis terpotong.</p>
<details>
<summary><h3>A. Weighted Interval Scheduling: Mengapa Greedy Interval Gagal</h3></summary>
<p><strong>Catatan:</strong> Membuktikan kegagalan strategi Greedy standar pada interval berbobot dan memformalkan struktur rekursif pilih-vs-lewati.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu membedakan Activity Selection tanpa bobot (Buku 09) dari Weighted Interval Scheduling yang wajib diselesaikan dengan DP.</p>
<h4>Poin bahasan</h4><ul><li>Kegagalan semua heuristik Greedy (waktu selesai paling awal, durasi terpendek, bobot terbesar, rasio bobot/durasi).</li><li>Pengurutan interval menurut waktu selesai f₁ ≤ f₂ ≤ ... ≤ f_n.</li><li>Relasi dua pilihan pada interval ke-j: ambil j (plus solusi sebelum s_j) atau lewati j.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Diberikan n interval (s_j, f_j, v_j) yang terurut f₁ ≤ ... ≤ f_n, Weighted Interval Scheduling mencari himpunan bagian interval saling lepas yang memaksimumkan total bobot ∑ v_j.</p>
<h4>Rumus &amp; prosedur</h4><p>OPT(j) = max(v_j + OPT(p(j)), OPT(j - 1)) dengan basis OPT(0) = 0, di mana p(j) adalah indeks terbesar i &lt; j yang memenuhi f_i ≤ s_j.</p>
<h4>Contoh &amp; latihan</h4><p>Tiga interval: J1=(0, 3, v=2), J2=(1, 5, v=10), J3=(4, 6, v=2). Greedy selesai-awal memilih J1 lalu J3 dengan total 2+2 = 4. Greedy mulai-awal memilih J1+J3 = 4. DP menghitung: p(1)=0, p(2)=0, p(3)=1. OPT(1)=2; OPT(2)=max(10+0, 2)=10; OPT(3)=max(2+OPT(1), OPT(2)) = max(4, 10) = 10. Solusi optimal ialah {J2} berbobot 10. Latihan: Buat contoh 2 interval di mana Greedy bobot-terbesar kalah oleh gabungan 2 interval kecil.</p>
<h4>Batas Cakupan</h4><p>Fokus pada kegagalan Greedy dan formulasi DP; Activity Selection tanpa bobot dibahas lengkap di Buku 09.</p>
<h4>Keterkaitan</h4><p>Melanjutkan batas pemisahan paradigma dari 3.C, subbab ini memotivasi optimasi pencarian p(j) memakai Binary Search pada 4.B. Sumber: Kleinberg & Tardos, Algorithm Design (2005) §6.1; Cormen dkk., Intro. Algorithms Ed. 4 (2022) §15.1.</p>
<h4>Kesalahan umum</h4><p>Memaksa memakai Greedy bobot-terbesar atau selesai-paling-awal pada interval berbobot sehingga gagal menemukan gabungan optimal.</p>
</details>
<details>
<summary><h3>B. Pencarian Predecessor p(j) dengan Binary Search dan Rekurensi OPT(j)</h3></summary>
<p><strong>Catatan:</strong> Mempercepat pencarian p(j) dari O(n) menjadi O(log n) agar total kompleksitas penjadwalan berbobot mencapai O(n log n).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu mengintegrasikan Binary Search (Buku 07) ke dalam fase pra-komputasi tabel DP penjadwalan.</p>
<h4>Poin bahasan</h4><ul><li>Prekomputasi larik p[1..n] menggunakan upper_bound pada daftar waktu selesai f.</li><li>Kompleksitas total: O(n log n) sorting + O(n log n) binary search + O(n) pengisian tabel DP.</li><li>Rekonstruksi interval terpilih dengan menelusuri apakah v_j + OPT(p(j)) ≥ OPT(j - 1).</li></ul>
<h4>Definisi &amp; notasi</h4><p>Fungsi predecessor p(j) adalah indeks i ∈ {1..j-1} terbesar sehingga f_i ≤ s_j (interval i kompatibel dengan interval j), atau 0 jika tidak ada.</p>
<h4>Rumus &amp; prosedur</h4><p>1) Urutkan interval menaik menurut f_j. 2) Untuk tiap j = 1..n, cari indeks terbesar i &lt; j dengan f_i ≤ s_j via Binary Search O(log n). 3) Isi M[j] = max(v_j + M[p(j)], M[j-1]). 4) Rekonstruksi: jika v_j + M[p(j)] &gt; M[j-1], cetak j dan lompat ke p(j), else lompat ke j-1.</p>
<h4>Contoh &amp; latihan</h4><p>Diberikan 4 interval terurut f: J1=(1,3,v=4), J2=(2,5,v=6), J3=(4,7,v=5), J4=(6,9,v=7). Binary search menghasilkan p = [0, 0, 1, 2] (karena s₃=4 ≥ f₁=3; s₄=6 ≥ f₂=5). Tabel M: M[0]=0, M[1]=4, M[2]=max(6+0, 4)=6, M[3]=max(5+4, 6)=9, M[4]=max(7+6, 9)=13. Rekonstruksi dari j=4: 7+6=13 &gt; 9 → pilih J4, lompat ke p(4)=2; di j=2: 6+0=6 &gt; 4 → pilih J2, lompat ke 0. Solusi: {J2, J4} bernilai 13. Latihan: Tambahkan J5=(8,10,v=3) dan perbarui p[5] serta M[5].</p>
<h4>Batas Cakupan</h4><p>Membatasi bahasan pada interval diskret 1-mesin; penjadwalan k-mesin paralel berada di luar cakupan bab ini.</p>
<h4>Keterkaitan</h4><p>Menggabungkan Binary Search (Buku 07 Bab 2.B) dengan relasi 4.A untuk mencapai O(n log n), lalu diperluas ke pilihan multi-arah pada 4.C. Sumber: Kleinberg & Tardos, Algorithm Design (2005) §6.1; Erickson, Algorithms (2019) Bab 3.</p>
<h4>Kesalahan umum</h4><p>Melakukan Binary Search sebelum larik diurutkan menurut waktu selesai f_j, atau memakai syarat ketat f_i &lt; s_j saat dua interval yang bertemu di satu titik dianggap boleh berurutan.</p>
</details>
<details>
<summary><h3>C. Segmented Least Squares: Penalti Segmen dan Pilihan Multi-Arah</h3></summary>
<p><strong>Catatan:</strong> Mengoptimalkan pencocokan beberapa garis regresi linear pada n titik 2D dengan menyeimbangkan galat kuadrat dan penalti jumlah segmen.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu memodelkan transisi multi-arah O(n) per state dengan pra-komputasi biaya segmen e(i, j) dalam waktu total O(n²).</p>
<h4>Poin bahasan</h4><ul><li>Mengapa meminimalkan galat saja menghasilkan n-1 segmen dan penalti C per segmen mencegah overfitting.</li><li>Pra-komputasi galat kuadrat terkecil e(i, j) untuk seluruh (i, j) memakai prefix sum x, y, x², xy.</li><li>Relasi rekurensi multi-arah OPT(j) = min_{1 ≤ i ≤ j} (e(i, j) + C + OPT(i - 1)).</li></ul>
<h4>Definisi &amp; notasi</h4><p>Diberikan n titik terurut x₁ &lt; x₂ &lt; ... &lt; x_n dan penalti C &gt; 0, Segmented Least Squares mempartisi titik menjadi segmen-segmen berurutan untuk meminimalkan ∑ (e(i, j) + C), dengan e(i, j) adalah jumlah kuadrat galat regresi garis terbaik pada titik i..j.</p>
<h4>Rumus &amp; prosedur</h4><p>1) Hitung e(i, j) untuk 1 ≤ i ≤ j ≤ n memakai rumus garis regresi linear a, b (kompleksitas O(n²) via prefix sum). 2) OPT(0) = 0; untuk j = 1..n: OPT(j) = min_{1 ≤ i ≤ j} (e(i, j) + C + OPT(i - 1)).</p>
<h4>Contoh &amp; latihan</h4><p>Empat titik (1,1), (2,2), (3,10), (4,11) dengan penalti C = 2: segmen [1..2] tepat kolinear pada y=x hingga e(1,2)=0; segmen [3..4] tepat kolinear pada y=x+7 hingga e(3,4)=0; sedangkan menyatukan semua [1..4] memakai garis regresi ŷ = 3,8x - 3,5 memberi galat kuadrat e(1,4) = 9,8. DP menghitung: OPT(1)=2, OPT(2)=0+2=2, OPT(3)=min(e(1,3)+2, e(2,3)+2+2, 0+2+2)=4, OPT(4) = min(9,8+2, e(2,4)+2+OPT(1), e(3,4)+2+OPT(2)) = 0+2+2 = 4 (dua segmen [1..2] dan [3..4]). Latihan: Jika C dinaikkan menjadi 15, berapakah OPT(4) dan berapa segmen yang dipilih?</p>
<h4>Batas Cakupan</h4><p>Membatasi partisi segmen kontinu 1D; pencocokan polinomial berderajat tinggi atau klasterisasi k-means berada di luar cakupan.</p>
<h4>Keterkaitan</h4><p>Mengangkat pilihan biner 4.B menjadi pilihan multi-arah atas seluruh titik potong sebelumnya, sebelum diterapkan pada job deadline di 4.D. Sumber: Kleinberg & Tardos, Algorithm Design (2005) §6.3; Bellman (1961) Commun. ACM 4(6).</p>
<h4>Kesalahan umum</h4><p>Menghitung ulang e(i, j) dalam O(n) di dalam loop DP hingga kompleksitas melonjak dari O(n²) menjadi O(n³).</p>
</details>
<details>
<summary><h3>D. Job Scheduling dengan Deadline dan Profit serta Diskretisasi Waktu</h3></summary>
<p><strong>Catatan:</strong> Menyelesaikan penjadwalan pekerjaan berbatas tenggat waktu d_i dan durasi t_i (atau profit) melalui pengurutan Earliest Deadline First.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menggabungkan pengurutan tenggat waktu sebagai prasyarat agar struktur DP bergaya Knapsack berlaku.</p>
<h4>Poin bahasan</h4><ul><li>Mengapa pekerjaan yang disusun berurutan menurut tenggat d₁ ≤ d₂ ≤ ... ≤ d_n tidak kehilangan solusi optimal (exchange argument).</li><li>State dp[i][t]: profit maksimum dari i pekerjaan pertama yang selesai tidak lewat waktu t.</li><li>Diskretisasi waktu dan kapan DSU/Heap Greedy cukup untuk durasi seragam t_i = 1 (Buku 09).</li></ul>
<h4>Definisi &amp; notasi</h4><p>Diberikan n pekerjaan (durasi t_i, tenggat d_i, profit p_i), Job Scheduling mencari himpunan pekerjaan tak-tumpang-tindih yang masing-masing selesai pada w_i ≤ d_i dengan total profit ∑ p_i maksimum.</p>
<h4>Rumus &amp; prosedur</h4><p>1) Urutkan pekerjaan menurut d_i menaik. 2) Misal D = max d_i. Inisialisasi dp[0..D] = 0. 3) Untuk tiap pekerjaan (t_i, d_i, p_i): iterasikan t mundur dari min(D, d_i) hingga t_i: dp[t] = max(dp[t], dp[t - t_i] + p_i). 4) Jawaban = max_{0 ≤ t ≤ D} dp[t].</p>
<h4>Contoh &amp; latihan</h4><p>Pekerjaan: J1=(t=2, d=3, p=5), J2=(t=3, d=4, p=8), J3=(t=2, d=5, p=6), sudah terurut d_i. D=5. Setelah J1 (t≤3): dp[2]=5, dp[3]=5. Setelah J2 (t≤4): dp[3]=max(5, 8)=8, dp[4]=8. Setelah J3 (t≤5): untuk t=5, dp[5] = dp[3]+6 = 14 karena dp[3]=8 berasal dari J2 yang selesai pada t=3, lalu J3 berjalan pada t=3..5, sehingga {J2, J3} memberi profit 8+6 = 14 dalam waktu 5 ≤ d_3. Latihan: Telusuri mengapa J1 dan J3 hanya menghasilkan 11 dan bagaimana J2 mengalahkan J1.</p>
<h4>Batas Cakupan</h4><p>Membatasi bahasan pada durasi t_i beragam yang menuntut DP; kasus durasi satuan t_i = 1 dibahas pada Greedy di Buku 09.</p>
<h4>Keterkaitan</h4><p>Memadukan penjadwalan 4.A–4.C dengan iterasi mundur berkapasitas waktu seperti Knapsack, lalu disederhanakan ke jendela tetap di 4.E. Sumber: Kleinberg & Tardos, Algorithm Design (2005) §4.2 & §6.1; Skiena, Algorithm Design Manual Ed. 3 (2020) §10.5.</p>
<h4>Kesalahan umum</h4><p>Lupa mengurutkan pekerjaan menurut d_i sebelum menjalankan loop waktu mundur, atau mengiterasi t hingga D tanpa membatasinya di min(D, d_i).</p>
</details>
<details>
<summary><h3>E. Minimum Cost For Tickets dan Jendela Waktu Tetap</h3></summary>
<p><strong>Catatan:</strong> Menghitung biaya minimum tiket harian, mingguan, dan bulanan untuk daftar hari perjalanan yang diberikan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu memodelkan DP atas kalender hari maupun indeks hari perjalanan dengan jendela kedaluwarsa tetap (1, 7, 30 hari).</p>
<h4>Poin bahasan</h4><ul><li>Formulasi berbasis kalender dp[d] untuk d = 1..365 vs berbasis indeks perjalanan dp[i].</li><li>Penanganan hari tanpa perjalanan: dp[d] = dp[d - 1].</li><li>Transisi 3 pilihan tiket: costs[0] + dp[d-1], costs[1] + dp[max(0, d-7)], costs[2] + dp[max(0, d-30)].</li></ul>
<h4>Definisi &amp; notasi</h4><p>Diberikan himpunan hari perjalanan D ⊆ {1..M} dan harga tiket berlaku 1, 7, serta 30 hari berurutan (c₁, c₇, c₃₀), Minimum Cost For Tickets mencari total biaya minimum yang mencakup seluruh hari d ∈ D.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk d = 1..M: jika d ∉ D maka dp[d] = dp[d - 1]; jika d ∈ D maka dp[d] = min(dp[d - 1] + c₁, dp[max(0, d - 7)] + c₇, dp[max(0, d - 30)] + c₃₀), dengan basis dp[0] = 0.</p>
<h4>Contoh &amp; latihan</h4><p>Hari D = {1, 4, 6, 7, 8, 20} dan harga (c₁=2, c₇=7, c₃₀=15): dp[1]=2; dp[2..3]=2; dp[4]=4; dp[5]=4; dp[6]=6; dp[7] = min(dp[6]+2, dp[0]+7, 15) = 7; dp[8] = min(dp[7]+2, dp[1]+7, 15) = 9 (tiket 1 hari di hari 1 + tiket 7 hari mencakup hari 4..8); dp[9..19]=9; dp[20] = min(9+2, 9+7, 0+15) = 11. Total biaya minimum = 11. Latihan: Jika c₃₀ = 10 pada himpunan D yang sama, kapan tiket 30 hari mulai mengalahkan kombinasi tiket 1 dan 7 hari?</p>
<h4>Batas Cakupan</h4><p>Fokus pada jendela waktu tetap berjumlah kecil; penjadwalan interval berbobot umum telah dibahas pada 4.B.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 4 dengan variasi jendela waktu tetap dari 4.D, sebelum beralih ke sub-barisan menaik terpanjang (LIS) di Bab 5. Sumber: Erickson, Algorithms (2019) Bab 3; Laaksonen, Competitive Programmer's Handbook (2018) Bab 7.</p>
<h4>Kesalahan umum</h4><p>Mengabaikan hari tanpa perjalanan atau lupa mengecek indeks negatif pada d - 7 dan d - 30 tanpa batas bawah max(0, ...).</p>
</details>
</details>
<details>
<summary><h2>Bab 5: Longest Increasing Subsequence (LIS) dan Varian Urutan</h2></summary>
<p><strong>Catatan:</strong> Mempelajari formulasi kuadratik O(n²), percepatan Binary Search O(n log n), pencacahan LIS, serta perluasan ke struktur Bitonic, 2D Envelopes, dan Box Stacking.</p>
<details>
<summary><h3>A. Formulasi DP O(n²) untuk Longest Increasing Subsequence</h3></summary>
<p><strong>Catatan:</strong> Merumuskan state dp[i] sebagai panjang sub-barisan menaik terpanjang yang berakhir tepat pada elemen ke-i.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu membangun tabel LIS O(n²) dan memodelkan LIS sebagai jalur terpanjang pada DAG terurut indeks.</p>
<h4>Poin bahasan</h4><ul><li>Pemodelan DAG: sisi berarah i → j ada jika i &lt; j dan A[i] &lt; A[j].</li><li>Transisi dp[i] = 1 + max_{0 ≤ j &lt; i, A[j] &lt; A[i]} dp[j].</li><li>Perbedaan strict increasing (&lt;) vs non-decreasing (≤).</li></ul>
<h4>Definisi &amp; notasi</h4><p>Untuk barisan A[0..n-1], Longest Increasing Subsequence (LIS) adalah sub-barisan terpanjang A[i₁] &lt; A[i₂] &lt; ... &lt; A[i_k] dengan i₁ &lt; i₂ &lt; ... &lt; i_k.</p>
<h4>Rumus &amp; prosedur</h4><p>1) Inisialisasi dp[0..n-1] = 1. 2) Untuk i = 1..n-1: untuk j = 0..i-1: jika A[j] &lt; A[i] maka dp[i] = max(dp[i], dp[j] + 1). 3) Panjang LIS = max_{0 ≤ i &lt; n} dp[i].</p>
<h4>Contoh &amp; latihan</h4><p>Pada A = [10, 9, 2, 5, 3, 7, 101, 18]: dp[0]=1 (10), dp[1]=1 (9), dp[2]=1 (2), dp[3]=2 (2,5), dp[4]=2 (2,3), dp[5]=3 (2,3,7 atau 2,5,7), dp[6]=4 (2,3,7,101), dp[7]=4 (2,3,7,18). Panjang LIS maksimum ialah 4. Latihan: Ubah syarat menjadi non-decreasing pada A = [3, 3, 2, 3, 3] dan hitung seluruh nilai dp.</p>
<h4>Batas Cakupan</h4><p>Membatasi bahasan pada pendekatan DP O(n²); optimasi O(n log n) dibahas pada 5.B.</p>
<h4>Keterkaitan</h4><p>Menerapkan model DAG 1.D pada urutan angka 1D, lalu mempercepat pencarian pendahulu terbaik dari O(n) ke O(log n) pada 5.B. Sumber: Dasgupta, Papadimitriou, & Vazirani, Algorithms (2008) §6.2; Skiena, Algorithm Design Manual Ed. 3 (2020) §10.3.</p>
<h4>Kesalahan umum</h4><p>Mengembalikan dp[n-1] sebagai panjang LIS global padahal elemen terakhir larik belum tentu bagian dari LIS terpanjang.</p>
</details>
<details>
<summary><h3>B. Optimasi LIS O(n log n) dengan Binary Search (Patience Sorting)</h3></summary>
<p><strong>Catatan:</strong> Mempercepat pencarian panjang LIS dari O(n²) menjadi O(n log n) dengan memelihara larik tails terurut.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu memelihara invarian larik tails[L] dan membedakan penggunaan lower_bound vs upper_bound untuk variasi strict dan non-decreasing.</p>
<h4>Poin bahasan</h4><ul><li>Invarian tails[k]: nilai elemen ujung terkecil dari semua sub-barisan menaik sepanjang k+1.</li><li>Mengapa larik tails selalu terurut menaik sehingga layak dicari dengan Binary Search.</li><li>Rekonstruksi LIS sebenarnya memakai larik parent[] dan indeks posisi terakhir di tails.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Larik tails menyimpan nilai akhir minimum untuk setiap panjang sub-barisan menaik yang telah ditemukan; panjang larik tails pada akhir iterasi sama dengan panjang LIS.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk tiap x ∈ A: cari pos = lower_bound(tails, x) (untuk strict &lt;) atau upper_bound(tails, x) (untuk non-decreasing ≤). Jika pos == len(tails) tambahkan x ke ujung tails; jika tidak, timpa tails[pos] = x.</p>
<h4>Contoh &amp; latihan</h4><p>Pada A = [10, 9, 2, 5, 3, 7, 101, 18]: x=10 → [10]; x=9 → [9]; x=2 → [2]; x=5 → [2,5]; x=3 → [2,3]; x=7 → [2,3,7]; x=101 → [2,3,7,101]; x=18 → [2,3,7,18]. Panjang akhir tails = 4. Perhatikan bahwa isi akhir tails belum tentu membentuk LIS yang valid jika elemen kecil menggantikan elemen tengah belakangan (mis. pada [3, 4, 1], tails menjadi [1, 4], panjang 2 benar tetapi [1, 4] bukan sub-barisan asli). Latihan: Lacak tails dan parent[] pada A = [3, 4, 1, 2, 8, 5] untuk merekonstruksi LIS sebenarnya.</p>
<h4>Batas Cakupan</h4><p>Membatasi bahasan pada algoritma O(n log n) berbasis Binary Search; alternatif Segment Tree / Fenwick Tree dibahas pada struktur data Buku 05.</p>
<h4>Keterkaitan</h4><p>Mempercepat formulasi kuadratik 5.A memakai lower_bound (Buku 07 Bab 2.B), sementara keterbatasan tails untuk penghitungan jumlah LIS memotivasi 5.C. Sumber: Fredman (1975) Discrete Mathematics 11(1); Laaksonen, Competitive Programmer's Handbook (2018) Bab 7.</p>
<h4>Kesalahan umum</h4><p>Mencetak isi larik tails secara langsung sebagai elemen LIS padahal tails hanya menyimpan ujung minimum, bukan sub-barisan valid.</p>
</details>
<details>
<summary><h3>C. Counting Number of LIS dan Rekonstruksi Semua/Salah Satu LIS</h3></summary>
<p><strong>Catatan:</strong> Menghitung banyaknya sub-barisan menaik terpanjang dengan memelihara pasangan (length[i], count[i]).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu memperluas DP LIS O(n²) agar tidak hanya mencari panjang maksimum, tetapi juga jumlah total LIS berbeda.</p>
<h4>Poin bahasan</h4><ul><li>Pemeliharaan dua larik serentak: len[i] dan cnt[i] dengan basis len[i]=1, cnt[i]=1.</li><li>Dua kasus transisi saat A[j] &lt; A[i]: len[j]+1 &gt; len[i] (reset cnt[i] = cnt[j]) vs len[j]+1 == len[i] (akumulasi cnt[i] += cnt[j]).</li><li>Penjumlahan akhir cnt[i] untuk seluruh indeks i yang memiliki len[i] == max_len.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Untuk setiap indeks i, len[i] menyatakan panjang LIS yang berakhir di A[i], dan cnt[i] menyatakan banyaknya cara berbeda membentuk sub-barisan menaik sepanjang len[i] yang berakhir di A[i].</p>
<h4>Rumus &amp; prosedur</h4><p>Jika A[j] &lt; A[i]: (1) jika len[j] + 1 &gt; len[i]: len[i] = len[j] + 1, cnt[i] = cnt[j]; (2) jika len[j] + 1 == len[i]: cnt[i] += cnt[j]. Total LIS = ∑_{len[i] == max_len} cnt[i].</p>
<h4>Contoh &amp; latihan</h4><p>Pada A = [1, 3, 5, 4, 7]: i=0 (1): len=1, cnt=1; i=1 (3): len=2, cnt=1; i=2 (5): len=3, cnt=1; i=3 (4): dari j=0,1 → len=3, cnt=1; i=4 (7): dari j=2 (len=3+1=4, cnt=1) dan j=3 (len=3+1=4 → cnt += 1 = 2). Max length = 4, total LIS = cnt[4] = 2 (yaitu [1,3,5,7] dan [1,3,4,7]). Pada A = [2, 2, 2, 2], seluruh len=1, cnt=1, hingga total LIS = 4. Latihan: Hitung len[] dan cnt[] untuk A = [1, 2, 4, 3, 5, 4, 7, 2].</p>
<h4>Batas Cakupan</h4><p>Fokus pada pencacahan dan rekonstruksi O(n²); pencacahan O(n log n) via Fenwick Tree terkompresi berada di ranah struktur data lanjut.</p>
<h4>Keterkaitan</h4><p>Melengkapi 5.B dengan menambahkan state pencacahan pada struktur 5.A, sebelum memperluas pola LIS ke bentuk bitonik dan 2D di 5.D. Sumber: Dasgupta, Papadimitriou, & Vazirani, Algorithms (2008) §6.2; Erickson, Algorithms (2019) Bab 3.</p>
<h4>Kesalahan umum</h4><p>Lupa mereset cnt[i] menjadi cnt[j] saat menemukan panjang baru yang lebih besar (malah menambahkan ke cnt[i] lama).</p>
</details>
<details>
<summary><h3>D. Longest Bitonic Subsequence dan Russian Doll Envelopes (2D LIS)</h3></summary>
<p><strong>Catatan:</strong> Menggabungkan LIS maju dan mundur untuk kurva bitonik serta mengurutkan dimensi untuk mereduksi masalah 2D menjadi LIS 1D.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menyelesaikan Longest Bitonic Subsequence dan mereduksi Russian Doll Envelopes (w, h) ke LIS 1D O(n log n).</p>
<h4>Poin bahasan</h4><ul><li>Bitonic: menghitung lis_kiri[i] (maju) dan lds_kanan[i] (LIS dari kanan ke kiri), lalu max(lis_kiri[i] + lds_kanan[i] - 1).</li><li>Russian Doll Envelopes: mengurutkan w menaik dan h menurun saat w sama.</li><li>Mengapa urutan h menurun ketika w sama wajib dipakai agar dua amplop berlebar sama tidak saling memuat.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Sub-barisan bitonik adalah barisan yang menaik ketat lalu menurun ketat; Russian Doll Envelopes mencari rantai amplop terpanjang (w₁ &lt; w₂ &lt; ... &lt; w_k dan h₁ &lt; h₂ &lt; ... &lt; h_k).</p>
<h4>Rumus &amp; prosedur</h4><p>Bitonic: ans = max_i (lis[i] + lds[i] - 1). Envelopes: urutkan pasangan (w, h) berdasarkan (w naik, h turun), lalu jalankan LIS O(n log n) pada komponen h saja.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk Russian Doll Envelopes [[5,4], [6,4], [6,7], [2,3]]: urutkan (w naik, h turun) → [[2,3], [5,4], [6,7], [6,4]]. Ekstrak h = [3, 4, 7, 4]. Jalankan LIS O(n log n): tails = [3] → [3,4] → [3,4,7] → [3,4,7] (4 timpa 4). Panjang rantai maksimum = 3 ([2,3] → [5,4] → [6,7]). Jika [6,4] diletakkan sebelum [6,7], h=[3,4,4,7] tetap aman karena strict LIS tidak menerima 4→4, tetapi pada [[2,3],[5,4],[6,5],[6,7]] pengurutan h naik salah menghasilkan panjang 4 alih-alih 3! Latihan: Hitung Longest Bitonic Subsequence untuk [1, 11, 2, 10, 4, 5, 2, 1].</p>
<h4>Batas Cakupan</h4><p>Membatasi bahasan pada maksimal 2 dimensi (w, h); dominasi 3 dimensi ditangani CDQ Divide and Conquer di Buku 07 Bab 18.C.</p>
<h4>Keterkaitan</h4><p>Menerapkan teknik 5.A–5.B pada komposisi dua arah serta proyeksi 2D, lalu diperluas ke struktur 3D berorientasi rotasi di 5.E. Sumber: Skiena, Algorithm Design Manual Ed. 3 (2020) §10.3; Laaksonen, Competitive Programmer's Handbook (2018) Bab 7.</p>
<h4>Kesalahan umum</h4><p>Mengurutkan h secara menaik ketika w sama pada Russian Doll Envelopes sehingga dua amplop dengan lebar w identik tertumpuk oleh LIS.</p>
</details>
<details>
<summary><h3>E. Box Stacking dan Perluasan Urutan Parsial pada DAG</h3></summary>
<p><strong>Catatan:</strong> Memodelkan penumpukan balok 3D berotasi sebagai pencarian jalur berbobot terpanjang pada DAG terurut luas alas.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu membangkitkan rotasi unik setiap balok dan menerapkan DP mirip LIS berbobot tinggi untuk memaksimumkan tinggi tumpukan.</p>
<h4>Poin bahasan</h4><ul><li>Membangkitkan 3 orientasi per balok (w ≤ d konvensional) untuk mengurangi permutasi redundan dari 6 menjadi 3.</li><li>Pengurutan menurut luas alas w·d menurun sebagai urutan topologis DAG.</li><li>Transisi dp[i] = h_i + max_{j &lt; i, w_j &gt; w_i ∧ d_j &gt; d_i} dp[j].</li></ul>
<h4>Definisi &amp; notasi</h4><p>Diberikan n tipe balok (l, w, h), Box Stacking menghasilkan tinggi maksimum tumpukan dengan syarat tiap balok di atas memiliki panjang dan lebar alas yang secara ketat lebih kecil daripada balok di bawahnya.</p>
<h4>Rumus &amp; prosedur</h4><p>1) Untuk tiap balok, buat 3 orientasi dengan mematenkan sisi panjang alas ≥ lebar alas (w ≥ d). 2) Urutkan 3n balok menurut w·d menurun. 3) dp[i] = h_i + max_{j &lt; i, w_j &gt; w_i, d_j &gt; d_i} dp[j].</p>
<h4>Contoh &amp; latihan</h4><p>Dua tipe balok B1=(1, 2, 3) dan B2=(4, 5, 6) dengan standar Box Stacking (setiap tipe balok boleh diulang tanpa batas): dari B1 muncul (1, 3×2), (2, 3×1), (3, 2×1); dari B2 muncul (4, 6×5), (5, 6×4), (6, 5×4). Terurut luas alas menurun: (4,6×5), (5,6×4), (6,5×4), (1,3×2), (2,3×1), (3,2×1). Tumpukan valid terpanjang ialah (4,6×5) → (6,5×4) → (1,3×2) → (3,2×1) dengan total tinggi 4 + 6 + 1 + 3 = 14 (dibandingkan batas 6 + 3 = 9 apabila tiap tipe balok maksimal dipakai satu kali). Latihan: Periksa tinggi maksimum jika himpunan tipe balok {(4,6,7), (1,2,3), (4,5,6)} boleh diulang.</p>
<h4>Batas Cakupan</h4><p>Membatasi bahasan pada urutan parsial polinomial O(n²); pencairan kemasan 3D (3D Bin Packing) termasuk NP-hard dan di luar cakupan.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 5 dengan perluasan DAG LIS 5.D ke urutan parsial 3D berbobot, sebelum beralih ke keluarga masalah Knapsack di Bab 6. Sumber: Dasgupta, Papadimitriou, & Vazirani, Algorithms (2008) §6.1–§6.2; Cormen dkk., Intro. Algorithms Ed. 4 (2022) §14.3.</p>
<h4>Kesalahan umum</h4><p>Lupa mengecek apakah kedua dimensi alas (panjang dan lebar) lebih kecil secara ketat, atau salah mengizinkan rotasi berbeda dari balok tunggal ditumpuk di atas dirinya sendiri jika soal melarang pengulangan.</p>
</details>
</details>
<details>
<summary><h2>Bab 6: 0/1 Knapsack, Subset Sum, dan Kompleksitas Pseudo-Polinomial</h2></summary>
<p><strong>Catatan:</strong> Menguasai Knapsack 0/1 2D dan kompresi 1D, reduksi ke Subset Sum dan Partition, sifat pseudo-polinomial O(nW), serta Meet-in-the-Middle.</p>
<details>
<summary><h3>A. Formulasi 0/1 Knapsack 2D dan Tabel Pilihan (Ambil vs Lewati)</h3></summary>
<p><strong>Catatan:</strong> Merumuskan optimasi pengisian ransel berkapasitas W di mana tiap barang i ∈ {1..n} hanya boleh dipilih maksimal satu kali.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu mengisi tabel DP 2D dp[i][w] secara utuh dan merekonstruksi barang-barang terpilih.</p>
<h4>Poin bahasan</h4><ul><li>State dp[i][w]: nilai maksimum dari i barang pertama dengan kapasitas tepat/maksimal w.</li><li>Transisi dua cabang: lewati barang i (dp[i-1][w]) atau ambil barang i jika w_i ≤ w (v_i + dp[i-1][w - w_i]).</li><li>Rekonstruksi item dengan melacak dari dp[n][W] ke dp[0][0].</li></ul>
<h4>Definisi &amp; notasi</h4><p>Diberikan n barang berberat w_i &gt; 0 dan bernilai v_i ≥ 0 serta kapasitas W, 0/1 Knapsack mencari vektor biner x ∈ {0, 1}^n yang memaksimumkan ∑ v_i·x_i dengan syarat ∑ w_i·x_i ≤ W.</p>
<h4>Rumus &amp; prosedur</h4><p>dp[0][w] = 0 untuk semua 0 ≤ w ≤ W. Untuk i = 1..n dan w = 0..W: jika w_i &gt; w maka dp[i][w] = dp[i-1][w]; jika w_i ≤ w maka dp[i][w] = max(dp[i-1][w], dp[i-1][w - w_i] + v_i).</p>
<h4>Contoh &amp; latihan</h4><p>Tiga barang: (w=2, v=3), (w=3, v=4), (w=4, v=5) dengan W = 5. Baris 1: [0,0,3,3,3,3]; Baris 2: [0,0,3,4,4,7]; Baris 3: [0,0,3,4,5,7]. Nilai maksimum dp[3][5] = 7. Rekonstruksi: dp[3][5]=7 == dp[2][5] → barang 3 dilewati; dp[2][5]=7 ≠ dp[1][5]=3 → barang 2 diambil, sisa w = 5-3 = 2; dp[1][2]=3 ≠ dp[0][2]=0 → barang 1 diambil. Barang terpilih: {1, 2} dengan total berat 2+3=5 dan nilai 3+4=7. Latihan: Tambahkan barang ke-4 (w=5, v=8) dan perbarui baris ke-4.</p>
<h4>Batas Cakupan</h4><p>Membatasi bobot w_i sebagai bilangan bulat positif; kasus pecahan (Fractional Knapsack) dibahas pada Greedy di Buku 09.</p>
<h4>Keterkaitan</h4><p>Menyambung aturan keputusan biner Bab 2 dan Bab 3 ke dimensi ganda (indeks, kapasitas), lalu dikompresi ruangnya pada 6.B. Sumber: Kleinberg & Tardos, Algorithm Design (2005) §6.4; Dasgupta, Papadimitriou, & Vazirani, Algorithms (2008) §6.4.</p>
<h4>Kesalahan umum</h4><p>Mengisi dp[i][w] menggunakan baris i yang sama bukan baris i-1 sehingga barang tunggal terambil berkali-kali.</p>
</details>
<details>
<summary><h3>B. Optimasi Ruang 1D Backward Iteration pada 0/1 Knapsack</h3></summary>
<p><strong>Catatan:</strong> Mengurangi pemakaian memori dari O(nW) menjadi O(W) memakai satu larik 1D dengan iterasi kapasitas mundur.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu mengonversi 0/1 Knapsack 2D ke 1D dan memahami batas kapan tabel 2D tetap wajib disimpan (rekonstruksi penuh).</p>
<h4>Poin bahasan</h4><ul><li>Pembaruan in-place dp[w] = max(dp[w], dp[w - w_i] + v_i) untuk w = W turun ke w_i.</li><li>Trade-off kompresi 1D: memangkas ruang O(nW) → O(W), tetapi menghilangkan jejak rekonstruksi item.</li><li>Optimasi batas bawah loop: w turun hingga max(w_i, W - suffix_sum_w[i+1]).</li></ul>
<h4>Definisi &amp; notasi</h4><p>Kompresi 1D pada 0/1 Knapsack memelihara satu vektor dp[0..W] yang menyimpan nilai optimal generasi ke-(i-1) di sebelah kiri w dan generasi ke-i di sebelah kanan w selama iterasi mundur.</p>
<h4>Rumus &amp; prosedur</h4><p>Inisialisasi dp[0..W] = 0. Untuk i = 1..n: untuk w = W turun ke w_i: dp[w] = max(dp[w], dp[w - w_i] + v_i).</p>
<h4>Contoh &amp; latihan</h4><p>Dengan data 6.A ((2,3), (3,4), (4,5), W=5): Awal dp=[0,0,0,0,0,0]. Barang 1 (w=2,v=3): w=5..2 → [0,0,3,3,3,3]. Barang 2 (w=3,v=4): w=5 → max(3, dp[2]+4)=7; w=4 → max(3, dp[1]+4)=max(3, 0+4)=4; w=3 → max(3, dp[0]+4)=4 → [0,0,3,4,4,7]. Barang 3 (w=4,v=5): w=5 → max(7, dp[1]+5)=7; w=4 → max(4, dp[0]+5)=5 → [0,0,3,4,5,7]. Ruang berkurang 4× lipat untuk contoh ini dan n× lipat untuk kasus besar. Latihan: Buktikan bahwa menghentikan loop w pada W - ∑_{k&gt;i} w_k tetap menghasilkan dp[W] yang identik.</p>
<h4>Batas Cakupan</h4><p>Fokus pada optimasi memori DP 1D; rekonstruksi item dengan memori O(W) membutuhkan teknik Divide and Conquer ala Hirschberg.</p>
<h4>Keterkaitan</h4><p>Menerapkan aturan iterasi mundur 3.E pada tabel 6.A untuk menekan memori menjadi O(W), sebelum diadaptasi ke masalah keputusan Subset Sum di 6.C. Sumber: Laaksonen, Competitive Programmer's Handbook (2018) Bab 7; Kellerer, Pferschy, & Pisinger, Knapsack Problems (2004) Bab 2.</p>
<h4>Kesalahan umum</h4><p>Tetap mencoba merekonstruksi daftar barang dari larik 1D akhir tanpa menyimpan bitmask atau tabel 2D hingga hasil rekonstruksi rusak.</p>
</details>
<details>
<summary><h3>C. Subset Sum dan Partition Equal Subset Sum</h3></summary>
<p><strong>Catatan:</strong> Mereduksi 0/1 Knapsack bernilai sama dengan berat (v_i = w_i) ke masalah keputusan boolean dan partisi himpunan seimbang.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu memodelkan Subset Sum boolean serta mendeteksi kelayakan Partition Equal Subset Sum dalam waktu O(n·sum/2).</p>
<h4>Poin bahasan</h4><ul><li>Basis dp[0] = true dan transisi boolean dp[s] |= dp[s - a_i].</li><li>Reduksi Partition Equal Subset Sum: cek apakah total S genap, lalu cari Subset Sum dengan target S/2.</li><li>Percepatan operasi bitset (C++ std::bitset / Python big-int bitmask) untuk mengurangi faktor konstanta 64×.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Subset Sum menanyakan apakah terdapat himpunan bagian A' ⊆ A dari bilangan bulat positif sehingga ∑_{a ∈ A'} a = T; Partition Equal Subset Sum adalah kasus khusus T = (∑ A) / 2.</p>
<h4>Rumus &amp; prosedur</h4><p>1) Jika T &lt; 0 kembalikan false. 2) Basis dp[0] = true, sisanya false. 3) Untuk tiap a ∈ A: untuk s = T turun ke a: dp[s] = dp[s] OR dp[s - a]. Versi bitset: b |= (b &lt;&lt; a); cek bit ke-T.</p>
<h4>Contoh &amp; latihan</h4><p>Pada A = [1, 5, 11, 5] untuk Partition: total S = 22 (genap), target T = 11. Bitmask awal b = 0b1 (bit 0). Tambah 1: b |= b&lt;&lt;1 → {0,1}; tambah 5: b |= b&lt;&lt;5 → {0,1,5,6}; tambah 11: {0,1,5,6,11,12,16,17}; tambah 5: bit 11 sudah menyala! Maka A bisa dibagi menjadi [1, 5, 5] dan [11]. Untuk A = [1, 2, 3, 5], S = 11 (ganjil) → langsung false dalam O(n). Latihan: Gunakan bitmask pergeseran bit untuk menguji T = 9 pada A = [2, 3, 7, 8, 10].</p>
<h4>Batas Cakupan</h4><p>Membatasi masukan pada bilangan bulat tak-negatif; varian dengan angka negatif dibahas lewat pergeseran offset atau Target Sum di 6.E.</p>
<h4>Keterkaitan</h4><p>Menyederhanakan optimasi nilai 6.B menjadi logika boolean murni, sekaligus membuka analisis kompleksitas input biner vs nilai W di 6.D. Sumber: Cormen dkk., Intro. Algorithms Ed. 4 (2022) §35.5; Kleinberg & Tardos, Algorithm Design (2005) §6.4.</p>
<h4>Kesalahan umum</h4><p>Lupa memeriksa apakah total jumlah S ganjil sebelum membagi dua pada Partition, atau mengiterasi s secara maju hingga satu elemen dihitung berulang.</p>
</details>
<details>
<summary><h3>D. Kompleksitas Pseudo-Polinomial O(nW) vs NP-Completeness</h3></summary>
<p><strong>Catatan:</strong> Membedakan waktu polinomial sejati terhadap panjang bit input (log W) dari waktu pseudo-polinomial terhadap nilai numerik W.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menjelaskan mengapa solusi DP O(nW) tidak bertentangan dengan status NP-Complete dari 0/1 Knapsack dan Subset Sum.</p>
<h4>Poin bahasan</h4><ul><li>Ukuran representasi biner dari kapasitas W adalah b = ⌈log₂(W + 1)⌉ bit.</li><li>Ekspresi kompleksitas O(nW) = O(n · 2^b) bersifat eksponensial terhadap ukuran input b.</li><li>Batas praktis kapan DP Knapsack layak (W ≤ 10⁶) vs kapan gagal total (W = 10¹⁸).</li></ul>
<h4>Definisi &amp; notasi</h4><p>Algoritma bersifat pseudo-polinomial apabila waktu eksekusinya berupa polinomial terhadap nilai numerik input (W), bukan terhadap panjang pengodean biner input tersebut (log₂ W).</p>
<h4>Rumus &amp; prosedur</h4><p>Jika panjang bit kapasitas W adalah B = ⌊log₂ W⌋ + 1, maka W ≥ 2^(B-1), sehingga O(nW) ∈ Ω(n · 2^B), yakni eksponensial dalam ukuran pengodean input B.</p>
<h4>Contoh &amp; latihan</h4><p>Misal n = 50 barang. Jika W = 10.000 (≈ 14 bit), DP butuh 50 × 10.000 = 5·10⁵ operasi (~1 ms). Namun jika W hanya diperpanjang ke 10¹² (40 bit — hanya ~3× lebih panjang secara representasi biner!), operasi DP melesat ke 50 × 10¹² = 5·10¹³ langkah (~berjam-jam hingga memori habis!). Hal ini menjelaskan mengapa 0/1 Knapsack tetap NP-Complete secara teori namun sangat cepat secara praktik untuk W kecil. Latihan: Jika sebuah instans Subset Sum punya n = 200 dan nilai maksimum tiap elemen 10⁹, apakah DP O(nW) layak dijalankan?</p>
<h4>Batas Cakupan</h4><p>Fokus pada analisis kompleksitas pseudo-polinomial; bukti formal reduksi NP-Completeness dibahas di teori komputasi.</p>
<h4>Keterkaitan</h4><p>Menjelaskan batas efisiensi algoritma 6.C pada parameter W besar, sebelum melihat teknik aljabar reduksi ke Subset Sum di 6.E dan solusi W besar di 6.F. Sumber: Kleinberg & Tardos, Algorithm Design (2005) §6.4 & §8.8; Garey & Johnson, Computers and Intractability (1979) §4.2.</p>
<h4>Kesalahan umum</h4><p>Mengira O(nW) adalah algoritma polinomial sejati lalu mengklaim telah membuktikan P = NP, atau memakainya saat W mencapai 10⁹.</p>
</details>
<details>
<summary><h3>E. Target Sum, Last Stone Weight II, dan Reduksi ke Subset Sum</h3></summary>
<p><strong>Catatan:</strong> Mengubah masalah pemberian tanda (+/-) atau pembenturan elemen menjadi pencarian partisi dua kelompok P dan N.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menurunkan persamaan aljabar P - N = target dan P + N = total untuk mereduksi soal penandaan menjadi Subset Sum.</p>
<h4>Poin bahasan</h4><ul><li>Pemodelan Target Sum: mempartisi elemen menjadi himpunan bertanda positif (P) dan negatif (N).</li><li>Penurunan aljabar: 2·sum(P) = target + sum(A) → cukup hitung banyaknya subset berjumlah (target + sum(A))/2.</li><li>Reduksi Last Stone Weight II: meminimumkan |sum(P) - sum(N)| = sum(A) - 2·sum(P) dengan sum(P) ≤ ⌊sum(A)/2⌋.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Masalah pemberian tanda biner (±) pada himpunan A mencari penugasan s_i ∈ {+1, -1} untuk ∑ s_i·A[i] = target, yang secara aljabar ekuivalen dengan mencari subset P ⊆ A berjumlah T = (target + ∑ A) / 2.</p>
<h4>Rumus &amp; prosedur</h4><p>1) Hitung S = ∑ A[i]. 2) Untuk Target Sum: jika |target| &gt; S atau (target + S) ganjil, kembalikan 0; else hitung jumlah subset berjumlah T = (target + S)/2. 3) Untuk Last Stone Weight II: cari s terbesar ≤ ⌊S/2⌋ yang dapat dibentuk, lalu kembalikan S - 2·s.</p>
<h4>Contoh &amp; latihan</h4><p>Pada Target Sum dengan A = [1, 1, 1, 1, 1] dan target = 3: S = 5, maka T = (3 + 5)/2 = 4. DP pencacahan Subset Sum hingga 4: awal dp=[1,0,0,0,0]; setelah lima angka '1', dp = [1, 5, 10, 10, 5]. Maka ada dp[4] = 5 cara berbeda! Pada Last Stone Weight II A = [2, 7, 4, 1, 8, 1]: S = 23, ⌊S/2⌋ = 11. Subset sum ≤ 11 maksimum ialah 11 (mis. 7+4 atau 8+2+1), hingga sisa batu minimum = 23 - 2·11 = 1. Latihan: Ubah contoh Target Sum jika A = [1, 2, 1] dan target = 0.</p>
<h4>Batas Cakupan</h4><p>Membatasi bahasan pada elemen tak-negatif dengan tanda ±; kasus elemen bernilai negatif di masukan dapat diatasi dengan mengambil |A[i]| karena tanda awal tetap bebas dipilih.</p>
<h4>Keterkaitan</h4><p>Menerapkan kembali logika Subset Sum 6.C dengan jembatan reduksi aljabar, lalu menutup Bab 6 dengan solusi saat W sangat besar tetapi n kecil di 6.F. Sumber: Laaksonen, Competitive Programmer's Handbook (2018) Bab 7; Erickson, Algorithms (2019) Bab 3.</p>
<h4>Kesalahan umum</h4><p>Memakai larik DP berindeks negatif secara langsung tanpa pergeseran offset atau tanpa melakukan reduksi ke T = (target + S)/2.</p>
</details>
<details>
<summary><h3>F. Meet-in-the-Middle untuk Kapasitas W Besar (W ≤ 10⁹, n ≤ 40)</h3></summary>
<p><strong>Catatan:</strong> Memecah n elemen menjadi dua kelompok beranggota n/2 saat W terlalu besar untuk DP O(nW) dan n terlalu besar untuk brute force O(2ⁿ).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menggabungkan enumerasi dua paruh dengan pengurutan/Binary Search untuk menyelesaikan Knapsack/Subset Sum berkapasitas raksasa.</p>
<h4>Poin bahasan</h4><ul><li>Mengapa O(2⁴⁰) ≈ 10¹² terlalu lambat, sedangkan 2 × O(2²⁰) ≈ 2·10⁶ sangat cepat.</li><li>Membentuk semua pasangan (berat, nilai) untuk paruh kiri L dan paruh kanan R.</li><li>Menyaring pasangan terdominasi pada R (berat lebih besar tapi nilai lebih kecil) lalu Binary Search sisa kapasitas W - w_L.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Meet-in-the-Middle adalah strategi hibrida yang membelah masukan berukuran n menjadi dua himpunan berukuran n/2, membangkitkan seluruh 2^(n/2) solusi parsial di tiap sisi, lalu menggabungkannya dalam waktu O(2^(n/2) · log 2^(n/2)).</p>
<h4>Rumus &amp; prosedur</h4><p>1) Bagi A menjadi A_L (ukuran ⌊n/2⌋) dan A_R (⌈n/2⌉). 2) Bangkitkan daftar jumlah bagian S_L dan S_R. 3) Urutkan S_R menurut berat menaik dan buang elemen terdominasi (w' ≥ w dan v' ≤ v). 4) Untuk tiap (w_L, v_L) ∈ S_L dengan w_L ≤ W, cari w_R ≤ W - w_L terbesar di S_R via Binary Search.</p>
<h4>Contoh &amp; latihan</h4><p>Misal n = 4 barang (2 kiri, 2 kanan) dengan W = 10⁹: Kiri = [(4·10⁸, 5), (7·10⁸, 8)], Kanan = [(5·10⁸, 6), (3·10⁸, 4)]. Subset Kiri S_L: [(0,0), (4e8,5), (7e8,8), (11e8,13)]. Subset Kanan S_R terurut & tersaring: [(0,0), (3e8,4), (5e8,6), (8e8,10)]. Cek tiap elemen S_L yang ≤ 10⁹: (0,0) + (8e8,10) = 10; (4e8,5) + (5e8,6) = 11! (berat 9e8 ≤ 10⁹); (7e8,8) + (3e8,4) = 12! (berat 10e8 ≤ 10⁹). Nilai maksimum = 12. Latihan: Hitung jumlah maksimum elemen n yang masih muat dalam batas 10⁸ operasi memakai Meet-in-the-Middle.</p>
<h4>Batas Cakupan</h4><p>Fokus pada n ≤ 42 dengan W sangat besar; apabila W juga kecil (≤ 10⁵), DP 6.B tetap jauh lebih cepat.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 6 dengan solusi atas batasan pseudo-polinomial 6.D, sebelum mengeksplorasi varian Unbounded, Bounded, dan Multi-Dimensional Knapsack di Bab 7. Sumber: Horowitz & Sahni (1974) J. ACM 21(2); Laaksonen, Competitive Programmer's Handbook (2018) Bab 5 & 7.</p>
<h4>Kesalahan umum</h4><p>Lupa membuang entri terdominasi (berat lebih besar tetapi nilai lebih kecil/sama) di paruh kanan sebelum menjalankan Binary Search, hingga Binary Search memilih nilai sub-optimal.</p>
</details>
</details>
<details>
<summary><h2>Bab 7: Unbounded, Bounded, dan Multi-Dimensional Knapsack</h2></summary>
<p><strong>Catatan:</strong> Memperluas 0/1 Knapsack ke pemakaian tak terbatas, pemakaian terbatas via Binary Lifting dan Monotonic Queue, serta kendala multi-dimensi.</p>
<details>
<summary><h3>A. Unbounded Knapsack dan Forward Iteration 1D</h3></summary>
<p><strong>Catatan:</strong> Memaksimalkan nilai ransel saat setiap jenis barang boleh diambil berulang kali tanpa batas stok.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu membedakan transisi Unbounded Knapsack (iterasi maju) dari 0/1 Knapsack (iterasi mundur) dalam kompleksitas O(nW).</p>
<h4>Poin bahasan</h4><ul><li>Relasi rekurensi dp[w] = max(dp[w], dp[w - w_i] + v_i) dengan iterasi w = w_i..W.</li><li>Mengapa Unbounded Knapsack ekuivalen dengan Rod Cutting berdimensi kapasitas.</li><li>Pengurangan ukuran masalah: membuang barang terdominasi (w_a ≤ w_b dan v_a ≥ v_b).</li></ul>
<h4>Definisi &amp; notasi</h4><p>Unbounded Knapsack mencari vektor bilangan bulat tak-negatif x ∈ ℤ_{≥0}^n yang memaksimumkan ∑ v_i·x_i dengan syarat ∑ w_i·x_i ≤ W.</p>
<h4>Rumus &amp; prosedur</h4><p>Inisialisasi dp[0..W] = 0. Untuk i = 1..n: untuk w = w_i hingga W: dp[w] = max(dp[w], dp[w - w_i] + v_i).</p>
<h4>Contoh &amp; latihan</h4><p>Barang: A=(w=2, v=3), B=(w=3, v=5), kapasitas W = 7. Awal dp=[0,0,0,0,0,0,0,0]. Setelah A (maju w=2..7): dp=[0,0,3,3,6,6,9,9]. Setelah B (maju w=3..7): w=3 → max(3, dp[0]+5)=5; w=4 → max(6, 5)=6; w=5 → max(6, dp[2]+5)=8; w=6 → max(9, dp[3]+5)=10; w=7 → max(9, dp[4]+5)=11. Nilai maksimum dp[7] = 11 dicapai dengan kombinasi A+A+B (w=2+2+3=7, v=3+3+5=11), mengalahkan B+B (v=10) maupun A+A+A (v=9). Latihan: Hitung Unbounded Knapsack untuk W = 8 dengan barang {(1,1), (3,4), (4,5)}.</p>
<h4>Batas Cakupan</h4><p>Membatasi stok tiap barang tak terhingga; stok terbatas c_i dibahas di 7.B dan 7.C.</p>
<h4>Keterkaitan</h4><p>Mengalihkan 0/1 Knapsack Bab 6 ke pemakaian berulang sesuai aturan iterasi maju 3.E, sebelum membatasi jumlah salinan pada 7.B. Sumber: Dasgupta, Papadimitriou, & Vazirani, Algorithms (2008) §6.4; Kellerer, Pferschy, & Pisinger, Knapsack Problems (2004) Bab 8.</p>
<h4>Kesalahan umum</h4><p>Menjalankan iterasi mundur pada Unbounded Knapsack hingga barang hanya terpakai sekali, atau lupa membandingkan dengan dp[w] lama.</p>
</details>
<details>
<summary><h3>B. Bounded Knapsack dan Teknik Binary Lifting (Pemecahan Biner)</h3></summary>
<p><strong>Catatan:</strong> Mereduksi Bounded Knapsack berkuota c_i menjadi O(∑ log c_i) item 0/1 menggunakan bundel pangkat dua.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu mengimplementasikan Binary Splitting untuk Bounded Knapsack guna menekan waktu O(W · ∑ c_i) menjadi O(W · ∑ log c_i).</p>
<h4>Poin bahasan</h4><ul><li>Mengapa setiap bilangan bulat 0 ≤ k ≤ c_i dapat dinyatakan sebagai jumlah himpunan bagian dari {1, 2, 4, ..., 2^(p-1), c_i - (2^p - 1)}.</li><li>Konstruksi item virtual berbobot (t·w_i) dan bernilai (t·v_i).</li><li>Penerapan loop 0/1 Knapsack mundur terhadap daftar item virtual.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Bounded Knapsack membatasi jumlah pengambilan barang i pada rentang 0 ≤ x_i ≤ c_i; Binary Lifting memecah c_i menjadi O(log c_i) paket 0/1 yang rentang jumlahnya mencakup [0, c_i] secara penuh.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk setiap barang (w, v, c): t = 1; selama c ≥ t: tambah item 0/1 (t·w, t·v); c -= t; t *= 2; jika c &gt; 0 tambah item 0/1 (c·w, c·v). Jalankan 0/1 Knapsack mundur pada semua paket.</p>
<h4>Contoh &amp; latihan</h4><p>Misal 1 jenis barang (w=3, v=4, c=5) dan W = 10. Pemecahan biner c=5: t=1 → (3, 4), sisa 4; t=2 → (6, 8), sisa 2; sisa 2 &gt; 0 → (6, 8). Paket 0/1 virtual ialah {(3,4), (6,8), (6,8)}. Perhatikan kombinasi subset paket dapat membentuk kelipatan 0, 1, 2, 3, 4, atau 5 kali barang asli (misal 3 = 1+2, 4 = 2+2, 5 = 1+2+2). Untuk W = 10, paket (3,4) + (6,8) memberi berat 9 ≤ 10 dan nilai 12. Latihan: Pecah kuota c = 11 menjadi paket biner dan tunjukkan cara membentuk jumlah 7 dan 10.</p>
<h4>Batas Cakupan</h4><p>Membatasi bahasan pada faktor O(log c_i); penghilangan faktor logaritmik menjadi O(nW) murni dibahas di 7.C.</p>
<h4>Keterkaitan</h4><p>Menyambung Unbounded Knapsack 7.A untuk kasus stok berbatas c_i, sebelum mengoptimalkannya ke O(nW) murni memakai Monotonic Queue pada 7.C. Sumber: Kellerer, Pferschy, & Pisinger, Knapsack Problems (2004) Bab 3; Laaksonen, Competitive Programmer's Handbook (2018) Bab 7.</p>
<h4>Kesalahan umum</h4><p>Memecah c_i menjadi pangkat dua 1, 2, 4 tanpa berhenti sebelum sisa dan mengambil sisa terakhir hingga total kapasitas paket melebihi c_i.</p>
</details>
<details>
<summary><h3>C. Bounded Knapsack O(nW) dengan Monotonic Queue (Sliding Window Minimum)</h3></summary>
<p><strong>Catatan:</strong> Menghilangkan faktor log(c_i) pada Bounded Knapsack dengan mengelompokkan kapasitas menurut sisa bagi modulo w_i.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu mempartisi indeks w berdasarkan kelas kongruensi w ≡ r (mod w_i) dan memelihara maksimum jendela geser dalam O(1) amortisasi.</p>
<h4>Poin bahasan</h4><ul><li>Dekomposisi w = k·w_i + r untuk r ∈ [0, w_i - 1].</li><li>Transformasi persamaan: dp_baru[k·w_i + r] = max_{k - c_i ≤ j ≤ k} (dp_lama[j·w_i + r] - j·v_i) + k·v_i.</li><li>Penggunaan deque monoton menurun untuk mencari maksimum atas j dalam waktu O(1) per elemen.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Optimasi Monotonic Queue pada Bounded Knapsack mengelompokkan state w menurut residu r = w mod w_i dan mengekstrak faktor linear k·v_i agar nilai dalam deque bebas dari pergeseran k.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk tiap barang (w_i, v_i, c_i) dan tiap residu r ∈ [0, w_i - 1]: untuk k = 0..⌊(W-r)/w_i⌋: buang indeks j dari depan deque jika j &lt; k - c_i; buang dari belakang jika (dp_lama[j·w_i+r] - j·v_i) ≤ (dp_lama[k·w_i+r] - k·v_i); masukkan k; set dp_baru[k·w_i+r] = (dp_lama[front·w_i+r] - front·v_i) + k·v_i.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk barang (w=2, v=3, c=2), W=5, dp_lama = [0, 1, 2, 3, 4, 5]. Untuk r=0 (w = 0, 2, 4 → k = 0, 1, 2): skor(k) = dp_lama[2k] - 3k: k=0 → 0-0=0; k=1 → 2-3=-1; k=2 → 4-6=-2. Deque selalu punya front=0 (skor 0, j=0 ≥ k-2 selalu terpenuhi): dp_baru[0]=0+0=0; dp_baru[2]=0+3=3; dp_baru[4]=0+6=6. Untuk r=1 (w=1,3,5): dp_baru[1]=1, dp_baru[3]=4, dp_baru[5]=7. Total operasi tepat proporsional terhadap n·W. Latihan: Jika c=1 pada contoh di atas, telusuri kapan front=0 dikeluarkan saat k=2.</p>
<h4>Batas Cakupan</h4><p>Fokus pada reduksi kompleksitas waktu ke O(nW); teknik Monotonic Queue umum di luar Knapsack dibahas di Bab 17.A.</p>
<h4>Keterkaitan</h4><p>Menghapus overhead O(log c_i) dari Binary Lifting 7.B dengan struktur deque monoton, lalu memperluas jumlah dimensi kendala pada 7.D. Sumber: Kellerer, Pferschy, & Pisinger, Knapsack Problems (2004) §3.3; Laaksonen, Competitive Programmer's Handbook (2018) Bab 7.</p>
<h4>Kesalahan umum</h4><p>Lupa mengurangkan j·v_i sebelum memasukkan kandidat ke dalam deque sehingga nilai antar-indeks j tidak sebanding pada posisi k.</p>
</details>
<details>
<summary><h3>D. Multi-Dimensional Knapsack (Kendala Berat + Volume)</h3></summary>
<p><strong>Catatan:</strong> Memperluas tabel DP untuk menangani dua atau lebih batasan kapasitas serentak (seperti berat W dan volume V, atau jumlah nol dan satu).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu memodelkan DP berdimensi d+1 (atau d dimensi terkompresi) dan menganalisis batas kelayakan ukuran dimensi.</p>
<h4>Poin bahasan</h4><ul><li>Penambahan dimensi state: dp[w][v] untuk dua kendala W dan V.</li><li>Contoh klasik: Ones and Zeroes (anggaran jumlah '0' dan jumlah '1').</li><li>Iterasi mundur ganda (w turun ke w_i, v turun ke v_i) untuk menjaga sifat 0/1.</li></ul>
<h4>Definisi &amp; notasi</h4><p>2-Dimensional 0/1 Knapsack mencari subset barang yang memaksimumkan ∑ p_i dengan dua syarat simultan: ∑ w_i ≤ W dan ∑ v_i ≤ V.</p>
<h4>Rumus &amp; prosedur</h4><p>Inisialisasi dp[0..W][0..V] = 0. Untuk tiap item (w_i, v_i, p_i): untuk w = W turun ke w_i: untuk v = V turun ke v_i: dp[w][v] = max(dp[w][v], dp[w - w_i][v - v_i] + p_i).</p>
<h4>Contoh &amp; latihan</h4><p>Pada Ones and Zeroes: string = ['10', '0001', '111001', '1', '0'], batas m=5 nol dan n=3 satu. Hitung pasangan (nol, satu): (1,1), (3,1), (2,4), (0,1), (1,0). Dengan iterasi mundur pada tabel 6×4: ambil '10' (1,1), '1' (0,1), '0' (1,0), '0001' (3,1) → total nol = 1+0+1+3 = 5 ≤ 5, satu = 1+1+0+1 = 3 ≤ 3. Nilai maksimum dp[5][3] = 4 string (dalam 5 × 6 × 4 = 120 sel). Latihan: Mengapa kedua loop (w dan v) harus berjalan mundur untuk sifat 0/1, dan apakah urutan w di luar atau v di luar memengaruhi hasil?</p>
<h4>Batas Cakupan</h4><p>Membatasi bahasan pada 2–3 dimensi kapasitas berbatas kecil; Multi-Dimensional Knapsack umum dengan d besar bersifat APX-hard dan di luar cakupan.</p>
<h4>Keterkaitan</h4><p>Menambah dimensi kendala pada 0/1 Knapsack 7.B–7.C, lalu menutup Bab 7 dengan perbandingan tegas terhadap Greedy Knapsack di 7.E. Sumber: Kellerer, Pferschy, & Pisinger, Knapsack Problems (2004) Bab 9; Skiena, Algorithm Design Manual Ed. 3 (2020) §10.8.</p>
<h4>Kesalahan umum</h4><p>Menjalankan satu loop maju dan satu loop mundur pada kasus 0/1 hingga barang tetap terpakai ulang pada dimensi yang beriterasi maju.</p>
</details>
<details>
<summary><h3>E. Fractional Knapsack (Greedy Buku 09) vs 0/1 Knapsack (DP Buku 08)</h3></summary>
<p><strong>Catatan:</strong> Memperjelas batas paradigma antara Knapsack kontinu yang cukup memakai rasio nilai/berat Greedy dan Knapsack diskret 0/1.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu membuktikan secara formal mengapa pemecahan barang kontinu memungkinkan Greedy O(n log n) sedangkan barang utuh menuntut DP.</p>
<h4>Poin bahasan</h4><ul><li>Struktur pilihan Greedy: urutkan menurut rasio densitas v_i / w_i menurun.</li><li>Contoh penyangkal mengapa rasio v_i / w_i gagal pada 0/1 Knapsack.</li><li>Kesimpulan batas cakupan: barang tak-terpecah → Buku 08 (DP), barang terpecah → Buku 09 (Greedy).</li></ul>
<h4>Definisi &amp; notasi</h4><p>Fractional Knapsack melonggarkan variabel keputusan menjadi bilangan riil x_i ∈ [0, 1], sedangkan 0/1 Knapsack memaksakan variabel biner x_i ∈ {0, 1}.</p>
<h4>Rumus &amp; prosedur</h4><p>Fractional: urutkan v_1/w_1 ≥ ... ≥ v_n/w_n; ambil penuh selama sisa kapasitas ≥ w_i, lalu ambil fraksi (sisa / w_k) pada barang pemutus. 0/1: wajib memakai DP O(nW) atau Meet-in-the-Middle.</p>
<h4>Contoh &amp; latihan</h4><p>Diberikan W = 50 dan tiga barang: A=(w=10, v=60, rasio=6), B=(w=20, v=100, rasio=5), C=(w=30, v=120, rasio=4). Pada Fractional Knapsack: ambil A (10), B (20), dan 2/3 dari C (20) → total nilai 60 + 100 + 80 = 240. Pada 0/1 Knapsack: Greedy rasio mengambil A+B (berat 30, nilai 160; sisa 20 tidak cukup untuk C), padahal solusi DP optimal mengambil B+C (berat 50, nilai 100 + 120 = 220!). Latihan: Hitung selisih nilai Greedy vs DP jika kapasitas dinaikkan ke W = 40.</p>
<h4>Batas Cakupan</h4><p>Fokus pada garis pemisah DP vs Greedy; analisis lengkap algoritma Greedy dibahas di Buku 09.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 7 dengan pemisahan tegas antara Buku 08 dan Buku 09, sebelum memindahkan DP ke ruang matriks dua dimensi di Bab 8. Sumber: Cormen dkk., Intro. Algorithms Ed. 4 (2022) §15.2; Kleinberg & Tardos, Algorithm Design (2005) §6.4.</p>
<h4>Kesalahan umum</h4><p>Menerapkan heuristik rasio v_i/w_i pada 0/1 Knapsack di mana sisa kapasitas yang terbuang menyebabkan kehilangan nilai yang jauh lebih besar.</p>
</details>
</details>
<details>
<summary><h2>Bab 8: Dynamic Programming pada Grid 2D dan Jalur Matriks</h2></summary>
<p><strong>Catatan:</strong> Memodelkan pergerakan pada kisi 2D untuk pencacahan jalur, optimasi biaya, evaluasi mundur, submatriks persegi, serta dua jalur simultan.</p>
<details>
<summary><h3>A. Unique Paths, Rintangan Grid, dan Kondisi Batas</h3></summary>
<p><strong>Catatan:</strong> Menghitung banyaknya jalur monoton (kanan/bawah) pada grid m×n termasuk sel yang terblokir rintangan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menginisialisasi baris pertama dan kolom pertama secara tepat saat terdapat sel rintangan (obstacle = 1).</p>
<h4>Poin bahasan</h4><ul><li>Transisi dasar: dp[i][j] = dp[i-1][j] + dp[i][j-1].</li><li>Penanganan rintangan: jika grid[i][j] == 1, maka dp[i][j] = 0.</li><li>Perbandingan rumus kombinasi C(m+n-2, m-1) untuk grid kosong vs DP untuk grid berintangan.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Pada grid m×n dengan sel terhalang grid[i][j] ∈ {0, 1}, dp[i][j] menyatakan banyaknya jalur unik dari (0, 0) ke (i, j) dengan langkah hanya ke kanan (i, j+1) atau ke bawah (i+1, j).</p>
<h4>Rumus &amp; prosedur</h4><p>Jika grid[0][0] == 1 kembalikan 0; else dp[0][0] = 1. Untuk i=0..m-1, j=0..n-1: jika grid[i][j] == 1 maka dp[i][j] = 0; else dp[i][j] = (dp[i-1][j] jika i&gt;0) + (dp[i][j-1] jika j&gt;0).</p>
<h4>Contoh &amp; latihan</h4><p>Pada grid 3×3 dengan satu rintangan di tengah (1, 1): Baris 0: [1, 1, 1]. Baris 1: [1, 0, 1]. Baris 2: [1, 1, 2]. Terdapat 2 jalur valid menuju (2, 2), yaitu menyusuri tepi kanan atas atau tepi kiri bawah. Tanpa rintangan, jumlah jalur adalah C(4, 2) = 6. Jika rintangan ada di (0, 1), maka sel (0, 2) pada baris 0 juga menjadi 0 karena tidak dapat dijangkau dari kiri! Latihan: Hitung jumlah jalur unik pada grid 3×4 dengan rintangan di (1, 1) dan (1, 2).</p>
<h4>Batas Cakupan</h4><p>Membatasi langkah hanya 2 arah (DAG); pencarian jalur 4 arah pada labirin dibahas memakai BFS/DFS di Buku 11.</p>
<h4>Keterkaitan</h4><p>Mengadaptasi DAG grid 1.D ke masalah pencacahan jalur spasial 2D, lalu memperluasnya ke optimasi biaya beruang O(n) pada 8.B. Sumber: Laaksonen, Competitive Programmer's Handbook (2018) Bab 7; Erickson, Algorithms (2019) Bab 3.</p>
<h4>Kesalahan umum</h4><p>Mengisi seluruh baris pertama dan kolom pertama dengan angka 1 sebelum memeriksa adanya rintangan di sel awal atau di tengah tepi.</p>
</details>
<details>
<summary><h3>B. Minimum Path Sum dan Rolling Array 1D untuk Grid</h3></summary>
<p><strong>Catatan:</strong> Mencari lintasan berjumlah bobot minimum pada grid m×n sekaligus menekan ruang memori dari O(mn) menjadi O(min(m, n)).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu mengompresi tabel DP grid 2D menjadi larik 1D dengan iterasi kolom maju.</p>
<h4>Poin bahasan</h4><ul><li>Transisi 2D: dp[i][j] = grid[i][j] + min(dp[i-1][j], dp[i][j-1]).</li><li>Kompresi 1D: dp[j] lama mewakili sel atas (i-1, j), sedangkan dp[j-1] baru mewakili sel kiri (i, j-1).</li><li>Syarat batas j = 0 (hanya dari atas) dan i = 0 (hanya dari kiri).</li></ul>
<h4>Definisi &amp; notasi</h4><p>Minimum Path Sum mencari nilai ∑ grid[r][c] terkecil sepanjang jalur monoton dari (0, 0) ke (m-1, n-1) dalam waktu O(mn) dan ruang O(n).</p>
<h4>Rumus &amp; prosedur</h4><p>Set dp[0] = grid[0][0]; untuk j = 1..n-1: dp[j] = dp[j-1] + grid[0][j]. Untuk i = 1..m-1: dp[0] += grid[i][0]; untuk j = 1..n-1: dp[j] = grid[i][j] + min(dp[j], dp[j-1]).</p>
<h4>Contoh &amp; latihan</h4><p>Pada grid 3×3 [[1, 3, 1], [1, 5, 1], [4, 2, 1]]: Baris 0 → dp = [1, 4, 5]. Baris 1 → dp[0] = 1+1=2; j=1: 5+min(4,2)=7; j=2: 1+min(5,7)=6 → dp = [2, 7, 6]. Baris 2 → dp[0] = 2+4=6; j=1: 2+min(7,6)=8; j=2: 1+min(6,8)=7 → dp = [6, 8, 7]. Jalur minimum bernilai 7 (1→3→1→1→1). Latihan: Rekonstruksi jalur jika hanya diizinkan memakai memori O(n) atau jelaskan mengapa perlu tabel 2D untuk rekonstruksi langsung.</p>
<h4>Batas Cakupan</h4><p>Membatasi pergerakan hanya kanan dan bawah; jalur grid dengan biaya pergerakan ke 4 arah membutuhkan Dijkstra di Buku 11.</p>
<h4>Keterkaitan</h4><p>Menyambung pencacahan jalur 8.A dengan optimasi nilai dan kompresi rolling array, sebelum membalik arah evaluasi ke mundur pada 8.C. Sumber: Laaksonen, Competitive Programmer's Handbook (2018) Bab 7; Skiena, Algorithm Design Manual Ed. 3 (2020) §10.4.</p>
<h4>Kesalahan umum</h4><p>Memakai sentinel 0 pada tepi atas/kiri untuk operasi min() hingga min(0, nilai_valid) selalu memilih 0 yang tidak valid.</p>
</details>
<details>
<summary><h3>C. Dungeon Game (Evaluasi Mundur / Backward DP untuk Kesehatan Minimum)</h3></summary>
<p><strong>Catatan:</strong> Menentukan kesehatan awal minimum untuk mencapai pojok kanan bawah tanpa pernah menyentuh HP ≤ 0.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu mengenali mengapa evaluasi maju gagal pada kendala ambang batas (HP ≥ 1) dan membalik arah evaluasi menjadi mundur.</p>
<h4>Poin bahasan</h4><ul><li>Mengapa DP maju gagal: memilih antara (HP saat ini tinggi tapi butuh HP awal besar) vs (HP saat ini rendah tapi HP awal kecil) tidak punya urutan total.</li><li>Definisi mundur dp[i][j]: HP minimum yang dibutuhkan tepat sebelum memasuki sel (i, j) agar selamat hingga tujuan.</li><li>Transisi mundur: need = min(dp[i+1][j], dp[i][j+1]) - dungeon[i][j]; dp[i][j] = max(1, need).</li></ul>
<h4>Definisi &amp; notasi</h4><p>Pada Dungeon Game, dp[i][j] menyatakan titik kesehatan (HP) minimum ≥ 1 yang harus dimiliki pemain sesaat sebelum memasuki sel (i, j) agar dapat mencapai sel (m-1, n-1) dengan HP selalu ≥ 1.</p>
<h4>Rumus &amp; prosedur</h4><p>Basis: dp[m-1][n-1] = max(1, 1 - dungeon[m-1][n-1]). Untuk i = m-1 turun ke 0, j = n-1 turun ke 0: dp[i][j] = max(1, min(dp[i+1][j], dp[i][j+1]) - dungeon[i][j]).</p>
<h4>Contoh &amp; latihan</h4><p>Pada grid 3×3 [[-2, -3, 3], [-5, -10, 1], [10, 30, -5]]: (2,2) butuh max(1, 1-(-5))=6. Baris 2: (2,1) butuh max(1, 6-30)=1; (2,0) butuh max(1, 1-10)=1. Baris 1: (1,2) butuh max(1, 6-1)=5; (1,1) butuh max(1, min(5,1)-(-10))=11; (1,0) butuh max(1, min(11,1)-(-5))=6. Baris 0: (0,2) butuh max(1, 5-3)=2; (0,1) butuh max(1, min(2,11)-(-3))=5; (0,0) butuh max(1, min(5,6)-(-2))=7. Kesehatan awal minimum = 7 (jalur kanan-kanan-bawah-bawah: 7-2-3+3+1-5 = 1). Latihan: Verifikasi apakah jalur bawah-bawah-kanan-kanan cukup dengan HP awal 7.</p>
<h4>Batas Cakupan</h4><p>Fokus pada evaluasi mundur untuk kendala bertahan hidup; pergerakan dengan pengisian ulang energi di luar pola grid kanan/bawah tidak dibahas.</p>
<h4>Keterkaitan</h4><p>Mengontraskan arah evaluasi maju 8.B dengan arah mundur saat ketergantungan syarat berada di masa depan, sebelum masuk ke submatriks persegi di 8.D. Sumber: Erickson, Algorithms (2019) Bab 3; Laaksonen, Competitive Programmer's Handbook (2018) Bab 7.</p>
<h4>Kesalahan umum</h4><p>Menghitung selisih kumulatif dari (0, 0) secara maju hingga lupa bahwa tambahan HP besar di akhir jalur tidak bisa menolong defisit HP di awal jalur.</p>
</details>
<details>
<summary><h3>D. Maximal Square dan Counting Square Submatrices pada Matriks Biner</h3></summary>
<p><strong>Catatan:</strong> Mencari sisi persegi terbesar berisi angka '1' dan menghitung seluruh submatriks persegi '1' dalam waktu O(mn).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menurunkan relasi geometris min(atas, kiri, kiri-atas) + 1 pada matriks biner.</p>
<h4>Poin bahasan</h4><ul><li>Definisi dp[i][j]: panjang sisi persegi terbesar berisi '1' yang pojok kanan bawahnya di (i, j).</li><li>Mengapa dp[i][j] = 1 + min(dp[i-1][j], dp[i][j-1], dp[i-1][j-1]) jika matrix[i][j] == '1'.</li><li>Hubungan langsung: jumlah submatriks persegi berujung di (i, j) tepat sama dengan dp[i][j], hingga total persegi = ∑ dp[i][j].</li></ul>
<h4>Definisi &amp; notasi</h4><p>Untuk matriks biner M[0..m-1][0..n-1], dp[i][j] menyatakan ukuran sisi maksimum s ≥ 0 dari bujur sangkar berisi seluruhnya 1 yang berakhir di pojok kanan-bawah (i, j).</p>
<h4>Rumus &amp; prosedur</h4><p>Jika M[i][j] == 0 maka dp[i][j] = 0; jika M[i][j] == 1 dan (i==0 atau j==0) maka dp[i][j] = 1; selain itu dp[i][j] = 1 + min(dp[i-1][j], dp[i][j-1], dp[i-1][j-1]). Luas terbesar = (max dp[i][j])²; total persegi = ∑ dp[i][j].</p>
<h4>Contoh &amp; latihan</h4><p>Matriks 3×4: [[0,1,1,1], [1,1,1,1], [0,1,1,1]]. Baris 0: [0,1,1,1]. Baris 1: [1, 1, 2, 2]. Baris 2: [0, 1, 2, 3]. Nilai max(dp) = 3, hingga luas persegi terbesar ialah 3² = 9 (pada kolom 1..3). Total semua submatriks persegi bernilai 1 ialah ∑ dp = (0+1+1+1) + (1+1+2+2) + (0+1+2+3) = 15 persegi! Latihan: Tunjukkan dengan menggambar contoh 2×2 mengapa tidak cukup hanya memeriksa min(atas, kiri) tanpa kiri-atas.</p>
<h4>Batas Cakupan</h4><p>Membatasi bahasan pada submatriks persegi; Maximal Rectangle (persegi panjang sembarang) memakai Monotonic Stack / Largest Rectangle in Histogram (Buku 07 Bab 13.C).</p>
<h4>Keterkaitan</h4><p>Menyambung DP grid 8.A–8.C dari pencarian jalur menjadi pengenalan bentuk persegi lokal, lalu menutup Bab 8 dengan jalur ganda simultan di 8.E. Sumber: Skiena, Algorithm Design Manual Ed. 3 (2020) §10.4; Erickson, Algorithms (2019) Bab 3.</p>
<h4>Kesalahan umum</h4><p>Lupa mengkuadratkan nilai max(dp[i][j]) saat soal meminta luas persegi terbesar, atau lupa menyertakan sel diagonal kiri-atas dp[i-1][j-1].</p>
</details>
<details>
<summary><h3>E. Cherry Pickup: Dua Jalur Simultan (Reduksi State 4D ke 3D)</h3></summary>
<p><strong>Catatan:</strong> Mengoptimalkan pengumpulan poin untuk perjalanan pulang-pergi pada grid dengan memodelkan dua agen yang berjalan maju serentak.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu mereduksi state 4D (r₁, c₁, r₂, c₂) menjadi 3D (r₁, c₁, r₂) melalui invarian jumlah langkah t = r₁ + c₁ = r₂ + c₂.</p>
<h4>Poin bahasan</h4><ul><li>Mengapa menjalankan DP jalur maksimum dua kali secara berurutan (pergi lalu pulang) gagal secara fundamental.</li><li>Ekuivalensi perjalanan pergi-pulang dengan dua agen berjalan maju serentak dari (0, 0) ke (n-1, n-1).</li><li>Penanganan sel yang sama (r₁ == r₂, c₁ == c₂): poin sel hanya dihitung satu kali.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Pada grid n×n bernilai {-1 (duri), 0, 1}, Cherry Pickup mencari jumlah maksimum sel bernilai 1 yang dikumpulkan oleh dua lintasan monoton dari (0, 0) ke (n-1, n-1) dengan sel beririsan hanya dihitung sekali.</p>
<h4>Rumus &amp; prosedur</h4><p>Karena langkah t = r₁ + c₁ = r₂ + c₂, maka c₂ = r₁ + c₁ - r₂. State dp[r₁][c₁][r₂] memaksimalkan poin dari 4 kombinasi langkah sebelumnya: (r₁-1, r₂-1), (r₁-1, r₂), (r₁, r₂-1), (r₁, r₂), ditambah grid[r₁][c₁] + (grid[r₂][c₂] jika r₁ ≠ r₂). Kompleksitas O(n³).</p>
<h4>Contoh &amp; latihan</h4><p>Pada grid 3×3 [[1,1,0], [0,1,1], [1,1,1]]: jika hanya menjalankan 1 jalur pergi terbaik lalu menghapus ceri dan jalan pulang, jalur pertama mungkin mengambil 1→1→1→1→1 (5 ceri) dan menyisakan jalan pulang hanya mengambil 1 ceri (total 6). Dengan dua jalur serentak: jalur A mengambil tepi atas-kanan (0,0)→(0,1)→(1,1)→(1,2)→(2,2) dan jalur B mengambil (0,0)→(1,0)→(2,0)→(2,1)→(2,2), mengumpulkan seluruh 7 ceri yang tersedia! Latihan: Jika ada duri -1 di sel (1, 1), bagaimana transisi mencegah agen melewati sel tersebut?</p>
<h4>Batas Cakupan</h4><p>Membatasi bahasan pada 2 agen pada grid n×n (n ≤ 50); untuk k agen umum pada jaringan, masalah dimodelkan dengan Min-Cost Max-Flow di Buku 11.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 8 dengan reduksi dimensi state 4D → 3D pada grid 8.A–8.D, sebelum beralih ke perbandingan dua deret (LCS) di Bab 9. Sumber: Erickson, Algorithms (2019) Bab 3; Laaksonen, Competitive Programmer's Handbook (2018) Bab 7.</p>
<h4>Kesalahan umum</h4><p>Mencoba pendekatan Greedy 'cari satu jalur maksimum, kosongkan grid, lalu cari jalur kedua' yang gagal memaksimalkan total gabungan dua jalur.</p>
</details>
</details>
<details>
<summary><h2>Bab 9: Longest Common Subsequence (LCS) dan Varian Deret</h2></summary>
<p><strong>Catatan:</strong> Membedah LCS klasik O(mn), kompresi dua baris O(min(m, n)), Shortest Common Supersequence, reduksi ke LIS, serta Longest Palindromic Subsequence.</p>
<details>
<summary><h3>A. Formulasi LCS O(mn) dan Tabel Arah Rekonstruksi</h3></summary>
<p><strong>Catatan:</strong> Menentukan sub-barisan bersama terpanjang dari dua string X[1..m] dan Y[1..n] beserta rekonstruksi karakternya.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu mengisi tabel LCS 2D dan merekonstruksi string LCS dengan melacak kecocokan karakter dan arah maks.</p>
<h4>Poin bahasan</h4><ul><li>Dua kasus transisi: jika X[i] == Y[j] maka dp[i][j] = 1 + dp[i-1][j-1]; jika tidak, max(dp[i-1][j], dp[i][j-1]).</li><li>Perbedaan mendasar sub-barisan (subsequence, tidak harus bersebelahan) vs substring (bersebelahan).</li><li>Rekonstruksi karakter dari (m, n) mundur ke (0, 0) dalam waktu O(m + n).</li></ul>
<h4>Definisi &amp; notasi</h4><p>Diberikan dua barisan X[1..m] dan Y[1..n], Longest Common Subsequence (LCS) adalah barisan Z terpanjang yang merupakan sub-barisan dari X sekaligus Y.</p>
<h4>Rumus &amp; prosedur</h4><p>dp[i][0] = dp[0][j] = 0. Untuk i=1..m, j=1..n: jika X[i]==Y[j] maka dp[i][j] = dp[i-1][j-1] + 1; else dp[i][j] = max(dp[i-1][j], dp[i][j-1]).</p>
<h4>Contoh &amp; latihan</h4><p>Pada X = 'ABCBDAB' (m=7) dan Y = 'BDCABA' (n=6): pengisian baris per baris menghasilkan dp[7][6] = 4. Menelusuri mundur dari (7,6): X[7]='B' ≠ Y[6]='A' → naik ke (6,6) dp=4 ('A'=='A', ambil 'A', ke (5,5)); 'D'≠'B' → kiri ke (5,4) ('B'=='B', ambil 'B', ke (4,3)); 'B'≠'A' → ... sehingga menghasilkan 'BCBA' (atau 'BDAB') sepanjang 4. Latihan: Isi seluruh tabel LCS 5×5 untuk X = 'STONE' dan Y = 'LONGEST' dan temukan panjangnya (3: 'ONE').</p>
<h4>Batas Cakupan</h4><p>Membatasi bahasan pada dua barisan berpanjang m, n ≤ 5000; LCS k ≥ 3 barisan membutuhkan ruang O(n^k) dan di luar fokus utama.</p>
<h4>Keterkaitan</h4><p>Memindahkan DP 2D dari grid spasial Bab 8 ke pasangan indeks dua string (i, j), sebelum menekan pemakaian memorinya di 9.B. Sumber: Cormen dkk., Intro. Algorithms Ed. 4 (2022) §14.4; Kleinberg & Tardos, Algorithm Design (2005) §6.6.</p>
<h4>Kesalahan umum</h4><p>Menggunakan logika Longest Common Substring (mereset dp[i][j] = 0 saat X[i] ≠ Y[j]) padahal soal meminta sub-barisan.</p>
</details>
<details>
<summary><h3>B. Optimasi Ruang LCS O(min(m, n)) dengan Dua Baris</h3></summary>
<p><strong>Catatan:</strong> Mengurangi kebutuhan memori LCS dari O(mn) menjadi O(min(m, n)) menggunakan dua larik baris (atau satu larik dengan variabel diagonal).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu memilih string terpendek sebagai dimensi kolom dan menyimpan variabel prev_diag untuk menjaga nilai dp[i-1][j-1].</p>
<h4>Poin bahasan</h4><ul><li>Penukaran string jika m &lt; n sehingga ukuran vektor tepat min(m, n) + 1.</li><li>Teknik dua baris prev[] dan curr[] dalam waktu O(mn) dan ruang 2·min(m, n).</li><li>Teknik satu baris dengan menyimpan nilai diagonal lama sebelum menimpa curr[j].</li></ul>
<h4>Definisi &amp; notasi</h4><p>Kompresi ruang LCS hanya mempertahankan baris sebelumnya dan baris aktif (atau satu baris plus satu variabel penyimpan dp[i-1][j-1]) karena transisi sel (i, j) hanya membaca (i-1, j-1), (i-1, j), dan (i, j-1).</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk i=1..m: prev_diag = 0; untuk j=1..n: temp = dp[j]; jika X[i]==Y[j] maka dp[j] = prev_diag + 1; else dp[j] = max(dp[j], dp[j-1]); prev_diag = temp.</p>
<h4>Contoh &amp; latihan</h4><p>Jika m = 10.000 dan n = 10.000, tabel 2D 32-bit membutuhkan 10⁸ × 4 B = 400 MB. Dengan teknik satu baris O(min(m, n)), memori turun drastis menjadi 10.001 × 4 B ≈ 40 KB (hemat 10.000× lipat!). Uji langkah mini X='AB', Y='BAB': awal dp=[0,0,0,0]. i=1 ('A'): j=1 ('B')→0; j=2 ('A')→prev_diag(0)+1=1; j=3 ('B')→max(0,1)=1 → dp=[0,0,1,1]. i=2 ('B'): j=1 ('B')→0+1=1; j=2 ('A')→max(1,1)=1; j=3 ('B')→prev_diag(1)+1=2 → dp=[0,1,1,2]. Panjang LCS = 2. Latihan: Tunjukkan nilai variabel temp dan prev_diag pada setiap langkah j untuk X='AC', Y='CA'.</p>
<h4>Batas Cakupan</h4><p>Fokus pada penghitungan panjang LCS hemat-memori; rekonstruksi string dalam ruang O(m+n) dibahas via algoritma Hirschberg di Bab 10.D.</p>
<h4>Keterkaitan</h4><p>Menerapkan penghematan ruang pada tabel LCS 9.A dengan tetap menjaga nilai diagonal dp[i-1][j-1], sebelum mengaitkan LCS dengan Supersequence pada 9.C. Sumber: Cormen dkk., Intro. Algorithms Ed. 4 (2022) §14.4; Hirschberg (1975) Commun. ACM 18(6).</p>
<h4>Kesalahan umum</h4><p>Menimpa dp[j] lebih dulu saat j bergerak maju lalu membaca dp[j-1] dengan mengira itu nilai dp[i-1][j-1], hingga panjang LCS dihitung berlipat.</p>
</details>
<details>
<summary><h3>C. Shortest Common Supersequence (SCS) dan Reduksi dari LCS</h3></summary>
<p><strong>Catatan:</strong> Menentukan string terpendek yang memuat X dan Y sebagai sub-barisan melalui hubungan identitas panjang |SCS| = m + n - |LCS|.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu membuktikan hubungan panjang SCS-LCS serta membangun string SCS utuh baik lewat tabel LCS maupun tabel SCS langsung.</p>
<h4>Poin bahasan</h4><ul><li>Karakter dalam LCS cukup ditulis satu kali; karakter di luar LCS wajib ditulis masing-masing.</li><li>Rumus panjang minimum: |SCS(X, Y)| = |X| + |Y| - |LCS(X, Y)|.</li><li>Rekonstruksi string SCS dari tabel DP LCS dengan memasukkan karakter sisa sebelum pindah baris/kolom.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Shortest Common Supersequence (SCS) dari X dan Y adalah string terpendek Z sehingga X adalah sub-barisan dari Z dan Y juga merupakan sub-barisan dari Z.</p>
<h4>Rumus &amp; prosedur</h4><p>Panjang: len(SCS) = m + n - LCS[m][n]. Rekonstruksi dari (i=m, j=n): selama i&gt;0 dan j&gt;0: jika X[i]==Y[j] tulis X[i] (i--, j--); else jika LCS[i-1][j] &gt; LCS[i][j-1] tulis X[i] (i--); else tulis Y[j] (j--). Tambahkan sisa X[1..i] atau Y[1..j] lalu balik hasil.</p>
<h4>Contoh &amp; latihan</h4><p>Pada X = 'AGGTAB' (m=6) dan Y = 'GXTXAYB' (n=7): LCS(X, Y) = 'GTAB' (panjang 4). Maka panjang SCS = 6 + 7 - 4 = 9. Menelusuri mundur tabel LCS menghasilkan string SCS berpanjang 9, yaitu 'AGGXTXAYB' (memuat A-G-G-T-A-B sekaligus G-X-T-X-A-Y-B). Latihan: Tentukan panjang dan satu string SCS untuk X = 'ABAC' dan Y = 'CAB'.</p>
<h4>Batas Cakupan</h4><p>Membatasi bahasan pada 2 string; SCS untuk himpunan string berjumlah k sembarang bersifat NP-hard.</p>
<h4>Keterkaitan</h4><p>Menggunakan langsung hasil tabel LCS 9.A sebagai komponen penyusun supersequence, lalu beralih ke percepatan kasus elemen jarang di 9.D. Sumber: Cormen dkk., Intro. Algorithms Ed. 4 (2022) §14.4; Gusfield, Algorithms on Strings (1997) Bab 11.</p>
<h4>Kesalahan umum</h4><p>Lupa menyertakan sisa prefiks X[1..i] atau Y[1..j] ketika salah satu indeks sudah mencapai 0 saat penelusuran mundur.</p>
</details>
<details>
<summary><h3>D. Reduksi LCS ke LIS O((m+n) log n) untuk Elemen Unik / Jarang</h3></summary>
<p><strong>Catatan:</strong> Mempercepat LCS di bawah O(mn) ketika elemen penyusun salah satu barisan unik atau jumlah pasangan cocok (M) jauh lebih kecil dari m·n.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu memetakan indeks kemunculan elemen X di Y secara menurun per karakter lalu menjalankan LIS O(M log n).</p>
<h4>Poin bahasan</h4><ul><li>Pemetaan posisi: untuk setiap karakter c, simpan daftar indeks kemunculannya di Y dalam urutan menurun.</li><li>Mengapa urutan indeks kemunculan per karakter wajib menurun (mencegah satu elemen Y dicocokkan dua kali oleh huruf yang sama di X).</li><li>Kompleksitas Hunt-Szymanski: O((m + M) log n), sangat cepat saat M = O(n) (misalnya permutasi).</li></ul>
<h4>Definisi &amp; notasi</h4><p>Jika M adalah jumlah total pasangan (i, j) dengan X[i] == Y[j], reduksi Hunt-Szymanski membangun barisan indeks P dengan mengganti tiap X[i] oleh daftar posisi j di Y yang terurut menurun, lalu mencari LIS(P).</p>
<h4>Rumus &amp; prosedur</h4><p>1) Untuk tiap simbol c, buat list pos[c] berisi indeks j di Y (urut menurun). 2) Bangun larik P = gabungan pos[X[i]] untuk i = 1..m. 3) Panjang LCS(X, Y) = panjang strict LIS(P) dalam O((m + |P|) log n).</p>
<h4>Contoh &amp; latihan</h4><p>Misal X = 'ABCA' dan Y = 'BABC': pos['A']=[1], pos['B']=[2, 0], pos['C']=[3]. Substitusi X: 'A'→[1], 'B'→[2,0], 'C'→[3], 'A'→[1] hingga P = [1, 2, 0, 3, 1]. Jalankan strict LIS O(n log n) pada P: tails = [1] → [1,2] → [0,2] → [0,2,3] → [0,1,3]. Panjang LIS = 3, sesuai LCS('ABCA', 'BABC') = 'ABC' atau 'BCA' sepanjang 3! Bila pos['B'] ditulis menaik [0, 2], maka P=[1,0,2,3,1] masih aman atau pada X='BB', Y='B' jika ada duplikat salah terpakai ganda: pada X='AA', Y='AB', pos['A']=[0] → P=[0,0] → strict LIS = 1 (tepat!). Pada X='AA', Y='AA', pos['A']=[1,0] → P=[1,0,1,0] → strict LIS = 2 (tepat!). Latihan: Terapkan pada dua permutasi ukuran 5.</p>
<h4>Batas Cakupan</h4><p>Efektif jika M ≪ m·n (misal permutasi di mana M = n); jika X = 'aaa...a' dan Y = 'aaa...a', M = mn hingga jatuh kembali ke O(mn log n).</p>
<h4>Keterkaitan</h4><p>Menghubungkan kembali LCS 9.A dengan LIS O(n log n) dari Bab 5.B, sebelum menutup Bab 9 lewat variasi palindromik di 9.E. Sumber: Hunt & Szymanski (1977) Commun. ACM 20(5); Gusfield, Algorithms on Strings (1997) §12.5.</p>
<h4>Kesalahan umum</h4><p>Mengurutkan daftar indeks kemunculan di Y secara menaik atau memakai non-strict LIS hingga satu karakter di Y dicocokkan berulang kali oleh X.</p>
</details>
<details>
<summary><h3>E. Longest Palindromic Subsequence (LPS) sebagai LCS(S, reverse(S))</h3></summary>
<p><strong>Catatan:</strong> Menemukan sub-barisan palindrom terpanjang dalam string S baik melalui reduksi ke LCS maupun Interval DP langsung.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu memodelkan LPS sebagai LCS(S, rev(S)) sekaligus merumuskan DP rentang dp[i][j] dalam waktu O(n²).</p>
<h4>Poin bahasan</h4><ul><li>Kesetaraan palindrom dengan kecocokan antara string S dan pembalikannya reverse(S).</li><li>Formulasi Interval DP langsung: jika S[i]==S[j] maka 2 + dp[i+1][j-1]; else max(dp[i+1][j], dp[i][j-1]).</li><li>Minimum Insertions to Make String Palindrome = n - LPS(S).</li></ul>
<h4>Definisi &amp; notasi</h4><p>Longest Palindromic Subsequence (LPS) dari string S[0..n-1] adalah sub-barisan terpanjang dari S yang dibaca sama dari kiri ke kanan maupun dari kanan ke kiri.</p>
<h4>Rumus &amp; prosedur</h4><p>Reduksi: LPS(S) = LCS(S, reverse(S)). Langsung: dp[i][i] = 1; untuk panjang len = 2..n: jika S[i]==S[j] maka dp[i][j] = 2 + (dp[i+1][j-1] jika len&gt;2 else 0); else dp[i][j] = max(dp[i+1][j], dp[i][j-1]).</p>
<h4>Contoh &amp; latihan</h4><p>Pada S = 'BBABCBCAB' (n = 9): reverse(S) = 'BACBCBABB'. LCS keduanya menghasilkan 'BABCBAB' sepanjang 7. Dengan Interval DP pada S = 'agbdba' (n = 6): dp[0][5]: S[0]=='a' == S[5]=='a' → 2 + dp[1][4]; S[1]=='g' ≠ S[4]=='b' → max(dp[2][4], dp[1][3]) = max(3 ('bdb'), 1) = 3; hingga LPS('agbdba') = 2 + 3 = 5 ('abdba'). Minimum sisipan agar menjadi palindrom = 6 - 5 = 1. Latihan: Hitung tabel LPS untuk S = 'character' dan buktikan panjangnya adalah 5 ('carac').</p>
<h4>Batas Cakupan</h4><p>Membatasi bahasan pada sub-barisan (tidak harus bersebelahan); Longest Palindromic Substring memakai ekspansi pusat atau algoritma Manacher O(n).</p>
<h4>Keterkaitan</h4><p>Menutup Bab 9 dengan jembatan antara LCS dan DP atas interval, sebelum masuk ke Edit Distance dan Alignment di Bab 10. Sumber: Cormen dkk., Intro. Algorithms Ed. 4 (2022) §14.4; Erickson, Algorithms (2019) Bab 3.</p>
<h4>Kesalahan umum</h4><p>Mencampuradukkan Longest Palindromic Subsequence (sub-barisan) dengan Longest Palindromic Substring hingga menghentikan pencocokan saat karakter berbeda.</p>
</details>
</details>
<details>
<summary><h2>Bab 10: Edit Distance (Levenshtein), Sequence Alignment, dan Bioinformatika</h2></summary>
<p><strong>Catatan:</strong> Mempelajari jarak edit Levenshtein, Global Alignment Needleman-Wunsch, Local Alignment Smith-Waterman & affine gap, algoritma Hirschberg O(m+n), dan struktur RNA.</p>
<details>
<summary><h3>A. Edit Distance (Insert, Delete, Replace) dan Jarak Levenshtein</h3></summary>
<p><strong>Catatan:</strong> Menghitung jumlah operasi sunting minimum (sisip, hapus, ganti) untuk mengubah string A menjadi string B.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu mengisi matriks jarak Levenshtein O(mn) beserta kondisi batas pengubahan dari/ke string kosong.</p>
<h4>Poin bahasan</h4><ul><li>Basis: dp[i][0] = i (hapus i karakter) dan dp[0][j] = j (sisip j karakter).</li><li>Transisi: jika A[i]==B[j] maka dp[i-1][j-1]; jika berbeda, 1 + min(dp[i-1][j] (hapus), dp[i][j-1] (sisip), dp[i-1][j-1] (ganti)).</li><li>Aplikasi nyata pada koreksi ejaan (spell checker) dan difusi perubahan teks.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Jarak Levenshtein d_L(A, B) adalah banyaknya operasi penyisipan, penghapusan, dan penggantian satu karakter paling sedikit untuk mentransformasi string A[1..m] menjadi B[1..n].</p>
<h4>Rumus &amp; prosedur</h4><p>dp[i][0] = i; dp[0][j] = j. Untuk i=1..m, j=1..n: biaya = (0 jika A[i]==B[j] else 1); dp[i][j] = min(dp[i-1][j] + 1, dp[i][j-1] + 1, dp[i-1][j-1] + biaya).</p>
<h4>Contoh &amp; latihan</h4><p>Mengubah A = 'HORSE' (m=5) menjadi B = 'ROS' (n=3): Baris 0: [0,1,2,3]. i=1 ('H'): [1,1,2,3]. i=2 ('O'): [2,2,1,2]. i=3 ('R'): [3,2,2,2]. i=4 ('S'): [4,3,3,2]. i=5 ('E'): [5,4,4,3]. Jarak edit minimum dp[5][3] = 3 (ganti 'H'→'R', hapus 'R', hapus 'E': HORSE → RORSE → ROSE → ROS). Latihan: Hitung Edit Distance antara 'INTENTION' dan 'EXECUTION' serta verifikasi hasilnya bernilai 5.</p>
<h4>Batas Cakupan</h4><p>Membatasi biaya tiap operasi sama dengan 1; pembobotan huruf umum dan skor penalti gap dibahas pada 10.B.</p>
<h4>Keterkaitan</h4><p>Memperluas kesamaan dua string LCS Bab 9 dengan operasi substitusi dan penyisipan/penghapusan berbobot, lalu diangkat ke bioinformatika di 10.B. Sumber: Dasgupta, Papadimitriou, & Vazirani, Algorithms (2008) §6.3; Levenshtein (1966) Soviet Physics Doklady 10(8).</p>
<h4>Kesalahan umum</h4><p>Menginisialisasi dp[i][0] = 0 dan dp[0][j] = 0 seperti pada LCS padahal mengubah string sepanjang i ke kosong membutuhkan i penghapusan.</p>
</details>
<details>
<summary><h3>B. Sequence Alignment Global (Needleman-Wunsch) dengan Penalti Gap Linear</h3></summary>
<p><strong>Catatan:</strong> Menyelaraskan seluruh panjang dua sekuens DNA/protein dengan penalti ketidakcocokan α(x, y) dan penalti gap δ.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu memodelkan Global Sequence Alignment baik dalam bentuk minimisasi penalti maupun maksimisasi skor kemiripan.</p>
<h4>Poin bahasan</h4><ul><li>Penalti gap δ untuk penyelarasan karakter terhadap simbol kosong '-' dan matriks substitusi α(a, b).</li><li>Rekurensi minimisasi biaya: OPT(i, j) = min(α(x_i, y_j) + OPT(i-1, j-1), δ + OPT(i-1, j), δ + OPT(i, j-1)).</li><li>Kesesuaian formal: Edit Distance adalah kasus khusus Needleman-Wunsch dengan α(a, b)=1 (a≠b) dan δ=1.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Needleman-Wunsch menyusun penyelarasan menyeluruh (global alignment) dua sekuens X[1..m] dan Y[1..n] dengan menyisipkan gap '-' agar kedua sekuens sama panjang tanpa dua gap saling berhadapan, meminimumkan total penalti (atau memaksimumkan skor).</p>
<h4>Rumus &amp; prosedur</h4><p>Basis: M[i][0] = i·δ, M[0][j] = j·δ. Transisi (minimisasi): M[i][j] = min(α(X[i], Y[j]) + M[i-1][j-1], δ + M[i-1][j], δ + M[i][j-1]).</p>
<h4>Contoh &amp; latihan</h4><p>Dengan X = 'AGT', Y = 'ACG', penalti gap δ = 2, mismatch α = 3 (match = 0): Basis baris 0: [0, 2, 4, 6]; kolom 0: [0, 2, 4, 6]. Baris 1 ('A'): (1,1) A=A → 0; (1,2) min(3+2, 2+2, 0+2) = 2; (1,3) min(3+4, 2+4, 2+2) = 4. Baris 2 ('G'): (2,1)=2; (2,2)=min(0+3, 2+2, 2+2)=3; (2,3)=min(2+0, 4+2, 3+2)=2 (G=G). Baris 3 ('T'): (3,1)=4; (3,2)=min(2+3, 3+2, 4+2)=5; (3,3)=min(3+3, 2+2, 5+2)=4 (penyelarasan: A-GT dan ACG- memiliki 2 gap δ=2 dan 2 match = 4). Latihan: Ulangi jika penalti mismatch α = 1 dan gap δ = 2.</p>
<h4>Batas Cakupan</h4><p>Membatasi penalti gap bersifat linear (k·δ untuk gap sepanjang k); penalti gap affine (gap opening + gap extension) dibahas di 10.C.</p>
<h4>Keterkaitan</h4><p>Menggeneralisasi Edit Distance 10.A dengan matriks skor biologis dan penalti gap, sebelum beralih ke penyejajaran lokal Smith-Waterman di 10.C. Sumber: Kleinberg & Tardos, Algorithm Design (2005) §6.6; Needleman & Wunsch (1970) J. Mol. Biol. 48(3).</p>
<h4>Kesalahan umum</h4><p>Memakai formula LCS tanpa menginisialisasi tepi matriks dengan kelipatan i·δ dan j·δ.</p>
</details>
<details>
<summary><h3>C. Local Alignment (Smith-Waterman) dan Affine Gap Penalty (Gotoh 3-State)</h3></summary>
<p><strong>Catatan:</strong> Menemukan sub-segmen lokal paling mirip antar-sekuens serta memodelkan biaya buka gap (g_open) lebih mahal dari perpanjangan gap (g_ext).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu membedakan Smith-Waterman (clamp di 0) dari Needleman-Wunsch dan menulis transisi 3-tabel Gotoh.</p>
<h4>Poin bahasan</h4><ul><li>Smith-Waterman: skor match positif (+s), mismatch (-μ), gap (-δ), dengan tambahan pilihan 0 pada max(0, ...).</li><li>Rekonstruksi dimulai dari nilai maksimum global di seluruh tabel hingga menyentuh nilai 0.</li><li>Gotoh 3-State DP (M, I_x, I_y) untuk Affine Gap w(k) = g_open + k·g_ext dalam waktu tetap O(mn).</li></ul>
<h4>Definisi &amp; notasi</h4><p>Smith-Waterman mencari pasangan sub-string kontinu X[i'..i] dan Y[j'..j] dengan skor kemiripan maksimum; Affine Gap membedakan biaya membuka gap baru dari memperpanjang gap yang sedang aktif.</p>
<h4>Rumus &amp; prosedur</h4><p>Smith-Waterman: H[i][j] = max(0, H[i-1][j-1] + s(X[i], Y[j]), H[i-1][j] - δ, H[i][j-1] - δ). Gotoh: I_x[i][j] = max(M[i-1][j] - g_open - g_ext, I_x[i-1][j] - g_ext); M[i][j] = s(X[i],Y[j]) + max(M[i-1][j-1], I_x[i-1][j-1], I_y[i-1][j-1]).</p>
<h4>Contoh &amp; latihan</h4><p>Pada Smith-Waterman dengan match=+3, mismatch=-3, gap=-2 untuk X='GGTTGACTA' dan Y='TGTTACGG': skor tertinggi muncul pada segmen 'GTT-AC' vs 'GTTGAC', mencapai H_max = 13 di posisi akhir subsegmen yang cocok tanpa terhambat oleh ketidaksamaan di awal atau ujung string. Dengan Gotoh (g_open=5, g_ext=1), satu gap berpanjang 4 hanya berbiaya 5 + 4·1 = 9 (bukan 4 gap terpisah seharga 4·6 = 24), hingga sekuens biologis memilih satu delesi panjang daripada beberapa celah terpencar. Latihan: Tunjukkan tabel 4×4 Smith-Waterman untuk 'ACGT' vs 'TGCA' dengan match=+2, mismatch=-1, gap=-2.</p>
<h4>Batas Cakupan</h4><p>Membatasi bahasan pada algoritma eksak O(mn); heuristik cepat sekuens genom skala besar seperti BLAST berada di luar cakupan.</p>
<h4>Keterkaitan</h4><p>Menyempurnakan Global Alignment 10.B agar relevan untuk fragmen biologis lokal dan gap berangkai, lalu menyelesaikan masalah memori O(mn) pada 10.D. Sumber: Smith & Waterman (1981) J. Mol. Biol. 147(1); Gotoh (1982) J. Mol. Biol. 162(3); Gusfield (1997) Bab 11.</p>
<h4>Kesalahan umum</h4><p>Lupa menambahkan batas bawah 0 pada Smith-Waterman atau lupa melacak lokasi sel maksimum global sebagai titik awal penelusuran balik.</p>
</details>
<details>
<summary><h3>D. Algoritma Hirschberg: Rekonstruksi Alignment dalam Ruang Linear O(m + n)</h3></summary>
<p><strong>Catatan:</strong> Memadukan Dynamic Programming hemat-memori dengan Divide and Conquer untuk merekonstruksi solusi alignment penuh dalam ruang O(m + n).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menjelaskan cara mencari titik potong tengah q* di kolom n/2 lalu membelah masalah secara rekursif dalam waktu tetap O(mn).</p>
<h4>Poin bahasan</h4><ul><li>Mengapa DP dua-baris biasa hanya memberi nilai akhir tapi gagal merekonstruksi jalur di ruang O(m+n).</li><li>Evaluasi separuh depan (prefiks m×⌊n/2⌋ maju) dan separuh belakang (sufiks m×⌈n/2⌉ mundur) dengan 2 baris.</li><li>Pemilihan baris potong q* = argmin_q (pref[q] + suf[q]), lalu rekursi pada (X[1..q*], Y[1..n/2]) dan (X[q*+1..m], Y[n/2+1..n]).</li></ul>
<h4>Definisi &amp; notasi</h4><p>Algoritma Hirschberg menggabungkan evaluasi DP ruang-linear dua arah pada titik tengah Y[⌊n/2⌋] dengan rekursi Divide and Conquer untuk merekonstruksi optimal alignment dalam ruang O(m + n) dan waktu O(mn).</p>
<h4>Rumus &amp; prosedur</h4><p>1) Jika m ≤ 1 atau n ≤ 1 selesaikan dengan tabel DP standar. 2) Hitung Space-Efficient Alignment(X, Y[1..n/2]) maju → L_kiri[0..m], dan Space-Efficient(rev(X), rev(Y[n/2+1..n])) → L_kanan[0..m]. 3) Pilih q* = argmin_{0≤q≤m} (L_kiri[q] + L_kanan[m - q]). 4) Rekursi pada kedua submasalah; total waktu = ∑ mn/2^k = 2mn ∈ O(mn).</p>
<h4>Contoh &amp; latihan</h4><p>Misal m = 100.000, n = 100.000: tabel 2D butuh 10¹⁰ sel (~40 GB RAM, mustahil!). Dengan Hirschberg: pembelahan pertama mengevaluasi dua larik berpanjang 100.001 (~800 KB) untuk menemukan q*, lalu membelah luas pekerjaan menjadi dua kotak berukuran total setengahnya (1/2 + 1/4 + 1/8 + ... = 1× pekerjaan awal), hingga seluruh alignment terekam di ruang &lt; 1 MB! Latihan: Buktikan deret geometri luas kotak kerja Hirschberg bahwa total kerja tidak melebihi 2·m·n operasi.</p>
<h4>Batas Cakupan</h4><p>Membatasi bahasan pada penalti gap linear; perluasan Hirschberg untuk Affine Gap membutuhkan penyambungan 3-state pada titik tengah.</p>
<h4>Keterkaitan</h4><p>Menyelesaikan kebuntuan rekonstruksi pada ruang O(min(m,n)) 9.B & 10.B dengan mengawinkan DP dan Divide and Conquer (Buku 07), sebelum beralih ke struktur RNA di 10.E. Sumber: Kleinberg & Tardos, Algorithm Design (2005) §6.7; Hirschberg (1975) Commun. ACM 18(6).</p>
<h4>Kesalahan umum</h4><p>Mengira pemanggilan rekursif berulang meningkatkan kompleksitas waktu menjadi O(mn log n) padahal ukuran dua submasalah selalu mengecil secara geometris hingga tetap O(mn).</p>
</details>
<details>
<summary><h3>E. Prediksi Struktur Sekunder RNA (Nussinov DP atas Interval)</h3></summary>
<p><strong>Catatan:</strong> Memprediksi jumlah pasangan basa (A-U, C-G) maksimum pada molekul RNA beruntai tunggal tanpa ikatan menyilang (pseudoknot).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu memodelkan pelipatan RNA sebagai DP atas interval [i, j] yang menjadi jembatan menuju Interval DP di Bab 12.</p>
<h4>Poin bahasan</h4><ul><li>Aturan Watson-Crick (A-U, C-G) dan syarat jarak belokan tajam: j - i &gt; 4.</li><li>Kondisi non-crossing (tanpa persilangan): jika (i, t) berpasangan dan (t', j) berpasangan, tidak boleh i &lt; t' &lt; t &lt; j.</li><li>Transisi interval: OPT(i, j) = max(OPT(i, j-1), max_{t ∈ [i, j-5], cocok(t, j)} (1 + OPT(i, t-1) + OPT(t+1, j-1))).</li></ul>
<h4>Definisi &amp; notasi</h4><p>Masalah Pelipatan Struktur Sekunder RNA (Nussinov) mencari himpunan pasangan indeks S = {(i, j)} maksimum pada untai B[1..n] yang memenuhi pasangan basa komplementer, j - i ≥ 5, dan tanpa dua pasangan bersilangan.</p>
<h4>Rumus &amp; prosedur</h4><p>Basis: OPT(i, j) = 0 jika i ≥ j - 4. Untuk panjang interval len = 5..n-1 dan i = 1..n-len (j = i + len): OPT(i, j) = max(OPT(i, j-1), max_{i ≤ t &lt; j-4, pair(B[t], B[j])} (1 + OPT(i, t-1) + OPT(t+1, j-1))).</p>
<h4>Contoh &amp; latihan</h4><p>Pada untai B = 'AUGCUA' dengan syarat minimal jarak j - i &gt; 1 (disederhanakan untuk latihan kecil): untuk i=1 ('A'), j=6 ('A') bukan pasangan; t=2 ('U') berpasangan dengan j=6 ('A') memberi 1 + OPT(1,1) + OPT(3,5). Di dalam [3,5] ('GCU'): tidak ada pasangan valid berjarak &gt; 1 karena C-U, G-U tidak cocok dan G-C berjarak 1; sehingga OPT(1,6) = 1 (atau cek U-A lain). Kompleksitas penuh pengisian setengah matriks atas adalah O(n³). Latihan: Hitung banyaknya pasangan basa maksimum pada 'GGGGAAACCCC' dengan batas belokan tajam j - i ≥ 4.</p>
<h4>Batas Cakupan</h4><p>Membatasi bahasan pada struktur bebas pseudoknot (planar); prediksi struktur dengan pseudoknot umum bersifat NP-hard.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 10 dengan memindahkan DP dua-string menjadi DP atas satu interval [i, j], yang membuka String DP di Bab 11 dan Interval DP penuh di Bab 12. Sumber: Kleinberg & Tardos, Algorithm Design (2005) §6.5; Nussinov dkk. (1978) SIAM J. Appl. Math. 35(1).</p>
<h4>Kesalahan umum</h4><p>Lupa menerapkan syarat jarak minimum belokan j - i ≥ 5 hingga basa yang bersebelahan langsung dipasangkan secara tidak realistis.</p>
</details>
</details>
<details>
<summary><h2>Bab 11: String Matching DP, Palindrom, dan Regular Expression</h2></summary>
<p><strong>Catatan:</strong> Mempelajari DP pada segmentasi kata, partisi palindrom, pencocokan wildcard dan regex, serta jumlah sub-barisan unik.</p>
<details>
<summary><h3>A. Palindrome Partitioning dan Prekomputasi Tabel Palindrom O(n²)</h3></summary>
<p><strong>Catatan:</strong> Memotong string S menjadi jumlah potongan palindrom minimum menggunakan pra-komputasi isPal[i][j] berbiaya O(n²).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu memisahkan pra-komputasi tabel palindrom 2D dari DP 1D pemotongan minimum agar total waktu tetap O(n²) bukan O(n³).</p>
<h4>Poin bahasan</h4><ul><li>Prekomputasi isPal[i][j] = (S[i] == S[j]) && (j - i ≤ 2 || isPal[i+1][j-1]) dalam O(n²).</li><li>DP 1D pemotongan minimum: cuts[i] = min_{0 ≤ j ≤ i, isPal[j][i]} (j == 0 ? 0 : cuts[j-1] + 1).</li><li>Mengapa mengecek palindrom secara on-the-fly di dalam loop akan menurunkan kompleksitas ke O(n³).</li></ul>
<h4>Definisi &amp; notasi</h4><p>Palindrome Partitioning II mencari jumlah pemotongan minimum pada string S[0..n-1] sehingga setiap sub-string hasil potongan merupakan palindrom.</p>
<h4>Rumus &amp; prosedur</h4><p>1) Isi tabel boolean isPal[0..n-1][0..n-1] dengan i mundur dan j maju. 2) Untuk i = 0..n-1: jika isPal[0][i] maka cuts[i] = 0; else cuts[i] = min_{1 ≤ j ≤ i, isPal[j][i]} (cuts[j-1] + 1).</p>
<h4>Contoh &amp; latihan</h4><p>Pada S = 'aabbc' (n = 5): tabel isPal menandai isPal[0][1]=True ('aa'), isPal[2][3]=True ('bb'), isPal[4][4]=True ('c'), dan semua diagonal i==j True. Pengisian cuts: cuts[0]=0 ('a'); cuts[1]=0 ('aa' adalah palindrom); cuts[2]=cuts[1]+1=1 ('aa|b'); cuts[3]=cuts[1]+1=1 ('aa|bb'); cuts[4]=cuts[3]+1=2 ('aa|bb|c'). Minimum pemotongan = 2. Latihan: Hitung cuts[] untuk S = 'abcbm' dan pastikan hasilnya 2 ('a|bcb|m').</p>
<h4>Batas Cakupan</h4><p>Fokus pada jumlah pemotongan minimum O(n²); pencetakan seluruh partisi palindrom yang mungkin dibahas pada Backtracking di Buku 10.</p>
<h4>Keterkaitan</h4><p>Mengadaptasi pencocokan palindrom 9.E menjadi segmentasi string linear yang tabel pra-komputasinya juga dipakai pada Word Break di 11.B. Sumber: Skiena, Algorithm Design Manual Ed. 3 (2020) §10.2; Erickson, Algorithms (2019) Bab 3.</p>
<h4>Kesalahan umum</h4><p>Melakukan pemeriksaan palindrom berulang kali dengan fungsi dua-pointer O(n) di dalam loop ganda DP hingga waktu membengkak ke O(n³).</p>
</details>
<details>
<summary><h3>B. Word Break dan Segmentasi Kamus dengan DP</h3></summary>
<p><strong>Catatan:</strong> Memeriksa apakah string S dapat dipecah menjadi urutan kata-kata yang seluruhnya terdapat dalam kamus D.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu memodelkan dp[i] boolean untuk kelayakan segmentasi prefiks S[0..i-1] serta mengoptimalkan panjang potongan ke panjang kata terpanjang di kamus.</p>
<h4>Poin bahasan</h4><ul><li>Basis dp[0] = true (string kosong valid).</li><li>Transisi dp[i] = ⋁_{0 ≤ j &lt; i} (dp[j] && S[j..i-1] ∈ D).</li><li>Optimasi batas j: hanya periksa i - maxLen ≤ j &lt; i, atau gunakan Trie pada kamus.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Diberikan string S[0..n-1] dan kamus kata D, Word Break menentukan apakah terdapat partisi indeks 0 = i₀ &lt; i₁ &lt; ... &lt; i_k = n sehingga setiap sub-string S[i_{t-1}..i_t-1] ∈ D.</p>
<h4>Rumus &amp; prosedur</h4><p>dp[0] = true, dp[1..n] = false. Untuk i = 1..n: untuk j = max(0, i - L_max) .. i-1: jika dp[j] dan S[j..i-1] ∈ D maka dp[i] = true dan break.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk S = 'catsandog' (n=9) dan kamus D = {'cats', 'dog', 'sand', 'and', 'cat'}: dp[0]=T; dp[3]=T ('cat'); dp[4]=T ('cats'); dp[7]: j=3 → 'sand' ∈ D (T) dan j=4 → 'and' ∈ D (T) hingga dp[7]=T; dp[8]=F; dp[9]: j=6 ('dog' tapi dp[6]=F!) hingga dp[9]=F! Jadi 'catsandog' TIDAK bisa disegmentasi penuh. Jika huruf 'o' dihapus menjadi 'catsanddog', dp[7]=T dan S[7..9]='dog' → dp[10]=T. Latihan: Jika kamus berisi 1000 kata berpanjang maksimal 20, mengapa kompleksitas menjadi O(n · 20²) dengan hash set?</p>
<h4>Batas Cakupan</h4><p>Fokus pada kelayakan segmentasi boolean dan jumlah cara segmentasi; pencetakan semua kalimat hasil pecahan (Word Break II) memakai DP + Backtracking di Buku 10.</p>
<h4>Keterkaitan</h4><p>Menggunakan pola pemotongan prefiks 11.A dengan pengecekan keanggotaan kamus alih-alih palindrom, lalu beralih ke pencocokan pola wildcard di 11.C. Sumber: Erickson, Algorithms (2019) Bab 3; Skiena, Algorithm Design Manual Ed. 3 (2020) §10.2.</p>
<h4>Kesalahan umum</h4><p>Memakai pendekatan Greedy mencocokkan kata terpendek atau terpanjang di kamus (misal memilih 'cat' pada 'catsand' lalu gagal pada 'sand' vs memilih 'cats' lalu gagal jika kata 'and' tidak ada).</p>
</details>
<details>
<summary><h3>C. Wildcard Matching ('?' dan '*') via DP 2D dan Reduksi Ruang</h3></summary>
<p><strong>Catatan:</strong> Memeriksa kecocokan seluruh string S terhadap pola P yang mengandung simbol bebas satu-karakter '?' dan sembarang-panjang '*'.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menuliskan basis baris kosong pada pola '*' beruntun dan transisi dua cabang untuk '*' (cocokkan 0 karakter vs ≥ 1 karakter).</p>
<h4>Poin bahasan</h4><ul><li>Basis S kosong vs P: dp[0][j] = dp[0][j-1] jika P[j-1] == '*', selain itu false.</li><li>Jika P[j-1] == '?' atau P[j-1] == S[i-1]: dp[i][j] = dp[i-1][j-1].</li><li>Jika P[j-1] == '*': dp[i][j] = dp[i][j-1] (bintang = kosong) || dp[i-1][j] (bintang = makan 1+ karakter).</li></ul>
<h4>Definisi &amp; notasi</h4><p>Pada Wildcard Matching, '?' cocok dengan tepat satu karakter sembarang, sedangkan '*' cocok dengan barisan karakter sepanjang ≥ 0 secara independen.</p>
<h4>Rumus &amp; prosedur</h4><p>dp[0][0] = true; untuk j=1..n: jika P[j-1]=='*' maka dp[0][j] = dp[0][j-1]. Untuk i=1..m, j=1..n: jika P[j-1]=='*' → dp[i][j] = dp[i][j-1] || dp[i-1][j]; else if P[j-1]=='?' || S[i-1]==P[j-1] → dp[i][j] = dp[i-1][j-1].</p>
<h4>Contoh &amp; latihan</h4><p>Pada S = 'adceb' (m=5) dan P = '*a*b' (n=4): Baris 0 (S kosong): dp[0] = [T, T ('*'), F, F, F]. i=1 ('a'): '*' di j=1 → T, 'a' di j=2 → T, '*' di j=3 → T, 'b' di j=4 → F. Hingga i=5 ('b'): dp[5][3]=T (dari '*' memakan 'dce'), dan di j=4 ('b'=='b') membaca dp[4][3]=T → dp[5][4] = True! Latihan: Isi tabel DP untuk S = 'cb' dan P = '?a' lalu verifikasi hasilnya False.</p>
<h4>Batas Cakupan</h4><p>Membatasi bahasan pada DP 2D O(mn) dan kompresi ruang O(n); algoritma Greedy dua-pointer khusus wildcard tanpa DP tidak digeneralisasi ke regex.</p>
<h4>Keterkaitan</h4><p>Memperluas pencocokan kata statis 11.B ke pola berkarakter wildcard, sebelum menangani operator Kleene star '.' dan '*' yang berpasangan dengan karakter sebelumnya di 11.D. Sumber: Gusfield, Algorithms on Strings (1997) Bab 11; Skiena, Algorithm Design Manual Ed. 3 (2020) §10.2.</p>
<h4>Kesalahan umum</h4><p>Lupa menginisialisasi dp[0][j] pada pola awal '***' atau menganggap '*' seperti regex '.*' yang bergantung pada karakter sebelumnya.</p>
</details>
<details>
<summary><h3>D. Regular Expression Matching ('.' dan '*') dan Transisi State</h3></summary>
<p><strong>Catatan:</strong> Memodelkan pencocokan pola ekspresi reguler sederhana di mana '*' berarti mengulang elemen tepat sebelumnya sebanyak ≥ 0 kali.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu membedakan semantik '*' pada Regex dari Wildcard dan menangani pengulangan nol kali (menghapus pasangan x*) lewat dp[i][j-2].</p>
<h4>Poin bahasan</h4><ul><li>Basis untuk pola 'a*b*c*': dp[0][j] = dp[0][j-2] jika P[j-1] == '*'.</li><li>Transisi jika P[j-1] == '*': cabang nol kemunculan (dp[i][j-2]) vs cabang ≥ 1 kemunculan (cocok(S[i-1], P[j-2]) && dp[i-1][j]).</li><li>Ekuivalensi tabel DP ini dengan simulasi NFA (Non-deterministic Finite Automaton).</li></ul>
<h4>Definisi &amp; notasi</h4><p>Pada Regular Expression Matching, '.' cocok dengan satu karakter sembarang, dan kombinasi 'x*' cocok dengan 0 atau lebih pengulangan karakter x (di mana x bisa berupa huruf atau '.').</p>
<h4>Rumus &amp; prosedur</h4><p>dp[0][0] = true; untuk j=2..n: jika P[j-1]=='*' maka dp[0][j] = dp[0][j-2]. Untuk i=1..m, j=1..n: jika P[j-1] ≠ '*' → dp[i][j] = match(S[i-1], P[j-1]) && dp[i-1][j-1]; jika P[j-1] == '*' → dp[i][j] = dp[i][j-2] || (match(S[i-1], P[j-2]) && dp[i-1][j]).</p>
<h4>Contoh &amp; latihan</h4><p>Pada S = 'aab' (m=3) dan P = 'c*a*b' (n=5): Baris 0: dp[0][2] ('c*') = dp[0][0] = T; dp[0][4] ('c*a*') = dp[0][2] = T. Saat i=1 ('a'): j=2 ('c*') = F (karena 'a'≠'c'); j=4 ('a*'): nol kali = dp[1][2](F), satu+ kali = match('a','a') && dp[0][4](T) → T! Saat i=2 ('a'): dp[2][4] = T. Saat i=3 ('b'): j=5 ('b'=='b') membaca dp[2][4]=T → dp[3][5] = True! Latihan: Telusuri mengapa S = 'ab' cocok dengan P = '.*' melalui cabang dp[i-1][j].</p>
<h4>Batas Cakupan</h4><p>Membatasi operator pada '.' dan '*'; fitur regex modern (backreference, lookahead) di luar model bahasa reguler dan di luar cakupan DP O(mn).</p>
<h4>Keterkaitan</h4><p>Menjelaskan perbedaan krusial operator '*' setelah 11.C, lalu menutup Bab 11 lewat DP pencacahan sub-barisan string pada 11.E. Sumber: Sipser, Introduction to the Theory of Computation Ed. 3 (2012) §1.2; Erickson, Algorithms (2019) Bab 3.</p>
<h4>Kesalahan umum</h4><p>Memakai dp[i][j-1] alih-alih dp[i][j-2] saat membuang pasangan 'x*' untuk 0 kemunculan, hingga karakter 'x' tetap ikut diperiksa.</p>
</details>
<details>
<summary><h3>E. Distinct Subsequences dan Interleaving String</h3></summary>
<p><strong>Catatan:</strong> Menghitung banyaknya sub-barisan S yang membentuk T dan menguji apakah string C adalah selang-seling terurut dari A dan B.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu membedakan pencacahan sub-barisan (Distinct Subsequences) dan pelacakan dua prefiks independen (Interleaving String).</p>
<h4>Poin bahasan</h4><ul><li>Distinct Subsequences: jika S[i-1]==T[j-1], tambahkan dp[i-1][j-1] (pakai S[i-1]) + dp[i-1][j] (abaikan S[i-1]).</li><li>Basis Distinct Subsequences: dp[i][0] = 1 (tepat 1 cara membentuk string kosong), dp[0][j&gt;0] = 0.</li><li>Interleaving String: dp[i][j] = (dp[i-1][j] && A[i-1]==C[i+j-1]) || (dp[i][j-1] && B[j-1]==C[i+j-1]).</li></ul>
<h4>Definisi &amp; notasi</h4><p>Distinct Subsequences menghitung jumlah tupel indeks i₁ &lt; ... &lt; i_n dengan S[i_k] = T[k]; Interleaving String menguji apakah C[0..m+n-1] dapat dipartisi menjadi dua sub-barisan saling lepas yang masing-masing identik dengan A dan B.</p>
<h4>Rumus &amp; prosedur</h4><p>Distinct: dp[i][j] = dp[i-1][j] + (dp[i-1][j-1] jika S[i-1]==T[j-1]). Interleaving (syarat |A|+|B|==|C|): dp[i][j] = (i&gt;0 && dp[i-1][j] && A[i-1]==C[i+j-1]) || (j&gt;0 && dp[i][j-1] && B[j-1]==C[i+j-1]).</p>
<h4>Contoh &amp; latihan</h4><p>Pada Distinct Subsequences S = 'rabbbit', T = 'rabbit': perbedaan hanya pada tiga huruf 'b' di S vs dua huruf 'b' di T. Memilih 2 dari 3 huruf 'b' menghasilkan C(3, 2) = 3 cara hingga dp[7][6] = 3. Pada Interleaving String A='aabcc', B='dbbca', C='aadbbcbcac': dp[5][5] = True karena 'aa'(A) + 'dbbc'(B) + 'bc'(A) + 'a'(B) + 'c'(A) membentuk C! Latihan: Hitung banyaknya sub-barisan unik untuk S = 'babgbag' dan T = 'bag' (jawaban = 5).</p>
<h4>Batas Cakupan</h4><p>Membatasi bahasan pada perbandingan dua string tanpa batas panjang memori eksternal; jika jumlah cara sangat besar, gunakan tipe bilangan bulat 64-bit atau modulo.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 11 dengan menyatukan pencacahan dan penggabungan dua string, sebelum masuk ke DP rentang Interval [i, j] di Bab 12. Sumber: Gusfield, Algorithms on Strings (1997) Bab 11; Laaksonen, Competitive Programmer's Handbook (2018) Bab 7.</p>
<h4>Kesalahan umum</h4><p>Lupa memeriksa syarat awal |A| + |B| == |C| pada Interleaving String hingga mengembalikan nilai salah saat panjang tidak cocok.</p>
</details>
</details>
<details>
<summary><h2>Bab 12: Interval Dynamic Programming (DP atas Rentang [i, j])</h2></summary>
<p><strong>Catatan:</strong> Menguasai pola pemecahan rentang [i, j] di titik k: Matrix-Chain Multiplication, Burst Balloons, Optimal BST, Triangulasi Poligon, dan Minimax Stone Game.</p>
<details>
<summary><h3>A. Matrix-Chain Multiplication: Urutan Perkalian Optimal O(n³)</h3></summary>
<p><strong>Catatan:</strong> Menentukan posisi tanda kurung pada rantai perkalian n matriks A₁·A₂·...·A_n untuk meminimumkan jumlah perkalian skalar.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu mengisi tabel Interval DP menurut panjang rantai L = 2..n dan merekonstruksi posisi kurung optimal.</p>
<h4>Poin bahasan</h4><ul><li>Biaya mengalikan matriks (p_{i-1}×p_k) dan (p_k×p_j) adalah p_{i-1}·p_k·p_j.</li><li>Urutan evaluasi diagonal (panjang L = j - i + 1 naik dari 2 hingga n).</li><li>Rekurensi m[i][j] = min_{i ≤ k &lt; j} (m[i][k] + m[k+1][j] + p_{i-1}·p_k·p_j) dalam waktu Θ(n³).</li></ul>
<h4>Definisi &amp; notasi</h4><p>Diberikan dimensi matriks p[0..n] di mana A_i berukuran p[i-1] × p[i], Matrix-Chain Multiplication mencari pohon tanda kurung biner penuh yang meminimumkan total perkalian skalar.</p>
<h4>Rumus &amp; prosedur</h4><p>Basis: m[i][i] = 0. Untuk L = 2..n: untuk i = 1..n-L+1 (j = i + L - 1): m[i][j] = min_{i ≤ k &lt; j} (m[i][k] + m[k+1][j] + p[i-1]·p[k]·p[j]), simpan s[i][j] = k*.</p>
<h4>Contoh &amp; latihan</h4><p>Rantai 4 matriks berdimensi p = [10, 30, 5, 60] (n=3 matriks: A₁=10×30, A₂=30×5, A₃=5×60): (A₁A₂)A₃ butuh 10·30·5 + 10·5·60 = 1.500 + 3.000 = 4.500 operasi; sedangkan A₁(A₂A₃) butuh 30·5·60 + 10·30·60 = 9.000 + 18.000 = 27.000 operasi (6× lebih lambat!). Tabel DP mengisi m[1][2]=1500, m[2][3]=9000, lalu m[1][3] = min(4500, 27000) = 4.500 dengan s[1][3] = 2. Latihan: Hitung tabel m[1..4][1..4] untuk p = [5, 10, 3, 12, 5] dan verifikasi m[1][4] = 405.</p>
<h4>Batas Cakupan</h4><p>Fokus pada algoritma DP O(n³); algoritma Hu-Shing O(n log n) khusus triangulasi poligon beraturan berada di luar cakupan.</p>
<h4>Keterkaitan</h4><p>Menyambung pola interval 10.E sebagai prototipe utama Interval DP O(n³), yang teknik pembalikan elemen-terakhirnya diadaptasi di 12.B. Sumber: Cormen dkk., Intro. Algorithms Ed. 4 (2022) §14.2; Dasgupta, Papadimitriou, & Vazirani, Algorithms (2008) §6.5.</p>
<h4>Kesalahan umum</h4><p>Mengiterasi indeks i dan j secara baris-per-baris dari atas ke bawah hingga m[k+1][j] belum terisi saat dibutuhkan.</p>
</details>
<details>
<summary><h3>B. Burst Balloons dan Pemilihan Elemen Terakhir yang Dihapus</h3></summary>
<p><strong>Catatan:</strong> Mengatasi ketergantungan tetangga yang berubah saat penghapusan dengan memodelkan balon mana yang diletuskan paling akhir pada interval (i, j).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu membalik sudut pandang dari 'elemen pertama dihapus' menjadi 'elemen terakhir dihapus' agar submasalah kiri dan kanan saling independen.</p>
<h4>Poin bahasan</h4><ul><li>Mengapa memilih balon pertama yang meletus merusak independensi karena tetangga kiri-kanan berubah.</li><li>Penambahan sentinel bernilai 1 di ujung kiri (indeks 0) dan kanan (indeks n+1).</li><li>State dp[i][j]: koin maksimum dari meletuskan semua balon di interval terbuka (i, j), dengan k ∈ (i, j) meletus paling akhir.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Pada Burst Balloons dengan sentinel nums[0] = nums[n+1] = 1, dp[i][j] adalah koin maksimum dari meletuskan seluruh balon indeks i+1..j-1 saat balon i dan j tetap utuh di tepi.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk panjang len = 2..n+1: untuk i = 0..n+1-len (j = i + len): dp[i][j] = max_{i &lt; k &lt; j} (dp[i][k] + dp[k][j] + nums[i]·nums[k]·nums[j]). Jawaban = dp[0][n+1].</p>
<h4>Contoh &amp; latihan</h4><p>Pada nums = [3, 1, 5, 8], tambah sentinel → [1, 3, 1, 5, 8, 1] (indeks 0..5). Pada subinterval (0, 4) dengan batas 1 dan 8: k=3 (5 terakhir) memberi 30 + 0 + 1·5·8 = 70; k=2 (1 terakhir) memberi 3 + 40 + 1·1·8 = 51; sedangkan optimal k=1 (3 terakhir) memberi 0 + dp[1][4] + 1·3·8 = 0 + 135 + 24 = 159. Pada interval penuh (0, 5), memilih k=4 (8 terakhir) memberi dp[0][4] + dp[4][5] + 1·8·1 = 159 + 0 + 8 = 167 (urutan meletus: 1, 5, 3, lalu 8). Latihan: Hitung dp[0][4] untuk masukan [3, 1, 5] dan verifikasi hasilnya 35.</p>
<h4>Batas Cakupan</h4><p>Membatasi bahasan pada penghapusan berbatas interval independen; permainan penghapusan dengan aturan penggabungan warna kompleks di luar cakupan.</p>
<h4>Keterkaitan</h4><p>Menyelesaikan kasus penghapusan dengan meniru struktur Matrix-Chain 12.A melalui pembalikan urutan aksi, sebelum memperluas ke Optimal BST di 12.C. Sumber: Erickson, Algorithms (2019) Bab 3; Laaksonen, Competitive Programmer's Handbook (2018) Bab 7.</p>
<h4>Kesalahan umum</h4><p>Mencoba mensimulasikan balon pertama yang diletuskan hingga menyisakan submasalah yang batas tetangganya saling bergantung.</p>
</details>
<details>
<summary><h3>C. Optimal Binary Search Tree (OBST) O(n³) dan Pengantar Percepatan O(n²)</h3></summary>
<p><strong>Catatan:</strong> Membangun Binary Search Tree statis yang meminimalkan rata-rata biaya pencarian berbobot probabilitas kunci sukses dan gagal.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu memodelkan bobot subpohon w(i, j) serta memilih akar r ∈ [i, j] yang meminimalkan kedalaman ekspektasi pencarian.</p>
<h4>Poin bahasan</h4><ul><li>Mengapa pohon seimbang (AVL/Red-Black) belum tentu optimal jika frekuensi pencarian sangat timpang.</li><li>Rumus kenaikan kedalaman: menggabungkan subpohon kiri dan kanan menambah kedalaman semua simpul sebesar 1, sehingga biaya bertambah w(i, j).</li><li>Relasi e[i][j] = min_{i ≤ r ≤ j} (e[i][r-1] + e[r+1][j] + w(i, j)) dengan percepatan ruang akar Knuth.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Diberikan kunci terurut k₁ &lt; ... &lt; k_n dengan probabilitas p_i dan celah d₀..d_n dengan probabilitas q_i, Optimal BST meminimumkan E[biaya] = ∑ (depth(k_i)+1)·p_i + ∑ (depth(d_i)+1)·q_i.</p>
<h4>Rumus &amp; prosedur</h4><p>Basis: e[i][i-1] = q_{i-1}, w[i][i-1] = q_{i-1}. Untuk L = 1..n dan i = 1..n-L+1 (j = i+L-1): w[i][j] = w[i][j-1] + p_j + q_j; e[i][j] = min_{i ≤ r ≤ j} (e[i][r-1] + e[r+1][j] + w[i][j]).</p>
<h4>Contoh &amp; latihan</h4><p>Dengan n = 3 kunci berprobabilitas p = [0,15, 0,10, 0,05] dan q = [0,05, 0,10, 0,05, 0,05] (total w[1][3] = 0,55): diperoleh e[1][1]=0,45, e[2][2]=0,40, e[3][3]=0,25, e[1][2]=0,90, dan e[2][3]=0,70. Menguji akar pada [1..3]: r=1 memberi e[1][0]+e[2][3]+w[1][3] = 0,05+0,70+0,55 = 1,30; r=2 memberi e[1][1]+e[3][3]+w[1][3] = 0,45+0,25+0,55 = 1,25; dan r=3 memberi 0,90+0,05+0,55 = 1,50. Akar optimal adalah r = 2 dengan total ekspektasi minimum e[1][3] = 1,25. Latihan: Hitung e[1][2] untuk p=[0,4, 0,6] dan semua q=0, lalu bandingkan akar k₁ vs k₂.</p>
<h4>Batas Cakupan</h4><p>Membatasi bahasan pada formulasi O(n³); bukti formal pertidaksamaan kuadrangle Knuth untuk O(n²) dibahas pada Bab 17.D.</p>
<h4>Keterkaitan</h4><p>Menyambung pemilihan titik belah k pada 12.A–12.B dengan menambahkan bobot akumulatif w(i, j), sebelum beralih ke poligon di 12.D. Sumber: Cormen dkk., Intro. Algorithms Ed. 4 (2022) §14.5; Knuth (1971) Acta Informatica 1(1).</p>
<h4>Kesalahan umum</h4><p>Lupa menambahkan w(i, j) pada setiap percobaan akar r karena tidak menyadari bahwa menurunkan subpohon ke kiri/kanan menambah jarak seluruh simpul di dalamnya.</p>
</details>
<details>
<summary><h3>D. Minimum Score Triangulation of Polygon dan Pemecahan Segitiga</h3></summary>
<p><strong>Catatan:</strong> Membagi poligon cembung bersisi n menjadi n-2 segitiga dengan meminimumkan jumlah hasil kali tiga sudut tiap segitiga.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu memetakan poligon cembung berurutan titik 0..n-1 menjadi Interval DP O(n³) yang isomorfik dengan Matrix-Chain.</p>
<h4>Poin bahasan</h4><ul><li>Setiap rusuk poligon (0, n-1) harus menjadi bagian dari tepat satu segitiga (0, k, n-1) dengan 0 &lt; k &lt; n-1.</li><li>Pemecahan segitiga (i, k, j) membelah poligon menjadi sub-poligon kiri [i..k] dan sub-poligon kanan [k..j].</li><li>Isomorfisme langsung dengan Matrix-Chain Multiplication (n matriks ↔ poligon n+1 titik).</li></ul>
<h4>Definisi &amp; notasi</h4><p>Untuk poligon cembung dengan bobot simpul A[0..n-1], Minimum Score Triangulation mempartisi poligon memakai n-3 diagonal tak-berpotongan menjadi n-2 segitiga agar ∑ A[i]·A[k]·A[j] minimum.</p>
<h4>Rumus &amp; prosedur</h4><p>Basis: dp[i][j] = 0 jika j - i &lt; 2. Untuk len = 2..n-1: untuk i = 0..n-1-len (j = i + len): dp[i][j] = min_{i &lt; k &lt; j} (dp[i][k] + dp[k][j] + A[i]·A[k]·A[j]).</p>
<h4>Contoh &amp; latihan</h4><p>Pada poligon 4 titik A = [1, 3, 1, 4, 1, 5] (6 titik → 4 segitiga): misal contoh 4 titik A = [3, 7, 4, 5]: hanya ada dua triangulasi (diagonal 0-2 atau diagonal 1-3). Diagonal 0-2: segitiga (0,1,2) + (0,2,3) = 3·7·4 + 3·4·5 = 84 + 60 = 144. Diagonal 1-3: segitiga (0,1,3) + (1,2,3) = 3·7·5 + 7·4·5 = 105 + 140 = 245. Minimum dp[0][3] = 144! Latihan: Hitung skor triangulasi minimum untuk A = [1, 3, 1, 4, 1, 5] dan verifikasi jawabannya adalah 13.</p>
<h4>Batas Cakupan</h4><p>Membatasi bahasan pada poligon cembung berbobot simpul; triangulasi Delaunay geometris dibahas pada geometri komputasional.</p>
<h4>Keterkaitan</h4><p>Menghubungkan geometri poligon dengan isomorfisme Matrix-Chain 12.A, lalu menutup Bab 12 lewat permainan minimax dua pemain di 12.E. Sumber: Cormen dkk., Intro. Algorithms Ed. 4 (2022) §14.2; de Berg dkk., Computational Geometry Ed. 3 (2008, Springer) Bab 3.</p>
<h4>Kesalahan umum</h4><p>Menggunakan kondisi j - i == 1 untuk menghitung segitiga padahal interval [i, j] baru membentuk segitiga minimal jika j - i ≥ 2 (terdiri dari minimal 3 titik).</p>
</details>
<details>
<summary><h3>E. Stone Game / Optimal Game Strategy (Minimax DP pada Interval)</h3></summary>
<p><strong>Catatan:</strong> Menentukan selisih skor maksimum antara pemain pertama dan kedua saat kedua pemain bermain optimal mengambil ujung kiri atau kanan larik.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu memodelkan permainan dua pemain zero-sum sebagai rekurensi selisih skor pada interval [i, j] tanpa perlu melacak skor masing-masing.</p>
<h4>Poin bahasan</h4><ul><li>State dp[i][j]: selisih skor (pemain aktif minus lawan) yang dapat dijamin dari sub-larik A[i..j].</li><li>Transisi minimax: dp[i][j] = max(A[i] - dp[i+1][j], A[j] - dp[i][j-1]).</li><li>Mengapa jika n genap pada Stone Game standar, pemain pertama selalu bisa menang dengan memilih warna paritas berjumlah lebih besar.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Pada Optimal Game Strategy di larik A[0..n-1], dua pemain bergantian mengambil elemen dari ujung kiri (i) atau kanan (j), dan dp[i][j] menyatakan selisih skor maksimum (aktif - lawan) di akhir permainan dari A[i..j].</p>
<h4>Rumus &amp; prosedur</h4><p>Basis: dp[i][i] = A[i]. Untuk panjang L = 2..n: untuk i = 0..n-L (j = i+L-1): dp[i][j] = max(A[i] - dp[i+1][j], A[j] - dp[i][j-1]). Pemain 1 menang jika dp[0][n-1] ≥ 0 (atau &gt; 0).</p>
<h4>Contoh &amp; latihan</h4><p>Pada larik A = [3, 9, 1, 2] (n = 4): Basis dp[i][i] = [3, 9, 1, 2]. Panjang 2: dp[0][1]=max(3-9, 9-3)=6; dp[1][2]=8; dp[2][3]=1. Panjang 3: dp[0][2]=max(3-8, 1-6)=-5; dp[1][3]=max(9-1, 2-8)=8. Panjang 4: dp[0][3] = max(3 - dp[1][3], 2 - dp[0][2]) = max(3 - 8, 2 - (-5)) = max(-5, 7) = +7! Pemain 1 menang dengan selisih 7 (ambil 2 dulu, memaksa pemain 2 membuka 9). Latihan: Hitung dp[0][3] untuk A = [1, 5, 233, 7] dan buktikan pemain 1 unggul besar.</p>
<h4>Batas Cakupan</h4><p>Membatasi bahasan pada permainan berujung deterministik O(n²); pohon pencarian game besar (catur/Go) memakai Alpha-Beta Pruning dan MCTS.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 12 dengan aplikasi Interval DP untuk permainan dua-pemain, sebelum berpindah dari struktur larik ke struktur pohon di Bab 13. Sumber: Erickson, Algorithms (2019) Bab 3; Laaksonen, Competitive Programmer's Handbook (2018) Bab 7.</p>
<h4>Kesalahan umum</h4><p>Mencoba memaksimalkan langkah saat ini secara Greedy (mengambil max(A[i], A[j])) tanpa memperhitungkan elemen besar yang langsung terbuka bagi lawan.</p>
</details>
</details>
<details>
<summary><h2>Bab 13: Dynamic Programming pada Pohon (Tree DP)</h2></summary>
<p><strong>Catatan:</strong> Memperluas Dynamic Programming dari indeks larik ke struktur pohon berakar memakai post-order traversal (bottom-up dari daun ke akar) serta teknik rerooting untuk menghitung jawaban semua simpul.</p>
<details>
<summary><h3>A. Maximum Independent Set (MIS) pada Pohon</h3></summary>
<p><strong>Catatan:</strong> Memilih himpunan simpul saling tak-bertetangga dengan total bobot maksimum pada pohon berakar dalam waktu linear.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu merumuskan dua state biner per simpul (diambil vs dilewati) dan mengeksekusi transisi post-order pada pohon.</p>
<h4>Poin bahasan</h4><ul><li>State dp[u][0] (u tidak dipilih) dan dp[u][1] (u dipilih) pada subpohon berakar u.</li><li>Jika u dipilih, semua anak v wajib berada pada state dp[v][0]; jika u tidak dipilih, setiap anak bebas memilih max(dp[v][0], dp[v][1]).</li><li>Kontras NP-hard pada graf umum vs O(V) pada pohon sebab struktur bebas-siklus.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Untuk pohon T = (V, E) dengan bobot w(u) ≥ 0, himpunan independen S ⊆ V memenuhi tidak ada sisi (u, v) ∈ E dengan u, v ∈ S, dan MIS memaksimumkan ∑_{u ∈ S} w(u).</p>
<h4>Rumus &amp; prosedur</h4><p>Basis daun u: dp[u][0] = 0, dp[u][1] = w(u). Transisi post-order untuk simpul internal u dengan himpunan anak C(u): dp[u][1] = w(u) + ∑_{v ∈ C(u)} dp[v][0], dan dp[u][0] = ∑_{v ∈ C(u)} max(dp[v][0], dp[v][1]). Hasil akhir: max(dp[root][0], dp[root][1]).</p>
<h4>Contoh &amp; latihan</h4><p>Pohon bintang berakar di A (w=10) dengan tiga daun B (w=4), C (w=5), D (w=3). Basis daun: dp[B]=[0,4], dp[C]=[0,5], dp[D]=[0,3]. Di akar A: dp[A][1] = 10 + (0+0+0) = 10; dp[A][0] = max(0,4) + max(0,5) + max(0,3) = 12. Optimal: max(10, 12) = 12 dengan memilih {B, C, D}. Uji: Hitung MIS jika bobot A dinaikkan menjadi 14.</p>
<h4>Batas Cakupan</h4><p>Fokus pada pohon bebas-siklus; graf bipartit memakai Maximum Matching dan graf umum butuh eksponensial atau pendekatan aproksimasi.</p>
<h4>Keterkaitan</h4><p>Menyambung transisi dari struktur interval Bab 12.E ke pohon berakar, lalu diperluas ke Minimum Vertex Cover dan House Robber III di 13.B. Sumber: Dasgupta dkk., Algorithms (2008) §6.7; Kleinberg & Tardos, Algorithm Design (2005) §10.2.</p>
<h4>Kesalahan umum</h4><p>Memaksa semua anak mengambil dp[v][1] saat induk u tidak dipilih, padahal kondisi terbaik justru bisa berasal dari dp[v][0].</p>
</details>
<details>
<summary><h3>B. House Robber III dan Minimum Vertex Cover pada Pohon</h3></summary>
<p><strong>Catatan:</strong> Memodelkan kendala penutupan sisi (Vertex Cover) dan pencurian pohon biner sebagai Tree DP dua-state yang saling komplementer.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu membuktikan hubungan komplemen antara Vertex Cover dan Independent Set serta menyusun DP penutupan sisi pada pohon.</p>
<h4>Poin bahasan</h4><ul><li>House Robber III sebagai instansiasi MIS pada pohon biner dengan rekurensi pasangan nilai (take, skip).</li><li>Minimum Vertex Cover: setiap sisi (u, v) wajib memiliki minimal satu ujung dalam himpunan penutup.</li><li>Teorema komplemen: S adalah Vertex Cover jika dan hanya jika V \ S adalah Independent Set.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Vertex Cover C ⊆ V pada pohon T adalah himpunan simpul hingga setiap sisi (u, v) ∈ E memiliki u ∈ C atau v ∈ C, dengan tujuan meminimalkan |C| atau total bobot.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk Minimum Vertex Cover tak-berbobot: dp[u][1] = 1 + ∑_{v ∈ C(u)} min(dp[v][0], dp[v][1]) (u masuk C, anak bebas); dp[u][0] = ∑_{v ∈ C(u)} dp[v][1] (u tidak masuk C, semua anak wajib masuk). Basis daun: dp[u][0] = 0, dp[u][1] = 1.</p>
<h4>Contoh &amp; latihan</h4><p>Pohon rantai 1-2-3-4 berakar di 1: daun 4 punya dp[4]=[0,1]. Simpul 3: dp[3][0]=dp[4][1]=1, dp[3][1]=1+min(0,1)=1. Simpul 2: dp[2][0]=dp[3][1]=1, dp[2][1]=1+min(1,1)=2. Akar 1: dp[1][0]=dp[2][1]=2, dp[1][1]=1+min(1,2)=2. Minimum Vertex Cover = min(2, 2) = 2 (misal {2, 3} atau {1, 3}). Uji: Verifikasi jumlah |MIS| + |MVC| = 4.</p>
<h4>Batas Cakupan</h4><p>Fokus pada pohon berakar O(V); algoritma Greedy pencocokan maksimal pada graf umum ada di Buku 09.</p>
<h4>Keterkaitan</h4><p>Melanjutkan MIS pada 13.A ke masalah penutupan sisi dan komplemennya, serta menjadi pijakan perhitungan lintasan antar-cabang di 13.C. Sumber: Dasgupta dkk., Algorithms (2008) §6.7; Cormen dkk., Intro. Algorithms Ed. 4 (2022) §35.1.</p>
<h4>Kesalahan umum</h4><p>Lupa mewajibkan dp[v][1] ketika u tidak dipilih pada Vertex Cover, yang memicu sisi (u, v) tidak tertutup oleh kedua ujungnya.</p>
</details>
<details>
<summary><h3>C. Diameter Pohon dan Binary Tree Maximum Path Sum</h3></summary>
<p><strong>Catatan:</strong> Memisahkan nilai yang dikembalikan ke induk (lintasan lurus ke bawah) dari kandidat jawaban global (lintasan berbelok lewat simpul u).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu membedakan state kembalian subpohon dan pembaruan jawaban global pada masalah lintasan pohon.</p>
<h4>Poin bahasan</h4><ul><li>Pembedaan antara nilai lokal (lintasan terpanjang satu cabang dari u) dan nilai global (gabungan dua cabang terbaik di u).</li><li>Pada Maximum Path Sum berbobot negatif, cabang negatif dipangkas dengan max(0, nilai_cabang).</li><li>Kompleksitas O(V) sekali DFS post-order untuk menemukan diameter atau bobot lintasan maksimum.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Diameter pohon adalah panjang lintasan sederhana terpanjang antara sembarang dua simpul; Maximum Path Sum memaksimumkan jumlah bobot simpul pada lintasan sederhana sembarang di pohon biner.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk setiap simpul u dengan dua anak L, R pada Binary Tree Max Path Sum: left = max(0, dfs(L)), right = max(0, dfs(R)); perbarui ans = max(ans, val[u] + left + right); kembalikan ke induk: val[u] + max(left, right).</p>
<h4>Contoh &amp; latihan</h4><p>Pohon biner dengan akar -10, anak kiri 9, anak kanan 20 (anaknya 15 dan 7). Daun: dfs(9)=9, dfs(15)=15, dfs(7)=7. Di simpul 20: left=15, right=7, ans = max(ans, 20+15+7) = 42, kembalian ke -10 = 20+15 = 35. Di akar -10: left=9, right=35, kandidat -10+9+35 = 34 &lt; 42. Optimal adalah 42 (lintasan 15-20-7). Uji: Hitung hasil jika akar bernilai +10.</p>
<h4>Batas Cakupan</h4><p>Fokus pada lintasan sederhana dalam pohon; lintasan terpendek antar semua pasangan pada graf umum memakai Floyd-Warshall di Bab 16.D.</p>
<h4>Keterkaitan</h4><p>Mengembangkan pola post-order dari 13.B dengan pemisahan nilai kembali dan jawaban global, mempersiapkan teknik dua-fase di 13.D. Sumber: Laaksonen, Competitive Programmer's Handbook (2018) Bab 14; Skiena, Algorithm Design Manual Ed. 3 (2020) §10.2.</p>
<h4>Kesalahan umum</h4><p>Mengembalikan val[u] + left + right ke induk, yang membuat lintasan bercabang tiga dan melanggar definisi lintasan sederhana.</p>
</details>
<details>
<summary><h3>D. Rerooting DP (In-Out DP) untuk Semua Akar dalam O(n)</h3></summary>
<p><strong>Catatan:</strong> Menghitung metrik berbasis subpohon untuk setiap simpul sebagai akar tanpa mengulang DFS O(n) kali.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu mengimplementasikan algoritma dua-fase (bottom-up in-DP lalu top-down out-DP) untuk memindahkan akar secara inkremental.</p>
<h4>Poin bahasan</h4><ul><li>Fase 1 (bottom-up): hitung ukuran subpohon sz[u] dan total jarak dalam subpohon down[u] atas akar tetap (simpul 0).</li><li>Fase 2 (top-down): saat memindahkan akar dari u ke anak v, jarak ke simpul di subpohon v berkurang sz[v] dan ke luar subpohon bertambah (n - sz[v]).</li><li>Mekanisme prefix-suffix pada daftar anak jika operasi penggabungan tidak memiliki invers (seperti operasi max).</li></ul>
<h4>Definisi &amp; notasi</h4><p>Rerooting DP (In-Out DP) adalah teknik dua-lintasan pada pohon yang menghitung nilai fungsi f(u) untuk semua u ∈ V sebagai akar pohon dalam total O(V).</p>
<h4>Rumus &amp; prosedur</h4><p>Pada Sum of Distances in Tree: Fase 1 memberi down[u] = ∑_{v ∈ C(u)} (down[v] + sz[v]). Fase 2 dari u ke anak v: ans[v] = ans[u] - sz[v] + (n - sz[v]) = ans[u] + n - 2·sz[v], dengan basis ans[0] = down[0].</p>
<h4>Contoh &amp; latihan</h4><p>Pohon 4 simpul: 0 bertetangga dengan 1, 2; simpul 2 bertetangga dengan 3. Fase 1 dari akar 0: sz=[4,1,2,1], down[3]=0, down[2]=0+1=1, down[1]=0, down[0]=(0+1)+(1+2)=4. Fase 2: ans[0]=4; pindah ke 1: ans[1]=4+4-2(1)=6; pindah ke 2: ans[2]=4+4-2(2)=4; pindah dari 2 ke 3: ans[3]=4+4-2(1)=6. Hasil semua simpul: [4, 6, 4, 6]. Uji: Verifikasi ans[3] dengan menjumlahkan jarak dari 3 ke {0,1,2}.</p>
<h4>Batas Cakupan</h4><p>Fokus pada pohon statis; pembaruan dinamis topologi pohon memakai Link-Cut Tree atau Heavy-Light Decomposition.</p>
<h4>Keterkaitan</h4><p>Menyempurnakan lintasan post-order dari 13.C menjadi evaluasi dua-arah untuk semua simpul, sebelum kombinasi kapasitas di 13.E. Sumber: Laaksonen, Competitive Programmer's Handbook (2018) Bab 14; Halim dkk., Competitive Programming 4 (2020) Bab 4.</p>
<h4>Kesalahan umum</h4><p>Menggunakan pengurangan langsung pada fungsi non-invertible seperti max tanpa menyimpan prefix dan suffix maximum antar saudara.</p>
</details>
<details>
<summary><h3>E. Knapsack pada Pohon (Tree Knapsack) Kompleksitas O(nK)</h3></summary>
<p><strong>Catatan:</strong> Menggabungkan kapasitas Knapsack antar subpohon anak dengan pembatasan ukuran subpohon agar kompleksitas tetap kuadratik, bukan kubik.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu merumuskan konvolusi DP antar anak pada Tree Knapsack dan membuktikan batas waktu O(nK) dengan teknik small-to-large.</p>
<h4>Poin bahasan</h4><ul><li>State dp[u][j]: nilai maksimum dari subpohon u dengan mengambil tepat/maksimal j unit kapasitas (atau memilih j simpul).</li><li>Transisi penggabungan anak v ke dp[u]: loop mundur pada kapasitas j agar setiap anak v hanya berkontribusi satu kali.</li><li>Analisis amortisasi: pembatasan loop hingga min(sz[u], K) membatasi perkalian pasangan simpul di LCA-nya menjadi O(n·min(n, K)).</li></ul>
<h4>Definisi &amp; notasi</h4><p>Tree Knapsack memilih himpunan simpul S pada pohon berakar dengan total bobot ≤ K di mana sebuah anak v hanya boleh dipilih jika induknya u juga dipilih (prasyarat hierarkis).</p>
<h4>Rumus &amp; prosedur</h4><p>Basis di u: dp[u][w_u] = val_u (wajib pilih u agar subpohonnya boleh aktif). Untuk setiap anak v ∈ C(u): untuk j = min(K, sz[u]+sz[v]) turun ke w_u: untuk t = 1..min(sz[v], j - w_u): dp[u][j] = max(dp[u][j], dp[u][j - t] + dp[v][t]).</p>
<h4>Contoh &amp; latihan</h4><p>Pohon 3 simpul: akar 1 (w=1, v=10) punya anak 2 (w=1, v=6) dan 3 (w=2, v=15), kapasitas K=3. Basis dp[1][1]=10, dp[2][1]=6, dp[3][2]=15. Gabung anak 2 ke 1: dp[1][2] = max(dp[1][2], dp[1][1]+dp[2][1]) = 16. Gabung anak 3 ke 1: dp[1][3] = max(dp[1][3], dp[1][1]+dp[3][2]) = 10+15 = 25. Jawaban: 25. Uji: Mengapa iterasi j harus berjalan turun dari besar ke kecil?</p>
<h4>Batas Cakupan</h4><p>Fokus pada dependensi pohon tunggal; dependensi DAG umum termasuk masalah NP-hard dan membutuhkan algoritma graf.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 13 dengan menyatukan pola 0/1 Knapsack Bab 6 dan struktur pohon 13.A–D, sebelum ke representasi himpunan bitmask di Bab 14. Sumber: Laaksonen, Competitive Programmer's Handbook (2018) Bab 14; Kellerer dkk., Knapsack Problems (2004) Bab 13.</p>
<h4>Kesalahan umum</h4><p>Membuat batas loop j selalu sampai K untuk setiap simpul tanpa memangkas atas sz[u], yang menurunkan kinerja menjadi O(n·K²).</p>
</details>
</details>
<details>
<summary><h2>Bab 14: Bitmask Dynamic Programming</h2></summary>
<p><strong>Catatan:</strong> Memanfaatkan representasi biner bilangan bulat untuk mengodekan himpunan bagian kecil (n ≤ 20) sebagai state DP, mencakup TSP Held-Karp, SOS DP, dan Broken Profile pada grid.</p>
<details>
<summary><h3>A. Representasi Subset sebagai Integer dan Operasi Bit Dasar</h3></summary>
<p><strong>Catatan:</strong> Mengodekan himpunan bagian S ⊆ {0..n-1} menjadi bitmask 0 sampai 2^n - 1 untuk pengindeksan tabel DP langsung.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu menerjemahkan operasi himpunan (keanggotaan, penyisipan, penghapusan, komplemen) menjadi operasi bitwise O(1).</p>
<h4>Poin bahasan</h4><ul><li>Pemetaan elemen i ke bit ke-i memakai mask 1 &lt;&lt; i dalam rentang [0, (1 &lt;&lt; n) - 1].</li><li>Operasi kunci: cek anggota (mask &amp; (1 &lt;&lt; i)), tambah (mask | (1 &lt;&lt; i)), hapus (mask &amp; ~(1 &lt;&lt; i)), dan toggle (mask ^ (1 &lt;&lt; i)).</li><li>Kapan Bitmask DP layak: n ≤ 20 (2^20 ≈ 10^6 state) beserta pertimbangan memori.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Bitmask untuk himpunan semesta berukuran n adalah bilangan bulat tak-bertanda m ∈ [0, 2ⁿ - 1] di mana bit ke-i bernilai 1 jika dan hanya jika elemen ke-i termasuk dalam himpunan.</p>
<h4>Rumus &amp; prosedur</h4><p>Kardinalitas himpunan: |S| = popcount(m). Penambahan elemen i ∉ S ke state m memberi state baru m' = m | (1 &lt;&lt; i), dengan relasi m' &gt; m yang menjamin urutan topologis bottom-up alami dari m = 0 hingga 2ⁿ - 1.</p>
<h4>Contoh &amp; latihan</h4><p>Misalkan n = 4 elemen {0, 1, 2, 3}. Himpunan S = {0, 2} dikodekan sebagai biner 0101₂ = 5. Untuk mengecek apakah elemen 2 ada: (5 &amp; (1 &lt;&lt; 2)) = (5 &amp; 4) = 4 ≠ 0 (ada). Untuk menambah elemen 3: 5 | (1 &lt;&lt; 3) = 5 | 8 = 13 (1101₂ = {0, 2, 3}). Iterasi mask dari 0 ke 15 otomatis memproses {0, 2} sebelum {0, 2, 3}. Uji: Tuliskan ekspresi bit untuk menghapus bit terendah yang aktif pada m.</p>
<h4>Batas Cakupan</h4><p>Fokus pada encoding subset untuk DP; manipulasi bit tingkat rendah pada arsitektur CPU di luar cakupan.</p>
<h4>Keterkaitan</h4><p>Menyediakan fondasi bitmask dari penutupan Bab 13.E untuk memodelkan jalur TSP pada 14.B dan pencocokan pada 14.C. Sumber: Laaksonen, Competitive Programmer's Handbook (2018) Bab 10; Halim dkk., Competitive Programming 4 (2020) Bab 2.</p>
<h4>Kesalahan umum</h4><p>Menulis 1 &lt;&lt; i | mask tanpa tanda kurung tepat pada kondisi perbandingan (seperti mask &amp; 1 &lt;&lt; i == 0) yang melanggar prioritas operator.</p>
</details>
<details>
<summary><h3>B. Traveling Salesperson Problem (TSP) Held-Karp O(n²·2ⁿ)</h3></summary>
<p><strong>Catatan:</strong> Mengurangi kompleksitas TSP eksakt dari O(n!) menjadi O(n²·2ⁿ) dengan hanya mencatat himpunan kota yang sudah dikunjungi dan kota terakhir.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu merumuskan rekurensi Held-Karp dan menjelaskan mengapa urutan kunjungan sebelum kota terakhir tidak memengaruhi masa depan.</p>
<h4>Poin bahasan</h4><ul><li>State dp[mask][u]: biaya minimum mengunjungi semua kota di mask dan berakhir di kota u (dengan u ∈ mask).</li><li>Sifat Markov subset: semua permutasi kota dalam mask \ {u} yang berakhir di u ekivalen untuk langkah selanjutnya.</li><li>Penghematan ruang dari O(n!) menjadi O(n·2ⁿ) state dengan transisi O(n) per state.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Algoritma Held-Karp adalah solusi Bitmask DP eksak untuk TSP pada graf berbobot lengkap n simpul yang mencari tur Hamilton berbiaya minimum mulai dan kembali ke kota 0.</p>
<h4>Rumus &amp; prosedur</h4><p>Basis: dp[1][0] = 0 (hanya kota 0 dikunjungi, posisi di 0), state lain = ∞. Transisi untuk mask dengan bit 0 aktif: untuk u ∈ mask dan v ∉ mask: dp[mask | (1 &lt;&lt; v)][v] = min(dp[mask | (1 &lt;&lt; v)][v], dp[mask][u] + dist[u][v]). Jawaban: min_{u ≠ 0} (dp[(1 &lt;&lt; n) - 1][u] + dist[u][0]).</p>
<h4>Contoh &amp; latihan</h4><p>Graf 4 kota dengan matriks jarak simetris: d(0,1)=10, d(0,2)=15, d(0,3)=20, d(1,2)=35, d(1,3)=25, d(2,3)=30. Dari dp[0001][0]=0: dp[0011][1]=10, dp[0101][2]=15, dp[1001][3]=20. Dari mask 0011 di kota 1 ke 3: dp[1011][3] = 10+25 = 35; ke 2: dp[1111][2] = 35+30 = 65; kembali ke 0: 65+15 = 80. Tur 0-1-3-2-0 memberi biaya optimal 80. Uji: Periksa biaya tur 0-2-3-1-0.</p>
<h4>Batas Cakupan</h4><p>Fokus pada TSP eksak untuk n ≤ 20; aproksimasi 2-OPT atau Christofides dan Branch-and-Bound besar ada di Buku 10.</p>
<h4>Keterkaitan</h4><p>Menerapkan pengodean mask dari 14.A ke optimasi permutasi klasik, lalu dimodifikasi untuk Hamiltonian Path dan Assignment pada 14.C. Sumber: Held & Karp (1962), J. Soc. Indust. Appl. Math. 10(1); Dasgupta dkk., Algorithms (2008) §6.6.</p>
<h4>Kesalahan umum</h4><p>Lupa menambahkan biaya kembali dist[u][0] pada penutupan tur TSP, atau menginisialisasi semua dp[1&lt;&lt;i][i]=0 padahal tur wajib berawal dari kota 0.</p>
</details>
<details>
<summary><h3>C. Hamiltonian Path dan Minimum Weight Assignment dengan Bitmask</h3></summary>
<p><strong>Catatan:</strong> Menghilangkan dimensi simpul terakhir pada masalah pencocokan satu-satu (Assignment) sebab urutan baris i sudah ditentukan implisit oleh popcount(mask).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu membedakan kapan state bitmask perlu menyimpan simpul terakhir (Hamiltonian Path) vs kapan cukup mask saja (Assignment).</p>
<h4>Poin bahasan</h4><ul><li>Hamiltonian Path menghitung apakah/berapa cara mengunjungi semua simpul tepat sekali tanpa kembali ke awal.</li><li>Assignment Problem (n pekerja ke n tugas): pekerja ke-i dipetakan berurutan sesuai i = popcount(mask), cukup state 1D dp[mask].</li><li>Reduksi kompleksitas Assignment dengan Bitmask menjadi O(n·2ⁿ) dibandingkan O(n²·2ⁿ) pada TSP.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Minimum Weight Assignment mencari bijeksi f: {0..n-1} → {0..n-1} yang meminimalkan ∑_{i=0}^{n-1} cost[i][f(i)], sementara Hamiltonian Path mencari lintasan sederhana yang melewati semua simpul tepat satu kali.</p>
<h4>Rumus &amp; prosedur</h4><p>Pada Assignment: dp[0] = 0. Untuk mask = 0..(1 &lt;&lt; n)-2, misal i = popcount(mask) adalah indeks pekerja selanjutnya: untuk setiap tugas j ∉ mask: dp[mask | (1 &lt;&lt; j)] = min(dp[mask | (1 &lt;&lt; j)], dp[mask] + cost[i][j]). Jawaban: dp[(1 &lt;&lt; n) - 1].</p>
<h4>Contoh &amp; latihan</h4><p>Matriks biaya 3×3: pekerja 0=[9,2,7], pekerja 1=[6,4,3], pekerja 2=[5,8,1]. Mulai dp[0]=0 (i=0): dp[001]=9, dp[010]=2, dp[100]=7. Dari mask 010 (i=1, tugas 1 terpakai): ke tugas 0 → dp[011]=2+6=8; ke tugas 2 → dp[110]=2+3=5. Dari mask 110 (i=2): sisa tugas 0 → dp[111]=5+5=10. Jika pekerja 0 ambil tugas 0 (9), pekerja 1 ambil tugas 1 (4), pekerja 2 ambil tugas 2 (1) → total 14; namun ambil 0→1(2), 1→0(6), 2→2(1) memberi dp[111]=9! Uji: Verifikasi nilai minimum 9 pada mask 011 ke 111.</p>
<h4>Batas Cakupan</h4><p>Fokus pada pencocokan bitmask untuk n ≤ 20; untuk n besar hingga ribuan, algoritma Hungarian atau Min-Cost Max-Flow ada di Buku 11.</p>
<h4>Keterkaitan</h4><p>Menunjukkan reduksi dimensi state dari Held-Karp 14.B saat urutan pemasangan terindeks oleh popcount, sebelum agregasi semua submask di 14.D. Sumber: Laaksonen, Competitive Programmer's Handbook (2018) Bab 10; Cormen dkk., Intro. Algorithms Ed. 4 (2022) Bab 25.</p>
<h4>Kesalahan umum</h4><p>Menambahkan dimensi indeks pekerja i ke tabel dp[i][mask], yang memboroskan memori n kali lipat padahal i selalu sama dengan popcount(mask).</p>
</details>
<details>
<summary><h3>D. Sum over Subsets (SOS DP) O(n·2ⁿ) dan Iterasi Submask O(3ⁿ)</h3></summary>
<p><strong>Catatan:</strong> Menghitung penjumlahan nilai atas semua submask untuk setiap mask dalam O(n·2ⁿ) sebagai alternatif jauh lebih cepat dari O(4ⁿ) atau O(3ⁿ).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu menulis iterasi submask efisien O(3ⁿ) dan SOS DP O(n·2ⁿ) dengan konvensi iterasi dimensi bit.</p>
<h4>Poin bahasan</h4><ul><li>Trik iterasi submask: for (s = mask; s; s = (s - 1) &amp; mask) hanya mengunjungi tepat 3ⁿ pasangan (mask, submask).</li><li>Ide SOS DP: dp[mask][i] menjumlahkan A[sub] di mana sub ⊆ mask hanya boleh berbeda dengan mask pada i+1 bit terendah.</li><li>Implementasi in-place 1D SOS DP: loop luar pada bit i = 0..n-1, loop dalam pada mask = 0..(1 &lt;&lt; n)-1.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Sum over Subsets (SOS) DP menghitung untuk setiap mask ∈ [0, 2ⁿ-1] nilai F[mask] = ∑_{sub ⊆ mask} A[sub] (di mana sub &amp; mask == sub) dalam O(n·2ⁿ).</p>
<h4>Rumus &amp; prosedur</h4><p>Inisialisasi F[mask] = A[mask]. Untuk i = 0..n-1: untuk mask = 0..(1 &lt;&lt; n)-1: jika (mask &amp; (1 &lt;&lt; i)) ≠ 0, maka F[mask] += F[mask ^ (1 &lt;&lt; i)]. Sedangkan iterasi submask eksplisit memakai s = (s - 1) &amp; mask yang bernilai total ∑_{k=0}^n C(n, k)·2^k = 3ⁿ.</p>
<h4>Contoh &amp; latihan</h4><p>Misalkan n = 2 dengan A = [1, 2, 3, 4] untuk mask 00, 01, 10, 11. Awal F = [1, 2, 3, 4]. Iterasi bit i=0: mask 01 tambah F[00] → F[01]=3; mask 11 tambah F[10] → F[11]=7. Iterasi bit i=1: mask 10 tambah F[00] → F[10]=4; mask 11 tambah F[01] → F[11]=7+3=10. Hasil F = [1, 3, 4, 10] sesuai jumlah submask masing-masing. Uji: Ubah aturan transisi agar menghitung jumlah atas superset (mask ⊆ sup).</p>
<h4>Batas Cakupan</h4><p>Fokus pada konvolusi subset biner; transformasi Fast Walsh-Hadamard (FWHT) penuh ada di aljabar komputasional.</p>
<h4>Keterkaitan</h4><p>Menggeneralisasi pemrosesan subset dari 14.C menjadi agregasi semua himpunan bagian secara cepat, lalu diterapkan pada profil kolom grid di 14.E. Sumber: Laaksonen, Competitive Programmer's Handbook (2018) Bab 10; Halim dkk., Competitive Programming 4 (2020) Bab 9.</p>
<h4>Kesalahan umum</h4><p>Menukar urutan loop SOS DP (menempatkan loop mask di luar loop bit i), yang memicu beberapa submask terhitung ganda lebih dari satu kali.</p>
</details>
<details>
<summary><h3>E. Broken Profile DP (Tiling Grid m×n dengan Domino)</h3></summary>
<p><strong>Catatan:</strong> Menggunakan bitmask setinggi m baris untuk merepresentasikan profil sel yang menjorok ke kolom selanjutnya saat mengisi papan m×n dengan ubin domino 1×2.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu membangun transisi antar-kolom (atau sel per sel) pada Broken Profile DP untuk menghitung cara pengubinan grid.</p>
<h4>Poin bahasan</h4><ul><li>State dp[col][mask]: banyak cara mengisi kolom 0..col-1 secara penuh dengan mask menandai sel di kolom col yang sudah terisi domino horizontal.</li><li>Pembangunan transisi dari satu kolom ke kolom selanjutnya secara rekursif baris demi baris.</li><li>Mengapa kompleksitas O(n·m·2^m) tetap efisien untuk grid sempit (m ≤ 12) dan panjang n besar (n ≤ 1000).</li></ul>
<h4>Definisi &amp; notasi</h4><p>Broken Profile DP memproses grid m×n kolom demi kolom di mana bitmask sepanjang m bit mencatat kondisi batas (sel yang menonjol keluar dari kolom tadi) agar pengisian ubin lokal tetap valid.</p>
<h4>Rumus &amp; prosedur</h4><p>Basis: dp[0][0] = 1. Dari kolom col dengan mask saat ini, rekursi pengisian baris r = 0..m-1 ke next_mask: jika bit r pada mask aktif, lewati ke r+1; jika kosong, coba ubin horizontal (set bit r pada next_mask, lanjut ke r+1) atau ubin vertikal jika r+1 &lt; m dan bit r+1 juga kosong (lanjut ke r+2). Hasil: dp[n][0].</p>
<h4>Contoh &amp; latihan</h4><p>Untuk grid 2×3 (m=2, n=3): mask ∈ {00, 01, 10, 11}. Dari dp[0][00]=1: kolom 0 bisa diisi 1 ubin vertikal (next_mask=00) atau 2 ubin horizontal (next_mask=11), hingga dp[1][00]=1, dp[1][11]=1. Kolom 1: dari 00 ke {00, 11}, dari 11 wajib ke 00 → dp[2][00]=2, dp[2][11]=1. Kolom 2: dp[3][00] = dp[2][00] + dp[2][11] = 2 + 1 = 3 cara. Uji: Hitung jumlah cara untuk grid 2×4 (harus sesuai Fibonacci F_5 = 5).</p>
<h4>Batas Cakupan</h4><p>Fokus pada ubin domino pada grid berlebar kecil; untuk grid besar berdimensi dua sama besar, metode aljabar determinan Kasteleyn di luar cakupan.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 14 dengan membawa bitmask ke geometri grid 2D (lanjutan Bab 8), sebelum pemodelan transisi status pada Bab 15. Sumber: Laaksonen, Competitive Programmer's Handbook (2018) Bab 10; Skiena, Algorithm Design Manual Ed. 3 (2020) §10.10.</p>
<h4>Kesalahan umum</h4><p>Membiarkan nilai akhir di dp[n][mask ≠ 0] ikut dihitung, padahal bit yang masih menyala pada kolom n berarti ada domino yang keluar melewati batas kanan papan.</p>
</details>
</details>
<details>
<summary><h2>Bab 15: State Machine DP, Digit DP, dan DP Probabilitas</h2></summary>
<p><strong>Catatan:</strong> Memodelkan transisi antar-status terbatas (State Machine), penghitungan berbasis digit posisi [L, R], serta nilai harapan dan peluang pada proses stokastik asiklik.</p>
<details>
<summary><h3>A. State Machine DP: Best Time to Buy and Sell Stock (Cooldown dan Fee)</h3></summary>
<p><strong>Catatan:</strong> Menyusun graf status kepemilikan aset (hold, sold, rest) untuk menyelesaikan masalah transaksi saham dengan aturan jeda atau biaya transaksi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu menggambar diagram transisi status dan menerjemahkannya langsung menjadi persamaan DP ruang O(1).</p>
<h4>Poin bahasan</h4><ul><li>Pemodelan 3 status pada varian Cooldown: hold (memegang saham), sold (baru saja menjual), rest (tidak memegang dan bebas beli).</li><li>Pemetaan panah transisi: rest → hold (beli), hold → sold (jual), sold → rest (jeda wajib), plus self-loop pada hold dan rest.</li><li>Penambahan biaya transaksi (fee) langsung dikurangkan saat panah jual (atau beli) terjadi.</li></ul>
<h4>Definisi &amp; notasi</h4><p>State Machine DP memodelkan persoalan optimasi sekuensial sebagai himpunan terbatas status S yang saling terhubung lewat aksi berbiaya/berhadiah di tiap langkah waktu t.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk Cooldown pada hari t dengan harga P[t]: hold[t] = max(hold[t-1], rest[t-1] - P[t]); sold[t] = hold[t-1] + P[t]; rest[t] = max(rest[t-1], sold[t-1]). Basis: hold[0] = -P[0], sold[0] = -∞, rest[0] = 0. Jawaban: max(sold[n-1], rest[n-1]).</p>
<h4>Contoh &amp; latihan</h4><p>Harga saham P = [1, 2, 3, 0, 2]. Hari 0: hold=-1, sold=-∞, rest=0. Hari 1 (P=2): hold=-1, sold=1, rest=0. Hari 2 (P=3): hold=-1, sold=2, rest=1. Hari 3 (P=0): hold=max(-1, 1-0)=1, sold=-1, rest=2. Hari 4 (P=2): hold=1, sold=1+2=3, rest=2. Optimal = max(3, 2) = 3 (beli hari 0, jual hari 1 untung 1, jeda hari 2, beli hari 3, jual hari 4 untung 2 → total 3). Uji: Hitung profit dengan fee = 1 tanpa cooldown.</p>
<h4>Batas Cakupan</h4><p>Fokus pada harga saham deterministik offline; perdagangan algoritmik online stokastik di luar cakupan.</p>
<h4>Keterkaitan</h4><p>Membuka Bab 15 dengan memperjelas transisi status eksak, yang akan diperluas dengan penghitung transaksi K pada 15.B. Sumber: Laaksonen, Competitive Programmer's Handbook (2018) Bab 7; Sedgewick & Wayne, Algorithms Ed. 4 (2011) §1.2.</p>
<h4>Kesalahan umum</h4><p>Mengizinkan transisi langsung dari sold[t-1] ke hold[t], yang melanggar aturan jeda satu hari setelah penjualan.</p>
</details>
<details>
<summary><h3>B. State Machine DP dengan Transaksi Terbatas K dalam O(nk)</h3></summary>
<p><strong>Catatan:</strong> Menambahkan dimensi jumlah transaksi j ∈ [0..K] ke mesin status saham serta mengoptimasi kasus K ≥ n/2 menjadi Greedy O(n).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu menyusun state buy[j] dan sell[j] serta mengenali ambang batas di mana batasan K menjadi tak mengikat.</p>
<h4>Poin bahasan</h4><ul><li>State hold[j] dan free[j]: profit maksimum setelah melakukan maksimal j transaksi selesai.</li><li>Jika K ≥ ⌊n/2⌋, setiap kenaikan harga dapat diambil tanpa batas hingga mereduksi masalah ke O(n) Greedy.</li><li>Kompresi ruang menjadi dua larik berukuran K+1 dengan memperbarui indeks j tepat.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Masalah K-Transaction Stock memaksimalkan total keuntungan dari paling banyak K pasang transaksi beli-jual yang tidak saling tumpang tindih pada larik harga sepanjang n hari.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk setiap harga p di P, iterasi j = 1..K: hold[j] = max(hold[j], free[j-1] - p) dan free[j] = max(free[j], hold[j] + p). Basis: free[j] = 0 dan hold[j] = -∞ untuk semua j.</p>
<h4>Contoh &amp; latihan</h4><p>Harga P = [3, 2, 6, 5, 0, 3] dengan K = 2. Awal: free=[0,0,0], hold=[-∞,-∞,-∞]. p=3: hold[1]=-3, hold[2]=-3. p=2: hold[1]=-2, hold[2]=-2. p=6: free[1]=4, hold[2]=max(-2, 4-6)=-2, free[2]=4. p=5: hold[2]=max(-2, 4-5)=-1. p=0: hold[1]=0, hold[2]=max(-1, 4-0)=4. p=3: free[1]=4, free[2]=max(4, 4+3)=7! Profit maksimal untuk 2 transaksi adalah 7 (2→6 dan 0→3). Uji: Hitung hasil jika K = 1.</p>
<h4>Batas Cakupan</h4><p>Fokus pada kompleksitas O(nk); optimasi lanjut O(n log n) memakai heap atau Aliens Trick/WQS Binary Search di luar cakupan.</p>
<h4>Keterkaitan</h4><p>Memperluas mesin status 15.A dengan dimensi kuota j, dan mengontraskan peralihan menuju pewarnaan berurutan di 15.C. Sumber: Kleinberg & Tardos, Algorithm Design (2005) §6.2; Cormen dkk., Intro. Algorithms Ed. 4 (2022) §14.3.</p>
<h4>Kesalahan umum</h4><p>Memperbarui hold[j] setelah free[j] atau memakai free[j] alih-alih free[j-1] saat membeli, yang memicu transaksi dihitung kurang atau berlebih.</p>
</details>
<details>
<summary><h3>C. Paint House dan Kompresi State Berbasis Transisi Status</h3></summary>
<p><strong>Catatan:</strong> Memodelkan masalah pewarnaan atau penempatan berurutan dengan batasan ketetanggaan antar-langkah lewat k status warna di tiap indeks.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu memampatkan state Paint House ke O(k) dan mengoptimalkan transisi min-kecuali-sendiri dari O(k²) menjadi O(k).</p>
<h4>Poin bahasan</h4><ul><li>State dp[i][c]: biaya minimum mengecat rumah 0..i dengan rumah i memakai warna c.</li><li>Optimasi pelacakan dua nilai terkecil (min1, min2) dari baris tadi agar pembaruan setiap warna c berjalan dalam O(1).</li><li>Generalisasi ke batasan beruntun paling banyak m kali (seperti Dice Roll Simulation atau String Without Consecutive Equals).</li></ul>
<h4>Definisi &amp; notasi</h4><p>Pada Paint House dengan n rumah dan k warna berbiaya cost[i][c], pewarnaan valid tidak mengizinkan dua rumah bersebelahan memiliki warna sama (c_i ≠ c_{i-1}), dan tujuannya meminimalkan ∑ cost[i][c_i].</p>
<h4>Rumus &amp; prosedur</h4><p>Transisi standar O(nk²): dp[i][c] = cost[i][c] + min_{c' ≠ c} dp[i-1][c']. Dengan pelacakan indeks minimum pertama idx1 dan nilai minimum kedua min2 di baris i-1: dp[i][c] = cost[i][c] + (min2 jika c == idx1 selain itu min1), menurunkan waktu ke O(nk).</p>
<h4>Contoh &amp; latihan</h4><p>3 rumah, 3 warna: cost = [[17,2,17], [16,16,5], [14,3,19]]. Rumah 0: dp=[17, 2, 17] → min1=2 (idx1=1), min2=17. Rumah 1: c=0 → 16+2=18; c=1 → 16+17=33; c=2 → 5+2=7 → dp=[18, 33, 7] (min1=7 di idx1=2, min2=18). Rumah 2: c=0 → 14+7=21; c=1 → 3+7=10; c=2 → 19+18=37 → min akhir = 10 (warna 1-2-1). Uji: Tambahkan batasan maksimal 2 rumah berurutan sama warna.</p>
<h4>Batas Cakupan</h4><p>Fokus pada pewarnaan linier berjarak ketetanggaan 1; pewarnaan graf umum (k-Coloring) ada di Backtracking di Buku 10.</p>
<h4>Keterkaitan</h4><p>Melanjutkan konsep status berhingga dari 15.B ke masalah pewarnaan sekuensial, sebelum ke state posisi digit pada 15.D. Sumber: Erickson, Algorithms (2019) Bab 3; Laaksonen, Competitive Programmer's Handbook (2018) Bab 7.</p>
<h4>Kesalahan umum</h4><p>Mencari nilai minimum dari semua k-1 warna lain dalam loop dalam saat k besar, padahal menyimpan dua nilai terkecil sudah cukup untuk O(nk).</p>
</details>
<details>
<summary><h3>D. Digit DP untuk Menghitung Bilangan dalam Rentang [L, R]</h3></summary>
<p><strong>Catatan:</strong> Menggunakan prinsip inklusi-eksklusi count(R) - count(L - 1) dan memoization posisi digit dengan flag batas atas (tight) serta nol-awal (leading_zero).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu merancang fungsi rekursif Digit DP untuk menghitung banyaknya bilangan bulat di [L, R] yang memenuhi properti jumlah atau pola digit.</p>
<h4>Poin bahasan</h4><ul><li>Dekomposisi rentang: hitung F(R) - F(L-1) agar hanya perlu memeriksa satu batas atas (atau memproses string digit langsung).</li><li>Parameter kunci state: pos (indeks digit), tight (apakah prefiks masih menempel pada batas atas R), leading_zero (opsional), dan state agregat (misal jumlah digit).</li><li>Mengapa hasil memoization hanya disimpan (atau dipisahkan) saat tight == False untuk penggunaan ulang lintas prefiks.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Digit DP menghitung banyaknya bilangan x ∈ [0, N] yang memenuhi predikat P(x) dengan membangun digit x dari posisi paling signifikan ke paling tidak signifikan dalam O(D · S · B), di mana D adalah panjang digit, S jumlah state properti, dan B basis (10).</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk batas N dengan digit d[0..D-1]: limit = (tight ? d[pos] : 9). Transisi: ans = ∑_{dig=0}^{limit} solve(pos + 1, tight and (dig == limit), update_state(state, dig)). Basis: saat pos == D, kembalikan 1 jika state valid, selain itu 0.</p>
<h4>Contoh &amp; latihan</h4><p>Hitung bilangan di [1, 25] berjumlah digit genap. F(25): jika digit awal 0 (tight=0), digit kedua ∈ {0,2,4,6,8} (4 positif); jika 1 (tight=0), digit kedua ∈ {1,3,5,7,9} (5); jika 2 (tight=1), digit kedua ∈ {0,2,4} (3). Total F(25) tanpa 0 = 4+5+3 = 12. Uji: Verifikasi ke-12 bilangan itu manual.</p>
<h4>Batas Cakupan</h4><p>Fokus pada penghitungan berbasis basis-10 atau biner; sifat teori bilangan modular besar seperti Sieve of Eratosthenes di luar cakupan.</p>
<h4>Keterkaitan</h4><p>Menyambung pola transisi posisi dari 15.C ke dekomposisi digit bilangan besar, lalu beralih ke transisi berpeluang pada 15.E. Sumber: Halim dkk., Competitive Programming 4 (2020) Bab 9; Laaksonen, Competitive Programmer's Handbook (2018) Bab 7.</p>
<h4>Kesalahan umum</h4><p>Memakai tabel memoization serupa untuk tight == True dan tight == False tanpa membedakan kunci, hingga batas angka N bocor ke submasalah bebas.</p>
</details>
<details>
<summary><h3>E. Probability dan Expected Value DP pada Graf Asiklik (Markov DAG)</h3></summary>
<p><strong>Catatan:</strong> Menghitung peluang dan nilai harapan langkah lewat ekspektasi linier dan evaluasi mundur pada graf proses stokastik asiklik.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu memformulasikan relasi ekspektasi mundur E[u] = 1 + ∑ p(u,v)·E[v] dan membedakan arah evaluasi peluang vs ekspektasi.</p>
<h4>Poin bahasan</h4><ul><li>Peluang P[v] umumnya dihitung maju (top-down/topological) dari awal, sementara nilai harapan E[u] dihitung mundur dari target.</li><li>Linearitas ekspektasi membuat pemecahan biaya langkah menjadi 1 + rata-rata berbobot ekspektasi state selanjutnya.</li><li>Pencegahan siklus (self-loop) dengan isolasi aljabar: E[u] = c + p·E[u] + ... → (1-p)·E[u] = c + ....</li></ul>
<h4>Definisi &amp; notasi</h4><p>Pada rantai Markov asiklik dengan himpunan state V dan peluang transisi P(u → v), nilai harapan biaya dari state u ke himpunan terminal T memenuhi persamaan Bellman stokastik E[u] = cost(u) + ∑_v P(u → v)·E[v].</p>
<h4>Rumus &amp; prosedur</h4><p>Basis terminal: E[t] = 0 untuk t ∈ T. Transisi mundur dalam urutan topologis terbalik: E[u] = ∑_v P(u → v)·(w(u, v) + E[v]). Untuk self-loop berpeluang p kembali ke u dengan biaya 1 langkah: E[u] = (1 + ∑_{v ≠ u} P(u → v)·E[v]) / (1 - p).</p>
<h4>Contoh &amp; latihan</h4><p>Berapa harapan lemparan dadu adil 6-sisi sampai mendapat total poin ≥ 2 (lempar berhenti begitu ≥ 2)? State: jumlah poin saat ini s ∈ {0, 1}, terminal s ≥ 2 punya E=0. Pada s=1: sisi apa pun (1..6) membuat total ≥ 2 dalam 1 lemparan, jadi E[1] = 1. Pada s=0: dapat 1 (peluang 1/6) lanjut ke s=1, dapat 2..6 (peluang 5/6) langsung selesai. Jadi E[0] = 1 + (1/6)·E[1] + (5/6)·0 = 1 + 1/6 = 7/6 ≈ 1.167 lemparan. Uji: Hitung E[0] untuk target total ≥ 3.</p>
<h4>Batas Cakupan</h4><p>Fokus pada rantai Markov DAG dan self-loop sederhana; sistem persamaan linier siklik penuh butuh Eliminasi Gaussian atau iterasi nilai MDP.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 15 dengan memperluas transisi deterministik menjadi transisi stokastik, mempersiapkan jalur terpendek graf umum di Bab 16. Sumber: Cormen dkk., Intro. Algorithms Ed. 4 (2022) Lampiran C &amp; §5.2; Ross, Introduction to Probability Models Ed. 12 (2019, Academic Press) Bab 4.</p>
<h4>Kesalahan umum</h4><p>Mencoba menghitung E[u] secara maju dari awal tanpa mengalikan setiap jalur dengan probabilitasnya, yang gagal saat dua jalur bertemu di state serupa.</p>
</details>
</details>
<details>
<summary><h2>Bab 16: Dynamic Programming pada Graf Berbobot dan Jalur Terpendek</h2></summary>
<p><strong>Catatan:</strong> Menghubungkan paradigma Dynamic Programming dengan algoritma jalur terpendek pada graf: urutan topologis DAG, relaksasi k sisi Bellman-Ford, deteksi siklus negatif, dan pemrograman dinamis semua pasangan Floyd-Warshall.</p>
<details>
<summary><h3>A. Longest dan Shortest Path pada DAG dalam O(V + E)</h3></summary>
<p><strong>Catatan:</strong> Memanfaatkan sifat bebas-siklus pada Directed Acyclic Graph untuk mengeksekusi relaksasi DP satu lintasan secara linear.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu menyusun urutan topologis (Kahn/DFS) dan merumuskan relasi DP jalur terpanjang maupun terpendek pada DAG.</p>
<h4>Poin bahasan</h4><ul><li>Setiap masalah DP tanpa siklus adalah pencarian jalur terpendek atau terpanjang pada DAG ketergantungan state.</li><li>Urutan topologis memastikan semua pendahulu u sudah final sebelum memproses relaksasi sisi u → v.</li><li>Mengapa Longest Path pada graf umum adalah NP-hard, tetapi pada DAG dapat diselesaikan dalam O(V + E).</li></ul>
<h4>Definisi &amp; notasi</h4><p>Pada graf berarah tak-bersiklus G = (V, E) dengan bobot sisi w(u, v) ∈ ℝ (boleh negatif), DAG Shortest Path (atau Longest Path) mencari bobot lintasan ekstremum dari sumber s ke setiap simpul v.</p>
<h4>Rumus &amp; prosedur</h4><p>Inisialisasi dist[s] = 0 dan dist[u] = ∞ (atau -∞ untuk longest path) bagi u ≠ s. Iterasi u menurut urutan topologis: untuk setiap sisi keluar (u, v) ∈ E, perbarui dist[v] = min(dist[v], dist[u] + w(u, v)).</p>
<h4>Contoh &amp; latihan</h4><p>DAG 4 simpul urutan topologis A, B, C, D dengan sisi A→B(5), A→C(2), C→B(1), B→D(4), C→D(10) dari sumber A. Awal: dist=[0, ∞, ∞, ∞]. Proses A: dist[B]=5, dist[C]=2. Proses C (sebelum B!): dist[B]=min(5, 2+1)=3, dist[D]=2+10=12. Proses B: dist[D]=min(12, 3+4)=7. Jarak terpendek akhir: [0, 3, 2, 7]. Uji: Hitung jalur terpanjang dari A ke D pada DAG serupa.</p>
<h4>Batas Cakupan</h4><p>Fokus pada graf berarah asiklik; algoritma graf berbasis priority queue (Dijkstra) dan graf umum ada di Buku 11.</p>
<h4>Keterkaitan</h4><p>Menjembatani struktur asiklik Bab 15.E ke algoritma graf berarah, lalu diperluas ke graf bersiklus lewat penambahan dimensi langkah k pada 16.B. Sumber: Dasgupta dkk., Algorithms (2008) §6.1; Cormen dkk., Intro. Algorithms Ed. 4 (2022) §22.2.</p>
<h4>Kesalahan umum</h4><p>Menjalankan relaksasi sebelum urutan topologis selesai atau langsung memakai BFS biasa, hingga jalur tidak langsung dengan bobot lebih kecil terlewat.</p>
</details>
<details>
<summary><h3>B. Bellman-Ford sebagai DP atas Jumlah Sisi k (Kleinberg & Tardos §6.8)</h3></summary>
<p><strong>Catatan:</strong> Memecah potensi siklus pada graf umum dengan menambahkan dimensi panjang lintasan maksimal k sisi agar graf keadaan kembali asiklik.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu menurunkan algoritma Bellman-Ford dari rekurensi DP dua dimensi OPT(i, v) hingga kompresi ruang 1D.</p>
<h4>Poin bahasan</h4><ul><li>State OPT(i, v): biaya lintasan terpendek dari s ke v (atau dari v ke t) yang memakai paling banyak i sisi.</li><li>Karena lintasan sederhana maksimal memakai V - 1 sisi, iterasi berhenti pada i = V - 1 selama tidak ada siklus negatif.</li><li>Kompresi ruang ke larik 1D dist[v] dengan relaksasi semua E sisi sebanyak V - 1 kali.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Algoritma Bellman-Ford adalah aplikasi Dynamic Programming berlapis atas panjang sisi i ∈ [0..V-1] yang menghitung jalur terpendek satu sumber pada graf berbobot sembarang (termasuk sisi negatif).</p>
<h4>Rumus &amp; prosedur</h4><p>Basis: OPT(0, s) = 0 dan OPT(0, v) = ∞ (v ≠ s). Rekurensi: OPT(i, v) = min(OPT(i-1, v), min_{(u, v) ∈ E} (OPT(i-1, u) + w(u, v))). Kompleksitas O(V·E) dan ruang O(V) setelah kompresi.</p>
<h4>Contoh &amp; latihan</h4><p>Graf 4 simpul s=0, sisi 0→1(4), 0→2(5), 2→1(-3), 1→3(2). i=0: dist=[0, ∞, ∞, ∞]. i=1: dist=[0, 4, 5, ∞]. i=2: sisi 2→1(-3) memberi dist[1] = min(4, 5-3) = 2; sisi 1→3(2) memberi dist[3]=4 (atau 6 jika urutan 1→3 lebih dulu). i=3: dist=[0, 2, 5, 4] konvergen. Uji: Mengapa satu fase relaksasi tambahan bisa langsung mendeteksi siklus negatif?</p>
<h4>Batas Cakupan</h4><p>Fokus pada sisi berarah tunggal tanpa optimasi antrean SPFA terperinci; rute jaringan terdistribusi Distance-Vector (K&T §6.9) hanya dirujuk konsepnya.</p>
<h4>Keterkaitan</h4><p>Mengatasi keterbatasan graf asiklik 16.A dengan dimensi langkah i, yang langsung dipakai untuk pembatasan hop dan siklus negatif di 16.C. Sumber: Kleinberg & Tardos, Algorithm Design (2005) §6.8; Cormen dkk., Intro. Algorithms Ed. 4 (2022) §22.1.</p>
<h4>Kesalahan umum</h4><p>Menggunakan pembaruan in-place ketika soal justru membatasi jumlah sisi tepat atau maksimal K (seperti 16.C), yang memicu panjang lintasan melebihi K dalam satu iterasi.</p>
</details>
<details>
<summary><h3>C. Siklus Negatif dan Cheapest Flights Within K Stops (K&T §6.10)</h3></summary>
<p><strong>Catatan:</strong> Memanfaatkan iterasi ke-V Bellman-Ford untuk mendeteksi siklus berbobot negatif serta menerapkan tabel 2-baris pada batas pemberhentian K.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu memisahkan larik prev dan curr saat membatasi jumlah transit serta mengidentifikasi simpul yang terpengaruh siklus negatif.</p>
<h4>Poin bahasan</h4><ul><li>Deteksi siklus negatif: jika masih terjadi relaksasi pada iterasi ke-V, terdapat siklus berbobot negatif yang dapat dicapai dari sumber.</li><li>Pada Cheapest Flights Within K Stops, batasan K pemberhentian setara dengan maksimal K+1 sisi, wajib memakai salinan larik prev agar tidak melampaui kuota sisi dalam satu putaran.</li><li>Konsep pengubahan masalah perkalian nilai tukar mata uang menjadi penjumlahan -log(rate) untuk mendeteksi peluang arbitrase.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Siklus negatif adalah lintasan tertutup C dengan total bobot ∑_{e ∈ C} w(e) &lt; 0; K-Stop Shortest Path meminimalkan biaya dari sumber ke tujuan dengan panjang lintasan ≤ K + 1 sisi.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk K stops: inisialisasi dist[src] = 0. Ulangi K + 1 kali: salin tmp = dist[:]; untuk setiap penerbangan (u, v, w): jika dist[u] ≠ ∞, perbarui tmp[v] = min(tmp[v], dist[u] + w); lalu set dist = tmp.</p>
<h4>Contoh &amp; latihan</h4><p>3 kota (0, 1, 2), penerbangan 0→1(100), 1→2(100), 0→2(500), cari biaya termurah 0→2 dengan K = 0 transit (maks 1 sisi). Putaran 1 (i=1): dari dist=[0, ∞, ∞], tmp[1]=100, tmp[2]=500 → dist=[0, 100, 500]. Berhenti sebab K+1 = 1 putaran! Hasil: 500 (bukan 200 yang butuh 1 transit). Jika K = 1 (2 putaran): putaran 2 memberi tmp[2] = min(500, 100+100) = 200. Uji: Tunjukkan apa yang terjadi jika loop memakai dist[u] langsung tanpa tmp pada K = 0.</p>
<h4>Batas Cakupan</h4><p>Fokus pada Bellman-Ford terpotong dan deteksi siklus; ekstraksi anggota siklus dengan Johnson's Algorithm atau SPFA ada di Buku 11.</p>
<h4>Keterkaitan</h4><p>Menerapkan langsung persamaan DP Bellman-Ford 16.B pada batasan hop K dan deteksi siklus, sebelum beranjak ke semua pasangan simpul di 16.D. Sumber: Kleinberg & Tardos, Algorithm Design (2005) §6.10; Sedgewick & Wayne, Algorithms Ed. 4 (2011) §4.4.</p>
<h4>Kesalahan umum</h4><p>Memakai larik dist serupa untuk membaca dan menulis dalam satu iterasi K-stops, hingga jalur berantai panjang ikut terbaca pada putaran serupa.</p>
</details>
<details>
<summary><h3>D. Floyd-Warshall sebagai DP Semua Pasangan Simpul (CLRS §23.2)</h3></summary>
<p><strong>Catatan:</strong> Menghitung lintasan terpendek semua pasangan (i, j) dalam O(V³) dengan membatasi himpunan simpul perantara pada {1..k}.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu menurunkan relasi DP Floyd-Warshall dan menjelaskan mengapa indeks perantara k wajib berada pada loop paling luar.</p>
<h4>Poin bahasan</h4><ul><li>State d^{(k)}[i][j]: bobot lintasan terpendek dari i ke j yang semua simpul perantaranya berasal dari {1..k}.</li><li>Keputusan biner pada tahap k: lintasan terpendek tidak melewati k (d^{(k-1)}[i][j]) atau melewati k tepat sekali (d^{(k-1)}[i][k] + d^{(k-1)}[k][j]).</li><li>Kompresi ruang ke matriks 2D in-place valid selama k berada di loop terluar dan tidak ada siklus negatif.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Algoritma Floyd-Warshall menyelesaikan All-Pairs Shortest Paths (APSP) pada graf berbobot berarah/tak-berarah tanpa siklus negatif dalam waktu O(V³) dan ruang O(V²).</p>
<h4>Rumus &amp; prosedur</h4><p>Basis d[i][i] = 0, d[i][j] = w(i, j) jika ada sisi, selain itu ∞. Untuk k = 1..V: untuk i = 1..V: untuk j = 1..V: d[i][j] = min(d[i][j], d[i][k] + d[k][j]). Siklus negatif terdeteksi jika setelah selesai ada d[i][i] &lt; 0.</p>
<h4>Contoh &amp; latihan</h4><p>Graf 3 simpul (1, 2, 3) dengan d[1][2]=3, d[2][3]=2, d[1][3]=10 (lainnya ∞, diagonal 0). k=1: tidak ada jalur masuk ke 1. k=2: d[1][3] = min(10, d[1][2] + d[2][3]) = min(10, 3+2) = 5! k=3: tidak ada perbaikan lagi. Matriks akhir memberi jarak 1→3 = 5. Uji: Apa yang terjadi jika loop ditulis urut i, j, k pada graf itu?</p>
<h4>Batas Cakupan</h4><p>Fokus pada graf padat berukuran V ≤ 500; graf jarang besar memakai Johnson's Algorithm (Dijkstra berulang) di Buku 11.</p>
<h4>Keterkaitan</h4><p>Menyempurnakan DP graf dari satu sumber 16.C ke semua pasangan simpul, sekaligus merangkum batas wewenang atas Buku 11 pada 16.E. Sumber: Cormen dkk., Intro. Algorithms Ed. 4 (2022) §23.2; Dasgupta dkk., Algorithms (2008) §6.6.</p>
<h4>Kesalahan umum</h4><p>Menempatkan loop k di paling dalam (urutan i, j, k), yang membuat subjalur i→k dan k→j belum memakai perantara sebelum k.</p>
</details>
<details>
<summary><h3>E. Batas Paradigma Graf: DP Jalur Terpendek vs Dijkstra, MST, dan Max-Flow</h3></summary>
<p><strong>Catatan:</strong> Menetapkan garis pemisah yang tegas antara algoritma graf berbasis Dynamic Programming (Buku 08) dan algoritma graf berbasis Greedy serta aliran jaringan (Buku 09 dan Buku 11).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu memilih paradigma tepat (DP Bellman-Ford/Floyd-Warshall vs Greedy Dijkstra/Prim vs Ford-Fulkerson) berbasis sifat bobot dan topologi graf.</p>
<h4>Poin bahasan</h4><ul><li>Dijkstra adalah algoritma Greedy (memilih simpul terdekat yang belum final secara permanen) yang gagal pada sisi negatif, sementara Bellman-Ford adalah DP.</li><li>Minimum Spanning Tree (Kruskal/Prim) mengoptimalkan konektivitas global secara Greedy lewat properti potongan (cut property), ada di Buku 09/11.</li><li>Masalah aliran jaringan (Max-Flow, Min-Cut, Bipartite Matching besar) memakai augmenting paths dan residual graph di Buku 11.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Pemetaan batas paradigma graf membedakan kelas masalah graf yang membutuhkan tabel DP berlapis (sisi negatif, K-stops, bitmask TSP, DAG DP) dari kelas graf yang diselesaikan dengan pilihan lokal Greedy atau jaringan residu.</p>
<h4>Rumus &amp; prosedur</h4><p>Kriteria keputusan cepat: DAG atau batasan langkah/state eksplisit → DP O(V+E) atau O(V·E); semua bobot ≥ 0 tanpa batasan hop → Dijkstra O((V+E) log V); semua pasangan padat → Floyd-Warshall O(V³); kapasitas aliran → Max-Flow.</p>
<h4>Contoh &amp; latihan</h4><p>3 kasus: (1) Jalan raya tol positif (10^5 simpul) → Dijkstra (Buku 11). (2) Kurs valuta berbobot negatif maks 3 konversi → Bellman-Ford DP (16.C). (3) Tur 12 gudang → TSP Bitmask DP (14.B). Uji: Tentukan paradigma untuk bottleneck path.</p>
<h4>Batas Cakupan</h4><p>Fokus pada peta keputusan pemilihan paradigma; implementasi detail heap Dijkstra, Union-Find Kruskal, dan Dinic Max-Flow menjadi fokus Buku 11.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 16 dengan memperjelas batas antara Buku 08 dan Buku 09/11, sebelum masuk ke teknik optimasi kompleksitas DP tingkat lanjut di Bab 17. Sumber: Kleinberg & Tardos, Algorithm Design (2005) §4.4 &amp; §6.8; Cormen dkk., Intro. Algorithms Ed. 4 (2022) §22–§24.</p>
<h4>Kesalahan umum</h4><p>Memaksakan Dijkstra pada graf yang memiliki sisi negatif hanya sebab lebih cepat, yang memberi jalur salah sebab simpul sudah ditandai final terlalu dini.</p>
</details>
</details>
<details>
<summary><h2>Bab 17: Optimasi Lanjutan Dynamic Programming</h2></summary>
<p><strong>Catatan:</strong> Memangkas kompleksitas waktu DP dari O(n²) atau O(n³) menjadi O(n), O(n log n), atau O(n²) lewat Monotonic Queue, Convex Hull Trick, Li Chao Tree, Knuth's Optimization, dan Divide & Conquer Optimization.</p>
<details>
<summary><h3>A. Monotonic Queue (Sliding Window) Optimization pada DP 1D</h3></summary>
<p><strong>Catatan:</strong> Mempertahankan kandidat transisi optimal dalam struktur deque monoton untuk menurunkan kompleksitas DP jendela geser dari O(n·W) menjadi O(n).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu mengenali bentuk rekurensi jendela [i-W, i-1] dan mengimplementasikan deque monoton amortisasi O(1) per langkah.</p>
<h4>Poin bahasan</h4><ul><li>Bentuk kanonik: dp[i] = cost[i] + min_{i-W ≤ j &lt; i} (dp[j] + f(j)), dengan fungsi biaya f(j) independen dari i.</li><li>Dua aturan deque: buang elemen kedaluwarsa dari depan (j &lt; i - W) dan buang elemen yang lebih buruk dari belakang sebelum push.</li><li>Aplikasi pada Bounded Knapsack (Bab 7.C) untuk mengelompokkan sisa modulo w_i.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Monotonic Queue DP Optimization memakai double-ended queue (deque) terurut untuk melacak nilai ekstremum dari jendela geser berukuran W hingga setiap indeks masuk dan keluar deque paling banyak sekali.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk dp[i] = A[i] + min_{max(0, i-W) ≤ j &lt; i} dp[j]: sebelum menghitung i, keluarkan front jika q.front() &lt; i - W; ambil dp[i] = A[i] + dp[q.front()]; sebelum memasukkan i, selama dp[q.back()] ≥ dp[i], keluarkan back; lalu push_back(i). Kompleksitas O(n).</p>
<h4>Contoh &amp; latihan</h4><p>Larik biaya lompat A = [0, 10, 5, 20, 4, 8] dengan jangkauan maks W = 2, dp[0]=0. Deque: [0]. i=1: dp[1]=10, deque [0,1]. i=2: dp[2]=5; buang 1 (10 ≥ 5), 0 tetap (&lt; 5), deque [0,2]. i=3: 0 kedaluwarsa (&lt; 1), front=2 → dp[3]=20+5=25, deque [2,3]. i=4: front=2 → dp[4]=4+5=9; buang 3 (25 ≥ 9), deque [2,4]. i=5: buang 2 (&lt; 3), front=4 → dp[5]=8+9=17. Uji: Verifikasi hasil dengan brute force O(nW).</p>
<h4>Batas Cakupan</h4><p>Fokus pada transisi yang suku j-nya tidak dikalikan dengan suku i (bentuk linier terpisah); suku perkalian silang a[i]·b[j] ditangani oleh CHT pada 17.B.</p>
<h4>Keterkaitan</h4><p>Menggenapi optimasi Bounded Knapsack dari Bab 7.C menjadi pola umum O(n), lalu memperluas ke suku perkalian silang i·j di 17.B. Sumber: Laaksonen, Competitive Programmer's Handbook (2018) Bab 8; Halim dkk., Competitive Programming 4 (2020) Bab 9.</p>
<h4>Kesalahan umum</h4><p>Menghapus elemen dari belakang deque berbasis nilai indeks alih-alih nilai fungsi evaluasi dp[j], atau lupa membuang elemen kedaluwarsa di depan deque.</p>
</details>
<details>
<summary><h3>B. Convex Hull Trick (CHT) Monoton O(n)</h3></summary>
<p><strong>Catatan:</strong> Memodelkan transisi DP berbentuk m_j·x_i + c_j sebagai amplop bawah (atau atas) himpunan garis linier ketika gradien dan titik kueri terurut monoton.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu memfaktorisasi rekurensi kuadratik menjadi fungsi garis y = m_j·x + c_j dan menerapkan uji perpotongan tiga garis pada deque.</p>
<h4>Poin bahasan</h4><ul><li>Bentuk standar CHT: dp[i] = min_{j &lt; i} (b[j]·a[i] + dp[j]) + const[i], dipandang sebagai evaluasi x = a[i] pada garis (m = b[j], c = dp[j]).</li><li>Syarat CHT Monoton O(n): gradien m_j terurut (turun untuk minimum) dan titik kueri x_i terurut (naik).</li><li>Uji dominasi (eliminasi) garis tengah l_2 antara l_1 dan l_3: perpotongan (l_1, l_3) berada di sebelah kiri perpotongan (l_1, l_2).</li></ul>
<h4>Definisi &amp; notasi</h4><p>Convex Hull Trick (CHT) adalah teknik geometri komputasional yang mempertahankan amplop konveks dari himpunan garis y = m_j·x + c_j hingga nilai minimum/maksimum pada x_i dapat dicari dalam O(1) amortisasi (jika monoton) atau O(log n).</p>
<h4>Rumus &amp; prosedur</h4><p>Diberikan tiga garis dengan gradien m_1 &gt; m_2 &gt; m_3, garis tengah l_2 tidak pernah optimal jika titik potong x(l_1, l_3) ≤ x(l_1, l_2), yaitu (c_3 - c_1)/(m_1 - m_3) ≤ (c_2 - c_1)/(m_1 - m_2) — ditulis memakai perkalian silang (c_3 - c_1)·(m_1 - m_2) ≤ (c_2 - c_1)·(m_1 - m_3) untuk menghindari pembagian float.</p>
<h4>Contoh &amp; latihan</h4><p>Misalkan dua garis sudah ada: l_1: y = -2x + 10 dan l_2: y = -4x + 14 (titik potong di x = (14-10)/(-2+4) = 2). Datang garis baru l_3: y = -6x + 16. Cek potong (l_1, l_3): (16-10)/(-2+6) = 1.5 ≤ 2! Artinya sebelum x=2, l_3 sudah lebih rendah dari l_1 dan l_2, hingga l_2 tidak pernah menjadi minimum dan wajib dibuang dari amplop. Kueri x = 3 langsung mengevaluasi l_3(-6·3 + 16 = -2). Uji: Terapkan CHT pada biaya pemotongan tiang dengan biaya m_j·a_i.</p>
<h4>Batas Cakupan</h4><p>Fokus pada garis dengan gradien dan kueri monoton; kasus non-monoton diselesaikan dengan Li Chao Tree pada 17.C.</p>
<h4>Keterkaitan</h4><p>Menyelesaikan suku perkalian silang yang tidak tertangani oleh Monotonic Queue 17.A, sebelum menggeneralisasi CHT ke urutan acak di 17.C. Sumber: Laaksonen, Competitive Programmer's Handbook (2018) Bab 30; Halim dkk., Competitive Programming 4 (2020) Bab 9.</p>
<h4>Kesalahan umum</h4><p>Melakukan perkalian silang uji garis memakai tipe integer 32-bit yang meluap (overflow) saat selisih c dan m bernilai 10^9.</p>
</details>
<details>
<summary><h3>C. Li Chao Tree untuk Convex Hull Trick Non-Monoton</h3></summary>
<p><strong>Catatan:</strong> Memakai segment tree implisit berbasis nilai x untuk menyisipkan dan mengueri garis y = m·x + c dalam urutan sembarang dalam waktu O(log C) per operasi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu membangun operasi insert dan query pada Li Chao Tree ketika gradien maupun titik kueri tidak terurut.</p>
<h4>Poin bahasan</h4><ul><li>Setiap simpul segment tree pada rentang [L, R] menyimpan tepat satu garis yang optimal di titik tengah mid = (L + R) / 2.</li><li>Saat menyisipkan garis baru pada simpul, garis yang menang di mid disimpan di simpul ini, dan garis yang kalah diteruskan ke setengah rentang tempat gradiennya mungkin menyalip.</li><li>Kompleksitas O(log C) untuk rentang koordinat [-C, C] tanpa manipulasi struktur set/multiset yang rawan kesalahan.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Li Chao Tree adalah varian segment tree yang menyimpan garis (atau fungsi yang berpotongan maksimal satu kali) di tiap segmen rentang [L, R] untuk menjawab kueri nilai ekstremum pada sembarang x dalam O(log C).</p>
<h4>Rumus &amp; prosedur</h4><p>Pada simpul [L, R] dengan garis tersimpan g dan garis baru f (untuk minimasi): jika f(mid) &lt; g(mid), tukar f dan g. Jika L == R berhenti; jika f(L) &lt; g(L) sisipkan f ke anak kiri [L, mid]; jika f(R) &lt; g(R) sisipkan f ke anak kanan [mid+1, R]. Kueri x mengembalikan min(g(x), query_anak(x)).</p>
<h4>Contoh &amp; latihan</h4><p>Rentang x ∈ [0, 8], mid = 4. Garis g: y = 2x + 1 (di mid=4 bernilai 9, di 0 bernilai 1, di 8 bernilai 17). Sisipkan f: y = -x + 10 (di mid=4 bernilai 6 &lt; 9). Tukar hingga g baru = f (-x+10), dan garis lama (+2x+1) dikirim ke anak kiri [0, 3] sebab di x=0 nilainya 1 &lt; 10 (di kanan x=8 nilainya 17 &gt; 2). Kueri x = 1 mengambil min(g(1)=9, anak_kiri(1)=3) = 3! Uji: Lakukan kueri pada x = 6 dan x = 2 pada pohon serupa.</p>
<h4>Batas Cakupan</h4><p>Fokus pada fungsi linier atau fungsi dengan properti tunggal-potong (single-intersection); geometri komputasional umum di luar cakupan.</p>
<h4>Keterkaitan</h4><p>Menghilangkan asumsi monotonitas pada CHT 17.B, lalu beralih ke optimasi DP interval 2D pada 17.D. Sumber: Laaksonen, Competitive Programmer's Handbook (2018) Bab 30; Halim dkk., Competitive Programming 4 (2020) Bab 9.</p>
<h4>Kesalahan umum</h4><p>Lupa memeriksa kasus L == R sebelum memanggil rekursi anak kiri atau kanan, yang memicu rekursi tak-berhingga.</p>
</details>
<details>
<summary><h3>D. Knuth's Optimization pada Interval DP: O(n³) menjadi O(n²)</h3></summary>
<p><strong>Catatan:</strong> Memanfaatkan sifat monotonitas titik belah optimal opt[i][j-1] ≤ opt[i][j] ≤ opt[i+1][j] ketika fungsi biaya memenuhi pertidaksamaan kuadrangel.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu memverifikasi syarat Quadrangle Inequality dan Monotonicity pada Interval DP untuk memangkas loop k menjadi O(n²) total.</p>
<h4>Poin bahasan</h4><ul><li>Berlaku pada bentuk Interval DP: dp[i][j] = min_{i ≤ k &lt; j} (dp[i][k] + dp[k+1][j]) + cost(i, j).</li><li>Dua syarat cukup (Teorema Yao 1980): cost(a, c) + cost(b, d) ≤ cost(a, d) + cost(b, c) (Quadrangle Inequality) dan cost(b, c) ≤ cost(a, d) untuk a ≤ b ≤ c ≤ d.</li><li>Karena rentang pencarian k menyempit ke [opt[i][j-1], opt[i+1][j]], jumlah total iterasi di semua panjang interval berjumlah teleskopik O(n²).</li></ul>
<h4>Definisi &amp; notasi</h4><p>Knuth's Optimization (Knuth 1971; Yao 1980) adalah teknik optimasi Interval DP yang membatasi ruang pencarian titik belah k pada interval [i, j] ke rentang [opt[i][j-1], opt[i+1][j]], menurunkan waktu dari O(n³) ke O(n²).</p>
<h4>Rumus &amp; prosedur</h4><p>Basis: dp[i][i] = 0 dan opt[i][i] = i. Untuk panjang L = 2..n: untuk i = 1..n-L+1 (j = i+L-1): iterasi k dari opt[i][j-1] hingga opt[i+1][j] (atau min(j-1, opt[i+1][j])); simpan k terbaik sebagai opt[i][j].</p>
<h4>Contoh &amp; latihan</h4><p>Pada Optimal Binary Search Tree (Bab 12.C) dan pemotongan tali/penggabungan batu berbiaya sum(i..j): untuk cost(i, j) = prefix[j] - prefix[i-1], berlaku kesamaan Quadrangle (sum(a..c)+sum(b..d) == sum(a..d)+sum(b..c)) dan monotonitas sebab bobot non-negatif. Jika opt[1][3] = 2 dan opt[2][4] = 3, maka pencarian untuk [1, 4] hanya menguji k ∈ {2, 3} alih-alih {1, 2, 3}. Total operasi untuk n=1000 turun dari ~10^9 menjadi ~10^6! Uji: Cek apakah Matrix-Chain Multiplication memenuhi syarat Knuth (petunjuk: tidak selalu!).</p>
<h4>Batas Cakupan</h4><p>Fokus pada Interval DP yang memenuhi Quadrangle Inequality; Interval DP umum seperti Matrix-Chain tetap membutuhkan algoritma Hu-Shing O(n log n) khusus.</p>
<h4>Keterkaitan</h4><p>Mengoptimalkan Interval DP Bab 12.A–C dari kubik ke kuadratik, dan bersisian dengan teknik penyempitan opt pada partisi 2D di 17.E. Sumber: Knuth (1971), Acta Informatica 1; Yao (1980), SIAM J. Algebraic Discrete Methods 1(4).</p>
<h4>Kesalahan umum</h4><p>Menerapkan Knuth's Optimization secara membabi buta pada Interval DP seperti Matrix-Chain Multiplication tanpa menguji Quadrangle Inequality, yang memberi jawaban suboptimal.</p>
</details>
<details>
<summary><h3>E. Divide and Conquer Optimization pada DP Partisi O(k·n² → k·n log n)</h3></summary>
<p><strong>Catatan:</strong> Memanfaatkan monotonitas titik transisi optimal pada DP partisi berlayer dp[g][i] = min_{j &lt; i} (dp[g-1][j] + cost(j+1, i)) dengan teknik rekursi Divide and Conquer.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu memisahkan lapisan g dari lapisan g-1 dan memanggil prosedur rekursif compute(l, r, optL, optR) dalam waktu O(k·n log n).</p>
<h4>Poin bahasan</h4><ul><li>Syarat: titik optimal opt(g, i) bersifat monoton tak-turun atas i (opt(g, i) ≤ opt(g, i+1)), umumnya dijamin oleh Quadrangle Inequality pada cost(j+1, i).</li><li>Prosedur compute(g, l, r, optL, optR): hitung dp[g][mid] dengan menguji j ∈ [optL, min(mid-1, optR)], temukan opt_mid, lalu rekursi ke kiri [l, mid-1, optL, opt_mid] dan kanan [mid+1, r, opt_mid, optR].</li><li>Batas jelas dengan Buku 07: di Buku 07 D&amp;C memecah masalah mandiri; di sini D&amp;C hanya berfungsi sebagai mesin pencari titik transisi optimal antar-layer tabel DP.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Divide and Conquer DP Optimization menyelesaikan DP partisi 2D dengan g kelompok pada n elemen dalam waktu O(k·n log n) ketika fungsi biaya memenuhi kondisi monotonitas opt(g, i) ≤ opt(g, i+1).</p>
<h4>Rumus &amp; prosedur</h4><p>Pada setiap lapisan g = 1..k, panggil solve(l=1, r=n, optL=0, optR=n-1): mid = (l+r)/2; cari best_j ∈ [optL, min(mid-1, optR)] yang meminimalkan dp[g-1][j] + cost(j+1, mid); lalu panggil solve(l, mid-1, optL, best_j) dan solve(mid+1, r, best_j, optR). Kedalaman rekursi O(log n) dengan total kerja O(n) per tingkat.</p>
<h4>Contoh &amp; latihan</h4><p>Partisi 8 elemen ke 3 sub-larik meminimalkan biaya posisi. Pada layer g=2, jika mid=4 memberi best_j=2, maka i ∈ [1,3] cukup mencari j ∈ [0,2] dan i ∈ [5,8] cukup j ∈ [2,7]. Uji: Buktikan total iterasi per level rekursi dibatasi 2n.</p>
<h4>Batas Cakupan</h4><p>Fokus pada optimasi transisi DP berbasis monotonitas; paradigma Divide and Conquer umum dan Teorema Master ada di Buku 06 dan Buku 07.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 17 dengan menunjukkan sinergi teknik D&amp;C (Buku 07 Bab 18.D) untuk mempercepat tabel DP, sebelum sintesis akhir dan pemilihan paradigma di Bab 18. Sumber: Yao (1982), J. Algorithms 3(3); Laaksonen, Competitive Programmer's Handbook (2018) Bab 8.</p>
<h4>Kesalahan umum</h4><p>Menjalankan optimasi ini pada lapisan serupa secara in-place, padahal semua nilai dp[g-1][*] harus sudah final dan terbaca murni agar urutan evaluasi mid tidak merusak dependensi.</p>
</details>
</details>
<details>
<summary><h2>Bab 18: Sintesis Desain DP, Diagnosis Kesalahan, dan Perbandingan Paradigma</h2></summary>
<p><strong>Catatan:</strong> Merangkum metodologi sistematis perancangan solusi Dynamic Programming dari nol, strategi mengatasi state explosion, teknik pengujian stress-test, serta pohon keputusan memilih DP dibanding paradigma lain.</p>
<details>
<summary><h3>A. Kerangka 5-Langkah Sistematis Desain Solusi Dynamic Programming</h3></summary>
<p><strong>Catatan:</strong> Menyusun alur kerja baku mulai dari identifikasi submasalah, definisi state, perumusan transisi, penentuan basis, hingga analisis kompleksitas dan kompresi ruang.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu menerapkan protokol 5 langkah yang konsisten saat menghadapi soal optimasi atau penghitungan baru tanpa menebak-nebak rumus.</p>
<h4>Poin bahasan</h4><ul><li>Langkah 1: Identifikasi apakah masalah berupa optimasi, penghitungan cara, atau kelayakan berstruktur keputusan sekuensial.</li><li>Langkah 2: Definisikan arti state DP secara verbal dan eksak (apa informasi minimum masa lalu yang menentukan masa depan?).</li><li>Langkah 3: Tulis relasi rekurensi dan uji apakah grafik ketergantungan state bebas siklus (DAG).</li><li>Langkah 4: Tentukan kasus dasar (base case) dan arah evaluasi (top-down vs bottom-up).</li><li>Langkah 5: Verifikasi batas waktu/memori dan terapkan kompresi ruang atau optimasi Bab 17 bila perlu.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Kerangka 5-Langkah Desain DP adalah prosedur terstruktur untuk menerjemahkan spesifikasi masalah verbal menjadi implementasi DP yang terbukti benar dan efisien.</p>
<h4>Rumus &amp; prosedur</h4><p>Kompleksitas = (Jumlah State Terjangkau) × (Biaya Transisi per State) + Biaya Rekonstruksi Jalur. Pastikan nilai (Jumlah State × Biaya Transisi) berada di bawah ~10^7–10^8 operasi per detik.</p>
<h4>Contoh &amp; latihan</h4><p>Partition Array for Maximum Sum pada A = [1, 15, 7, 9, 2, 5, 10], batas blok k = 3: (1) Maksimasi jumlah; (2) dp[i] = jumlah maksimum prefiks i elemen; (3) dp[i] = max_{1≤L≤min(i,k)} (dp[i-L] + L·max(A[i-L..i-1])); (4) dp[0]=0; (5) O(nk) waktu, O(n) ruang. Hitungan: dp[1]=1, dp[2]=30 ([1,15]), dp[3]=45 ([1,15,7]), dp[4]=max(45+9, 30+30, 1+45)=60, dp[5]=63, dp[6]=74, dp[7]=84. Uji: Terapkan 5 langkah pada Minimum Cost Climbing Stairs.</p>
<h4>Batas Cakupan</h4><p>Fokus pada metodologi perancangan DP; teknik pembuktian formal loop invariant dan Teorema Master ada di Buku 06.</p>
<h4>Keterkaitan</h4><p>Mensintesis semua pola Bab 1–17 menjadi alur kerja standar, yang dilanjutkan dengan penanganan ledakan dimensi state pada 18.B. Sumber: Cormen dkk., Intro. Algorithms Ed. 4 (2022) §14.3; Kleinberg & Tardos, Algorithm Design (2005) §6.2.</p>
<h4>Kesalahan umum</h4><p>Langsung menulis loop iterasi i dan j tanpa menuliskan definisi kalimat untuk arti dp[i][j], hingga kondisi batas dan inisialisasi menjadi kabur.</p>
</details>
<details>
<summary><h3>B. Mengatasi State Explosion: Reduksi Dimensi dan Pertukaran State-Nilai</h3></summary>
<p><strong>Catatan:</strong> Menyelamatkan solusi DP yang melebihi batas memori atau waktu dengan membuang variabel redundan, menukar peran nilai dan indeks, atau melakukan kompresi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu menerapkan tiga jurus reduksi state: eliminasi variabel terderivasi, state-value swap, dan meet-in-the-middle / kompresi rolling array.</p>
<h4>Poin bahasan</h4><ul><li>Eliminasi variabel redundan: pada dua pointer atau tugas berurutan, jika indeks i dan j selalu memenuhi i + j = t, cukup simpan dua dari tiga variabel.</li><li>State-Value Swap: tukar kapasitas besar W (10^9) dengan total nilai V (10^4) sebagai indeks state agar kompleksitas bergantung pada ∑v_i.</li><li>Rolling array untuk memangkas dimensi waktu atau langkah pertama dari O(n·M) menjadi O(M).</li></ul>
<h4>Definisi &amp; notasi</h4><p>State Explosion terjadi ketika ruang keadaan hasil perkalian parameter masalah melebihi batas komputasi (misalnya &gt; 10^8 state); reduksi state mengekstrak subhimpunan parameter independen minimal agar DP kembali layak.</p>
<h4>Rumus &amp; prosedur</h4><p>Jika state awal S = (a, b, c) memiliki hubungan deterministik c = f(a, b), maka dimensi turun menjadi S' = (a, b). Jika domain nilai output V jauh lebih kecil dari domain kendala W, ubah fungsi dp(i, W) → nilai menjadi dp(i, V) → min_W.</p>
<h4>Contoh &amp; latihan</h4><p>0/1 Knapsack bobot besar (State-Value Swap): n = 3 barang (w=10^8, v=2), (w=2·10^8, v=3), (w=5·10^7, v=1), W = 2,5·10^8. Simpan dp[v] = bobot minimum untuk nilai tepat v ∈ [0..6]. Awal: dp=[0, ∞, ∞, ∞, ∞, ∞, ∞]. Barang 1: dp[2]=10^8. Barang 2: dp[3]=2·10^8, dp[5]=3·10^8. Barang 3: dp[1]=5·10^7, dp[3]=1,5·10^8, dp[4]=2,5·10^8, dp[6]=3,5·10^8. Nilai maksimum dengan dp[v] ≤ 2,5·10^8 ialah v = 4. Uji: Terapkan reduksi t = r1+c1 pada dua robot di grid.</p>
<h4>Batas Cakupan</h4><p>Fokus pada reduksi aljabar dan pertukaran dimensi DP; teknik aproksimasi polinomial penuh (FPTAS) atau heuristik meta di luar cakupan.</p>
<h4>Keterkaitan</h4><p>Melanjutkan langkah kelima dari kerangka 18.A untuk menaklukkan soal berdimensi tinggi, sebelum verifikasi kebenaran implementasi di 18.C. Sumber: Laaksonen, Competitive Programmer's Handbook (2018) Bab 7; Erickson, Algorithms (2019) Bab 3.</p>
<h4>Kesalahan umum</h4><p>Mengompresi array menjadi 1D rolling array sebelum memastikan urutan iterasi tidak menimpa nilai generasi tadi yang masih dibutuhkan.</p>
</details>
<details>
<summary><h3>C. Pengujian Brute Force Stress Testing vs Memoization (Batas vs Buku 10)</h3></summary>
<p><strong>Catatan:</strong> Memverifikasi kebenaran transisi DP yang rumit dengan membandingkannya acak atas solusi Brute Force / Backtracking berukuran kecil.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu membangun harness stress-testing otomatis untuk menemukan kasus tepi (edge cases) dan memvalidasi state DP.</p>
<h4>Poin bahasan</h4><ul><li>Solusi Brute Force / Backtracking (topik utama Buku 10) lambat namun sangat mudah diyakini kebenarannya pada n ≤ 10.</li><li>Stress test membangkitkan ribuan masukan acak kecil (n = 1..8), membandingkan keluaran Brute Force dengan keluaran DP hingga ditemukan ketidaksesuaian pertama.</li><li>Pemeriksaan konsistensi internal: membandingkan versi Top-Down Memoization atas Bottom-Up Tabulation pada himpunan uji serupa.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Stress Testing adalah teknik pengujian diferensial yang membandingkan implementasi DP cepat atas implementasi Brute Force referensi pada generator kasus uji acak berukuran kecil hingga ditemukan counterexample minimal.</p>
<h4>Rumus &amp; prosedur</h4><p>Siklus verifikasi: untuk iter = 1..10000: bangkitkan input acak X berukuran kecil; hitung ans_bf = brute_force(X) dan ans_dp = dp_solve(X); jika ans_bf ≠ ans_dp, cetak X dan hentikan untuk debugging.</p>
<h4>Contoh &amp; latihan</h4><p>Jika implementasi CHT (17.B) gagal pada n=10^5, jalankan generator acak n=5 koordinat [-10,10] melawan DP O(n²). Stress test segera menangkap kasus gradien kembar (m_1 == m_2) yang memicu pembagian nol. Uji: Buat stress test untuk rolling array 0/1 Knapsack.</p>
<h4>Batas Cakupan</h4><p>Fokus pada penggunaan Brute Force sebagai pembanding uji; desain teknik pemangkasan Backtracking, Branch-and-Bound, dan Constraint Satisfaction ada di Buku 10.</p>
<h4>Keterkaitan</h4><p>Memberikan jaring pengaman praktis bagi solusi kompleks dari 18.A–B sekaligus menegaskan peran komplementer Backtracking Buku 10, sebelum membandingkan keempat paradigma di 18.D. Sumber: Laaksonen, Competitive Programmer's Handbook (2018) Bab 1; Skiena, Algorithm Design Manual Ed. 3 (2020) §1.5.</p>
<h4>Kesalahan umum</h4><p>Hanya menguji solusi DP pada kasus berukuran besar atau contoh soal saja tanpa menguji kasus tepi kecil (n = 0, n = 1, semua elemen negatif/nol, nilai sama).</p>
</details>
<details>
<summary><h3>D. Pohon Keputusan Paradigma: D&amp;C (Buku 07) vs DP (Buku 08) vs Greedy (Buku 09) vs Backtracking (Buku 10)</h3></summary>
<p><strong>Catatan:</strong> Menyusun peta navigasi komprehensif untuk membedakan empat paradigma desain algoritma utama berbasis struktur submasalah dan sifat pilihannya.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu mengklasifikasikan masalah algoritma ke D&C, DP, Greedy, atau Backtracking disertai justifikasi matematisnya.</p>
<h4>Poin bahasan</h4><ul><li>Divide and Conquer (Buku 07): submasalah saling lepas (disjoint), digabung secara rekursif (Merge Sort, Quick Sort, FFT).</li><li>Dynamic Programming (Buku 08): submasalah tumpang tindih (overlapping), perlu tabel memo/tabulasi untuk menghindari hitung ulang.</li><li>Greedy (Buku 09): pilihan terbaik lokal terbukti aman secara global (Exchange Argument / Matroid), tanpa perlu mengevaluasi semua cabang.</li><li>Backtracking (Buku 10): tidak ada struktur tumpang tindih maupun pilihan lokal aman; harus menjelajahi ruang pencarian dengan pemangkasan.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Pohon Keputusan Paradigma adalah matriks klasifikasi yang memetakan properti struktural masalah (keterpisahan submasalah, Greedy-choice property, dan ukuran ruang state) ke paradigma desain algoritma yang optimal.</p>
<h4>Rumus &amp; prosedur</h4><p>Alur uji berurutan: (1) Submasalah saling lepas? → D&amp;C. (2) Pilihan lokal terbaik terbukti tidak pernah perlu dibatalkan? → Greedy. (3) Submasalah tumpang tindih dan ruang state polinomial/terbatas? → DP. (4) Wajib eksplorasi semua permutasi/kombinasi? → Backtracking.</p>
<h4>Contoh &amp; latihan</h4><p>4 kasus: (1) Fractional Knapsack → Greedy (Buku 09). (2) 0/1 Knapsack W=10^4 → DP (Bab 6). (3) 0/1 Knapsack n=40, W=10^12 → Meet-in-the-Middle / Backtracking (Buku 10). (4) Closest Pair 2D → D&amp;C (Buku 07). Uji: Klasifikasikan Coin Change {1,5,10,25} vs {1,3,4}.</p>
<h4>Batas Cakupan</h4><p>Fokus pada perbandingan tingkat arsitektural empat paradigma; bukti matematis Matroid dan algoritma graf lanjut tetap berada di Buku 09, 10, dan 11.</p>
<h4>Keterkaitan</h4><p>Menyambungkan langsung Buku 07 dan Buku 08 sambil memetakan batas wewenang atas Buku 09 dan Buku 10, sebagai pengantar transisi final di 18.E. Sumber: Cormen dkk., Intro. Algorithms Ed. 4 (2022) §14.3 &amp; §15.2; Kleinberg & Tardos, Algorithm Design (2005) §4.1 &amp; §6.2.</p>
<h4>Kesalahan umum</h4><p>Menganggap setiap masalah optimasi pasti bisa diselesaikan dengan Greedy hanya sebab kodenya pendek, atau sebaliknya memakai DP ketika pilihan lokal Greedy sudah terbukti optimal.</p>
</details>
<details>
<summary><h3>E. Transisi Menuju Algoritma Greedy dan Teori Matroid di Buku 09</h3></summary>
<p><strong>Catatan:</strong> Menutup perjalanan Dynamic Programming dengan membuktikan kapan tabel DP runtuh menjadi satu pilihan Greedy dan membuka pintu menuju Buku 09.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu mengenali kondisi khusus (Greedy-choice property) yang menyederhanakan rekurensi DP menjadi keputusan satu arah O(n log n) atau O(n).</p>
<h4>Poin bahasan</h4><ul><li>Interval Scheduling tak-berbobot (semua bobot = 1) menyederhanakan DP Bab 4.A menjadi Greedy pilih waktu selesai paling awal.</li><li>Coin Change kanonik (misal pecahan mata uang standar) membuat pilihan koin terbesar selalu aman, berbeda dari kasus umum Bab 3.</li><li>Exchange Argument sebagai jembatan pembuktian: menukar keputusan solusi optimal apa pun ke pilihan Greedy tanpa menurunkan kualitas.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Reduksi DP ke Greedy terjadi ketika struktur biaya dan kendala menjamin bahwa satu cabang spesifik pada relasi rekurensi DP selalu mendominasi cabang lainnya, hingga evaluasi semua submasalah lain tidak diperlukan.</p>
<h4>Rumus &amp; prosedur</h4><p>Jika pada rekurensi OPT(i) = max_{k ∈ Pilihan(i)} (val(k) + OPT(next(i, k))), selalu terdapat k* yang independen atas isi submasalah sisa hingga OPT(i) = val(k*) + OPT(next(i, k*)), maka kompleksitas turun dari eksplorasi pilihan ke satu jalur tunggal.</p>
<h4>Contoh &amp; latihan</h4><p>Diberikan 4 interval terurut waktu selesai: J1=(2,3), J2=(1,4), J3=(3,5), J4=(0,6). Jika tak-berbobot (semua w_i = 1), p=[0,0,1,0] dan DP Bab 4.A menghitung OPT(1)=1, OPT(2)=1, OPT(3)=1+OPT(1)=2 (pilih J1, J3), OPT(4)=max(1, 2)=2 — identik dengan satu sapuan Greedy earliest finish time! Namun jika bobot diubah menjadi w = [1, 1, 1, 10], DP memberi OPT(4) = 10 (pilih J4) sementara Greedy tetap mengambil {J1, J3} bernilai 2. Pembuktian Exchange Argument dan Matroid menjadi pembuka Buku 09. Uji: Verifikasi di mana Exchange Argument gagal saat w_4 = 10.</p>
<h4>Batas Cakupan</h4><p>Fokus pada titik transisi dari DP ke Greedy; pembahasan lengkap Huffman Coding, Interval Partitioning, Scheduling, dan Teori Matroid menjadi materi utama Buku 09.</p>
<h4>Keterkaitan</h4><p>Menutup Buku 08 dengan menjembatani semua materi Dynamic Programming langsung menuju pembukaan Buku 09 (Algoritma Greedy dan Matroid). Sumber: Cormen dkk., Intro. Algorithms Ed. 4 (2022) §15.1–§15.4; Kleinberg & Tardos, Algorithm Design (2005) §4.1–§4.2.</p>
<h4>Kesalahan umum</h4><p>Menerapkan aturan Greedy yang berhasil pada kasus tak-berbobot (seperti earliest finish time) ke kasus berbobot umum tanpa memeriksa apakah bobot dapat mengalahkan durasi.</p>
</details>
</details>
