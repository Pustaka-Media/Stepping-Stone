<h1>Wawancara Teknis: Dynamic Programming</h1>
<h2>Daftar Bab Buku 24</h2>
<p><strong>Batas Cakupan:</strong> Pola inti wawancara teknis untuk Dynamic Programming (DP): fondasi substruktur optimal &amp; kompresi ruang, 1D DP (House Robber, Decode Ways, LIS), 0/1 Knapsack &amp; Subset Sum, Unbounded Knapsack &amp; Coin Change, Grid 2D DP (Unique Paths, Dungeon Game), String &amp; Dua-Urutan 2D DP (LCS, Edit Distance, Regex), Palindrom &amp; Interval DP (Burst Balloons), State Machine DP (seri Buy and Sell Stock), Tree DP &amp; DAG DP, Bitmask DP wawancara (N ≤ 20), Game Theory &amp; Probabilitas DP, Counting DP, optimasi &amp; rekonstruksi solusi, serta studi kasus industri dan simulasi sprint 45 menit. TIDAK membahas pembuktian teoretis mendalam (Buku 07), pola Array/String/Hash Map non-DP (Buku 22), Backtracking/Graf non-DP (Buku 23), atau DP kompetisi pemrograman tingkat lanjut seperti Digit DP, SOS DP, dan Convex Hull Trick (Buku 25).</p>
<details>
<summary><h2>Bab 1: Fondasi DP Wawancara: Substruktur Optimal & Kerangka 4 Langkah</h2></summary>
<p><strong>Catatan:</strong> Bab pembuka ini membangun intuisi praktis mengenali soal Dynamic Programming dalam 60 detik pertama wawancara, membandingkannya dengan Greedy dan Backtracking, serta merumuskan transisi hingga kompresi ruang.</p>
<details>
<summary><h3>A. Kapan Soal Wawancara Membutuhkan DP vs Greedy vs Backtracking</h3></summary>
<p><strong>Catatan:</strong> Mengenali sinyal bahasa soal dan batasan N mencegah pemborosan waktu mencoba pendekatan Greedy yang keliru.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membedakan soal yang cukup diselesaikan dengan Greedy atau wajib memakai Backtracking maupun Dynamic Programming berdasarkan pertanyaan dan batasan input.</p>
<h4>Poin bahasan</h4>
<ul><li>Sinyal kata kunci DP: nilai optimum (minimum/maksimum), jumlah cara (count ways), atau kelayakan (true/false) dengan pilihan bertahap</li><li>Perbandingan Greedy (pilihan lokal tak pernah dibatalkan) vs DP (semua pilihan relevan dievaluasi dan disimpan)</li><li>Perbandingan Backtracking (mengembalikan semua daftar solusi, N ≤ 20) vs DP (mengembalikan agregat, N bisa 10^3–10^5)</li><li>Contoh penyangkal Greedy klasik pada Coin Change [1, 3, 4] untuk target 6</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Dynamic Programming (DP) adalah metode pemecahan masalah optimasi atau pencacahan dengan memecah masalah menjadi sub-masalah berulang yang hasilnya disimpan agar tidak dihitung ulang.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Aturan cepat: jika pilihan lokal optimal saat ini tidak menjamin solusi global optimal (ada contoh penyangkal kecil N = 3..4) dan output berupa angka/Boolean, gunakan DP; jika output meminta semua daftar kombinasi, gunakan Backtracking (Buku 23).</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada koin [1, 3, 4] dan target 6: pendekatan Greedy memilih koin terbesar 4 lalu 1 + 1 sehingga butuh 3 koin. Sebaliknya, DP mengevaluasi 6 - 3 = 3 (1 koin) sehingga 3 + 3 menghasilkan 2 koin optimal. Latihan: Berikan satu contoh array koin di mana Greedy gagal mencapai jumlah koin minimum untuk target 8.</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada pemilihan paradigma di wawancara; pembuktian formal Matroid untuk Greedy dibahas pada Buku 07 dan Buku 09.</p>
<h4>Keterkaitan</h4>
<p>Membuka Bab 1 sebagai jembatan dari Buku 23 (Backtracking) menuju syarat formal DP pada 1.B. Sumber: Erickson, Algorithms (2019) §3.4; Cormen dkk., Intro. Algorithms Ed. 4 (2022) §14.3.</p>
<h4>Kesalahan umum</h4>
<p>Langsung berasumsi soal koin atau jadwal berbobot bisa diselesaikan dengan Greedy tanpa menguji contoh penyangkal kecil terlebih dahulu.</p>
</details>
<details>
<summary><h3>B. Dua Syarat Mutlak DP: Substruktur Optimal & Submasalah Tumpang Tindih</h3></summary>
<p><strong>Catatan:</strong> DP hanya efektif jika kedua properti ini terpenuhi; tanpa tumpang tindih, masalah cukup diselesaikan dengan Divide & Conquer biasa.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menguji apakah suatu relasi rekursi memiliki substruktur optimal dan submasalah tumpang tindih sebelum membangun tabel DP.</p>
<h4>Poin bahasan</h4>
<ul><li>Substruktur Optimal: solusi optimum masalah besar tersusun dari solusi optimum sub-masalahnya</li><li>Submasalah Tumpang Tindih: pohon rekursi mengunjungi pasangan parameter (state) yang sama berulang kali</li><li>Mengapa Merge Sort punya substruktur optimal tetapi tidak punya tumpang tindih (bukan DP)</li><li>Mengapa Shortest Path bersifat DP sedangkan Longest Simple Path pada graf umum tidak memenuhi substruktur optimal</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Suatu masalah memiliki submasalah tumpang tindih jika jumlah state unik yang muncul pada pohon rekursi berukuran polinomial (misal O(N) atau O(N·W)), jauh lebih kecil dari jumlah panggilan rekursif mentah (eksponensial).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Fibonacci naif T(n) = T(n-1) + T(n-2) memanggil O(2^n) kali, namun himpunan state uniknya hanyalah {0, 1, ..., n} berukuran N + 1 sehingga memoization memangkas waktu menjadi O(N).</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada Fibonacci(5), f(3) dihitung 2 kali dan f(2) dihitung 3 kali (total 15 panggilan). Dengan menyimpan hasil f(0)..f(5), tiap nilai dihitung tepat 1 kali (6 operasi). Latihan: Pada pohon rekursi Fibonacci(6), berapa kali sub-masalah f(3) dipanggil tanpa memoization?</p>
<h4>Batas Cakupan</h4>
<p>Membahas verifikasi konseptual dua properti DP untuk soal wawancara; analisis formal NP-completeness berada di Buku 11.</p>
<h4>Keterkaitan</h4>
<p>Melanjutkan identifikasi masalah dari 1.A sebagai dasar memilih implementasi Top-Down atau Bottom-Up pada 1.C. Sumber: Cormen dkk., Intro. Algorithms Ed. 4 (2022) §14.3; Kleinberg & Tardos, Algorithm Design (2006) §6.2.</p>
<h4>Kesalahan umum</h4>
<p>Mencoba memakai memoization pada masalah yang state-nya bergantung pada seluruh himpunan simpul terlewati pada graf berjumlah N = 100 (state tidak tumpang tindih).</p>
</details>
<details>
<summary><h3>C. Top-Down (Memoization) vs Bottom-Up (Tabulation): Trade-Off di Wawancara</h3></summary>
<p><strong>Catatan:</strong> Kandidat yang mahir tahu kapan menulis rekursi + cache (cepat dan alami) dan kapan beralih ke iterasi tabel (aman dari stack overflow dan bisa dikompresi ruangnya).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membandingkan kelebihan, kekurangan, serta kompleksitas waktu/ruang antara DP Top-Down dan Bottom-Up dalam sesi live coding 45 menit.</p>
<h4>Poin bahasan</h4>
<ul><li>Top-Down (Memoization): menulis relasi rekursi + dict/@lru_cache, hanya menghitung state yang benar-benar terjangkau</li><li>Bottom-Up (Tabulation): mengisi array dp iteratif dari base case ke target, bebas risiko stack overflow</li><li>Keunggulan Top-Down pada ruang state jarang (sparse) atau kondisi transisi bercabang rumit</li><li>Keunggulan Bottom-Up saat pewawancara meminta optimasi ruang ke O(1) atau O(N)</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Memoization mengevaluasi graf ketergantungan state secara malas (lazy) dari atas ke bawah, sedangkan Tabulation mengisi seluruh tabel secara terurut topologis dari base case ke state akhir.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Kompleksitas waktu keduanya umumnya sama: O(jumlah_state × biaya_transisi), namun Top-Down menambah beban O(kedalaman_rekursi) pada call stack serta overhead hash map.</p>
<h4>Contoh &amp; latihan</h4>
<p>Untuk Climbing Stairs N = 10^5 di Python, Top-Down memicu RecursionError karena batas stack ~1000, sedangkan Bottom-Up berjalan lancar dalam O(N) waktu dan dapat dikompresi ke O(1) ruang. Latihan: Sebutkan satu situasi di mana Top-Down Memoization justru lebih cepat daripada Bottom-Up.</p>
<h4>Batas Cakupan</h4>
<p>Menjelaskan perbandingan gaya implementasi; teknik kompresi ruang lanjutan dibahas pada 1.E dan Bab 14.</p>
<h4>Keterkaitan</h4>
<p>Mengikuti verifikasi sifat DP dari 1.B dan membekali strategi implementasi pada kerangka 4 langkah di 1.D. Sumber: Skiena, Algorithm Design Manual Ed. 3 (2020) §10.1; Erickson, Algorithms (2019) §3.3.</p>
<h4>Kesalahan umum</h4>
<p>Menggunakan Python @lru_cache tanpa mengingat bahwa argumen yang di-cache wajib hashable (tuple/int, bukan list) atau lupa membersihkan cache antar-kasus uji jika memakai global dict.</p>
</details>
<details>
<summary><h3>D. Kerangka 4 Langkah Merumuskan DP: State, Transisi, Base Case, & Urutan</h3></summary>
<p><strong>Catatan:</strong> Menghafal kode DP cepat gagal ketika soal dimodifikasi; merumuskan 4 komponen ini membuat solusi lahir sistematis.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menerapkan prosedur 4 langkah baku untuk menurunkan rumus DP yang benar dari deskripsi soal baru.</p>
<h4>Poin bahasan</h4>
<ul><li>Langkah 1 (State): definisikan arti tepat dp[i] atau dp[i][j] dalam satu kalimat Bahasa Indonesia</li><li>Langkah 2 (Transisi): tuliskan hubungan dp[state] terhadap sub-masalah lebih kecil berdasarkan pilihan aksi terakhir</li><li>Langkah 3 (Base Case): tentukan nilai awal di batas kosong (i = 0 atau i &lt; 0) dengan arti semantik konsisten</li><li>Langkah 4 (Urutan Evaluasi & Jawaban): pastikan sub-masalah sudah terisi sebelum state induk dihitung, lalu tunjuk sel jawaban</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>State DP adalah tuple parameter minimal yang merangkum riwayat keputusan masa lalu secara cukup untuk menentukan seluruh keputusan masa depan (sifat Markov).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Contoh penerapan pada Min Cost Climbing Stairs: (1) dp[i] = biaya min mencapai tangga i; (2) dp[i] = cost[i] + min(dp[i-1], dp[i-2]); (3) dp[0]=cost[0], dp[1]=cost[1]; (4) loop i = 2..n-1, hasil min(dp[n-1], dp[n-2]).</p>
<h4>Contoh &amp; latihan</h4>
<p>Untuk cost = [10, 15, 20]: dp[0]=10, dp[1]=15, dp[2]=20 + min(10, 15) = 30. Puncak tangga berada di luar indeks terakhir sehingga hasil = min(dp[1], dp[2]) = min(15, 30) = 15. Latihan: Rumuskan definisi state dp[i] dan base case jika soal meminta jumlah cara mencapai puncak.</p>
<h4>Batas Cakupan</h4>
<p>Berlaku untuk seluruh kelas DP wawancara; contoh konkret tiap pola dirinci pada Bab 2–13.</p>
<h4>Keterkaitan</h4>
<p>Menjadikan perbandingan di 1.C operasional sebelum diterapkan ke teknik kompresi ruang pada 1.E dan 1D DP di Bab 2. Sumber: Kleinberg & Tardos, Algorithm Design (2006) §6.2; Aziz dkk., Elements of Programming Interviews in Python (2016) §16.</p>
<h4>Kesalahan umum</h4>
<p>Menulis rumus transisi sebelum mendefinisikan arti eksak dp[i] (misal bingung apakah dp[i] 'berakhir tepat di i' atau 'terbaik dari 0..i').</p>
</details>
<details>
<summary><h3>E. Teknik Kompresi Ruang: Rolling Array O(1) dan O(N)</h3></summary>
<p><strong>Catatan:</strong> Pertanyaan follow-up paling umum di wawancara DP adalah: 'Bisakah kamu menurunkan pemakaian memorinya dari O(N) menjadi O(1), atau dari O(N·M) menjadi O(M)?'</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mengidentifikasi ketergantungan baris/indeks pada relasi transisi untuk mengompresi tabel DP 1D ke O(1) dan tabel 2D ke 1D.</p>
<h4>Poin bahasan</h4>
<ul><li>Jika dp[i] hanya bergantung pada dp[i-1] dan dp[i-2], cukup simpan dua variabel prev2 dan prev1 (ruang O(1))</li><li>Jika dp[i][j] hanya bergantung pada baris i-1 (atas) dan baris i saat ini (kiri), gunakan array 1D berukuran M</li><li>Aturan arah loop 1D: jika butuh nilai baris lama dp[i-1][j-k], iterasi j MUNDUR; jika butuh baris baru dp[i][j-k], iterasi j MAJU</li><li>Kapan kompresi ruang TIDAK boleh dipakai: saat pewawancara meminta rekonstruksi jalur penuh</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Kompresi ruang (space optimization) menimpa atau menggulir buffer memori DP dengan hanya mempertahankan lapisan ketergantungan aktif.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Kompresi 1D Fibonacci/Climbing Stairs: prev2, prev1 = base0, base1; untuk tiap langkah, cur = f(prev1, prev2), lalu prev2, prev1 = prev1, cur.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada tabel 2D Unique Paths ukuran 1000×1000, memori awal ~4 MB (O(R·C)). Karena dp[r][c] = dp[r-1][c] + dp[r][c-1], satu array row = [1]*C dengan pembaruan maju row[c] += row[c-1] menurunkan ruang menjadi 4 KB (O(C)). Latihan: Jika dp[i][j] bergantung pada dp[i-1][j-1] dan dp[i-1][j], apakah loop j pada array 1D harus maju atau mundur?</p>
<h4>Batas Cakupan</h4>
<p>Menjelaskan prinsip dasar kompresi ruang 1D/2D; kasus khusus Knapsack dan trik variabel prev_diag dibahas lebih rinci di Bab 4, 5, dan 14.</p>
<h4>Keterkaitan</h4>
<p>Menutup Bab 1 sebagai bekal optimasi wajib sebelum mempraktikkan pola 1D DP di Bab 2. Sumber: Laaksonen, Competitive Programmer's Handbook (2018) §7.3–§7.4; Aziz dkk., Elements of Programming Interviews in Python (2016) §16.3.</p>
<h4>Kesalahan umum</h4>
<p>Menimpa nilai row[j-1] terlalu cepat saat masih membutuhkan nilai lamanya dari baris i-1, sehingga terjadi kontaminasi data.</p>
</details>
</details>
<details>
<summary><h2>Bab 2: Pola 1D DP Dasar (Linear Sequence DP)</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas lima soal 1D DP paling populer di wawancara tahap awal hingga menengah, lengkap dengan cara menanganinya dalam ruang O(1).</p>
<details>
<summary><h3>A. Climbing Stairs, Min Cost Climbing Stairs, & Tribonacci</h3></summary>
<p><strong>Catatan:</strong> Varian Fibonacci yang mengajarkan perbedaan antara 'menghitung jumlah cara' (penjumlahan) dan 'meminimalkan biaya' (min).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menurunkan relasi DP 1D untuk masalah langkah 1-atau-2 tangga serta mengompresinya ke ruang O(1).</p>
<h4>Poin bahasan</h4>
<ul><li>Climbing Stairs: dp[i] = dp[i-1] + dp[i-2] dengan dp[0]=1, dp[1]=1</li><li>Min Cost Climbing Stairs: perbedaan mulai dari indeks 0 atau 1, dan lantai puncak di indeks N</li><li>Tribonacci: perluasan ke 3 variabel penggeser (t0, t1, t2)</li><li>Perluasan umum jika langkah yang diizinkan berasal dari himpunan K langkah (mengarah ke Coin Change)</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>DP sekuensial orde-k memiliki state dp[i] yang nilainya ditentukan sepenuhnya oleh k state tepat sebelumnya: dp[i-1], ..., dp[i-k].</p>
<h4>Rumus &amp; prosedur</h4>
<p>Climbing Stairs O(1) ruang: a, b = 1, 1; ulangi n - 1 kali: a, b = b, a + b; return b (untuk n ≥ 1).</p>
<h4>Contoh &amp; latihan</h4>
<p>Untuk n = 5 tangga: awal a=1 (dp[0]), b=1 (dp[1]). Iterasi 1: (1, 2); Iterasi 2: (2, 3); Iterasi 3: (3, 5); Iterasi 4: (5, 8) → hasil 8 cara. Latihan: Hitung biaya minimum Min Cost Climbing Stairs untuk cost = [1, 100, 1, 1, 1, 100, 1, 1, 100, 1].</p>
<h4>Batas Cakupan</h4>
<p>Hanya membahas langkah berurutan tetap (1, 2, 3); optimasi eksponensiasi matriks O(log N) berada di ranah Buku 25.</p>
<h4>Keterkaitan</h4>
<p>Menerapkan kerangka 1.D dan kompresi 1.E pada soal DP paling dasar sebelum masuk ke kendala jarak di 2.B. Sumber: McDowell, Cracking the Coding Interview Ed. 6 (2015) §8.1; Aziz dkk., Elements of Programming Interviews in Python (2016) §16.10.</p>
<h4>Kesalahan umum</h4>
<p>Pada Min Cost Climbing Stairs, mengembalikan dp[n-1] alih-alih min(dp[n-1], dp[n-2]) padahal langkah dari tangga n-2 bisa langsung melompat 2 tingkat ke puncak.</p>
</details>
<details>
<summary><h3>B. House Robber I & II (Kendala Elemen Bersebelahan & Array Melingkar)</h3></summary>
<p><strong>Catatan:</strong> Pola 'ambil atau lewati' (take or skip) untuk memaksimalkan jumlah tanpa memilih dua elemen bertetangga.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menyelesaikan House Robber linear serta memecah masalah array melingkar (House Robber II) menjadi dua sub-masalah linear.</p>
<h4>Poin bahasan</h4>
<ul><li>Relasi pilihan biner di rumah i: rampok i (nums[i] + dp[i-2]) vs lewati i (dp[i-1])</li><li>Implementasi O(1) ruang: rob1, rob2 = 0, 0; new_rob = max(rob1 + n, rob2)</li><li>House Robber II (melingkar): rumah 0 dan rumah N-1 tidak boleh diambil bersamaan</li><li>Solusi bersih: max(rob_linear(nums[:-1]), rob_linear(nums[1:])) dengan kasus khusus len(nums) == 1</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Maximum Weight Independent Set pada graf lintasan adalah himpunan bagian tak bertetangga dengan jumlah bobot maksimum.</p>
<h4>Rumus &amp; prosedur</h4>
<p>rob_linear(arr): rob1 = rob2 = 0; untuk setiap x ∈ arr: temp = max(rob1 + x, rob2); rob1 = rob2; rob2 = temp; kembalikan rob2.</p>
<h4>Contoh &amp; latihan</h4>
<p>House Robber I pada [2, 7, 9, 3, 1]: awal (0, 0) → 2:(0, 2) → 7:(2, 7) → 9:(7, 11) → 3:(11, 11) → 1:(11, 12) → hasil 12 (2 + 9 + 1). Pada House Robber II [2, 3, 2]: max(rob([2,3]), rob([3,2])) = max(3, 3) = 3. Latihan: Hitung hasil House Robber II untuk [1, 2, 3, 1].</p>
<h4>Batas Cakupan</h4>
<p>Khusus array linear dan melingkar; versi struktur pohon biner (House Robber III) dibahas pada Tree DP di Bab 10.B.</p>
<h4>Keterkaitan</h4>
<p>Memperluas 2.A dengan kendala ketetanggaan yang kelak dipakai pada reduksi Delete and Earn di 2.E. Sumber: Erickson, Algorithms (2019) §3.8; Cormen dkk., Intro. Algorithms Ed. 4 (2022) §14.3.</p>
<h4>Kesalahan umum</h4>
<p>Pada House Robber II, lupa menangani kasus len(nums) == 1 sehingga nums[:-1] dan nums[1:] keduanya kosong dan mengembalikan 0 alih-alih nums[0].</p>
</details>
<details>
<summary><h3>C. Decode Ways (Transisi Kondisional 1-Digit vs 2-Digit & Kasus '0')</h3></summary>
<p><strong>Catatan:</strong> Soal klasik yang menguji ketelitian menangani karakter '0' (tidak dapat didekode sendirian dan hanya sah setelah '1' atau '2').</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Merumuskan DP pencacahan cara dekode string angka menjadi huruf 'A'..'Z' dengan validasi segmen 1-digit dan 2-digit.</p>
<h4>Poin bahasan</h4>
<ul><li>Definisi dp[i]: banyaknya cara mendekode prefiks s[:i] sepanjang i karakter</li><li>Syarat cabang 1-digit: jika s[i-1] != '0', tambahkan dp[i-1]</li><li>Syarat cabang 2-digit: jika 10 ≤ int(s[i-2:i]) ≤ 26, tambahkan dp[i-2]</li><li>Base case krusial: dp[0] = 1 (string kosong punya 1 cara) dan s[0] == '0' langsung return 0</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Dekode valid adalah partisi string digit menjadi token sepanjang 1 atau 2 karakter di mana setiap token bernilai bulat dalam rentang [1..26] tanpa leading zero.</p>
<h4>Rumus &amp; prosedur</h4>
<p>dp[0] = 1; dp[1] = 0 jika s[0] == '0' else 1. Untuk i = 2..N: jika s[i-1] ≠ '0', dp[i] += dp[i-1]; jika 10 ≤ int(s[i-2:i]) ≤ 26, dp[i] += dp[i-2].</p>
<h4>Contoh &amp; latihan</h4>
<p>s = '226': dp[0]=1, dp[1]=1 ('2'). i=2 ('2'): 1-digit '2'→+1, 2-digit '22'→+1, dp[2]=2. i=3 ('6'): 1-digit '6'→+dp[2]=2, 2-digit '26'→+dp[1]=1, dp[3]=3 ('BZ','VF','BBF'). Jika s='106': dp=[1,1,1,1]. Latihan: Hitung jumlah cara dekode untuk s = '2101'.</p>
<h4>Batas Cakupan</h4>
<p>Hanya untuk string digit standar '0'..'9'; varian dengan karakter wildcard '*' (Decode Ways II) dibahas di Bab 3.D.</p>
<h4>Keterkaitan</h4>
<p>Menambahkan transisi kondisional pada pola 1D dari 2.A–2.B dan menjadi pengantar partisi string Word Break di 3.A. Sumber: Aziz dkk., Elements of Programming Interviews in Python (2016) §16.7; Skiena, Algorithm Design Manual Ed. 3 (2020) §10.1.</p>
<h4>Kesalahan umum</h4>
<p>Mengizinkan kode '06' dianggap 6 sebagai 2-digit (wajib ≥ 10), atau gagal mengembalikan 0 pada '30' dan '00'.</p>
</details>
<details>
<summary><h3>D. Maximum Subarray (Kadane's Algorithm) & Maximum Product Subarray</h3></summary>
<p><strong>Catatan:</strong> Kadane adalah DP 1D terkompresi O(1) ruang di mana state 'berakhir tepat di indeks i' wajib dijaga agar subarray tetap kontigu.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menurunkan Kadane's Algorithm dari definisi DP dan memperluasnya ke pelacakan pasangan (cur_max, cur_min) untuk perkalian subarray.</p>
<h4>Poin bahasan</h4>
<ul><li>Makna state cur_max: jumlah maksimum subarray yang WAJIB berakhir di indeks i</li><li>Transisi Kadane: cur_max = max(nums[i], cur_max + nums[i]); best = max(best, cur_max)</li><li>Maximum Product Subarray: mengapa angka negatif membalik nilai minimum menjadi maksimum baru</li><li>Pelacakan serentak cur_max dan cur_min pada tiap iterasi dan penanganan angka 0</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Subarray kontigu maksimum mencari pasangan indeks 0 ≤ l ≤ r &lt; N yang memaksimalkan ∑_{k=l..r} nums[k] (atau perkalian ∏ nums[k]).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Kadane: cur = best = nums[0]; untuk x ∈ nums[1:]: cur = max(x, cur + x), best = max(best, cur). Product: cmax, cmin = max(x, x·cmax, x·cmin), min(x, x·cmax_lama, x·cmin).</p>
<h4>Contoh &amp; latihan</h4>
<p>Max Product pada [2, 3, -2, 4]: i=0:(2,2,best=2) → i=1:(6,3,best=6) → i=2:(-2,-12,best=6) → i=3:(4,-48,best=6). Jika ada -2 lagi di i=4: (-2)·(-48) = 96! Latihan: Telusuri (cmax, cmin, best) pada array [-2, 0, -1].</p>
<h4>Batas Cakupan</h4>
<p>Khusus subarray kontigu 1D; variasi circular subarray atau sub-matriks 2D maksimum dibahas pada perluasan Kadane di Buku 22/25.</p>
<h4>Keterkaitan</h4>
<p>Menunjukkan pentingnya definisi state 'berakhir tepat di i' dari 1.D sebelum dipakai kembali pada LIS di 3.B. Sumber: Cormen dkk., Intro. Algorithms Ed. 4 (2022) §4.1 (catatan linear); Aziz dkk., Elements of Programming Interviews in Python (2016) §16.</p>
<h4>Kesalahan umum</h4>
<p>Pada Max Product, menimpa cur_max sebelum menghitung cur_min baru tanpa menyimpan nilai cur_max sebelumnya ke variabel sementara, atau menginisialisasi best = 0 saat semua elemen negatif.</p>
</details>
<details>
<summary><h3>E. Delete and Earn: Reduksi Nilai ke Frekuensi House Robber</h3></summary>
<p><strong>Catatan:</strong> Keterampilan wawancara tingkat lanjut adalah mengenali bahwa soal baru yang tampak asing dapat direduksi menjadi pola klasik House Robber.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mengubah masalah pemilihan angka dengan penalti angka tetangga (x-1 dan x+1) menjadi tabel total poin per nilai lalu menyelesaikannya dengan DP House Robber.</p>
<h4>Poin bahasan</h4>
<ul><li>Mengelompokkan jumlah kemunculan: points[val] += val untuk setiap val ∈ nums</li><li>Mengapa mengambil satu salinan val memungkinkan mengambil semua salinan val tanpa penalti tambahan</li><li>Larangan mengambil val-1 dan val+1 identik persis dengan kendala tetangga House Robber</li><li>Optimasi untuk rentang nilai jarang (sparse) dengan mengurutkan kunci unik dan mengecek key[i] == key[i-1] + 1</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Reduksi masalah memetakan domain input array ke domain nilai terurut V = [v_1, ..., v_k] di mana v_i dan v_j berkonflik jika |v_i - v_j| = 1.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk pendekatan kunci terurut: jika vals[i] == vals[i-1] + 1, temp = max(rob1 + gain[vals[i]], rob2); else temp = rob2 + gain[vals[i]].</p>
<h4>Contoh &amp; latihan</h4>
<p>nums = [2, 2, 3, 3, 3, 4]. Peta poin: {2: 4, 3: 9, 4: 4}. Nilai berurutan [2, 3, 4]: ambil 2 (4) lalu 4 (4) total 8, atau ambil 3 saja total 9 → hasil maksimum = 9. Kompleksitas O(N + M) atau O(N log N). Latihan: Hitung skor maksimum Delete and Earn untuk [3, 4, 2, 2, 4].</p>
<h4>Batas Cakupan</h4>
<p>Mengasumsikan nilai elemen berupa bilangan bulat; jika selisih konflik bersifat umum &gt; 1, gunakan DP indeks terurut dengan Binary Search.</p>
<h4>Keterkaitan</h4>
<p>Menutup Bab 2 dengan mereduksi masalah domain baru ke pola House Robber 2.B sebelum masuk ke 1D DP lanjutan di Bab 3. Sumber: Erickson, Algorithms (2019) §3.8; Laaksonen, Competitive Programmer's Handbook (2018) §7.2.</p>
<h4>Kesalahan umum</h4>
<p>Membuat array berukuran max(nums) padahal nilai maksimum mencapai 10^9 dan hanya ada 10^4 elemen (gunakan sorting kunci unik agar bebas MLE).</p>
</details>
</details>
<details>
<summary><h2>Bab 3: 1D DP Lanjutan & Partisi String / Array</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas masalah di mana transisi dp[i] tidak lagi hanya melihat i-1 atau i-2, melainkan memeriksa seluruh indeks j &lt; i sebelumnya.</p>
<details>
<summary><h3>A. Word Break: Pemotongan String dengan Kamus Hash Set</h3></summary>
<p><strong>Catatan:</strong> Berbeda dari Decode Ways yang panjang tokennya maksimal 2, di sini panjang kata dalam kamus bervariasi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menentukan apakah string S dapat dipecah menjadi urutan kata valid dari wordDict dalam waktu polinomial menggunakan DP.</p>
<h4>Poin bahasan</h4>
<ul><li>Definisi dp[i]: True jika prefiks s[:i] dapat disegmentasi menjadi kata-kata di wordDict</li><li>Transisi: dp[i] = True jika terdapat 0 ≤ j &lt; i sehingga dp[j] True dan s[j:i] ∈ wordSet</li><li>Optimasi batas panjang kata: hanya periksa j dalam rentang [max(0, i - max_len) .. i - 1]</li><li>Alternatif konseptual menggunakan BFS/DFS + memoization pada indeks posisi string</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Segmentasi string valid memecah S[0..N-1] menjadi k substring S[0..i_1-1], ..., S[i_{k-1}..N-1] yang seluruhnya anggota himpunan kamus W.</p>
<h4>Rumus &amp; prosedur</h4>
<p>dp = [False]*(N+1); dp[0] = True. Untuk i = 1..N: untuk j = max(0, i-maxL)..i-1: jika dp[j] dan s[j:i] ∈ wordSet: dp[i] = True; break.</p>
<h4>Contoh &amp; latihan</h4>
<p>s = 'applepenapple', wordDict = ['apple', 'pen']. dp[0]=True; i=5: dp[0] dan 'apple' ∈ dict → dp[5]=True; i=8: dp[5] dan 'pen' ∈ dict → dp[8]=True; i=13: dp[8] dan 'apple' ∈ dict → dp[13]=True. Kompleksitas O(N · L^2). Latihan: Telusuri array dp untuk s = 'catsandog' dengan dict ['cats','dog','sand','and','cat'].</p>
<h4>Batas Cakupan</h4>
<p>Hanya menentukan kelayakan Boolean (Word Break I); menghasilkan semua kalimat segmentasi (Word Break II) memakai Backtracking + Memo pada Buku 23.</p>
<h4>Keterkaitan</h4>
<p>Memperluas pemotongan string tetap 2.C menjadi pemotongan panjang variabel dan menjadi dasar Palindrome Partitioning II di 8.C. Sumber: Erickson, Algorithms (2019) §3.3; Aziz dkk., Elements of Programming Interviews in Python (2016) §16.7.</p>
<h4>Kesalahan umum</h4>
<p>Melakukan pencocokan greedy kata terpendek/terpanjang yang gagal pada kasus seperti 'aaaaaaa' dengan kamus ['aaa', 'aaaa'], atau lupa break setelah dp[i] menjadi True.</p>
</details>
<details>
<summary><h3>B. Longest Increasing Subsequence (LIS): O(N²) DP vs O(N log N) Patience Sorting</h3></summary>
<p><strong>Catatan:</strong> Soal wawancara yang paling sering diikuti pertanyaan: 'Bagaimana mengoptimalkannya dari O(N²) menjadi O(N log N)?'</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mengimplementasikan solusi DP O(N²) standar untuk LIS serta metode tails + Binary Search O(N log N).</p>
<h4>Poin bahasan</h4>
<ul><li>DP O(N²): dp[i] = panjang LIS yang BERAKHIR tepat di nums[i]; dp[i] = 1 + max(dp[j] untuk j &lt; i dengan nums[j] &lt; nums[i])</li><li>Intuisi Patience Sorting: array tails[k] menyimpan nilai terkecil yang mengakhiri LIS berpanjang k + 1</li><li>Menggunakan bisect_left (strictly increasing) vs bisect_right (non-decreasing)</li><li>Peringatan penting: isi array tails BUKANlah barisan LIS yang sebenarnya, melainkan hanya panjangnya yang akurat</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Longest Increasing Subsequence (LIS) adalah subsekuens (tidak harus kontigu) terpanjang dari array yang elemennya terurut naik secara ketat (a_{i_1} &lt; a_{i_2} &lt; ... &lt; a_{i_k}).</p>
<h4>Rumus &amp; prosedur</h4>
<p>O(N log N): tails = []; untuk x ∈ nums: idx = bisect_left(tails, x); jika idx == len(tails): tails.append(x); else tails[idx] = x. Jawaban akhir = len(tails).</p>
<h4>Contoh &amp; latihan</h4>
<p>nums = [10, 9, 2, 5, 3, 7, 101, 18]. tails berevolusi: [10] → [9] → [2] → [2,5] → [2,3] → [2,3,7] → [2,3,7,101] → [2,3,7,18]. Panjang LIS = 4. Latihan: Telusuri perubahan array tails untuk nums = [0, 1, 0, 3, 2, 3].</p>
<h4>Batas Cakupan</h4>
<p>Hanya mencari panjang LIS; pelacakan jumlah LIS terbanyak dibahas pada 13.E dan perluasan 2D (Russian Doll Envelopes) dibahas di Buku 25.</p>
<h4>Keterkaitan</h4>
<p>Menerapkan pola state 'berakhir di i' dari 2.D pada subsekuens tak kontigu sebelum dipakai untuk bilangan pada 3.C. Sumber: Laaksonen, Competitive Programmer's Handbook (2018) §7.2; Erickson, Algorithms (2019) §3.2.</p>
<h4>Kesalahan umum</h4>
<p>Memakai bisect_right ketika syarat soal strictly increasing (membuat angka kembar memperpanjang LIS), atau mengembalikan isi array tails sebagai subsekuens hasil.</p>
</details>
<details>
<summary><h3>C. Perfect Squares & Integer Break (Min-Cost Pemecahan Bilangan)</h3></summary>
<p><strong>Catatan:</strong> Memecah bilangan bulat N menjadi jumlah kuadrat sempurna minimum atau hasil kali maksimum bagian-bagiannya.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Merumuskan DP 1D dengan transisi kuadrat j² ≤ i untuk Perfect Squares dan memaksimalkan produk pemecahan pada Integer Break.</p>
<h4>Poin bahasan</h4>
<ul><li>Perfect Squares: dp[i] = 1 + min(dp[i - j*j] untuk semua 1 ≤ j*j ≤ i)</li><li>Kompleksitas waktu Perfect Squares O(N · √N) dengan ruang O(N)</li><li>Integer Break: memecah i menjadi j dan sisa (i - j), pilihan antara tidak memecah sisa (i - j) atau memecahnya lagi dp[i - j]</li><li>Transisi Integer Break: dp[i] = max(dp[i], j * max(i - j, dp[i - j]))</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Pada Integer Break, bilangan bulat N ≥ 2 dipecah menjadi minimal k ≥ 2 bilangan bulat positif yang jumlahnya N sehingga hasil kalinya maksimal.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Perfect Squares: dp = [inf]*(n+1); dp[0] = 0; untuk i = 1..n: j = 1; selama j*j ≤ i: dp[i] = min(dp[i], 1 + dp[i - j*j]); j += 1.</p>
<h4>Contoh &amp; latihan</h4>
<p>Perfect Squares n = 12: kuadrat ≤ 12 adalah {1, 4, 9}. dp[12] = 1 + min(dp[11], dp[8], dp[3]) = 1 + min(3, 2, 3) = 3 (yakni 4 + 4 + 4, lebih baik dari 9 + 1 + 1 + 1 = 4). Latihan: Hitung hasil maksimum Integer Break untuk n = 10.</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada pendekatan DP wawancara standar; teorema 4-kuadrat Lagrange (solusi O(√N)) untuk Perfect Squares hanya catatan tambahan.</p>
<h4>Keterkaitan</h4>
<p>Menjembatani DP 1D bertransisi j lebih kecil dari i (3.A–3.B) menuju pola Coin Change di Bab 5. Sumber: Laaksonen, Competitive Programmer's Handbook (2018) §7.1; Skiena, Algorithm Design Manual Ed. 3 (2020) §10.1.</p>
<h4>Kesalahan umum</h4>
<p>Pada Integer Break, lupa menuliskan max(i - j, dp[i - j]) sehingga untuk n = 4 keliru mengizinkan pemecahan menjadi 1 bagian saja atau gagal saat dp[2] &lt; 2.</p>
</details>
<details>
<summary><h3>D. Partition Array for Maximum Sum & Decode Ways II</h3></summary>
<p><strong>Catatan:</strong> Mempartisi array ke dalam blok kontigu berpanjang maksimal K di mana seluruh elemen blok diganti nilai maksimum blok tersebut.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menyelesaikan partisi blok panjang ≤ K dalam waktu O(N·K) serta menangani transisi wildcard '*' pada Decode Ways II.</p>
<h4>Poin bahasan</h4>
<ul><li>Partition Array: dp[i] = jumlah maksimum dari i elemen pertama arr[:i]</li><li>Iterasi mundur panjang blok k = 1..min(K, i) sambil melacak max_val di blok arr[i-k..i-1]</li><li>Transisi: dp[i] = max(dp[i], dp[i-k] + max_val * k)</li><li>Decode Ways II: '*' mewakili '1'..'9' (9 cara tunggal; atau 15 cara dengan '*' berikutnya untuk '11'..'19' dan '21'..'26')</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Partisi berbatas K membagi array panjang N menjadi sub-array kontigu berpanjang 1 ≤ L ≤ K untuk mengoptimalkan fungsi skor tiap blok.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk i = 1..N: cur_max = 0; untuk k = 1..min(K, i): cur_max = max(cur_max, arr[i - k]); dp[i] = max(dp[i], dp[i - k] + cur_max * k).</p>
<h4>Contoh &amp; latihan</h4>
<p>arr = [1, 15, 7, 9, 2, 5, 10], K = 3. Blok optimal [1,15,7]→15×3=45, [9]→9, [2,5,10]→10×3=30, total = 45 + 9 + 30 = 84. Kompleksitas O(N·K) waktu, O(N) ruang. Latihan: Hitung jumlah maksimal Partition Array untuk arr = [1, 4, 1, 5, 7, 3, 6, 1, 9, 9, 3] dengan K = 4.</p>
<h4>Batas Cakupan</h4>
<p>Terbatas pada partisi berpanjang maks K (K kecil); pemotongan palindrom berpanjang bebas dibahas pada Bab 8.C.</p>
<h4>Keterkaitan</h4>
<p>Menggabungkan pola partisi segmen dari 3.A dengan pembaruan maksimum lokal dari 2.D. Sumber: Kleinberg & Tardos, Algorithm Design (2006) §6.3; Cormen dkk., Intro. Algorithms Ed. 4 (2022) §14.3.</p>
<h4>Kesalahan umum</h4>
<p>Pada Decode Ways II, mengira '**' punya 26 cara padahal '10' dan '20' tidak valid karena '*' hanya mewakili '1'..'9' (jadi 9 + 6 = 15 cara).</p>
</details>
<details>
<summary><h3>E. Jump Game DP & Frog Jump (State Posisi + Langkah Sebelumnya)</h3></summary>
<p><strong>Catatan:</strong> Menunjukkan kapan masalah lompatan cukup diselesaikan Greedy O(N) vs kapan membutuhkan DP 2-parameter (posisi, ukuran lompatan).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membandingkan Jump Game I/II (Greedy O(N)) dengan Frog Jump yang mewajibkan state pasangan (batu, lompatan_terakhir).</p>
<h4>Poin bahasan</h4>
<ul><li>Jump Game I & II: cukup lacak jangkauan terjauh (Greedy O(N)), DP O(N²) berisiko TLE pada N = 10^4</li><li>Frog Jump: batu tidak berjarak seragam, lompatan berikutnya harus k-1, k, atau k+1 unit</li><li>Representasi state Frog Jump: dp[posisi_batu] = set(ukuran_lompatan_yang_bisa_mencapai_batu_ini)</li><li>Penggunaan hash map posisi batu → himpunan lompatan atau DFS + memoization (idx, k)</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Pada Frog Jump, katak dapat melompat dari batu s ke batu s + d jika d ∈ {k-1, k, k+1}, d &gt; 0, dan s + d ada pada himpunan posisi batu.</p>
<h4>Rumus &amp; prosedur</h4>
<p>dp = {s: set() for s in stones}; dp[0].add(0). Untuk tiap s ∈ stones: untuk k ∈ dp[s]: untuk step ∈ (k-1, k, k+1): jika step &gt; 0 dan (s + step) ∈ dp: dp[s + step].add(step). Hasil = len(dp[stones[-1]]) &gt; 0.</p>
<h4>Contoh &amp; latihan</h4>
<p>stones = [0, 1, 3, 5, 6, 8, 12, 17]. Dari 0 (k=0)→1 (k=1)→3 (k=2)→5 (k=2) atau 6 (k=3). Dari 5 (k=2)→8 (k=3)→12 (k=4)→17 (k=5) → True! Kompleksitas O(N²). Latihan: Apakah batu terakhir terjangkau pada stones = [0, 1, 2, 3, 4, 8, 9, 11]?</p>
<h4>Batas Cakupan</h4>
<p>Menjelaskan transisi 1D ke 2-parameter state; Jump Game VI menggunakan Monotonic Queue DP dibahas di Bab 14.C.</p>
<h4>Keterkaitan</h4>
<p>Menutup Bab 3 dengan memperlihatkan kebutuhan parameter state kedua (k), mengantar ke Knapsack 2-parameter di Bab 4. Sumber: Aziz dkk., Elements of Programming Interviews in Python (2016) §16; Erickson, Algorithms (2019) §3.3.</p>
<h4>Kesalahan umum</h4>
<p>Memakai DP O(N²) untuk Jump Game II hingga terkena TLE, atau pada Frog Jump lupa memeriksa syarat step &gt; 0 saat k = 1 (k - 1 = 0 menyebabkan katak diam di tempat).</p>
</details>
</details>
<details>
<summary><h2>Bab 4: Pola 0/1 Knapsack & Subset Sum</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedah keluarga masalah 0/1 Knapsack di mana setiap elemen hanya boleh dipakai paling banyak satu kali, beserta kompresi array 1D iterasi mundur.</p>
<details>
<summary><h3>A. Inti 0/1 Knapsack: Tabel 2D vs Kompresi 1D Iterasi Mundur</h3></summary>
<p><strong>Catatan:</strong> Kunci paling penting di seluruh bab ini adalah memahami mengapa array 1D pada 0/1 Knapsack wajib diiterasi mundur dari W ke w_i.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menurunkan tabel 2D dp[i][c] untuk 0/1 Knapsack dan membuktikan alasan iterasi kapasitas mundur pada kompresi 1D.</p>
<h4>Poin bahasan</h4>
<ul><li>Definisi dp[i][c]: nilai maksimum menggunakan i barang pertama dengan kapasitas sisa/maksimal c</li><li>Transisi 2D: dp[i][c] = max(dp[i-1][c], val[i] + dp[i-1][c - wt[i]]) jika c ≥ wt[i]</li><li>Kompresi 1D: dp[c] = max(dp[c], val[i] + dp[c - wt[i]]) untuk c dari W turun ke wt[i]</li><li>Mengapa loop maju pada 0/1 Knapsack salah: dp[c - wt[i]] sudah terisi barang i sehingga barang i terpakai berkali-kali</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>0/1 Knapsack memaksimalkan ∑ x_i · v_i dengan kendala ∑ x_i · w_i ≤ W dan x_i ∈ {0, 1} untuk setiap i = 1..N.</p>
<h4>Rumus &amp; prosedur</h4>
<p>dp = [0] * (W + 1); untuk (w, v) ∈ items: untuk c dari W turun ke w (step -1): dp[c] = max(dp[c], dp[c - w] + v). Kompleksitas O(N·W) waktu, O(W) ruang.</p>
<h4>Contoh &amp; latihan</h4>
<p>items=[(w=2,v=3), (w=3,v=4), (w=4,v=5)], W=5. Awal dp=[0,0,0,0,0,0]. Item (2,3): c=5..2 → dp=[0,0,3,3,3,3]. Item (3,4): c=5→max(3, 4+dp[2]=7)=7; c=4→4; c=3→4 → dp=[0,0,3,4,4,7]. Item (4,5): c=5→max(7,5+0)=7. Hasil 7. Latihan: Apa hasil jika iterasi c pada item (2,3) keliru berjalan maju dari 2 ke 5?</p>
<h4>Batas Cakupan</h4>
<p>Kompleksitas bersifat pseudo-polinomial O(N·W); untuk W sangat besar (10^9) dan N kecil (N ≤ 40), gunakan Meet-in-the-Middle (Buku 25).</p>
<h4>Keterkaitan</h4>
<p>Menerapkan teknik kompresi ruang 1.E ke masalah 0/1 Knapsack sebagai fondasi langsung Subset Sum di 4.B. Sumber: Kleinberg & Tardos, Algorithm Design (2006) §6.4; Laaksonen, Competitive Programmer's Handbook (2018) §7.4.</p>
<h4>Kesalahan umum</h4>
<p>Menulis loop kapasitas maju (for c in range(w, W + 1)) pada 0/1 Knapsack sehingga diam-diam berubah menjadi Unbounded Knapsack.</p>
</details>
<details>
<summary><h3>B. Partition Equal Subset Sum (Reduksi ke Subset Sum Target = Total // 2)</h3></summary>
<p><strong>Catatan:</strong> Mengubah masalah partisi dua himpunan menjadi pertanyaan apakah ada himpunan bagian yang jumlahnya tepat setengah dari total array.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menyelesaikan Partition Equal Subset Sum menggunakan array Boolean 1D iterasi mundur serta mengoptimasi early exit.</p>
<h4>Poin bahasan</h4>
<ul><li>Filter awal wajib: jika total_sum % 2 != 0 atau max(nums) &gt; total_sum // 2, langsung return False</li><li>Definisi dp[s]: True jika terdapat subset dengan jumlah tepat s</li><li>Transisi: dp[s] = dp[s] or dp[s - num] untuk s dari target turun ke num</li><li>Optimasi bitmask Python (opsional super cepat): bitset |= bitset &lt;&lt; num lalu cek (bitset &gt;&gt; target) & 1</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Subset Sum adalah kasus khusus 0/1 Knapsack berkeputusan Boolean untuk menentukan eksistensi himpunan bagian S' ⊆ S dengan ∑ S' = T.</p>
<h4>Rumus &amp; prosedur</h4>
<p>target = sum(nums) // 2; dp = [False]*(target+1); dp[0] = True. Untuk num ∈ nums: untuk s dari target turun ke num: jika dp[s - num]: dp[s] = True. Kembalikan dp[target].</p>
<h4>Contoh &amp; latihan</h4>
<p>nums = [1, 5, 11, 5]. Total = 22 (genap), target = 11. Awal dp[0]=T. Proses 1→dp[1]=T. Proses 5→dp[6]=T, dp[5]=T. Proses 11→dp[11]=T! Karena dp[11] sudah True, langsung return True. Kompleksitas O(N · target). Latihan: Apakah nums = [1, 2, 3, 5] dapat dipartisi menjadi dua himpunan sama besar?</p>
<h4>Batas Cakupan</h4>
<p>Khusus partisi menjadi 2 himpunan bagian; partisi menjadi K himpunan sama besar (K ≥ 3) memerlukan Bitmask DP (Bab 11.B) atau Backtracking (Buku 23).</p>
<h4>Keterkaitan</h4>
<p>Mengkhususkan 4.A menjadi keputusan Boolean dan menjadi prasyarat reduksi selisih pada 4.C. Sumber: Erickson, Algorithms (2019) §3.6; Aziz dkk., Elements of Programming Interviews in Python (2016) §16.6.</p>
<h4>Kesalahan umum</h4>
<p>Lupa mengecek apakah total_sum ganjil sebelum membagi dua (target = total // 2 membulatkan ke bawah dan menghasilkan True palsu).</p>
</details>
<details>
<summary><h3>C. Target Sum (+/- Tanda) & Last Stone Weight II (Reduksi Selisih Partisi)</h3></summary>
<p><strong>Catatan:</strong> Dua soal yang tampak seperti simulasi/ekspresi padahal merupakan varian langsung pencacahan dan minimisasi Subset Sum.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mereduksi persamaan tanda (+ / -) pada Target Sum dan benturan batu pada Last Stone Weight II menjadi masalah Subset Sum 1D.</p>
<h4>Poin bahasan</h4>
<ul><li>Target Sum: misal P jumlah elemen bertanda '+' dan N bertanda '-', maka P - N = target dan P + N = total</li><li>Aljabar reduksi: 2·P = target + total ⇒ P = (target + total) // 2</li><li>Filter Target Sum: (target + total) harus non-negatif dan genap, serta |target| ≤ total</li><li>Last Stone Weight II: ekivalen dengan mempartisi batu ke dua kelompok agar selisih |S1 - S2| = total - 2·S1 minimal</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Masalah partisi selisih minimum meminimalkan |∑_{i ∈ A} x_i - ∑_{j ∈ B} x_j| dengan mencari jumlah subset S1 ≤ ⌊total / 2⌋ terbesar yang dapat dibentuk.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Target Sum: cari jumlah cara membentuk subset berjumlah P = (target + total) // 2 dengan dp[0] = 1, dp[s] += dp[s - num] (iterasi mundur). Last Stone Weight II: jalankan Subset Sum hingga target = total // 2, lalu kembalikan total - 2 * max_reachable_s.</p>
<h4>Contoh &amp; latihan</h4>
<p>Target Sum nums=[1,1,1,1,1], target=3. total=5, P=(3+5)//2 = 4. Hitung banyak subset berjumlah 4 dari lima angka 1: C(5,4) = 5 cara. Last Stone Weight II [2,7,4,1,8,1]: total=23, half=11, nilai terbesar ≤ 11 yang dapat dibentuk adalah 11 (misal 8+2+1), sisa = 23 - 22 = 1. Latihan: Hitung jumlah cara Target Sum untuk nums = [0, 0, 1], target = 1.</p>
<h4>Batas Cakupan</h4>
<p>Berlaku untuk array bilangan bulat non-negatif; bila elemen dapat bernilai negatif, geser offset indeks atau pakai memoization dictionary.</p>
<h4>Keterkaitan</h4>
<p>Memperluas reduksi Subset Sum dari 4.B dengan aljabar partisi dua kelompok sebelum masuk ke kendala ganda di 4.D. Sumber: Skiena, Algorithm Design Manual Ed. 3 (2020) §10.5; Cormen dkk., Intro. Algorithms Ed. 4 (2022) §14.3.</p>
<h4>Kesalahan umum</h4>
<p>Pada Target Sum dengan elemen bernilai 0 (seperti [0,0,1]), lupa bahwa 0 bisa dipilih sebagai +0 atau -0 sehingga gagal menginisialisasi atau memperbarui dp[0] secara tepat saat loop mundur menyentuh s = 0.</p>
</details>
<details>
<summary><h3>D. Ones and Zeroes (0/1 Knapsack Dua Dimensi Kapasitas)</h3></summary>
<p><strong>Catatan:</strong> Memperluas Knapsack standar dari 1 kapasitas berat (W) menjadi 2 kendala kapasitas simultan (batas nol m dan batas satu n).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mengimplementasikan 0/1 Knapsack dua kapasitas dengan kompresi tabel 2D berukuran (m+1)×(n+1) dan iterasi mundur pada kedua dimensi.</p>
<h4>Poin bahasan</h4>
<ul><li>Ekstraksi biaya per string: hitung (z, o) = (jumlah '0', jumlah '1') tiap string</li><li>Definisi dp[i][j]: jumlah maksimum string yang bisa dibentuk dengan maks i nol dan j satu</li><li>Kompresi dari 3D O(L·m·n) ke 2D O(m·n) dengan iterasi i dari m turun ke z, dan j dari n turun ke o</li><li>Transisi: dp[i][j] = max(dp[i][j], 1 + dp[i - z][j - o])</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Multi-dimensional 0/1 Knapsack memaksimalkan ∑ x_k · v_k di bawah d kendala kapasitas independen ∑ x_k · w_{k,r} ≤ C_r untuk r = 1..d.</p>
<h4>Rumus &amp; prosedur</h4>
<p>dp = [[0]*(n+1) for _ in range(m+1)]. Untuk tiap string dengan (z, o): untuk i dari m turun ke z: untuk j dari n turun ke o: dp[i][j] = max(dp[i][j], 1 + dp[i - z][j - o]).</p>
<h4>Contoh &amp; latihan</h4>
<p>strs = ['10','0001','111001','1','0'], m = 5, n = 3. Memilih '10' (1,1), '0001' (3,1), '1' (0,1), '0' (1,0) menghabiskan total (5, 3) untuk 4 string optimal. Kompleksitas O(L·m·n) waktu, O(m·n) ruang. Latihan: Tentukan hasil Ones and Zeroes untuk strs = ['10','0','1'], m = 1, n = 1.</p>
<h4>Batas Cakupan</h4>
<p>Praktis hingga 2 atau 3 dimensi kapasitas kecil (m, n ≤ 100); untuk banyak dimensi besar gunakan pemrograman integer / cabang-dan-batas.</p>
<h4>Keterkaitan</h4>
<p>Menggeneralisasi pola 1-kendala 4.A ke 2-kendala kapasitas sebelum membahas rekonstruksi item pada 4.E. Sumber: Kleinberg & Tardos, Algorithm Design (2006) §6.4; Laaksonen, Competitive Programmer's Handbook (2018) §7.4.</p>
<h4>Kesalahan umum</h4>
<p>Mengiterasi salah satu dimensi (i atau j) secara maju sehingga satu string yang sama terpakai berulang kali.</p>
</details>
<details>
<summary><h3>E. Rekonstruksi Pilihan Item pada 0/1 Knapsack (Backtracking Tabel DP)</h3></summary>
<p><strong>Catatan:</strong> Di wawancara, pewawancara sering bertanya: 'Jangan hanya kembalikan nilai totalnya, cetak juga item mana saja yang dipilih!'</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Melacak balik tabel DP 2D lengkap dari dp[N][W] ke dp[0][0] untuk mengekstrak daftar indeks item yang terpilih.</p>
<h4>Poin bahasan</h4>
<ul><li>Mengapa tabel 2D utuh dp[N+1][W+1] wajib dipertahankan saat rekonstruksi item diminta</li><li>Aturan pelacakan mundur dari i = N turun ke 1 pada kapasitas c = W</li><li>Jika dp[i][c] ≠ dp[i-1][c], maka item ke-i PASTI dipilih: catat i, kurangi c -= wt[i-1]</li><li>Jika dp[i][c] == dp[i-1][c], item ke-i dapat dilewati tanpa mengurangi kapasitas c</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Rekonstruksi solusi pada DP memulihkan urutan keputusan optimal x_1, ..., x_N dengan menelusuri transisi pemenang pada tabel 2D dari state akhir ke base case.</p>
<h4>Rumus &amp; prosedur</h4>
<p>c = W; chosen = []; untuk i dari N turun ke 1: jika dp[i][c] ≠ dp[i-1][c]: chosen.append(i-1); c -= wt[i-1]. Kembalikan chosen[::-1].</p>
<h4>Contoh &amp; latihan</h4>
<p>Melanjutkan contoh 4.A (items=[(2,3),(3,4),(4,5)], W=5), tabel akhir baris 3: dp[3][5]=7, dp[2][5]=7 (sama → item 2 dilewati). Baris 2: dp[2][5]=7 ≠ dp[1][5]=3 → item 1 (w=3,v=4) dipilih, c = 5 - 3 = 2. Baris 1: dp[1][2]=3 ≠ dp[0][2]=0 → item 0 (w=2,v=3) dipilih. Hasil item [0, 1]. Latihan: Mengapa kita tidak bisa merekonstruksi item jika hanya memakai tabel 1D terkompresi?</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada rekonstruksi 0/1 Knapsack dengan tabel 2D; rekonstruksi jalur umum (parent pointers & LCS) dibahas di Bab 7.A dan 14.B.</p>
<h4>Keterkaitan</h4>
<p>Menutup Bab 4 dengan melengkapi solusi nilai menjadi daftar item, lalu beralih ke barang tak terbatas pada Bab 5. Sumber: Kleinberg & Tardos, Algorithm Design (2006) §6.4; Cormen dkk., Intro. Algorithms Ed. 4 (2022) §14.1.</p>
<h4>Kesalahan umum</h4>
<p>Mengompresi tabel ke 1D lalu bingung mengapa tidak ada informasi item ke-i mana yang berkontribusi pada dp[W].</p>
</details>
</details>
<details>
<summary><h2>Bab 5: Pola Unbounded Knapsack & Coin Change</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengupas pola di mana setiap item/koin tersedia tak terbatas, serta membedakan secara tegas antara menghitung jumlah koin minimum, jumlah kombinasi, dan jumlah permutasi.</p>
<details>
<summary><h3>A. Inti Unbounded Knapsack: Mengapa Iterasi Kapasitas Maju (Forward Loop)</h3></summary>
<p><strong>Catatan:</strong> Mengubah satu arah loop pada array 1D mengubah makna semantik dari 'pakai maksimal sekali' menjadi 'pakai berkali-kali'.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Memahami alasan matematis iterasi maju c = w..W pada Unbounded Knapsack serta kompleksitas ruang O(W).</p>
<h4>Poin bahasan</h4>
<ul><li>Definisi dp[c]: nilai maksimum untuk kapasitas c dengan setiap jenis item boleh diambil 0, 1, 2, ... kali</li><li>Transisi 1D: dp[c] = max(dp[c], val[i] + dp[c - wt[i]]) dengan c berjalan MAJU dari wt[i] ke W</li><li>Saat menghitung dp[c], nilai dp[c - wt[i]] sudah mencakup kemungkinan pemakaian item i sebelumnya</li><li>Kompleksitas waktu O(N·W) dan ruang O(W) tanpa memerlukan tabel 2D</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Unbounded Knapsack memaksimalkan ∑ x_i · v_i dengan kendala ∑ x_i · w_i ≤ W dan x_i ∈ {0, 1, 2, ...} (bilangan bulat non-negatif).</p>
<h4>Rumus &amp; prosedur</h4>
<p>dp = [0] * (W + 1); untuk (w, v) ∈ items: untuk c dari w naik ke W: dp[c] = max(dp[c], dp[c - w] + v).</p>
<h4>Contoh &amp; latihan</h4>
<p>items=[(w=2,v=3), (w=3,v=4)], W=5. Item (2,3) loop maju: c=2→3, c=3→3, c=4→max(0, 3+dp[2]=6)=6, c=5→6 (item 2 terpakai 2 kali!). Item (3,4) loop maju: c=3→4, c=5→max(6, 4+dp[2]=7)=7. Hasil 7. Latihan: Jika items=[(w=2,v=5)], W=6, berapa isi akhir array dp?</p>
<h4>Batas Cakupan</h4>
<p>Hanya untuk kapasitas bilangan bulat non-negatif dan jumlah item tak terbatas; jika tiap item punya batas kuantitas k_i (Bounded Knapsack), gunakan pemecahan biner atau Bab 4.</p>
<h4>Keterkaitan</h4>
<p>Berkontras langsung dengan loop mundur 0/1 Knapsack di 4.A sebagai dasar seluruh soal Coin Change pada 5.B–5.C. Sumber: Laaksonen, Competitive Programmer's Handbook (2018) §7.1, §7.4; Erickson, Algorithms (2019) §3.6.</p>
<h4>Kesalahan umum</h4>
<p>Menggunakan loop mundur secara tidak sengaja sehingga item tidak bisa dipilih lebih dari satu kali.</p>
</details>
<details>
<summary><h3>B. Coin Change (Jumlah Koin Minimum) & Kasus Tidak Terjangkau</h3></summary>
<p><strong>Catatan:</strong> Salah satu soal wawancara paling sering muncul di semua perusahaan teknologi; jebakan utamanya ada pada nilai inisialisasi dan kasus -1.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menyelesaikan Coin Change minimum menggunakan Bottom-Up DP dengan sentinel amount + 1 serta menangani target = 0 dan target tak terjangkau.</p>
<h4>Poin bahasan</h4>
<ul><li>Inisialisasi array dp dengan amount + 1 (atau float('inf')) alih-alih 0, kecuali dp[0] = 0</li><li>Transisi: dp[a] = min(dp[a], 1 + dp[a - coin]) untuk tiap coin ≤ a</li><li>Mengembalikan -1 jika dp[amount] &gt; amount (tidak ada kombinasi koin yang pas)</li><li>Kasus tepi: amount == 0 langsung mengembalikan 0 koin</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Coin Change Minimum mencari ukuran multiset koin terkecil dari himpunan C yang jumlah nilainya tepat sama dengan A.</p>
<h4>Rumus &amp; prosedur</h4>
<p>dp = [amount + 1] * (amount + 1); dp[0] = 0. Untuk a = 1..amount: untuk c ∈ coins: jika c ≤ a: dp[a] = min(dp[a], 1 + dp[a - c]). Return dp[amount] jika dp[amount] ≤ amount else -1.</p>
<h4>Contoh &amp; latihan</h4>
<p>coins = [1, 2, 5], amount = 11. dp[0]=0, dp[1]=1, dp[2]=1, dp[3]=2, dp[4]=2, dp[5]=1, ..., dp[10]=2, dp[11] = 1 + min(dp[10], dp[9], dp[6]) = 1 + min(2, 3, 2) = 3 (5+5+1). Latihan: Telusuri array dp untuk coins = [2, 5], amount = 3 dan jelaskan mengapa hasilnya -1.</p>
<h4>Batas Cakupan</h4>
<p>Mengasumsikan nilai koin positif dan jumlah koin tak terbatas; jumlah kombinasi cara (bukan minimum koin) dibahas pada 5.C.</p>
<h4>Keterkaitan</h4>
<p>Menerapkan Unbounded Knapsack 5.A untuk fungsi objektif min() sebelum beralih ke fungsi pencacahan sum() pada 5.C. Sumber: Laaksonen, Competitive Programmer's Handbook (2018) §7.1; Aziz dkk., Elements of Programming Interviews in Python (2016) §16.1.</p>
<h4>Kesalahan umum</h4>
<p>Menginisialisasi dp dengan 0 (sehingga min(0, ...) selalu menghasilkan 0), atau memakai sys.maxsize lalu menambah +1 yang memicu integer overflow di C++/Java.</p>
</details>
<details>
<summary><h3>C. Coin Change II (Kombinasi) vs Combination Sum IV (Permutasi)</h3></summary>
<p><strong>Catatan:</strong> Menukar urutan dua baris loop 'for' mengubah jawaban antara menghitung Kombinasi ([1,2] == [2,1]) dan Permutasi ([1,2] ≠ [2,1]).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Memahami alasan struktural mengapa loop koin di luar menghasilkan kombinasi unik sedangkan loop target di luar menghasilkan permutasi urutan.</p>
<h4>Poin bahasan</h4>
<ul><li>Coin Change II (Kombinasi): loop KOIN di luar, loop TARGET di dalam (mengunci urutan pemakaian jenis koin)</li><li>Combination Sum IV (Permutasi): loop TARGET di luar, loop KOIN di dalam (setiap target boleh diakhiri koin mana saja)</li><li>Inisialisasi dp[0] = 1 pada kedua kasus (1 cara membentuk jumlah 0)</li><li>Contoh konkret perbedaan jumlah cara pada coins = [1, 2], target = 3: Kombinasi = 2, Permutasi = 3</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Kombinasi koin menghitung solusi persamaan ∑ x_i · c_i = T (urutan diabaikan), sedangkan permutasi koin menghitung banyaknya tupel terurut (c_{i_1}, ..., c_{i_k}) berjumlah T.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Kombinasi (Coin Change II): for c in coins: for a in range(c, T+1): dp[a] += dp[a-c]. Permutasi (Comb Sum IV): for a in range(1, T+1): for c in coins: if c ≤ a: dp[a] += dp[a-c].</p>
<h4>Contoh &amp; latihan</h4>
<p>coins = [1, 2], T = 3. Kombinasi (koin luar): setelah koin 1 → dp=[1,1,1,1]; setelah koin 2 → dp[2]+=dp[0]=2, dp[3]+=dp[1]=2 ({1+1+1, 1+2}). Permutasi (target luar): dp[1]=1; dp[2]=dp[1]+dp[0]=2; dp[3]=dp[2]+dp[1]=3 ({1+1+1, 1+2, 2+1}). Latihan: Hitung jumlah Kombinasi dan Permutasi untuk coins = [1, 2, 3], T = 4.</p>
<h4>Batas Cakupan</h4>
<p>Hanya mengembalikan jumlah cara (integer); mencetak seluruh daftar kombinasi adalah tugas Backtracking pada Buku 23.</p>
<h4>Keterkaitan</h4>
<p>Menjawab jebakan pencacahan tersulit di Bab 5 sebelum melihat aplikasi pemotongan batang di 5.D. Sumber: Aziz dkk., Elements of Programming Interviews in Python (2016) §16.1; McDowell, Cracking the Coding Interview Ed. 6 (2015) §8.11.</p>
<h4>Kesalahan umum</h4>
<p>Tertukar posisi loop luar dan loop dalam antara Coin Change II dan Combination Sum IV sehingga menghitung permutasi padahal soal meminta kombinasi.</p>
</details>
<details>
<summary><h3>D. Rod Cutting & Ribbon Cutting (Maksimisasi Nilai Pemotongan)</h3></summary>
<p><strong>Catatan:</strong> Masalah klasik buku teks CLRS: memotong batang panjang N menjadi potongan-potongan panjang i ∈ [1..N] dengan harga p[i] untuk memaksimalkan pendapatan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Memodelkan masalah pemotongan batang (Rod Cutting) dan pemotongan pita menjadi tepat K potongan maksimum sebagai Unbounded Knapsack.</p>
<h4>Poin bahasan</h4>
<ul><li>Ekuivalensi Rod Cutting dengan Unbounded Knapsack: panjang i adalah bobot, harga p[i] adalah nilai, dan N adalah kapasitas</li><li>Relasi CLRS: r[n] = max_{1 ≤ i ≤ n} (p[i] + r[n - i]) dengan r[0] = 0</li><li>Varian Ribbon Cutting (maksimum jumlah potongan dari panjang {a, b, c}): sentinel -inf untuk panjang tak terbentuk</li><li>Rekonstruksi panjang potongan optimal dengan menyimpan array s[n] = i pemenang</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Masalah Rod Cutting mencari partisi panjang N = i_1 + i_2 + ... + i_k yang memaksimalkan ∑ p[i_m].</p>
<h4>Rumus &amp; prosedur</h4>
<p>r = [0] * (N + 1); untuk j = 1..N: q = -inf; untuk i = 1..j: jika q &lt; p[i] + r[j - i]: q = p[i] + r[j - i], s[j] = i; r[j] = q.</p>
<h4>Contoh &amp; latihan</h4>
<p>Harga p = [0, 1, 5, 8, 9] untuk panjang 1..4, N = 4. r[1]=1, r[2]=5 (potong 2), r[3]=8 (potong 3), r[4] = max(1+8, 5+5, 8+1, 9+0) = 10 (potong 2+2). Kompleksitas O(N²). Latihan: Dengan harga p = [0, 2, 5, 7, 8], berapa pendapatan maksimum untuk panjang N = 4?</p>
<h4>Batas Cakupan</h4>
<p>Setiap potongan boleh diulang tanpa batas dan biaya pemotongan nol; bila biaya memotong berbeda per titik potong (Minimum Cost to Cut a Stick), gunakan Interval DP di Bab 8.E.</p>
<h4>Keterkaitan</h4>
<p>Menghubungkan teori buku teks CLRS dengan Unbounded Knapsack 5.A dan membandingkan seluruh keluarga di 5.E. Sumber: Cormen dkk., Intro. Algorithms Ed. 4 (2022) §14.1; Kleinberg & Tardos, Algorithm Design (2006) §6.4.</p>
<h4>Kesalahan umum</h4>
<p>Pada Ribbon Cutting (maksimum jumlah potongan), menginisialisasi dp dengan 0 alih-alih -inf sehingga potongan ilegal yang menyisakan sisa tak terpotong ikut terhitung.</p>
</details>
<details>
<summary><h3>E. Perbandingan Menyeluruh 0/1 Knapsack vs Unbounded Knapsack vs Backtracking</h3></summary>
<p><strong>Catatan:</strong> Matriks ringkas untuk memilih varian Knapsack yang tepat dalam 10 detik saat wawancara.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Merangkum perbedaan kendala, arah loop 1D, inisialisasi, dan batas N/W antara 0/1 Knapsack, Unbounded Knapsack, dan Backtracking.</p>
<h4>Poin bahasan</h4>
<ul><li>0/1 Knapsack: tiap item maks 1x → loop kapasitas MUNDUR (W → w)</li><li>Unbounded Knapsack (Kombinasi / Max-Min): tiap item ∞x, urutan abaikan → loop item LUAR, kapasitas MAJU (w → W)</li><li>Unbounded Permutasi: tiap item ∞x, urutan penting → loop kapasitas LUAR (1 → W), item DALAM</li><li>Jika kapasitas W &gt; 10^6 dan N ≤ 20, atau diminta seluruh daftar himpunan: beralih ke Backtracking (Buku 23)</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Taksonomi Knapsack memetakan empat variabel keputusan: batasan kuantitas item (1 vs ∞), relevansi urutan (kombinasi vs permutasi), fungsi agregat (max/min/sum/or), dan ukuran domain (W vs N).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Cek cepat: (1) Sekali pakai → mundur; (2) Berkali-kali kombinasi → item luar, maju; (3) Berkali-kali permutasi → target luar, maju; (4) Minta list kombinasi → Backtracking.</p>
<h4>Contoh &amp; latihan</h4>
<p>Memilih di wawancara: Partition Equal Subset Sum → 0/1 (mundur, Boolean or); Coin Change II → Unbounded Kombinasi (koin luar, maju, +=); Combination Sum IV → Unbounded Permutasi (target luar, +=); Combination Sum I (minta semua list) → Backtracking. Latihan: Tentukan kategori dan arah loop untuk soal 'hitung banyak cara menyusun tangga dengan langkah {1, 3, 5} di mana urutan langkah berbeda dihitung berbeda'.</p>
<h4>Batas Cakupan</h4>
<p>Merangkum materi Bab 4–5 untuk kapasitas bulat moderat; teknik optimasi Knapsack dengan Monotonic Queue (Bounded Knapsack O(N·W)) berada di Buku 25.</p>
<h4>Keterkaitan</h4>
<p>Menutup Bab 4–5 sebagai panduan keputusan cepat sebelum memasuki Grid 2D DP pada Bab 6. Sumber: Laaksonen, Competitive Programmer's Handbook (2018) §7.1, §7.4; Erickson, Algorithms (2019) §3.6.</p>
<h4>Kesalahan umum</h4>
<p>Mencampuradukkan aturan loop mundur dan maju, atau mencoba memakai DP O(N·W) ketika kapasitas W = 10^9 dan N = 15.</p>
</details>
</details>
<details>
<summary><h2>Bab 6: Grid 2D DP: Lintasan, Biaya Minimum, & Rintangan</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas pola DP pada matriks R×C dengan gerakan terbatas (kanan dan bawah), termasuk arah pengisian terbalik pada Dungeon Game serta sinkronisasi dua agen pada Cherry Pickup.</p>
<details>
<summary><h3>A. Unique Paths I & II (Grid dengan Rintangan & Kompresi 1 Baris)</h3></summary>
<p><strong>Catatan:</strong> Berbeda dengan BFS/DFS grid yang bergerak 4-arah (Buku 23), Grid DP hanya berlaku ketika arah gerak asiklik (misal hanya kanan dan bawah).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menghitung jumlah lintasan dari (0,0) ke (R-1,C-1) pada grid berintangan dengan kompresi memori O(C).</p>
<h4>Poin bahasan</h4>
<ul><li>Mengapa gerak hanya kanan & bawah membentuk DAG sehingga DP valid (berbeda dari grid 4-arah di Buku 23)</li><li>Transisi Unique Paths I: dp[r][c] = dp[r-1][c] + dp[r][c-1]</li><li>Unique Paths II (rintangan = 1): jika grid[r][c] == 1, paksa dp[r][c] = 0; cek awal grid[0][0] == 1</li><li>Kompresi 1D row[c]: jika grid[r][c] == 1 set row[c] = 0, else jika c &gt; 0 tambahkan row[c] += row[c-1]</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Grid DAG 2D memiliki transisi asiklik dari (r-1, c) dan (r, c-1) menuju (r, c) dengan kondisi batas rintangan bernilai 0 cara.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Kompresi 1D Unique Paths II: row = [0] * C; row[0] = 1 if grid[0][0] == 0 else 0. Untuk r = 0..R-1: untuk c = 0..C-1: jika grid[r][c] == 1: row[c] = 0; elif c &gt; 0: row[c] += row[c - 1].</p>
<h4>Contoh &amp; latihan</h4>
<p>Grid 3×3 dengan rintangan di (1,1): r=0→row=[1,1,1]. r=1→c=0:1, c=1(blok):0, c=2:0+1=1 → row=[1,0,1]. r=2→c=0:1, c=1:1+0=1, c=2:1+1=2 → hasil 2 jalur. Latihan: Hitung jumlah lintasan jika rintangan berada di sel (0, 1) pada grid 2×3.</p>
<h4>Batas Cakupan</h4>
<p>Hanya untuk pergerakan satu arah (kanan/bawah atau kanan/bawah/diagonal); gerak bebas 4-arah yang bisa berbalik membutuhkan BFS/DFS (Buku 23).</p>
<h4>Keterkaitan</h4>
<p>Menerapkan kompresi baris 1.E pada grid 2D sebelum menambahkan bobot biaya pada 6.B. Sumber: McDowell, Cracking the Coding Interview Ed. 6 (2015) §8.2; Aziz dkk., Elements of Programming Interviews in Python (2016) §16.3.</p>
<h4>Kesalahan umum</h4>
<p>Pada Unique Paths II dengan kompresi 1D, menginisialisasi seluruh array row = [1]*C padahal ada rintangan di baris 0 yang memblokir sel di kanannya.</p>
</details>
<details>
<summary><h3>B. Minimum Path Sum & Triangle (Arah Top-Down vs Bottom-Up)</h3></summary>
<p><strong>Catatan:</strong> Pada Triangle, mengisi DP dari baris terbawah menuju puncak jauh lebih bersih dan bebas kasus tepi indeks kiri/kanan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Meminimalkan total bobot lintasan pada matriks persegi panjang dan segitiga bilangan dengan arah evaluasi paling bersih.</p>
<h4>Poin bahasan</h4>
<ul><li>Minimum Path Sum: dp[r][c] = grid[r][c] + min(dp[r-1][c], dp[r][c-1]) dengan penanganan baris 0 dan kolom 0</li><li>Triangle (gerak ke [r+1][c] atau [r+1][c+1]): pendekatan top-down butuh cek batas kiri/kanan tiap baris</li><li>Pendekatan bottom-up Triangle: mulai dari baris terbawah, naik ke baris 0 dengan dp[c] = tri[r][c] + min(dp[c], dp[c+1])</li><li>Kompresi ruang O(N) tanpa mengubah input asli</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Lintasan bobot minimum pada grid berarah mencari lintasan P dari sumber ke tujuan dengan total ∑_{(r,c) ∈ P} grid[r][c] terkecil.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Triangle Bottom-Up: dp = triangle[-1][:] ; untuk r dari len(triangle)-2 turun ke 0: untuk c dari 0 ke r: dp[c] = triangle[r][c] + min(dp[c], dp[c + 1]). Kembalikan dp[0].</p>
<h4>Contoh &amp; latihan</h4>
<p>Triangle [[2],[3,4],[6,5,7],[4,1,8,3]]: dp awal [4,1,8,3]. r=2: [6+1, 5+1, 7+3] = [7,6,10]. r=1: [3+6, 4+6] = [9,10]. r=0: [2+9] = [11] → minimum = 11 (2+3+5+1). Latihan: Hitung Minimum Path Sum pada grid [[1,3,1],[1,5,1],[4,2,1]].</p>
<h4>Batas Cakupan</h4>
<p>Khusus pergerakan monoton baris/kolom ke bawah/kanan; pencarian jalur minimum 4-arah berbobot menggunakan Dijkstra pada Buku 23 Bab 10.</p>
<h4>Keterkaitan</h4>
<p>Melengkapi 6.A dengan fungsi objektif min() dan mempersiapkan pola persegi pada 6.C. Sumber: Aziz dkk., Elements of Programming Interviews in Python (2016) §16.8; Laaksonen, Competitive Programmer's Handbook (2018) §7.3.</p>
<h4>Kesalahan umum</h4>
<p>Pada Triangle top-down, lupa menginisialisasi tepi luar dengan +inf sehingga indeks c = -1 terakses saat mengambil min(dp[r-1][c-1], dp[r-1][c]).</p>
</details>
<details>
<summary><h3>C. Maximal Square (Sub-Matriks Persegi Terbesar Bernilai '1')</h3></summary>
<p><strong>Catatan:</strong> Kunci geometris yang elegan: sebuah sel (r, c) bernilai '1' dapat menjadi pojok kanan-bawah persegi bersisi k jika ketiga tetangganya (atas, kiri, kiri-atas) minimal bersisi k - 1.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menghitung luas persegi terbesar berisi seluruhnya '1' pada matriks biner dalam waktu O(R·C) dan ruang O(C).</p>
<h4>Poin bahasan</h4>
<ul><li>Definisi dp[r][c]: panjang sisi persegi terbesar bernilai '1' yang pojok kanan-bawahnya tepat di (r, c)</li><li>Relasi indah: jika matrix[r][c] == '1', dp[r][c] = 1 + min(dp[r-1][c], dp[r][c-1], dp[r-1][c-1])</li><li>Alasan min() dari 3 arah: sisi persegi dibatasi oleh arah terpendek yang masih penuh '1'</li><li>Kompresi ruang O(C) menggunakan satu variabel tambahan prev_diag untuk menyimpan dp[r-1][c-1]</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Maximal Square mencari k maksimum sedemikian rupa sehingga terdapat sub-matriks k×k dengan seluruh sel bernilai '1', lalu mengembalikan luas k².</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk r = 0..R-1, c = 0..C-1: jika M[r][c] == '1': dp[r][c] = 1 + min(dp[r-1][c], dp[r][c-1], dp[r-1][c-1]); best = max(best, dp[r][c]). Kembalikan best * best.</p>
<h4>Contoh &amp; latihan</h4>
<p>Matriks 3×3: [['1','1','1'],['1','1','1'],['0','1','1']]. Baris 0: [1,1,1]. Baris 1: [1, 1+min(1,1,1)=2, 1+min(1,2,1)=2]. Baris 2: [0, 1+min(2,0,1)=1, 1+min(2,1,2)=2]. Sisi maks = 2, luas = 4. Latihan: Apa nilai dp[2][2] jika sel (0,0) pada matriks tersebut diubah menjadi '0'?</p>
<h4>Batas Cakupan</h4>
<p>Hanya untuk persegi penuh '1'; soal Maximal Rectangle (persegi panjang, bukan bujur sangkar) diselesaikan dengan Monotonic Stack histogram pada Buku 22.</p>
<h4>Keterkaitan</h4>
<p>Menunjukkan ketergantungan diagonal dp[r-1][c-1] pada grid 2D yang juga muncul pada Edit Distance di Bab 7.C. Sumber: Aziz dkk., Elements of Programming Interviews in Python (2016) §16; Cormen dkk., Intro. Algorithms Ed. 4 (2022) §14.</p>
<h4>Kesalahan umum</h4>
<p>Mengembalikan panjang sisi best alih-alih luas (best * best), atau lupa bahwa input karakter berupa string '1'/'0' bukan integer 1/0.</p>
</details>
<details>
<summary><h3>D. Dungeon Game (Mengapa Wajib Iterasi Mundur dari Kanan-Bawah)</h3></summary>
<p><strong>Catatan:</strong> Jika dijalankan maju dari (0,0), kita tidak tahu apakah jalur dengan HP saat ini lebih kecil tetapi punya kebutuhan awal lebih rendah akan menang di akhir.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Memahami alasan kegagalan DP arah maju pada Dungeon Game dan menyelesaikannya secara tepat dengan DP arah mundur dari sel putri (R-1, C-1).</p>
<h4>Poin bahasan</h4>
<ul><li>Mengapa arah maju gagal: butuh 2 variabel yang saling bertentangan (HP saat ini vs HP awal minimum) tanpa sifat substruktur optimal</li><li>Definisi arah mundur dp[r][c]: HP minimum yang HARUS dimiliki kesatria tepat sebelum masuk ke sel (r, c) agar selamat hingga tujuan</li><li>Transisi mundur: need = min(dp[r+1][c], dp[r][c+1]) - dungeon[r][c]; dp[r][c] = max(1, need)</li><li>Base case di sel tujuan (R-1, C-1): max(1, 1 - dungeon[R-1][C-1])</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Pada arah mundur, HP masuk minimum h_in harus memenuhi h_in + dungeon[r][c] ≥ h_out_min serta h_in ≥ 1 di setiap langkah.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Inisialisasi dp berukuran (R+1)×(C+1) dengan inf, kecuali dp[R][C-1] = dp[R-1][C] = 1. Untuk r = R-1..0, c = C-1..0: dp[r][c] = max(1, min(dp[r+1][c], dp[r][c+1]) - dungeon[r][c]). Hasil = dp[0][0].</p>
<h4>Contoh &amp; latihan</h4>
<p>Grid 2×2: [[-2, -3], [3, -5]]. Tujuan (1,1): max(1, 1 - (-5)) = 6. Sel (1,0): max(1, 6 - 3) = 3. Sel (0,1): max(1, 6 - (-3)) = 9. Sel (0,0): max(1, min(3, 9) - (-2)) = 5. Cek jalur (0,0)→(1,0)→(1,1): HP 5→3→6→1 (selamat!). Latihan: Hitung HP awal minimum untuk dungeon 1×3 [[-3, 5, -2]].</p>
<h4>Batas Cakupan</h4>
<p>Khusus gerak kanan dan bawah dengan syarat HP ≥ 1 di setiap sel; bila boleh bergerak 4-arah gunakan Binary Search + BFS.</p>
<h4>Keterkaitan</h4>
<p>Menjadi contoh klasik pentingnya memilih arah evaluasi pada 1.D sebelum membahas arah pengisian string 2D pada Bab 7. Sumber: Erickson, Algorithms (2019) §3.3; Kleinberg & Tardos, Algorithm Design (2006) §6.2.</p>
<h4>Kesalahan umum</h4>
<p>Mencoba DP arah maju dari (0,0) atau lupa menjepit batas bawah dengan max(1, ...) ketika sel memberi bonus HP besar (potion).</p>
</details>
<details>
<summary><h3>E. Cherry Pickup I: Dua Agen Simultan sebagai DP 3D Terkompresi</h3></summary>
<p><strong>Catatan:</strong> Berjalan dari (0,0) ke (N-1,N-1) lalu kembali tidak bisa dipecah menjadi dua kali greedy DP karena ceri yang diambil di perjalanan pergi menghilang saat pulang.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mengubah masalah perjalanan pergi-pulang menjadi dua orang berjalan serentak dari (0,0) ke (N-1,N-1) dalam t langkah agar tidak pernah mengambil ceri yang sama dua kali.</p>
<h4>Poin bahasan</h4>
<ul><li>Mengapa 2 kali Minimum/Maximum Path Sum berurutan gagal pada grid ceri</li><li>Ekuivalensi: 1 orang pergi + pulang sama dengan 2 orang bergerak serentak dari (0,0) ke (N-1,N-1)</li><li>Reduksi dimensi dari 4D (r1, c1, r2, c2) menjadi 3D (t, r1, r2) karena c1 = t - r1 dan c2 = t - r2</li><li>Penghindaran hitungan ganda: jika (r1, c1) == (r2, c2), tambahkan grid[r1][c1] satu kali saja</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Pada langkah ke-t = r1 + c1 = r2 + c2, posisi kedua agen sepenuhnya ditentukan oleh tiga koordinat (t, r1, r2) dengan empat kemungkinan transisi kombinasi arah (kanan/bawah × kanan/bawah).</p>
<h4>Rumus &amp; prosedur</h4>
<p>dp[t][r1][r2] = cherries(r1,c1,r2,c2) + max(dp[t-1][r1][r2], dp[t-1][r1-1][r2], dp[t-1][r1][r2-1], dp[t-1][r1-1][r2-1]). Kompleksitas O(N³) waktu, O(N²) ruang dengan rolling t.</p>
<h4>Contoh &amp; latihan</h4>
<p>Grid 3×3 [[0,1,-1],[1,0,-1],[1,1,1]]: dua kali DP terpisah akan mengambil semua 5 ceri di jalur kiri-bawah pada pergi dan melewatkan jalur atas; simulasi serentak membagi jalur orang 1 ke kanan-bawah dan orang 2 ke bawah-kanan hingga memungut seluruh 5 ceri valid. Latihan: Pada Cherry Pickup, mengapa kita tidak perlu menyimpan r1, c1, r2, c2 dalam tabel 4D?</p>
<h4>Batas Cakupan</h4>
<p>Khusus dua agen mulai dari (0,0) ke (N-1,N-1); variasi Cherry Pickup II (dua robot dari baris atas kiri & kanan) mengikuti pola 3D serupa (r, c1, c2).</p>
<h4>Keterkaitan</h4>
<p>Menutup Bab 6 dengan teknik reduksi state 4D→3D pada grid sebelum beralih ke DP dua-string pada Bab 7. Sumber: Kleinberg & Tardos, Algorithm Design (2006) §6.2; Aziz dkk., Elements of Programming Interviews in Python (2016) §16.3.</p>
<h4>Kesalahan umum</h4>
<p>Menghitung ceri dua kali ketika r1 == r2 dan c1 == c2, atau lupa menangani kondisi sel berduri (-1) yang langsung mengembalikan -inf.</p>
</details>
</details>
<details>
<summary><h2>Bab 7: String & Dua-Urutan 2D DP</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedah pola DP dua string (indeks i pada s1 dan j pada s2), mulai dari LCS dan Edit Distance hingga pencocokan pola wildcard dan regex.</p>
<details>
<summary><h3>A. Longest Common Subsequence (LCS) & Rekonstruksi String Hasil</h3></summary>
<p><strong>Catatan:</strong> LCS adalah fondasi seluruh soal perbandingan dua urutan di wawancara dan bioinformatika.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menghitung panjang LCS dua string dalam O(M·N) serta melacak mundur tabel 2D untuk mencetak string LCS-nya.</p>
<h4>Poin bahasan</h4>
<ul><li>Definisi dp[i][j]: panjang LCS antara prefiks s1[:i] dan s2[:j]</li><li>Jika s1[i-1] == s2[j-1]: dp[i][j] = 1 + dp[i-1][j-1]</li><li>Jika berbeda: dp[i][j] = max(dp[i-1][j], dp[i][j-1])</li><li>Rekonstruksi string: jalan mundur dari (M, N); jika karakter sama catat dan pindah ke (i-1, j-1), selain itu pilih arah nilai lebih besar</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Subsekuens bersama terpanjang dari S1 (panjang M) dan S2 (panjang N) adalah urutan karakter terpanjang yang muncul dengan urutan relatif sama di kedua string.</p>
<h4>Rumus &amp; prosedur</h4>
<p>dp[i][j] = 1 + dp[i-1][j-1] jika s1[i-1] == s2[j-1], selain itu max(dp[i-1][j], dp[i][j-1]). Kompleksitas O(M·N) waktu.</p>
<h4>Contoh &amp; latihan</h4>
<p>s1='abcde', s2='ace': kecocokan pada (a,a)→1, (c,c)→2, (e,e)→3 sehingga panjang LCS = 3 ('ace'). Latihan: Tentukan panjang LCS dan satu string hasilnya untuk s1 = 'AGGTAB' dan s2 = 'GXTXAYB'.</p>
<h4>Batas Cakupan</h4>
<p>Hanya untuk 2 string; LCS untuk ≥ 3 string memerlukan dimensi lebih tinggi dan jarang diminta di wawancara standar.</p>
<h4>Keterkaitan</h4>
<p>Membuka Bab 7 dari pola 2D grid Bab 6 menuju perbandingan dua string, sebagai dasar langsung 7.B dan 7.C. Sumber: Cormen dkk., Intro. Algorithms Ed. 4 (2022) §14.4; Kleinberg & Tardos, Algorithm Design (2006) §6.6.</p>
<h4>Kesalahan umum</h4>
<p>Mengira panjang LCS bisa dihitung dengan kompresi 1D jika soal juga meminta mencetak string LCS hasil rekonstruksi.</p>
</details>
<details>
<summary><h3>B. Longest Common Substring vs Longest Common Subsequence</h3></summary>
<p><strong>Catatan:</strong> Berbeda dengan subsekuens yang boleh melompat, substring wajib bersebelahan (kontigu) sehingga nilai dp wajib di-reset ke 0 saat karakter berbeda.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membedakan transisi saat s1[i-1] ≠ s2[j-1] antara Substring (reset ke 0) dan Subsequence (bawa max atas/kiri).</p>
<h4>Poin bahasan</h4>
<ul><li>Definisi dp[i][j]: panjang akhiran bersama (common suffix) yang BERAKHIR tepat di s1[i-1] dan s2[j-1]</li><li>Jika s1[i-1] == s2[j-1]: dp[i][j] = 1 + dp[i-1][j-1], perbarui best = max(best, dp[i][j])</li><li>Jika s1[i-1] ≠ s2[j-1]: dp[i][j] = 0 (rantai kontigu terputus)</li><li>Jawaban akhir adalah max seluruh sel tabel, bukan dp[M][N]</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Longest Common Substring (atau Maximum Length of Repeated Subarray) mencari segmen kontigu terpanjang yang identik pada kedua urutan.</p>
<h4>Rumus &amp; prosedur</h4>
<p>dp[i][j] = 1 + dp[i-1][j-1] jika A[i-1] == B[j-1] else 0; ans = max(ans, dp[i][j]). Kompleksitas O(M·N) waktu, O(min(M, N)) ruang.</p>
<h4>Contoh &amp; latihan</h4>
<p>A=[1,2,3,2,1], B=[3,2,1,4,7]. Kecocokan beruntun di (3,2,1) menghasilkan dp berturut-turut 1→2→3, sehingga ans = 3, sedangkan dp[5][5] = 0. Latihan: Mengapa jawaban Longest Common Substring tidak boleh diambil dari dp[M][N]?</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada DP O(M·N); pendekatan Suffix Automaton atau Rolling Hash + Binary Search O((M+N) log M) dibahas di Buku 25.</p>
<h4>Keterkaitan</h4>
<p>Berkontras langsung dengan LCS di 7.A sebelum memperluas transisi 3-arah pada Edit Distance di 7.C. Sumber: Laaksonen, Competitive Programmer's Handbook (2018) §7.5; Skiena, Algorithm Design Manual Ed. 3 (2020) §10.2.</p>
<h4>Kesalahan umum</h4>
<p>Mengambil nilai dp[M][N] sebagai jawaban akhir, atau meneruskan max(dp[i-1][j], dp[i][j-1]) saat karakter tidak cocok.</p>
</details>
<details>
<summary><h3>C. Edit Distance (Levenshtein: Insert, Delete, Replace) & Kompresi O(min(M, N))</h3></summary>
<p><strong>Catatan:</strong> Tiga operasi sunting (sisip, hapus, ganti) masing-masing memetakan langsung ke tiga tetangga tabel 2D.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menurunkan transisi Edit Distance antara dua kata dan mengompresi memorinya menggunakan 1 array ditambah variabel diagonal prev_diag.</p>
<h4>Poin bahasan</h4>
<ul><li>Base case bermakna: dp[i][0] = i (hapus i karakter) dan dp[0][j] = j (sisip j karakter)</li><li>Jika word1[i-1] == word2[j-1]: dp[i][j] = dp[i-1][j-1] (tanpa biaya)</li><li>Jika berbeda: 1 + min(dp[i][j-1] [insert], dp[i-1][j] [delete], dp[i-1][j-1] [replace])</li><li>Kompresi ruang ke O(min(M, N)) dengan menyimpan nilai dp[i-1][j-1] sebelum ditimpa</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Jarak Levenshtein adalah jumlah minimum operasi karakter tunggal (insert, delete, replace) untuk mengubah string S1 menjadi S2.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Jika s1[i-1] == s2[j-1]: dp[i][j] = dp[i-1][j-1]; else dp[i][j] = 1 + min(dp[i-1][j], dp[i][j-1], dp[i-1][j-1]).</p>
<h4>Contoh &amp; latihan</h4>
<p>Ubah 'horse' → 'ros': 'horse'→'rorse'(replace h→r), →'rose'(delete r), →'ros'(delete e) = 3 operasi. Tabel dp[5][3] bernilai 3. Latihan: Hitung Edit Distance antara 'intention' dan 'execution'.</p>
<h4>Batas Cakupan</h4>
<p>Untuk bobot operasi seragam bernilai 1; penyelarasan DNA dengan penalti gap khusus (Needleman-Wunsch) memakai pola sama dengan bobot berbeda.</p>
<h4>Keterkaitan</h4>
<p>Memperluas 7.A dengan biaya operasi sunting serta menjadi dasar studi kasus diff engine di 15.A. Sumber: Erickson, Algorithms (2019) §3.5; Aziz dkk., Elements of Programming Interviews in Python (2016) §16.2.</p>
<h4>Kesalahan umum</h4>
<p>Lupa mengisi base case baris 0 (0..N) dan kolom 0 (0..M), atau salah mengaitkan arah insert/delete meski nilainya simetris pada bobot seragam.</p>
</details>
<details>
<summary><h3>D. Distinct Subsequences & Interleaving String</h3></summary>
<p><strong>Catatan:</strong> Dua soal dua-urutan yang menguji pencacahan jalur pencocokan (Distinct Subsequences) dan kelayakan penggabungan dua string (Interleaving String).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Merumuskan DP pencacahan cara membentuk string target t dari subsekuens s dan menguji apakah s3 merupakan interleaving s1 dan s2.</p>
<h4>Poin bahasan</h4>
<ul><li>Distinct Subsequences: jika s[i-1] == t[j-1], jumlahkan cara pakai s[i-1] (dp[i-1][j-1]) + abaikan s[i-1] (dp[i-1][j])</li><li>Base case Distinct Subsequences: dp[i][0] = 1 (string t kosong selalu punya 1 cara)</li><li>Interleaving String: cek awal len(s1) + len(s2) == len(s3); k = i + j - 1</li><li>Transisi Interleaving: dp[i][j] = (dp[i-1][j] and s1[i-1]==s3[i+j-1]) or (dp[i][j-1] and s2[j-1]==s3[i+j-1])</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>String S3 adalah interleaving dari S1 dan S2 jika S3 tersusun dari semua karakter S1 dan S2 dengan mempertahankan urutan relatif masing-masing.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Distinct Subsequences 1D (j mundur): jika s[i-1] == t[j-1]: dp[j] += dp[j-1]. Interleaving: dp[0][0] = True.</p>
<h4>Contoh &amp; latihan</h4>
<p>Distinct Subsequences s='rabbbit', t='rabbit': tiga huruf 'b' pada s menghasilkan C(3,2) = 3 cara memilih dua 'b' untuk membentuk 'rabbit'. Latihan: Apakah s3 = 'aadbbcbcac' merupakan interleaving sah dari s1 = 'aabcc' dan s2 = 'dbbca'?</p>
<h4>Batas Cakupan</h4>
<p>Hanya untuk 2 string sumber; interleaving 3 string jarang ditanyakan dan membutuhkan tabel 3D.</p>
<h4>Keterkaitan</h4>
<p>Menerapkan pencacahan dan Boolean pada struktur 2D dari 7.A–7.C sebelum membahas supersequence di 7.E. Sumber: Kleinberg & Tardos, Algorithm Design (2006) §6.6; Aziz dkk., Elements of Programming Interviews in Python (2016) §16.2.</p>
<h4>Kesalahan umum</h4>
<p>Pada Interleaving String, lupa memeriksa len(s1) + len(s2) != len(s3) di awal sehingga mengembalikan True untuk s3 yang lebih pendek.</p>
</details>
<details>
<summary><h3>E. Shortest Common Supersequence & Minimum ASCII Delete Sum</h3></summary>
<p><strong>Catatan:</strong> Keduanya merupakan saudara dekat LCS: meminimalkan penghapusan karakter ekivalen dengan memaksimalkan karakter yang dipertahankan (LCS).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menurunkan Shortest Common Supersequence dari tabel LCS dan menghitung Minimum ASCII Delete Sum dengan memodifikasi nilai kecocokan.</p>
<h4>Poin bahasan</h4>
<ul><li>Panjang Shortest Common Supersequence (SCS) = M + N - len(LCS(s1, s2))</li><li>Rekonstruksi SCS: berjalan mundur di tabel LCS, sertakan karakter yang sama sekali saja dan sisipkan karakter tersisa yang dilewati</li><li>Minimum ASCII Delete Sum: alih-alih meminimalkan hapus, maksimalkan jumlah kode ASCII karakter bersama (atau hitung dp hapus langsung)</li><li>Relasi: Total_ASCII(s1) + Total_ASCII(s2) - 2 × Max_Common_ASCII_Subsequence</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Shortest Common Supersequence dari S1 dan S2 adalah string terpendek yang mengandung S1 dan S2 sekaligus sebagai subsekuens.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Min ASCII Delete Sum: dp[i][j] = dp[i-1][j-1] jika s1[i-1]==s2[j-1]; else min(ord(s1[i-1]) + dp[i-1][j], ord(s2[j-1]) + dp[i][j-1]).</p>
<h4>Contoh &amp; latihan</h4>
<p>s1='abac', s2='cab': LCS='ab' (panjang 2). Panjang SCS = 4 + 3 - 2 = 5, contoh hasilnya 'cabac' (mengandung 'abac' dan 'cab'). Latihan: Hitung panjang Shortest Common Supersequence untuk s1 = 'AGGTAB' dan s2 = 'GXTXAYB'.</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada 2 string; SCS untuk K string adalah masalah NP-hard.</p>
<h4>Keterkaitan</h4>
<p>Menghubungkan rekonstruksi LCS 7.A dengan biaya karakter berbobot 7.C sebelum beralih ke pencocokan pola pada 7.F. Sumber: Cormen dkk., Intro. Algorithms Ed. 4 (2022) §14.4; Erickson, Algorithms (2019) §3.5.</p>
<h4>Kesalahan umum</h4>
<p>Saat merekonstruksi SCS dari tabel LCS, lupa menambahkan sisa prefiks s1[:i] atau s2[:j] ketika salah satu indeks i atau j sudah mencapai 0 terlebih dahulu.</p>
</details>
<details>
<summary><h3>F. Regular Expression Matching ('.' & '*') vs Wildcard Matching ('?' & '*')</h3></summary>
<p><strong>Catatan:</strong> Perbedaan fatal yang sering menjebak kandidat: '*' di Wildcard berdiri sendiri (cocok 0+ karakter apa saja), sedangkan '*' di Regex terikat ke karakter sebelumnya (0+ pengulangan p[j-2]).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Merumuskan DP 2D untuk kedua jenis pencocokan pola dan menangani kasus pengulangan nol kali pada Regex '*'.</p>
<h4>Poin bahasan</h4>
<ul><li>Wildcard '*': dp[i][j] = dp[i][j-1] (cocok kosong) or dp[i-1][j] (serap 1+ karakter s[i-1])</li><li>Regex '*': p[j-1] == '*' merujuk elemen sebelumnya p[j-2]: nol kali (dp[i][j-2]) atau ≥ 1 kali (jika cocok(s[i-1], p[j-2]) dan dp[i-1][j])</li><li>Base case baris 0 pada Regex: pola seperti 'a*b*' dapat cocok dengan string kosong s = '' sehingga dp[0][j] = dp[0][j-2]</li><li>Kompleksitas O(M·N) waktu dan ruang (dapat dikompresi ke 1D)</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Pada Regex sederhana, '.' cocok dengan tepat 1 karakter sembarang dan 'x*' cocok dengan ≥ 0 kemunculan karakter x; pada Wildcard, '?' cocok 1 karakter dan '*' cocok ≥ 0 urutan karakter sembarang.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Regex saat p[j-1] == '*': dp[i][j] = dp[i][j-2] or (dp[i-1][j] and (p[j-2] == '.' or p[j-2] == s[i-1])).</p>
<h4>Contoh &amp; latihan</h4>
<p>Regex s='aab', p='c*a*b': pada p[1]='*' cocok 0 'c' (dp[0][2]=True); 'a*' menyerap dua 'a' ('aa'); 'b' cocok 'b' → True. Pada Wildcard s='adceb', p='*a*b' → True. Latihan: Pada Regex s = 'ab', p = '.*', mengapa hasilnya True?</p>
<h4>Batas Cakupan</h4>
<p>Hanya mencakup operator dasar ('.'/'*' dan '?'/'*'); mesin Regex penuh NFA/backreference dibahas pada Buku 03/Buku 22.</p>
<h4>Keterkaitan</h4>
<p>Menutup Bab 7 dengan pola 2D paling kompleks, lalu beralih ke DP rentang [i..j] pada Bab 8. Sumber: Skiena, Algorithm Design Manual Ed. 3 (2020) §10.2; Aziz dkk., Elements of Programming Interviews in Python (2016) §16.2.</p>
<h4>Kesalahan umum</h4>
<p>Lupa mengisi baris dp[0][j] untuk pola prefiks '*' seperti 'a*b*' terhadap string kosong, atau menyamakan semantik '*' Wildcard dengan '*' Regex.</p>
</details>
</details>
<details>
<summary><h2>Bab 8: Palindrom & Interval DP (Range DP)</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas pola DP pada rentang [i..j] di mana panjang interval L bertambah dari kecil ke besar, termasuk teknik membalik perspektif pada Burst Balloons.</p>
<details>
<summary><h3>A. Longest Palindromic Subsequence (Transisi Interval [i..j] & Hubungan LCS)</h3></summary>
<p><strong>Catatan:</strong> Palindrom adalah simetri dua ujung: jika s[i] == s[j], keduanya memperpanjang palindrom dalam [i+1..j-1] sebesar 2.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menyelesaikan Longest Palindromic Subsequence dengan Interval DP [i..j] serta memahami ekuivalensinya dengan LCS(s, reversed(s)).</p>
<h4>Poin bahasan</h4>
<ul><li>Definisi dp[i][j]: panjang subsekuens palindrom terpanjang pada substring s[i..j]</li><li>Jika s[i] == s[j]: dp[i][j] = 2 + dp[i+1][j-1]; selain itu max(dp[i+1][j], dp[i][j-1])</li><li>Urutan loop Interval DP: panjang L dari 2..N, atau i mundur dari N-1..0 dan j maju dari i+1..N-1</li><li>Ekuivalensi langsung: LPS(s) == LCS(s, s[::-1])</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Interval DP mendefinisikan state pada sub-segmen kontigu [i..j] yang bergantung pada sub-segmen lebih pendek di dalamnya.</p>
<h4>Rumus &amp; prosedur</h4>
<p>dp[i][i] = 1; untuk i = N-1..0, j = i+1..N-1: jika s[i] == s[j]: dp[i][j] = 2 + dp[i+1][j-1]; else dp[i][j] = max(dp[i+1][j], dp[i][j-1]).</p>
<h4>Contoh &amp; latihan</h4>
<p>s = 'bbbab': dp[0][4] menghasilkan 4 ('bbbb'). Untuk i=0, j=4: s[0]==s[4]=='b' → 2 + dp[1][3] ('bba'→2) = 4. Latihan: Hitung panjang Longest Palindromic Subsequence untuk s = 'cbbd'.</p>
<h4>Batas Cakupan</h4>
<p>Mencari panjang subsekuens palindrom; untuk substring palindrom kontigu lihat 8.B.</p>
<h4>Keterkaitan</h4>
<p>Menjembatani LCS dari 7.A ke pola Interval DP [i..j] yang dipakai di seluruh Bab 8. Sumber: Kleinberg & Tardos, Algorithm Design (2006) §6.5; Cormen dkk., Intro. Algorithms Ed. 4 (2022) §14.4.</p>
<h4>Kesalahan umum</h4>
<p>Mengisi tabel [i][j] dengan i berjalan maju 0..N-1 sehingga dp[i+1][j-1] belum terhitung saat dibutuhkan.</p>
</details>
<details>
<summary><h3>B. Palindromic Substrings & Longest Palindromic Substring via Tabel DP</h3></summary>
<p><strong>Catatan:</strong> Menentukan seluruh rentang [i..j] yang merupakan palindrom dalam O(N²) sekaligus menjadi tabel praproses untuk soal pemotongan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membangun tabel Boolean is_pal[i][j] untuk menghitung semua substring palindrom dan membandingkannya dengan Expand Around Center.</p>
<h4>Poin bahasan</h4>
<ul><li>Syarat is_pal[i][j]: s[i] == s[j] dan (j - i ≤ 2 atau is_pal[i+1][j-1])</li><li>Mengapa syarat j - i ≤ 2 menangani panjang 1 ('a'), 2 ('aa'), dan 3 ('aba') sekaligus</li><li>Perbandingan kompleksitas ruang: Tabel DP O(N²) vs Expand Around Center O(1) ruang</li><li>Kapan tabel DP O(N²) tetap wajib: saat nilai is_pal[i][j] dipakai berulang oleh soal lain (seperti 8.C)</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Tabel palindrom Boolean P[i][j] bernilai True jika dan hanya jika s[i..j] dibaca sama dari kiri ke kanan dan kanan ke kiri.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk i = N-1..0, j = i..N-1: jika s[i] == s[j] and (j - i ≤ 2 or is_pal[i+1][j-1]): is_pal[i][j] = True; count += 1.</p>
<h4>Contoh &amp; latihan</h4>
<p>s = 'aaa': pasangan valid (0,0), (1,1), (2,2), (0,1), (1,2), dan (0,2) karena s[0]==s[2] dan j-i=2 ≤ 2 → total 6 substring palindrom. Latihan: Sebutkan semua substring palindrom pada s = 'abba' dan panjang terpanjangnya.</p>
<h4>Batas Cakupan</h4>
<p>Berjalan dalam O(N²); algoritma Manacher O(N) untuk substring palindrom terpanjang dibahas pada Buku 25.</p>
<h4>Keterkaitan</h4>
<p>Menerapkan arah loop Interval DP 8.A ke tabel Boolean yang langsung dipakai di 8.C. Sumber: Aziz dkk., Elements of Programming Interviews in Python (2016) §16; Skiena, Algorithm Design Manual Ed. 3 (2020) §10.2.</p>
<h4>Kesalahan umum</h4>
<p>Lupa kondisi j - i ≤ 2 (atau salah menginisialisasi panjang 2) sehingga is_pal[i+1][j-1] terakses saat j = i + 1 (indeks terbalik).</p>
</details>
<details>
<summary><h3>C. Palindrome Partitioning II (Pemotongan Palindrom Minimum dalam O(N²))</h3></summary>
<p><strong>Catatan:</strong> Alih-alih mencari semua partisi dengan Backtracking O(N·2^N) (Buku 23), di sini kita hanya mencari jumlah potongan minimum dalam O(N²).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menggabungkan tabel is_pal[j][i] dengan DP 1D cuts[i] untuk meminimalkan jumlah pemotongan string menjadi palindrom.</p>
<h4>Poin bahasan</h4>
<ul><li>Definisi cuts[i]: jumlah potongan minimum untuk prefiks s[:i+1]</li><li>Jika is_pal[0][i] True, maka cuts[i] = 0 (tidak perlu dipotong sama sekali)</li><li>Jika tidak, cek semua titik potong j ∈ [1..i]: jika is_pal[j][i], maka cuts[i] = min(cuts[i], cuts[j-1] + 1)</li><li>Kompleksitas total O(N²) waktu (atau O(N) ruang bila memakai Expand Around Center langsung ke array cuts)</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Minimum Palindrome Partitioning meminimalkan k - 1 pemotongan pada S sehingga S = P_1 + P_2 + ... + P_k dengan tiap P_m palindrom.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk i = 0..N-1: jika is_pal[0][i]: cuts[i] = 0; else cuts[i] = min(cuts[j-1] + 1 untuk 1 ≤ j ≤ i dengan is_pal[j][i]).</p>
<h4>Contoh &amp; latihan</h4>
<p>s = 'aab': i=0('a')→0; i=1('aa' pal)→0; i=2('aab' bukan pal): cek j=2('b' pal)→cuts[1]+1 = 1. Hasil = 1 potongan ('aa' | 'b'). Latihan: Hitung jumlah potongan minimum untuk s = 'abcbm'.</p>
<h4>Batas Cakupan</h4>
<p>Mengembalikan jumlah potongan minimum; daftar semua partisi dibahas pada Backtracking Buku 23 Bab 13.A.</p>
<h4>Keterkaitan</h4>
<p>Menggabungkan partisi 1D dari 3.A dengan tabel palindrom dari 8.B sebelum masuk ke Interval DP titik belah pada 8.D. Sumber: Laaksonen, Competitive Programmer's Handbook (2018) §7; Erickson, Algorithms (2019) §3.3.</p>
<h4>Kesalahan umum</h4>
<p>Menulis solusi Interval DP O(N³) yang mencoba semua titik belah k di [i..j] padahal masalah pemotongan palindrom cukup diselesaikan dalam O(N²).</p>
</details>
<details>
<summary><h3>D. Burst Balloons: Memilih Balon Terakhir untuk Memisahkan Sub-Interval</h3></summary>
<p><strong>Catatan:</strong> Jika memilih balon mana yang meledak PERTAMA, tetangga kiri dan kanan saling menempel sehingga sub-masalah menjadi dependen; membalik menjadi balon TERAKHIR membuat kiri dan kanan independen.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Memecahkan Burst Balloons dalam O(N³) dengan memodelkan dp[l][r] sebagai koin maksimum dari memecahkan semua balon di antara batas tetap l dan r.</p>
<h4>Poin bahasan</h4>
<ul><li>Mengapa memilih balon pertama gagal: menghancurkan balon k mengubah tetangga bagi balon k-1 dan k+1</li><li>Trik balik perspektif: anggap balon k adalah yang TERAKHIR meledak di rentang terbuka (l, r)</li><li>Tambahkan padding 1 di kedua ujung: A = [1] + nums + [1]</li><li>Transisi: dp[l][r] = max_{l &lt; k &lt; r} (A[l]·A[k]·A[r] + dp[l][k] + dp[k][r])</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Pada interval terbuka (l, r), jika k adalah balon terakhir yang dipecahkan di dalamnya, maka seluruh balon di (l, k) dan (k, r) sudah habis sehingga tetangga k tepat saat meledak adalah A[l] dan A[r].</p>
<h4>Rumus &amp; prosedur</h4>
<p>A = [1] + nums + [1]; untuk panjang len = 2..N+1: untuk l = 0..N+1-len: r = l + len; dp[l][r] = max(A[l]*A[k]*A[r] + dp[l][k] + dp[k][r] untuk k in range(l+1, r)). Hasil = dp[0][N+1].</p>
<h4>Contoh &amp; latihan</h4>
<p>nums = [3, 1, 5, 8] → A = [1, 3, 1, 5, 8, 1]. Memecahkan 1→5→3→8 menghasilkan 3·1·5 + 3·5·8 + 1·3·8 + 1·8·1 = 15 + 120 + 24 + 8 = 167 maksimum. Latihan: Hitung koin maksimum Burst Balloons untuk nums = [3, 1, 5].</p>
<h4>Batas Cakupan</h4>
<p>Praktis hingga N ≤ 300–500 karena kompleksitas O(N³).</p>
<h4>Keterkaitan</h4>
<p>Menunjukkan pola klasik Interval DP titik belah k sebelum membahas Matrix Chain Multiplication & Cut Stick di 8.E. Sumber: Cormen dkk., Intro. Algorithms Ed. 4 (2022) §14.2; Kleinberg & Tardos, Algorithm Design (2006) §6.5.</p>
<h4>Kesalahan umum</h4>
<p>Mencoba memilih balon pertama yang meledak di rekursi, atau lupa menambahkan padding 1 di awal dan akhir array nums.</p>
</details>
<details>
<summary><h3>E. Matrix Chain Multiplication & Minimum Cost to Cut a Stick</h3></summary>
<p><strong>Catatan:</strong> Keluarga Interval DP O(N³) di mana biaya penggabungan dua interval bergantung pada ukuran batas luar interval tersebut.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Merumuskan Interval DP untuk meminimalkan perkalian skalar rantai matriks dan biaya memotong kayu pada titik-titik tertentu.</p>
<h4>Poin bahasan</h4>
<ul><li>Matrix Chain Multiplication: dimensi matriks i adalah p[i-1] × p[i]; membelah di k berbiaya p[i-1]·p[k]·p[j]</li><li>Min Cost to Cut a Stick: masukkan 0 dan N ke array cuts lalu urutkan</li><li>Biaya memotong batang interval [cuts[l], cuts[r]] di titik k adalah (cuts[r] - cuts[l]) + dp[l][k] + dp[k][r]</li><li>Kesamaan pola urutan loop panjang interval L dari 2 hingga jumlah titik</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Pada Minimum Cost to Cut a Stick, biaya pemotongan pertama di interval [cuts[l], cuts[r]] adalah panjang batang saat ini (cuts[r] - cuts[l]), terlepas dari posisi titik potong k di dalamnya.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Cut Stick: C = sorted([0] + cuts + [n]); dp[l][r] = (C[r] - C[l]) + min_{l &lt; k &lt; r} (dp[l][k] + dp[k][r]) untuk r - l ≥ 2.</p>
<h4>Contoh &amp; latihan</h4>
<p>n = 7, cuts = [1, 3, 4, 5] → C = [0, 1, 3, 4, 5, 7]. Potong di 3 dulu (biaya 7) menghasilkan [0,1,3] (potong 1, biaya 3) dan [3,4,5,7] (potong 5, biaya 4; lalu sisa [3,4,5] potong 4, biaya 2) sehingga total optimal 7 + 3 + 4 + 2 = 16 (lebih hemat daripada potong 4 dulu yang berbiaya 7 + 7 + 3 = 17). Latihan: Hitung biaya minimum memotong kayu panjang n = 9 dengan cuts = [5, 6, 1, 4, 2].</p>
<h4>Batas Cakupan</h4>
<p>Menggunakan kompleksitas O(M³) dengan M = len(cuts); optimasi Knuth's Optimization O(M²) berada di ranah Buku 25.</p>
<h4>Keterkaitan</h4>
<p>Menutup Bab 8 dengan pola Interval DP klasik sebelum beralih ke State Machine DP di Bab 9. Sumber: Cormen dkk., Intro. Algorithms Ed. 4 (2022) §14.2; Erickson, Algorithms (2019) §3.7.</p>
<h4>Kesalahan umum</h4>
<p>Pada Cut a Stick, lupa mengurutkan array cuts sebelum memasukkan 0 dan n, atau memakai nilai n sebagai ukuran tabel alih-alih jumlah titik potong M.</p>
</details>
</details>
<details>
<summary><h2>Bab 9: State Machine DP: Best Time to Buy and Sell Stock</h2></summary>
<p><strong>Catatan:</strong> Bab ini memodelkan seri masalah jual-beli saham sebagai mesin status berhingga (Finite State Machine), sehingga variasi cooldown, biaya transaksi, dan batas K transaksi semuanya mengikuti satu kerangka seragam.</p>
<details>
<summary><h3>A. Memodelkan State Kepemilikan Saham (Hold vs Sold/Rest)</h3></summary>
<p><strong>Catatan:</strong> Alih-alih melacak kapan membeli dan menjual secara terpisah, cukup lacak profit maksimum pada tiap status di akhir hari ke-i.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membangun diagram transisi antar-status (memegang saham vs tidak memegang saham) untuk menerjemahkan aturan perdagangan ke rumus DP O(1) ruang.</p>
<h4>Poin bahasan</h4>
<ul><li>Status hold: profit maksimum di akhir hari i jika sedang memegang 1 saham</li><li>Status free/cash: profit maksimum di akhir hari i jika tidak memegang saham</li><li>Inisialisasi hari ke-0 atau sebelum hari ke-0: hold = -inf (atau -prices[0]), cash = 0</li><li>Setiap panah transisi pada diagram FSM langsung menjadi satu ekspresi di dalam max(...)</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>State Machine DP mendefinisikan vektor status S_i ∈ R^k pada langkah waktu i di mana setiap komponen hanya bergantung pada komponen S_{i-1} melalui transisi aksi valid.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Kerangka dasar: hold = max(hold, cash - price); cash = max(cash, hold + price).</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada hari ke-0 dengan harga 7: sebelum hari 0 hold = -inf, cash = 0. Setelah memproses harga 7: hold = max(-inf, 0 - 7) = -7; cash = max(0, -inf + 7) = 0. Latihan: Jika pada hari ke-1 harga turun menjadi 1, berapa nilai (hold, cash) yang baru?</p>
<h4>Batas Cakupan</h4>
<p>Mengasumsikan maksimal 1 saham dapat dipegang pada satu waktu (tidak boleh menumpuk saham atau short-selling).</p>
<h4>Keterkaitan</h4>
<p>Membuka Bab 9 dengan abstraksi State Machine yang langsung diterapkan pada Stock I–IV di 9.B–9.E. Sumber: Aziz dkk., Elements of Programming Interviews in Python (2016) §16; Laaksonen, Competitive Programmer's Handbook (2018) §7.</p>
<h4>Kesalahan umum</h4>
<p>Menginisialisasi hold = 0 alih-alih -inf atau -prices[0], sehingga mesin mengira boleh menjual saham tanpa pernah membelinya.</p>
</details>
<details>
<summary><h3>B. Stock I (1 Transaksi) & Stock II (Tak Terbatas Transaksi)</h3></summary>
<p><strong>Catatan:</strong> Dua kasus dasar yang memperlihatkan perbedaan satu baris kode antara 'maksimal 1 beli' (cash awal selalu 0) dan 'boleh beli ulang'.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menyelesaikan Stock I dan Stock II dalam waktu O(N) dan ruang O(1) menggunakan State Machine maupun interpretasi Greedy.</p>
<h4>Poin bahasan</h4>
<ul><li>Stock I (1 transaksi): beli hanya boleh dari modal awal 0 → hold = max(hold, -price); sell = max(sell, hold + price)</li><li>Stock II (tak terbatas): beli memakai profit saat ini → hold = max(hold, cash - price); cash = max(cash, hold + price)</li><li>Ekuivalensi Stock II dengan penjumlahan seluruh kenaikan harian positif max(0, prices[i] - prices[i-1])</li><li>Memastikan urutan pembaruan variabel atau menyimpannya ke variabel sementara</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Stock I memaksimalkan prices[j] - prices[i] untuk i &lt; j, sedangkan Stock II memaksimalkan jumlah selisih k pasangan beli-jual tak tumpang tindih.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Stock I: min_p = inf, ans = 0; untuk p ∈ prices: min_p = min(min_p, p), ans = max(ans, p - min_p). Stock II FSM: hold, cash = -inf, 0; untuk p ∈ prices: hold, cash = max(hold, cash - p), max(cash, hold + p).</p>
<h4>Contoh &amp; latihan</h4>
<p>prices = [7, 1, 5, 3, 6, 4]. Stock I: min_p=1, max profit = 6 - 1 = 5. Stock II: beli 1 jual 5 (+4), beli 3 jual 6 (+3), total profit = 7. Latihan: Hitung profit maksimum Stock I dan Stock II untuk prices = [3, 2, 6, 5, 0, 3].</p>
<h4>Batas Cakupan</h4>
<p>Tanpa biaya transaksi dan tanpa masa tunggu (cooldown); keduanya ditambahkan pada 9.C dan 9.D.</p>
<h4>Keterkaitan</h4>
<p>Menerapkan model 9.A pada dua kasus dasar sebelum menambahkan status ke-3 (cooldown) pada 9.C. Sumber: Aziz dkk., Elements of Programming Interviews in Python (2016) §5.6; Cormen dkk., Intro. Algorithms Ed. 4 (2022) §14.3.</p>
<h4>Kesalahan umum</h4>
<p>Pada Stock I, menulis hold = max(hold, sell - price) sehingga secara tidak sengaja mengizinkan transaksi kedua.</p>
</details>
<details>
<summary><h3>C. Stock with Cooldown (Transisi State 3-Status: Hold, Sold, Rest)</h3></summary>
<p><strong>Catatan:</strong> Aturan 'wajib istirahat 1 hari setelah menjual' dipecah dengan memisahkan status baru saja menjual (sold) dari status bebas siap beli (rest).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Merancang FSM 3-status (hold, sold, rest) untuk menyelesaikan Stock with Cooldown dalam O(N) waktu dan O(1) ruang.</p>
<h4>Poin bahasan</h4>
<ul><li>Tiga status di akhir hari i: hold (pegang saham), sold (baru jual tepat hari ini), rest (tidak pegang dan boleh beli)</li><li>Transisi hold: tetap hold, atau beli dari status rest → max(hold, rest - price)</li><li>Transisi sold: hanya bisa berasal dari menjual status hold → hold + price</li><li>Transisi rest: tetap rest, atau baru selesai cooldown dari sold kemarin → max(rest, sold)</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Kendala cooldown 1 hari memutus transisi langsung dari aksi jual ke aksi beli pada hari berikutnya melalui status perantara sold → rest.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Awal: hold = -inf, sold = 0, rest = 0. Tiap hari p: hold_n = max(hold, rest - p); sold_n = hold + p; rest_n = max(rest, sold); update ketiganya serentak. Hasil = max(sold, rest).</p>
<h4>Contoh &amp; latihan</h4>
<p>prices = [1, 2, 3, 0, 2]. Hari 0 (1): hold=-1, sold=-inf, rest=0. Hari 1 (2): hold=-1, sold=1, rest=0. Hari 2 (3): hold=-1, sold=2, rest=1. Hari 3 (0): hold=max(-1, 1-0)=1, sold=-1, rest=max(1,2)=2. Hari 4 (2): hold=1, sold=3, rest=2 → max(3,2)=3! Latihan: Telusuri (hold, sold, rest) untuk prices = [1, 2, 4].</p>
<h4>Batas Cakupan</h4>
<p>Khusus masa tunggu 1 hari; untuk cooldown D hari, beli pada hari i mengambil nilai rest dari hari i - D.</p>
<h4>Keterkaitan</h4>
<p>Memperluas FSM 2-status dari 9.B menjadi 3-status dan menjadi bekal pembatasan jumlah transaksi pada 9.D–9.E. Sumber: Kleinberg & Tardos, Algorithm Design (2006) §6.2; Laaksonen, Competitive Programmer's Handbook (2018) §7.</p>
<h4>Kesalahan umum</h4>
<p>Memperbarui variabel sold sebelum rest atau hold memakai nilai sold_lama tanpa menyimpannya ke variabel sementara, sehingga merusak aturan cooldown 1 hari.</p>
</details>
<details>
<summary><h3>D. Stock with Transaction Fee & Stock III (Maksimal 2 Transaksi)</h3></summary>
<p><strong>Catatan:</strong> Memasukkan biaya transaksi cukup mengurangi fee satu kali (saat beli atau saat jual), sedangkan batas 2 transaksi cukup dilacak dengan 4 variabel status.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menyelesaikan Stock with Transaction Fee dan Stock III (maksimal 2 transaksi) dalam ruang O(1) dan waktu O(N).</p>
<h4>Poin bahasan</h4>
<ul><li>Transaction Fee: hold = max(hold, cash - price); cash = max(cash, hold + price - fee)</li><li>Stock III (maks 2 transaksi): 4 status berturut-turut: buy1, sell1, buy2, sell2</li><li>Transisi berantai: buy1 = max(buy1, -p); sell1 = max(sell1, buy1 + p); buy2 = max(buy2, sell1 - p); sell2 = max(sell2, buy2 + p)</li><li>Mengapa pembaruan berurutan dalam satu loop pada Stock III tetap aman (beli dan jual di hari sama memberi profit +0)</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Stock III memaksimalkan total profit dengan paling banyak 2 transaksi jual-beli yang tidak saling tumpang tindih.</p>
<h4>Rumus &amp; prosedur</h4>
<p>buy1 = buy2 = -inf; sell1 = sell2 = 0. Untuk p ∈ prices: buy1 = max(buy1, -p); sell1 = max(sell1, buy1+p); buy2 = max(buy2, sell1-p); sell2 = max(sell2, buy2+p). Hasil = sell2.</p>
<h4>Contoh &amp; latihan</h4>
<p>prices = [3, 3, 5, 0, 0, 3, 1, 4]. Transaksi 1: beli 0 jual 3 (+3); Transaksi 2: beli 1 jual 4 (+3), total sell2 = 6. Latihan: Hitung profit maksimum Transaction Fee pada prices = [1, 3, 2, 8, 4, 9] dengan fee = 2.</p>
<h4>Batas Cakupan</h4>
<p>Pendekatan 4 variabel khusus K = 2; untuk batas K transaksi sembarang gunakan generalisasi array di 9.E.</p>
<h4>Keterkaitan</h4>
<p>Menyiapkan transisi dari 2 transaksi ke K transaksi umum pada 9.E. Sumber: Aziz dkk., Elements of Programming Interviews in Python (2016) §5.7; Skiena, Algorithm Design Manual Ed. 3 (2020) §10.1.</p>
<h4>Kesalahan umum</h4>
<p>Pada Transaction Fee, memotong biaya fee dua kali (saat beli DAN saat jual), atau pada Stock III lupa bahwa sell2 otomatis mencakup kasus hanya melakukan 0 atau 1 transaksi.</p>
</details>
<details>
<summary><h3>E. Stock IV: Maksimal K Transaksi (DP O(N·K) & Optimasi Greedy saat K ≥ N//2)</h3></summary>
<p><strong>Catatan:</strong> Jika K sangat besar (misal K = 10^9 pada N = 1000), alokasi tabel N×K memicu MLE/TLE sehingga wajib direduksi langsung ke Stock II.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menggeneralisasi pola Stock III ke array buy[K+1] dan sell[K+1] serta memangkas K ≥ N // 2 menjadi solusi Greedy O(N).</p>
<h4>Poin bahasan</h4>
<ul><li>Optimasi krusial: satu transaksi butuh minimal 2 hari (beli + jual), sehingga jika K ≥ N // 2, jumlah transaksi tak terbatas (Stock II)</li><li>Generalisasi K transaksi: buy[j] = max(buy[j], sell[j-1] - p); sell[j] = max(sell[j], buy[j] + p) untuk j = 1..K</li><li>Inisialisasi: buy = [-inf]*(K+1), sell = [0]*(K+1)</li><li>Kompleksitas O(N · min(K, N)) waktu dan O(min(K, N)) ruang</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Stock IV adalah generalisasi berparameter K dari masalah perdagangan saham berhingga dengan jumlah transaksi maksimum min(K, ⌊N/2⌋).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Jika K ≥ len(prices)//2: kembalikan sum(max(0, prices[i]-prices[i-1]) for i in range(1, len(prices))). Selain itu jalankan loop j = 1..K pada buy[j], sell[j] dan kembalikan sell[K].</p>
<h4>Contoh &amp; latihan</h4>
<p>K = 2, prices = [2, 4, 1]. Setelah memproses harga hari pertama 2: buy=[-inf,-2,-2], sell=[0,0,0]; harga 4: sell[1]=2, sell[2]=2; harga 1: buy[2]=1; hasil akhir sell[2] = 2. Latihan: Mengapa kasus K = 10^5 dengan len(prices) = 1000 dapat langsung diselesaikan dalam O(N) tanpa tabel DP?</p>
<h4>Batas Cakupan</h4>
<p>Khusus transaksi saham tunggal per waktu; optimasi Alien's Trick (WQS Binary Search) O(N log C) berada di Buku 25.</p>
<h4>Keterkaitan</h4>
<p>Menutup Bab 9 dengan generalisasi lengkap State Machine DP sebelum beralih ke struktur pohon pada Bab 10. Sumber: Laaksonen, Competitive Programmer's Handbook (2018) §7; Cormen dkk., Intro. Algorithms Ed. 4 (2022) §14.3.</p>
<h4>Kesalahan umum</h4>
<p>Langsung mengalokasikan array berukuran K = 10^9 tanpa mengecek kondisi K ≥ N // 2 terlebih dahulu.</p>
</details>
</details>
<details>
<summary><h2>Bab 10: Tree DP & DAG DP Wawancara</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas DP pada struktur non-linear (pohon biner/N-ary dan graf berarah asiklik) menggunakan penelusuran DFS post-order.</p>
<details>
<summary><h3>A. Pola Umum Tree DP Post-Order: Mengembalikan Tupel Status ke Induk</h3></summary>
<p><strong>Catatan:</strong> Pada pohon, sub-masalah bagi simpul u adalah sub-pohon anak-anaknya; setiap anak mengembalikan vektor status kecil (2–3 nilai) ke induknya.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Merumuskan Tree DP menggunakan rekursi post-order yang mengembalikan tupel status per simpul tanpa tabel array indeks.</p>
<h4>Poin bahasan</h4>
<ul><li>Mengapa evaluasi post-order (kiri → kanan → induk) adalah urutan topologis alami pada pohon</li><li>Struktur nilai kembali berupa tupel status (misal (ambil, lewati) atau (dengan_akar, tanpa_akar))</li><li>Base case pada simpul None: kembalikan nilai netral (0, 0) atau sentinel sesuai makna status</li><li>Kompleksitas O(N) waktu dan O(H) ruang call stack</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Tree DP mendefinisikan tabel dp[u][state] pada setiap simpul pohon u, yang nilainya dihitung hanya dari dp[v][*] milik anak-anak langsung v ∈ children(u).</p>
<h4>Rumus &amp; prosedur</h4>
<p>def dfs(u): jika u is None return base_tuple; left = dfs(u.left); right = dfs(u.right); return combine(u.val, left, right).</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada sub-pohon berdaun tunggal bernilai 5: dfs(None) mengembalikan (0, 0), lalu dfs(daun) mengembalikan (rob=5, skip=0). Induk menggabungkan kedua tupel anak. Latihan: Apa urutan penelusuran pohon yang wajib dipakai untuk Tree DP dan mengapa?</p>
<h4>Batas Cakupan</h4>
<p>Khusus pohon berakar (rooted tree); masalah graf bersiklus umum tidak dapat langsung memakai DFS post-order tanpa DAG/SCC.</p>
<h4>Keterkaitan</h4>
<p>Melanjutkan konsep state status dari Bab 9 ke struktur pohon dari Buku 23 Bab 3, sebagai dasar House Robber III pada 10.B. Sumber: Erickson, Algorithms (2019) §3.8; Laaksonen, Competitive Programmer's Handbook (2018) §14.1.</p>
<h4>Kesalahan umum</h4>
<p>Mencoba menyimpan memoization pada TreeNode padahal setiap simpul pohon hanya dikunjungi tepat satu kali oleh induknya (tidak ada tumpang tindih antar-cabang pohon).</p>
</details>
<details>
<summary><h3>B. House Robber III: Rob vs Skip pada Binary Tree</h3></summary>
<p><strong>Catatan:</strong> Memperluas House Robber linear (Bab 2.B) ke pohon biner: merampok induk melarang merampok kedua anaknya, tetapi melewati induk membebaskan kedua anak memilih yang terbaik.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menyelesaikan House Robber III dalam O(N) menggunakan tupel 2-status (rob, skip) di setiap simpul.</p>
<h4>Poin bahasan</h4>
<ul><li>Status rob: simpul u dirampok → u.val + left.skip + right.skip</li><li>Status skip: simpul u dilewati → max(left.rob, left.skip) + max(right.rob, right.skip)</li><li>Pentingnya max() pada status skip: melewati u tidak mewajibkan anak harus dirampok (anak boleh ikut skip jika lebih untung)</li><li>Jawaban akhir di akar: max(dfs(root))</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Maximum Weight Independent Set pada pohon memaksimalkan bobot himpunan simpul tanpa pasangan induk-anak yang keduanya terpilih.</p>
<h4>Rumus &amp; prosedur</h4>
<p>def dfs(u): if not u: return (0, 0); l = dfs(u.left); r = dfs(u.right); rob = u.val + l[1] + r[1]; skip = max(l) + max(r); return (rob, skip).</p>
<h4>Contoh &amp; latihan</h4>
<p>Pohon: akar 3, anak kiri 4 (anak 1, 3), anak kanan 5 (anak None, 1). Daun: 1→(1,0), 3→(3,0), 1→(1,0). Simpul 4: rob=4+0+0=4, skip=1+3=4 → (4,4). Simpul 5: rob=5+0=5, skip=1 → (5,1). Akar 3: rob=3+4+1=8, skip=max(4,4)+max(5,1)=9 → hasil 9 (4+5). Latihan: Hitung hasil jika nilai akar diubah dari 3 menjadi 10.</p>
<h4>Batas Cakupan</h4>
<p>Khusus pohon biner atau N-ary; untuk pohon tak berakar tanpa akar tetap, pilih sembarang simpul sebagai akar.</p>
<h4>Keterkaitan</h4>
<p>Menghubungkan House Robber 2.B dengan pola tupel status 10.A sebelum membahas 3-status pada Binary Tree Cameras di 10.C. Sumber: Erickson, Algorithms (2019) §3.8; Cormen dkk., Intro. Algorithms Ed. 4 (2022) §14.3.</p>
<h4>Kesalahan umum</h4>
<p>Menulis skip = left_rob + right_rob (memaksa anak dirampok saat induk dilewati) sehingga gagal pada contoh pohon 4-1-None-None-2-3.</p>
</details>
<details>
<summary><h3>C. Binary Tree Cameras: 3-State Tree DP (Needs-Cover, Has-Camera, Covered)</h3></summary>
<p><strong>Catatan:</strong> Sebuah kamera mengawasi induknya, dirinya sendiri, dan kedua anaknya; menempatkan kamera secara serakah dari bawah ke atas juga ekivalen dengan 3-state Tree DP.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Memodelkan kebutuhan pengawasan kamera pada pohon biner dengan 3 status DP atau evaluasi post-order serakah.</p>
<h4>Poin bahasan</h4>
<ul><li>Status 0 (needs_cover): simpul belum diawasi, mewajibkan induknya memasang kamera</li><li>Status 1 (has_camera): simpul dipasangi kamera, sehingga mengawasi diri sendiri dan induk</li><li>Status 2 (covered): simpul sudah diawasi oleh salah satu anaknya tanpa kamera di dirinya sendiri</li><li>Base case None mengembalikan status 2 (covered) agar daun tidak memaksa pemasangan kamera di None</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Minimum Dominating Set pada pohon biner memilih subset simpul kamera terkecil sehingga setiap simpul bertetangga dengan atau merupakan kamera.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Post-order: jika left == 0 or right == 0: cams += 1, return 1; jika left == 1 or right == 1: return 2; else return 0. Di akar: jika dfs(root) == 0: cams += 1.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pohon rantai 3 simpul 1→2→3: simpul 3 (anak None→2,2) mengembalikan 0 (butuh kamera). Simpul 2 melihat anak=0 → pasang kamera (cams=1), return 1. Akar 1 melihat anak=1 → return 2 (sudah diawasi). Total = 1 kamera di simpul 2. Latihan: Berapa kamera minimum untuk pohon rantai 4 simpul 1→2→3→4?</p>
<h4>Batas Cakupan</h4>
<p>Khusus cakupan jarak 1 sisi (kamera mengawasi tetangga langsung); cakupan jarak K sisi dibahas pada buku teks algoritma lanjut.</p>
<h4>Keterkaitan</h4>
<p>Memperluas 10.B dari 2 status ke 3 status sebelum membahas aliran koin dan rerooting di 10.D. Sumber: Kleinberg & Tardos, Algorithm Design (2006) §6.2; Laaksonen, Competitive Programmer's Handbook (2018) §14.1.</p>
<h4>Kesalahan umum</h4>
<p>Mengembalikan status 0 untuk anak None (memaksa semua daun memasang kamera), atau lupa mengecek kondisi akhir jika akar sendiri mengembalikan status 0.</p>
</details>
<details>
<summary><h3>D. Distribute Coins in Binary Tree & Sum of Distances in Tree (Rerooting Dasar)</h3></summary>
<p><strong>Catatan:</strong> Menghitung aliran berlebih antar sub-pohon dengan satu kali post-order, lalu mengenal ide Rerooting DP (2x DFS: bawah→atas lalu atas→bawah).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menghitung total perpindahan koin minimum dengan DFS aliran berlebih serta memahami pola Rerooting dua-fase pada Sum of Distances in Tree.</p>
<h4>Poin bahasan</h4>
<ul><li>Distribute Coins: kelebihan koin di simpul u adalah balance = u.val + l_bal + r_bal - 1</li><li>Setiap sisi yang menghubungkan u dengan anak menyalurkan tepat |l_bal| + |r_bal| langkah koin</li><li>Sum of Distances in Tree: DFS 1 menghitung count[u] (ukuran sub-pohon) dan ans[0] (total jarak dari akar 0)</li><li>DFS 2 (Rerooting): saat memindahkan akar dari parent u ke anak v, ans[v] = ans[u] - count[v] + (N - count[v])</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Rerooting DP menghitung jawaban untuk setiap simpul sebagai akar dalam O(N) total dengan memperbarui kontribusi simpul di dalam sub-pohon v (mendekat 1 langkah) dan di luar sub-pohon v (menjauh 1 langkah).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Distribute Coins: moves += abs(l_bal) + abs(r_bal); return u.val + l_bal + r_bal - 1. Rerooting: ans[v] = ans[u] + N - 2 * count[v].</p>
<h4>Contoh &amp; latihan</h4>
<p>Distribute Coins pohon [3, 0, 0] (akar 3, dua daun 0): daun kiri balance -1 (butuh 1), daun kanan balance -1 (butuh 1). Total moves = | -1 | + | -1 | = 2. Latihan: Pada Sum of Distances pohon 3 simpul 0–1 dan 0–2 (N=3, ans[0]=2, count[1]=1), hitung ans[1] dengan rumus rerooting.</p>
<h4>Batas Cakupan</h4>
<p>Menjelaskan intuisi dasar Rerooting wawancara; variasi Rerooting aljabar kompleks berada di Buku 25.</p>
<h4>Keterkaitan</h4>
<p>Melengkapi Tree DP satu-fase (10.A–10.C) dengan teknik dua-fase sebelum beralih ke graf berarah asiklik di 10.E. Sumber: Laaksonen, Competitive Programmer's Handbook (2018) §14.2–§14.3; Cormen dkk., Intro. Algorithms Ed. 4 (2022) §14.3.</p>
<h4>Kesalahan umum</h4>
<p>Pada Rerooting, lupa bahwa memindahkan akar ke anak v memperpendek jarak semua simpul di sub-pohon v sebanyak 1 dan memperpanjang jarak (N - count[v]) simpul di luarnya sebanyak 1.</p>
</details>
<details>
<summary><h3>E. DAG DP pada Wawancara: Longest Path & Counting Paths pada Graf Asiklik</h3></summary>
<p><strong>Catatan:</strong> Setiap masalah DP merupakan penelusuran jalur pada DAG state; ketika soal memberi graf DAG eksplisit, kita bisa menjalankan DP sesuai urutan Topological Sort.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menghitung panjang lintasan terpanjang dan banyaknya lintasan pada Directed Acyclic Graph (DAG) menggunakan Kahn's Algorithm + DP.</p>
<h4>Poin bahasan</h4>
<ul><li>Mengapa graf umum tidak punya DP jalur terpanjang, sedangkan DAG selalu memilikinya</li><li>Dua cara implementasi: Top-Down DFS + memoization (aman karena bebas siklus) atau Bottom-Up sepanjang urutan Topological Sort</li><li>Counting Paths dari s ke t: ways[s] = 1, untuk tiap u di urutan topologi dan v ∈ adj[u]: ways[v] += ways[u]</li><li>Longest Path in DAG: dist[v] = max(dist[v], dist[u] + w(u, v))</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>DAG DP mengevaluasi relasi dp[v] = f({dp[u] | (u, v) ∈ E}) mengikuti urutan topologis sehingga semua pendahulu u dipastikan selesai sebelum v.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk setiap u dalam topological_order: untuk setiap (v, w) ∈ adj[u]: ways[v] = (ways[v] + ways[u]) % MOD; dist[v] = max(dist[v], dist[u] + w).</p>
<h4>Contoh &amp; latihan</h4>
<p>DAG: 0→1, 0→2, 1→3, 2→3, 3→4. ways[0]=1 → ways[1]=1, ways[2]=1 → ways[3]=1+1=2 → ways[4]=2 jalur. Kompleksitas O(V + E). Latihan: Jika ditambahkan sisi langsung 0→3 pada DAG tersebut, berapa nilai akhir ways[4]?</p>
<h4>Batas Cakupan</h4>
<p>Khusus graf asiklik (DAG); untuk graf berbobot dengan siklus (tanpa siklus negatif), gunakan Dijkstra/Bellman-Ford di Buku 23.</p>
<h4>Keterkaitan</h4>
<p>Menutup Bab 10 dengan menyatukan Topological Sort (Buku 23 Bab 9) dan DP, sebelum memasuki Bitmask DP di Bab 11. Sumber: Erickson, Algorithms (2019) §3.3; Cormen dkk., Intro. Algorithms Ed. 4 (2022) §22.2.</p>
<h4>Kesalahan umum</h4>
<p>Menjalankan relaksasi DP tanpa urutan topologi (misal urutan indeks 0..V-1) saat nomor simpul tidak terurut topologis.</p>
</details>
</details>
<details>
<summary><h2>Bab 11: Bitmask DP & State Compression Wawancara (N ≤ 20)</h2></summary>
<p><strong>Catatan:</strong> Ketika ukuran himpunan input sangat kecil (N ≤ 20), seluruh subset pilihan yang sudah diambil dapat dikemas ke dalam satu bilangan bulat N-bit sebagai kunci state DP.</p>
<details>
<summary><h3>A. Operasi Bitmask Dasar untuk Himpunan Bagian (Set, Clear, Check, Iterasi)</h3></summary>
<p><strong>Catatan:</strong> Menguasai 5 operasi bitwise ini membuat kode Bitmask DP ringkas, cepat, dan mudah dibaca pewawancara.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Memetakan himpunan bagian dari N elemen ke integer 0..(2^N - 1) menggunakan operasi bitwise standar.</p>
<h4>Poin bahasan</h4>
<ul><li>Cek apakah elemen i ada di mask: (mask & (1 &lt;&lt; i)) != 0 atau (mask &gt;&gt; i) & 1</li><li>Tambahkan elemen i ke mask: mask | (1 &lt;&lt; i)</li><li>Hapus atau balik elemen i: mask & ~(1 &lt;&lt; i) atau mask ^ (1 &lt;&lt; i)</li><li>Cek semua elemen terpakai (full mask): (1 &lt;&lt; N) - 1</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Bitmask N-bit merepresentasikan himpunan bagian S ⊆ {0, ..., N-1} melalui bilangan bulat m = ∑_{i ∈ S} 2^i.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Jumlah state = 2^N; untuk N = 15, 2^15 = 32.768; untuk N = 20, 2^20 = 1.048.576.</p>
<h4>Contoh &amp; latihan</h4>
<p>N = 4, mask = 0b0101 (desimal 5) berarti elemen {0, 2} terpilih. Menambahkan elemen 1: 5 | (1 &lt;&lt; 1) = 0b0111 (7). Mengecek elemen 2: (5 &gt;&gt; 2) & 1 = 1 (ada). Latihan: Jika N = 5 dan mask = 13 (biner 01101), elemen indeks mana saja yang sudah aktif dan berapa nilai full mask-nya?</p>
<h4>Batas Cakupan</h4>
<p>Praktis di wawancara untuk N ≤ 20; untuk N &gt; 22 ukuran array 2^N melampaui batas memori dan waktu.</p>
<h4>Keterkaitan</h4>
<p>Membuka Bab 11 dengan perangkat bitwise sebelum diaplikasikan ke Partition K Subsets (11.B) dan TSP (11.C). Sumber: Laaksonen, Competitive Programmer's Handbook (2018) §10.1–§10.2; Aziz dkk., Elements of Programming Interviews in Python (2016) §4.1.</p>
<h4>Kesalahan umum</h4>
<p>Lupa tanda kurung pada operator bit (prioritas `&lt;&lt;` lebih tinggi dari `&`, namun `==` lebih tinggi dari `&` sehingga `mask & 1 &lt;&lt; i == 0` salah dievaluasi).</p>
</details>
<details>
<summary><h3>B. Partition to K Equal Sum Subsets via Bitmask DP O(N · 2^N)</h3></summary>
<p><strong>Catatan:</strong> Solusi Bitmask DP O(N · 2^N) jauh lebih stabil terhadap kasus uji ekstrem dibanding Backtracking murni.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menyelesaikan Partition to K Equal Sum Subsets dengan satu array dp[mask] yang menyimpan sisa jumlah bucket aktif saat ini.</p>
<h4>Poin bahasan</h4>
<ul><li>State tunggal dp[mask]: menyimpan jumlah modulo target dari elemen-elemen di mask (-1 jika mask belum valid)</li><li>Mengapa tidak perlu menyimpan indeks bucket saat ini: jumlah total di mask otomatis menentukan bucket aktif</li><li>Transisi: jika dp[mask] + nums[i] ≤ target, maka next_rem = (dp[mask] + nums[i]) % target</li><li>Jawaban akhir: dp[(1 &lt;&lt; N) - 1] == 0</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Pada Bitmask Partition, mask valid jika seluruh subset pembentuknya dapat mengisi bucket-bucket berkapasitas target secara berurutan tanpa melampaui kapasitas target.</p>
<h4>Rumus &amp; prosedur</h4>
<p>dp = [-1] * (1 &lt;&lt; N); dp[0] = 0. Untuk mask = 0..(1&lt;&lt;N)-1: jika dp[mask] == -1 continue; untuk i = 0..N-1: jika not (mask & (1&lt;&lt;i)) dan dp[mask] + nums[i] ≤ target: dp[mask | (1&lt;&lt;i)] = (dp[mask] + nums[i]) % target.</p>
<h4>Contoh &amp; latihan</h4>
<p>nums = [4, 3, 2, 3, 5, 2, 1], k = 4 (total=20, target=5). dp[0]=0. Ambil 4 (mask=0000001)→dp=4; tambah 1 (mask=1000001)→(4+1)%5=0 (bucket 1 penuh!). Hingga full mask bernilai 0 → True. Kompleksitas O(N · 2^N). Latihan: Mengapa kondisi dp[mask] + nums[i] ≤ target wajib diperiksa sebelum operasi modulo?</p>
<h4>Batas Cakupan</h4>
<p>Efektif hingga N ≤ 16–20 sesuai batas soal standar; alternatif Backtracking + pruning dibahas pada Buku 23 Bab 13.E.</p>
<h4>Keterkaitan</h4>
<p>Menerapkan operasi bitmask 11.A ke masalah partisi K himpunan yang lebih cepat dari Backtracking Buku 23. Sumber: Laaksonen, Competitive Programmer's Handbook (2018) §10.5; Skiena, Algorithm Design Manual Ed. 3 (2020) §10.</p>
<h4>Kesalahan umum</h4>
<p>Lupa mengecek sum(nums) % k != 0 di awal, atau lupa mengabaikan state dengan dp[mask] == -1 di dalam loop mask.</p>
</details>
<details>
<summary><h3>C. Traveling Salesman Problem (TSP) Skala Kecil & Shortest Path Visiting All Nodes</h3></summary>
<p><strong>Catatan:</strong> Membutuhkan state pasangan (mask_sudah_dikunjungi, posisi_simpul_terakhir) untuk melacak di mana agen berada sekarang.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menyelesaikan masalah kunjungan seluruh simpul berbiaya minimum dengan Bitmask DP (Held-Karp) dan Multi-Source BFS Bitmask.</p>
<h4>Poin bahasan</h4>
<ul><li>State TSP: dp[mask][u] = biaya minimum mengunjungi himpunan mask dan berakhir di simpul u</li><li>Transisi TSP: dp[mask | (1&lt;&lt;v)][v] = min(..., dp[mask][u] + dist[u][v])</li><li>Shortest Path Visiting All Nodes (graf tak berbobot, boleh kunjungi ulang): BFS pada state (u, mask)</li><li>Inisialisasi BFS Multi-Source: masukkan semua (i, 1 &lt;&lt; i) pada jarak 0; berhenti saat mask == (1 &lt;&lt; N) - 1</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Algoritma Held-Karp menyelesaikan TSP dalam O(N² · 2^N) waktu dan O(N · 2^N) ruang, jauh lebih baik daripada pencarian brute-force O(N!).</p>
<h4>Rumus &amp; prosedur</h4>
<p>BFS All Nodes: queue = deque([(i, 1&lt;&lt;i, 0) for i in range(N)]); visited = {(i, 1&lt;&lt;i)}. Saat pop (u, mask, d): jika mask == full_mask return d; untuk v ∈ adj[u]: nm = mask | (1&lt;&lt;v); jika (v, nm) ∉ visited: push (v, nm, d+1).</p>
<h4>Contoh &amp; latihan</h4>
<p>Graf bintang 4 simpul (0 terhubung ke 1, 2, 3): mulai dari (1, 0010)→(0, 0011)→(2, 0111)→(0, 0111)→(3, 1111) menempuh 4 langkah. Kompleksitas O(N · 2^N) untuk graf tak berbobot. Latihan: Mengapa pada Shortest Path Visiting All Nodes kita harus menandai visited berupa pasangan (u, mask) bukan u saja?</p>
<h4>Batas Cakupan</h4>
<p>Khusus N ≤ 12–16; untuk TSP skala ratusan simpul gunakan metode aproksimasi atau heuristik di Buku 11.</p>
<h4>Keterkaitan</h4>
<p>Menambahkan parameter posisi u pada bitmask 11.B sebelum beralih ke Bitmask Game Theory di 11.D. Sumber: Laaksonen, Competitive Programmer's Handbook (2018) §10.5; Cormen dkk., Intro. Algorithms Ed. 4 (2022) §35.2.</p>
<h4>Kesalahan umum</h4>
<p>Pada Shortest Path Visiting All Nodes, memakai visited[u] saja sehingga agen dilarang kembali ke simpul pusat (seperti simpul 0 pada graf bintang) untuk mencapai cabang lain.</p>
</details>
<details>
<summary><h3>D. Can I Win (Game Theory + Bitmask Memoization)</h3></summary>
<p><strong>Catatan:</strong> Menggabungkan permainan dua pemain optimal (Minimax) dengan bitmask angka 1..M yang sudah terpakai.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menentukan apakah pemain pertama pasti menang pada permainan pemilihan angka kumulatif menggunakan memoization bitmask.</p>
<h4>Poin bahasan</h4>
<ul><li>Filter matematis awal: jika total 1..M &lt; target, langsung return False; jika target ≤ 0, return True</li><li>State permainan: cukup integer bitmask (sisa target otomatis = desiredTotal - sum(angka_terpakai))</li><li>Aturan kemenangan pemain aktif: menang jika ada angka i belum dipakai sehingga i ≥ rem ATAU lawan kalah setelah memilih i (not can_win(mask | (1&lt;&lt;i), rem - i))</li><li>Memoization memo[mask] memangkas pohon permainan dari O(M!) menjadi O(M · 2^M)</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Pada permainan zero-sum dua pemain berinformasi sempurna, suatu posisi adalah Winning State (P-win) jika terdapat minimal satu langkah sah menuju Losing State bagi lawan.</p>
<h4>Rumus &amp; prosedur</h4>
<p>def win(mask, rem): jika mask ∈ memo return memo[mask]; untuk i = 1..M: jika not (mask & (1&lt;&lt;(i-1))): jika i ≥ rem or not win(mask | (1&lt;&lt;(i-1)), rem - i): memo[mask] = True; return True. memo[mask] = False; return False.</p>
<h4>Contoh &amp; latihan</h4>
<p>maxChoosable = 10, desiredTotal = 11. Pemain 1 pilih angka berapa pun k ∈ [1..10], sisa = 11 - k ∈ [1..10]. Pemain 2 selalu dapat langsung memilih angka sisa tersebut jika belum terpakai (atau 10 jika k=1), sehingga Pemain 1 pasti kalah (False)! Latihan: Tentukan hasil Can I Win untuk maxChoosable = 4, desiredTotal = 6.</p>
<h4>Batas Cakupan</h4>
<p>Praktis untuk maxChoosable ≤ 20; permainan serupa tanpa batas pilihan unik (Nim/Stone Game) dibahas di Bab 12.</p>
<h4>Keterkaitan</h4>
<p>Menghubungkan Bitmask Memoization Bab 11 dengan pola Minimax Game Theory DP pada Bab 12. Sumber: Laaksonen, Competitive Programmer's Handbook (2018) §10.5; Aziz dkk., Elements of Programming Interviews in Python (2016) §16.</p>
<h4>Kesalahan umum</h4>
<p>Lupa mengecek kondisi total jumlah 1..M &lt; desiredTotal di awal (berakibat salah mengembalikan hasil atau TLE), atau menyertakan parameter rem ke kunci memo padahal rem ditentukan unik oleh mask.</p>
</details>
<details>
<summary><h3>E. Batas Praktis Bitmask DP di Wawancara (N ≤ 20 vs N &gt; 20)</h3></summary>
<p><strong>Catatan:</strong> Mengetahui ambang batas N adalah cara tercepat menentukan apakah bitmask aman ditulis dalam batas waktu 1–2 detik.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mengkalibrasi anggaran kompleksitas 2^N berdasarkan nilai N pada batasan soal wawancara serta mengenali teknik alternatif saat N &gt; 20.</p>
<h4>Poin bahasan</h4>
<ul><li>N ≤ 12: O(N!) dan O(N²·2^N) aman</li><li>N ≤ 16: O(N²·2^N) ≈ 1,6×10^7 operasi masih sangat aman</li><li>N ≤ 20: O(N·2^N) ≈ 2×10^7 operasi aman; hindari loop O(N²) di dalam setiap mask</li><li>N = 21..40: Bitmask penuh 2^N memicu TLE/MLE → beralih ke Meet-in-the-Middle (N/2 ≤ 20) atau Greedy/DP Polinomial</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Batas kelayakan komputasi wawancara mengasumsikan batas anggaran sekitar 10^7–10^8 operasi sederhana per kasus uji.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Anggaran cepat: hitung N · 2^N; jika hasilnya ≤ 2×10^7, Bitmask DP layak digunakan; jika N &gt; 22, cari struktur lain (interval, greedy, atau graf).</p>
<h4>Contoh &amp; latihan</h4>
<p>Jika pewawancara memberi N = 15 kota untuk TSP, 15² · 2^15 ≈ 7,4×10^6 operasi (Bitmask DP optimal). Jika N dinaikkan ke 1000 kota, Bitmask DP mustahil dan pertanyaan berubah menjadi aproksimasi MST atau Dijkstra. Latihan: Hitung perkiraan jumlah operasi O(N · 2^N) untuk N = 18 dan N = 25.</p>
<h4>Batas Cakupan</h4>
<p>Untuk wawancara standar; teknik lanjut Sum over Subsets (SOS DP) O(N · 2^N) untuk konvolusi bitmask dibahas di Buku 25.</p>
<h4>Keterkaitan</h4>
<p>Menutup Bab 11 dengan kalibrasi kompleksitas sebelum memasuki Game Theory & Probabilitas DP pada Bab 12. Sumber: Laaksonen, Competitive Programmer's Handbook (2018) §1, §10.5; Skiena, Algorithm Design Manual Ed. 3 (2020) §10.</p>
<h4>Kesalahan umum</h4>
<p>Mencoba menulis Bitmask DP pada array berukuran N = 50 hanya karena terbiasa memakai pola subset, menyebabkan MemoryError.</p>
</details>
</details>
<details>
<summary><h2>Bab 12: Game Theory DP & Probabilitas DP Dasar</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedah pola Minimax DP untuk permainan dua pemain berurutan (zero-sum) serta perhitungan ekspektasi/probabilitas pada papan langkah acak.</p>
<details>
<summary><h3>A. Pola Minimax DP: Predict the Winner & Stone Game</h3></summary>
<p><strong>Catatan:</strong> Alih-alih melacak skor Pemain 1 dan Pemain 2 secara terpisah, cukup lacak selisih skor (Skor Pemain Aktif - Skor Lawan).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menyelesaikan Predict the Winner menggunakan Interval DP selisih skor relatif dan memahami sifat paritas Stone Game I.</p>
<h4>Poin bahasan</h4>
<ul><li>Definisi dp[l][r]: selisih skor maksimum (Pemain Aktif - Lawan) yang bisa diraih dari sub-array nums[l..r]</li><li>Transisi Minimax: dp[l][r] = max(nums[l] - dp[l+1][r], nums[r] - dp[l][r-1])</li><li>Mengapa tanda minus (-) muncul: nilai dp[l+1][r] adalah keunggulan lawan pada giliran berikutnya</li><li>Pemain 1 menang (atau seri) jika dp[0][N-1] ≥ 0</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Pada permainan zero-sum dua pemain, nilai posisi dari sudut pandang pemain aktif adalah skor langkah sekarang dikurangi nilai posisi optimal lawan setelahnya.</p>
<h4>Rumus &amp; prosedur</h4>
<p>dp[i][i] = nums[i]; untuk l = N-2..0, r = l+1..N-1: dp[l][r] = max(nums[l] - dp[l+1][r], nums[r] - dp[l][r-1]).</p>
<h4>Contoh &amp; latihan</h4>
<p>nums = [1, 5, 2]. Panjang 1: dp[0][0]=1, dp[1][1]=5, dp[2][2]=2. Panjang 2: dp[0][1]=max(1-5, 5-1)=4; dp[1][2]=max(5-2, 2-5)=3. Panjang 3: dp[0][2]=max(1-3, 2-4) = -2 &lt; 0 → Pemain 1 kalah (False). Latihan: Hitung selisih skor akhir dp[0][3] untuk nums = [1, 5, 233, 7].</p>
<h4>Batas Cakupan</h4>
<p>Khusus mengambil dari ujung kiri atau kanan array; variasi mengambil 1..2X tumpukan dibahas pada 12.B.</p>
<h4>Keterkaitan</h4>
<p>Melanjutkan konsep Winning State 11.D ke permainan nilai skor pada array interval Bab 8, menuju varian Stone Game di 12.B. Sumber: Aziz dkk., Elements of Programming Interviews in Python (2016) §16; Kleinberg & Tardos, Algorithm Design (2006) §6.5.</p>
<h4>Kesalahan umum</h4>
<p>Menjumlahkan (+ dp[l+1][r]) alih-alih mengurangkan (- dp[l+1][r]), atau melacak dua variabel skor terpisah secara tidak perlu.</p>
</details>
<details>
<summary><h3>B. Stone Game II–IV: State Indeks + Parameter Langkah M</h3></summary>
<p><strong>Catatan:</strong> Menunjukkan cara memodifikasi Minimax DP ketika jumlah batu yang boleh diambil bergantung pada langkah sebelumnya atau bilangan kuadrat.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menurunkan transisi Top-Down/Bottom-Up untuk Stone Game II (parameter M) dan Stone Game IV (kuadrat sempurna).</p>
<h4>Poin bahasan</h4>
<ul><li>Stone Game II: state (i, M) menyimpan skor maksimum pemain aktif mulai indeks i dengan batas ambil 1 ≤ X ≤ 2M</li><li>Trik suffix_sum[i]: skor terbaik pemain aktif = suffix_sum[i] - min_{1 ≤ X ≤ 2M} dfs(i + X, max(M, X))</li><li>Stone Game IV (ambil k² batu): dp[n] = True jika ada k ≥ 1 dengan k² ≤ n sehingga dp[n - k²] == False</li><li>Optimasi early break pada Stone Game IV seketika ditemukan langkah pemenang</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Pada permainan zero-sum berjumlah total konstan (suffix_sum[i]), memaksimalkan skor sendiri ekivalen dengan meminimalkan skor maksimum yang dapat diperoleh lawan dari sisa tumpukan.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Stone Game II: jika i + 2*M ≥ N, kembalikan suffix_sum[i]; else suffix_sum[i] - min(dfs(i + x, max(M, x)) for x in range(1, 2*M + 1)).</p>
<h4>Contoh &amp; latihan</h4>
<p>Stone Game IV n = 4: dp[0]=F, dp[1]=T (ambil 1), dp[2]=F (ambil 1→dp[1]=T), dp[3]=T (ambil 1→dp[2]=F), dp[4]=T (langsung ambil 4→dp[0]=F). Latihan: Tentukan apakah Alice menang pada Stone Game IV untuk n = 7.</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada Stone Game II & IV sebagai pola wawancara; kasus khusus Stone Game I (selalu True jika N genap) cukup dijelaskan lewat pewarnaan genap-ganjil.</p>
<h4>Keterkaitan</h4>
<p>Memperluas 12.A dengan parameter langkah M dan mengaitkannya ke permainan kuadrat seperti 3.C sebelum membahas teori paritas di 12.C. Sumber: Laaksonen, Competitive Programmer's Handbook (2018) §7, §25; Erickson, Algorithms (2019) §3.3.</p>
<h4>Kesalahan umum</h4>
<p>Pada Stone Game II, mencoba menghitung skor kedua pemain secara terpisah tanpa suffix_sum sehingga transisi menjadi rumit dan rawan salah tanda.</p>
</details>
<details>
<summary><h3>C. Nim Game & Pola Paritas Matematika vs DP O(N²)</h3></summary>
<p><strong>Catatan:</strong> Jebakan umum: menulis DP O(N·K) pada soal permainan ketika input N = 10^9 sebenarnya dirancang untuk solusi matematika O(1) atau O(log N).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membedakan permainan yang butuh DP penuh dari permainan yang menyederhana menjadi pola periodik/paritas (Nim & Divisor Game).</p>
<h4>Poin bahasan</h4>
<ul><li>Nim Game (ambil 1..3 batu): n % 4 != 0 selalu menang dalam O(1), DP O(N) TLE untuk N = 2^31 - 1</li><li>Divisor Game (kurangi faktor x &lt; N): DP kecil untuk N = 1..10 mengungkap pola N genap menang, N ganjil kalah</li><li>Metode wawancara: selalu uji N = 1, 2, 3, 4, 5, 6 secara manual atau via DP kecil untuk melihat pola periodik</li><li>Teorema Sprague-Grundy (sekilas): XOR jumlah tumpukan pada multi-pile Nim</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Posisi kalah (N-loss / P-position) bersifat periodik jika hasil dp[n] berulang dengan periode konstan C untuk semua n ≥ n_0.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Nim 1-tumpukan (ambil 1..k): menang ↔ n % (k + 1) ≠ 0. Multi-tumpukan: menang ↔ (n_1 ⊕ n_2 ⊕ ... ⊕ n_m) ≠ 0.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada Nim ambil 1..3 batu: n=1(W), 2(W), 3(W), 4(L), 5(W), 6(W), 7(W), 8(L). Karena n = 4·k selalu memaksa pemain aktif menyisakan 4k-1, 4k-2, atau 4k-3 yang semuanya posisi menang bagi lawan, O(1) cek n % 4 != 0. Latihan: Pada permainan ambil 1, 2, atau 4 batu, tentukan nilai N ∈ {1..10} mana saja yang merupakan posisi kalah.</p>
<h4>Batas Cakupan</h4>
<p>Teori Sprague-Grundy mendalam untuk permainan graf berarah umum berada di Buku 25.</p>
<h4>Keterkaitan</h4>
<p>Menjadi penyeimbang kritis bagi 12.A–12.B agar tidak memaksakan DP pada N raksasa sebelum beralih ke DP Probabilitas di 12.D. Sumber: Laaksonen, Competitive Programmer's Handbook (2018) §25.1–§25.2; Cormen dkk., Intro. Algorithms Ed. 4 (2022) §14.</p>
<h4>Kesalahan umum</h4>
<p>Langsung menulis array DP berukuran N pada Nim Game tanpa melihat batasan N ≤ 2^31 - 1.</p>
</details>
<details>
<summary><h3>D. Knight Probability in Chessboard (DP Probabilitas Grid 3D)</h3></summary>
<p><strong>Catatan:</strong> Peluang bertahan setelah K langkah adalah rata-rata peluang bertahan dari 8 posisi tujuan kuda yang valid di papan N×N.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menghitung probabilitas bidak kuda tetap berada di papan catur N×N setelah tepat K langkah acak menggunakan DP 3D terkompresi O(N²).</p>
<h4>Poin bahasan</h4>
<ul><li>Definisi dp[step][r][c]: peluang kuda berada di (r, c) setelah step langkah (atau peluang tetap di papan mulai dari (r, c) untuk sisa step)</li><li>8 vektor gerak kuda: (±2, ±1) dan (±1, ±2), masing-masing berpeluang 1/8</li><li>Kompresi ruang dari O(K·N²) menjadi O(N²) memakai dua matriks cur_dp dan next_dp</li><li>Kompleksitas waktu O(K · N² · 8) = O(K · N²)</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>DP probabilitas merambatkan massa peluang dari distribusi awal P_0(r_0, c_0) = 1.0 melalui matriks transisi Markov P_{t}(nr, nc) = ∑_{(r,c)} (1/8) · P_{t-1}(r, c).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Awal: dp[row][column] = 1.0. Ulangi K kali: next_dp = nol; untuk tiap (r, c) dengan dp[r][c] &gt; 0: untuk 8 arah (nr, nc) di dalam papan: next_dp[nr][nc] += dp[r][c] / 8.0; dp = next_dp. Hasil = sum seluruh sel dp.</p>
<h4>Contoh &amp; latihan</h4>
<p>N = 3, K = 2, start = (0, 0). Langkah 1: dari (0,0) hanya (1,2) dan (2,1) yang di dalam papan, masing-masing 1/8 (total di papan 2/8 = 0,25). Langkah 2: dari (1,2) ada 2 sel valid (0,0), (2,0); dari (2,1) ada 2 sel valid (0,0), (0,2). Total = 4 × (1/64) = 0,0625. Latihan: Hitung probabilitas bertahan untuk N = 3, K = 1, start = (1, 1) (pusat papan).</p>
<h4>Batas Cakupan</h4>
<p>Praktis untuk papan kecil N ≤ 25 dan K ≤ 100; eksponensiasi matriks untuk K sangat besar berada di Buku 25.</p>
<h4>Keterkaitan</h4>
<p>Memperkenalkan DP probabilitas pada grid sebelum dioptimasi dengan Sliding Window pada New 21 Game di 12.E. Sumber: Laaksonen, Competitive Programmer's Handbook (2018) §7.3; Aziz dkk., Elements of Programming Interviews in Python (2016) §16.3.</p>
<h4>Kesalahan umum</h4>
<p>Membagi total sel valid yang ada di dalam papan (misal 1/2 alih-alih 1/8) padahal kuda tetap memilih dari 8 arah secara acak seragam dan keluar papan berarti gagal.</p>
</details>
<details>
<summary><h3>E. New 21 Game: DP Probabilitas + Sliding Window Sum O(N)</h3></summary>
<p><strong>Catatan:</strong> Tanpa Sliding Window, menghitung dp[i] = (1/maxPts) * sum(dp[i-1..i-maxPts]) memakan O(N·maxPts) dan terkena TLE.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mengoptimalkan transisi DP probabilitas rentang tetap dari O(N·K) menjadi O(N) menggunakan akumulasi Sliding Window.</p>
<h4>Poin bahasan</h4>
<ul><li>Definisi dp[x]: peluang mencapai total poin tepat x (atau peluang menang mulai dari poin x)</li><li>Aturan berhenti: jika poin sudah ≥ K, pemain berhenti mengambil kartu (bukan lagi sumber transisi ke poin lebih besar)</li><li>Sliding Window windowSum = jumlah dp[j] yang aktif di rentang [i - maxPts .. min(i - 1, K - 1)]</li><li>Kasus tepi: jika K == 0 atau N ≥ K - 1 + maxPts, peluang menang langsung 1.0</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Pada rantai Markov seragam berjarak langkah 1..W, peluang dp[i] adalah rata-rata W nilai sebelumnya yang masih berstatus aktif (&lt; K).</p>
<h4>Rumus &amp; prosedur</h4>
<p>dp[0] = 1.0, windowSum = 1.0. Untuk i = 1..N: dp[i] = windowSum / maxPts; jika i &lt; K: windowSum += dp[i]; jika i - maxPts ≥ 0 dan i - maxPts &lt; K: windowSum -= dp[i - maxPts]. Hasil = sum(dp[K:N+1]).</p>
<h4>Contoh &amp; latihan</h4>
<p>N = 6, K = 1, maxPts = 10. Karena K = 1, begitu poin ≥ 1 berhenti; peluang mendapat 1..6 dari 1..10 adalah 6/10 = 0,6. Jika N = 10, K = 1, maxPts = 10 → hasil 1,0. Latihan: Hitung hasil New 21 Game untuk N = 2, K = 2, maxPts = 2.</p>
<h4>Batas Cakupan</h4>
<p>Khusus pengambilan kartu seragam diskret 1..maxPts; distribusi probabilitas tak seragam memerlukan penjumlahan berbobot.</p>
<h4>Keterkaitan</h4>
<p>Menutup Bab 12 dengan kombinasi DP Probabilitas dan Sliding Window (Buku 22), sebelum masuk ke Counting DP di Bab 13. Sumber: Cormen dkk., Intro. Algorithms Ed. 4 (2022) §14; Laaksonen, Competitive Programmer's Handbook (2018) §7.</p>
<h4>Kesalahan umum</h4>
<p>Tetap memasukkan dp[i] ke windowSum ketika i ≥ K (padahal pemain sudah berhenti menarik kartu saat poin mencapai K), atau lupa memeriksa kasus K == 0.</p>
</details>
</details>
<details>
<summary><h2>Bab 13: Counting DP & Math-Adjacent DP</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedah pola DP pencacahan (counting) yang banyak memakai modulo 10^9 + 7, mulai dari bilangan Catalan (Unique BST), graf transisi keypad, hingga profil kolom Domino Tiling.</p>
<details>
<summary><h3>A. Unique Binary Search Trees (Bilangan Catalan via DP O(N²))</h3></summary>
<p><strong>Catatan:</strong> Berbeda dari Unique BST II (Buku 23) yang membangkitkan semua pohon, di sini kita hanya menghitung jumlah struktur BST unik dari N simpul.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menurunkan rumus rekurensi bilangan Catalan G[n] = ∑ G[j-1] · G[n-j] dengan memilih setiap nilai j ∈ [1..n] sebagai akar.</p>
<h4>Poin bahasan</h4>
<ul><li>Definisi G[n]: banyaknya BST unik berjumlah tepat n simpul</li><li>Jika j dipilih sebagai akar, sub-pohon kiri punya j - 1 simpul dan kanan punya n - j simpul</li><li>Perkalian independen: F(j, n) = G[j - 1] · G[n - j]</li><li>Base case G[0] = 1 (pohon kosong) dan G[1] = 1; total kompleksitas O(N²) waktu, O(N) ruang</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Bilangan Catalan ke-N memenuhi C_n = ∑_{i=0..n-1} C_i · C_{n-1-i} = C(2n, n) / (n + 1).</p>
<h4>Rumus &amp; prosedur</h4>
<p>G = [0]*(n+1); G[0] = G[1] = 1. Untuk i = 2..n: untuk j = 1..i: G[i] += G[j - 1] * G[i - j].</p>
<h4>Contoh &amp; latihan</h4>
<p>n = 3: G[2] = G[0]·G[1] + G[1]·G[0] = 2. G[3] = G[0]·G[2] + G[1]·G[1] + G[2]·G[0] = 2 + 1 + 2 = 5 BST unik. Latihan: Hitung nilai G[4] menggunakan rumus Catalan DP.</p>
<h4>Batas Cakupan</h4>
<p>Menghitung jumlah struktur pohon; membangkitkan seluruh objek TreeNode dibahas pada Divide & Conquer Buku 23 Bab 14.B.</p>
<h4>Keterkaitan</h4>
<p>Membuka Bab 13 dari pola Counting DP Catalan sebelum beralih ke transisi graf konstan pada Knight Dialer di 13.B. Sumber: Cormen dkk., Intro. Algorithms Ed. 4 (2022) §14.5; Erickson, Algorithms (2019) §3.7.</p>
<h4>Kesalahan umum</h4>
<p>Menginisialisasi G[0] = 0 sehingga hasil perkalian untuk cabang kosong selalu menjadi 0.</p>
</details>
<details>
<summary><h3>B. Knight Dialer (Matriks Transisi Keypad 10-State)</h3></summary>
<p><strong>Catatan:</strong> Angka pada keypad telepon membentuk graf berarah tetap berjumlah 10 simpul (angka 5 terisolasi tanpa lompatan valid).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menghitung banyaknya nomor telepon panjang N yang dapat ditekan kuda catur dalam O(N) waktu dan O(1) ruang.</p>
<h4>Poin bahasan</h4>
<ul><li>Peta tetangga kuda tetap: 0→{4,6}, 1→{6,8}, 2→{7,9}, 3→{4,8}, 4→{0,3,9}, 5→{}, 6→{0,1,7}, 7→{2,6}, 8→{1,3}, 9→{2,4}</li><li>State dp[d]: jumlah nomor yang berakhir di digit d setelah langkah saat ini</li><li>Transisi: next_dp[nxt] = (next_dp[nxt] + dp[d]) % MOD untuk setiap nxt ∈ jumps[d]</li><li>Optimasi simetri state atau eksponensiasi matriks O(log N) untuk N = 10^9</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Knight Dialer menghitung jumlah lintasan panjang N - 1 sisi pada graf berarah tetap 10 simpul dengan aturan lompatan kuda.</p>
<h4>Rumus &amp; prosedur</h4>
<p>dp = [1]*10; ulangi n - 1 kali: ndp = [0]*10; untuk d = 0..9: untuk nxt ∈ jumps[d]: ndp[nxt] = (ndp[nxt] + dp[d]) % MOD; dp = ndp. Hasil = sum(dp) % MOD.</p>
<h4>Contoh &amp; latihan</h4>
<p>n = 1: sum([1]*10) = 10. n = 2: digit 5 menerima 0, digit 4 & 6 menerima 3, sisanya menerima 2 → total = 20 nomor valid. Latihan: Hitung jumlah nomor valid untuk n = 3 pada Knight Dialer.</p>
<h4>Batas Cakupan</h4>
<p>Khusus papan keypad standar 4×3 dengan '*' dan '#' dilarang; N ≤ 5000 memakai DP O(N), sedangkan N = 10^9 memakai eksponensiasi matriks (Buku 25).</p>
<h4>Keterkaitan</h4>
<p>Menyederhanakan transisi kuda dari 12.D menjadi graf 10-state konstan yang mirip pola vokal di 13.C. Sumber: Laaksonen, Competitive Programmer's Handbook (2018) §7; Skiena, Algorithm Design Manual Ed. 3 (2020) §10.1.</p>
<h4>Kesalahan umum</h4>
<p>Lupa memasukkan angka 5 pada kasus n = 1 (untuk n = 1, diam di angka 5 menghasilkan 1 nomor valid sehingga totalnya 10, bukan 9).</p>
</details>
<details>
<summary><h3>C. Count Vowels Permutation & Student Attendance Record II</h3></summary>
<p><strong>Catatan:</strong> Dua soal Counting DP ber-state kecil konstan (5 huruf vokal dan 6 kombinasi absensi) yang selalu dapat dikompresi ke O(1) ruang.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Merumuskan vektor transisi state konstan modulo 10^9 + 7 untuk pembatasan urutan huruf vokal dan aturan kehadiran siswa.</p>
<h4>Poin bahasan</h4>
<ul><li>Count Vowels Permutation: 5 variabel (a, e, i, o, u) diperbarui serentak sesuai aturan graf vokal</li><li>Student Attendance Record II: state (absences ∈ {0,1}, trailing_lates ∈ {0,1,2}) menghasilkan hanya 2×3 = 6 status</li><li>Menangani aksi 'P' (reset late ke 0), 'L' (late + 1 jika &lt; 2), dan 'A' (absent + 1 jika == 0 dan reset late)</li><li>Penggunaan modulo 10^9 + 7 di setiap penjumlahan agar nilai tetap kecil dan cepat di Python</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>DP State Terhingga Berdimensi Konstan memelihara vektor berukuran tetap K (misal K = 5 atau K = 6) yang diperbarui N kali dalam O(N) waktu dan O(1) ruang.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Vowels: a_n = e + i + u; e_n = a + i; i_n = e + o; o_n = i; u_n = i + o (semuanya % MOD). Hasil akhir = (a + e + i + o + u) % MOD.</p>
<h4>Contoh &amp; latihan</h4>
<p>Vowels n = 1: (1,1,1,1,1) → 5. n = 2: a=3, e=2, i=2, o=1, u=2 → total = 10 string valid. Latihan: Pada Student Attendance Record II, mengapa saat menambah karakter 'P' (Present) nilai trailing_lates wajib di-reset ke 0?</p>
<h4>Batas Cakupan</h4>
<p>Berjalan dalam O(N) waktu untuk N ≤ 10^5; eksponensiasi matriks O(log N) berada di Buku 25.</p>
<h4>Keterkaitan</h4>
<p>Melanjutkan pola transisi state konstan dari 13.B menuju profil kolom ubin pada 13.D. Sumber: Cormen dkk., Intro. Algorithms Ed. 4 (2022) §14; Laaksonen, Competitive Programmer's Handbook (2018) §7.</p>
<h4>Kesalahan umum</h4>
<p>Memperbarui variabel a, e, i, o, u secara berurutan tanpa variabel sementara sehingga nilai baru ikut terbaca di langkah yang sama.</p>
</details>
<details>
<summary><h3>D. Domino and Tromino Tiling (State Profil Kolom 2×N)</h3></summary>
<p><strong>Catatan:</strong> Memasang ubin domino (2×1) dan tromino L (3 sel) pada papan 2×N cukup melacak bentuk ujung kanan kolom (penuh rata vs menonjol 1 kotak).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menurunkan relasi DP untuk pemasangan ubin 2×N menggunakan status penuh f[n] dan status timpang/tonjol p[n].</p>
<h4>Poin bahasan</h4>
<ul><li>State f[n]: jumlah cara menutup penuh papan 2×n hingga rata</li><li>State p[n]: jumlah cara menutup papan 2×n dengan tepat 1 kotak ekstra di kolom ke-n (atas atau bawah, simetris)</li><li>Transisi f[n] = f[n-1] + f[n-2] + 2 · p[n-1] (faktor 2 dari simetri atas/bawah tromino penutup)</li><li>Transisi p[n] = p[n-1] + f[n-2] (atau penyederhanaan f[n] = 2·f[n-1] + f[n-3])</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Profile DP pada papan berlebar tetap 2 memodelkan kondisi perbatasan kolom ke-n menggunakan himpunan status profil hingga.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Basis: f[0]=1, f[1]=1, f[2]=2; atau bentuk ringkas: untuk n ≥ 3, f[n] = (2 * f[n-1] + f[n-3]) % (10^9 + 7).</p>
<h4>Contoh &amp; latihan</h4>
<p>n = 3: f[3] = 2·f[2] + f[0] = 2(2) + 1 = 5 cara (3 cara domino saja + 2 cara sepasang tromino L saling mengunci). Latihan: Hitung jumlah cara Domino and Tromino Tiling untuk n = 4.</p>
<h4>Batas Cakupan</h4>
<p>Khusus papan lebar tetap 2; pemasangan ubin pada papan lebar W sembarang (Broken Profile Bitmask DP) dibahas pada Buku 25.</p>
<h4>Keterkaitan</h4>
<p>Menjadi jembatan konseptual menuju Broken Profile DP di Buku 25 sebelum melengkapi Counting DP dengan pelacakan panjang+jumlah di 13.E. Sumber: Laaksonen, Competitive Programmer's Handbook (2018) §7.6; Erickson, Algorithms (2019) §3.1.</p>
<h4>Kesalahan umum</h4>
<p>Lupa faktor pengali 2 pada 2 * p[n-1] karena mengabaikan simetri tromino yang menonjol di baris atas vs baris bawah.</p>
</details>
<details>
<summary><h3>E. Arithmetic Slices & Number of Longest Increasing Subsequence</h3></summary>
<p><strong>Catatan:</strong> Pada Number of LIS, satu array dp tidak cukup: kita harus memelihara sepasang array sejajar length[i] dan count[i].</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menghitung sub-array aritmetika dengan DP O(1) ruang dan menghitung banyaknya LIS terpanjang menggunakan pasangan array (length, count).</p>
<h4>Poin bahasan</h4>
<ul><li>Arithmetic Slices: jika nums[i]-nums[i-1] == nums[i-1]-nums[i-2], maka cur += 1 dan total += cur; else cur = 0</li><li>Number of LIS: length[i] = panjang LIS berakhir di i, count[i] = banyak cara mencapai length[i]</li><li>Jika length[j] + 1 &gt; length[i]: perbarui length[i] = length[j] + 1 dan reset count[i] = count[j]</li><li>Jika length[j] + 1 == length[i]: tambahkan count[i] += count[j]; hasil akhir = jumlah count[i] untuk length[i] == max_len</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Augmented Counting DP menyimpan nilai optimal sekaligus banyaknya jalur optimal yang mencapai nilai tersebut pada tiap indeks.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Number of LIS: untuk j &lt; i dengan nums[j] &lt; nums[i]: jika len[j]+1 &gt; len[i]: len[i]=len[j]+1, cnt[i]=cnt[j]; elif len[j]+1 == len[i]: cnt[i] += cnt[j].</p>
<h4>Contoh &amp; latihan</h4>
<p>nums = [1, 3, 5, 4, 7]. i=0..2: len=[1,2,3], cnt=[1,1,1]. i=3(4): dari 3(len=2) → len[3]=3, cnt[3]=1. i=4(7): dari 5(len=3) dan 4(len=3) sama-sama memberi len=4 → cnt[4]=1+1=2 LIS ([1,3,5,7] dan [1,3,4,7]). Latihan: Hitung jumlah LIS terpanjang untuk nums = [2, 2, 2, 2, 2].</p>
<h4>Batas Cakupan</h4>
<p>Versi wawancara O(N²); versi O(N log N) memakai Segment Tree atau Fenwick Tree (Buku 25).</p>
<h4>Keterkaitan</h4>
<p>Memperluas LIS 3.B dengan pencacahan jumlah jalur optimal sebelum masuk ke bab teknik optimasi di Bab 14. Sumber: Laaksonen, Competitive Programmer's Handbook (2018) §7.2; Skiena, Algorithm Design Manual Ed. 3 (2020) §10.3.</p>
<h4>Kesalahan umum</h4>
<p>Menambahkan +1 alih-alih +count[j] ketika length[j] + 1 == length[i], atau hanya mengambil count[N-1] alih-alih menjumlahkan semua count[i] yang berpanjang max_len.</p>
</details>
</details>
<details>
<summary><h2>Bab 14: Optimasi DP Tingkat Wawancara & Rekonstruksi Solusi</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas teknik praktis mempercepat transisi DP dan menghemat memori yang sering ditanyakan sebagai follow-up: rolling array, rekonstruksi parent pointer, monotonic queue, dan prefix sum.</p>
<details>
<summary><h3>A. Rolling Array 1D/2D & Penanganan Arah Loop Saat Kompresi</h3></summary>
<p><strong>Catatan:</strong> Menyatukan seluruh aturan kompresi memori dari Bab 1–7 agar tidak ada lagi bug nilai tertimpa pada array 1D.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Memilih dengan tepat antara array tunggal (loop maju/mundur), dua array (prev & cur), atau variabel prev_diag saat mengompresi tabel 2D.</p>
<h4>Poin bahasan</h4>
<ul><li>Dua array (prev, cur = [0]*M, [0]*M): paling aman dan bebas bug arah loop, tetap O(M) ruang</li><li>Satu array loop maju: valid jika dp_new[j] hanya membaca dp_old[j] dan dp_new[j-1]</li><li>Satu array loop mundur: wajib jika dp_new[j] membaca dp_old[j] dan dp_old[j-k] (0/1 Knapsack)</li><li>Variabel prev_diag: wajib jika dp_new[j] membaca dp_old[j-1] seperti pada LCS, Edit Distance, dan Maximal Square</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Rolling Array menggantikan dimensi indeks luar berukuran N dengan buffer berukuran konstan (1 atau 2 baris) selama ketergantungan transisi berjarak ≤ 1 baris.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pola prev_diag pada array 1D: diag = 0; untuk j = 1..M: temp = dp[j]; update dp[j] memakai diag (dp_old[j-1]), dp[j] (dp_old[j]), dan dp[j-1] (dp_new[j-1]); diag = temp.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada Edit Distance kata panjang 1000 × 1000, dua array prev dan cur hanya memakan 2×1000 integer (8 KB) dan jauh lebih mudah di-debug di papan tulis daripada satu array dengan prev_diag. Latihan: Jika transisi adalah dp[i][j] = dp[i-1][j] + dp[i-1][j-1], mengapa memakai 2 array (prev, cur) menghindari risiko salah arah loop?</p>
<h4>Batas Cakupan</h4>
<p>Tidak dapat digunakan jika soal mewajibkan rekonstruksi keputusan lengkap di akhir.</p>
<h4>Keterkaitan</h4>
<p>Menyempurnakan teknik dasar 1.E dan 4.A–7.C sebelum membahas rekonstruksi solusi pada 14.B. Sumber: Laaksonen, Competitive Programmer's Handbook (2018) §7.3–§7.4; Aziz dkk., Elements of Programming Interviews in Python (2016) §16.3.</p>
<h4>Kesalahan umum</h4>
<p>Memaksakan kompresi 1 array di wawancara padahal 2 array (prev, cur) sama-sama O(M) ruang dan jauh lebih tahan terhadap bug.</p>
</details>
<details>
<summary><h3>B. Rekonstruksi Jalur/Keputusan dari Tabel DP (Parent Pointers vs Backtrack Nilai)</h3></summary>
<p><strong>Catatan:</strong> Ada dua cara mencetak solusi konkret (bukan hanya skornya): menyimpan parent[state] selama pengisian, atau melacak mundur nilai tabel dp.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Memilih dan mengimplementasikan strategi rekonstruksi solusi pada masalah DP 1D (LIS) dan 2D (LCS/Grid).</p>
<h4>Poin bahasan</h4>
<ul><li>Parent pointer array parent[i] = j: menyimpan indeks pendahulu terbaik saat memperbarui dp[i]</li><li>Rekonstruksi LIS O(N²): simpan parent[i], cari indeks max_idx dari max(dp), lalu telusuri mundur hingga -1</li><li>Rekonstruksi LIS O(N log N): simpan indeks elemen pada tails_idx[] dan array parent[i] = tails_idx[pos - 1]</li><li>Backtracking tabel nilai (tanpa array parent tambahan): seperti pada 0/1 Knapsack (4.E) dan LCS (7.A)</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Parent pointer pada DP mencatat keputusan optimal argmax/argmin pada setiap state sehingga rantai keputusan dapat dipulihkan dalam O(panjang_solusi).</p>
<h4>Rumus &amp; prosedur</h4>
<p>LIS O(N log N) rekonstruksi: tails_idx = []; parent = [-1]*N. Saat menaruh i di pos: jika pos &gt; 0: parent[i] = tails_idx[pos - 1]; tails_idx[pos] = i. Akhirnya telusuri dari tails_idx[-1] mengikuti parent.</p>
<h4>Contoh &amp; latihan</h4>
<p>nums = [10, 9, 2, 5, 3, 7]: tails_idx merekam indeks [2(2), 4(3), 5(7)], dengan parent[5]=4, parent[4]=2, parent[2]=-1. Penelusuran balik menghasilkan [2, 3, 7] yang valid, berbeda dari isi tails! Latihan: Mengapa menyimpan parent[i] = tails_idx[pos - 1] menghasilkan barisan LIS yang valid meski array tails terus tertimpa?</p>
<h4>Batas Cakupan</h4>
<p>Memerlukan penyimpanan tabel/array penuh tanpa kompresi O(1).</p>
<h4>Keterkaitan</h4>
<p>Menggeneralisasi teknik 4.E dan 7.A ke rekonstruksi LIS O(N log N) sebelum optimasi antrean monotonik di 14.C. Sumber: Cormen dkk., Intro. Algorithms Ed. 4 (2022) §14.1, §14.4; Laaksonen, Competitive Programmer's Handbook (2018) §7.2.</p>
<h4>Kesalahan umum</h4>
<p>Mencoba mencetak isi array tails secara langsung pada LIS O(N log N) untuk rekonstruksi barisan.</p>
</details>
<details>
<summary><h3>C. Monotonic Queue / Deque DP (Jump Game VI / Sliding Window Max DP)</h3></summary>
<p><strong>Catatan:</strong> Ketika transisi dp[i] = nums[i] + max(dp[i-K .. i-1]) memakan O(N·K), Monotonic Deque menurunkannya menjadi O(N).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menggabungkan DP 1D dengan Sliding Window Maximum (Deque monoton menurun) untuk mempercepat transisi rentang tetap K.</p>
<h4>Poin bahasan</h4>
<ul><li>Masalah Jump Game VI: boleh melompat 1..K langkah, cari skor maksimum dari indeks 0 ke N-1</li><li>Relasi naif O(N·K): dp[i] = nums[i] + max_{1 ≤ j ≤ K} dp[i-j] → TLE untuk N, K = 10^5</li><li>Memelihara deque indeks dengan nilai dp terurut menurun ketat</li><li>Tiga operasi per indeks i: (1) buang depan jika &lt; i - K, (2) dp[i] = nums[i] + dp[dq[0]], (3) buang belakang selama dp[dq[-1]] ≤ dp[i]</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Monotonic Queue DP mempertahankan kandidat state terbaik dalam jendela K langkah terakhir secara teramortisasi O(1) per elemen.</p>
<h4>Rumus &amp; prosedur</h4>
<p>dq = deque([0]); dp[0] = nums[0]. Untuk i = 1..N-1: jika dq[0] &lt; i - k: dq.popleft(); dp[i] = nums[i] + dp[dq[0]]; selama dq dan dp[dq[-1]] ≤ dp[i]: dq.pop(); dq.append(i).</p>
<h4>Contoh &amp; latihan</h4>
<p>nums = [1, -1, -2, 4, -7, 3], k = 2. i=0: dp[0]=1, dq=[0]. i=1: dp[1]=-1+1=0, dq=[0,1]. i=2: dp[2]=-2+1=-1, dq=[0,1,2]. i=3: buang 0 (&lt;1), max di dq[0]=1(0) → dp[3]=4+0=4, buang 1 & 2 (≤4), dq=[3]. i=4: dp[4]=-3. i=5: dp[5]=3+4=7! Kompleksitas O(N). Latihan: Hitung hasil Jump Game VI untuk nums = [10, -5, -2, 4, 0, 3], k = 3.</p>
<h4>Batas Cakupan</h4>
<p>Hanya untuk jendela geser ukuran tetap; jika fungsi transisi melibatkan perkalian dua indeks (Convex Hull Trick), lihat Buku 25.</p>
<h4>Keterkaitan</h4>
<p>Menghubungkan Sliding Window Deque (Buku 22) dengan optimasi DP 1D sebelum membahas Prefix Sum DP pada 14.D. Sumber: Laaksonen, Competitive Programmer's Handbook (2018) §8.3; Aziz dkk., Elements of Programming Interviews in Python (2016) §16.</p>
<h4>Kesalahan umum</h4>
<p>Lupa membuang indeks kedaluwarsa (dq[0] &lt; i - k) sebelum membaca dp[dq[0]], atau menyimpan nilai dp di deque alih-alih indeksnya.</p>
</details>
<details>
<summary><h3>D. Prefix Sum Optimization pada Transisi DP Rentang (O(N³) → O(N²))</h3></summary>
<p><strong>Catatan:</strong> Jika dp[i][j] menjumlahkan banyak elemen berturutan dp[i-1][j-k .. j], simpan array prefix sum pref[j] agar penjumlahan turun dari O(K) menjadi O(1).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mengenali dan menerapkan Prefix Sum pada tabel DP untuk memangkas satu faktor loop penjumlahan.</p>
<h4>Poin bahasan</h4>
<ul><li>Pola umum: dp[i][j] = ∑_{k=0..m} dp[i-1][j - k] (misal K Inverse Pairs Array atau Number of Dice Rolls)</li><li>Tanpa optimasi: O(N · K · M) → dengan Prefix Sum per baris: O(N · K)</li><li>Membangun pref[j] = pref[j-1] + dp_prev[j] sebelum mengisi baris baru</li><li>Mengambil jumlah rentang [L..R] dalam O(1) via (pref[R] - pref[L - 1]) % MOD</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Prefix Sum DP Optimization menggantikan loop penjumlahan berulang pada dimensi kapasitas/indeks dengan selisih dua nilai jumlah kumulatif.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk jumlah rentang panjang maks M di baris sebelumnya: dp[j] = (pref[j] - (pref[j - M - 1] if j &gt; M else 0)) % MOD.</p>
<h4>Contoh &amp; latihan</h4>
<p>K Inverse Pairs Array (n=3, k=1): tanpa prefix sum harus menjumlahkan j=0..min(k, n-1) tiap sel. Dengan prefix sum baris n-1, setiap sel dp[3][k] dihitung konstan O(1) sehingga total waktu untuk n, k = 1000 turun dari 10^9 ke 10^6 operasi. Latihan: Bagaimana rumus Prefix Sum O(1) untuk menghitung jumlah dp_prev[j-3] + dp_prev[j-2] + dp_prev[j-1] jika j ≥ 3?</p>
<h4>Batas Cakupan</h4>
<p>Hanya berlaku untuk operator penjumlahan/pengurangan (tidak berlaku untuk min/max; untuk min/max gunakan 14.C).</p>
<h4>Keterkaitan</h4>
<p>Melengkapi 14.C (optimasi min/max via Deque) dengan optimasi penjumlahan via Prefix Sum sebelum membahas Sparse States di 14.E. Sumber: Laaksonen, Competitive Programmer's Handbook (2018) §9.1; Cormen dkk., Intro. Algorithms Ed. 4 (2022) §14.</p>
<h4>Kesalahan umum</h4>
<p>Lupa menambahkan + MOD sebelum % MOD pada bahasa seperti C++/Java saat melakukan pengurangan (pref[R] - pref[L-1]) yang bisa menghasilkan angka negatif.</p>
</details>
<details>
<summary><h3>E. Kapan Memoization Top-Down Mengalahkan Tabulation (Sparse States)</h3></summary>
<p><strong>Catatan:</strong> Tidak semua DP harus ditulis Bottom-Up; pada ruang state raksasa yang sebagian besar state-nya tidak pernah dikunjungi, Tabulation justru memicu TLE/MLE.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mengidentifikasi masalah ber-state jarang (sparse) di mana Top-Down Memoization jauh lebih efisien daripada mengisi seluruh tabel Bottom-Up.</p>
<h4>Poin bahasan</h4>
<ul><li>Contoh klasik: Frog Jump (3.E) atau Stone Game II (12.B) atau Cherry Pickup dengan banyak rintangan</li><li>Pada Frog Jump, posisi batu hingga 2^31 - 1 membuat array Bottom-Up mustahil dialokasikan</li><li>Pada state yang melompat eksponensial (misal dibagi 2 atau 3), jumlah state terjangkau hanya O(log N)</li><li>Menggunakan dictionary/hash map memo[(state)] agar hanya state valid yang dialokasikan</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Ruang state jarang (sparse state space) adalah domain parameter di mana jumlah state yang benar-benar dapat dicapai dari keadaan awal jauh lebih kecil dari hasil kali ukuran dimensi parameter.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Jika ukuran tabel penuh ∏ |D_i| &gt; 10^7 tetapi percabangan terbatas pada sub-masalah pembagian atau langkah jarang, gunakan Top-Down memo[(...)].</p>
<h4>Contoh &amp; latihan</h4>
<p>Menghitung f(n) = min(1 + f(n//2), 1 + f(n//3)) + sisa untuk N = 10^9 (Minimum Number of Days to Eat N Oranges): tabel Bottom-Up berukuran 10^9 langsung MLE/TLE, sedangkan Top-Down memoization hanya mengunjungi O(log² N) ≈ 900 state unik! Latihan: Mengapa Bottom-Up berukuran N tidak bisa dipakai jika N = 10^9 dan transisi membagi N dengan 2 dan 3?</p>
<h4>Batas Cakupan</h4>
<p>Menutup bahasan optimasi DP wawancara; optimasi aljabar tingkat kompetisi (CHT, Divide & Conquer DP) dibahas pada Buku 25.</p>
<h4>Keterkaitan</h4>
<p>Menutup Bab 14 dengan kembali ke trade-off 1.C menggunakan studi kasus ekstrem sebelum masuk ke aplikasi industri di Bab 15. Sumber: Erickson, Algorithms (2019) §3.3; Skiena, Algorithm Design Manual Ed. 3 (2020) §10.1.</p>
<h4>Kesalahan umum</h4>
<p>Mengalokasikan array dp berukuran N = 10^9 secara refleks ketika soal memiliki transisi pembagian logaritmik.</p>
</details>
</details>
<details>
<summary><h2>Bab 15: Studi Kasus Aplikasi Industri (Google, Meta, Amazon, Fintech Indonesia)</h2></summary>
<p><strong>Catatan:</strong> Bab ini menerjemahkan pola DP wawancara menjadi studi kasus rekayasa nyata di perusahaan teknologi global maupun ekosistem e-commerce dan fintech Indonesia.</p>
<details>
<summary><h3>A. Penyejajaran Teks & Diff Engine (Edit Distance & LCS pada Dokumen)</h3></summary>
<p><strong>Catatan:</strong> Fitur riwayat revisi pada Google Docs atau `git diff` bekerja di level baris/token menggunakan variasi LCS dan Edit Distance.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Memodelkan sistem perbandingan dua versi dokumen per baris menggunakan LCS + rekonstruksi dif serta kompresi memori.</p>
<h4>Poin bahasan</h4>
<ul><li>Mengubah unit perbandingan dari karakter menjadi hash/string per baris kode atau paragraf</li><li>Memanfaatkan LCS (7.A) untuk menandai baris tidak berubah, sisanya ditandai '+' (insert) atau '-' (delete)</li><li>Menghitung skor kemiripan dokumen atau fuzzy matching kueri dengan Edit Distance (7.C)</li><li>Follow-up skala besar: algoritma Myers' Diff / Hirschberg O(M + N) ruang untuk file jutaan baris</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Diff Engine memetakan dua daftar baris L1 dan L2 menjadi skrip suntingan minimal (insert/delete) berbasis Longest Common Subsequence.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Baris pada L1 dan L2 yang cocok dalam LCS dipertahankan; segmen di antara kecocokan dicetak sebagai penghapusan dari L1 dan penyisipan dari L2.</p>
<h4>Contoh &amp; latihan</h4>
<p>L1=['a','b','c'], L2=['a','x','c']: LCS=['a','c'] menghasilkan diff: ' a', '- b', '+ x', ' c'. Kompleksitas O(M·N) waktu. Latihan: Tuliskan output diff minimal dari L1 = ['import os', 'x = 1', 'print(x)'] menjadi L2 = ['import os', 'x = 2', 'y = 3', 'print(x)'].</p>
<h4>Batas Cakupan</h4>
<p>Untuk diff tingkat wawancara pada satu mesin; manajemen konflik kolaboratif real-time (CRDT/OT) dibahas di Buku 26.</p>
<h4>Keterkaitan</h4>
<p>Menerapkan LCS (7.A) dan Edit Distance (7.C) dalam skenario produk dokumen sebelum beralih ke optimasi promo di 15.B. Sumber: Kleinberg & Tardos, Algorithm Design (2006) §6.6–§6.7; Cormen dkk., Intro. Algorithms Ed. 4 (2022) §14.4.</p>
<h4>Kesalahan umum</h4>
<p>Menjalankan Edit Distance karakter-per-karakter pada seluruh dokumen besar (O(C^2)) alih-alih mem-tokenisasi per baris/kata terlebih dahulu.</p>
</details>
<details>
<summary><h3>B. Optimasi Pengemasan & Pemilihan Promo/Voucher E-Commerce (Knapsack Multi-Kendala)</h3></summary>
<p><strong>Catatan:</strong> Kasus nyata di marketplace Indonesia: memilih kombinasi item keranjang atau paket kurir yang memaksimalkan diskon/nilai dalam batas berat/anggaran tertentu.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Memodelkan alokasi anggaran iklan/diskon atau pengisian kontainer logistik dengan 0/1 Knapsack dan rekonstruksi item terpilih.</p>
<h4>Poin bahasan</h4>
<ul><li>Memetakan biaya/berat item sebagai wt[i], nilai manfaat/diskon sebagai val[i], dan anggaran sebagai W</li><li>Jika kapasitas berat memiliki desimal (misal Rp 100.000 dengan kelipatan Rp 1.000), skalakan dengan membagi FPB/1000</li><li>Menambahkan kendala kedua (misal maks berat DAN maks jumlah item) seperti pada Ones and Zeroes (4.D)</li><li>Menyimpan tabel 2D/parent untuk menampilkan daftar promo atau paket terpilih kepada pengguna (4.E)</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Alokasi Anggaran Diskrit memilih subset proyek/promo S' ⊆ S untuk memaksimalkan total ROI tanpa melampaui plafon anggaran B dan batas item K.</p>
<h4>Rumus &amp; prosedur</h4>
<p>dp[k][b] = max(dp[k][b], roi_i + dp[k - 1][b - cost_i]) dengan k dan b diiterasi mundur.</p>
<h4>Contoh &amp; latihan</h4>
<p>Anggaran W = 50 (ribu), paket promo: A(biaya 20, nilai 30), B(biaya 30, nilai 40), C(biaya 40, nilai 55). Kombinasi A+B memberi nilai 70 (biaya 50), mengalahkan C (nilai 55). Latihan: Jika ada kendala tambahan maksimal hanya boleh memilih 1 promo, apa hasil optimalnya?</p>
<h4>Batas Cakupan</h4>
<p>Untuk kapasitas diskrit yang dapat diskalakan hingga ≤ 10^5; optimasi bilangan riil kontinu memakai Linear Programming.</p>
<h4>Keterkaitan</h4>
<p>Menerapkan pola 0/1 Knapsack Bab 4 dalam konteks bisnis e-commerce sebelum membahas penjadwalan berbobot di 15.C. Sumber: Kleinberg & Tardos, Algorithm Design (2006) §6.4; Aziz dkk., Elements of Programming Interviews in Python (2016) §16.6.</p>
<h4>Kesalahan umum</h4>
<p>Mengalokasikan array dp berukuran 500.000.000 untuk Rupiah padahal semua harga merupakan kelipatan Rp 1.000 atau Rp 10.000 yang bisa dibagi skalanya.</p>
</details>
<details>
<summary><h3>C. Penjadwalan Pekerjaan Berbobot & Alokasi Iklan (Weighted Interval Scheduling)</h3></summary>
<p><strong>Catatan:</strong> Di Google/Meta Ads, menayangkan iklan berdurasi [start, end] dengan nilai profit berbeda tidak bisa diselesaikan Greedy — wajib memakai DP + Binary Search.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menyelesaikan Weighted Interval Scheduling (Maximum Profit in Job Scheduling) dalam O(N log N) menggunakan pengurutan waktu selesai dan Binary Search.</p>
<h4>Poin bahasan</h4>
<ul><li>Mengurutkan seluruh interval berdasarkan waktu selesai end_time secara menaik</li><li>Untuk tiap pekerjaan i, temukan pekerjaan terakhir j &lt; i yang end[j] ≤ start[i] menggunakan bisect_right</li><li>Transisi DP: dp[i] = max(dp[i-1], profit[i] + dp[j])</li><li>Mengapa Greedy (nilai tertinggi atau selesai tercepat) gagal ketika satu interval panjang bernilai jauh lebih besar atau sebaliknya</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Weighted Interval Scheduling memilih himpunan bagian interval saling lepas S' sehingga jumlah bobot ∑_{i ∈ S'} w_i maksimum.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Urutkan jobs berdasar end. dp = [0]*(N+1). Untuk i = 0..N-1: idx = bisect_right(ends, jobs[i].start, hi=i); dp[i+1] = max(dp[i], jobs[i].profit + dp[idx]).</p>
<h4>Contoh &amp; latihan</h4>
<p>Jobs (start, end, profit): [(1,3,50), (2,4,10), (3,5,40), (3,6,70)]. Terurut end. i=0: dp[1]=50. i=1: idx=0, dp[2]=max(50,10)=50. i=2(3,5,40): idx=1(end 3≤3), dp[3]=max(50, 40+50)=90. i=3(3,6,70): idx=1, dp[4]=max(90, 70+50)=120! Kompleksitas O(N log N). Latihan: Hitung profit maksimum jika job ke-4 diubah menjadi (2, 6, 70).</p>
<h4>Batas Cakupan</h4>
<p>Khusus 1 mesin/slot; penjadwalan K mesin identik jauh lebih kompleks.</p>
<h4>Keterkaitan</h4>
<p>Menjadi aplikasi langsung buku teks Kleinberg & Tardos §6.1 yang memadukan DP 1D dengan Binary Search (Buku 22), sebelum segmentasi teks di 15.D. Sumber: Kleinberg & Tardos, Algorithm Design (2006) §6.1; Erickson, Algorithms (2019) §3.3.</p>
<h4>Kesalahan umum</h4>
<p>Mengurutkan berdasarkan start_time lalu bingung menentukan batas pencarian Binary Search, atau memakai bisect_left alih-alih bisect_right saat waktu selesai tepat sama dengan waktu mulai (end == start diizinkan).</p>
</details>
<details>
<summary><h3>D. Segmentasi Kata & Autocorrect Pencarian (Word Break + Edit Distance)</h3></summary>
<p><strong>Catatan:</strong> Mesin pencari dan keyboard ponsel memisahkan teks tanpa spasi ('belibuku') dan mengoreksi salah ketik menggunakan kombinasi Word Break dan Edit Distance.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menggabungkan DP segmentasi kata berbobot (probabilitas/frekuensi kata) dan Edit Distance untuk membangun pemisah kata dan korektor ejaan.</p>
<h4>Poin bahasan</h4>
<ul><li>Mengubah Word Break Boolean (3.A) menjadi Word Break Berbobot: meminimalkan biaya / memaksimalkan log-probabilitas segmentasi</li><li>Transisi: best_score[i] = max(best_score[j] + word_score(s[j:i])) untuk kata valid</li><li>Integrasi Edit Distance berbatas K (atau Trie + Edit Distance) untuk menyarankan kata terdekat saat kata tak ada di kamus</li><li>Menyimpan backpointer split[i] = j untuk merekonstruksi kalimat ber-spasi</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Segmentasi Optimal Maksimum-Skor mempartisi string tanpa spasi S menjadi urutan kata kamus yang memaksimalkan jumlah skor kemunculan kata.</p>
<h4>Rumus &amp; prosedur</h4>
<p>dp[0] = 0; untuk i = 1..N: dp[i] = max(dp[j] + score(s[j:i]) untuk j &lt; i dengan s[j:i] ∈ dict), simpan parent[i] = j terbaik.</p>
<h4>Contoh &amp; latihan</h4>
<p>String 'belibuku' dengan kamus {'beli': 5, 'buku': 6, 'bel': 1, 'ibuku': 2}: partisi 'beli buku' memberi skor 5 + 6 = 11, mengalahkan 'bel ibuku' (1 + 2 = 3). Latihan: Jika kamus memiliki kata 'di'(4), 'rumah'(6), 'dirumah'(8), segmentasi mana yang dipilih untuk 'dirumah'?</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada model DP satu mesin untuk kueri pendek; pemeringkatan pencarian terdistribusi dibahas pada Buku 26.</p>
<h4>Keterkaitan</h4>
<p>Memadukan Word Break (3.A) dan Edit Distance (7.C) untuk skenario pencarian nyata sebelum strategi transaksi finansial di 15.E. Sumber: Aziz dkk., Elements of Programming Interviews in Python (2016) §16.2, §16.7; Skiena, Algorithm Design Manual Ed. 3 (2020) §10.2.</p>
<h4>Kesalahan umum</h4>
<p>Hanya mengembalikan kelayakan Boolean tanpa skor probabilitas sehingga kata panjang umum kalah oleh pecahan kata pendek tak bermakna.</p>
</details>
<details>
<summary><h3>E. Strategi Eksekusi Order & Batas Transaksi Finansial (State Machine DP)</h3></summary>
<p><strong>Catatan:</strong> Dalam sistem perdagangan atau kasir fintech, keputusan membeli, menahan, atau menjual aset dengan biaya admin dan masa jeda dimodelkan langsung dengan State Machine DP.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menerapkan State Machine DP (Bab 9) pada skenario eksekusi transaksi dengan biaya tetap, pajak persentase, atau batas frekuensi transaksi.</p>
<h4>Poin bahasan</h4>
<ul><li>Memodelkan status saldo kas vs kepemilikan aset dengan biaya tetap (fee) maupun biaya persentase</li><li>Menambahkan masa tunggu (cooldown) regulasi penyelesaian T+N hari menggunakan state rest_1..rest_N</li><li>Membatasi jumlah eksekusi harian ≤ K transaksi agar risiko terkontrol (9.E)</li><li>Mengukur kompleksitas O(N·K) waktu dan O(K) ruang untuk pemrosesan data deret waktu historis</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Optimasi Eksekusi Order Diskrit mencari rangkaian aksi {beli, tahan, jual} pada deret harga historis untuk memaksimalkan nilai portofolio bersih setelah biaya dan kendala jeda.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Dengan biaya persentase r dan cooldown 1 hari: hold_n = max(hold, rest - p*(1+r)); sold_n = hold + p*(1-r); rest_n = max(rest, sold).</p>
<h4>Contoh &amp; latihan</h4>
<p>Seri harga [100, 110, 105, 120] dengan biaya tetap 5 per penjualan: menjual di 110 memberi +5, lalu cooldown di 105 tidak boleh beli, menjual di 120 memberi 120 - 100 - 5 = +15 (lebih baik menahan dari 100 hingga 120). Latihan: Hitung profit bersih jika biaya transaksi tetapnya adalah 12 per penjualan.</p>
<h4>Batas Cakupan</h4>
<p>Evaluasi offline (backtesting dengan harga diketahui); perdagangan online tanpa informasi harga masa depan termasuk algoritma online/ML.</p>
<h4>Keterkaitan</h4>
<p>Menutup Bab 15 dengan penerapan langsung State Machine DP Bab 9 sebelum memasuki teknik debugging dan pencegahan kesalahan pada Bab 16. Sumber: Aziz dkk., Elements of Programming Interviews in Python (2016) §5.6–§5.7; Laaksonen, Competitive Programmer's Handbook (2018) §7.</p>
<h4>Kesalahan umum</h4>
<p>Melakukan backtesting dengan memotong biaya fee pada saat hold (belum terealisasi) dan memotongnya lagi saat jual.</p>
</details>
</details>
<details>
<summary><h2>Bab 16: Debugging DP, Edge Cases, & Kesalahan Klasik Wawancara</h2></summary>
<p><strong>Catatan:</strong> Bab ini berisi daftar periksa defensif untuk menemukan bug pada solusi DP sebelum menekan Run: mulai dari nilai sentinel, pergeseran indeks i-1, hingga pemeriksaan tabel 4×4.</p>
<details>
<summary><h3>A. Checklist Edge Cases DP: Input Kosong, Nilai 0/Negatif, Target 0, & Overflow</h3></summary>
<p><strong>Catatan:</strong> Solusi DP yang sempurna untuk kasus umum sering gagal di kasus uji pertama karena N = 0, target = 0, atau semua angka negatif.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Memverifikasi kode DP terhadap lima kategori kasus tepi standar sebelum menguji kasus berukuran besar.</p>
<h4>Poin bahasan</h4>
<ul><li>Input kosong atau panjang 1: len(nums) == 0 atau 1 (misal House Robber II len == 1)</li><li>Target = 0 pada Coin Change / Subset Sum: harus langsung mengembalikan 0 koin / 1 cara / True</li><li>Semua elemen bernilai 0 atau negatif: pada Maximum Subarray, inisialisasi best = nums[0], bukan 0</li><li>Integer overflow pada C++/Java saat menjumlahkan INT_MAX + 1 atau tanpa modulo 10^9 + 7</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Audit kasus tepi DP adalah verifikasi kondisi batas di mana ukuran masalah N ≤ 1 atau nilai target berada di ekstrem domain.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Cek wajib 4 baris pertama: (1) if not nums: return ...; (2) if target == 0: return ...; (3) pastikan sentinel inf tidak overflow saat ditambah bobot positif; (4) cek apakah jawaban perlu % (10**9 + 7).</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada Maximum Subarray dengan input [-5, -2, -8], menginisialisasi best = 0 menghasilkan jawaban salah 0; inisialisasi best = nums[0] menghasilkan jawaban benar -2. Latihan: Apa yang harus dikembalikan Coin Change jika coins = [1, 2, 5] dan amount = 0?</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada kasus tepi algoritmik DP; kasus tepi graf/tree dibahas pada Buku 23 Bab 16.A.</p>
<h4>Keterkaitan</h4>
<p>Membuka Bab 16 dengan pemeriksaan input batas sebelum memeriksa inisialisasi tabel pada 16.B. Sumber: McDowell, Cracking the Coding Interview Ed. 6 (2015) §6; Aziz dkk., Elements of Programming Interviews in Python (2016) §16.</p>
<h4>Kesalahan umum</h4>
<p>Menggunakan 0 sebagai nilai awal variabel global maksimum pada masalah yang mengizinkan seluruh input bernilai negatif.</p>
</details>
<details>
<summary><h3>B. Kesalahan Inisialisasi Tabel (0 vs inf vs -inf) & Off-by-One Indeks i-1</h3></summary>
<p><strong>Catatan:</strong> Membedakan ukuran tabel N vs N + 1 dan memilih nilai awal sel tak terjangkau (0 vs +inf vs -inf) menyelesaikan mayoritas bug DP.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menghindari kesalahan indeks off-by-one dan salah pilih nilai sentinel awal pada tabel DP 1D maupun 2D.</p>
<h4>Poin bahasan</h4>
<ul><li>Makna indeks tabel ukuran N + 1: dp[0] mewakili '0 elemen pertama (kosong)', sedangkan dp[i] berkorespondensi dengan input[i - 1]</li><li>Kapan dp diisi 0: pencacahan cara (setelah dp[0] = 1) atau maksimisasi nilai non-negatif</li><li>Kapan dp diisi +inf (masalah min, misal Coin Change / Dungeon) vs -inf (masalah max dengan keadaan tak sah, misal Ribbon Cutting)</li><li>Menghindari bug akses input[i] saat sebenarnya memaksudkan input[i - 1] pada tabel ukuran N + 1</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Pergeseran indeks (1-based DP indexing) memetakan elemen ke-i (1 ≤ i ≤ N) pada tabel DP berukuran N + 1 ke indeks i - 1 pada array/string input 0-based.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Aturan sentinel: masalah MIN → isi inf (dp[0]=0); masalah MAX syarat pas → isi -inf (dp[0]=0); masalah COUNT → isi 0 (dp[0]=1); masalah OR/Boolean → isi False (dp[0]=True).</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada LCS ukuran (M+1)×(N+1), dp[0][*] dan dp[*][0] bernilai 0 (string kosong), dan di dalam loop i=1..M, j=1..N kita membandingkan s1[i-1] == s2[j-1], bukan s1[i] == s2[j]. Latihan: Pada Ribbon Cutting (cari jumlah potongan maksimum agar panjang habis), mengapa dp selain dp[0] harus diinisialisasi -inf dan bukan 0?</p>
<h4>Batas Cakupan</h4>
<p>Berlaku untuk seluruh tabel Bottom-Up DP 1D dan 2D.</p>
<h4>Keterkaitan</h4>
<p>Melengkapi 16.A dengan verifikasi struktur tabel sebelum memeriksa urutan loop kompresi pada 16.C. Sumber: Cormen dkk., Intro. Algorithms Ed. 4 (2022) §14.1, §14.4; Erickson, Algorithms (2019) §3.3.</p>
<h4>Kesalahan umum</h4>
<p>Membuat tabel ukuran N + 1 lalu menulis s1[i] == s2[j] yang memicu IndexError pada iterasi terakhir.</p>
</details>
<details>
<summary><h3>C. Salah Urutan Loop pada Kompresi 1D (0/1 vs Unbounded, Kombinasi vs Permutasi)</h3></summary>
<p><strong>Catatan:</strong> Satu baris loop yang terbalik arah atau tertukar posisi luar-dalamnya dapat lolos di sebagian tes kecil namun gagal total di tes sebenarnya.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mendiagnosis dan memperbaiki dengan cepat dua bug urutan loop paling berbahaya pada DP 1D: arah mundur vs maju dan loop item vs target.</p>
<h4>Poin bahasan</h4>
<ul><li>Tes cepat 0/1 vs Unbounded: uji array [2] untuk target 4; jika hasil True/2 padahal tiap item hanya ada 1, berarti loop lupa dimundurkan</li><li>Tes cepat Kombinasi vs Permutasi: uji coins = [1, 2], target = 3; jika hasil 3 padahal soal minta kombinasi, tukar loop target ke dalam</li><li>Tes cepat Interval DP [i..j]: pastikan i berjalan mundur N-1..0 dan j berjalan maju i+1..N-1 (atau loop berdasarkan panjang interval L)</li><li>Tes cepat Grid 1D + diagonal: pastikan prev_diag disimpan sebelum dp[j] ditimpa</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Invarian urutan evaluasi DP mensyaratkan bahwa setiap sub-masalah di sisi kanan persamaan transisi harus sudah berada pada generasi/lapisan yang benar sebelum state kiri dihitung.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Audit 3-tes mini: (1) [2], T=4 → cek duplikasi pemakaian item; (2) [1,2], T=3 → cek kombinasi (2) vs permutasi (3); (3) Interval DP → cek apakah dp[i+1][j-1] sudah dihitung sebelum dp[i][j].</p>
<h4>Contoh &amp; latihan</h4>
<p>Saat menguji kode Partition Equal Subset Sum pada input kecil [2] dengan target 4 (atau [2, 2, 4] di mana 2 dipakai dua kali): jika [2] saja bisa membentuk 4, loop kapasitas pasti berjalan maju (bug Unbounded!). Latihan: Input uji kecil apa yang paling cepat membongkar bug tertukarnya Kombinasi dan Permutasi pada Coin Change II?</p>
<h4>Batas Cakupan</h4>
<p>Khusus debugging urutan loop pada DP Bottom-Up.</p>
<h4>Keterkaitan</h4>
<p>Menguji ulang aturan Bab 4, 5, dan 8 sebagai alat deteksi bug cepat sebelum membahas TLE Top-Down pada 16.D. Sumber: Laaksonen, Competitive Programmer's Handbook (2018) §7.1, §7.4; Aziz dkk., Elements of Programming Interviews in Python (2016) §16.1.</p>
<h4>Kesalahan umum</h4>
<p>Hanya menguji kode dengan input simetris seperti [1, 1, 1] yang menyembunyikan bug arah loop maupun bug urutan kombinasi vs permutasi.</p>
</details>
<details>
<summary><h3>D. Menghindari TLE pada Top-Down Memoization (lru_cache vs Array, Key Tuple Mahal)</h3></summary>
<p><strong>Catatan:</strong> Banyak kandidat heran mengapa solusi Top-Down O(N²) mereka terkena TLE di LeetCode/HackerRank padahal kompleksitas asimtotiknya sama dengan Bottom-Up.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mengoptimalkan memoization Top-Down agar bebas dari TLE akibat overhead hash map, key string/tuple panjang, atau batas memori cache.</p>
<h4>Poin bahasan</h4>
<ul><li>Ganti dictionary/lru_cache dengan array 2D/1D terinisialisasi -1 bila rentang state padat dan terukur (jauh lebih cepat tanpa hashing)</li><li>Hindari menyertakan objek besar (string slice s[i:], tuple panjang, atau parameter redundan) sebagai kunci memo — cukup pakai indeks integer i, j</li><li>Pada Python, @lru_cache(None) lebih cepat dari dict manual untuk kunci 2-3 integer, namun wajib memanggil .cache_clear() jika fungsi di dalam kelas/loop</li><li>Waspadai overhead pemanggilan fungsi rekursif Python pada N ≥ 10^4 (pertimbangkan konversi Bottom-Up)</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Overhead konstan memoization berasal dari biaya hashing kunci, alokasi frame panggilan fungsi, dan pencarian tabel hash dibandingkan akses indeks array langsung O(1).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Gunakan memo(i, j) berbasis indeks integer (bukan memo(sub_string)), dan pilih array 2D [[-1]*M for _ in range(N)] jika N·M ≤ 10^6.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada Edit Distance panjang 500×500, fungsi rekursif dengan argumen (s1[i:], s2[j:]) membuat 250.000 salinan string dan memicu TLE/MLE, sedangkan (i, j) dengan array 2D berjalan 5–10× lebih cepat. Latihan: Mengapa memanggil `dfs.cache_clear()` penting jika memakai `@lru_cache` pada metode lokal di dalam `solve()`?</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada optimasi runtime Python/C++/Java di platform hakim otomatis wawancara.</p>
<h4>Keterkaitan</h4>
<p>Menyempurnakan pembahasan Top-Down 1.C dan 14.E sebelum membahas teknik dry-run tabel kecil di 16.E. Sumber: Skiena, Algorithm Design Manual Ed. 3 (2020) §10.1; Erickson, Algorithms (2019) §3.3.</p>
<h4>Kesalahan umum</h4>
<p>Mengiris string (s[start:]) di setiap panggilan rekursif Top-Down sehingga kompleksitas diam-diam membengkak sebesar O(N) per panggilan.</p>
</details>
<details>
<summary><h3>E. Memeriksa Tabel DP 4×4 Secara Manual Saat Dry-Run</h3></summary>
<p><strong>Catatan:</strong> Menggambar tabel kecil 3×3 atau 4×4 di papan tulis adalah bukti paling meyakinkan bagi pewawancara bahwa kode Anda benar 100%.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Melakukan penelusuran manual (dry-run) tabel DP 2D kecil baris demi baris untuk menemukan kesalahan base case atau transisi sebelum eksekusi.</p>
<h4>Poin bahasan</h4>
<ul><li>Pilih contoh kecil non-trivial (bukan simetris atau kosong, misal string 'ab' vs 'acb' atau array [1, 2, 5])</li><li>Gambar kisi (M+1)×(N+1) beserta label baris/kolom dan isi baris 0 serta kolom 0 terlebih dahulu</li><li>Isi 2–3 baris berikutnya persis mengikuti baris kode Anda (bukan intuisi kepala) untuk menyingkap typo indeks</li><li>Verifikasi sel akhir jawaban (dp[M][N] atau max tabel) cocok dengan jawaban manual</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Dry-run tabel DP adalah simulasi eksekusi kode secara manual pada matriks ukuran kecil (≤ 4×4) guna memvalidasi base case, arah loop, dan rumus transisi.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Prosedur 4-kotak: isi baris 0 & kolom 0 sesuai kode inisialisasi → hitung sel (1,1), (1,2), (2,1), (2,2) dengan membaca persis ekspresi kode → bandingkan dengan nilai kebenaran masalah.</p>
<h4>Contoh &amp; latihan</h4>
<p>Menguji Edit Distance untuk 'ab' (baris) → 'ac' (kolom): baris 0 = [0,1,2], kolom 0 = [0,1,2]. Sel (1,1) 'a'=='a' → dp[0][0]=0. Sel (1,2) 'a'≠'c' → 1+min(dp[0][2]=2, dp[1][1]=0, dp[0][1]=1)=1. Sel (2,1) 'b'≠'a' → 1. Sel (2,2) 'b'≠'c' → 1+min(1,1,0)=1. Hasil = 1! Latihan: Lakukan dry-run tabel LCS 3×3 untuk s1 = 'ab' dan s2 = 'ba'.</p>
<h4>Batas Cakupan</h4>
<p>Khusus verifikasi manual saat wawancara langsung; pengujian stres otomatis (stress testing) dibahas pada Buku 25.</p>
<h4>Keterkaitan</h4>
<p>Menutup Bab 16 sebagai keterampilan verifikasi akhir sebelum masuk ke simulasi sprint berwaktu pada Bab 17. Sumber: McDowell, Cracking the Coding Interview Ed. 6 (2015) §7; Aziz dkk., Elements of Programming Interviews in Python (2016) §1.</p>
<h4>Kesalahan umum</h4>
<p>Mengisi tabel dry-run berdasarkan jawaban yang diinginkan di kepala alih-alih mengeksekusi kondisi if/else kode secara harfiah.</p>
</details>
</details>
<details>
<summary><h2>Bab 17: Simulasi Sprint Wawancara DP 45 Menit</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyediakan 4 paket simulasi wawancara DP berbatas waktu 45 menit (dari Medium 1D hingga Hard Interval/State Machine) beserta rubrik evaluasi dan teknik komunikasi.</p>
<details>
<summary><h3>A. Sprint 1: 1D DP & House Robber / Decode Ways (45 Menit)</h3></summary>
<p><strong>Catatan:</strong> Menguji kecepatan menurunkan relasi rekursi dari nol, menulis solusi bersih, dan mengompresi ruang ke O(1) saat follow-up.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menyelesaikan dua soal 1D DP beruntun dalam 45 menit lengkap dengan penanganan kasus tepi '0' dan kompresi O(1).</p>
<h4>Poin bahasan</h4>
<ul><li>Soal 1 (20 menit): Decode Ways dengan validasi '0' di awal, '00', dan '27'–'99'</li><li>Follow-Up 1: Turunkan penggunaan memori dari array O(N) ke dua variabel O(1)</li><li>Soal 2 (25 menit): House Robber II (array melingkar) termasuk kasus panjang 1 dan 2</li><li>Target: sebutkan 4 langkah DP (state, transisi, base case, urutan) sebelum mulai mengetik</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Sprint 1 mengukur kelancaran merumuskan DP linear tanpa tersandung pada kondisi batas indeks nol atau panjang satu.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pembagian 45 menit: 3 menit klarifikasi & contoh → 7 menit rumuskan 4 langkah DP → 10 menit kode + kompresi → 5 menit dry-run (total 20–25 menit per soal).</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada Decode Ways s = '10', dry-run wajib memastikan i=2 ('0') tidak mengambil cabang 1-digit (dp[1]), melainkan hanya cabang 2-digit ('10' ∈ [10..26] → dp[0]=1). Latihan: Jalankan dry-run Decode Ways pada s = '1201' dalam waktu maksimal 2 menit.</p>
<h4>Batas Cakupan</h4>
<p>Mencakup materi Bab 1–2; soal LIS O(N log N) lebih cocok sebagai latihan terpisah.</p>
<h4>Keterkaitan</h4>
<p>Menguji penguasaan Bab 1–2 secara terpadu sebelum masuk ke Sprint Knapsack pada 17.B. Sumber: McDowell, Cracking the Coding Interview Ed. 6 (2015) §8.1; Aziz dkk., Elements of Programming Interviews in Python (2016) §16.7.</p>
<h4>Kesalahan umum</h4>
<p>Langsung mengode tanpa menuliskan definisi arti dp[i] secara lisan sehingga bingung saat memeriksa indeks s[i] vs s[i-1].</p>
</details>
<details>
<summary><h3>B. Sprint 2: Knapsack & Coin Change + Follow-Up Kompresi Ruang (45 Menit)</h3></summary>
<p><strong>Catatan:</strong> Menguji ketajaman membedakan 0/1 Knapsack vs Unbounded Knapsack dan menjelaskan alasan arah loop 1D di hadapan pewawancara.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menyelesaikan Partition Equal Subset Sum dan Coin Change II dalam 45 menit beserta penjelasan lisan arah iterasi kapasitas.</p>
<h4>Poin bahasan</h4>
<ul><li>Soal 1 (20 menit): Partition Equal Subset Sum (cek total ganjil, target = total // 2, loop mundur)</li><li>Follow-Up 1: Bagaimana mencetak salah satu subsetnya jika pewawancara memintanya? (simpan tabel 2D dan lacak balik seperti 4.E)</li><li>Soal 2 (25 menit): Coin Change II (jumlah kombinasi koin, loop koin di luar)</li><li>Follow-Up 2: Apa yang berubah jika urutan koin dianggap berbeda (Combination Sum IV)?</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Sprint 2 menguji kemampuan mengelola transisi dan arah loop 1D pada keluarga Knapsack di bawah tekanan waktu.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Verifikasi wajib: cek kasus total ganjil pada Partition Equal Subset Sum dan cek kasus amount == 0 (hasil 1 cara) pada Coin Change II.</p>
<h4>Contoh &amp; latihan</h4>
<p>Saat pewawancara bertanya mengapa Partition Equal memakai loop mundur, jelaskan: 'Agar dp[s - num] masih berasal dari baris i - 1 sehingga setiap angka hanya dipakai maksimal sekali.' Latihan: Jelaskan perbedaan output Coin Change II vs Combination Sum IV untuk coins = [2, 3], target = 5.</p>
<h4>Batas Cakupan</h4>
<p>Mencakup materi Bab 4–5; Bounded Knapsack dengan batasan jumlah per koin tidak termasuk paket standar ini.</p>
<h4>Keterkaitan</h4>
<p>Menguji materi Bab 4–5 dalam simulasi waktu nyata sebelum beralih ke Sprint 2D String DP pada 17.C. Sumber: Laaksonen, Competitive Programmer's Handbook (2018) §7.1, §7.4; Erickson, Algorithms (2019) §3.6.</p>
<h4>Kesalahan umum</h4>
<p>Tidak mampu menjelaskan mengapa loop koin diletakkan di luar pada Coin Change II saat ditanya oleh pewawancara.</p>
</details>
<details>
<summary><h3>C. Sprint 3: 2D String DP — Edit Distance / LCS + Rekonstruksi Jalur (45 Menit)</h3></summary>
<p><strong>Catatan:</strong> Menguji ketelitian mengisi tabel 2D (M+1)×(N+1), melakukan dry-run 4×4, dan menambahkan fitur rekonstruksi langkah.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menyelesaikan Edit Distance atau LCS dalam 45 menit lengkap dengan follow-up kompresi O(min(M, N)) maupun rekonstruksi operasi sunting.</p>
<h4>Poin bahasan</h4>
<ul><li>Soal Inti (25 menit): Edit Distance (Levenshtein) dengan tabel 2D (M+1)×(N+1) dan dry-run tabel kecil</li><li>Follow-Up A (10 menit): Kompresi memori menjadi O(min(M, N)) menggunakan prev_diag atau dua array</li><li>Follow-Up B (10 menit): Cetak urutan operasi (Insert/Delete/Replace) dengan melacak mundur tabel 2D</li><li>Pastikan base case baris 0 (0..N) dan kolom 0 (0..M) terisi benar sebelum loop utama</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Sprint 3 menilai penguasaan DP dua-urutan baik dari sisi efisiensi memori maupun kemampuan pelacakan balik tabel keputusan.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pada rekonstruksi Edit Distance dari (i, j): jika s1[i-1]==s2[j-1] lompat ke (i-1, j-1); jika tidak, bandingkan ketiga sel tetangga untuk menentukan apakah langkah optimalnya Replace, Delete, atau Insert.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada s1='cat', s2='cut': dari (3,3) 't'=='t' → (2,2); di (2,2) 'a'≠'u', nilai dp[1][1]=0 paling kecil dibanding dp[1][2]=1 dan dp[2][1]=1 → catat Replace 'a'→'u', pindah ke (1,1). Latihan: Sebutkan urutan langkah yang dihasilkan jika menelusuri mundur tabel Edit Distance dari 'ab' ke 'a'.</p>
<h4>Batas Cakupan</h4>
<p>Mencakup materi Bab 7; soal Regex Matching lebih cocok disimulasikan pada paket Hard di 17.D.</p>
<h4>Keterkaitan</h4>
<p>Menguji materi Bab 7 dan Bab 14.A–B secara langsung sebelum menghadapi paket Hard pada 17.D. Sumber: Erickson, Algorithms (2019) §3.5; Aziz dkk., Elements of Programming Interviews in Python (2016) §16.2.</p>
<h4>Kesalahan umum</h4>
<p>Lupa mengisi base case baris 0 dan kolom 0 pada Edit Distance (mengakibatkan semua sel bernilai 0).</p>
</details>
<details>
<summary><h3>D. Sprint 4: Soal Hard (Burst Balloons / Regex Matching / Stock IV) (45 Menit)</h3></summary>
<p><strong>Catatan:</strong> Paket tingkat perusahaan teknologi papan atas yang menguji kemampuan menurunkan rekursi non-intuitif dari nol.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Memecahkan satu soal DP tingkat Hard secara utuh dalam 45 menit dengan pendekatan Top-Down terlebih dahulu lalu mengonversinya ke Bottom-Up bila diminta.</p>
<h4>Poin bahasan</h4>
<ul><li>Paket A — Burst Balloons: mulai dari menjelaskan mengapa balon pertama gagal, lalu ajukan balon terakhir di interval (l, r)</li><li>Paket B — Regular Expression Matching: pisahkan kasus p[j-1] == '*' (0 kali vs ≥ 1 kali) dan uji pola 'a*b*' terhadap ''</li><li>Paket C — Stock IV: tunjukkan State Machine (buy[K], sell[K]) dan optimasi cepat K ≥ N // 2</li><li>Strategi aman Hard: tulis Top-Down dfs(l, r) + memo terlebih dahulu karena transisinya lebih mudah diverifikasi daripada arah loop Bottom-Up</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Strategi Top-Down First pada soal Hard memprioritaskan kebenaran relasi rekursif dan base case agar solusi jalan lebih dulu sebelum konversi iteratif.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Alokasi 45 menit soal Hard: 10 menit eksplorasi contoh & temukan state → 10 menit buktikan transisi Top-Down → 15 menit implementasi & memo → 10 menit dry-run + opsi konversi Bottom-Up.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada Burst Balloons, menulis `def dfs(l, r):` dengan memoization hanya butuh ~12 baris kode bersih dan langsung menghindari risiko salah arah loop len = 2..N+1 di menit ke-30. Latihan: Pada Regex Matching Top-Down `dfs(i, j)`, apa base case ketika `j == len(p)` dan ketika `i == len(s)`?</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada 1 soal Hard utuh per sesi 45 menit.</p>
<h4>Keterkaitan</h4>
<p>Menguji puncak kesulitan Bab 7–9 dan memberi bahan evaluasi untuk rubrik pada 17.E. Sumber: Kleinberg & Tardos, Algorithm Design (2006) §6.5; Laaksonen, Competitive Programmer's Handbook (2018) §7.</p>
<h4>Kesalahan umum</h4>
<p>Terburu-buru menulis loop 3-lapis Bottom-Up untuk Burst Balloons sebelum yakin dengan batas indeks terbuka (l, r) dan padding [1].</p>
</details>
<details>
<summary><h3>E. Rubrik Evaluasi Mandiri & Strategi Menjelaskan Transisi State ke Pewawancara</h3></summary>
<p><strong>Catatan:</strong> Menjelaskan 'mengapa' di balik definisi dp[i] membuat pewawancara langsung paham alur pikir Anda meski ada satu typo kecil.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mengevaluasi performa simulasi DP menggunakan rubrik 4 pilar serta menguasai teknik verbalisasi transisi rekursi ke tabel.</p>
<h4>Poin bahasan</h4>
<ul><li>Pilar 1 — Perumusan State & Transisi: dapatkah Anda mendefinisikan arti dp[...] dalam 1 kalimat sebelum mengode?</li><li>Pilar 2 — Alur Progresif: mulai dari Brute Force Rekursi → Memoization → Tabulation → Kompresi Ruang</li><li>Pilar 3 — Ketelitian Implementasi: base case, sentinel inf/-inf, dan arah loop bebas bug</li><li>Pilar 4 — Verifikasi & Kompleksitas: dry-run tabel kecil menemukan bug dan kompleksitas waktu/ruang tepat</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Alur Progresif DP adalah teknik komunikasi wawancara 4-tahap yang menunjukkan penguasaan bertingkat dari solusi naif hingga solusi optimal memori.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Skor kesiapan (0–4 per pilar): target lulus wawancara minimal ≥ 3 pada seluruh 4 pilar, dengan waktu total ≤ 40 menit termasuk dry-run.</p>
<h4>Contoh &amp; latihan</h4>
<p>Kalimat pembuka yang kuat: 'Untuk mencari koin minimum, saya definisikan dp[a] sebagai jumlah koin minimum untuk membentuk nilai a. Saya bisa mulai dengan rekursi + memoization O(A·N), lalu mengubahnya ke array 1D Bottom-Up untuk menghindari batas rekursi.' Latihan: Sebutkan 4 tahap Alur Progresif DP saat menghadapi soal baru di wawancara.</p>
<h4>Batas Cakupan</h4>
<p>Khusus komunikasi wawancara teknis DP; aspek non-teknis/behavioral dibahas pada Buku 26.</p>
<h4>Keterkaitan</h4>
<p>Menutup Bab 17 dengan evaluasi diri sebelum merangkum seluruh peta pola DP di Bab 18. Sumber: McDowell, Cracking the Coding Interview Ed. 6 (2015) §7–§8; Aziz dkk., Elements of Programming Interviews in Python (2016) §1.</p>
<h4>Kesalahan umum</h4>
<p>Langsung menulis array 1D terkompresi di menit ke-2 tanpa menjelaskan model 2D atau relasi rekursi awalnya sehingga pewawancara kesulitan mengikuti logika Anda.</p>
</details>
</details>
<details>
<summary><h2>Bab 18: Peta Pemilihan Pola DP & Jembatan ke Buku 25</h2></summary>
<p><strong>Catatan:</strong> Bab penutup ini merangkum seluruh pola DP wawancara ke dalam pohon keputusan cepat, matriks kompleksitas 25 pola inti, dan jembatan menuju DP kompetisi pemrograman di Buku 25.</p>
<details>
<summary><h3>A. Pohon Keputusan 1D, Knapsack, & Grid DP</h3></summary>
<p><strong>Catatan:</strong> Mengidentifikasi keluarga pola dalam 15 detik pertama berdasarkan bentuk input dan kendala soal.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Memetakan soal berinput array tunggal, himpunan berkapasitas, atau matriks 2D langsung ke pola DP Bab 2–6 yang tepat.</p>
<h4>Poin bahasan</h4>
<ul><li>Input 1 array, pilihan bergantung i-1..i-2 atau j &lt; i → 1D DP (House Robber, Decode Ways, LIS)</li><li>Himpunan item + target kapasitas/jumlah, tiap item maks 1x → 0/1 Knapsack (loop mundur)</li><li>Himpunan koin/potongan + target, boleh dipakai berkali-kali → Unbounded Knapsack (koin luar = kombinasi, target luar = permutasi)</li><li>Matriks R×C dengan gerak satu arah (kanan/bawah) → Grid 2D DP (jika butuh HP ≥ 1 seperti Dungeon, isi mundur)</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Klasifikasi pola awal memisahkan masalah berdasarkan struktur domain (barisan 1D, multiset berkapasitas, atau grid DAG 2D).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Alur cepat: 1 array tanpa target → 1D DP; 1 array + target/kapasitas → Knapsack (cek sekali pakai vs ulang); matriks kanan/bawah → Grid DP (cek gerak 4-arah? Jika ya → BFS/Dijkstra Buku 23).</p>
<h4>Contoh &amp; latihan</h4>
<p>Soal 'Target Sum' (+ / -) mereduksi tanda menjadi partisi subset sekali pakai → 0/1 Knapsack (4.C). Soal 'Unique Paths II' bergerak kanan/bawah dengan rintangan → Grid 2D DP (6.A). Latihan: Tentukan pola DP yang tepat untuk soal 'cari luas persegi '1' terbesar di matriks biner'.</p>
<h4>Batas Cakupan</h4>
<p>Merangkum Bab 2–6; pola non-DP pada array/grid tetap merujuk Buku 22 dan Buku 23.</p>
<h4>Keterkaitan</h4>
<p>Membuka Bab 18 dengan peta keputusan Bab 2–6 sebelum melanjutkannya ke String, Interval, dan Tree DP pada 18.B. Sumber: Erickson, Algorithms (2019) §3; Laaksonen, Competitive Programmer's Handbook (2018) §7.</p>
<h4>Kesalahan umum</h4>
<p>Memakai Grid 2D DP ketika soal mengizinkan gerak ke 4 arah (atas, bawah, kiri, kanan) yang berpotensi membentuk siklus.</p>
</details>
<details>
<summary><h3>B. Pohon Keputusan String, Interval, State Machine, & Tree DP</h3></summary>
<p><strong>Catatan:</strong> Menentukan dimensi state berdasarkan apakah soal membandingkan dua urutan, mengoperasi rentang [i..j], mengelola status harian, atau menelusuri pohon.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Memilih secara tepat antara Dua-Urutan 2D DP, Interval DP, State Machine DP, dan Tree DP.</p>
<h4>Poin bahasan</h4>
<ul><li>Dua string/array dibandingkan elemen demi elemen → Dua-Urutan 2D DP dp[i][j] (LCS, Edit Distance, Regex)</li><li>Operasi pada sub-segmen/palindrom/titik belah di antara l dan r → Interval DP dp[l][r] (panjang L kecil → besar)</li><li>Aksi harian dengan status kepemilikan/cooldown/fee/K transaksi → State Machine DP (Hold, Sold, Rest)</li><li>Struktur pohon biner/N-ary dengan keputusan di induk bergantung anak → Tree DP Post-Order (tupel status)</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Pemetaan dimensi state mengaitkan jenis struktur dan arah ketergantungan: (i, j) untuk dua prefiks, [l, r] untuk interval dalam-ke-luar, dan vektor status untuk FSM/Tree.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Cek cepat: 2 string → dp[i][j] (i, j maju); 1 string/array potong/gabung ujung → dp[l][r] (L kecil ke besar); deret waktu aksi terbatas → FSM O(1); pohon → DFS post-order.</p>
<h4>Contoh &amp; latihan</h4>
<p>Soal 'Burst Balloons' menggabungkan sub-masalah di kiri dan kanan titik k → Interval DP (8.D). Soal 'Binary Tree Cameras' menggantungkan status pengawasan induk pada kedua anak → 3-State Tree DP (10.C). Latihan: Tentukan kategori pola DP untuk soal 'ubah kata A menjadi kata B dengan biaya minimum'.</p>
<h4>Batas Cakupan</h4>
<p>Merangkum Bab 7–10; algoritma string eksak seperti KMP/Z-function dibahas pada Buku 22/25.</p>
<h4>Keterkaitan</h4>
<p>Melengkapi peta 18.A dengan pola Bab 7–10 sebelum menutup peta pola dengan Bitmask & Counting DP di 18.C. Sumber: Kleinberg & Tardos, Algorithm Design (2006) §6.2–§6.6; Cormen dkk., Intro. Algorithms Ed. 4 (2022) §14.</p>
<h4>Kesalahan umum</h4>
<p>Mencoba menyelesaikan masalah Interval DP seperti Matrix Chain Multiplication dengan 1D DP maju sehingga ketergantungan sisi kanan belum terhitung.</p>
</details>
<details>
<summary><h3>C. Pohon Keputusan Bitmask, Game Theory, & Counting DP</h3></summary>
<p><strong>Catatan:</strong> Sinyal batasan N ≤ 20, permainan bergantian dua pemain, dan modulo 10^9 + 7 langsung mengarahkan ke kelompok pola Bab 11–13.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mengenali pola Bitmask DP, Minimax Game Theory DP, Probabilitas DP, dan Counting DP dari ciri batasan serta output soal.</p>
<h4>Poin bahasan</h4>
<ul><li>Batasan N ≤ 20 + perlu tahu elemen mana saja yang sudah terpakai → Bitmask DP (mask 0..2^N - 1)</li><li>Dua pemain bergantian bermain optimal + ambil dari ujung atau tumpukan → Minimax DP (selisih skor atau Winning State)</li><li>Langkah acak dengan peluang seragam/transisi K langkah → Probabilitas DP (atau Sliding Window jika rentang kontinu)</li><li>Hitung jumlah struktur/kombinasi + jawaban modulo 10^9 + 7 → Counting DP (Catalan, transisi vektor konstan, profil kolom)</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Identifikasi berbasis batasan memanfaatkan sinyal numerik (N ≤ 20, 10^9 + 7, probabilitas [0..1]) untuk mempersempit ruang desain dalam hitungan detik.</p>
<h4>Rumus &amp; prosedur</h4>
<p>N ≤ 20 & butuh himpunan → Bitmask; 2 pemain optimal → Minimax (cek dulu apakah ada pola paritas O(1) seperti Nim!); hitung jumlah cara modulo 10^9+7 → Counting DP.</p>
<h4>Contoh &amp; latihan</h4>
<p>Melihat N ≤ 12 pada soal mengunjungi semua simpul graf → langsung pilih Bitmask BFS/TSP (11.C). Melihat N ≤ 10^5 dengan aturan huruf vokal berurutan modulo 10^9+7 → Counting DP 5-state konstan (13.C). Latihan: Jika soal memiliki N = 16 kota dan meminta rute terpendek mengunjungi semua kota, pola DP apa yang paling sesuai?</p>
<h4>Batas Cakupan</h4>
<p>Merangkum Bab 11–13 untuk skala wawancara; variasi N &gt; 20 atau K = 10^9 dibahas di Buku 25.</p>
<h4>Keterkaitan</h4>
<p>Melengkapi 18.A–18.B sehingga seluruh Bab 2–13 terpetakan sebelum tabel kompleksitas pada 18.D. Sumber: Laaksonen, Competitive Programmer's Handbook (2018) §7, §10.5, §25; Skiena, Algorithm Design Manual Ed. 3 (2020) §10.</p>
<h4>Kesalahan umum</h4>
<p>Menggunakan Bitmask DP pada soal permainan padahal N = 10^9 dan sebenarnya merupakan permainan paritas matematika O(1).</p>
</details>
<details>
<summary><h3>D. Matriks Kompleksitas Waktu & Ruang 25 Pola Inti DP Wawancara</h3></summary>
<p><strong>Catatan:</strong> Lembar referensi cepat untuk mengecek apakah solusi DP yang dirancang lolos batas waktu 10^7–10^8 operasi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Merangkum kompleksitas waktu dan ruang terbaik yang dapat dicapai dari 25 pola inti DP wawancara beserta bentuk terkompresinya.</p>
<h4>Poin bahasan</h4>
<ul><li>1D DP Dasar (House Robber, Decode Ways, Kadane, Stock I–III): Waktu O(N), Ruang O(1)</li><li>1D DP Lanjutan (LIS O(N log N), Word Break O(N·L²), Weighted Job Scheduling O(N log N)): Ruang O(N)</li><li>Knapsack & Grid/String 2D (0/1, Unbounded, Edit Distance, LCS, Unique Paths): Waktu O(N·W) atau O(M·N), Ruang terkompresi O(W) atau O(min(M, N))</li><li>Interval DP (Burst Balloons, Cut Stick): O(N³) waktu, O(N²) ruang; Bitmask (Partition/TSP): O(N·2^N) hingga O(N²·2^N)</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Matriks kompleksitas DP merumuskan anggaran waktu sebagai (jumlah state unik) × (biaya transisi per state) dan ruang sebagai ukuran lapisan aktif setelah kompresi.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Ringkasan batas aman wawancara: O(N)/O(N log N) untuk N ≤ 10^5; O(N²) untuk N ≤ 2000; O(N³) untuk N ≤ 300; O(N·2^N) untuk N ≤ 20.</p>
<h4>Contoh &amp; latihan</h4>
<p>Jika N = 5000 dan solusi Anda masih O(N³) (1,25×10^11 operasi), dipastikan TLE sehingga harus mencari reduksi ke O(N²) (misal Prefix Sum 14.D atau Palindrome Partitioning II 8.C). Latihan: Bandingkan kompleksitas ruang sebelum dan sesudah kompresi pada Edit Distance dua string berpanjang M dan N.</p>
<h4>Batas Cakupan</h4>
<p>Merangkum seluruh kompleksitas pola Bab 2–14 pada skala wawancara.</p>
<h4>Keterkaitan</h4>
<p>Menyatukan seluruh peta 18.A–18.C dalam angka kompleksitas konkret sebelum jembatan ke Buku 25 pada 18.E. Sumber: Cormen dkk., Intro. Algorithms Ed. 4 (2022) §14; Laaksonen, Competitive Programmer's Handbook (2018) §1, §7.</p>
<h4>Kesalahan umum</h4>
<p>Melaporkan kompleksitas ruang solusi yang masih memakai tabel 2D penuh sebagai O(N) atau lupa menyebut faktor log N pada LIS Patience Sorting.</p>
</details>
<details>
<summary><h3>E. Jembatan ke Buku 25: Transisi ke DP Kompetisi Pemrograman (Digit DP, SOS DP, CHT)</h3></summary>
<p><strong>Catatan:</strong> Wawancara teknis umumnya berhenti di O(N²), O(N³), atau Bitmask N ≤ 20; ketika berhadapan dengan ICPC dan Codeforces, DP ditingkatkan ke level optimasi aljabar dan angka raksasa.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Memetakan perbedaan cakupan DP wawancara (Buku 24) dengan teknik DP kompetisi pemrograman tingkat lanjut pada Buku 25.</p>
<h4>Poin bahasan</h4>
<ul><li>Digit DP (Buku 25): menghitung bilangan dengan sifat digit tertentu pada rentang [L..R] hingga 10^18 menggunakan state (pos, tight, ...)</li><li>Sum over Subsets / SOS DP (Buku 25): menghitung konvolusi subset dalam O(N·2^N) alih-alih O(3^N)</li><li>Convex Hull Trick & Divide-and-Conquer DP Optimization (Buku 25): memangkas transisi O(N²) menjadi O(N log N) atau O(N) lewat sifat monotonik/kuadratik</li><li>Broken Profile DP & Eksponensiasi Matriks O(K³ log N) (Buku 25): memperluas Domino Tiling (13.D) dan Knight Dialer (13.B) ke N = 10^18</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>DP Kompetisi Pemrograman memperluas fondasi state dan transisi DP wawancara dengan memanfaatkan struktur aljabar (konveksitas, ketergantungan kuadrilateral, eksponensiasi matriks) untuk menembus batas N = 10^5 hingga 10^18.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Contoh lompatan Buku 24 → Buku 25: Knight Dialer 10-state O(N) (13.B) menjadi O(10³ log N) via eksponensiasi matriks; Domino 2×N (13.D) menjadi papan W×N via Broken Profile; Interval O(N³) (8.E) menjadi O(N²) via Knuth Optimization.</p>
<h4>Contoh &amp; latihan</h4>
<p>Jika soal wawancara menanyakan jumlah jalan kuda untuk N = 5000, DP O(N) Buku 24 sudah optimal; namun jika Codeforces Div. 1 memberi N = 10^18, Anda membutuhkan eksponensiasi matriks transisi 10×10 pada Buku 25. Latihan: Sebutkan dua teknik optimasi DP di Buku 25 yang mempercepat transisi O(N²) atau O(N³) pada batasan N besar.</p>
<h4>Batas Cakupan</h4>
<p>Hanya menjelaskan peta transisi; implementasi lengkap Digit DP, SOS DP, Convex Hull Trick, dan Knuth Optimization dibahas tuntas pada Buku 25.</p>
<h4>Keterkaitan</h4>
<p>Menutup Buku 24 dan membuka gerbang langsung menuju Buku 25 (Kompetisi Pemrograman: ICPC dan Codeforces). Sumber: Laaksonen, Competitive Programmer's Handbook (2018) §10.5, §23; Cormen dkk., Intro. Algorithms Ed. 4 (2022) §14.</p>
<h4>Kesalahan umum</h4>
<p>Mencoba menulis Convex Hull Trick atau Digit DP yang rumit pada soal wawancara standar yang sebenarnya cukup diselesaikan dengan 1D/2D DP bersih dalam 20 menit.</p>
</details>
</details>
