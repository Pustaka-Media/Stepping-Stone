<h1>Wawancara Teknis: Tree, Graph, dan Rekursi</h1>
<h2>Daftar Bab Buku 23</h2>
<p><strong>Batas Cakupan:</strong> Pola inti wawancara teknis untuk struktur non-linear dan eksplorasi rekursif: Tree Traversal (rekursif, iteratif, Morris), properti &amp; jalur Binary Tree, LCA, Binary Search Tree (BST), Linked List lanjutan, graf implisit grid 2D (BFS/DFS), graf eksplisit &amp; deteksi siklus, Topological Sort (Kahn &amp; Hierholzer), jalur terpendek wawancara (Word Ladder, Dijkstra, Bellman-Ford K-stops), Union-Find (DSU), Backtracking &amp; Pruning (Subsets, Permutations, N-Queens, Sudoku), serta studi kasus industri dan simulasi sprint 45 menit. TIDAK membahas teori graf lanjutan (Buku 11), pola Array/String/Hash Map dasar (Buku 22), atau Dynamic Programming wawancara (Buku 24).</p>
<details>
<summary><h2>Bab 1: Peta Struktur Non-Linear & Pola Berpikir Rekursif di Wawancara</h2></summary>
<p><strong>Catatan:</strong> Membekali kandidat dengan model mental call stack, pemisahan arah rekursi top-down vs bottom-up, dan konversi ke iterasi.</p>
<details>
<summary><h3>A. Anatomi Soal Tree, Graph, dan Rekursi di Wawancara FAANG & Startup Indonesia</h3></summary>
<p><strong>Catatan:</strong> Memetakan proporsi dan pola soal non-linear pada sesi wawancara 45 menit di perusahaan teknologi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu mengidentifikasi jenis struktur non-linear (Tree, BST, Grid, Directed Graph, atau Search Tree) dalam 2 menit pertama wawancara.</p>
<h4>Poin bahasan</h4>
<ul><li>Soal Tree/BST menguji pemikiran rekursif bersih dan manajemen nilai kembalian antar-subpohon.</li><li>Soal Graph dan Grid menguji pemodelan relasi, pencegahan siklus (visited), serta pilihan BFS (jarak terpendek) vs DFS (keterjangkauan).</li><li>Soal Backtracking menguji eksplorasi ruang keputusan kombinatorial beserta strategi pemangkasan (pruning).</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Struktur non-linear adalah struktur data di mana satu elemen dapat terhubung ke lebih dari satu elemen berikutnya (bercabang atau bersiklus).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Klarifikasi wajib awal: `apakah berarah?`, `bolehkah ada siklus?`, `apakah terhubung?`, `bolehkah nilai negatif/duplikat?`.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pewawancara meminta: 'Diberikan daftar prasyarat mata kuliah, tentukan apakah seluruh mata kuliah bisa diambil.' Alih-alih menganggapnya Tree, pertanyaan klarifikasi mengungkap bahwa satu kuliah bisa punya banyak prasyarat dan berpotensi membentuk siklus → ini adalah **Directed Graph** (deteksi siklus / Topological Sort, Bab 9.A)! Latihan: Mengapa satu simpul pada Tree tidak boleh memiliki dua jalur berbeda dari akar?</p>
<h4>Batas Cakupan</h4>
<p>Fokus: klasifikasi awal soal wawancara; teori graf mendalam mengacu ke Buku 11.</p>
<h4>Keterkaitan</h4>
<p>Melanjutkan disiplin klarifikasi dari Buku 22 Bab 1.A ke ranah non-linear. Sumber: McDowell, Cracking the Coding Interview Ed. 6 (2015) §4 & §8; Aziz dkk., Elements of Programming Interviews in Python (2016) §9 & §15.</p>
<h4>Kesalahan umum</h4>
<p>Langsung mengasumsikan graf terhubung penuh atau bebas siklus tanpa bertanya kepada pewawancara.</p>
</details>
<details>
<summary><h3>B. Call Stack, Base Case, & Kompleksitas Ruang Rekursi O(H)</h3></summary>
<p><strong>Catatan:</strong> Memahami bagaimana frame fungsi menumpuk di memori stack dan mengapa ruang Tree DFS adalah O(H), bukan O(1).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menghitung kompleksitas ruang rekursi pada pohon seimbang O(log N) vs pohon miring O(N) serta menulis base case yang aman.</p>
<h4>Poin bahasan</h4>
<ul><li>Setiap pemanggilan rekursif mendorong satu stack frame ke memori call stack hingga mencapai *base case* (misal `node is None`).</li><li>Pada Binary Tree berjumlah N simpul dengan tinggi H, kedalaman maksimum stack adalah H, sehingga ruang tambahan rekursi adalah O(H).</li><li>Pohon seimbang memberi ruang O(log N), sedangkan pohon miring (skewed tree seperti rantai) jatuh ke O(N) dan berisiko Stack Overflow jika N = 10^5.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Call Stack Space adalah memori sementara yang dipakai oleh frame pemanggilan fungsi aktif sepanjang jalur dari akar hingga simpul terdalam saat ini.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Tinggi pohon H: `⌊log2 N⌋ + 1 ≤ H ≤ N` (konvensi 1-indexed berbasis jumlah level simpul seperti `maxDepth`); ruang rekursi Tree DFS = O(H).</p>
<h4>Contoh &amp; latihan</h4>
<p>Hitung kedalaman maksimum fungsi `maxDepth(root)` pada pohon miring kanan 1→2→3→4 (N=4, H=4). Frame yang aktif serentak di puncak rekursi adalah `[maxDepth(1), maxDepth(2), maxDepth(3), maxDepth(4), maxDepth(None)]` → butuh 5 frame = O(N). Sebaliknya pada pohon biner penuh 15 simpul (H=4), hanya 4–5 frame yang aktif bersamaan! Latihan: Mengapa kompleksitas waktu fungsi rekursif bercabang dua `f(n-1) + f(n-1)` adalah O(2^n) sedangkan ruangnya tetap O(n)?</p>
<h4>Batas Cakupan</h4>
<p>Fokus: analisis ruang stack rekursi pada Tree & Search Tree; teknik konversi ke iterasi dibahas di 1.D.</p>
<h4>Keterkaitan</h4>
<p>Menjadi dasar wajib saat melaporkan kompleksitas ruang di Bab 2–5 dan Bab 16.D. Sumber: McDowell, Cracking the Coding Interview Ed. 6 (2015) §VI & §8; Cormen dkk., Intro. Algorithms Ed. 4 (2022) §2.</p>
<h4>Kesalahan umum</h4>
<p>Mengklaim solusi Tree DFS rekursif memakai ruang tambahan O(1) hanya karena tidak mengalokasikan array atau Hash Map eksplisit.</p>
</details>
<details>
<summary><h3>C. Rekursi Top-Down vs Bottom-Up pada Struktur Pohon</h3></summary>
<p><strong>Catatan:</strong> Membedakan pola mewariskan konteks dari induk ke anak (Top-Down) vs mengembalikan agregat anak ke induk (Bottom-Up).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu memilih antara pendekatan Top-Down (Pre-order) dan Bottom-Up (Post-order) sesuai kebutuhan soal pohon.</p>
<h4>Poin bahasan</h4>
<ul><li>Top-Down (Pre-order): induk menghitung parameter (misal kedalaman saat ini, batas `(min, max)` BST, atau `curr_sum`) dan meneruskannya ke anak.</li><li>Bottom-Up (Post-order): anak menghitung hasil subpohonnya lebih dulu (misal tinggi subpohon, diameter, atau LCA), lalu induk menggabungkannya.</li><li>Jika jawaban di simpul butuh informasi dari KEDUA subpohon kiri dan kanan sebelum diputuskan, wajib gunakan Bottom-Up!</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Rekursi Bottom-Up adalah pola post-order di mana nilai kembalian fungsi subpohon anak menentukan komputasi di simpul induk.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Top-Down: `dfs(node, state_dari_induk)`; Bottom-Up: `left_res = dfs(node.left); right_res = dfs(node.right); return combine(left_res, right_res)`.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada `Path Sum I` (apakah ada jalur akar-ke-daun berjumlah target), informasi sisa target diteruskan **Top-Down** dari akar ke daun (`dfs(node, rem - node.val)`). Sebaliknya pada `Maximum Depth` atau `Balanced Binary Tree`, induk butuh tahu tinggi kiri dan tinggi kanan lebih dulu → **Bottom-Up** (`1 + max(left_h, right_h)`). Latihan: Pola mana yang dipakai untuk `Validate BST` (Bab 5.A)?</p>
<h4>Batas Cakupan</h4>
<p>Fokus: pola desain rekursi pada Tree; Dynamic Programming pada DAG/Tree dibahas di Buku 24.</p>
<h4>Keterkaitan</h4>
<p>Menuntun pemilihan traversal di Bab 2 dan seluruh masalah properti pohon di Bab 3–4. Sumber: Aziz dkk., Elements of Programming Interviews in Python (2016) §9; McDowell, Cracking the Coding Interview Ed. 6 (2015) §4.</p>
<h4>Kesalahan umum</h4>
<p>Mencoba menghitung `isBalanced` secara Top-Down dengan memanggil `height()` berulang-ulang di tiap node sehingga kompleksitas memburuk dari O(N) menjadi O(N^2).</p>
</details>
<details>
<summary><h3>D. Mengonversi Rekursi ke Iterasi dengan Stack Eksplisit</h3></summary>
<p><strong>Catatan:</strong> Menghindari batas call stack OS pada pohon miring dalam (N = 10^5) dengan memindahkan state rekursi ke stack heap.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menulis versi iteratif Pre-order, In-order, dan Post-order memakai stack eksplisit secara bersih.</p>
<h4>Poin bahasan</h4>
<ul><li>Pre-order iteratif: pop `node`, proses, lalu dorong `node.right` DULU baru `node.left` (agar kiri keluar lebih awal dari stack LIFO!).</li><li>In-order iteratif: ikuti `curr = curr.left` sambil push ke stack hingga `None`, lalu pop, proses, dan pindah ke `curr.right`.</li><li>Post-order iteratif: gunakan penanda `(node, visited_bool)` di stack atau balik hasil Pre-order terbalik (`root → right → left` lalu reverse).</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Explicit Stack Simulation menggantikan call stack implisit kompiler dengan struktur stack/list eksplisit di memori heap.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Kompleksitas traversal iteratif: O(N) waktu, O(H) ruang (dan O(1) ruang dengan Morris Traversal di Bab 2.A).</p>
<h4>Contoh &amp; latihan</h4>
<p>In-order iteratif pada BST `[2, 1, 3]` (akar 2, kiri 1, kanan 3): `curr=2` → push 2, `curr=1` → push 1, `curr=None`. Pop 1 → cetak `[1]`, `curr=1.right=None`. Pop 2 → cetak `[1, 2]`, `curr=3` → push 3, `curr=None`. Pop 3 → cetak `[1, 2, 3]`! Latihan: Mengapa pada Pre-order iteratif `node.right` harus didorong ke stack sebelum `node.left`?</p>
<h4>Batas Cakupan</h4>
<p>Fokus: konversi DFS Tree ke iteratif; simulasi frame DFS graf umum telah dibahas di Buku 11 Bab 17.C.</p>
<h4>Keterkaitan</h4>
<p>Menyediakan alternatif aman-stack bagi traversal di Bab 2.A dan BST Iterator di Bab 5.E. Sumber: Aziz dkk., Elements of Programming Interviews in Python (2016) §9; Cormen dkk., Intro. Algorithms Ed. 4 (2022) §12.1.</p>
<h4>Kesalahan umum</h4>
<p>Mendorong `node.left` sebelum `node.right` pada Pre-order iteratif sehingga anak kanan diproses sebelum anak kiri.</p>
</details>
<details>
<summary><h3>E. Menyambung Fondasi Buku 22 (Hash Map, Deque, Prefix Sum) ke Tree & Graph</h3></summary>
<p><strong>Catatan:</strong> Memetakan struktur data linear Buku 22 yang menjadi mesin penggerak di balik soal Tree dan Graph.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menggunakan Deque, Hash Map, dan Prefix Sum sebagai komponen inti dalam algoritma Tree dan Graph wawancara.</p>
<h4>Poin bahasan</h4>
<ul><li>Deque (`collections.deque`) menjadi antrean O(1) wajib untuk BFS Level-Order Tree (Bab 2.B) dan jarak terpendek graf (Bab 7).</li><li>Hash Map / Hash Set menjadi alat wajib untuk `visited`, pemetaan `parent[node]`, `clone_map[old → new]`, dan `inorder_idx`.</li><li>Prefix Sum + Hash Map dari Buku 22 Bab 5.B langsung memecahkan `Path Sum III` pada Binary Tree dalam O(N)!</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Komposisi Pola (Pattern Composition) menggabungkan mekanika struktur linear (Hash Map, Deque) dengan traversal non-linear (DFS/BFS).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Path Sum III = DFS Rekursif + Prefix Sum Hash Map `{0: 1}` + Backtrack hapus `curr_sum` saat kembali ke induk.</p>
<h4>Contoh &amp; latihan</h4>
<p>Untuk merekonstruksi Binary Tree dari `preorder` dan `inorder` (Bab 2.D), mencari indeks `root.val` di dalam `inorder` secara linier memakan O(N^2) total. Dengan membangun Hash Map `idx_map = {val: i}` sekali di awal (pola Buku 22 Bab 2), pencarian turun jadi O(1) dan total konstruksi menjadi O(N)! Latihan: Mengapa BFS memakai `deque.popleft()` O(1) alih-alih `list.pop(0)` O(N)?</p>
<h4>Batas Cakupan</h4>
<p>Fokus: integrasi alat Buku 22 ke konteks Buku 23.</p>
<h4>Keterkaitan</h4>
<p>Menjembatani Buku 22 secara langsung menuju Tree Traversal di Bab 2. Sumber: McDowell, Cracking the Coding Interview Ed. 6 (2015) §4; Aziz dkk., Elements of Programming Interviews in Python (2016) §9 & §12.</p>
<h4>Kesalahan umum</h4>
<p>Menggunakan `list.pop(0)` untuk antrean BFS atau pencarian linier `inorder.index(val)` di dalam rekursi pohon sehingga kompleksitas jatuh ke O(N^2).</p>
</details>
</details>
<details>
<summary><h2>Bab 2: Penelusuran Pohon Biner (Tree Traversal) & Varian Level-Order</h2></summary>
<p><strong>Catatan:</strong> Menguasai seluruh varian traversal DFS/BFS pada Binary Tree, termasuk Morris Traversal O(1), tampilan samping, rekonstruksi, dan serialisasi.</p>
<details>
<summary><h3>A. Pre-order, In-order, & Post-order Rekursif vs Iteratif (Morris O(1) Space)</h3></summary>
<p><strong>Catatan:</strong> Memahami urutan kunjungan ketiga DFS klasik serta teknik Morris Traversal yang meminjam pointer kanan kosong untuk ruang O(1).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menuliskan ketiga traversal DFS serta memahami mekanisme Benang (Threaded Link) pada Morris In-order Traversal.</p>
<h4>Poin bahasan</h4>
<ul><li>Pre-order (`Root-L-R`) cocok untuk menyalin/serialisasi pohon; In-order (`L-Root-R`) menghasilkan urutan menaik pada BST; Post-order (`L-R-Root`) cocok untuk menghapus pohon atau agregasi bawah-ke-atas.</li><li>Morris Traversal mencapai ruang tambahan O(1) (tanpa stack maupun rekursi!) dengan sementara menautkan `predecessor.right = curr`.</li><li>Saat kembali mengunjungi `curr` melalui benang tersebut (`predecessor.right == curr`), putuskan kembali tautan agar struktur pohon tetap utuh lalu pindah ke `curr.right`.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Morris Traversal adalah metode penelusuran pohon berruang O(1) dengan memodifikasi sementara pointer kanan daun pendahulu (inorder predecessor) dan memulihkannya.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Kompleksitas Morris Traversal: setiap sisi dilalui maksimal 3 kali ⇒ O(N) waktu dan O(1) ruang tambahan.</p>
<h4>Contoh &amp; latihan</h4>
<p>Morris In-order pada `[2, 1, 3]`: mulai `curr=2`, punya anak kiri `1`. Pendahulu inorder dari `2` adalah `1` (paling kanan di subpohon kiri). Buat tautan sementara `1.right = 2`, geser `curr = 1`. `1.left` kosong → cetak `1`, pindah ke `curr = 1.right = 2`! Kini pendahulu `2` (`1`) sudah menunjuk ke `2` (`1.right == 2`) → putus `1.right = None`, cetak `2`, pindah ke `curr = 3` → cetak `3`. Hasil: `[1, 2, 3]` dalam O(1) ruang! Latihan: Mengapa kita wajib memulihkan `predecessor.right = None` setelah selesai?</p>
<h4>Batas Cakupan</h4>
<p>Fokus: traversal DFS dasar dan Morris In-order; varian iteratif stack dibahas di Bab 1.D.</p>
<h4>Keterkaitan</h4>
<p>Menyempurnakan Bab 1.D dengan teknik O(1) ruang yang dipakai juga pada Recover BST (Bab 5.E). Sumber: Aziz dkk., Elements of Programming Interviews in Python (2016) §9; Morris (1979), IPL.</p>
<h4>Kesalahan umum</h4>
<p>Lupa memutus kembali pointer sementara `predecessor.right = None` pada Morris Traversal sehingga pohon asli menjadi graf bersiklus.</p>
</details>
<details>
<summary><h3>B. Level-Order Traversal (BFS) & Zigzag Level Order dengan Deque</h3></summary>
<p><strong>Catatan:</strong> Memproses pohon lapis demi lapis menggunakan snapshot ukuran antrean `len(q)` di awal setiap tingkat.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menulis Level-Order BFS dan Zigzag Level Order dalam O(N) waktu dan O(W) ruang (W = lebar maksimum pohon).</p>
<h4>Poin bahasan</h4>
<ul><li>Kunci memisahkan tiap level: di awal iterasi while, ambil `level_size = len(q)` lalu jalankan loop `for _ in range(level_size)`.</li><li>Untuk Zigzag Level Order (kiri-ke-kanan di level genap, kanan-ke-kiri di level ganjil), cukup balik list `level` pada level ganjil atau isi array `level[idx]` secara terbalik (`level_size - 1 - i`).</li><li>Kompleksitas ruang BFS adalah O(W) di mana W adalah lebar level terluas (hingga N/2 pada pohon biner penuh, berbeda dengan O(H) pada DFS).</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Level-Order Traversal menelusuri pohon berdasarkan jarak kedalaman dari akar (depth 0, 1, 2, ...) menggunakan antrean FIFO.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Kompleksitas: O(N) waktu dan O(W) ruang (pada pohon penuh sempurna W ≈ N/2 = Θ(N)).</p>
<h4>Contoh &amp; latihan</h4>
<p>Pohon `[3, 9, 20, null, null, 15, 7]`. Level 0: `len(q)=1` (pop 3, push 9, 20) → `[3]`. Level 1: `len(q)=2` (pop 9; pop 20, push 15, 7) → `[9, 20]` (Zigzag balik jadi `[20, 9]`). Level 2: `len(q)=2` (pop 15, 7) → `[15, 7]`. Hasil Zigzag: `[[3], [20, 9], [15, 7]]`. Latihan: Mengapa pada Zigzag kita tidak boleh membalik urutan push anak ke `deque` tanpa hati-hati?</p>
<h4>Batas Cakupan</h4>
<p>Fokus: Level-Order dan Zigzag standar; tampilan sudut pandang khusus dibahas di 2.C.</p>
<h4>Keterkaitan</h4>
<p>Menggunakan Deque (Bab 1.E) dan menjadi pola dasar bagi Minimum Depth (Bab 3.A) serta Grid BFS (Bab 7). Sumber: McDowell, Cracking the Coding Interview Ed. 6 (2015) §4; Aziz dkk., Elements of Programming Interviews in Python (2016) §9.</p>
<h4>Kesalahan umum</h4>
<p>Memanggil `len(q)` langsung sebagai kondisi loop dalam tanpa menyimpannya di variabel `level_size` sehingga anak yang baru di-push ikut terproses di level yang sama.</p>
</details>
<details>
<summary><h3>C. Right Side View, Vertical Order Traversal, & Boundary of Binary Tree</h3></summary>
<p><strong>Catatan:</strong> Memetakan node berdasarkan koordinat `(row, col)` dan memfilter node terluar pada setiap lapisan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menyelesaikan Right Side View (BFS/DFS) dan Vertical Order Traversal menggunakan pemetaan koordinat `(col, row)`.</p>
<h4>Poin bahasan</h4>
<ul><li>Right Side View (BFS): pada setiap level, cukup ambil elemen terakhir `i == level_size - 1` (atau dengan DFS kunjungi `right` dulu dan ambil node pertama yang mencapai `depth == len(res)`).</li><li>Vertical Order Traversal: beri akar koordinat `(row=0, col=0)`; anak kiri ke `(row+1, col-1)` dan anak kanan ke `(row+1, col+1)`.</li><li>Kelompokkan ke Hash Map berdasarkan `col` (lacak `min_col..max_col` agar tanpa sorting kunci!), lalu urutkan tiap kolom berdasarkan `(row, val)`.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Coordinate Tree Projection memetakan setiap simpul pohon ke pasangan bilangan bulat `(baris, kolom)` untuk kueri spasial.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Aturan koordinat anak: kiri `(r + 1, c - 1)`, kanan `(r + 1, c + 1)`. Right Side View: O(N) waktu, O(H) atau O(W) ruang.</p>
<h4>Contoh &amp; latihan</h4>
<p>Vertical Order pada `[3, 9, 20, null, null, 15, 7]`: `3` di `(0, 0)`, `9` di `(1, -1)`, `20` di `(1, 1)`, `15` di `(2, 0)`, `7` di `(2, 2)`. Kelompok per `col` dari `-1` ke `2`: `col -1: [9]`, `col 0: [3, 15]`, `col 1: [20]`, `col 2: [7]`. Right Side View mengambil node paling kanan di tiap baris: `[3, 20, 7]`. Latihan: Pada Boundary of Binary Tree, bagaimana agar node daun di batas kiri atau kanan tidak tercatat dua kali?</p>
<h4>Batas Cakupan</h4>
<p>Fokus: proyeksi tampak samping, vertikal, dan batas luar pohon.</p>
<h4>Keterkaitan</h4>
<p>Memperluas BFS Level-Order (2.B) dan Hash Map (Buku 22 Bab 2) untuk pemetaan spasial pohon. Sumber: Aziz dkk., Elements of Programming Interviews in Python (2016) §9; McDowell, Cracking the Coding Interview Ed. 6 (2015) §4.</p>
<h4>Kesalahan umum</h4>
<p>Pada Right Side View, hanya menyusuri pointer `node.right` terus-menerus—yang gagal total ketika cabang kanan lebih pendek daripada cabang kiri.</p>
</details>
<details>
<summary><h3>D. Rekonstruksi Pohon dari Traversal (Preorder + Inorder & Postorder + Inorder)</h3></summary>
<p><strong>Catatan:</strong> Menggunakan akar dari Preorder/Postorder untuk membelah Inorder menjadi subpohon kiri dan kanan dalam O(N).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu merekonstruksi Binary Tree unik dari `(Preorder, Inorder)` atau `(Postorder, Inorder)` dalam O(N) waktu.</p>
<h4>Poin bahasan</h4>
<ul><li>Preorder selalu menempatkan akar di depan (`preorder[0]`), sedangkan Inorder menempatkan semua elemen subpohon kiri di sebelah kiri akar dan kanan di sebelah kanan akar.</li><li>Simpan indeks seluruh elemen `inorder` di Hash Map `idx_map` untuk lookup O(1) dan hindari membuat salinan slice array baru.</li><li>Untuk Postorder + Inorder, akar berada di belakang (`postorder[-1]`) dan bangun subpohon KANAN terlebih dahulu saat memundurkan indeks postorder!</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Tree Reconstruction memulihkan topologi unik sebuah pohon ber-nilai unik dari pasangan dua urutan traversal komplementer.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Jika `mid = idx_map[root_val]` pada rentang inorder `[in_l, in_r]`, ukuran subpohon kiri = `mid - in_l`; kompleksitas O(N) waktu & ruang.</p>
<h4>Contoh &amp; latihan</h4>
<p>Preorder `[3, 9, 20, 15, 7]`, Inorder `[9, 3, 15, 20, 7]`. `idx_map = {9:0, 3:1, 15:2, 20:3, 7:4}`. Akar pertama `3` berada di `mid = 1` pada Inorder: kiri `[0..0]` (`[9]`), kanan `[2..4]` (`[15, 20, 7]`). Rekursi kiri membangun `9`; rekursi kanan mengambil `20` (di `mid = 3`), kiri `15`, kanan `7`. Latihan: Mengapa pasangan `(Preorder, Postorder)` saja TIDAK cukup untuk merekonstruksi Binary Tree secara unik?</p>
<h4>Batas Cakupan</h4>
<p>Fokus: rekonstruksi pohon dengan nilai simpul unik; jika ada duplikat atau struktur umum pakai sentinel null (2.E).</p>
<h4>Keterkaitan</h4>
<p>Menerapkan Hash Map O(1) (Bab 1.E) pada struktur rekursi sebelum serialisasi umum di 2.E. Sumber: Aziz dkk., Elements of Programming Interviews in Python (2016) §9.12; Cormen dkk., Intro. Algorithms Ed. 4 (2022) §12.</p>
<h4>Kesalahan umum</h4>
<p>Membuat sub-array baru via slicing `inorder[:mid]` di tiap panggilan rekursif (O(N^2)) atau lupa membangun anak kanan dulu pada Postorder + Inorder.</p>
</details>
<details>
<summary><h3>E. Serialisasi dan Deserialisasi Binary Tree (Preorder + Sentinel Null)</h3></summary>
<p><strong>Catatan:</strong> Mengubah pohon biner ber-nilai sembarang (termasuk duplikat dan negatif) menjadi string dan memulihkannya kembali dalam O(N).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu mengimplementasikan `serialize` dan `deserialize` Binary Tree menggunakan Pre-order dengan penanda `'#'` untuk `None`.</p>
<h4>Poin bahasan</h4>
<ul><li>Berbeda dengan rekonstruksi 2.D, menyertakan penanda eksplisit `'#'` (atau `'null'`) untuk setiap anak `None` membuat SATU traversal Pre-order atau Level-Order sudah cukup!</li><li>Serialisasi Pre-order: tulis `str(node.val)`, lalu rekursi kiri dan kanan; bila `None`, tulis `'#'`.</li><li>Deserialisasi: gunakan iterator/indeks global atas token hasil `split(',')`; jika token `'#'` kembalikan `None`, else buat `TreeNode(int(tok))` lalu bangun `left` dan `right` berurutan.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Tree Serialization mengkodekan struktur pointer pohon ke format linear (string) agar dapat disimpan atau dikirim lewat jaringan dan direkonstruksi persis.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Kompleksitas `serialize` dan `deserialize`: O(N) waktu dan O(N) ruang (pohon N node memuat tepat N + 1 penanda null).</p>
<h4>Contoh &amp; latihan</h4>
<p>Pohon `[1, 2, 3, null, null, 4, 5]`. Pre-order dengan `'#'`: `'1,2,#,#,3,4,#,#,5,#,#'`. Saat deserialisasi, iterator membaca `'1'` → buat node 1; baca `'2'` → anak kiri 2; baca `'#'`, `'#'` → kiri & kanan node 2 adalah `None`; baca `'3'` → anak kanan node 1 adalah 3; baca `'4','#','#'` → kiri 3; baca `'5','#','#'` → kanan 3. Pulih persis 100%! Latihan: Mengapa In-order dengan sentinel `'#'` tidak cocok untuk deserialisasi satu-jalur?</p>
<h4>Batas Cakupan</h4>
<p>Fokus: serialisasi/deserialisasi Binary Tree; serialisasi BST tanpa sentinel `'#'` cukup memakai Pre-order + batas `(min, max)`.</p>
<h4>Keterkaitan</h4>
<p>Menutup Bab 2 dengan memadukan StringBuilder (Buku 22 Bab 1.E) dan Pre-order DFS (2.A). Sumber: McDowell, Cracking the Coding Interview Ed. 6 (2015) §4; Aziz dkk., Elements of Programming Interviews in Python (2016) §9.</p>
<h4>Kesalahan umum</h4>
<p>Memakai pemisah tanpa batas (atau lupa pemisah koma) sehingga angka multi-digit dan negatif seperti `-12` tidak bisa di-parse saat deserialisasi.</p>
</details>
</details>
<details>
<summary><h2>Bab 3: Properti, Kedalaman, & Pola Jalur pada Binary Tree</h2></summary>
<p><strong>Catatan:</strong> Menguasai pola Bottom-Up (Diameter, Max Path Sum, Balanced) dan Top-Down (Path Sum, Invert, Flatten) pada Binary Tree.</p>
<details>
<summary><h3>A. Maximum Depth, Minimum Depth (BFS vs DFS Pitfall), & Balanced Binary Tree O(N)</h3></summary>
<p><strong>Catatan:</strong> Menghindari jebakan node ber-anak tunggal pada Minimum Depth dan menghindari O(N^2) pada pengecekan keseimbangan tinggi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menghitung Min/Max Depth dengan benar dan mengecek Balanced Binary Tree dalam satu lintasan Bottom-Up O(N).</p>
<h4>Poin bahasan</h4>
<ul><li>Minimum Depth bukan sekadar `1 + min(left, right)`! Jika satu anak `None` (misal pohon miring `1→2`), node 1 bukan daun sehingga `min(0, 1)` akan keliru mengembalikan 1 alih-alih 2.</li><li>Perbaikan Min Depth: pakai BFS (langsung kembalikan kedalaman saat daun pertama `not node.left and not node.right` ditemukan!), atau DFS jika satu anak `None` ambil sisi yang tidak `None`.</li><li>Balanced Binary Tree O(N): fungsi Bottom-Up mengembalikan tinggi pohon jika seimbang, atau sentinel `-1` segera begitu ditemukan `|h_left - h_right| &gt; 1`.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Height-Balanced Binary Tree adalah pohon di mana untuk setiap simpul, selisih tinggi subpohon kiri dan kanan maksimal 1.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Bottom-Up Balanced Check: O(N) waktu, O(H) ruang (jauh lebih cepat dari Top-Down naif O(N^2)).</p>
<h4>Contoh &amp; latihan</h4>
<p>Uji `minDepth` pada pohon `[2, null, 3, null, 4]` (akar 2 hanya punya anak kanan 3, lalu kanan 4). Daun sejati hanyalah node `4` di kedalaman 3! Jika memakai `1 + min(minDepth(left), minDepth(right))`, `minDepth(left)=0` menghasilkan `1 + min(0, 2) = 1` (SALAH!). BFS langsung melewati 2 (level 1, bukan daun), 3 (level 2, bukan daun), dan berhenti di 4 (level 3, daun!). Latihan: Mengapa BFS lebih cepat daripada DFS untuk `minDepth` pada pohon yang sangat tidak seimbang?</p>
<h4>Batas Cakupan</h4>
<p>Fokus: kedalaman dan keseimbangan statis; rotasi penyeimbangan AVL/Red-Black Tree dibahas di Buku 03.</p>
<h4>Keterkaitan</h4>
<p>Menerapkan dikotomi Top-Down vs Bottom-Up (Bab 1.C) secara konkret. Sumber: Aziz dkk., Elements of Programming Interviews in Python (2016) §9.1; McDowell, Cracking the Coding Interview Ed. 6 (2015) §4.</p>
<h4>Kesalahan umum</h4>
<p>Lupa meneruskan sentinel `-1` ke atas pada Balanced Check sehingga subpohon yang sudah tidak seimbang tetap dianggap valid oleh leluhurnya.</p>
</details>
<details>
<summary><h3>B. Same Tree, Symmetric Tree, & Subtree of Another Tree</h3></summary>
<p><strong>Catatan:</strong> Membandingkan kesamaan struktural dua pohon, pencerminan simetris, dan pencocokan subpohon.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menulis fungsi pencocokan struktural rekursif dua pointer pohon serta optimasi O(N + M) untuk Subtree Check.</p>
<h4>Poin bahasan</h4>
<ul><li>Same Tree `isSame(p, q)`: jika keduanya `None` → True; jika hanya satu `None` atau `p.val != q.val` → False; lalu cek `isSame(p.left, q.left) and isSame(p.right, q.right)`.</li><li>Symmetric Tree: panggil `isMirror(root.left, root.right)` yang membandingkan silang `left.left` vs `right.right` dan `left.right` vs `right.left`.</li><li>Subtree of Another Tree: cara dasar memanggil `isSame(s, t)` di tiap simpul s butuh O(|S| · |T|); cara optimal O(|S| + |T|) men-serialisasi Preorder + sentinel `'#'` (Bab 2.E) lalu mencocokkan via KMP (Buku 22 Bab 8.B)!</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Kesamaan Struktural menguji isomorfisme berlabel antara dua pohon berakar mulai dari simpul akar masing-masing.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Same/Symmetric Tree: O(N) waktu, O(H) ruang; Subtree via Serialisasi + KMP: O(|S| + |T|) waktu.</p>
<h4>Contoh &amp; latihan</h4>
<p>Uji `isMirror` pada `[1, 2, 2, 3, 4, 4, 3]`: bandingkan anak kiri `2` dan kanan `2` (nilai sama). Lalu uji silang: `(3 vs 3)` → True, `(4 vs 4)` → True! Jika pohon adalah `[1, 2, 2, null, 3, null, 3]`, uji silang `(null vs 3)` langsung mengembalikan False. Latihan: Pada serialisasi Subtree Check, mengapa nilai node wajib diawali pemisah seperti `',12'` bukan `'12'`?</p>
<h4>Batas Cakupan</h4>
<p>Fokus: perbandingan topologi pohon; pencocokan pohon umum tanpa urutan anak di luar cakupan.</p>
<h4>Keterkaitan</h4>
<p>Menghubungkan serialisasi Bab 2.E dan KMP Buku 22 Bab 8.B ke masalah kesamaan pohon. Sumber: Aziz dkk., Elements of Programming Interviews in Python (2016) §9.2; McDowell, Cracking the Coding Interview Ed. 6 (2015) §4.</p>
<h4>Kesalahan umum</h4>
<p>Pada Subtree Check serialisasi, menulis `'2'` dan `'12'` tanpa karakter pembatas awal sehingga `'2,#'` keliru cocok sebagai akhiran dari `'12,#'`.</p>
</details>
<details>
<summary><h3>C. Diameter of Binary Tree & Binary Tree Maximum Path Sum (Global Max vs Return Value)</h3></summary>
<p><strong>Catatan:</strong> Memisahkan dua besaran berbeda dalam rekursi Bottom-Up: nilai terbaik yang melewati akar saat ini (untuk global) vs cabang tunggal terbaik (untuk induk).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menyelesaikan Diameter of Binary Tree dan Binary Tree Maximum Path Sum dalam O(N) tanpa mencampuradukkan nilai return dengan kandidat global.</p>
<h4>Poin bahasan</h4>
<ul><li>Jalur pada Diameter maupun Max Path Sum boleh berbelok di suatu simpul `u` (menggabungkan cabang kiri + `u` + cabang kanan), sehingga `u` bertindak sebagai puncak belokan (LCA jalur).</li><li>Di tiap simpul `u`: perbarui kandidat global `ans = max(ans, left + right + u.val)` (untuk Path Sum, gunakan `max(0, dfs(child))` agar cabang negatif dibuang!).</li><li>Namun nilai yang dikembalikan ke induk (`return`) hanya boleh memilih SATU cabang terbaik (`u.val + max(left, right)`), karena jalur yang lanjut ke induk tidak boleh bercabang dua!</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Split-Return Bottom-Up adalah pola rekursi pohon yang memperbarui jawaban global dengan kombinasi dua cabang, tetapi hanya mengembalikan satu jalur lurus ke induk.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Max Path Sum: `l = max(0, dfs(u.left))`, `r = max(0, dfs(u.right))`; `global_max = max(global_max, u.val + l + r)`; `return u.val + max(l, r)`.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pohon `[-10, 9, 20, null, null, 15, 7]`. Di daun `15` dan `7`: return `15` dan `7`. Di `20`: `l=15, r=7` → `global_max = max(..., 20 + 15 + 7) = 42`! Namun `20` hanya mengembalikan `20 + max(15, 7) = 35` ke `-10`. Di `-10`: `l=9, r=35` → `-10 + 9 + 35 = 34 &lt; 42`. Jawaban akhir = 42! Latihan: Mengapa `global_max` wajib diinisialisasi dengan `-infinity` (bukan `0`) jika semua simpul pohon bernilai negatif?</p>
<h4>Batas Cakupan</h4>
<p>Fokus: Diameter dan Max Path Sum pada Binary Tree; Diameter pohon umum N-ary via Two-BFS dibahas di Buku 11 Bab 14.A.</p>
<h4>Keterkaitan</h4>
<p>Pola paling ikonik di wawancara Google dan Meta yang membangun di atas Bottom-Up (Bab 1.C). Sumber: Aziz dkk., Elements of Programming Interviews in Python (2016) §9; McDowell, Cracking the Coding Interview Ed. 6 (2015) §4.</p>
<h4>Kesalahan umum</h4>
<p>Mengembalikan `u.val + l + r` ke induk alih-alih `u.val + max(l, r)`, yang melanggar aturan jalur sederhana (membuat jalur berbentuk huruf Y).</p>
</details>
<details>
<summary><h3>D. Path Sum I/II & Path Sum III (DFS + Prefix Sum Hash Map)</h3></summary>
<p><strong>Catatan:</strong> Membedakan jalur akar-ke-daun (Top-Down + Backtrack) dengan jalur sembarang atas-ke-bawah dalam O(N) via Prefix Sum.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menyelesaikan Path Sum II dengan `pop()` backtracking dan Path Sum III dalam O(N) menggunakan Hash Map prefix.</p>
<h4>Poin bahasan</h4>
<ul><li>Path Sum I & II (wajib dari akar sampai daun): cek `not node.left and not node.right and rem == node.val`; pada Path Sum II salin `list(path)` saat cocok dan lakukan `path.pop()` saat kembali naik.</li><li>Path Sum III (dimulai dan berakhir di sembarang node berarah ke bawah): solusi naif memanggil DFS dari tiap node memakan O(N^2).</li><li>Solusi optimal Path Sum III O(N): gunakan Prefix Sum Hash Map `{0: 1}` sepanjang jalur aktif dari akar, tambahkan `count[curr - target]`, lalu kurangi `count[curr] -= 1` saat backtrack agar jalur cabang saudara tidak ikut terhitung!</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Path Prefix Backtracking menggabungkan akumulasi jumlah kumulatif jalur dengan pembersihan state Hash Map saat keluar dari subpohon.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Path Sum III: O(N) waktu dan O(N) ruang (mengalahkan solusi dua-lapis DFS O(N^2)).</p>
<h4>Contoh &amp; latihan</h4>
<p>Pohon `10 → 5 → 3` (dan `5 → 2 → 1`), target = `8`. Di akar `10`: `curr=10`, `count={0:1, 10:1}`. Di `5`: `curr=15`, `15-8=7` (0), `count[15]=1`. Di `3`: `curr=18`, `18-8=10` → ada 1 (`10` di map!) → `ans += 1` (jalur `5→3`). Sebelum naik dari `3`, hapus `count[18] -= 1` agar cabang `2→1` tidak melihat jumlah `18`! Latihan: Mengapa kita harus membuat salinan `path[:]` saat menyimpan hasil di Path Sum II?</p>
<h4>Batas Cakupan</h4>
<p>Fokus: jalur berarah ke bawah pada Binary Tree; jalur bebas belok naik-turun sudah dibahas di 3.C.</p>
<h4>Keterkaitan</h4>
<p>Menyambungkan secara eksplisit pola Prefix Sum + Hash Map dari Buku 22 Bab 5.B ke struktur Tree. Sumber: McDowell, Cracking the Coding Interview Ed. 6 (2015) §4; Aziz dkk., Elements of Programming Interviews in Python (2016) §9 & §12.</p>
<h4>Kesalahan umum</h4>
<p>Lupa melakukan `count[curr_sum] -= 1` saat kembali dari rekursi anak pada Path Sum III sehingga jumlah prefiks subpohon kiri bocor ke subpohon kanan.</p>
</details>
<details>
<summary><h3>E. Invert Binary Tree, Flatten Binary Tree to Linked List, & Populate Next Right Pointers</h3></summary>
<p><strong>Catatan:</strong> Mengubah topologi pointer pohon secara in-place menggunakan penelusuran rekursif maupun iteratif O(1) ruang.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu membalik pohon, meratakan pohon menjadi linked list pre-order, serta menghubungkan pointer `next` antar node selevel.</p>
<h4>Poin bahasan</h4>
<ul><li>Invert Binary Tree: tukar `node.left, node.right = node.right, node.left` lalu rekursi ke kiri dan kanan (bisa juga lewat antrean BFS).</li><li>Flatten Binary Tree to Linked List (urutan Pre-order di pointer `right`, `left = None`): cara O(1) ruang mirip Morris—jika `curr.left` ada, cari ujung paling kanan dari `curr.left`, sambungkan ke `curr.right`, pindahkan `curr.right = curr.left`, dan set `curr.left = None`!</li><li>Populating Next Right Pointers (Perfect Binary Tree): hubungkan `curr.left.next = curr.right` dan `curr.right.next = curr.next.left` (jika `curr.next` ada) sambil berjalan horizontal level demi level dalam O(1) ruang.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>In-Place Tree Rewiring menyusun ulang pointer `left`, `right`, atau `next` langsung pada node yang ada tanpa mengalokasikan node baru.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Flatten & Next Right Pointers versi iteratif: O(N) waktu dan O(1) ruang tambahan.</p>
<h4>Contoh &amp; latihan</h4>
<p>Flatten pohon `[1, 2, 5, 3, 4, null, 6]`: pada `curr = 1`, `1.left` (`2`) punya ujung paling kanan `4`. Sambungkan `4.right = 5` (`1.right`), geser `1.right = 2`, set `1.left = None`. Pindah ke `curr = 2`: `2.left` (`3`) punya ujung kanan `3`, sambungkan `3.right = 4`, geser `2.right = 3`, `2.left = None`. Hasil rantai kanan: `1→2→3→4→5→6`! Latihan: Mengapa alternatif rekursif terbalik (`right → left → root` dengan pointer `prev`) juga menghasilkan urutan Pre-order?</p>
<h4>Batas Cakupan</h4>
<p>Fokus: modifikasi pointer langsung pada Binary Tree; Linked List standar dibahas di Bab 6.</p>
<h4>Keterkaitan</h4>
<p>Menutup Bab 3 dengan teknik manipulasi pointer in-place sebelum kueri LCA di Bab 4. Sumber: Aziz dkk., Elements of Programming Interviews in Python (2016) §9; McDowell, Cracking the Coding Interview Ed. 6 (2015) §4.</p>
<h4>Kesalahan umum</h4>
<p>Pada Flatten iteratif, lupa men-set `curr.left = None` sehingga masih ada cabang kiri tertinggal pada struktur hasil.</p>
</details>
</details>
<details>
<summary><h2>Bab 4: Lowest Common Ancestor (LCA) & Kueri Pohon Wawancara</h2></summary>
<p><strong>Catatan:</strong> Menguasai variasi LCA pada Binary Tree umum, LCA dengan parent pointer, kueri jarak K, dan penghitungan node Complete Tree.</p>
<details>
<summary><h3>A. LCA pada Binary Tree Umum (Bottom-Up Return Node) dalam O(N)</h3></summary>
<p><strong>Catatan:</strong> Menemukan leluhur persekutuan terdekat dari p dan q dalam satu sapuan Bottom-Up tanpa menyimpan daftar jalur.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menulis dan membuktikan kebenaran algoritma LCA Bottom-Up O(N) waktu dan O(H) ruang.</p>
<h4>Poin bahasan</h4>
<ul><li>Base case: jika `root is None` atau `root == p` atau `root == q`, langsung kembalikan `root`.</li><li>Rekursi `left = lca(root.left, p, q)` dan `right = lca(root.right, p, q)`.</li><li>Jika `left` dan `right` keduanya tidak `None`, maka `p` dan `q` berada di sisi berlawanan sehingga `root` adalah LCA-nya! Jika hanya satu yang tidak `None`, kembalikan sisi tersebut.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Lowest Common Ancestor (LCA) dari simpul p dan q adalah simpul terdalam di pohon yang memiliki p dan q sebagai keturunan (suatu simpul boleh menjadi keturunan dirinya sendiri).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Kompleksitas LCA Bottom-Up: O(N) waktu dan O(H) ruang (lebih hemat daripada menyimpan dua array jalur dari akar).</p>
<h4>Contoh &amp; latihan</h4>
<p>Pohon `[3, 5, 1, 6, 2]`, cari LCA(5, 1): di `3`, kiri memanggil `lca(5)` yang langsung bertemu `root == 5` → kembalikan `5`; kanan memanggil `lca(1)` → kembalikan `1`. Karena `left=5` dan `right=1` keduanya tak kosong, `3` mengembalikan `3`! Bagaimana dengan LCA(5, 2) (2 berada di bawah 5)? `lca(5)` langsung mengembalikan `5`, dan `lca(1)` mengembalikan `None` → `3` mengembalikan `5`! Latihan: Kapan fungsi ini gagal jika `p` atau `q` ternyata TIDAK ada di dalam pohon?</p>
<h4>Batas Cakupan</h4>
<p>Fokus: LCA Binary Tree umum (p dan q dijamin ada); kasus p/q mungkin tidak ada memerlukan pelacakan dua boolean `found_p, found_q`.</p>
<h4>Keterkaitan</h4>
<p>Penerapan paling elegan dari rekursi Bottom-Up (Bab 1.C) dan menjadi dasar kueri jarak di 4.C. Sumber: Aziz dkk., Elements of Programming Interviews in Python (2016) §9; McDowell, Cracking the Coding Interview Ed. 6 (2015) §4.</p>
<h4>Kesalahan umum</h4>
<p>Memakai solusi ini ketika `p` atau `q` belum tentu ada di pohon, sehingga jika `p` ada dan `q` absen, algoritma keliru mengembalikan `p` sebagai LCA.</p>
</details>
<details>
<summary><h3>B. LCA dengan Parent Pointer (Two Pointers Intersection seperti Linked List)</h3></summary>
<p><strong>Catatan:</strong> Memanfaatkan pointer `parent` untuk mencari LCA tanpa akses ke `root` dan hanya memakai ruang O(1).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menyelesaikan LCA dengan Parent Pointer dalam O(H) waktu dan O(1) ruang menggunakan trik penyamaan panjang jalur.</p>
<h4>Poin bahasan</h4>
<ul><li>Jika node memiliki pointer `parent`, jalur dari `p` ke akar dan `q` ke akar membentuk dua Linked List yang berpotongan tepat di LCA!</li><li>Trik elegan O(1) ruang: jalankan dua pointer `a = p` dan `b = q`; saat `a` mencapai `None` (lewat akar), lompatkan ke `q`, dan saat `b` mencapai `None`, lompatkan ke `p`.</li><li>Keduanya menempuh jarak total sama persis (`dist(p, LCA) + dist(LCA, root) + dist(q, LCA)`) sehingga pasti bertemu tepat di LCA!</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Parent-Pointer LCA mereduksi masalah leluhur pohon menjadi Intersection of Two Linked Lists dengan menyamakan total panjang lintasan kedua pointer.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Kompleksitas: O(H) waktu (maksimal 2H langkah) dan O(1) ruang tambahan (tanpa Hash Set atau perhitungan kedalaman).</p>
<h4>Contoh &amp; latihan</h4>
<p>Misalkan `p` berjarak 3 dari akar dan `q` berjarak 1 dari akar dengan LCA di akar itu sendiri (`root`). Jalur: `p→x→y→root` (panjang 4 node) dan `q→root` (panjang 2 node). `a` berjalan `p→x→y→root→None→q→root` (6 langkah); `b` berjalan `q→root→None→p→x→y→root` (6 langkah). Keduanya berjumpa persis di `root`! Latihan: Mengapa trik ini lebih disukai daripada menyimpan seluruh leluhur `p` ke dalam Hash Set?</p>
<h4>Batas Cakupan</h4>
<p>Fokus: LCA dengan parent pointer; teknik Intersection of Two Linked Lists diulas kembali pada Bab 6.B.</p>
<h4>Keterkaitan</h4>
<p>Menghubungkan LCA (4.A) dengan pola Two Pointers Linked List (Bab 6.B). Sumber: Aziz dkk., Elements of Programming Interviews in Python (2016) §9.4; McDowell, Cracking the Coding Interview Ed. 6 (2015) §4.</p>
<h4>Kesalahan umum</h4>
<p>Menggunakan Hash Set leluhur (O(H) ruang) padahal soal follow-up secara eksplisit meminta ruang konstan O(1).</p>
</details>
<details>
<summary><h3>C. Jarak Antar Dua Simpul & All Nodes Distance K in Binary Tree (Parent Map + BFS)</h3></summary>
<p><strong>Catatan:</strong> Mengubah pohon berarah ke bawah menjadi graf tak-berarah sementara dengan menyimpan `parent[node]` agar BFS bisa menyebar ke atas maupun ke bawah.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menghitung jarak dua simpul via LCA dan menemukan seluruh simpul berjarak tepat K dari target dalam O(N).</p>
<h4>Poin bahasan</h4>
<ul><li>Jarak antara `p` dan `q` pada pohon: temukan `l = lca(root, p, q)`, lalu hitung `depth(p) + depth(q) - 2 * depth(l)` (atau `dist(l, p) + dist(l, q)`).</li><li>All Nodes Distance K: karena `TreeNode` tidak punya pointer `parent`, lakukan 1 kali DFS untuk mengisi Hash Map `parent[child] = root`.</li><li>Setelah itu, jalankan BFS dari `target` dengan 3 tetangga (`left`, `right`, `parent`) dan `visited` set hingga kedalaman tepat `K` dalam O(N).</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Tree-to-Undirected-Graph Lifting menambahkan peta induk sementara agar algoritma BFS dapat melintasi sisi pohon secara dua arah.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Kompleksitas All Nodes Distance K: O(N) waktu dan O(N) ruang (peta `parent` + `visited` + antrean BFS).</p>
<h4>Contoh &amp; latihan</h4>
<p>Pohon `[3, 5, 1, 6, 2, 0, 8]`, `target = 5`, `K = 2`. Peta `parent`: `5→3, 1→3, 6→5, 2→5, 0→1, 8→1`. BFS dari `5` (dist=0): tetangga `[6, 2, 3]` masuk antrean (dist=1), `visited={5, 6, 2, 3}`. Di dist=1: `6` dan `2` tak punya anak; `3` mendorong tetangga tak-terkunjungi `1` (dist=2). Jika `2` punya anak `7, 4`, mereka juga masuk dist=2! Saat `dist == 2`, seluruh isi antrean adalah jawaban! Latihan: Mengapa wajib memakai `visited` set saat BFS di langkah kedua padahal input aslinya adalah Tree?</p>
<h4>Batas Cakupan</h4>
<p>Fokus: kueri jarak K tunggal pada Binary Tree; untuk banyak kueri jarak di pohon jutaan simpul gunakan Binary Lifting (Buku 11 Bab 14.C).</p>
<h4>Keterkaitan</h4>
<p>Menyambung LCA (4.A) dengan BFS Graf (Bab 7) menggunakan Hash Map (Buku 22 Bab 2). Sumber: McDowell, Cracking the Coding Interview Ed. 6 (2015) §4; Aziz dkk., Elements of Programming Interviews in Python (2016) §9.</p>
<h4>Kesalahan umum</h4>
<p>Lupa memakai `visited` set saat menjalankan BFS 3-arah (`left, right, parent`) sehingga pencarian memantul bolak-balik antara anak dan induk tanpa henti.</p>
</details>
<details>
<summary><h3>D. Count Complete Tree Nodes dalam O((log N)^2)</h3></summary>
<p><strong>Catatan:</strong> Memanfaatkan sifat Complete Binary Tree untuk memangkas penghitungan subpohon sempurna menggunakan rumus 2^h - 1.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menghitung jumlah simpul Complete Binary Tree dalam O((log N)^2) — lebih cepat dari O(N) traversal penuh.</p>
<h4>Poin bahasan</h4>
<ul><li>Pada Complete Binary Tree, setiap tingkat penuh kecuali mungkin tingkat terakhir yang terisi rapat dari kiri.</li><li>Di simpul `root`, hitung tinggi paling kiri `h_left` (selalu ke `left`) dan tinggi paling kanan `h_right` (selalu ke `right`) masing-masing dalam O(log N).</li><li>Jika `h_left == h_right`, pohon adalah Perfect Binary Tree → langsung kembalikan `(1 &lt;&lt; h_left) - 1` dalam O(1)! Jika beda, rekursi `1 + count(left) + count(right)` (minimal satu sisi pasti Perfect!).</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Perfect Subtree Short-Circuiting menghindari penelusuran seluruh node di subpohon penuh dengan menghitung jumlah nodenya lewat rumus eksponensial 2^h - 1.</p>
<h4>Rumus &amp; prosedur</h4>
<p>T(N) = T(N/2) + O(log N) = O((log N)^2) waktu dan O(log N) ruang.</p>
<h4>Contoh &amp; latihan</h4>
<p>Complete Tree `[1, 2, 3, 4, 5, 6]` (6 node). Di akar `1`: `h_left = 3` (1→2→4), `h_right = 2` (1→3→None). Karena `3 ≠ 2`, rekursi: `1 + count(2) + count(3)`. Di `2`: `h_left=2, h_right=2` → Perfect! Langsung return `2^2 - 1 = 3` tanpa mengunjungi `4` dan `5` sebagai rekursi penuh! Di `3`: `h_left=2, h_right=1` → `1 + count(6) + 0 = 2`. Total = `1 + 3 + 2 = 6`! Latihan: Mengapa pada Complete Binary Tree minimal salah satu dari `left` atau `right` selalu merupakan Perfect Binary Tree?</p>
<h4>Batas Cakupan</h4>
<p>Fokus: Complete Binary Tree khusus; pada Binary Tree sembarang jumlah node wajib O(N).</p>
<h4>Keterkaitan</h4>
<p>Menggabungkan properti tinggi pohon (Bab 3.A) dengan ide Binary Search logaritmik. Sumber: Cormen dkk., Intro. Algorithms Ed. 4 (2022) §B.5; Aziz dkk., Elements of Programming Interviews in Python (2016) §9.</p>
<h4>Kesalahan umum</h4>
<p>Memakai `h_left == h_right` pada Binary Tree biasa (non-complete) padahal pohon biasa bisa saja punya tepi kiri dan kanan sama panjang tetapi bolong di tengah.</p>
</details>
<details>
<summary><h3>E. Kapan Memakai Euler Tour / Binary Lifting (Buku 11) vs DFS Sederhana di Wawancara</h3></summary>
<p><strong>Catatan:</strong> Membedakan kebutuhan soal wawancara tunggal (1 kueri) vs kompetisi pemrograman (10^5 kueri) agar tidak over-engineering.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu memilih pendekatan paling ringkas dan tepat waktu di sesi wawancara 45 menit untuk masalah kueri pohon.</p>
<h4>Poin bahasan</h4>
<ul><li>Jika soal wawancara hanya bertanya 1 kali LCA(p, q) atau 1 kali `distance(p, q)` → gunakan DFS Bottom-Up O(N) (Bab 4.A), selesai dalam 8 baris!</li><li>Jika pewawancara memberi follow-up 'Bagaimana jika fungsi `lca(p, q)` dipanggil Q = 10^5 kali pada pohon statis?' → baru perkenalkan **Binary Lifting** `up[u][k]` (O(N log N) setup, O(log N) per kueri, Buku 11 Bab 14.C).</li><li>Jika ada kueri jumlah subtree berulang dengan update nilai node → perkenalkan **Euler Tour Flattening** + Fenwick/Segment Tree (Buku 11 Bab 14.B).</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Right-Sizing Tree Algorithms menyesuaikan kompleksitas struktur pra-komputasi dengan jumlah kueri Q dalam spesifikasi soal.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Q = 1 ⇒ DFS O(N); Q ≥ 10^4 ⇒ Binary Lifting O((N + Q) log N) atau Euler Tour + RMQ O(N log N + Q).</p>
<h4>Contoh &amp; latihan</h4>
<p>Dalam sesi 45 menit, menulis tabel Binary Lifting 2D untuk menjawab satu kueri LCA hanya membuang 20 menit dan rawan bug indeks. Cukup tulis DFS 8 baris (4.A), lalu saat pewawancara bertanya skenario skala Q = 10^6 kueri, jelaskan Binary Lifting atau Euler Tour + Sparse Table secara konseptual! Latihan: Sebutkan satu soal wawancara yang lebih mudah dijawab dengan Parent Map daripada Binary Lifting.</p>
<h4>Batas Cakupan</h4>
<p>Fokus: heuristik pemilihan metode kueri pohon di wawancara.</p>
<h4>Keterkaitan</h4>
<p>Menutup Bab 4 dengan jembatan pemilihan antara solusi wawancara (Buku 23) dan algoritma kompetitif (Buku 11 Bab 14). Sumber: McDowell, Cracking the Coding Interview Ed. 6 (2015) §4; Laaksonen, Competitive Programmer's Handbook (2018) §18.2.</p>
<h4>Kesalahan umum</h4>
<p>Langsung mengimplementasikan Binary Lifting atau HLD yang rumit padahal soal hanya memanggil fungsi satu kali.</p>
</details>
</details>
<details>
<summary><h2>Bab 5: Binary Search Tree (BST) di Wawancara Teknis</h2></summary>
<p><strong>Catatan:</strong> Memanfaatkan invarian keterurutan In-order pada BST untuk validasi rentang, pencarian ke-K, LCA cepat, penghapusan, dan pemulihan.</p>
<details>
<summary><h3>A. Validate BST: Jebakan Bandingkan Anak Langsung vs Rentang (min_val, max_val)</h3></summary>
<p><strong>Catatan:</strong> Membuktikan mengapa mengecek `left.val &lt; root.val &lt; right.val` saja gagal dan memperbaikinya lewat batas interval Top-Down atau In-order.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu mengimplementasikan Validate Binary Search Tree dalam O(N) menggunakan batas `(low, high)` atau pelacakan `prev` In-order.</p>
<h4>Poin bahasan</h4>
<ul><li>Invarian BST sejati bersifat global: SELURUH simpul di subpohon kiri harus `&lt; root.val`, dan SELURUH simpul di subpohon kanan harus `&gt; root.val`.</li><li>Jebakan klasik: pohon `[5, 4, 6, null, null, 3, 7]` lolos cek lokal karena `3 &lt; 6 &lt; 7`, padahal `3` berada di subpohon kanan `5` (`3 &lt; 5` melanggar BST!).</li><li>Solusi 1 (Top-Down): teruskan batas ketat `(low, high)` ke rekursi kiri `(low, node.val)` dan kanan `(node.val, high)`. Solusi 2: In-order traversal dan pastikan `prev &lt; curr.val` selalu naik ketat.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Invarian Rentang BST menyatakan bahwa setiap simpul pada subpohon harus bernilai di dalam interval terbuka `(low, high)` yang diwariskan dari leluhurnya.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Cek batas Top-Down: `low &lt; node.val &lt; high`; kompleksitas O(N) waktu, O(H) ruang (gunakan `-∞` dan `+∞` 64-bit agar aman terhadap `INT_MIN`/`INT_MAX`).</p>
<h4>Contoh &amp; latihan</h4>
<p>Uji `[5, 4, 6, null, null, 3, 7]` dengan batas `(low, high)`: di akar `5` rentang `(-∞, +∞)` valid. Kanan ke `6` mewarisi `(5, +∞)` (valid). Kiri dari `6` menuju `3` mewarisi `(5, 6)`. Di node `3`, uji `5 &lt; 3 &lt; 6` → **GAGAL!** langsung kembalikan False. Latihan: Mengapa memakai `INT_MIN` dan `INT_MAX` 32-bit sebagai batas awal bisa salah jika pohon berisi tepat satu node bernilai `2147483647`?</p>
<h4>Batas Cakupan</h4>
<p>Fokus: validasi BST standar (nilai unik ketat); konvensi duplikat (≤ atau &gt;) perlu diklarifikasi ke pewawancara.</p>
<h4>Keterkaitan</h4>
<p>Penerapan Top-Down (Bab 1.C) dan sifat In-order (Bab 2.A) pada BST. Sumber: Aziz dkk., Elements of Programming Interviews in Python (2016) §14.1; McDowell, Cracking the Coding Interview Ed. 6 (2015) §4.</p>
<h4>Kesalahan umum</h4>
<p>Hanya membandingkan `node.val` dengan `node.left.val` dan `node.right.val` secara lokal tanpa mewariskan batas dari leluhur.</p>
</details>
<details>
<summary><h3>B. Kth Smallest Element & Inorder Successor/Predecessor pada BST</h3></summary>
<p><strong>Catatan:</strong> Memanfaatkan In-order traversal terurut menaik dan pemangkasan berhenti dini (early stopping) saat elemen ke-K ditemukan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menemukan Kth Smallest Element dalam O(H + K) dan Inorder Successor dalam O(H) waktu serta O(1) ruang.</p>
<h4>Poin bahasan</h4>
<ul><li>In-order pada BST mengunjungi simpul dari terkecil ke terbesar; cukup lakukan In-order iteratif (Bab 1.D) dan hentikan begitu hitungan mencapai `K` → waktu O(H + K), tidak perlu memindai seluruh N node!</li><li>Follow-up 'Jika BST sering dimodifikasi dan kueri Kth dipanggil terus-menerus': simpan `subtree_size` di tiap node (Order Statistic Tree, O(H) per kueri).</li><li>Inorder Successor dari `p` dalam O(H) waktu & O(1) ruang: mulai dari `root`, tiap kali `curr.val &gt; p.val`, simpan `ans = curr` dan geser ke kiri (`curr = curr.left`); jika `curr.val ≤ p.val`, geser ke kanan (`curr = curr.right`).</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Inorder Successor simpul `p` di BST adalah simpul dengan nilai terkecil yang lebih besar daripada `p.val`.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Kth Smallest (iteratif): O(H + K) waktu, O(H) ruang; Inorder Successor: O(H) waktu, O(1) ruang.</p>
<h4>Contoh &amp; latihan</h4>
<p>Cari Inorder Successor dari `p = 4` pada BST `[5, 3, 6, 2, 4, null, null, 1]`. Mulai `curr = 5`: `5 &gt; 4` → catat `ans = 5`, geser kiri `curr = 3`. `3 ≤ 4` → geser kanan `curr = 4`. `4 ≤ 4` → geser kanan `curr = None`. Loop selesai → kembalikan `ans = 5`! Uji `p = 2`: `5 &gt; 2` (ans=5) → `3 &gt; 2` (ans=3) → `2 ≤ 2` → `None` → `ans = 3`! Latihan: Mengapa pada Inorder Successor kita tidak perlu mengakses pointer `parent` jika kita punya akses ke `root`?</p>
<h4>Batas Cakupan</h4>
<p>Fokus: kueri urutan pada BST; Order Statistic Tree penuh dibahas di Buku 03.</p>
<h4>Keterkaitan</h4>
<p>Mengaplikasikan In-order iteratif (Bab 1.D) dan pencarian biner pada pohon. Sumber: Aziz dkk., Elements of Programming Interviews in Python (2016) §14.2–§14.3; McDowell, Cracking the Coding Interview Ed. 6 (2015) §4.</p>
<h4>Kesalahan umum</h4>
<p>Mengumpulkan seluruh N elemen ke dalam array baru via In-order penuh (`O(N)` waktu & ruang) lalu mengambil `arr[k - 1]`, padahal In-order iteratif berhenti dini dalam O(H + K).</p>
</details>
<details>
<summary><h3>C. LCA pada BST O(H), Insert, & Delete Node BST (3 Kasus Penghapusan)</h3></summary>
<p><strong>Catatan:</strong> Memanfaatkan arah nilai BST untuk menemukan LCA tanpa menjelajah dua sisi, serta menangani penghapusan node beranak dua.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menghitung LCA pada BST dalam O(H) waktu / O(1) ruang serta mengimplementasikan Insert dan Delete Node BST dengan benar.</p>
<h4>Poin bahasan</h4>
<ul><li>LCA pada BST: jika `p.val &lt; curr.val` dan `q.val &lt; curr.val`, LCA pasti di kiri; jika keduanya `&gt; curr.val`, pasti di kanan; selain itu (berpisah sisi atau salah satunya == `curr`), `curr` adalah LCA!</li><li>Insert BST: telusuri hingga bertemu `None` dan pasang node baru sebagai daun.</li><li>Delete BST (3 kasus): (1) daun → hapus langsung; (2) 1 anak → ganti dengan anak tunggalnya; (3) 2 anak → ganti nilainya dengan Inorder Successor (nilai terkecil di subpohon kanan), lalu hapus node successor tersebut secara rekursif.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Split Point BST adalah simpul pertama dari akar di mana nilai `p` dan `q` bercabang ke arah yang berbeda (atau menyamai simpul tersebut).</p>
<h4>Rumus &amp; prosedur</h4>
<p>LCA BST (iteratif): O(H) waktu, O(1) ruang (jauh lebih cepat dari LCA Binary Tree umum O(N) di Bab 4.A).</p>
<h4>Contoh &amp; latihan</h4>
<p>Delete node `3` pada BST `[5, 3, 6, 2, 4, null, 7]`. Node `3` punya dua anak (`2` dan `4`). Cari nilai terkecil di subpohon kanan `3` (`4`, yaitu paling kiri dari `3.right`). Salin `3.val = 4`, lalu panggil `deleteNode(3.right, 4)` yang menghapus daun `4`. Hasil BST: `[5, 4, 6, 2, null, null, 7]` tetap valid! Latihan: Mengapa algoritma Delete BST di atas juga sah jika mengganti `3` dengan nilai terbesar di subpohon kirinya (Inorder Predecessor)?</p>
<h4>Batas Cakupan</h4>
<p>Fokus: operasi dasar dan LCA pada BST biasa; penyeimbangan otomatis AVL/RB-Tree di luar cakupan wawancara coding.</p>
<h4>Keterkaitan</h4>
<p>Membandingkan efisiensi LCA BST O(H) terhadap LCA umum (Bab 4.A). Sumber: Cormen dkk., Intro. Algorithms Ed. 4 (2022) §12.2–§12.3; Aziz dkk., Elements of Programming Interviews in Python (2016) §14.4.</p>
<h4>Kesalahan umum</h4>
<p>Pada Delete BST kasus 2 anak, lupa memanggil rekursi penghapusan node successor setelah menyalin nilainya sehingga terjadi duplikat nilai di BST.</p>
</details>
<details>
<summary><h3>D. Convert Sorted Array/List to Height-Balanced BST & Balance a BST</h3></summary>
<p><strong>Catatan:</strong> Memilih elemen tengah sebagai akar secara rekursif untuk membangun BST seimbang ber-tinggi O(log N).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu mengubah array terurut atau BST miring menjadi Height-Balanced BST dalam O(N) waktu.</p>
<h4>Poin bahasan</h4>
<ul><li>Sorted Array to BST: pilih `mid = (l + r) // 2` sebagai akar, bangun anak kiri dari `[l .. mid - 1]` dan anak kanan dari `[mid + 1 .. r]` dalam O(N).</li><li>Balance a BST (misal BST miring 1→2→3→4): lakukan 1 kali In-order traversal untuk mendapat array terurut dalam O(N), lalu bangun ulang dengan Sorted Array to BST dalam O(N)!</li><li>Pendekatan In-order + Rebuild ini jauh lebih sederhana dan bebas bug rotasi AVL saat wawancara 45 menit.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Balanced BST Construction membagi himpunan terurut tepat di titik tengah di setiap tingkat rekursi agar tinggi pohon maksimal ⌈log2(N + 1)⌉.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Kompleksitas: O(N) waktu, O(log N) ruang call stack (untuk Sorted Array) atau O(N) ruang (untuk Balance a BST via array).</p>
<h4>Contoh &amp; latihan</h4>
<p>Ubah `[-10, -3, 0, 5, 9]` ke Balanced BST: `l=0, r=4` → `mid=2` (akar `0`). Kiri `[0..1]`: `mid=0` (`-10`, anak kanan `-3`). Kanan `[3..4]`: `mid=3` (`5`, anak kanan `9`). Tinggi pohon = 3, seimbang sempurna di tiap simpul! Latihan: Bagaimana mengubah Sorted Singly Linked List ke Balanced BST dalam O(N) waktu tanpa mengalokasikan array O(N)?</p>
<h4>Batas Cakupan</h4>
<p>Fokus: konstruksi seimbang dari urutan terurut; rotasi DSW (Day–Stout–Warren) O(1) ruang disebut sebagai catatan opsional.</p>
<h4>Keterkaitan</h4>
<p>Memadukan pola Binary Search pembelahan tengah (Buku 22 Bab 10.A) dengan konstruksi BST. Sumber: McDowell, Cracking the Coding Interview Ed. 6 (2015) §4; Aziz dkk., Elements of Programming Interviews in Python (2016) §14.</p>
<h4>Kesalahan umum</h4>
<p>Membuat salinan array baru dengan slicing `nums[:mid]` di tiap panggilan yang menaikkan ruang sementara dan waktu menjadi O(N log N).</p>
</details>
<details>
<summary><h3>E. Recover Binary Search Tree (Dua Node Tertukar) & BST Iterator O(H) Ruang</h3></summary>
<p><strong>Catatan:</strong> Mengidentifikasi dua elemen yang tidak urut pada In-order traversal untuk memulihkan BST, serta membangun iterator terkendali berbasis stack.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu memulihkan BST yang dua simpulnya tertukar dan mengimplementasikan `BSTIterator` (`next()`, `hasNext()`) dalam O(H) ruang.</p>
<h4>Poin bahasan</h4>
<ul><li>Recover BST: jika dua simpul tertukar pada urutan terurut, akan muncul 1 inversi (jika bersebelahan, misal `[1, 3, 2, 4]`) atau 2 inversi (jika berjauhan, misal `[1, 6, 3, 4, 5, 2]`).</li><li>Saat In-order menemukan `prev.val &gt; curr.val`: pada inversi PERTAMA, tandai `first = prev` dan `second = curr`; pada inversi KEDUA (jika ada), perbarui `second = curr`. Di akhir, tukar `first.val` dan `second.val`!</li><li>BST Iterator O(H) ruang: simpan stack jalur kiri dari akar; pada `next()`, pop puncak stack, kembalikan nilainya, lalu dorong seluruh jalur kiri dari `node.right`.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Controlled In-order Iterator menunda traversal penuh dan hanya memelihara jalur nenek moyang aktif berpanjang maksimal H di stack.</p>
<h4>Rumus &amp; prosedur</h4>
<p>BST Iterator: `hasNext()` = O(1), `next()` = O(1) amortisasi (tiap node masuk dan keluar stack tepat 1 kali), ruang = O(H).</p>
<h4>Contoh &amp; latihan</h4>
<p>Uji Recover BST pada urutan inorder terkorupsi `[1, 6, 3, 4, 5, 2]`. Inversi 1 di `6 &gt; 3`: `first = 6`, `second = 3`. Inversi 2 di `5 &gt; 2`: perbarui `second = 2`. Selesai loop, tukar nilai `first (6)` dan `second (2)` → `[1, 2, 3, 4, 5, 6]` pulih! Jika yang tertukar bertetangga `[1, 3, 2, 4]`, hanya ada 1 inversi (`3 &gt; 2`) sehingga `first = 3, second = 2` langsung tertukar dengan benar. Latihan: Bagaimana membuat Recover BST berjalan dalam O(1) ruang tambahan?</p>
<h4>Batas Cakupan</h4>
<p>Fokus: pemulihan 2-node tertukar dan Controlled Stack Iterator; versi Morris O(1) merujuk ke Bab 2.A.</p>
<h4>Keterkaitan</h4>
<p>Menutup Bab 5 dengan memadukan Morris Traversal (2.A) dan In-order Iteratif (1.D). Sumber: Aziz dkk., Elements of Programming Interviews in Python (2016) §14; Cormen dkk., Intro. Algorithms Ed. 4 (2022) §12.1.</p>
<h4>Kesalahan umum</h4>
<p>Menghentikan loop pada inversi pertama di Recover BST, yang gagal ketika dua simpul yang tertukar tidak bersebelahan dalam urutan In-order.</p>
</details>
</details>
<details>
<summary><h2>Bab 6: Linked List & Pola Runner sebagai Jembatan Rekursi–Graf</h2></summary>
<p><strong>Catatan:</strong> Menguasai manipulasi pointer Linked List (in-place reversal, Floyd cycle, merge sort, dan deep copy) sebagai graf linier berderajat keluar 1.</p>
<details>
<summary><h3>A. Reverse Linked List (Iteratif vs Rekursif) & Reverse Nodes in k-Group</h3></summary>
<p><strong>Catatan:</strong> Membalik arah pointer secara bersih menggunakan 3 pointer (`prev, curr, nxt`) maupun pembalikan per blok K simpul.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu membalik seluruh Linked List serta membalik per kelompok K simpul secara in-place O(1) ruang.</p>
<h4>Poin bahasan</h4>
<ul><li>Reverse Iteratif: inisialisasi `prev = None, curr = head`; simpan `nxt = curr.next`, arahkan `curr.next = prev`, geser `prev = curr, curr = nxt`.</li><li>Reverse Rekursif: `new_head = reverse(head.next)`, lalu putar balik `head.next.next = head` dan `head.next = None` (memakan ruang O(N) call stack).</li><li>Reverse in k-Group: gunakan node dummy `group_prev`; cek apakah ada minimal K node tersisa (bila kurang, biarkan utuh!), balik segmen K node, lalu sambungkan ekor lama ke kepala kelompok berikutnya.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>In-Place Pointer Reversal membalik orientasi setiap sisi berarah `u → v` menjadi `v → u` tanpa mengalokasikan simpul baru.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Reverse Iteratif & k-Group Iteratif: O(N) waktu dan O(1) ruang tambahan.</p>
<h4>Contoh &amp; latihan</h4>
<p>Reverse k-Group untuk `1→2→3→4→5`, `K = 2`: kelompok 1 (`1→2`) dibalik jadi `2→1` (`group_prev` menunjuk `2`, ekor baru `1` terhubung ke `3`). Kelompok 2 (`3→4`) dibalik jadi `4→3` (`1→4→3→5`). Sisa `5` hanya 1 node &lt; 2 → dibiarkan! Hasil: `2→1→4→3→5`. Latihan: Mengapa memakai node `dummy` sebelum `head` mempermudah penyambungan kepala baru pada k-Group?</p>
<h4>Batas Cakupan</h4>
<p>Fokus: pembalikan pointer Linked List; deteksi siklus dibahas di 6.B.</p>
<h4>Keterkaitan</h4>
<p>Melatih ketelitian manipulasi pointer sebelum pengurutan dan penggabungan di 6.C. Sumber: McDowell, Cracking the Coding Interview Ed. 6 (2015) §2; Aziz dkk., Elements of Programming Interviews in Python (2016) §7.</p>
<h4>Kesalahan umum</h4>
<p>Lupa menyimpan `curr.next` ke variabel sementara sebelum mengubah `curr.next = prev` sehingga sisa list hilang tak terjangkau.</p>
</details>
<details>
<summary><h3>B. Deteksi & Pintu Masuk Siklus (Floyd Tortoise & Hare) serta Intersection of Two Lists</h3></summary>
<p><strong>Catatan:</strong> Menemukan siklus pada Linked List dalam O(1) ruang dan titik temu dua daftar tanpa panjang sama.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu membuktikan dan mengimplementasikan Floyd Cycle Detection (termasuk mencari simpul awal siklus) serta Intersection of Two Lists.</p>
<h4>Poin bahasan</h4>
<ul><li>Runner Technique: gerakkan `slow` 1 langkah dan `fast` 2 langkah; jika `fast` mencapai `None`, tidak ada siklus; jika `slow == fast`, siklus ada!</li><li>Untuk mencari pintu masuk siklus (Linked List Cycle II): reset `slow = head` sementara `fast` tetap di titik temu, lalu gerakkan keduanya 1 langkah hingga bertemu lagi di pintu siklus.</li><li>Intersection of Two Linked Lists: jalankan dua pointer `a = headA, b = headB` yang berpindah ke kepala daftar lawan saat mencapai `None` (sama persis dengan pola Bab 4.B!).</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Algoritma Floyd (Tortoise and Hare) mendeteksi siklus pada graf fungsional berderajat keluar 1 dalam ruang memori konstan O(1).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Jika jarak kepala ke pintu siklus = μ dan sisa dari titik temu ke pintu siklus = r, maka μ ≡ r (mod panjang_siklus λ).</p>
<h4>Contoh &amp; latihan</h4>
<p>List `3 → 2 → 0 → -4 → (kembali ke 2)` (μ=1, siklus `[2, 0, -4]` panjang λ=3). Awal `slow=3, fast=3`. Langkah 1: `s=2, f=0`. Langkah 2: `s=0, f=2`. Langkah 3: `s=-4, f=-4` (bertemu!). Reset `s=3`, biarkan `f=-4`, maju 1 langkah: `s=2, f=2` → bertemu persis di simpul `2` (pintu masuk siklus)! Latihan: Bagaimana pola yang sama memecahkan *Find the Duplicate Number* pada array `1..N` berukuran `N+1` tanpa memodifikasi array?</p>
<h4>Batas Cakupan</h4>
<p>Fokus: siklus dan perpotongan Linked List O(1) ruang; aplikasi graf fungsional umum dibahas di Buku 11 Bab 16.D.</p>
<h4>Keterkaitan</h4>
<p>Mendasari LCA Parent Pointer (Bab 4.B) dan pola Runner. Sumber: McDowell, Cracking the Coding Interview Ed. 6 (2015) §2; Aziz dkk., Elements of Programming Interviews in Python (2016) §7.</p>
<h4>Kesalahan umum</h4>
<p>Menguji `while slow != fast` sebelum memajukan pointer sekali pada langkah pertama ketika keduanya sama-sama diinisialisasi di `head`.</p>
</details>
<details>
<summary><h3>C. Merge Two Sorted Lists, Sort List (Merge Sort O(N log N)), & Reorder List</h3></summary>
<p><strong>Catatan:</strong> Memadukan teknik membelah tengah (middle node), membalik paruh kedua, dan menggabungkan dua list terurut.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menggabungkan dua list terurut, mengurutkan Linked List dalam O(N log N), dan menyusun ulang `L0→Ln→L1→Ln-1` dalam O(1) ruang.</p>
<h4>Poin bahasan</h4>
<ul><li>Mencari titik tengah Linked List: gunakan `slow` (1 langkah) dan `fast` (2 langkah); untuk memutus separuh kiri sebelum Merge Sort, gunakan `fast = head.next` agar `slow` berhenti di ujung kiri tengah pada panjang genap.</li><li>Merge Sort pada Linked List memakan O(N log N) waktu (lebih cocok daripada Quicksort karena tidak ada akses acak `O(1)` pada Linked List).</li><li>Reorder List (`1→2→3→4` menjadi `1→4→2→3`): (1) cari tengah, (2) balik paruh kedua, (3) jahit selang-seling kedua paruh!</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Middle-Split & Interleave menggabungkan pencarian tengah Fast–Slow, pembalikan ekor, dan penggabungan selang-seling in-place.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Sort List (Top-Down Merge Sort): O(N log N) waktu, O(log N) ruang stack (atau O(1) ruang dengan Bottom-Up Merge Sort).</p>
<h4>Contoh &amp; latihan</h4>
<p>Reorder `1→2→3→4→5`. (1) Tengah adalah `3` (`1→2→3` dan `4→5`); putus `3.next = None`. (2) Balik paruh kedua `4→5` menjadi `5→4`. (3) Jahit selang-seling: `1→5→2→4→3`! Latihan: Mengapa pada `Sort List` genap `[1, 2]` kita harus memulai `fast = head.next` alih-alih `fast = head`?</p>
<h4>Batas Cakupan</h4>
<p>Fokus: penggabungan dan pengurutan Linked List; penggabungan K sorted lists merujuk ke Buku 22 Bab 14.E.</p>
<h4>Keterkaitan</h4>
<p>Menggabungkan Runner (6.B) dengan Reverse (6.A) dan mendasari Doubly Linked List pada LRU Cache (Buku 22 Bab 12.B). Sumber: Aziz dkk., Elements of Programming Interviews in Python (2016) §7; McDowell, Cracking the Coding Interview Ed. 6 (2015) §2.</p>
<h4>Kesalahan umum</h4>
<p>Lupa memutus pointer `mid.next = None` sebelum melakukan Merge Sort rekursif pada belahan kiri sehingga memicu infinite recursion pada list berukuran 2.</p>
</details>
<details>
<summary><h3>D. Copy List with Random Pointer (O(1) Space Interleaving vs Hash Map)</h3></summary>
<p><strong>Catatan:</strong> Menyalin graf pointer acak dengan dua cara: peta `old → new` (O(N) ruang) atau penyisipan node klon tepat di sebelah aslinya (O(1) ruang).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu mengimplementasikan Deep Copy Linked List ber-pointer acak baik dengan Hash Map maupun teknik Interleaving O(1) ruang.</p>
<h4>Poin bahasan</h4>
<ul><li>Cara 1 (Hash Map O(N) ruang): sapuan 1 buat semua node salinan `clone[curr] = Node(curr.val)`; sapuan 2 tautkan `next` dan `random` lewat `clone.get(...)`.</li><li>Cara 2 (O(1) ruang Interleaving, 3 sapuan): (1) sisipkan salinan `A'` tepat setelah setiap `A` (`A→A'→B→B'`); (2) set `A'.random = A.random.next` (bila ada); (3) pisahkan kembali daftar asli dan daftar salinan.</li><li>Pola Hash Map `old → new` dari cara 1 persis sama dengan pola `Clone Graph` pada graf umum di Bab 8.A!</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Interleaved Node Cloning menempatkan setiap simpul klon di posisi `orig.next` sehingga pemetaan `orig → clone` tersedia dalam O(1) tanpa Hash Map.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Cara Hash Map: O(N) waktu, O(N) ruang; Cara Interleaving: O(N) waktu, O(1) ruang tambahan (di luar node hasil).</p>
<h4>Contoh &amp; latihan</h4>
<p>List `A(7) → B(13)` dengan `B.random = A`. Sapuan 1 interleaving: `A → A' → B → B'`. Sapuan 2 set random: `B.random` adalah `A`, maka `B'.random = B.random.next = A'`! Sapuan 3 pisahkan: pulihkan `A→B` dan ekstrak `A'→B'`. Latihan: Mengapa pada sapuan 3 kita wajib memulihkan daftar asli `A→B` agar tetap utuh?</p>
<h4>Batas Cakupan</h4>
<p>Fokus: deep copy list dengan random pointer; deep copy graf umum ber-siklus dibahas di Bab 8.A.</p>
<h4>Keterkaitan</h4>
<p>Menjembatani struktur pointer linier menuju `Clone Graph` (Bab 8.A). Sumber: Aziz dkk., Elements of Programming Interviews in Python (2016) §7; McDowell, Cracking the Coding Interview Ed. 6 (2015) §2.</p>
<h4>Kesalahan umum</h4>
<p>Pada sapuan 2 interleaving, lupa mengecek `if curr.random:` sebelum mengakses `curr.random.next` sehingga memicu `AttributeError / NullPointerException`.</p>
</details>
<details>
<summary><h3>E. Flatten a Multilevel Doubly Linked List (DFS/Iteratif)</h3></summary>
<p><strong>Catatan:</strong> Meratakan struktur daftar ber-anak bertingkat menjadi satu Doubly Linked List datar dengan prioritas cabang `child` sebelum `next`.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu meratakan Multilevel Doubly Linked List secara in-place O(1) ruang dengan menyambungkan ekor cabang `child` ke `next` lama.</p>
<h4>Poin bahasan</h4>
<ul><li>Struktur node memiliki 3 pointer: `prev`, `next`, dan `child` (analog dengan `left` dan `right` pada Binary Tree yang diputar!).</li><li>Saat iterasi `curr` menemukan `curr.child`: cari ekor `tail` dari list `curr.child`, sambungkan `tail.next = curr.next` (dan perbarui `curr.next.prev = tail` bila ada), lalu pindahkan `curr.next = curr.child`, `curr.child.prev = curr`, dan `curr.child = None`.</li><li>Dengan teknik iteratif ini, setiap pointer hanya dilewati maksimal 2 kali → O(N) waktu dan O(1) ruang!</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Multilevel List Flattening adalah linearisasi pre-order atas daftar bersarang sambil menjaga simetri tautan ganda (`prev` dan `next`).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Kompleksitas versi iteratif (analog Flatten Binary Tree Bab 3.E): O(N) waktu, O(1) ruang.</p>
<h4>Contoh &amp; latihan</h4>
<p>Baris atas `1↔2↔3`, dengan `2.child = 7↔8`. Di `curr = 2`: cari ekor cabang `child` yaitu `8`. Sambungkan `8.next = 3` dan `3.prev = 8`. Sambungkan `2.next = 7`, `7.prev = 2`, `2.child = None`. Majukan `curr = 7 → 8 → 3` → hasil `1↔2↔7↔8↔3`! Latihan: Mengapa kita juga bisa memakai stack eksplisit untuk masalah ini dan berapa kompleksitas ruangnya?</p>
<h4>Batas Cakupan</h4>
<p>Fokus: flattening multilevel doubly linked list; penutupan topik Linked List sebelum beralih ke Graf Grid di Bab 7.</p>
<h4>Keterkaitan</h4>
<p>Menutup Bab 6 dengan paralel langsung ke Flatten Binary Tree (Bab 3.E). Sumber: Aziz dkk., Elements of Programming Interviews in Python (2016) §7; McDowell, Cracking the Coding Interview Ed. 6 (2015) §2.</p>
<h4>Kesalahan umum</h4>
<p>Lupa memperbarui pointer `prev` dari `curr.next` lama saat menyisipkan cabang `child` di tengah sehingga traversal mundur terputus.</p>
</details>
</details>
<details>
<summary><h2>Bab 7: Graf Implisit Grid 2D & Penelusuran BFS/DFS</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedah pola wawancara graf implisit pada matriks 2D tanpa membangun adjacency list eksplisit. Fokusnya pada arah gerak, manajemen visited, multi-source BFS, aliran terbalik dari tepi, dan perbedaan waktu penandaan visited.</p>
<details>
<summary><h3>A. Representasi Grid 2D sebagai Graf & Vektor Arah (4-Arah vs 8-Arah)</h3></summary>
<p><strong>Catatan:</strong> Pondasi mengubah setiap sel (r, c) menjadi simpul graf implisit agar kode penelusuran bersih dan bebas duplikasi cabang.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menyusun abstraksi sel matriks R×C sebagai simpul graf beserta daftar tetangga valid menggunakan array vektor arah dirs.</p>
<h4>Poin bahasan</h4>
<ul><li>Pemetaan sel (r, c) ke simpul dan batas indeks 0 ≤ r &lt; R, 0 ≤ c &lt; C</li><li>Vektor 4-arah [(-1,0),(1,0),(0,-1),(0,1)] vs 8-arah termasuk diagonal</li><li>Fungsi pembantu in_bounds(r, c) untuk mencegah IndexError berulang</li><li>Analisis kompleksitas O(R·C) ruang dan waktu tanpa alokasi adjacency list</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Graf implisit grid G = (V, E) memiliki V = {(r, c) | 0 ≤ r &lt; R, 0 ≤ c &lt; C} dengan sisi (u, v) ∈ E jika sel u dan v bertetangga sesuai aturan 4-arah atau 8-arah dan memenuhi syarat keterhubungan (misal nilai sel == '1').</p>
<h4>Rumus &amp; prosedur</h4>
<p>Loop tetangga standar: untuk setiap (dr, dc) dalam dirs, hitung nr = r + dr, nc = c + dc; lanjutkan hanya jika 0 ≤ nr &lt; R, 0 ≤ nc &lt; C, dan sel (nr, nc) belum dikunjungi serta valid.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada grid 3×3 dengan sel awal (1, 1), vektor 4-arah menghasilkan tetangga (0,1), (2,1), (1,0), dan (1,2). Dari pojok (0,0), tetangga (-1,0) dan (0,-1) tersaring oleh in_bounds sehingga tersisa (1,0) dan (0,1). Kompleksitas iterasi tetangga O(1) per sel, total O(R·C). Latihan: Jika bergerak 8-arah dari pojok (0, 2) pada grid 3×3, sel tetangga mana saja yang lolos fungsi in_bounds?</p>
<h4>Batas Cakupan</h4>
<p>Membahas pemodelan arah dan validasi batas pada grid statis 2D; tidak membahas graf eksplisit dengan daftar sisi acak (Bab 8) maupun grid berbobot (Bab 10).</p>
<h4>Keterkaitan</h4>
<p>Membuka Bab 7 sebagai fondasi pemodelan grid 2D sebelum masuk ke penghitungan komponen pada 7.B dan Multi-Source BFS pada 7.C. Sumber: Aziz dkk., Elements of Programming Interviews in Python (2016) §18.1; Laaksonen, Competitive Programmer's Handbook (2018) §12.1.</p>
<h4>Kesalahan umum</h4>
<p>Menukar indeks baris dan kolom (grid[c][r]), lupa mengecek R == 0 sebelum akses grid[0], atau menulis 4 blok if terpisah yang rawan typo.</p>
</details>
<details>
<summary><h3>B. Connected Components Grid: Number of Islands, Max Area, & Flood Fill</h3></summary>
<p><strong>Catatan:</strong> Tiga variasi paling sering muncul untuk menguji kemampuan DFS/BFS dasar dalam menghitung atau mewarnai komponen terhubung.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menguasai pola flood fill rekursif/iteratif untuk menghitung jumlah pulau, luas maksimum pulau, dan pewarnaan wilayah.</p>
<h4>Poin bahasan</h4>
<ul><li>Pola loop luar memindai seluruh sel untuk memicu DFS/BFS pada komponen baru</li><li>Penghitungan luas komponen secara akumulatif (1 + sum(dfs(tetangga)))</li><li>Mutasi in-place vs matriks visited terpisah dan syarat wawancara tentang mutabilitas input</li><li>Kasus tepi pada Flood Fill saat oldColor == newColor yang memicu infinite loop</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Komponen terhubung pada grid biner adalah himpunan maksimal sel daratan ('1') yang saling terhubung melalui lintasan 4-arah.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Count Islands: untuk tiap (r, c), jika grid[r][c] == '1', naikkan count += 1 lalu panggil sink(r, c) yang mengubah semua sel terhubung menjadi '0'. Max Area mengembalikan integer luas tiap komponen dan mengambil max.</p>
<h4>Contoh &amp; latihan</h4>
<p>Grid 3×3 baris: ['1','1','0'], ['1','0','0'], ['0','0','1']. Pemindaian menemukan (0,0), DFS menenggelamkan (0,0),(0,1),(1,0) dengan luas 3 (count=1). Lanjut hingga (2,2), DFS menenggelamkan (2,2) dengan luas 1 (count=2). Total pulau = 2, luas maks = 3 dalam O(R·C) waktu. Latihan: Pada grid [['1','0','1'],['1','1','0'],['0','0','1']], tentukan jumlah pulau dan luas pulau maksimum yang dikembalikan.</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada penelusuran komponen tunggal atau terpisah menggunakan DFS/BFS; penggabungan pulau dinamis per kueri dibahas pada Union-Find (Bab 11).</p>
<h4>Keterkaitan</h4>
<p>Menerapkan vektor arah dari 7.A untuk menghitung pulau, dan menjadi prasyarat bagi pola Multi-Source BFS pada 7.C serta Shortest Bridge di 7.E. Sumber: McDowell, Cracking the Coding Interview Ed. 6 (2015) §16.19; Aziz dkk., Elements of Programming Interviews in Python (2016) §18.2.</p>
<h4>Kesalahan umum</h4>
<p>Pada Flood Fill, lupa mengembalikan lebih awal jika grid[sr][sc] == newColor sehingga sel ditandai ulang tanpa henti; atau lupa menandai sel sebelum rekursi.</p>
</details>
<details>
<summary><h3>C. Multi-Source BFS: Rotting Oranges & Walls and Gates</h3></summary>
<p><strong>Catatan:</strong> Kunci efisiensi jarak minimum dari banyak titik awal sekaligus tanpa mengulang BFS dari setiap sumber.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menerapkan inisialisasi antrean serentak (level 0 berisi seluruh sumber) untuk menghitung waktu atau jarak minimum paralel pada grid.</p>
<h4>Poin bahasan</h4>
<ul><li>Mengapa single-source BFS berulang memakan O((R·C)²) sedangkan multi-source cukup O(R·C)</li><li>Inisialisasi queue awal dengan seluruh sel sumber dan penghitung target (misal fresh)</li><li>Pemrosesan level-by-level menggunakan len(queue) per menit/langkah</li><li>Deteksi sel target yang tidak terjangkau setelah antrean kosong</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Multi-Source BFS adalah BFS yang memulai gelombang jarak d = 0 dari himpunan simpul sumber S = {s1, s2, ..., sk} secara bersamaan dalam satu deque.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Masukkan seluruh s ∈ S ke queue dengan jarak 0. Pada tiap iterasi level, keluarkan sebanyak size = len(queue) simpul, ekspansi tetangga valid yang belum dikunjungi dengan jarak d + 1, lalu naikkan menit jika ada sel baru terinfeksi.</p>
<h4>Contoh &amp; latihan</h4>
<p>Rotting Oranges 3×3: busuk di (0,0), segar di (0,1),(1,0),(2,2), kosong di (1,1),(2,1). Awal: queue=[(0,0)], fresh=3. Menit 1: (0,1) dan (1,0) membusuk, fresh=1. Menit 2: tidak ada tetangga segar baru. Queue kosong namun fresh=1 &gt; 0, hasil = -1. Kompleksitas O(R·C). Latihan: Jika seluruh jeruk awal di grid sudah busuk (fresh = 0), berapa menit yang harus dikembalikan algoritma?</p>
<h4>Batas Cakupan</h4>
<p>Berlaku untuk bobot langkah seragam (1 unit per langkah); grid dengan biaya langkah berbeda membutuhkan Dijkstra (Bab 10).</p>
<h4>Keterkaitan</h4>
<p>Memperluas BFS komponen tunggal di 7.B menjadi ekspansi serentak banyak sumber, serta dipakai kembali pada studi kasus zona kurir di 15.E. Sumber: Cormen dkk., Intro. Algorithms Ed. 4 (2022) §20.2; Laaksonen, Competitive Programmer's Handbook (2018) §12.2.</p>
<h4>Kesalahan umum</h4>
<p>Menambah penghitung menit meskipun tidak ada sel segar baru yang terinfeksi pada gelombang terakhir, atau tidak melacak sisa fresh sehingga mengembalikan waktu padahal ada sel terisolasi.</p>
</details>
<details>
<summary><h3>D. Reverse Flow dari Tepi Grid: Surrounded Regions & Pacific Atlantic Water Flow</h3></summary>
<p><strong>Catatan:</strong> Alih-alih menguji setiap sel dalam menuju tepi, mulai penelusuran dari sel perbatasan ke arah dalam.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membalik arah penalaran pada grid dengan memulai DFS/BFS dari sel-sel tepi untuk memangkas kompleksitas dari kuadratik menjadi linear.</p>
<h4>Poin bahasan</h4>
<ul><li>Identifikasi sel tepi (r = 0, r = R-1, c = 0, c = C-1) sebagai titik awal aman/sumber</li><li>Surrounded Regions: tandai 'O' yang terhubung ke tepi sebagai '#', lalu ubah sisa 'O' ke 'X'</li><li>Pacific Atlantic: dua himpunan visited (pac dan atl) dengan syarat tinggi[nr][nc] ≥ tinggi[r][c]</li><li>Irisan himpunan pac ∩ atl sebagai jawaban akhir</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Reverse flow adalah teknik inversi arah sisi pada graf implisit sehingga pertanyaan 'apakah sel X bisa mencapai himpunan tepi B' dijawab dengan mencari sel yang dapat dijangkau dari B.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Surrounded Regions: jalankan DFS dari seluruh 'O' di baris/kolom batas untuk menandai '#'. Setelah selesai, sel 'O' → 'X' dan '#' → 'O'. Pacific Atlantic: DFS dari tepi kiri/atas ke pac, tepi kanan/bawah ke atl, lalu ambil sel di keduanya.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada Pacific Atlantic 3×3 dengan tepi atas-kiri menyentuh Pasifik dan bawah-kanan menyentuh Atlantik, air mengalir ke sel lebih tinggi atau sama saat ditelusuri mundur dari laut. Sel (0,2) dan (2,0) sering menjadi titik temu dua lautan dengan total waktu O(R·C). Latihan: Pada Pacific Atlantic, mengapa kita memeriksa tinggi[nr][nc] ≥ tinggi[r][c] alih-alih ≤ saat menelusuri dari tepi laut?</p>
<h4>Batas Cakupan</h4>
<p>Hanya membahas grid statis 2D dengan syarat keterjangkauan tepi; tidak membahas masalah pulau dinamis atau aliran maksimum (Buku 11).</p>
<h4>Keterkaitan</h4>
<p>Melengkapi pola penelusuran grid 7.B–7.C dengan membalik arah dari tepi, sebelum digabungkan pada masalah dua-fase di 7.E. Sumber: Aziz dkk., Elements of Programming Interviews in Python (2016) §18.2; Skiena, Algorithm Design Manual Ed. 3 (2020) §7.6.</p>
<h4>Kesalahan umum</h4>
<p>Salah arah pertidaksamaan saat reverse flow (menulis tinggi[nr][nc] ≤ tinggi[r][c] alih-alih ≥), atau menimpa marker '#' terlalu dini sebelum seluruh tepi selesai dipindai.</p>
</details>
<details>
<summary><h3>E. Shortest Path in Binary Matrix & Shortest Bridge (Kombinasi DFS + BFS)</h3></summary>
<p><strong>Catatan:</strong> Menggabungkan dua fase penelusuran: menemukan pulau pertama dengan DFS lalu melebarkan gelombang jarak dengan BFS.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menyelesaikan soal jalur terpendek antar-komponen pada grid menggunakan kombinasi DFS dan Multi-Source BFS serta jalur 8-arah.</p>
<h4>Poin bahasan</h4>
<ul><li>Shortest Path in Binary Matrix: cek awal grid[0][0] == 0 dan grid[N-1][N-1] == 0, gerak 8-arah</li><li>Shortest Bridge: fase 1 DFS menemukan seluruh sel pulau pertama dan memasukkannya ke queue</li><li>Fase 2 Multi-Source BFS memperluas pulau pertama lapis demi lapis hingga menyentuh '1' pulau kedua</li><li>Penghitungan jumlah jembatan (sel '0' yang dibalik) sebelum menyentuh daratan kedua</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Shortest Bridge mencari jarak Manhattan terpendek (dikurangi 1) antara dua komponen pulau terhubung 4-arah pada matriks biner.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Fase 1: temukan sel '1' pertama, jalankan DFS untuk menandai sel pulau pertama sebagai '2' dan masukkan semua selnya ke queue. Fase 2: BFS 4-arah dari queue; saat menemukan sel '1', kembalikan langkah saat ini.</p>
<h4>Contoh &amp; latihan</h4>
<p>Grid 3×3: [[0,1,0],[0,0,0],[0,0,1]]. DFS dari (0,1) menandai (0,1)='2' dan queue=[(0,1)]. BFS langkah 0 ekspansi (0,0),(0,2),(1,1) jadi '2'. Langkah 1 dari (1,1) ke (1,2) dan (2,1). Langkah 2 dari (1,2) menyentuh (2,2)=='1', mengembalikan 2 jembatan. Kompleksitas O(R·C). Latihan: Pada Shortest Path in Binary Matrix 2×2 [[0,0],[1,0]], berapa panjang lintasan terpendek 8-arah dari (0,0) ke (1,1)?</p>
<h4>Batas Cakupan</h4>
<p>Terbatas pada tepat dua pulau atau jalur 8-arah tanpa bobot; untuk ≥ 3 pulau dengan biaya koneksi minimum gunakan Kruskal/Prim (Bab 11).</p>
<h4>Keterkaitan</h4>
<p>Menggabungkan DFS komponen 7.B dan Multi-Source BFS 7.C dalam satu alur, lalu dioptimasi manajemen memorinya pada 7.F. Sumber: Cormen dkk., Intro. Algorithms Ed. 4 (2022) §20.2–§20.3; Aziz dkk., Elements of Programming Interviews in Python (2016) §18.1.</p>
<h4>Kesalahan umum</h4>
<p>Lupa mengecek kasus N == 1 pada Binary Matrix (panjang jalur 1 jika grid[0][0] == 0), atau menaikkan langkah jembatan setelah menyentuh pulau kedua sehingga off-by-one (+1).</p>
</details>
<details>
<summary><h3>F. Optimasi Memori Grid: Visited Saat Push vs Saat Pop & Menghindari TLE</h3></summary>
<p><strong>Catatan:</strong> Kesalahan menandai visited saat pop adalah penyebab paling umum Memory Limit Exceeded (MLE) dan Time Limit Exceeded (TLE) pada BFS grid.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Memahami perbedaan krusial waktu penandaan visited pada BFS serta teknik optimasi konstan untuk lolos batas waktu wawancara.</p>
<h4>Poin bahasan</h4>
<ul><li>Ledakan duplikat di queue jika visited ditandai saat pop alih-alih saat push</li><li>Analisis worst-case: jumlah item di queue bisa membengkak eksponensial pada jalur bercabang</li><li>Penggunaan tuple vs array 2D boolean vs modifikasi grid in-place</li><li>Pencegahan stack overflow pada DFS rekursif untuk grid besar (misal 1000×1000)</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Invarian BFS efisien menyatakan bahwa setiap simpul masuk ke dalam deque paling banyak satu kali, yang hanya terjamin bila penandaan visited dilakukan tepat sebelum/saat enqueue (push).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pada grid diamanatkan semua sel dapat dicapai, jika visited ditandai saat pop, dua tetangga (r-1, c) dan (r, c-1) keduanya memasukkan (r, c) ke queue, menghasilkan hingga 2^d duplikat pada kedalaman d.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada grid 4×4 penuh '0' dari (0,0): menandai visited saat push menjaga panjang maks queue ≤ 4 (diagonal terbesar). Menandai saat pop membuat (1,1) masuk dua kali, (1,2) tiga kali, dan (3,3) masuk 20 kali sebelum diproses. Kompleksitas O(R·C) hanya terjamin bila ditandai saat push. Latihan: Mengapa menandai visited saat pop pada BFS grid kosong 500×500 memicu lonjakan ukuran antrean dan TLE?</p>
<h4>Batas Cakupan</h4>
<p>Berlaku untuk BFS tanpa bobot; pengecualian pada Dijkstra di mana simpul yang sama bisa masuk priority queue berkali-kali dengan jarak lebih pendek (Bab 10).</p>
<h4>Keterkaitan</h4>
<p>Menutup Bab 7 dengan aturan penandaan visited saat push agar siap melangkah ke graf eksplisit bersiklus pada Bab 8. Sumber: Laaksonen, Competitive Programmer's Handbook (2018) §12.2; McDowell, Cracking the Coding Interview Ed. 6 (2015) §4.1.</p>
<h4>Kesalahan umum</h4>
<p>Menandai visited setelah popleft() sehingga menyebabkan TLE/MLE pada kasus uji grid kosong berukuran 500×500, atau lupa bahwa Python punya batas rekursi default 1000 untuk DFS grid.</p>
</details>
</details>
<details>
<summary><h2>Bab 8: Graf Eksplisit, Clone Graph, & Deteksi Siklus</h2></summary>
<p><strong>Catatan:</strong> Bab ini beralih dari grid ke graf eksplisit berbentuk edge list atau adjacency list, mencakup kloning graf bersiklus, deteksi siklus tak berarah/berarah, pewarnaan bipartit, dan simpul aman.</p>
<details>
<summary><h3>A. Konversi Edge List ke Adjacency List & Clone Graph (Hash Map Mapping)</h3></summary>
<p><strong>Catatan:</strong> Kloning graf membutuhkan pemetaan satu-ke-satu antara objek simpul lama dan objek baru agar siklus tidak memicu rekursi tak terbatas.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membangun adjacency list dari edge list secara bersih serta menyalin graf tak berarah terhubung beserta seluruh pointer tetangganya.</p>
<h4>Poin bahasan</h4>
<ul><li>Membangun defaultdict(list) untuk graf berarah (u→v) vs tak berarah (u↔v)</li><li>Menangani simpul terisolasi tanpa sisi dalam inisialisasi 0..n-1</li><li>Clone Graph dengan Hash Map old_to_new[node] = Node(node.val)</li><li>Perbandingan implementasi Clone Graph via DFS rekursif dan BFS iteratif</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Isomorfisme klon graf memetakan fungsi bijektif f: V → V' di mana setiap simpul v' = f(v) memiliki nilai identik dan daftar tetangga {f(u) | u ∈ adj(v)}.</p>
<h4>Rumus &amp; prosedur</h4>
<p>DFS Clone: jika node None kembalikan None; jika node di map kembalikan map[node]; buat copy = Node(node.val), simpan map[node] = copy sebelum loop tetangga, lalu copy.neighbors.append(dfs(nbr)).</p>
<h4>Contoh &amp; latihan</h4>
<p>Graf siklus 1–2–3–4–1: dfs(1) membuat copy(1) dan menyimpannya di map. Saat mengunjungi 2→3→4→1, panggilan dfs(1) menemukan 1 sudah ada di map dan langsung mengembalikan copy(1) tanpa rekursi ulang. Kompleksitas O(V + E) waktu dan O(V) ruang. Latihan: Mengapa pada Clone Graph kita wajib menyimpan old_to_new[node] = copy sebelum memanggil dfs(neighbor)?</p>
<h4>Batas Cakupan</h4>
<p>Membahas graf tanpa bobot dalam memori; kloning linked list dengan random pointer dibahas di Bab 6.</p>
<h4>Keterkaitan</h4>
<p>Mengalihkan pemodelan dari grid implisit Bab 7 ke graf eksplisit adjacency list sebagai bekal deteksi siklus pada 8.B dan 8.C. Sumber: Aziz dkk., Elements of Programming Interviews in Python (2016) §18.5; McDowell, Cracking the Coding Interview Ed. 6 (2015) §4.1.</p>
<h4>Kesalahan umum</h4>
<p>Memasukkan copy ke map setelah loop tetangga selesai (menyebabkan stack overflow pada siklus), atau lupa menangani input graf kosong (node is None).</p>
</details>
<details>
<summary><h3>B. Deteksi Siklus pada Graf Tak Berarah: DFS dengan Pelacakan Parent</h3></summary>
<p><strong>Catatan:</strong> Pada graf tak berarah, setiap sisi A–B tampil dua kali di adjacency list; kembali ke parent langsung bukanlah siklus.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mendeteksi keberadaan siklus pada graf tak berarah yang mungkin tidak terhubung menggunakan DFS dengan parameter parent.</p>
<h4>Poin bahasan</h4>
<ul><li>Mengapa visited saja tidak cukup pada graf tak berarah</li><li>Kondisi siklus sejati: tetangga v sudah visited dan v ≠ parent</li><li>Menjalankan loop di semua simpul 0..n-1 untuk komponen yang terputus</li><li>Perbandingan kompleksitas dan kesederhanaan DFS parent vs DSU (Bab 11)</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Siklus pada graf tak berarah sederhana adalah lintasan tertutup berpanjang ≥ 3 simpul tanpa mengulang sisi yang sama.</p>
<h4>Rumus &amp; prosedur</h4>
<p>dfs(u, parent): tandai u visited; untuk tiap v ∈ adj[u], jika v belum visited dan dfs(v, u) True maka return True; jika v sudah visited dan v ≠ parent maka return True. Return False.</p>
<h4>Contoh &amp; latihan</h4>
<p>Graf sisi [(0,1),(1,2),(2,0)]: dfs(0,-1) → dfs(1,0) melihat tetangga 0 (visited tapi 0==parent, abaikan), lanjut dfs(2,1) melihat tetangga 0 (visited dan 0≠1 → SIKLUS!). Kompleksitas O(V + E) waktu, O(V) ruang tumpukan. Latihan: Pada graf tak berarah 0–1–2 dengan sisi [(0,1),(1,2)], mengapa dfs(1, 0) tidak menganggap tetangga 0 sebagai siklus?</p>
<h4>Batas Cakupan</h4>
<p>Untuk graf tanpa multi-edge; jika graf memiliki self-loop atau parallel edges, tangani secara eksplisit atau gunakan DSU pada Bab 11.</p>
<h4>Keterkaitan</h4>
<p>Memanfaatkan representasi adjacency list dari 8.A untuk deteksi siklus tak berarah, yang kelak dibandingkan dengan DSU pada 11.B. Sumber: Cormen dkk., Intro. Algorithms Ed. 4 (2022) §20.3; Skiena, Algorithm Design Manual Ed. 3 (2020) §7.8.</p>
<h4>Kesalahan umum</h4>
<p>Lupa meneruskan parameter parent sehingga sisi balik ke induk langsung dianggap siklus palsu, atau hanya memulai DFS dari simpul 0 pada graf terputus.</p>
</details>
<details>
<summary><h3>C. Deteksi Siklus pada Graf Berarah: DFS 3-Warna (Unvisited, Visiting, Visited)</h3></summary>
<p><strong>Catatan:</strong> Pada graf berarah, bertemu simpul yang sudah selesai dikunjungi (lintasan silang/cross-edge) bukanlah siklus.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membedakan back-edge (siklus sejati) dari cross/forward-edge pada graf berarah menggunakan tiga status pewarnaan simpul.</p>
<h4>Poin bahasan</h4>
<ul><li>Status 0 (White/Unvisited), 1 (Gray/Visiting di jalur aktif), 2 (Black/Visited tuntas)</li><li>Mengapa graf intan 0→1→3 dan 0→2→3 bukan siklus meski 3 dikunjungi dua kali</li><li>Deteksi back-edge tepat saat menemui tetangga berstatus 1 (Visiting)</li><li>Hubungan langsung dengan syarat eksistensi Topological Sort (Bab 9)</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Back-edge pada graf berarah adalah sisi berarah (u, v) di mana v merupakan leluhur u pada pohon penelusuran DFS aktif (berstatus Visiting/Gray).</p>
<h4>Rumus &amp; prosedur</h4>
<p>state[u] = 1; untuk tiap v ∈ adj[u]: jika state[v] == 1 return True (siklus); jika state[v] == 0 dan dfs(v) return True; setelah loop, state[u] = 2 dan return False.</p>
<h4>Contoh &amp; latihan</h4>
<p>Graf intan 0→1→3, 0→2→3: dari 0(1)→1(1)→3(1→2), lalu 1(2). Cabang 0→2(1) melihat 3 berstatus 2 (aman, bukan 1). Tidak ada siklus. Bandingkan jika ada 3→0: saat di 3(1), tetangga 0 berstatus 1 → SIKLUS terdeteksi. Waktu O(V + E). Latihan: Pada graf berarah 0→1→2 dan 0→2, berapa status simpul 2 saat cabang 0→2 memeriksanya, dan apakah itu siklus?</p>
<h4>Batas Cakupan</h4>
<p>Menggunakan DFS 3-warna untuk deteksi siklus; implementasi Kahn's Algorithm (BFS indegree) dibahas penuh di Bab 9.</p>
<h4>Keterkaitan</h4>
<p>Membedakan aturan siklus graf berarah dari graf tak berarah di 8.B, sekaligus menjadi prasyarat langsung Topological Sort pada Bab 9. Sumber: Cormen dkk., Intro. Algorithms Ed. 4 (2022) §20.3–§20.4; Aziz dkk., Elements of Programming Interviews in Python (2016) §18.4.</p>
<h4>Kesalahan umum</h4>
<p>Menggunakan boolean visited tunggal seperti graf tak berarah sehingga graf intan (DAG) salah terdeteksi memiliki siklus, atau lupa mengubah status ke 2 sebelum return False.</p>
</details>
<details>
<summary><h3>D. Pewarnaan Graf 2-Warna: Is Graph Bipartite? (BFS & DFS)</h3></summary>
<p><strong>Catatan:</strong> Graf bersifat bipartit jika dan hanya jika tidak memiliki siklus berpanjang ganjil.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menguji apakah himpunan simpul graf tak berarah dapat dipartisi menjadi dua kelompok bebas konflik menggunakan pewarnaan 2-warna.</p>
<h4>Poin bahasan</h4>
<ul><li>Definisi graf bipartit dan ekuivalensinya dengan ketiadaan siklus ganjil</li><li>Inisialisasi array color dengan -1 (belum diwarnai), lalu assign 0 dan 1</li><li>Pemberian warna berlawanan (1 - color[u]) atau (color[u] ^ 1) ke tetangga</li><li>Wajib iterasi seluruh simpul 0..n-1 karena graf mungkin terdiri atas beberapa komponen</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Graf G = (V, E) adalah bipartit jika V dapat dibagi menjadi V1 ∪ V2 (V1 ∩ V2 = ∅) sehingga setiap sisi (u, v) ∈ E menghubungkan satu simpul di V1 dan satu di V2.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk tiap simpul i belum berwarna: set color[i] = 0, jalankan BFS/DFS. Untuk setiap tetangga v dari u: jika color[v] == -1 set color[v] = color[u] ^ 1; jika color[v] == color[u] kembalikan False.</p>
<h4>Contoh &amp; latihan</h4>
<p>Segitiga 0–1–2–0: color[0]=0 → color[1]=1 → color[2]=0. Saat mengecek sisi (2,0), color[2]==0 == color[0]==0 → konflik, return False. Persegi 0–1–2–3–0 mendapat warna 0,1,0,1 tanpa konflik → True. Kompleksitas O(V + E). Latihan: Apakah graf siklus berpanjang 4 (0–1–2–3–0) bersifat bipartit? Tunjukkan pembagian warna 0 dan 1 tiap simpul.</p>
<h4>Batas Cakupan</h4>
<p>Hanya untuk 2-pewarnaan (bipartit); pewarnaan k-warna (NP-complete secara umum) berada di ranah backtracking (Bab 13).</p>
<h4>Keterkaitan</h4>
<p>Menggunakan kembali pewarnaan simpul dari 8.C dalam bentuk 2-warna untuk menguji ketiadaan siklus ganjil sebelum membahas safe states di 8.E. Sumber: Sedgewick & Wayne, Algorithms Ed. 4 (2011) §4.1; Cormen dkk., Intro. Algorithms Ed. 4 (2022) §20.2.</p>
<h4>Kesalahan umum</h4>
<p>Hanya mengecek komponen dari simpul 0 sehingga komponen kedua yang mengandung segitiga ganjil terlewat, atau menggunakan visited terpisah padahal array color sudah berfungsi sebagai penanda visited.</p>
</details>
<details>
<summary><h3>E. Find Eventual Safe States & Redundant Connection (Analisis Siklus Lanjutan)</h3></summary>
<p><strong>Catatan:</strong> Membedakan simpul yang bebas dari jebakan siklus pada graf berarah serta menemukan satu sisi berlebih yang menciptakan siklus pada pohon.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mengidentifikasi simpul aman pada graf berarah dan membandingkan penghapusan sisi siklus pada graf tak berarah vs berarah.</p>
<h4>Poin bahasan</h4>
<ul><li>Definisi terminal node (outdegree = 0) dan safe node (semua jalur berakhir di terminal)</li><li>Penemuan safe nodes menggunakan DFS 3-warna: simpul aman tepat saat state[u] == 2</li><li>Alternatif reverse graph + Kahn's Algorithm dari simpul ber-outdegree 0</li><li>Redundant Connection (II): konsep membedakan kasus 2-parent vs siklus pada graf berarah</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Simpul aman (safe node) pada graf berarah adalah simpul yang setiap kemungkinan lintasannya berakhir pada simpul terminal dalam jumlah langkah berhingga (tidak masuk ke dalam siklus atau menuju siklus).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Dengan DFS 3-warna pada 8.C: ubah return menjadi Boolean 'apakah simpul ini aman?'. Jika state[v] == 1 atau tidak aman, return False (biarkan state[u] tetap 1). Hanya jika semua tetangga aman, set state[u] = 2 dan return True.</p>
<h4>Contoh &amp; latihan</h4>
<p>Graf: 0→1, 1→2, 2→0, 1→3 (3 terminal). dfs(3) aman (state=2). dfs(0)→1→2→0(state 1, tidak aman) sehingga 2, 1, dan 0 tetap berstatus 1 (tidak aman). Hanya [3] yang aman. Kompleksitas O(V + E). Latihan: Jika simpul 1 memiliki sisi keluar ke terminal 3 dan ke siklus 2→1, apakah simpul 1 termasuk safe node?</p>
<h4>Batas Cakupan</h4>
<p>Untuk Redundant Connection pada graf tak berarah, implementasi efisien menggunakan DSU dibahas di Bab 11; di sini fokus pada intuisi siklus graf berarah.</p>
<h4>Keterkaitan</h4>
<p>Menutup Bab 8 dengan memperluas status 3-warna dari 8.C untuk simpul aman dan menjadi jembatan ke ketergantungan DAG di Bab 9. Sumber: Laaksonen, Competitive Programmer's Handbook (2018) §16.1; Cormen dkk., Intro. Algorithms Ed. 4 (2022) §20.4.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap simpul yang punya satu jalur keluar ke terminal pasti aman padahal jalur lainnya mengarah ke siklus, atau lupa mengurutkan daftar simpul aman secara menaik.</p>
</details>
</details>
<details>
<summary><h2>Bab 9: Topological Sort & Graf Ketergantungan</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengupas pola ketergantungan tugas (DAG) dengan fokus utama pada Kahn's Algorithm (BFS indegree) dan variasi urutan leksikografis, penjadwalan paralel, serta lintasan Eulerian.</p>
<details>
<summary><h3>A. Course Schedule I & II: Kahn's Algorithm (BFS Indegree)</h3></summary>
<p><strong>Catatan:</strong> Kahn's Algorithm lebih disukai di wawancara dibanding DFS post-order karena sekaligus mendeteksi siklus dan mudah diperluas ke jadwal paralel.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menguasai template Kahn's Algorithm untuk menentukan kelayakan penyelesaian tugas (Course Schedule I) sekaligus menghasilkan urutan eksekusi valid (Course Schedule II).</p>
<h4>Poin bahasan</h4>
<ul><li>Konversi pasangan prasyarat [a, b] (ambil b sebelum a) menjadi sisi b → a</li><li>Menghitung array indegree[0..n-1] dan memasukkan semua simpul ber-indegree 0 ke deque</li><li>Pengurangan indegree tetangga dan penambahan ke queue saat indegree == 0</li><li>Syarat validitas: len(order) == numCourses (jika kurang, terdapat siklus)</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Topological sort pada Directed Acyclic Graph (DAG) G = (V, E) adalah pengurutan linear simpul sehingga untuk setiap sisi berarah (u, v) ∈ E, u muncul sebelum v.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Inisialisasi queue = [i for i in range(n) if indegree[i] == 0]. Saat pop u: append u ke order; untuk tiap v ∈ adj[u], indegree[v] -= 1, jika indegree[v] == 0 masukkan v ke queue. Hasil valid jika len(order) == n.</p>
<h4>Contoh &amp; latihan</h4>
<p>numCourses=4, prereq=[[1,0],[2,0],[3,1],[3,2]]. Indegree: [0,1,1,2]. Queue awal [0]. Pop 0 → order=[0], indegree[1]=0, indegree[2]=0, queue=[1,2]. Pop 1 → order=[0,1], indegree[3]=1. Pop 2 → order=[0,1,2], indegree[3]=0, queue=[3]. Pop 3 → order=[0,1,2,3]. Panjang 4 == 4 (valid). Waktu O(V + E). Latihan: Pada prasyarat [[1,0],[0,1]] untuk 2 kursus, berapa isi array indegree awal dan panjang order yang dihasilkan Kahn?</p>
<h4>Batas Cakupan</h4>
<p>Khusus DAG atau deteksi siklus ketergantungan; jika graf memiliki bobot lintasan terpanjang pada DAG lihat subbab 9.D.</p>
<h4>Keterkaitan</h4>
<p>Mengubah deteksi siklus graf berarah di 8.C menjadi pengurutan topologi BFS indegree sebagai dasar seluruh variasi pada 9.B–9.D. Sumber: Cormen dkk., Intro. Algorithms Ed. 4 (2022) §20.4; McDowell, Cracking the Coding Interview Ed. 6 (2015) §4.7.</p>
<h4>Kesalahan umum</h4>
<p>Terbalik membangun arah sisi ([a, b] berarti b → a, bukan a → b), atau lupa mengembalikan array kosong [] saat siklus terdeteksi di Course Schedule II.</p>
</details>
<details>
<summary><h3>B. Alien Dictionary: Membangun Graf dari Perbandingan Leksikografis</h3></summary>
<p><strong>Catatan:</strong> Soal klasik yang menggabungkan pemodelan graf dari kata-kata terurut dengan Topological Sort dan deteksi kasus tepi prefiks.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mengekstrak aturan urutan karakter dari daftar kata terurut bahasa asing dan menyusun alfabet valid dengan Kahn's Algorithm.</p>
<h4>Poin bahasan</h4>
<ul><li>Inisialisasi indegree untuk semua karakter unik yang muncul pada seluruh kata</li><li>Membandingkan pasangan kata bersebelahan (w1, w2) pada karakter berbeda pertama saja</li><li>Edge case prefiks ilegal: len(w1) &gt; len(w2) dan w1.startswith(w2) → langsung return ''</li><li>Menghindari sisi ganda menggunakan set pada adjacency list agar indegree tidak berlebih</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Untuk dua string w1 &lt; w2 secara leksikografis, karakter pembeda pertama pada indeks i menghasilkan sisi berarah w1[i] → w2[i].</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk i dari 0 ke len(words)-2: ambil w1, w2. Jika len(w1) &gt; len(w2) dan w1[:len(w2)] == w2, return ''. Cari j pertama di mana w1[j] ≠ w2[j]: jika w2[j] ∉ adj[w1[j]], tambah sisi dan naikkan indegree[w2[j]], lalu break.</p>
<h4>Contoh &amp; latihan</h4>
<p>words = ['wrt','wrf','er','ett','rftt']. Pasangan (wrt, wrf) → t→f; (wrf, er) → w→e; (er, ett) → r→t; (ett, rftt) → e→r. Graf: w→e→r→t→f. Kahn menghasilkan 'wertf'. Jika ada ['abc','ab'], prefiks ilegal langsung return ''. Waktu O(C) dengan C total karakter. Latihan: Mengapa daftar kata ['abc', 'ab'] pada Alien Dictionary harus langsung mengembalikan string kosong ''?</p>
<h4>Batas Cakupan</h4>
<p>Mengembalikan salah satu urutan alfabet valid; jika diminta urutan terkecil secara leksikografis, ganti deque dengan min-heap.</p>
<h4>Keterkaitan</h4>
<p>Menerapkan template Kahn dari 9.A pada ekstraksi aturan leksikografis, lalu dibandingkan dengan pengupasan daun tak berarah di 9.C. Sumber: Laaksonen, Competitive Programmer's Handbook (2018) §16.1; Aziz dkk., Elements of Programming Interviews in Python (2016) §18.4.</p>
<h4>Kesalahan umum</h4>
<p>Lupa mengecek kasus prefiks ['abc', 'ab'], lupa break setelah karakter berbeda pertama ditemukan, atau memasukkan karakter yang sama ke adj berkali-kali.</p>
</details>
<details>
<summary><h3>C. Minimum Height Trees: Leaf-Trimming (Topological Peel pada Pohon)</h3></summary>
<p><strong>Catatan:</strong> Menemukan pusat pohon (centroid jarak) dengan memangkas daun lapis demi lapis dari luar ke dalam.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menghitung semua simpul akar yang meminimalkan tinggi pohon tak berarah menggunakan analogi Kahn's Algorithm pada derajat simpul.</p>
<h4>Poin bahasan</h4>
<ul><li>Properti teorema pohon: maksimal hanya ada 1 atau 2 akar Minimum Height Tree (pusat lintasan terpanjang)</li><li>Inisialisasi leaves dengan semua simpul berderajat degree == 1</li><li>Pemangkasan serentak per lapisan selama sisa simpul remaining &gt; 2</li><li>Kasus tepi n == 1 (tidak ada sisi) langsung mengembalikan [0]</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Pusat graf pohon adalah himpunan simpul dengan eksentrisitas (jarak maksimum ke simpul lain) terkecil, yang selalu berjumlah 1 (diameter genap) atau 2 (diameter ganjil).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Jika n ≤ 2, return list(range(n)). Masukkan simpul dengan degree[i] == 1 ke leaves. Selama remaining &gt; 2: remaining -= len(leaves); untuk tiap daun, kurangi degree tetangganya; jika degree tetangga == 1, masukkan ke new_leaves.</p>
<h4>Contoh &amp; latihan</h4>
<p>n=6, sisi [[3,0],[3,1],[3,2],[3,4],[5,4]]. Daun awal: [0,1,2,5], remaining=6. Pangkas 4 daun → remaining=2, derajat simpul 3 turun dari 4 ke 1 dan simpul 4 turun dari 2 ke 1. new_leaves=[3,4]. Karena remaining == 2, loop berhenti, hasil [3, 4]. Waktu O(V). Latihan: Pada pohon garis lurus 0–1–2–3–4 (5 simpul), simpul mana yang tersisa sebagai akar Minimum Height Tree?</p>
<h4>Batas Cakupan</h4>
<p>Hanya berlaku untuk graf pohon asiklik terhubung; graf umum memerlukan penghitungan jarak All-Pairs atau Rerooting DP.</p>
<h4>Keterkaitan</h4>
<p>Mengadaptasi ide penghapusan derajat-1 dari Kahn 9.A ke graf pohon tak berarah sebelum kembali ke penjadwalan DAG paralel di 9.D. Sumber: Laaksonen, Competitive Programmer's Handbook (2018) §14.2; Sedgewick & Wayne, Algorithms Ed. 4 (2011) §4.1.</p>
<h4>Kesalahan umum</h4>
<p>Menggunakan batas remaining &gt; 1 (sehingga membuang salah satu dari 2 pusat valid), atau lupa menangani kasus n == 1 di mana simpul 0 memiliki derajat 0.</p>
</details>
<details>
<summary><h3>D. Parallel Courses & Longest Path in DAG (Level-by-Level Kahn)</h3></summary>
<p><strong>Catatan:</strong> Menghitung waktu minimum penyelesaian proyek ketika tugas independen dapat dikerjakan bersamaan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Memodifikasi Kahn's Algorithm untuk menghitung jumlah semester minimum (Parallel Courses I) atau total waktu dengan bobot durasi simpul (Parallel Courses III).</p>
<h4>Poin bahasan</h4>
<ul><li>Parallel Courses I: menghitung jumlah gelombang BFS level-by-level pada Kahn</li><li>Parallel Courses III: setiap mata kuliah memiliki durasi time[i], butuh dist[v] = max(dist[v], dist[u] + time[v])</li><li>Perbedaan BFS level serentak vs propagasi waktu maksimum pada DAG</li><li>Deteksi impossible (-1) bila jumlah simpul terproses &lt; n</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Jalur kritis (critical path) pada DAG berbobot simpul adalah lintasan berarah dengan jumlah bobot simpul terbesar dari simpul sumber ke setiap simpul.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Parallel Courses III: inisialisasi finish[i] = time[i] untuk simpul ber-indegree 0. Saat memproses u → v: finish[v] = max(finish[v], finish[u] + time[v]); kurangi indegree[v], enqueue jika 0. Jawaban akhir = max(finish).</p>
<h4>Contoh &amp; latihan</h4>
<p>3 kursus, time=[3,2,5], relasi 1→3, 2→3. Awal: finish=[3,2,0], queue=[1,2]. Pop 1: finish[3]=max(0, 3+5)=8. Pop 2: finish[3]=max(8, 2+5)=8, indegree[3]=0. Pop 3. Total waktu minimum = max([3,2,8]) = 8 bulan. Kompleksitas O(V + E). Latihan: Jika kursus A (3 bulan) dan B (5 bulan) sama-sama prasyarat kursus C (2 bulan), berapa waktu minimum menyelesaikan C?</p>
<h4>Batas Cakupan</h4>
<p>Khusus penjadwalan tanpa batas jumlah kursus per semester; batasan k kursus per semester (Parallel Courses II) memerlukan Bitmask DP (Buku 24).</p>
<h4>Keterkaitan</h4>
<p>Memperluas Kahn level-by-level dari 9.A untuk menghitung durasi jalur kritis DAG, sebelum menutup Bab 9 dengan lintasan sisi di 9.E. Sumber: Cormen dkk., Intro. Algorithms Ed. 4 (2022) §22.2; Laaksonen, Competitive Programmer's Handbook (2018) §16.2.</p>
<h4>Kesalahan umum</h4>
<p>Menggunakan penjumlahan level BFS biasa saat tiap kursus memiliki durasi berbeda, atau lupa menyertakan durasi simpul sumber saat inisialisasi.</p>
</details>
<details>
<summary><h3>E. Reconstruct Itinerary: Algoritma Hierholzer (Eulerian Path Urutan Leksikografis)</h3></summary>
<p><strong>Catatan:</strong> Berbeda dengan penelusuran simpul biasa, lintasan Eulerian mengunjungi setiap SISI tepat satu kali dan menyusun rute dari belakang (post-order).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menyusun rute penerbangan lengkap yang melewati seluruh tiket tepat satu kali dengan urutan leksikografis terkecil menggunakan Algoritma Hierholzer.</p>
<h4>Poin bahasan</h4>
<ul><li>Perbedaan Hamiltonian Path (kunjungi tiap simpul) vs Eulerian Path (lewati tiap sisi)</li><li>Mengurutkan daftar tujuan per bandara secara terbalik (descending) agar pop() memakan O(1)</li><li>Post-order append ke route saat semua sisi keluar dari simpul sudah habis terpakai</li><li>Pembalikan array route[::-1] di akhir untuk mendapatkan urutan perjalanan sesungguhnya</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Lintasan Eulerian pada multigraf berarah adalah lintasan yang menggunakan setiap sisi berarah tepat satu kali, yang dijamin ada jika selisih outdegree dan indegree memenuhi syarat Euler.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Urutkan adj[u] secara menurun (atau gunakan min-heap). dfs(u): selama adj[u] tidak kosong, v = adj[u].pop(), dfs(v); route.append(u). Panggil dfs('JFK') lalu kembalikan route[::-1].</p>
<h4>Contoh &amp; latihan</h4>
<p>Tiket: JFK→KUL, JFK→NRT, NRT→JFK. Urutkan adj['JFK'] secara menurun: ['NRT', 'KUL'], sehingga pop() mengambil 'KUL' (terkecil secara leksikografis) lebih dulu. Dari KUL jalan buntu → route=['KUL'], lalu kembali ke JFK, pop 'NRT' → 'JFK' → buntu, append 'JFK','NRT','JFK'. Dibalik: ['JFK','NRT','JFK','KUL']. Kompleksitas O(E log E). Latihan: Mengapa algoritma Hierholzer menambahkan simpul ke route pada fase post-order lalu membalik hasilnya di akhir?</p>
<h4>Batas Cakupan</h4>
<p>Mengasumsikan minimal satu itinerary valid selalu ada sesuai kontrak soal; tidak membahas Chinese Postman Problem.</p>
<h4>Keterkaitan</h4>
<p>Menutup Bab 9 dengan melengkapi pengurutan simpul (9.A–9.D) melalui pengurutan sisi Eulerian, sebelum masuk ke jalur terpendek Bab 10. Sumber: Laaksonen, Competitive Programmer's Handbook (2018) §19.1–§19.2; Sedgewick & Wayne, Algorithms Ed. 4 (2011) §4.2.</p>
<h4>Kesalahan umum</h4>
<p>Menggunakan backtracking biasa lalu berhenti di jalan buntu (seperti JFK→KUL pada contoh) tanpa post-order Hierholzer sehingga terkena TLE pada graf dengan banyak siklus.</p>
</details>
</details>
<details>
<summary><h2>Bab 10: Jalur Terpendek Wawancara & State-Space BFS</h2></summary>
<p><strong>Catatan:</strong> Bab ini memfokuskan implementasi pola jalur terpendek praktis yang paling sering ditanyakan di wawancara: transformasi state tanpa bobot (BFS), Dijkstra dengan heap, Bellman-Ford terbatas K langkah, dan optimasi bobot grid.</p>
<details>
<summary><h3>A. Word Ladder I & II serta Bidirectional BFS</h3></summary>
<p><strong>Catatan:</strong> Mengubah string huruf demi huruf memodelkan graf state implisit; Bidirectional BFS memangkas ruang pencarian secara drastis.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menyelesaikan transformasi kata terpendek dengan BFS pola wildcard dan mempercepatnya menggunakan Bidirectional BFS dari dua ujung.</p>
<h4>Poin bahasan</h4>
<ul><li>Pembangunan graf implisit dengan pola wildcard (misal 'h*t' untuk 'hot', 'hit')</li><li>Menghitung panjang transformasi vs mengumpulkan seluruh jalur terpendek (Word Ladder II)</li><li>Prinsip Bidirectional BFS: selalu ekspansi himpunan (frontier) yang ukurannya lebih kecil</li><li>Pemangkasan waktu dari O(b^d) menjadi O(b^(d/2)) pada wawancara tingkat lanjut</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Bidirectional BFS menjalankan pencarian serentak dari simpul awal (beginSet) dan simpul tujuan (endSet), dan berhenti seketika kedua frontier beririsan.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pada tiap langkah Bidirectional BFS: jika len(beginSet) &gt; len(endSet), tukar keduanya. Bangun nextSet dari semua mutasi 1 huruf yang ada di wordSet; jika kata baru ∈ endSet, kembalikan steps + 1. Hapus kata yang sudah dikunjungi dari wordSet.</p>
<h4>Contoh &amp; latihan</h4>
<p>begin='hit', end='cog', wordList=['hot','dot','dog','lot','log','cog']. BFS standar memeriksa hingga semua kata di level 4. Bidirectional: level 1 dari 'hit'→{'hot'}, dari 'cog'→{'dog','log'}. Selanjutnya ekspansi 'hot'→{'dot','lot'}, lalu dari {'dog','log'} bertemu 'dot'/'lot' di langkah 5. Waktu O(M²·N) dengan M panjang kata, N jumlah kata. Latihan: Jika begin='hot', end='dog', dan wordList=['hot','dot'], apa yang harus dikembalikan Word Ladder dan mengapa?</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada Word Ladder I & II sebagai state-space BFS; analisis teori graf umum tidak diulang dari Buku 11.</p>
<h4>Keterkaitan</h4>
<p>Memperluas BFS tanpa bobot dari Bab 7–8 ke ruang kata implisit dua arah sebagai pengantar state-space BFS pada 10.B. Sumber: McDowell, Cracking the Coding Interview Ed. 6 (2015) §17.22; Aziz dkk., Elements of Programming Interviews in Python (2016) §18.7.</p>
<h4>Kesalahan umum</h4>
<p>Lupa mengecek apakah endWord ada di wordList sejak awal, atau membandingkan semua pasangan kata O(N²·M) alih-alih mutasi 26 huruf O(26·M·N).</p>
</details>
<details>
<summary><h3>B. State-Space BFS: Open the Lock & Minimum Genetic Mutation</h3></summary>
<p><strong>Catatan:</strong> State bukan sekadar koordinat (r, c), melainkan string kombinasi atau tuple status dengan halangan (deadends).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Memodelkan ruang keadaan kombinatorial sebagai graf berjarak seragam dan menelusurinya dengan BFS beserta filter deadends.</p>
<h4>Poin bahasan</h4>
<ul><li>Generasi tetangga 4-roda kunci ('0000') dengan aritmetika modulo: (digit ± 1) % 10</li><li>Konversi deadends ke set untuk pengecekan O(1) dan menangani kasus '0000' ∈ deadends</li><li>Minimum Genetic Mutation: panjang 8 dengan 4 pilihan nukleotida {'A','C','G','T'}</li><li>Pola tuple state (posisi, bitmask_kunci) untuk soal labirin berkunci</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Graf ruang keadaan (state-space graph) memiliki simpul berupa konfigurasi sistem dan sisi berupa transisi aksi tunggal berbiaya 1.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk Open the Lock: dari string s, untuk indeks i ∈ {0..3}, hasilkan d = int(s[i]) dan dua cabang ((d+1)%10) serta ((d-1)%10). Masukkan ke queue jika belum ada di visited ∪ deadends.</p>
<h4>Contoh &amp; latihan</h4>
<p>Target '0202', deadends=['0201','0101','0102','1212','2002']. Dari '0000'→'0100'→'0200'→'0201'(diblokir!) atau '0000'→'1000'→'1100'→'1200'→'1202'→'0202' (6 putaran). Ruang total 10^4 = 10.000 state, waktu O(10^4). Latihan: Pada Open the Lock dengan target '0000' dan deadends=['8888'], berapa jumlah putaran minimum yang dikembalikan?</p>
<h4>Batas Cakupan</h4>
<p>Khusus biaya transisi seragam (unweighted); bila biaya antar-state berbeda atau ada heuristik, gunakan Dijkstra atau A* (Buku 11).</p>
<h4>Keterkaitan</h4>
<p>Menerapkan pola BFS state-space dari 10.A ke kombinasi kunci/gen dengan deadends sebelum beralih ke graf berbobot Dijkstra di 10.C. Sumber: Laaksonen, Competitive Programmer's Handbook (2018) §12.2; Skiena, Algorithm Design Manual Ed. 3 (2020) §7.6.</p>
<h4>Kesalahan umum</h4>
<p>Lupa mengembalikan -1 langsung jika start '0000' sendiri ada di deadends, atau lupa mengembalikan 0 jika start == target.</p>
</details>
<details>
<summary><h3>C. Network Delay Time: Implementasi Ringkas Dijkstra dengan Priority Queue</h3></summary>
<p><strong>Catatan:</strong> Template Dijkstra 20 baris dengan heapq Python wajib dikuasai di luar kepala untuk graf berbobot non-negatif.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mengimplementasikan algoritma Dijkstra menggunakan min-heap untuk menghitung waktu tempuh maksimum dari satu sumber ke seluruh simpul jaringan.</p>
<h4>Poin bahasan</h4>
<ul><li>Struktur min-heap menyimpan pasangan (jarak_saat_ini, simpul)</li><li>Lazy deletion: lewati entri yang di-pop jika jarak_saat_ini &gt; dist[u]</li><li>Relaksasi sisi: jika dist[u] + w &lt; dist[v], perbarui dist[v] dan push ke heap</li><li>Menghitung max(dist.values()) serta mendeteksi simpul tak terjangkau (-1)</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Algoritma Dijkstra menemukan jarak terpendek dari sumber s ke semua simpul pada graf berarah berbobot non-negatif (w ≥ 0) secara serakah melalui simpul berjarak tentatif terkecil.</p>
<h4>Rumus &amp; prosedur</h4>
<p>dist = {i: inf}, dist[k] = 0, pq = [(0, k)]. Saat pop (d, u): jika d &gt; dist[u] continue; untuk tiap (v, w) ∈ adj[u], jika d + w &lt; dist[v]: dist[v] = d + w, heappush(pq, (dist[v], v)). Hasil = max(dist) jika semua &lt; inf.</p>
<h4>Contoh &amp; latihan</h4>
<p>n=4, k=2, times=[[2,1,1],[2,3,1],[3,4,1]]. Awal pq=[(0,2)]. Pop (0,2) → dist[1]=1, dist[3]=1. Pop (1,1). Pop (1,3) → dist[4]=2. Pop (2,4). Total sinyal mencapai semua simpul = max(1,0,1,2) = 2. Kompleksitas O((V + E) log V). Latihan: Mengapa pada Dijkstra standar kita memakai lazy deletion (d &gt; dist[u]) alih-alih menandai visited saat push ke heap?</p>
<h4>Batas Cakupan</h4>
<p>Tidak berlaku bila ada bobot sisi negatif atau batasan tepat K pemberhentian (lihat 10.D).</p>
<h4>Keterkaitan</h4>
<p>Mengganti deque pada BFS 10.A–10.B menjadi min-heap untuk bobot non-negatif, sebagai dasar kendala K-stops di 10.D. Sumber: Cormen dkk., Intro. Algorithms Ed. 4 (2022) §22.3; Aziz dkk., Elements of Programming Interviews in Python (2016) §18.9.</p>
<h4>Kesalahan umum</h4>
<p>Memakai visited boolean dan memblokir simpul saat push (mengakibatkan jalur lebih pendek gagal masuk heap), atau lupa memeriksa apakah semua N simpul sudah tercapai.</p>
</details>
<details>
<summary><h3>D. Cheapest Flights Within K Stops: Bellman-Ford Terbatas & State Dijkstra</h3></summary>
<p><strong>Catatan:</strong> Batasan 'maksimal K pemberhentian' membuat jalur termurah secara global bisa tidak valid jika melewati terlalu banyak sisi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menyelesaikan pencarian jalur termurah dengan kendala jumlah sisi ≤ K + 1 menggunakan Bellman-Ford K+1 iterasi serta membandingkannya dengan State Dijkstra.</p>
<h4>Poin bahasan</h4>
<ul><li>Mengapa Dijkstra standar gagal: jalur lebih mahal namun lebih sedikit stop bisa dibutuhkan nanti</li><li>Bellman-Ford terbatas: tepat K + 1 iterasi dengan salinan array temp_dist = dist[:]</li><li>Alasan wajib menyalin dist sebelum relaksasi tiap iterasi agar jalur tidak melompat &gt; 1 sisi</li><li>Alternatif State Dijkstra dengan melacak stops[u] minimum yang pernah mengunjungi u</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Masalah K-stops membatasi panjang lintasan dalam jumlah sisi |E_path| ≤ K + 1 sambil meminimalkan total bobot sisi.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Bellman-Ford: dist = [inf]*n, dist[src] = 0. Ulangi K + 1 kali: tmp = dist[:]; untuk tiap (u, v, w) ∈ flights, jika dist[u] ≠ inf dan dist[u] + w &lt; tmp[v], set tmp[v] = dist[u] + w; lalu dist = tmp.</p>
<h4>Contoh &amp; latihan</h4>
<p>flights=[[0,1,100],[1,2,100],[0,2,500]], src=0, dst=2, K=0 (maks 1 sisi). Iterasi 1 (K+1=1): tmp[1]=100, tmp[2]=500. Karena hanya 1 iterasi, rute 0→1→2 (biaya 200, 1 stop) tidak terpakai; hasil = 500. Kompleksitas O(K · E). Latihan: Pada Cheapest Flights Within K Stops, apa akibatnya jika relaksasi dilakukan langsung ke array dist tanpa salinan tmp?</p>
<h4>Batas Cakupan</h4>
<p>Berlaku untuk kendala jumlah hop/stop kecil; untuk batasan waktu atau bahan bakar kontinu diperlukan DP pada graf atau SPFA.</p>
<h4>Keterkaitan</h4>
<p>Menunjukkan batas algoritma serakah Dijkstra 10.C saat ada kendala hop K, lalu melengkapinya dengan minimax grid di 10.E. Sumber: Cormen dkk., Intro. Algorithms Ed. 4 (2022) §22.1; Laaksonen, Competitive Programmer's Handbook (2018) §13.1.</p>
<h4>Kesalahan umum</h4>
<p>Melakukan relaksasi langsung pada array dist (tanpa salinan tmp) sehingga satu iterasi dapat merambat beberapa sisi sekaligus dan melanggar batas K stops.</p>
</details>
<details>
<summary><h3>E. Swim in Rising Water & Path With Minimum Effort (Dijkstra pada Grid vs Binary Search)</h3></summary>
<p><strong>Catatan:</strong> Fungsi biaya jalur di sini bukan penjumlahan bobot, melainkan nilai maksimum di sepanjang lintasan (bottleneck path).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Memodifikasi fungsi relaksasi Dijkstra untuk masalah minimax pada grid 2D dan membandingkannya dengan pendekatan Binary Search + BFS.</p>
<h4>Poin bahasan</h4>
<ul><li>Path With Minimum Effort: biaya langkah = |heights[r][c] - heights[nr][nc]|, fungsi biaya = max sepanjang jalur</li><li>Swim in Rising Water: biaya masuk sel (nr, nc) adalah max(waktu_saat_ini, grid[nr][nc])</li><li>Mengapa properti serakah Dijkstra tetap valid untuk fungsi monoton max(...)</li><li>Alternatif Binary Search pada jawaban [0..max_diff] + BFS/DFS O(R·C log M)</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Jalur minimax (bottleneck shortest path) meminimalkan nilai maksimum bobot sisi atau ketinggian simpul di sepanjang lintasan dari (0,0) ke (R-1, C-1).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Dijkstra Grid: pq = [(0, 0, 0)] untuk (effort, r, c). Tetangga (nr, nc) memiliki new_effort = max(effort, abs(H[r][c] - H[nr][nc])). Perbarui jika new_effort &lt; dist[nr][nc]. Hentikan segera saat (r, c) == (R-1, C-1).</p>
<h4>Contoh &amp; latihan</h4>
<p>Effort 3×3: [[1,2,2],[3,8,2],[5,3,5]]. Jalur 1→2→2→2→5 memiliki effort maksimum |2-5| = 3. Sebaliknya, jalur 1→3→5→3→5 memiliki selisih berurutan |1-3|=2, |3-5|=2, |5-3|=2, |3-5|=2 sehingga effort maksimumnya hanya 2. Kompleksitas Dijkstra O(R·C log(R·C)). Latihan: Pada Path With Minimum Effort grid 2×2 [[1,3],[2,5]], tentukan jalur dengan effort maksimum terkecil.</p>
<h4>Batas Cakupan</h4>
<p>Terbatas pada biaya jalur yang bersifat monoton naik (seperti sum atau max); tidak berlaku untuk fungsi non-monoton.</p>
<h4>Keterkaitan</h4>
<p>Menutup Bab 10 dengan memadukan Dijkstra 10.C pada grid Bab 7, sebelum beralih ke konektivitas dinamis DSU pada Bab 11. Sumber: Sedgewick & Wayne, Algorithms Ed. 4 (2011) §4.4; Laaksonen, Competitive Programmer's Handbook (2018) §13.2.</p>
<h4>Kesalahan umum</h4>
<p>Menjumlahkan selisih ketinggian alih-alih mengambil max, atau menghentikan algoritma saat sel tujuan pertama kali di-push ke heap (harus berhenti saat di-pop).</p>
</details>
</details>
<details>
<summary><h2>Bab 11: Union-Find (DSU) & MST Praktis di Wawancara</h2></summary>
<p><strong>Catatan:</strong> Bab ini membekali kandidat dengan template Disjoint Set Union (DSU) super ringkas dan penggunaannya pada penggabungan akun, rasio pembagian, dan Minimum Spanning Tree.</p>
<details>
<summary><h3>A. Template Disjoint Set Union (DSU) 15 Baris: Path Compression & Union by Rank</h3></summary>
<p><strong>Catatan:</strong> Implementasi DSU yang bersih dan cepat ditulis dalam wawancara langsung tanpa bug.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menguasai struktur kelas DSU beserta optimasi path compression dan union by rank/size yang mencapai kompleksitas waktu hampir konstan.</p>
<h4>Poin bahasan</h4>
<ul><li>Inisialisasi parent[i] = i dan rank[i] = 1 (atau size[i] = 1) untuk n elemen</li><li>Fungsi find(x) dengan path compression: if parent[x] != x: parent[x] = find(parent[x])</li><li>Fungsi union(x, y) mengembalikan Boolean apakah penggabungan baru terjadi</li><li>Pelacakan jumlah komponen terhubung (components -= 1 setiap union berhasil)</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Disjoint Set Union (DSU) mengelola partisi himpunan saling lepas dengan operasi Find(x) untuk mencari wakil himpunan dan Union(x, y) untuk menggabungkan dua himpunan dalam waktu amortized O(α(N)).</p>
<h4>Rumus &amp; prosedur</h4>
<p>find(x): jika p[x] ≠ x, set p[x] = find(p[x]); return p[x]. union(x, y): rx, ry = find(x), find(y); jika rx == ry return False; gabungkan pohon ber-rank lebih kecil ke yang lebih besar; naikkan rank jika sama; return True.</p>
<h4>Contoh &amp; latihan</h4>
<p>n=4: p=[0,1,2,3]. union(0,1)→p[1]=0; union(2,3)→p[3]=2; union(1,3)→find(1)=0, find(3)=2, p[2]=0. Panggilan find(3) memampatkan p[3]=0 langsung ke akar. Kompleksitas O(α(N)) ≈ O(1) per operasi. Latihan: Jika union(2, 3) sudah pernah dilakukan sebelumnya, apa nilai Boolean yang dikembalikan panggilan union(2, 3) kedua?</p>
<h4>Batas Cakupan</h4>
<p>Hanya mendukung penggabungan dinamis (incremental); tidak mendukung penghapusan sisi (dynamic connectivity deletion) secara langsung.</p>
<h4>Keterkaitan</h4>
<p>Membuka Bab 11 dengan struktur DSU ringkas yang langsung diaplikasikan untuk deteksi siklus dan validasi pohon pada 11.B. Sumber: Cormen dkk., Intro. Algorithms Ed. 4 (2022) §19.1–§19.3; Sedgewick & Wayne, Algorithms Ed. 4 (2011) §1.5.</p>
<h4>Kesalahan umum</h4>
<p>Menggunakan p[x] langsung tanpa memanggil find(x) saat membandingkan dua simpul, atau lupa mengembalikan nilai Boolean di union() padahal dibutuhkan untuk deteksi siklus.</p>
</details>
<details>
<summary><h3>B. Connected Components, Graph Valid Tree, & Redundant Connection</h3></summary>
<p><strong>Catatan:</strong> Tiga soal dasar graf tak berarah yang sering jauh lebih ringkas diselesaikan dengan DSU dibandingkan DFS.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Memanfaatkan sifat pengembalian Boolean pada fungsi union(u, v) untuk memvalidasi pohon dan menemukan sisi pembentuk siklus.</p>
<h4>Poin bahasan</h4>
<ul><li>Number of Connected Components: mulai count = n, kurangi 1 tiap union() sukses</li><li>Graph Valid Tree: dua syarat mutlak, yakni len(edges) == n - 1 dan seluruh union sukses (bebas siklus)</li><li>Redundant Connection: sisi (u, v) pertama yang membuat union(u, v) mengembalikan False</li><li>Perbandingan DSU O(E · α(V)) vs DFS O(V + E) saat sisi datang sebagai stream</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Sebuah graf tak berarah dengan N simpul adalah pohon yang sah jika dan hanya jika memiliki tepat N - 1 sisi dan bebas dari siklus (atau terhubung penuh).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Valid Tree: jika len(edges) ≠ n - 1 langsung return False. Lakukan union(u, v) untuk semua sisi; jika ada yang return False (siklus), return False. Akhirnya return True.</p>
<h4>Contoh &amp; latihan</h4>
<p>Redundant Connection pada [[1,2],[1,3],[2,3]]: union(1,2)→True, union(1,3)→True, union(2,3)→find(2)==find(3)==1 sehingga return False → jawaban [2, 3]. Kompleksitas O(N · α(N)). Latihan: Diberikan n=4 dan edges=[[0,1],[2,3]], apakah graf ini merupakan pohon yang sah? Jelaskan alasannya.</p>
<h4>Batas Cakupan</h4>
<p>Untuk graf tak berarah; Redundant Connection II (graf berarah) memerlukan pengecekan indegree=2 dan DFS/DSU terpisah (lihat Bab 8).</p>
<h4>Keterkaitan</h4>
<p>Mengaplikasikan template 11.A sebagai alternatif ringkas DFS parent pada 8.B sebelum memperluasnya ke pemetaan Hash Map di 11.C. Sumber: Sedgewick & Wayne, Algorithms Ed. 4 (2011) §1.5; Laaksonen, Competitive Programmer's Handbook (2018) §15.2.</p>
<h4>Kesalahan umum</h4>
<p>Pada Graph Valid Tree, lupa mengecek len(edges) == n - 1 sehingga graf ber-komponen ganda tanpa siklus lolos sebagai pohon.</p>
</details>
<details>
<summary><h3>C. Accounts Merge: Pemetaan Hash Map ke DSU</h3></summary>
<p><strong>Catatan:</strong> Soal klasik yang memetakan entitas dunia nyata (alamat email) ke indeks akun numerik agar dapat digabung oleh DSU.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mengelompokkan daftar akun pengguna berdasarkan kesamaan alamat email menggunakan kombinasi Hash Map dan DSU.</p>
<h4>Poin bahasan</h4>
<ul><li>Pemetaan email_to_acc_id[email] = i untuk menemukan dua akun yang berbagi email</li><li>Memanggil union(i, email_to_acc_id[email]) ketika email sudah pernah terlihat</li><li>Mengelompokkan semua email berdasarkan akar find(i) ke dalam merged_emails[root]</li><li>Mengurutkan email tiap grup secara leksikografis dan menyematkan nama akun dari accounts[root][0]</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Relasi ekuivalensi akun: dua akun a_i dan a_j tergabung dalam komponen pengguna yang sama jika terdapat rantai akun yang berbagi minimal satu alamat email.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk setiap akun i dan email e ∈ accounts[i][1:]: jika e ∈ email_to_id, panggil dsu.union(i, email_to_id[e]); else email_to_id[e] = i. Kemudian kelompokkan tiap e ke root = dsu.find(email_to_id[e]).</p>
<h4>Contoh &amp; latihan</h4>
<p>Akun 0: [John, a@m, b@m], Akun 1: [John, b@m, c@m], Akun 2: [Mary, d@m]. Email b@m menyatukan akun 0 dan 1 via union(1, 0). Hasil pengelompokan akar 0: [John, a@m, b@m, c@m]; akar 2: [Mary, d@m]. Waktu O(N·K log(N·K)) karena sorting. Latihan: Mengapa Accounts Merge menyatukan indeks akun berdasarkan email, bukan berdasarkan kesamaan nama pemilik akun?</p>
<h4>Batas Cakupan</h4>
<p>Mengasumsikan nama pemilik pada email yang beririsan konsisten; jika nama berbeda tetapi email sama, tetap diperlakukan sebagai satu pengguna.</p>
<h4>Keterkaitan</h4>
<p>Memadukan DSU 11.A–11.B dengan pemetaan entitas Hash Map (mirip studi kasus fraud 15.C) menuju Weighted DSU di 11.D. Sumber: McDowell, Cracking the Coding Interview Ed. 6 (2015) §17.7; Aziz dkk., Elements of Programming Interviews in Python (2016) §18.5.</p>
<h4>Kesalahan umum</h4>
<p>Melakukan union berdasarkan nama pengguna (banyak orang bernama sama), atau lupa melakukan find(id) lagi setelah semua union selesai sehingga grup terpecah.</p>
</details>
<details>
<summary><h3>D. Evaluate Division: Weighted Union-Find vs DFS Graf Rasio</h3></summary>
<p><strong>Catatan:</strong> Memperluas DSU dengan menyimpan bobot rasio relatif terhadap parent (Weighted DSU) atau memodelkan graf berbobot timbal-balik.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menyelesaikan kueri rasio variabel (a / b = k) menggunakan Weighted DSU dan membandingkannya dengan graf berarah berbobot DFS.</p>
<h4>Poin bahasan</h4>
<ul><li>Graf berbobot DFS: sisi a→b berbobot k dan b→a berbobot 1/k</li><li>Weighted DSU: menyimpan weight[x] = nilai(x) / nilai(parent[x])</li><li>Pembaruan bobot saat path compression: weight[x] *= weight[old_parent]</li><li>Menjawab kueri (x, y) dalam O(α(V)): jika find(x) == find(y), hasil = weight[x] / weight[y]</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Weighted DSU memperluas parent[x] dengan relasi multiplikatif w[x] = val(x) / val(parent[x]) yang dijaga invarian selama find() dan union().</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pada find(x): jika p[x] ≠ x, simpan orig = p[x], p[x] = find(orig), w[x] *= w[orig]. Pada union(x, y, val): rx, ry = find(x), find(y); jika rx ≠ ry: p[rx] = ry, w[rx] = val · w[y] / w[x].</p>
<h4>Contoh &amp; latihan</h4>
<p>Diketahui a/b = 2.0 dan b/c = 3.0. Setelah union(a,b,2) dan union(b,c,3): p[a]=b, w[a]=2; p[b]=c, w[b]=3. Kueri a/c: find(a) memampatkan p[a]=c dan w[a] = 2·3 = 6; find(c)=c, w[c]=1 → a/c = 6.0. Kompleksitas O((E+Q) α(V)). Latihan: Diketahui a/b = 2.0 dan b/c = 4.0. Dengan Weighted DSU menuju akar c, berapa nilai weight[a] setelah find(a)?</p>
<h4>Batas Cakupan</h4>
<p>Mengasumsikan persamaan konsisten tanpa pembagian nol; untuk jumlah kueri sedikit, DFS graf juga dapat diterima di wawancara.</p>
<h4>Keterkaitan</h4>
<p>Memperluas DSU dasar 11.A dengan penyimpanan bobot rasio sebelum menutup Bab 11 dengan pemilihan MST Prim vs Kruskal pada 11.E. Sumber: Sedgewick & Wayne, Algorithms Ed. 4 (2011) §1.5; Cormen dkk., Intro. Algorithms Ed. 4 (2022) §19.3.</p>
<h4>Kesalahan umum</h4>
<p>Terbalik arah rasio saat mengompresi jalur atau menghitung w[rx] pada union, serta lupa mengembalikan -1.0 bila salah satu variabel tidak pernah muncul di persamaan.</p>
</details>
<details>
<summary><h3>E. Min Cost to Connect All Points: Kruskal vs Prim di Wawancara</h3></summary>
<p><strong>Catatan:</strong> Menghubungkan N titik koordinat 2D dengan jarak Manhattan memerlukan Minimum Spanning Tree pada graf lengkap N(N-1)/2 sisi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Memilih antara algoritma Kruskal (DSU) dan Prim (Min-Heap/Array) untuk graf padat N titik koordinat agar optimal waktu dan memori.</p>
<h4>Poin bahasan</h4>
<ul><li>Graf lengkap N titik memiliki E = O(N²) sisi jarak Manhattan |xi - xj| + |yi - yj|</li><li>Kruskal: membangkitkan semua N(N-1)/2 sisi, urutkan O(N² log N), gabung dengan DSU</li><li>Prim tanpa heap (O(N²) waktu, O(N) memori): array min_dist[i] yang jauh lebih hemat ruang</li><li>Kapan memilih Kruskal (graf jarang) vs Prim (graf padat koordinat 2D)</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Minimum Spanning Tree (MST) menghubungkan seluruh N simpul dengan tepat N - 1 sisi tanpa siklus yang meminimalkan total bobot sisi.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Prim O(N²): min_d = [inf]*n, min_d[0] = 0, in_mst = [False]*n. Ulangi N kali: pilih u belum di MST dengan min_d[u] terkecil; tambahkan min_d[u] ke total; perbarui min_d[v] = min(min_d[v], dist(u,v)) untuk semua v.</p>
<h4>Contoh &amp; latihan</h4>
<p>Titik [(0,0),(2,2),(3,10),(5,2),(7,0)]. Dari (0,0) jarak ke lain [4,13,7,7]. Pilih (2,2) biaya 4. Perbarui jarak ke sisa dari (2,2): (3,10)→9, (5,2)→3, (7,0)→7. Pilih (5,2) biaya 3, lalu (7,0) biaya 4, lalu (3,10) biaya 9. Total MST = 4+3+4+9 = 20. Waktu O(N²). Latihan: Untuk menghubungkan 1.000 titik koordinat 2D, mengapa Prim O(N²) lebih hemat memori daripada Kruskal O(E log E)?</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada pola implementasi wawancara; pembuktian teoretis Cut Property dan Matroid dibahas di Buku 11.</p>
<h4>Keterkaitan</h4>
<p>Menutup Bab 11 dengan merangkum peran DSU dalam Kruskal vs Prim untuk graf padat, sebelum memasuki eksplorasi Backtracking di Bab 12. Sumber: Cormen dkk., Intro. Algorithms Ed. 4 (2022) §21.1–§21.2; Laaksonen, Competitive Programmer's Handbook (2018) §15.1–§15.3.</p>
<h4>Kesalahan umum</h4>
<p>Memakai Kruskal pada N=1000 sehingga mengalokasikan 500.000 tuple sisi yang lambat dan boros memori, padahal Prim O(N²) cukup memakai array berukuran 1000.</p>
</details>
</details>
<details>
<summary><h2>Bab 12: Fondasi Backtracking: Subsets, Permutations, & Combinations</h2></summary>
<p><strong>Catatan:</strong> Bab ini membangun kerangka mental Choose–Explore–Unchoose untuk seluruh soal kombinatorial wawancara, lengkap dengan aturan dedup pada input berduplikat.</p>
<details>
<summary><h3>A. Kerangka Umum Backtracking: Choose–Explore–Unchoose & Pohon Keputusan</h3></summary>
<p><strong>Catatan:</strong> Menggambar pohon keputusan sebelum menulis kode adalah cara tercepat menentukan parameter rekursi dan kondisi berhenti.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Memahami anatomi fungsi backtracking serta perbedaan penyalinan path[:] vs pembagian referensi list pada saat merekam solusi.</p>
<h4>Poin bahasan</h4>
<ul><li>Empat komponen wajib: state saat ini (path), ruang pilihan, base case, dan backtrack (pop)</li><li>Mengapa res.append(path[:]) wajib menyalin list alih-alih res.append(path)</li><li>Pohon keputusan biner (ambil vs lewati) vs cabang berulang (loop for i in range)</li><li>Mengestimasi kompleksitas waktu = jumlah simpul daun × biaya penyalinan per solusi</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Backtracking adalah pencarian DFS pada pohon ruang solusi yang membangun kandidat secara bertahap dan membatalkan langkah terakhir (unchoose) saat cabang selesai dieksplorasi.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pola standar: def backtrack(start, path): if is_goal(path): res.append(path[:]); return; for choice in choices(start): path.append(choice); backtrack(next_start, path); path.pop().</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada [1, 2], pohon keputusan mencatat path=[]: pilih 1 → [1], pilih 2 → [1,2], pop 2 → [1], pop 1 → [], pilih 2 → [2], pop 2 → []. Jika menulis res.append(path) tanpa salinan, seluruh isi res menjadi [[]] di akhir. Kompleksitas O(N · 2^N). Latihan: Apa yang terjadi pada isi array hasil jika kita menulis res.append(path) alih-alih res.append(path[:]) di akhir rekursi?</p>
<h4>Batas Cakupan</h4>
<p>Hanya untuk enumerasi kombinasi/permutasi dasar; pemangkasan kendala dan trie dibahas di Bab 13.</p>
<h4>Keterkaitan</h4>
<p>Membuka Bab 12 dengan kerangka umum Choose–Explore–Unchoose yang menjadi tulang punggung Subsets (12.B) dan Permutations (12.C). Sumber: Laaksonen, Competitive Programmer's Handbook (2018) §5.3; McDowell, Cracking the Coding Interview Ed. 6 (2015) §8.4.</p>
<h4>Kesalahan umum</h4>
<p>Lupa menyalin path (res.append(path) menghasilkan list kosong semua) atau lupa memanggil path.pop() setelah rekursi kembali.</p>
</details>
<details>
<summary><h3>B. Subsets I & II (Power Set dan Deduplikasi dengan Sorting)</h3></summary>
<p><strong>Catatan:</strong> Aturan i &gt; start and nums[i] == nums[i-1] adalah rumus kunci menghindari himpunan bagian kembar pada input yang memiliki angka berulang.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menghasilkan seluruh himpunan bagian unik dari array dengan maupun tanpa elemen duplikat menggunakan pola iterasi indeks start.</p>
<h4>Poin bahasan</h4>
<ul><li>Subsets I: merekam path[:] di setiap simpul pohon rekursi (bukan hanya di daun)</li><li>Subsets II: wajib mengurutkan nums.sort() terlebih dahulu agar duplikat bersebelahan</li><li>Membedakan i &gt; start (lewati saudara kembar di level sama) vs i &gt; 0 (salah, membuang anak)</li><li>Kompleksitas O(N · 2^N) waktu dan O(N) ruang tumpukan rekursi</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Power set dari himpunan berukuran N memiliki 2^N himpunan bagian; pada multiset, duplikat dihindari dengan hanya mengizinkan kemunculan pertama dari nilai identik pada kedalaman pohon yang sama.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Urutkan nums. backtrack(start, path): res.append(path[:]); untuk i dari start ke N-1: jika i &gt; start dan nums[i] == nums[i-1]: continue; path.append(nums[i]); backtrack(i + 1, path); path.pop().</p>
<h4>Contoh &amp; latihan</h4>
<p>nums = [1, 2, 2]. Pada start=0: i=0 pilih 1 → start=1: i=1 pilih 2 ([1,2]) → start=2: i=2 pilih 2 ([1,2,2]). Saat kembali ke start=1 dan mencoba i=2 (nilai 2), kondisi i &gt; start (2 &gt; 1) dan nums[2]==nums[1] membuangnya agar [1,2] tidak terulang. Total 6 subset unik. Latihan: Pada Subsets II untuk [1, 2, 2], mengapa kondisi skip i &gt; start wajib dipakai menggantikan i &gt; 0?</p>
<h4>Batas Cakupan</h4>
<p>Menghasilkan semua himpunan bagian dalam memori; untuk sekadar menghitung jumlah subset yang memenuhi target jumlah gunakan DP (Buku 24).</p>
<h4>Keterkaitan</h4>
<p>Menerapkan kerangka 12.A dengan indeks start dan deduplikasi untuk himpunan bagian sebelum beralih ke aturan urutan di 12.C. Sumber: Aziz dkk., Elements of Programming Interviews in Python (2016) §15.4; Laaksonen, Competitive Programmer's Handbook (2018) §5.1.</p>
<h4>Kesalahan umum</h4>
<p>Menulis kondisi i &gt; 0 alih-alih i &gt; start (akibatnya [1, 2, 2] tidak pernah terbentuk), atau lupa memanggil nums.sort() sebelum backtracking.</p>
</details>
<details>
<summary><h3>C. Permutations I & II (Array used vs Counter Frekuensi)</h3></summary>
<p><strong>Catatan:</strong> Berbeda dengan kombinasi yang membatasi i ≥ start, permutasi mengizinkan elemen sebelumnya dipilih kembali selama belum dipakai di jalur aktif.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menghasilkan semua permutasi unik menggunakan array boolean used[i] serta teknik Counter frekuensi untuk menghindari duplikat.</p>
<h4>Poin bahasan</h4>
<ul><li>Permutations I: base case len(path) == len(nums), loop i dari 0..N-1 jika not used[i]</li><li>Permutations II: syarat skip (i &gt; 0 and nums[i] == nums[i-1] and not used[i-1]) setelah sort</li><li>Alternatif jauh lebih intuitif: iterasi kunci unik dari Counter(nums) yang count[k] &gt; 0</li><li>Kompleksitas O(N · N!) waktu dan O(N) ruang rekursi</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Permutasi dari N elemen adalah pengurutan terstruktur seluruh elemen yang berjumlah N! (atau N! / (k1! k2! ... km!) jika terdapat elemen kembar).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pendekatan Counter: jika len(path) == N, simpan path[:]. Untuk setiap kunci x di counter: jika counter[x] &gt; 0: counter[x] -= 1, path.append(x), backtrack(path), path.pop(), counter[x] += 1.</p>
<h4>Contoh &amp; latihan</h4>
<p>nums = [1, 1, 2], Counter={1:2, 2:1}. Level 0 memilih 1 (sisa {1:1, 2:1}) atau 2 (sisa {1:2, 2:0}). Dari cabang 1: pilih 1→2 ([1,1,2]) atau 2→1 ([1,2,1]). Dari cabang 2: pilih 1→1 ([2,1,1]). Total tepat 3!/2! = 3 permutasi unik tanpa duplikat. Latihan: Berapa jumlah permutasi unik dari array [1, 1, 1, 2] yang dihasilkan pendekatan Counter frekuensi?</p>
<h4>Batas Cakupan</h4>
<p>Khusus membangkitkan seluruh permutasi; mencari permutasi leksikografis berikutnya (Next Permutation) menggunakan teknik dua pointer in-place pada Buku 22.</p>
<h4>Keterkaitan</h4>
<p>Membedakan pola used[]/Counter permutasi dari indeks start pada 12.B sebelum menggabungkan variasi target jumlah di 12.D. Sumber: Aziz dkk., Elements of Programming Interviews in Python (2016) §15.3; McDowell, Cracking the Coding Interview Ed. 6 (2015) §8.7–§8.8.</p>
<h4>Kesalahan umum</h4>
<p>Pada pendekatan sort + used, lupa memeriksa 'and not used[i-1]' sehingga permutasi valid ikut terbuang atau duplikat tetap lolos.</p>
</details>
<details>
<summary><h3>D. Combinations & Combination Sum I, II, dan III (Pemakaian Ulang vs Sekali Pakai)</h3></summary>
<p><strong>Catatan:</strong> Perbedaan antara 'boleh dipakai berulang kali' dan 'sekali pakai' hanya terletak pada satu argumen rekursi: i vs i + 1.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membedakan keempat variasi Combinations dan Combination Sum serta menerapkan pruning batas bawah/atas setelah pengurutan.</p>
<h4>Poin bahasan</h4>
<ul><li>Combinations (n, k): pruning panjang tersisa (for i in range(start, n - (k - len(path)) + 2))</li><li>Combination Sum I (unik, boleh ulang): panggil backtrack(i, rem - nums[i], path)</li><li>Combination Sum II (ada duplikat, sekali pakai): sort + skip i &gt; start + panggil backtrack(i + 1, ...)</li><li>Combination Sum III (digit 1..9 tepat k buah): gabungkan target == 0 dan len(path) == k</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Combination Sum mencari semua multiset (atau himpunan) berjumlah T yang elemennya diambil dari kandidat dengan atau tanpa pengulangan.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Setelah candidates.sort(): di dalam loop for i in range(start, n): jika candidates[i] &gt; rem: break (early pruning karena semua elemen berikutnya ≥ candidates[i]). Lanjut backtrack(i, rem - candidates[i]) untuk ulang atau i + 1 untuk sekali pakai.</p>
<h4>Contoh &amp; latihan</h4>
<p>candidates=[2,3,6,7], target=7. start=0: 2→2→2→(rem=1, 2&gt;1 break) pop; coba 3→(rem=0, simpan [2,2,3])! Lanjut hingga 7→(rem=0, simpan [7]). Hasil [[2,2,3],[7]]. Kompleksitas terikat O(N^(T/M + 1)) dengan M nilai minimum kandidat. Latihan: Apa satu-satunya perbedaan argumen pemanggilan rekursif antara Combination Sum I (boleh ulang) dan II (sekali pakai)?</p>
<h4>Batas Cakupan</h4>
<p>Mengasumsikan semua kandidat bernilai positif; jika ada bilangan negatif, pruning 'candidates[i] &gt; rem: break' tidak berlaku. Menghitung jumlah cara saja (tanpa daftar kombinasi) dibahas di Buku 24.</p>
<h4>Keterkaitan</h4>
<p>Menggabungkan teknik indeks start 12.B dan deduplikasi untuk target jumlah sebelum menutup Bab 12 dengan pola string di 12.E. Sumber: Skiena, Algorithm Design Manual Ed. 3 (2020) §9.1; Aziz dkk., Elements of Programming Interviews in Python (2016) §15.5.</p>
<h4>Kesalahan umum</h4>
<p>Memakai start=0 pada Combination Sum I (menghasilkan permutasi seperti [2,2,3] dan [2,3,2] terhitung dua kali), atau lupa mengurutkan array sebelum melakukan break pruning.</p>
</details>
<details>
<summary><h3>E. Letter Combinations of a Phone Number & Generate Parentheses</h3></summary>
<p><strong>Catatan:</strong> Dua pola backtracking paling sering muncul pada wawancara telepon (phone screen) untuk menguji pemetaan string dan invarian keseimbangan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membangun seluruh kombinasi huruf keypad ponsel dan membangkitkan kurung seimbang menggunakan kendala jumlah kurung buka/tutup.</p>
<h4>Poin bahasan</h4>
<ul><li>Phone Number: pemetaan digit '2'..'9' ke string huruf, base case idx == len(digits)</li><li>Menangani kasus tepi input digits == '' yang wajib mengembalikan [] bukan ['']</li><li>Generate Parentheses: melacak open_cnt dan close_cnt tanpa perlu validasi ulang di daun</li><li>Aturan ketat invarian: tambah '(' jika open_cnt &lt; n; tambah ')' jika close_cnt &lt; open_cnt</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>String kurung sepanjang 2N valid (Catalan C_N) jika dan hanya jika pada setiap prefiks, jumlah '(' ≥ jumlah ')', dan pada akhir string keduanya bernilai tepat N.</p>
<h4>Rumus &amp; prosedur</h4>
<p>backtrack(open_c, close_c, path): jika len(path) == 2*n: res.append(''.join(path)); return. Jika open_c &lt; n: coba '('. Jika close_c &lt; open_c: coba ')'.</p>
<h4>Contoh &amp; latihan</h4>
<p>n = 2: (0,0,'') → (1,0,'(') → cabang (2,0,'((') → (2,1,'(()') → (2,2,'(())'); cabang (1,1,'()') → (2,1,'()(') → (2,2,'()()'). Menghasilkan C_2 = 2 kombinasi dalam O(4^N / √N) waktu. Latihan: Pada Generate Parentheses n = 3, mengapa kondisi penambah ')' adalah close_cnt &lt; open_cnt alih-alih close_cnt &lt; n?</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada pembangkitan semua string valid; memvalidasi atau menghapus kurung tak valid minimum dari string acak dibahas di Bab 13/Buku 22.</p>
<h4>Keterkaitan</h4>
<p>Menutup Bab 12 dengan aplikasi backtracking pada string dan kurung seimbang, sebagai bekal teknik pruning lanjutan di Bab 13. Sumber: McDowell, Cracking the Coding Interview Ed. 6 (2015) §8.9; Aziz dkk., Elements of Programming Interviews in Python (2016) §15.6.</p>
<h4>Kesalahan umum</h4>
<p>Pada Phone Number, mengembalikan [''] ketika digits kosong; pada Generate Parentheses, mengizinkan close_cnt &lt; n alih-alih close_cnt &lt; open_cnt sehingga menghasilkan ')('.</p>
</details>
</details>
<details>
<summary><h2>Bab 13: Backtracking Lanjutan & Pruning</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas teknik pemangkasan (pruning) agresif pada masalah NP-hard dan kombinatorial kompleks agar tetap lolos batas waktu wawancara: Trie pruning, pelacakan diagonal O(1), bitmask Sudoku, dan pemotongan berbasis jumlah sisa.</p>
<details>
<summary><h3>A. Palindrome Partitioning (Pemotongan String & Prekomputasi Palindrom)</h3></summary>
<p><strong>Catatan:</strong> Menggabungkan backtracking pemotongan indeks dengan pengecekan palindrom agar tidak mengulang pemeriksaan substring yang sama.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mempartisi string S menjadi seluruh kemungkinan daftar substring palindrom dengan backtracking serta mempercepat pengecekan via tabel DP 2D.</p>
<h4>Poin bahasan</h4>
<ul><li>Mengiterasi titik potong end dari start hingga len(s)-1</li><li>Hanya melakukan rekursi ke end + 1 jika substring s[start:end+1] adalah palindrom</li><li>Optimasi: prekomputasi tabel is_pal[l][r] dalam O(N²) sebelum backtracking</li><li>Kompleksitas terburuk O(N · 2^N) saat semua karakter sama (misal 'aaaa')</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Partisi palindrom adalah pemecahan string S sepanjang N menjadi urutan substring S_1, S_2, ..., S_k yang menyambung menjadi S dan setiap S_i dibaca sama dari depan maupun belakang.</p>
<h4>Rumus &amp; prosedur</h4>
<p>backtrack(start, path): jika start == N, res.append(path[:]); return. Untuk end dari start ke N-1: jika is_pal(start, end): path.append(s[start:end+1]); backtrack(end + 1, path); path.pop().</p>
<h4>Contoh &amp; latihan</h4>
<p>s = 'aab'. start=0: end=0 ('a' pal) → start=1: end=1 ('a' pal) → start=2: end=2 ('b' pal) → simpan ['a','a','b']. Kembali ke start=1: end=2 ('ab' bukan pal). Kembali ke start=0: end=1 ('aa' pal) → start=2: ('b' pal) → simpan ['aa','b']. Total 2 partisi dalam O(N · 2^N). Latihan: Berapa jumlah partisi palindrom unik yang dihasilkan untuk string 'aaa' dan sebutkan semuanya.</p>
<h4>Batas Cakupan</h4>
<p>Menghasilkan semua kemungkinan partisi palindrom; mencari jumlah potongan minimum saja (Palindrome Partitioning II) adalah soal DP murni di Buku 24.</p>
<h4>Keterkaitan</h4>
<p>Melanjutkan fondasi pemotongan indeks dari Bab 12 ke partisi palindrom string sebelum masuk ke kombinasi Grid + Trie di 13.B. Sumber: Aziz dkk., Elements of Programming Interviews in Python (2016) §15.7; Laaksonen, Competitive Programmer's Handbook (2018) §5.3.</p>
<h4>Kesalahan umum</h4>
<p>Membuat salinan substring baru berulang kali saat mengecek palindrom tanpa dua pointer atau tabel DP, atau salah indeks slice Python s[start:end] (lupa +1).</p>
</details>
<details>
<summary><h3>B. Word Search I & II: Grid Backtracking + Trie Pruning</h3></summary>
<p><strong>Catatan:</strong> Mencari ribuan kata sekaligus di papan huruf akan TLE jika menjalankan Word Search I berulang; kuncinya adalah menyatukan pencarian ke dalam satu Trie.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mengimplementasikan pencarian kata pada grid dengan penandaan sel aktif in-place serta memadukan Trie untuk memangkas cabang mati di Word Search II.</p>
<h4>Poin bahasan</h4>
<ul><li>Word Search I: DFS dengan mutasi sementara board[r][c] = '#' lalu dikembalikan saat backtrack</li><li>Word Search II: membangun Trie dari daftar kata, lalu satu kali sapuan DFS per sel grid</li><li>Menghapus simpul Trie daun setelah kata ditemukan (Trie pruning) untuk mencegah duplikat dan mempercepat</li><li>Pre-check frekuensi karakter: langsung return False pada Word Search I jika jumlah huruf di papan kurang</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Trie (prefix tree) memetakan setiap prefiks kata pada lintasan grid ke simpul pohon sehingga cabang DFS berhenti seketika saat karakter sel tidak ada di children simpul aktif.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Word Search II: dfs(r, c, node): ch = board[r][c]; jika ch ∉ node.children: return; nxt = node.children[ch]; jika nxt.word: res.append(nxt.word), nxt.word = None; tandai '#', eksplor 4 arah, pulihkan ch; jika not nxt.children: del node.children[ch].</p>
<h4>Contoh &amp; latihan</h4>
<p>Papan 2×2 [['o','a'],['e','t']], words=['oath','eat','oat']. Trie akar→'o'→'a'→'t'(word='oat')→'h'. DFS dari (0,0)='o'→(0,1)='a'→(1,1)='t' menemukan 'oat', men-set word=None agar tidak duplikat, lalu lanjut pruning cabang daun 't' jika tidak punya anak. Waktu O(R·C · 4·3^(L-1)). Latihan: Mengapa menghapus kata atau simpul daun Trie setelah ditemukan pada Word Search II mencegah duplikasi dan TLE?</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada pencarian kata di grid 2D dengan huruf tak berulang per jalur; implementasi struktur Trie dasar di luar cakupan bab ini dan dibahas pada Buku 03/Buku 22.</p>
<h4>Keterkaitan</h4>
<p>Memadukan penelusuran grid Bab 7 dengan backtracking Bab 12 dan Trie pruning sebelum mengoptimasi kendala papan catur di 13.C. Sumber: Aziz dkk., Elements of Programming Interviews in Python (2016) §18.1–§18.2 (DFS grid); Sedgewick & Wayne, Algorithms Ed. 4 (2011) §5.2 (Trie).</p>
<h4>Kesalahan umum</h4>
<p>Lupa memulihkan board[r][c] setelah cabang gagal, atau lupa menghapus kata/simpul Trie yang sudah ditemukan pada Word Search II sehingga terkena TLE pada ribuan kata.</p>
</details>
<details>
<summary><h3>C. N-Queens: Pelacakan Kolom & Diagonal O(1) dengan Set / Bitmask</h3></summary>
<p><strong>Catatan:</strong> Mengecek ancaman ratu dengan memindai papan 2D memakan O(N) per sel; properti r - c dan r + c menurunkannya menjadi O(1).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menyelesaikan N-Queens dan N-Queens II secara cepat dengan menempatkan satu ratu per baris dan memvalidasi kolom serta dua diagonal dalam O(1).</p>
<h4>Poin bahasan</h4>
<ul><li>Reduksi ruang pencarian: tempatkan tepat 1 ratu di tiap baris r = 0..N-1</li><li>Invarian diagonal utama: nilai (r - c) konstan sepanjang diagonal kiri-atas ke kanan-bawah</li><li>Invarian anti-diagonal: nilai (r + c) konstan sepanjang diagonal kanan-atas ke kiri-bawah</li><li>Optimasi bitmask integer pada N-Queens II untuk efisiensi memori dan kecepatan</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Masalah N-Queens menempatkan N ratu pada papan catur N×N sedemikian rupa sehingga tidak ada dua ratu pada baris, kolom, atau diagonal yang sama.</p>
<h4>Rumus &amp; prosedur</h4>
<p>backtrack(r): jika r == N: simpan papan; return. Untuk c dari 0 ke N-1: jika c ∈ cols atau (r - c) ∈ diag1 atau (r + c) ∈ diag2: continue. Tambahkan ke tiga set, letakkan 'Q', panggil backtrack(r + 1), lalu hapus dari tiga set.</p>
<h4>Contoh &amp; latihan</h4>
<p>N = 4: r=0 coba c=1 → cols={1}, d1={-1}, d2={1}. r=1: c=0,1,2 bentrok; coba c=3 → cols={1,3}, d1={-1,-2}, d2={1,4}. r=2 coba c=0 → cols={1,3,0}, d1={-1,-2,2}, d2={1,4,2}. r=3 coba c=2 → d1={-1,-2,2,1}, d2={1,4,2,5} → Solusi 1 valid! Kompleksitas O(N!). Latihan: Jika ratu diletakkan di (2, 3) pada papan 8×8, berapa nilai invarian diag1 (r - c) dan diag2 (r + c) miliknya?</p>
<h4>Batas Cakupan</h4>
<p>Menghasilkan seluruh konfigurasi papan (N ≤ 12 praktis di wawancara); penghitungan solusi tunggal ukuran raksasa (N &gt; 100) memakai algoritma konstruktif matematis.</p>
<h4>Keterkaitan</h4>
<p>Mengganti pengecekan papan O(N) menjadi O(1) lewat set diagonal sebagai pengantar bitmask penuh pada Sudoku Solver di 13.D. Sumber: Laaksonen, Competitive Programmer's Handbook (2018) §5.2; McDowell, Cracking the Coding Interview Ed. 6 (2015) §8.12.</p>
<h4>Kesalahan umum</h4>
<p>Mengulang pencarian di seluruh sel (r, c) seperti grid biasa (menghasilkan N² pilihan per langkah → (N²)!) alih-alih satu baris per level rekursi.</p>
</details>
<details>
<summary><h3>D. Sudoku Solver: Bitmask Baris/Kolom/Kotak 3×3 & Heuristik MRV</h3></summary>
<p><strong>Catatan:</strong> Menggabungkan pengindeksan kotak (r // 3) * 3 + (c // 3) dengan bitmask dan pemilihan sel paling terkekang (MRV) membuat solver berjalan dalam hitungan milidetik.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mengimplementasikan pemecah Sudoku 9×9 menggunakan array set/bitmask untuk pengecekan O(1) dan heuristik Minimum Remaining Values (MRV).</p>
<h4>Poin bahasan</h4>
<ul><li>Pemetaan indeks kotak 3×3: box_id = (r // 3) * 3 + (c // 3)</li><li>Tiga array bitmask 9-bit: rows[9], cols[9], boxes[9] untuk cek digit 1..9 dalam O(1)</li><li>Ekstraksi sel kosong ke daftar empties sebelum memulai rekursi</li><li>Heuristik MRV: pilih sel kosong dengan jumlah kandidat digit paling sedikit terlebih dahulu</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Bitmask kandidat untuk sel (r, c) adalah mask = ~(rows[r] | cols[c] | boxes[box_id]) & 0x1FF, di mana bit ke-(d-1) bernilai 1 jika digit d valid.</p>
<h4>Rumus &amp; prosedur</h4>
<p>backtrack(idx): jika idx == len(empties): return True. Ambil (r, c) = empties[idx]. Untuk bit digit d yang tersedia di mask: pasang bit di rows[r], cols[c], boxes[b] dan isi board[r][c]; jika backtrack(idx + 1): return True; batalkan bit dan kembalikan '.'.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada sel (4, 7), box_id = (4//3)*3 + (7//3) = 1*3 + 2 = 5. Jika rows[4] punya {1,3,5}, cols[7] punya {2,5,9}, dan boxes[5] punya {4,6,8}, maka kandidat tersisa hanyalah {7} (1 pilihan). Dengan MRV, sel ini langsung terisi tanpa cabang spekulatif. Latihan: Pada papan Sudoku 9×9, hitung nilai box_id untuk sel pada baris r = 7 dan kolom c = 5.</p>
<h4>Batas Cakupan</h4>
<p>Mengasumsikan input papan 9×9 valid yang memiliki solusi unik sesuai standar wawancara.</p>
<h4>Keterkaitan</h4>
<p>Memperluas teknik bitmask dari 13.C ke kotak 3×3 dan heuristik MRV sebelum menutup Bab 13 dengan soal Hard di 13.E. Sumber: Aziz dkk., Elements of Programming Interviews in Python (2016) §15.9; Skiena, Algorithm Design Manual Ed. 3 (2020) §9.1.</p>
<h4>Kesalahan umum</h4>
<p>Salah menghitung indeks kotak (misal r//3 + c//3 tanpa dikali 3), lupa mengembalikan sel ke '.' saat backtrack, atau tidak berhenti (return True) saat solusi pertama sudah ditemukan.</p>
</details>
<details>
<summary><h3>E. Expression Add Operators & Partition to K Equal Sum Subsets</h3></summary>
<p><strong>Catatan:</strong> Dua soal backtracking Hard yang menguji pelacakan nilai perkalian tertunda dan pemangkasan simetri himpunan bagian.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menangani prioritas operator '*' secara on-the-fly pada Expression Add Operators serta memangkas simetri bucket pada Partition to K Equal Sum Subsets.</p>
<h4>Poin bahasan</h4>
<ul><li>Expression Add Operators: simpan prev_operand agar '*' membatalkan dan mengalikan: val - prev + prev * cur</li><li>Menangani angka multi-digit dan melarang leading zero ('05') dengan break jika s[idx] == '0' dan i &gt; idx</li><li>Partition K Subsets: urutkan menurun (descending) agar elemen besar cepat memicu kegagalan awal</li><li>Simetri bucket: jika bucket[j] == 0 setelah gagal di cabang, langsung break karena bucket kosong berikutnya identik</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Pada evaluasi ekspresi bertahap, prioritas perkalian dipertahankan melalui invarian (eval_saat_ini - suku_terakhir) + (suku_terakhir × angka_baru).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Add Operators: jika op == '*', panggil dfs(i + 1, path + '*' + cur_str, val - prev + prev * cur, prev * cur). Partition K: jika sum(nums) % k ≠ 0 atau max(nums) &gt; target: return False; backtrack per item atau per bucket dengan pruning bucket[j] == bucket[j-1].</p>
<h4>Contoh &amp; latihan</h4>
<p>num='232', target=8. Langkah 0: ambil '2' (val=2, prev=2). Langkah 1: coba '+' '3' → (val=5, prev=3). Langkah 2: coba '*' '2' → val = 5 - 3 + (3×2) = 8! Ekspresi '2+3*2' == 8 valid. Waktu O(4^N) untuk Add Operators, O(k · 2^N) dengan bitmask atau backtracking terurut. Latihan: Pada Expression Add Operators untuk '123', jika val=3, prev=2 (dari '1+2') lalu dikali '3', hitung nilai val baru.</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada teknik pruning backtracking; solusi Bitmask DP O(N · 2^N) untuk Partition K Equal Sum Subsets dibahas pada Buku 24.</p>
<h4>Keterkaitan</h4>
<p>Menutup Bab 13 dengan kombinasi evaluasi operator tertunda dan pruning simetri bucket, lalu beralih ke Divide & Conquer di Bab 14. Sumber: Laaksonen, Competitive Programmer's Handbook (2018) §5.3–§5.4; Skiena, Algorithm Design Manual Ed. 3 (2020) §9.2.</p>
<h4>Kesalahan umum</h4>
<p>Pada Add Operators, gagal menangani leading zero ('105' → '1+05') atau menyisipkan operator sebelum angka pertama; pada Partition K, tidak mengurutkan menurun sehingga terkena TLE.</p>
</details>
</details>
<details>
<summary><h2>Bab 14: Rekursi Divide & Conquer serta Transisi Memoization</h2></summary>
<p><strong>Catatan:</strong> Bab ini menjembatani rekursi murni dan Dynamic Programming dengan mengulas Divide & Conquer yang hasilnya berupa daftar struktur/nilai serta memoization pada graf asiklik implisit.</p>
<details>
<summary><h3>A. Different Ways to Add Parentheses: Divide & Conquer pada Operator + Memoization</h3></summary>
<p><strong>Catatan:</strong> Memecah ekspresi pada setiap operator (+, -, *) menghasilkan semua urutan evaluasi yang mungkin, lalu menggabungkan hasil kiri dan kanan secara Kartesian.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Memecah ekspresi aritmetika menjadi sub-masalah kiri dan kanan di setiap operator serta meng-cache hasilnya dengan memoization.</p>
<h4>Poin bahasan</h4>
<ul><li>Mengidentifikasi operator sebagai titik belah (split point) alih-alih digit</li><li>Base case: jika substring tidak mengandung operator sama sekali, kembalikan [int(expr)]</li><li>Produk Kartesian hasil kiri × hasil kanan untuk setiap operator pemisah</li><li>Memoization cache[expr] karena sub-ekspresi yang sama berulang pada cabang berbeda</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Fungsi rekursif F(expr) = ⋃_{i: expr[i] ∈ {+,-,*}} { a ⊕ b | a ∈ F(expr[:i]), b ∈ F(expr[i+1:]) }.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Jika expr ∈ memo: return memo[expr]. res = []; untuk i, ch ∈ enumerate(expr): jika ch ∈ '+-*': left = ways(expr[:i]), right = ways(expr[i+1:]), gabungkan l ⊕ r ke res. Jika res kosong: res = [int(expr)]. Simpan memo[expr] = res.</p>
<h4>Contoh &amp; latihan</h4>
<p>expr = '2*3-4*5'. Pemisahan di '-' menghasilkan kiri '2*3'→[6] dan kanan '4*5'→[20], gabungan [6-20]=[-14]. Pemisahan di '*' pertama menghasilkan '2'→[2] dan '3-4*5'→[-17, -5], gabungan [-34, -10]. Kompleksitas dibatasi bilangan Catalan O(N · C_N). Latihan: Hitung semua hasil evaluasi berbeda yang mungkin dari ekspresi '2-1-1' menggunakan Divide & Conquer operator.</p>
<h4>Batas Cakupan</h4>
<p>Menghasilkan seluruh daftar nilai hasil evaluasi; menghitung jumlah cara pengelompokan saja atau nilai maksimum saja termasuk ranah Interval DP (Buku 24).</p>
<h4>Keterkaitan</h4>
<p>Membuka Bab 14 dengan memecah ekspresi secara Divide & Conquer dan memoization sebelum membahas rekursi struktural pohon di 14.B. Sumber: Cormen dkk., Intro. Algorithms Ed. 4 (2022) §4.1; Aziz dkk., Elements of Programming Interviews in Python (2016) §15.10.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap angka selalu 1 digit (gagal pada '10+2'), atau lupa bahwa jika tidak ada operator di substring maka base case harus mengembalikan [int(expr)].</p>
</details>
<details>
<summary><h3>B. Unique Binary Search Trees II & K-th Symbol in Grammar</h3></summary>
<p><strong>Catatan:</strong> Dua contoh elegan rekursi struktural: membangun semua struktur pohon BST dari rentang [start..end] dan melacak pola biner rekursif tanpa membangun baris penuh.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membangkitkan semua BST unik untuk nilai 1..N dengan Divide & Conquer serta menentukan bit ke-K pada baris ke-N dalam waktu O(N).</p>
<h4>Poin bahasan</h4>
<ul><li>Unique BST II: pilih setiap root i ∈ [start..end], bangun semua left_trees(start, i-1) dan right_trees(i+1, end)</li><li>Base case start &gt; end mengembalikan [None] (penting agar loop perkalian Kartesian tetap berjalan)</li><li>K-th Symbol in Grammar: baris n adalah ekspansi baris n-1 di mana '0'→'01' dan '1'→'10'</li><li>Hubungan bit ke-K baris N dengan induknya pada posisi ceil(K/2) atau ((K-1)//2)+1 di baris N-1</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Simbol ke-K pada baris ke-N (1-indexed) memenuhi relasi rekursif: jika K ganjil sama dengan induknya di (N-1, (K+1)//2); jika K genap merupakan komplemen (1 - parent).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Unique BST II: untuk i dari start ke end, setiap (l, r) ∈ build(start, i-1) × build(i+1, end) membentuk TreeNode(i, l, r). K-th Grammar: jika n == 1 return 0; mid = 2^(n-2); jika k ≤ mid return kth(n-1, k) else return 1 - kth(n-1, k - mid).</p>
<h4>Contoh &amp; latihan</h4>
<p>Unique BST II n=3 menghasilkan C_3 = 5 pohon berbeda. K-th Grammar n=4, k=5: mid=4, k&gt;4 → 1 - kth(3, 1). kth(3,1)→kth(2,1)→kth(1,1)=0, jadi hasil = 1 - 0 = 1. Kompleksitas O(N) waktu dan ruang (atau O(1) ruang secara iteratif). Latihan: Pada K-th Symbol in Grammar untuk n = 3, k = 4, tentukan nilai bitnya tanpa membangun string baris ke-3.</p>
<h4>Batas Cakupan</h4>
<p>Unique BST II membangkitkan semua struktur pohon; menghitung jumlahnya saja (Unique BST I, bilangan Catalan) menggunakan DP O(N²) di Buku 24.</p>
<h4>Keterkaitan</h4>
<p>Memperluas Divide & Conquer dari ekspresi 14.A ke pembangunan pohon BST dan relasi biner sebelum optimasi pangkat pada 14.C. Sumber: McDowell, Cracking the Coding Interview Ed. 6 (2015) §8.1; Laaksonen, Competitive Programmer's Handbook (2018) §5.1.</p>
<h4>Kesalahan umum</h4>
<p>Pada Unique BST II, mengembalikan [] alih-alih [None] saat start &gt; end sehingga cabang dengan salah satu anak kosong tidak pernah masuk loop kombinasi.</p>
</details>
<details>
<summary><h3>C. Pow(x, n): Binary Exponentiation Rekursif vs Iteratif</h3></summary>
<p><strong>Catatan:</strong> Mengubah perhitungan pangkat O(N) menjadi O(log N) sekaligus menangani jebakan eksponen negatif ekstrem INT_MIN.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mengimplementasikan eksponensiasi biner O(log N) secara rekursif dan iteratif serta menangani n &lt; 0 dan n == -2^31 dengan aman.</p>
<h4>Poin bahasan</h4>
<ul><li>Prinsip pembagian pangkat: x^n = (x^(n//2))² untuk n genap, dan x · (x^(n//2))² untuk n ganjil</li><li>Konversi eksponen negatif: jika n &lt; 0, ubah x = 1/x dan n = -n (gunakan tipe 64-bit di C++/Java)</li><li>Versi iteratif: geser bit n &gt;&gt;= 1 dan kuadratkan base x *= x dengan ruang O(1)</li><li>Kasus tepi x == 0.0, n == 0, dan n == -2^31 (-2147483648)</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Binary exponentiation menghitung a^n dalam O(log |n|) perkalian dengan memfaktorkan pangkat berdasarkan representasi biner n.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Iteratif: jika n &lt; 0: x = 1/x, n = -n. ans = 1.0; selama n &gt; 0: jika n & 1: ans *= x; x *= x; n &gt;&gt;= 1; return ans.</p>
<h4>Contoh &amp; latihan</h4>
<p>Hitung 2^10: n=10 (genap)→x=4, n=5; n=5 (ganjil)→ans=4, x=16, n=2; n=2 (genap)→x=256, n=1; n=1 (ganjil)→ans=4×256=1024, n=0. Selesai dalam 4 iterasi (O(log N) waktu, O(1) ruang). Latihan: Telusuri nilai (ans, x, n) per iterasi pada algoritma Pow(3, 5) iteratif hingga loop berhenti.</p>
<h4>Batas Cakupan</h4>
<p>Berlaku untuk pangkat bilangan bulat terhadap float/int/matriks; tidak membahas logaritma diskret atau pangkat pecahan non-integer.</p>
<h4>Keterkaitan</h4>
<p>Menyederhanakan pohon rekursi Divide & Conquer menjadi eksponensiasi biner O(log N) sebelum membahas memoization DAG grid di 14.D. Sumber: Cormen dkk., Intro. Algorithms Ed. 4 (2022) §31.6; Aziz dkk., Elements of Programming Interviews in Python (2016) §4.7.</p>
<h4>Kesalahan umum</h4>
<p>Melakukan rekursi dua kali pow(x, n//2) * pow(x, n//2) yang mengembalikan kompleksitas ke O(N), atau integer overflow saat menegasi -2^31 pada bahasa bertipe int32.</p>
</details>
<details>
<summary><h3>D. Longest Increasing Path in a Matrix: DFS + Memoization pada DAG Implisit</h3></summary>
<p><strong>Catatan:</strong> Karena syarat nilai harus menaik secara ketat (strictly increasing), graf grid dijamin bebas siklus (DAG) sehingga memoization aman tanpa visited set.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menemukan lintasan menaik terpanjang pada matriks 2D dalam waktu O(R·C) menggunakan DFS + memoization dan memahami analoginya dengan Kahn's Algorithm.</p>
<h4>Poin bahasan</h4>
<ul><li>Mengapa syarat matrix[nr][nc] &gt; matrix[r][c] menjamin ketiadaan siklus (DAG)</li><li>Mengapa matriks memo[r][c] sekaligus berperan sebagai penanda sudah dihitung</li><li>Relasi rekursi: dp[r][c] = 1 + max(dfs(nr, nc) untuk tetangga valid lebih besar)</li><li>Alternatif pendekatan Topological Sort (peeling outdegree 0) untuk mencegah kedalaman rekursi ekstrem</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Pada graf grid di mana sisi berarah (u → v) hanya ada jika val(v) &gt; val(u), tidak ada lintasan yang dapat kembali ke simpul sebelumnya sehingga membentuk DAG.</p>
<h4>Rumus &amp; prosedur</h4>
<p>dfs(r, c): jika memo[r][c] ≠ 0: return memo[r][c]. best = 1; untuk tiap (nr, nc) valid dengan M[nr][nc] &gt; M[r][c]: best = max(best, 1 + dfs(nr, nc)); memo[r][c] = best; return best.</p>
<h4>Contoh &amp; latihan</h4>
<p>Matriks 3×3: [[9,9,4],[6,6,8],[2,1,1]]. Sel (2,1)=1 ke (2,0)=2 → (1,0)=6 → (0,0)=9 memiliki panjang 4. Karena setiap sel dihitung tepat satu kali dan diperiksa oleh maks 4 tetangga, total waktu O(R·C) dan ruang O(R·C). Latihan: Mengapa pada Longest Increasing Path syarat matrix[nr][nc] ≥ matrix[r][c] dapat memicu rekursi tak hingga?</p>
<h4>Batas Cakupan</h4>
<p>Hanya berlaku untuk pertidaksamaan ketat (&gt;); jika boleh sama (≥), siklus bisa terjadi sehingga memoization DFS langsung gagal tanpa SCC.</p>
<h4>Keterkaitan</h4>
<p>Menunjukkan bagaimana DAG implisit pada grid memungkinkan memoization aman tanpa visited set, menuju batas Backtracking vs DP di 14.E. Sumber: Laaksonen, Competitive Programmer's Handbook (2018) §16.2; Aziz dkk., Elements of Programming Interviews in Python (2016) §16.9.</p>
<h4>Kesalahan umum</h4>
<p>Memakai pertidaksamaan ≥ alih-alih &gt; (memicu rekursi tak hingga pada angka kembar bertetangga), atau memakai visited set lokal yang membatalkan manfaat memoization.</p>
</details>
<details>
<summary><h3>E. Batas Backtracking vs Dynamic Programming: Kapan Eksplorasi Penuh Wajib</h3></summary>
<p><strong>Catatan:</strong> Salah mengenali soal Backtracking sebagai DP (atau sebaliknya) membuang waktu berharga dalam sesi wawancara 45 menit.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menetapkan kriteria tegas untuk membedakan kapan soal harus diselesaikan dengan Backtracking/D&C (Buku 23) vs Dynamic Programming (Buku 24).</p>
<h4>Poin bahasan</h4>
<ul><li>Ciri wajib Backtracking: soal meminta daftar SEMUA solusi eksplisit ('return all subsets/paths/boards')</li><li>Ciri wajib DP: soal meminta nilai agregat ('count total ways', 'minimum cost', 'is it possible?')</li><li>Ukuran batasan N sebagai sinyal instan: N ≤ 20 mengarah ke Backtracking/Bitmask, N ≥ 1000 ke DP/Greedy</li><li>Struktur sub-masalah tumpang tindih (overlapping subproblems) yang mengonversi pohon rekursi menjadi tabel</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Transisi Backtracking → DP terjadi saat keputusan di masa depan hanya bergantung pada ringkasan state saat ini (indeks, sisa kapasitas), bukan pada riwayat urutan pilihan sebelumnya.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Aturan 3-pertanyaan: (1) Apakah output meminta semua kombinasi konkret? Jika Ya → Backtracking. (2) Apakah ada overlapping subproblems dengan state kecil? Jika Ya → Memoization/DP. (3) Apakah batas N ≤ 15–20? Jika Ya → Backtracking aman.</p>
<h4>Contoh &amp; latihan</h4>
<p>Combination Sum (N ≤ 30, minta semua list kombinasi) → Backtracking (Bab 12). Combination Sum IV (N ≤ 200, minta jumlah cara saja, angka besar) → DP 1D (Buku 24). Word Break I (Boolean) → DP/BFS; Word Break II (minta semua kalimat) → Backtracking + Memo. Latihan: Tentukan apakah soal 'hitung jumlah cara mencapai jumlah target' lebih tepat diselesaikan dengan Backtracking atau DP.</p>
<h4>Batas Cakupan</h4>
<p>Merangkum batas ruang lingkup antara Buku 23 dan Buku 24; teknik optimasi ruang DP (tabulation & rolling array) dibahas tuntas di Buku 24.</p>
<h4>Keterkaitan</h4>
<p>Menutup Bab 14 dengan menarik garis tegas antara eksplorasi Bab 12–13 dan tabel optimasi Buku 24 sebelum studi kasus di Bab 15. Sumber: McDowell, Cracking the Coding Interview Ed. 6 (2015) §8.1; Cormen dkk., Intro. Algorithms Ed. 4 (2022) §14.3.</p>
<h4>Kesalahan umum</h4>
<p>Mencoba menyimpan seluruh list kombinasi di dalam tabel memoization untuk input besar (memicu Memory Limit Exceeded), atau mencoba menghitung semua jalur grid 100×100 dengan backtracking murni.</p>
</details>
</details>
<details>
<summary><h2>Bab 15: Studi Kasus Wawancara Indonesia & Global</h2></summary>
<p><strong>Catatan:</strong> Bab ini menerjemahkan pola abstrak Tree, Graph, dan Rekursi ke dalam skenario sistem nyata yang populer di perusahaan teknologi Indonesia dan global (e-commerce, fintech, logistik, dan media sosial).</p>
<details>
<summary><h3>A. Hierarki Organisasi & Karyawan: Tree N-ary + LCA untuk Manajemen & Akses</h3></summary>
<p><strong>Catatan:</strong> Di perusahaan teknologi, pertanyaan 'siapa manajer terdekat dari dua engineer?' adalah aplikasi langsung LCA pada pohon N-ary.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Memodelkan bagan organisasi perusahaan sebagai N-ary Tree dan menemukan manajer bersama terdekat atau total biaya/headcount sub-divisi.</p>
<h4>Poin bahasan</h4>
<ul><li>Representasi N-ary Tree menggunakan adjacency list children[manager_id] dan map parent[emp_id]</li><li>Mencari Lowest Common Manager menggunakan pendakian parent pointer dengan set leluhur</li><li>Menghitung agregat sub-pohon (total gaji atau jumlah bawahan) dengan DFS post-order</li><li>Kasus tepi: salah satu karyawan adalah atasan langsung karyawan lainnya, atau CEO sebagai akar</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Lowest Common Manager dari dua karyawan u dan v pada pohon organisasi adalah simpul dengan kedalaman terbesar yang merupakan leluhur (termasuk diri sendiri) bagi u dan v.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Dengan parent map: kumpulkan semua leluhur u ke dalam set ancestors (mulai dari u hingga akar). Kemudian naikkan v = parent[v] berulang kali hingga v ∈ ancestors; kembalikan v.</p>
<h4>Contoh &amp; latihan</h4>
<p>CEO→[VP1, VP2]; VP1→[MgrA, MgrB]; MgrA→[Eng1, Eng2]. Kueri LCM(Eng1, MgrB): leluhur Eng1 = {Eng1, MgrA, VP1, CEO}. Naik dari MgrB → VP1 ∈ ancestors → hasil VP1. Kompleksitas O(H) waktu dengan H tinggi hierarki, O(H) ruang. Latihan: Jika manajer A adalah atasan langsung karyawan B, siapa hasil Lowest Common Manager(A, B)?</p>
<h4>Batas Cakupan</h4>
<p>Berlaku untuk struktur organisasi pohon ketat (satu atasan langsung per karyawan); struktur matriks multi-manajer dimodelkan sebagai DAG.</p>
<h4>Keterkaitan</h4>
<p>Menerapkan teknik LCA dari Bab 4 pada pohon organisasi N-ary nyata sebelum membahas dependensi layanan pada 15.B. Sumber: Aziz dkk., Elements of Programming Interviews in Python (2016) §9.4; McDowell, Cracking the Coding Interview Ed. 6 (2015) §4.8.</p>
<h4>Kesalahan umum</h4>
<p>Mengasumsikan pohon organisasi selalu biner (maksimal 2 bawahan), atau lupa memasukkan simpul u itu sendiri ke dalam himpunan ancestors (gagal jika u adalah atasan v).</p>
</details>
<details>
<summary><h3>B. Deteksi Dependensi Sirkular pada Build System & Microservice</h3></summary>
<p><strong>Catatan:</strong> Menentukan urutan kompilasi paket atau urutan deploy layanan mikro dan melapor jika terjadi deadlock ketergantungan melingkar.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menerapkan Kahn's Algorithm dan DFS 3-warna untuk menyusun rencana eksekusi dependensi layanan serta mengekstrak jejak siklus saat gagal.</p>
<h4>Poin bahasan</h4>
<ul><li>Pemodelan paket/layanan (string nama modul) ke graf berarah A depends on B (B → A)</li><li>Menyusun urutan build valid dengan Kahn's Algorithm</li><li>Ekstraksi lintasan siklus konkret (misal ServiceA → ServiceB → ServiceC → ServiceA) untuk pesan error</li><li>Menangani layanan tanpa dependensi agar tetap dieksekusi di gelombang pertama</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Dependensi sirkular adalah siklus berarah pada graf ketergantungan paket yang menyebabkan tidak adanya urutan topologi yang sah.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk ekstraksi siklus pada DFS 3-warna: simpan array parent[v] saat menelusuri u → v. Saat menemui v berstatus Visiting (1), telusuri mundur dari u melalui parent hingga kembali ke v untuk mencetak lintasan siklus.</p>
<h4>Contoh &amp; latihan</h4>
<p>Dependensi: Auth←Gateway, Payment←Order, Order←Auth, Gateway←Payment. Terbentuk siklus Gateway→Payment→Order→Auth→Gateway. Kahn memproses 0 simpul karena semua indegree ≥ 1; DFS menemukan back-edge ke simpul Visiting dan melaporkan jalur siklusnya. Kompleksitas O(V + E). Latihan: Bagaimana memodifikasi DFS 3-warna agar selain mendeteksi siklus dependensi juga mencetak daftar layanan penyebabnya?</p>
<h4>Batas Cakupan</h4>
<p>Hanya untuk ketergantungan statis antar-layanan/paket; resolusi versi semantik (SAT solver) di luar cakupan wawancara standar.</p>
<h4>Keterkaitan</h4>
<p>Menerapkan Kahn's Algorithm dan DFS 3-warna dari Bab 8–9 pada skenario build system nyata sebelum klasterisasi fraud di 15.C. Sumber: McDowell, Cracking the Coding Interview Ed. 6 (2015) §4.7; Cormen dkk., Intro. Algorithms Ed. 4 (2022) §20.4.</p>
<h4>Kesalahan umum</h4>
<p>Hanya mengembalikan Boolean False tanpa bisa menjawab follow-up pewawancara tentang cara mencetak paket mana saja yang membentuk siklus.</p>
</details>
<details>
<summary><h3>C. Fraud Account & Device Clustering dengan Union-Find (DSU)</h3></summary>
<p><strong>Catatan:</strong> Kasus populer di fintech dan e-commerce: menyatukan akun-akun yang terindikasi dikendalikan satu pelaku melalui kesamaan perangkat, IP, atau nomor rekening.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mengelompokkan entitas pengguna lintas atribut heterogen (akun, device_id, rekening) menggunakan DSU untuk mendeteksi jaringan penipuan.</p>
<h4>Poin bahasan</h4>
<ul><li>Membuat graf bipartit implisit atau menghubungkan akun via hash map atribut → first_account_id</li><li>Menghitung ukuran setiap cluster (size[root]) untuk menandai grup berisiko tinggi (size ≥ ambang)</li><li>Penggabungan bertahap saat event login/transaksi baru masuk (streaming union)</li><li>Menghindari penggabungan palsu pada atribut publik (misal IP seluler bersama) via filter frekuensi</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Cluster entitas adalah komponen terhubung pada graf kesamaan atribut di mana dua akun berada dalam cluster yang sama jika berbagi minimal satu pengenal unik.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk setiap event (acc_id, attrs): untuk tiap attr ∈ attrs, jika attr di seen_attr: dsu.union(acc_id, seen_attr[attr]); else seen_attr[attr] = acc_id. Ukuran jaringan = dsu.size[dsu.find(acc_id)].</p>
<h4>Contoh &amp; latihan</h4>
<p>Event: (U1, devA, rek1), (U2, devA, rek2), (U3, devB, rek2). devA menyatukan U1–U2; rek2 menyatukan U2–U3. Hasilnya {U1, U2, U3} terdeteksi sebagai 1 cluster berukuran 3 dalam O(M · α(N)) dengan M total atribut. Latihan: Mengapa menghubungkan semua akun pengguna pada IP seluler publik ke dalam satu DSU dapat memicu false positive?</p>
<h4>Batas Cakupan</h4>
<p>Untuk pemisahan cluster secara dinamis (misal mencabut kaitan atribut kedaluwarsa), DSU murni tidak cukup dan memerlukan graf dinamis.</p>
<h4>Keterkaitan</h4>
<p>Menerapkan pola Accounts Merge dan DSU dari Bab 11 pada deteksi jaringan penipuan transaksi sebelum rekomendasi sosial di 15.D. Sumber: Sedgewick & Wayne, Algorithms Ed. 4 (2011) §1.5; Aziz dkk., Elements of Programming Interviews in Python (2016) §18.5.</p>
<h4>Kesalahan umum</h4>
<p>Membuat sisi semua-ke-semua antar akun yang berbagi atribut populer (memicu O(N²) sisi) alih-alih menghubungkan ke wakil pertama dalam O(1).</p>
</details>
<details>
<summary><h3>D. Rekomendasi Koneksi Sosial Jarak-2 & Derajat Keterhubungan (BFS Terbatas)</h3></summary>
<p><strong>Catatan:</strong> Menghitung 'Orang yang Mungkin Anda Kenal' (jarak 2, diurutkan berdasarkan mutual friends) adalah aplikasi BFS terbatas kedalaman.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mengimplementasikan pencarian koneksi sosial berjarak tepat 2 langkah serta menghitung jumlah teman bersama terbanyak menggunakan BFS dan Counter.</p>
<h4>Poin bahasan</h4>
<ul><li>BFS kedalaman tepat 2: level 0 (user), level 1 (teman langsung), level 2 (kandidat rekomendasi)</li><li>Menghitung mutual_count[cand] setiap kali seorang teman level 1 memiliki tetangga cand yang bukan user dan bukan teman level 1</li><li>Menangani follow-up skala jutaan pengguna: Bidirectional BFS untuk mencari derajat keterhubungan (6 degrees)</li><li>Mengurutkan hasil berdasarkan (-mutual_count, user_id)</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Kandidat rekomendasi jarak-2 untuk simpul u adalah himpunan simpul w ∉ N(u) ∪ {u} dengan bobot skor |N(u) ∩ N(w)|.</p>
<h4>Rumus &amp; prosedur</h4>
<p>friends = set(adj[u]); counts = Counter(). Untuk tiap f ∈ friends: untuk tiap w ∈ adj[f]: jika w ≠ u dan w ∉ friends: counts[w] += 1. Kembalikan counts terurut.</p>
<h4>Contoh &amp; latihan</h4>
<p>u=0 berteman dengan {1, 2}. Teman 1={0, 3, 4}, teman 2={0, 3, 5}. Iterasi f=1 menambah counts[3]=1, counts[4]=1; f=2 menambah counts[3]=2, counts[5]=1. Hasil rekomendasi teratas: 3 (2 mutual), diikuti 4 dan 5. Waktu O(deg(u) · avg_deg). Latihan: Jika user A berteman dengan B dan C, dan keduanya berteman dengan D, berapa skor mutual friend kandidat D?</p>
<h4>Batas Cakupan</h4>
<p>Untuk graf dalam memori satu mesin; kueri graf sosial terdistribusi dibahas konseptual di Bab 16 dan Buku 26.</p>
<h4>Keterkaitan</h4>
<p>Menggunakan BFS jarak-2 dari Bab 7–10 untuk rekomendasi pertemanan sebelum beralih ke Multi-Source BFS logistik di 15.E. Sumber: McDowell, Cracking the Coding Interview Ed. 6 (2015) §9.2; Laaksonen, Competitive Programmer's Handbook (2018) §12.2.</p>
<h4>Kesalahan umum</h4>
<p>Memasukkan teman langsung (level 1) atau diri sendiri (u) ke dalam daftar rekomendasi, atau memakai BFS tanpa batas kedalaman sehingga menelusuri seluruh graf.</p>
</details>
<details>
<summary><h3>E. Zona Pengiriman Kurir & Stasiun Terdekat pada Peta Grid (Multi-Source BFS)</h3></summary>
<p><strong>Catatan:</strong> Menghitung jarak tempuh minimum setiap blok kota ke hub kurir terdekat atau menentukan area layanan maksimal dalam K menit.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menerapkan Multi-Source BFS dengan rintangan (jalan tertutup) untuk memetakan jarak hub terdekat dan mempartisi zona layanan.</p>
<h4>Poin bahasan</h4>
<ul><li>Menginisialisasi queue dengan koordinat seluruh hub kurir aktif pada jarak 0</li><li>Menghormati sel rintangan (sungai/gedung/blokir) yang tidak dapat dilalui</li><li>Membatasi ekspansi hingga jarak ≤ K menit untuk menghitung cakupan wilayah pengiriman instan</li><li>Melacak asal hub (source_id) di dalam queue untuk membagi wilayah berdasarkan hub terdekat (Voronoi grid)</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Partisi Voronoi diskrit pada grid memetakan setiap sel terjangkau (r, c) ke hub s ∈ S yang memiliki jarak lintasan terpendek minimum ke (r, c).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Queue awal: [(r_s, c_s, s_id, 0) untuk tiap hub]. Pada ekspansi ke (nr, nc) yang valid dan belum terisi: dist[nr][nc] = d + 1, owner[nr][nc] = s_id, masukkan ke queue jika d + 1 &lt; K.</p>
<h4>Contoh &amp; latihan</h4>
<p>Grid 3×3 dengan Hub A di (0,0) dan Hub B di (2,2), rintangan di (1,1). Langkah 1: A mengklaim (0,1),(1,0); B mengklaim (1,2),(2,1). Langkah 2: A mengklaim (0,2),(2,0). Seluruh sel terjangkau terpetakan dalam O(R·C). Latihan: Mengapa Multi-Source BFS jauh lebih cepat dibanding menjalankan BFS satu per satu untuk 50 hub kurir di peta kota?</p>
<h4>Batas Cakupan</h4>
<p>Mengasumsikan waktu tempuh tiap petak jalan seragam; untuk bobot kemacetan berbeda antar-ruas jalan gunakan Multi-Source Dijkstra.</p>
<h4>Keterkaitan</h4>
<p>Menutup Bab 15 dengan menerapkan Multi-Source BFS 7.C pada peta zona kurir sebelum membahas teknik debugging di Bab 16. Sumber: Cormen dkk., Intro. Algorithms Ed. 4 (2022) §20.2; Skiena, Algorithm Design Manual Ed. 3 (2020) §7.6.</p>
<h4>Kesalahan umum</h4>
<p>Menjalankan BFS terpisah untuk setiap hub (O(K_hubs · R · C) yang melampaui batas waktu jika hub ratusan) alih-alih satu Multi-Source BFS.</p>
</details>
</details>
<details>
<summary><h2>Bab 16: Debugging Rekursi, Edge Cases, & Optimasi</h2></summary>
<p><strong>Catatan:</strong> Bab ini membekali kandidat dengan keterampilan defensif sebelum menekan tombol Run: memeriksa kasus tepi, menelusuri pohon rekursi secara manual, menghindari stack overflow, dan menjawab follow-up skala industri.</p>
<details>
<summary><h3>A. Checklist Edge Cases Wajib: Tree Kosong, Skewed Tree, Graf Terputus, & Duplikat</h3></summary>
<p><strong>Catatan:</strong> Sekitar 40% penalti wawancara terjadi bukan karena algoritma utama salah, melainkan kegagalan pada input tepi minimal atau degenerasi struktur.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Melakukan audit cepat terhadap kode Tree, Graph, dan Backtracking sebelum eksekusi menggunakan daftar periksa kasus tepi standar.</p>
<h4>Poin bahasan</h4>
<ul><li>Tree & BST: root is None, pohon berjumlah 1 simpul, nilai node negatif atau bernilai INT_MIN/INT_MAX</li><li>Skewed Tree (seperti Linked List miring): kedalaman H = N yang menguji batas tumpukan rekursi</li><li>Graf: N = 0 atau 1, graf tidak terhubung (disconnected components), self-loop (u→u), dan parallel edges</li><li>Backtracking: input array kosong [], target = 0, semua elemen identik [2,2,2,2]</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Kasus tepi (edge case) adalah kondisi batas domain input yang memicu jalur eksekusi berbeda dari kasus rata-rata dan rentan menyebabkan NullPointerException, off-by-one, atau infinite loop.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Protokol 30 detik sebelum selesai: uji fungsi secara mental terhadap (1) input kosong/None, (2) ukuran 1 elemen, (3) struktur degenerasi (rantai lurus / graf terputus), dan (4) nilai ekstrem (negatif, 0, duplikat).</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada Validate BST, inisialisasi batas dengan float('-inf') dan float('inf') mencegah kegagalan jika nilai root adalah -2^31. Pada Number of Connected Components, jika edges = [] dan n = 5, hasil wajib 5 (bukan 0 atau 1). Latihan: Sebutkan dua kasus tepi yang wajib diuji pada fungsi Validate BST selain pohon kosong.</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada kasus tepi algoritmik di wawancara; validasi tipe/skema API produksi dibahas pada Buku 26.</p>
<h4>Keterkaitan</h4>
<p>Membuka Bab 16 dengan daftar periksa kasus tepi lintas Bab 1–15 sebagai gerbang awal sebelum melacak state rekursi pada 16.B. Sumber: McDowell, Cracking the Coding Interview Ed. 6 (2015) §6; Aziz dkk., Elements of Programming Interviews in Python (2016) §1.</p>
<h4>Kesalahan umum</h4>
<p>Menggunakan nilai sentinel seperti -1 atau 0 untuk menyatakan tidak ada jawaban/batas bawah padahal input soal mengizinkan nilai negatif.</p>
</details>
<details>
<summary><h3>B. Menggambar Pohon Rekursi & Melacak State Variabel Lokal vs Global</h3></summary>
<p><strong>Catatan:</strong> Bug paling sulit dideteksi pada rekursi berasal dari kebocoran mutasi objek bersama (list/dict/set) antar cabang.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menelusuri eksekusi rekursi secara visual melalui pohon panggilan serta membedakan parameter immutable (by-value) dan mutable (by-reference).</p>
<h4>Poin bahasan</h4>
<ul><li>Menggambar simpul pohon dengan label argumen fungsi dan nilai kembali (return value)</li><li>Variabel lokal baru (misal path + [x]) vs mutasi in-place (path.append(x) + path.pop())</li><li>Bahaya variabel kelas/nonlocal (misal self.ans) yang tidak direset atau tidak di-backtrack</li><li>Memisahkan nilai yang dikembalikan ke induk (return) vs pembaruan akumulator global (diameter/max_sum)</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Kebocoran state rekursif terjadi ketika mutasi pada objek referensi (seperti list atau set) di satu cabang memengaruhi cabang saudara atau induk karena lupa dikembalikan ke kondisi semula.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Aturan emas: jika meneruskan list/set sebagai argumen tanpa salinan baru, setiap append/add WAJIB dipasangkan simetris dengan pop/remove tepat setelah pemanggilan rekursif.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada Path Sum II atau Word Search, jika cabang kiri memanggil path.append(4) lalu kembali tanpa path.pop(), cabang kanan akan mewarisi angka 4 yang salah (state leak). Sebaliknya, meneruskan path + [node.val] membuat salinan baru per cabang sehingga aman dari kebocoran dengan biaya O(H) per salinan. Latihan: Mengapa memanggil path.append(x) tanpa path.pop() pada Path Sum II merusak hasil cabang saudara berikutnya?</p>
<h4>Batas Cakupan</h4>
<p>Berlaku untuk paradigma rekursi prosedural/OOP (Python, Java, C++); bahasa fungsional murni menggunakan struktur data persisten.</p>
<h4>Keterkaitan</h4>
<p>Melengkapi audit kasus tepi 16.A dengan pelacakan mutasi objek referensi agar siap menghitung kompleksitas tepatnya di 16.C. Sumber: Aziz dkk., Elements of Programming Interviews in Python (2016) §15.1; Cormen dkk., Intro. Algorithms Ed. 4 (2022) §4.</p>
<h4>Kesalahan umum</h4>
<p>Meneruskan referensi list/set bersama antar-cabang rekursi tanpa mengembalikannya (pop/remove) sebelum cabang berikutnya berjalan.</p>
</details>
<details>
<summary><h3>C. Analisis Kompleksitas Waktu Rekursi: O(N), O(B^D), O(N!) & Ruang Call Stack</h3></summary>
<p><strong>Catatan:</strong> Pewawancara selalu menanyakan kompleksitas waktu dan ruang di akhir sesi; jawaban yang tepat memisahkan biaya penyalinan dari jumlah simpul pohon rekursi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menghitung kompleksitas waktu dan ruang tepat untuk algoritma Tree, Graph, dan Backtracking menggunakan metode jumlah simpul pohon rekursi.</p>
<h4>Poin bahasan</h4>
<ul><li>Tree/Graph Traversal: setiap simpul dikunjungi O(1) kali → O(V + E) waktu, O(H) atau O(V) ruang</li><li>Backtracking B^D (contoh Phone Number/Subsets): jumlah simpul internal + daun × kerja di daun</li><li>Backtracking N! (contoh Permutations/N-Queens): jumlah permutasi × biaya salinan path[:]</li><li>Menghitung ruang tumpukan rekursi (call stack) secara terpisah dari ruang output</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Total kerja rekursi W = ∑_{v ∈ Pohon_Rekursi} kerja(v), sering disederhanakan menjadi (jumlah simpul daun × biaya penyalinan solusi) ketika daun mendominasi.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Subsets: 2^N daun, panjang rata-rata N/2 → O(N · 2^N). Permutations: ∑_{k=1..N} P(N, k) ≤ e·N! simpul, ditambah N! salinan berukuran N → O(N · N!).</p>
<h4>Contoh &amp; latihan</h4>
<p>Melanjutkan analisis O(H) pohon pada 1.B, pada Backtracking Subsets untuk N=10 jumlah daun adalah 2^10 = 1.024 dengan panjang salinan rata-rata 5 (≈ 5.120 operasi), sedangkan pada Permutations N=10 terdapat 10! = 3.628.800 daun × 10 salinan (≈ 3,6×10^7 operasi) yang menjelaskan batas N ≤ 12 di wawancara. Latihan: Jika batas waktu wawancara 10^7 operasi, berapa perkiraan N maksimum yang aman untuk algoritma Permutations O(N · N!)?</p>
<h4>Batas Cakupan</h4>
<p>Analisis asimtotik worst-case standar wawancara; analisis amortisasi lanjutan hanya berlaku untuk DSU (O(α(N))) dan Morris Traversal.</p>
<h4>Keterkaitan</h4>
<p>Melanjutkan analisis O(H) dari 1.B ke perhitungan kompleksitas pohon rekursi Backtracking sebelum mencegah stack overflow di 16.D. Sumber: Cormen dkk., Intro. Algorithms Ed. 4 (2022) §4.4–§4.5; McDowell, Cracking the Coding Interview Ed. 6 (2015) §6.</p>
<h4>Kesalahan umum</h4>
<p>Menjawab kompleksitas ruang DFS Tree sebagai O(1) (melupakan call stack O(H)), atau menyebut kompleksitas Subsets sebagai O(2^N) tanpa faktor N dari penyalinan array.</p>
</details>
<details>
<summary><h3>D. Mencegah Stack Overflow pada Input Dalam: Konversi Rekursi ke Iteratif</h3></summary>
<p><strong>Catatan:</strong> Di Python batas rekursi default hanya 1000 frame; pada graf atau pohon miring berukur 10^5 simpul, rekursi akan langsung crash.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mengonversi algoritma DFS rekursif (termasuk post-order dan pelacakan state) menjadi iteratif menggunakan explicit stack.</p>
<h4>Poin bahasan</h4>
<ul><li>Batas default sys.getrecursionlimit() di Python (~1000) dan risiko segfault di C++/Java pada kedalaman 10^5</li><li>Melanjutkan konversi traversal Tree di 1.D ke graf bersiklus dan grid besar 1000×1000</li><li>DFS Graf iteratif memakai stack + penandaan visited saat push/pop untuk menghindari RecursionError</li><li>Backtracking iteratif dengan menyimpan (state, idx_pilihan) serta aksi undo eksplisit saat turun dari stack</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Explicit stack menggantikan tumpukan panggilan sistem (call stack) dengan struktur data stack di heap memori yang kapasitasnya jauh lebih besar.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pola Flood Fill / DFS Graf iteratif: stack = [(sr, sc)]; tandai visited saat push; selama stack tidak kosong: (r, c) = stack.pop(), dorong tetangga valid ke stack. Untuk Backtracking iteratif, simpan pasangan (level, next_choice_idx) di stack.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada grid kosong 1000×1000 (10^6 sel), Flood Fill DFS rekursif menembus kedalaman &gt; 1000 dan memicu RecursionError di Python. Mengubahnya ke stack = [(sr, sc)] iteratif memproses seluruh 10^6 sel di heap memori dalam O(R·C) tanpa stack overflow. Latihan: Mengapa mengubah Flood Fill rekursif menjadi stack iteratif mencegah RecursionError pada grid 1000×1000 di Python?</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada konversi rekursi ke iteratif untuk Tree dan Graph; konversi Tail-Call Optimization di tingkat kompilator tidak dibahas.</p>
<h4>Keterkaitan</h4>
<p>Memperluas konversi stack eksplisit Tree dari 1.D ke graf bersiklus dan grid besar sebelum membahas skala terdistribusi di 16.E. Sumber: Aziz dkk., Elements of Programming Interviews in Python (2016) §9.7; Sedgewick & Wayne, Algorithms Ed. 4 (2011) §4.1.</p>
<h4>Kesalahan umum</h4>
<p>Menggunakan sys.setrecursionlimit(10**6) saja tanpa sadar bahwa memori stack OS tetap terbatas dan bisa crash pada lingkungan produksi/hakim tertentu.</p>
</details>
<details>
<summary><h3>E. Menjawab Follow-Up Skala Besar: Graf Terdistribusi, Streaming, & Parallel BFS</h3></summary>
<p><strong>Catatan:</strong> Kandidat tingkat senior sering diuji dengan pertanyaan: 'Bagaimana jika graf tidak muat di RAM satu mesin?' atau 'Bagaimana jika sisi datang terus-menerus?'</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menyusun jawaban arsitektural ringkas dan akurat untuk pertanyaan follow-up skala besar pada masalah graf dan pohon.</p>
<h4>Poin bahasan</h4>
<ul><li>Partisi graf antar-mesin (sharding berdasarkan vertex ID vs edge-cut) dan biaya komunikasi jaringan</li><li>Parallel/Level-Synchronous BFS (Pregel / GraphX) serta Bidirectional BFS untuk menekan hop jaringan</li><li>Streaming edges: mengapa DSU cocok untuk kueri konektivitas inkremental tanpa menyimpan seluruh graf</li><li>Caching hasil kueri graf yang sering diakses (misal LCA atau jarak hub) di lapisan memori terdistribusi</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Pemrosesan graf terdistribusi membagi simpul V ke K partisi mesin dan mengeksekusi penelusuran dalam putaran sinkron (supersteps) lewat pertukaran pesan antar-partisi.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Strategi optimasi jaringan: minimalkan jumlah superstep (gunakan Bidirectional BFS) dan gunakan batching pesan antar-partisi untuk simpul berderajat sangat tinggi (supernodes).</p>
<h4>Contoh &amp; latihan</h4>
<p>Follow-up Word Ladder atau Koneksi Sosial untuk 1 miliar pengguna: simpan adjacency list terpartisi dengan hash(user_id) % K, jalankan Bidirectional BFS secara paralel per lapisan, dan simpan cache pasangan populer. Ini menunjukkan pemahaman sistem tanpa keluar dari konteks algoritma. Latihan: Dalam graf sosial terdistribusi antar-mesin, mengapa Bidirectional BFS lebih unggul daripada BFS satu arah?</p>
<h4>Batas Cakupan</h4>
<p>Konseptual tingkat wawancara algoritma senior; desain sistem terdistribusi mendalam (consistent hashing, Paxos/Raft) dibahas pada Buku 26.</p>
<h4>Keterkaitan</h4>
<p>Menutup Bab 16 dengan menjembatani algoritma satu mesin ke arsitektur graf terdistribusi (Buku 26) sebelum latihan sprint di Bab 17. Sumber: McDowell, Cracking the Coding Interview Ed. 6 (2015) §9.2; Kleppmann, Designing Data-Intensive Applications (2017) §2.</p>
<h4>Kesalahan umum</h4>
<p>Langsung melompat ke istilah arsitektur tanpa mengaitkannya dengan struktur data inti (misal lupa menyebut mengapa BFS biasa boros round-trip jaringan antar-partisi).</p>
</details>
</details>
<details>
<summary><h2>Bab 17: Bank Latihan & Simulasi Sprint 45 Menit</h2></summary>
<p><strong>Catatan:</strong> Bab ini berisi 4 paket simulasi wawancara berwaktu 45 menit (lengkap dengan skenario follow-up pewawancara) serta rubrik penilaian mandiri untuk mengukur kesiapan kandidat.</p>
<details>
<summary><h3>A. Simulasi Sprint 1: Tree & BST (25 Menit Inti + 20 Menit Follow-Up)</h3></summary>
<p><strong>Catatan:</strong> Menguji kecepatan membangun traversal rekursif/iteratif dan beradaptasi saat pewawancara mengubah syarat soal.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menyelesaikan dua soal Tree & BST beruntun dalam 45 menit sambil menjelaskan kompleksitas dan melakukan dry-run manual.</p>
<h4>Poin bahasan</h4>
<ul><li>Soal Inti (20 menit): Lowest Common Ancestor of a Binary Tree + validasi kasus salah satu simpul tidak ada</li><li>Follow-Up 1 (10 menit): Bagaimana jika diberikan pointer parent? (ubah menjadi titik temu dua linked list O(1) ruang)</li><li>Soal Kedua (15 menit): Kth Smallest Element in a BST menggunakan inorder iteratif</li><li>Follow-Up 2: Bagaimana jika BST sering dimodifikasi (insert/delete) dan kueri k-th sering dipanggil? (augmented subtree_size)</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Sprint simulasi mengukur kemampuan menyelesaikan masalah dari klarifikasi, desain, penulisan kode bersih, hingga verifikasi kasus uji dalam batas waktu nyata.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Alokasi waktu 45 menit: 5 menit klarifikasi & contoh → 10 menit desain & kompleksitas → 15 menit implementasi → 10 menit dry-run & edge cases → 5 menit follow-up.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada Follow-Up 2 Kth Smallest, menambahkan atribut left_count pada setiap TreeNode menurunkan kompleksitas kueri dari O(H + k) menjadi O(H) dengan biaya pembaruan O(H) saat insert/delete. Latihan: Dalam simulasi 45 menit, kapan waktu terbaik untuk mengklarifikasi batasan input dan melakukan dry-run manual?</p>
<h4>Batas Cakupan</h4>
<p>Soal latihan berfokus pada Tree & BST (Bab 1–5); gunakan pengatur waktu nyata tanpa bantuan autocomplete IDE.</p>
<h4>Keterkaitan</h4>
<p>Menguji penguasaan Tree & BST (Bab 1–5) dalam simulasi berwaktu sebelum melanjutkan ke simulasi Grid & Toposort di 17.B. Sumber: McDowell, Cracking the Coding Interview Ed. 6 (2015) §4.5, §4.8; Aziz dkk., Elements of Programming Interviews in Python (2016) §9.4, §14.1.</p>
<h4>Kesalahan umum</h4>
<p>Langsung menulis kode pada menit ke-1 tanpa menyepakati asumsi (misal apakah nilai simpul unik, atau apakah p dan q dijamin ada di dalam pohon).</p>
</details>
<details>
<summary><h3>B. Simulasi Sprint 2: Grid 2D & Topological Sort (45 Menit)</h3></summary>
<p><strong>Catatan:</strong> Menguji ketepatan memilih Multi-Source BFS pada grid dan Kahn's Algorithm pada graf ketergantungan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menyelesaikan kombinasi soal graf implisit dan eksplisit dalam satu sesi 45 menit bebas bug off-by-one dan siklus.</p>
<h4>Poin bahasan</h4>
<ul><li>Soal 1 (20 menit): Rotting Oranges (Multi-Source BFS) dengan penanganan awal fresh == 0</li><li>Soal 2 (25 menit): Course Schedule II (Kahn's Algorithm) + laporan deteksi siklus</li><li>Verifikasi wajib: penandaan visited saat push pada BFS dan arah sisi b → a pada prasyarat</li><li>Dry-run wajib pada kasus grid kosong, tidak ada jeruk segar, dan graf 2-simpul saling bergantung</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Target kelulusan Sprint 2 adalah menulis kedua solusi secara terstruktur dengan kompleksitas optimal O(R·C) dan O(V + E) tanpa kesalahan batas indeks.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Cek cepat Sprint 2: (1) Apakah fresh == 0 langsung return 0? (2) Apakah queue hanya menaikkan menit bila ada sel baru terinfeksi? (3) Apakah len(order) == numCourses diperiksa di akhir Kahn?</p>
<h4>Contoh &amp; latihan</h4>
<p>Jika numCourses=2 dan prerequisites=[[0,1],[1,0]], indegree=[1,1], queue awal kosong, order=[], len(order)≠2 sehingga fungsi mengembalikan [] sesuai kontrak soal. Latihan: Pada Course Schedule II dengan prasyarat [[1,0],[2,1],[0,2]], berapa panjang order yang dikembalikan Kahn?</p>
<h4>Batas Cakupan</h4>
<p>Mencakup materi Bab 7 dan Bab 9; soal Shortest Path berbobot disimulasikan terpisah pada Sprint 4.</p>
<h4>Keterkaitan</h4>
<p>Menguji kecepatan implementasi materi Bab 7 dan Bab 9 secara beruntun sebelum masuk ke simulasi Backtracking di 17.C. Sumber: Cormen dkk., Intro. Algorithms Ed. 4 (2022) §20.2, §20.4; Laaksonen, Competitive Programmer's Handbook (2018) §12.2, §16.1.</p>
<h4>Kesalahan umum</h4>
<p>Menghabiskan terlalu banyak waktu menulis boilerplate kelas Node atau lupa mengecek kasus fresh == 0 di awal Rotting Oranges (mengembalikan -1 padahal seharusnya 0).</p>
</details>
<details>
<summary><h3>C. Simulasi Sprint 3: Backtracking & Pruning (45 Menit)</h3></summary>
<p><strong>Catatan:</strong> Menguji ketepatan menangani duplikat serta kemampuan menulis pruning yang bersih di bawah tekanan waktu.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menyelesaikan soal kombinasi berduplikat dan pencarian jalur grid backtracking dalam waktu 45 menit dengan analisis kompleksitas tepat.</p>
<h4>Poin bahasan</h4>
<ul><li>Soal 1 (20 menit): Combination Sum II (input berduplikat, sekali pakai) dengan sort + skip i &gt; start</li><li>Soal 2 (25 menit): Word Search I pada papan 2D beserta optimasi pruning frekuensi huruf</li><li>Penjelasan lisan yang jelas tentang perbedaan i &gt; start vs i &gt; 0 dan alasan memulihkan board[r][c]</li><li>Analisis kompleksitas waktu eksponensial O(2^N) dan O(R·C · 3^L) secara akurat</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Kesiapan Sprint 3 diukur dari kemampuan menghasilkan kode backtracking bebas kebocoran state (mutasi list/board terpulihkan simetris) pada percobaan pertama.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Invarian Backtracking: sebelum setiap return True/False atau keluar dari loop, pastikan setiap modifikasi in-place (append atau board[r][c] = '#') dikembalikan ke nilai semula.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada Combination Sum II dengan candidates=[10,1,2,7,6,1,5], target=8: setelah sort → [1,1,2,5,6,7,10]. Cabang dari indeks 0 (nilai 1) menghasilkan [1,1,6], [1,2,5], [1,7]; cabang indeks 1 (nilai 1) dilewati karena 1 &gt; 0 dan nums[1]==nums[0]. Latihan: Pada Word Search I, mengapa melakukan prapemeriksaan frekuensi karakter di papan dapat memangkas TLE lebih awal?</p>
<h4>Batas Cakupan</h4>
<p>Mencakup materi Bab 12 dan 13.B; soal N-Queens/Sudoku lebih cocok sebagai latihan pendalaman terpisah.</p>
<h4>Keterkaitan</h4>
<p>Menguji ketelitian pruning dan deduplikasi materi Bab 12–13 sebelum menghadapi paket soal Hard campuran di 17.D. Sumber: Aziz dkk., Elements of Programming Interviews in Python (2016) §15.4–§15.5; McDowell, Cracking the Coding Interview Ed. 6 (2015) §8.4.</p>
<h4>Kesalahan umum</h4>
<p>Lupa mengurutkan candidates di Combination Sum II atau lupa bahwa Word Search bisa dimulai dari sel manapun di papan.</p>
</details>
<details>
<summary><h3>D. Simulasi Sprint 4: Soal Hard Campuran (Word Ladder II, Alien Dict, Max Path Sum, N-Queens)</h3></summary>
<p><strong>Catatan:</strong> Simulasi tingkat perusahaan teknologi papan atas (FAANG/Big Tech) yang menuntut penggabungan beberapa pola sekaligus.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Melatih pemecahan satu soal Hard utuh dalam 45 menit dengan dekomposisi fungsi pembantu yang rapi dan bebas bug logika.</p>
<h4>Poin bahasan</h4>
<ul><li>Pilihan Paket A: Word Ladder (Bidirectional BFS) → perluasan ke Word Ladder II (BFS DAG + Backtracking)</li><li>Pilihan Paket B: Alien Dictionary (ekstraksi sisi + edge case prefiks ilegal + Kahn's Algorithm)</li><li>Pilihan Paket C: Binary Tree Maximum Path Sum (pemisahan nilai balik gain vs self.max_sum)</li><li>Pilihan Paket D: N-Queens (pemodelan baris-per-baris + 3 set kolom/diagonal O(1))</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Soal tingkat Hard di wawancara umumnya menggabungkan 2 pola Medium (misalnya BFS + Backtracking pada Word Ladder II, atau String Parsing + Topological Sort pada Alien Dictionary).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Strategi soal Hard: pecah solusi menjadi fungsi pembantu modular (misal build_graph() lalu topo_sort()) dan uji tiap modul secara terpisah saat dry-run.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada Word Ladder II, Fase 1 BFS membangun graf jarak terpendek parents[word] (berhenti tepat di level endWord ditemukan) agar Fase 2 DFS backtracking dari endWord ke beginWord hanya menelusuri lintasan terpendek tanpa cabang sia-sia. Latihan: Mengapa Word Ladder II memisahkan fase BFS pembangunan parent DAG dari fase DFS penyusunan lintasan?</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada satu soal Hard per sesi 45 menit; tidak disarankan menggabungkan dua soal Hard dalam satu sesi simulasi.</p>
<h4>Keterkaitan</h4>
<p>Menggabungkan pola BFS, Toposort, Tree DFS, dan Backtracking dari seluruh bab untuk dinilai dengan rubrik pada 17.E. Sumber: McDowell, Cracking the Coding Interview Ed. 6 (2015) §17.22; Laaksonen, Competitive Programmer's Handbook (2018) §16.1, §5.2.</p>
<h4>Kesalahan umum</h4>
<p>Menulis seluruh logika Fase 1 dan Fase 2 dalam satu fungsi monolitik raksasa sehingga sulit di-debug ketika terjadi kegagalan pada satu kasus uji.</p>
</details>
<details>
<summary><h3>E. Rubrik Evaluasi Mandiri & Strategi Komunikasi Saat Live Coding</h3></summary>
<p><strong>Catatan:</strong> Kandidat yang diam membisu saat berpikir membuat pewawancara tidak dapat menilai alur penalaran mereka.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mengevaluasi hasil simulasi menggunakan rubrik objektif 4 dimensi dan menerapkan pola komunikasi proaktif selama sesi live coding.</p>
<h4>Poin bahasan</h4>
<ul><li>Empat dimensi penilaian: (1) Pemecahan Masalah & Algoritma, (2) Kualitas Kode, (3) Komunikasi, (4) Verifikasi/Testing</li><li>Teknik 'Think Aloud': sebutkan brute-force terlebih dahulu dalam 1 menit, lalu jelaskan bottleneck-nya</li><li>Menulis kerangka fungsi dan tanda tangan pembantu sebelum mengisi detail agar waktu aman</li><li>Melakukan dry-run baris demi baris dengan tabel variabel kecil (2–4 elemen) untuk menemukan bug sebelum pewawancara</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Rubrik kelulusan wawancara teknis menilai kemampuan kandidat menghasilkan solusi optimal yang bersih, terverifikasi pada kasus tepi, dan dikomunikasikan secara kolaboratif.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Skor kesiapan mandiri (0–4 per dimensi): target minimal ≥ 3 di semua dimensi (solusi optimal ditemukan dengan maksimal 1 petunjuk kecil, kode bersih tanpa bug fatal, dry-run mandiri menemukan kasus tepi).</p>
<h4>Contoh &amp; latihan</h4>
<p>Saat menghadapi soal graf baru, ucapkan: 'Ini bisa dimodelkan sebagai graf berarah di mana tugas adalah simpul. Pendekatan awal dengan DFS mendeteksi siklus dalam O(V+E), atau kita bisa pakai Kahn's Algorithm agar sekaligus mendapat urutan eksekusi.' Latihan: Apa fungsi utama teknik 'Think Aloud' selama 1 menit pertama sebelum menulis kode pada sesi live coding?</p>
<h4>Batas Cakupan</h4>
<p>Khusus strategi wawancara teknis algoritma/struktur data; strategi wawancara Behavioral (STAR) dan System Design dibahas di Buku 26.</p>
<h4>Keterkaitan</h4>
<p>Menutup Bab 17 dengan rubrik evaluasi simulasi agar siap merangkum seluruh peta pola Buku 23 pada Bab 18. Sumber: McDowell, Cracking the Coding Interview Ed. 6 (2015) §7; Aziz dkk., Elements of Programming Interviews in Python (2016) §1.</p>
<h4>Kesalahan umum</h4>
<p>Menghapus kode yang sudah ditulis secara panik saat menemui bug di menit ke-35 alih-alih menelusuri tabel variabel untuk memperbaiki satu baris kondisi.</p>
</details>
</details>
<details>
<summary><h2>Bab 18: Peta Pemilihan Pola & Jembatan ke Buku 24</h2></summary>
<p><strong>Catatan:</strong> Bab penutup ini merangkum seluruh pola Buku 23 ke dalam pohon keputusan cepat, matriks perbandingan kompleksitas 25 pola inti, dan jembatan transisi menuju Dynamic Programming di Buku 24.</p>
<details>
<summary><h3>A. Pohon Keputusan Pola Tree & BST (Traversal vs Properti vs LCA vs Modifikasi)</h3></summary>
<p><strong>Catatan:</strong> Membaca kata kunci soal Tree selama 10 detik pertama langsung mengarahkan ke pola traversal yang tepat.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Memilih secara tepat antara Preorder, Inorder, Postorder, BFS Level-Order, dan Properti BST berdasarkan pertanyaan soal.</p>
<h4>Poin bahasan</h4>
<ul><li>Butuh hasil per kedalaman/level atau jarak minimum ke daun → BFS Level-Order (Queue)</li><li>Butuh informasi dari kedua anak sebelum memutuskan nilai di induk (height, diameter, max path sum, LCA) → Postorder DFS</li><li>Memanfaatkan keterurutan pada BST (validasi, k-th smallest, BST iterator) → Inorder DFS atau pencabangan O(H)</li><li>Membuat salinan/serialisasi/jalur dari akar ke daun → Preorder DFS</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Klasifikasi pola pohon memetakan arah aliran informasi: top-down (Preorder, bawa state dari akar), bottom-up (Postorder, gabungkan hasil anak), dan terurut (Inorder pada BST).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Heuristik cepat: 'level/terdekat' → BFS; 'terurut/k-th/BST' → Inorder; 'diameter/seimbang/LCA/subtree' → Postorder; 'jalur dari akar/serialize' → Preorder.</p>
<h4>Contoh &amp; latihan</h4>
<p>Soal 'cari kedalaman minimum pohon' (Minimum Depth) → BFS lebih cepat berhenti pada daun pertama di level atas dibanding DFS yang menelusuri seluruh pohon. Soal 'apakah pohon seimbang tinggi?' → Postorder mengembalikan -1 jika sub-pohon tidak seimbang. Latihan: Untuk mencari kedalaman minimum pohon biner (Minimum Depth), pola traversal mana yang berhenti lebih cepat: BFS atau DFS?</p>
<h4>Batas Cakupan</h4>
<p>Merangkum Bab 1–5 untuk pohon biner/N-ary statis; kueri rentang dinamis pada array (Segment Tree/Fenwick) berada di ranah kompetisi pemrograman (Buku 25).</p>
<h4>Keterkaitan</h4>
<p>Merangkum pemilihan pola Tree & BST (Bab 1–5) ke dalam pohon keputusan cepat sebelum memetakan pola graf pada 18.B. Sumber: Aziz dkk., Elements of Programming Interviews in Python (2016) §9, §14; McDowell, Cracking the Coding Interview Ed. 6 (2015) §4.</p>
<h4>Kesalahan umum</h4>
<p>Memakai BFS ketika soal meminta jarak jalur antar dua daun sembarang (Diameter) yang jauh lebih mudah dengan Postorder DFS.</p>
</details>
<details>
<summary><h3>B. Pohon Keputusan Pola Graf Wawancara (Grid vs DAG vs Shortest Path vs DSU)</h3></summary>
<p><strong>Catatan:</strong> Menentukan algoritma graf dalam 15 detik berdasarkan jenis sisi (berarah/tak berarah, berbobot/tidak) dan tujuan kueri.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Memetakan karakteristik graf pada soal wawancara langsung ke BFS, DFS, Kahn's Algorithm, Dijkstra, Bellman-Ford K-stops, atau DSU.</p>
<h4>Poin bahasan</h4>
<ul><li>Jarak terpendek tanpa bobot (grid, word ladder, state-space) → BFS (atau Multi-Source / Bidirectional BFS)</li><li>Urutan prasyarat / deteksi siklus pada graf berarah (DAG) → Kahn's Algorithm (BFS Indegree) atau DFS 3-warna</li><li>Jarak terpendek berbobot non-negatif → Dijkstra (Min-Heap); jika ada batas K stops → Bellman-Ford K+1 iterasi</li><li>Penggabungan komponen dinamis, deteksi siklus tak berarah, atau komponen berdasar atribut → Union-Find (DSU)</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Pemilihan algoritma graf ditentukan oleh empat sumbu: arah sisi (berarah vs tak berarah), bobot sisi (seragam vs non-negatif vs negatif/terbatas), bentuk (grid implisit vs eksplisit), dan tujuan (keterjangkauan vs jarak vs urutan).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Alur keputusan: Ada bobot? Jika Tidak → BFS/DFS/Kahn/DSU. Jika Ya & semua w ≥ 0 tanpa batas stop → Dijkstra. Jika ada batas K stops → Bellman-Ford terbatas. Jika butuh semua titik terhubung berbiaya minimum → MST (Prim/Kruskal).</p>
<h4>Contoh &amp; latihan</h4>
<p>Soal 'Accounts Merge' menanyakan pengelompokan transitif tak berarah → DSU (Bab 11). Soal 'Cheapest Flights Within K Stops' memiliki bobot dan batas hop → Bellman-Ford K+1 iterasi (10.D). Soal 'Rotting Oranges' memiliki banyak sumber tanpa bobot → Multi-Source BFS (7.C). Latihan: Jika soal menanyakan rute termurah dengan maksimal 2 transit pada graf berbobot positif, algoritma mana yang tepat?</p>
<h4>Batas Cakupan</h4>
<p>Menjangkau graf skala wawancara standar (Bab 7–11); algoritma lanjut seperti Dinic's Max-Flow atau Tarjan's Bridges dibahas di Buku 11 & Buku 25.</p>
<h4>Keterkaitan</h4>
<p>Merangkum pemilihan pola graf wawancara (Bab 7–11) sebagai pasangan peta Tree di 18.A dan peta Backtracking di 18.C. Sumber: Cormen dkk., Intro. Algorithms Ed. 4 (2022) §19–§22; Laaksonen, Competitive Programmer's Handbook (2018) §11–§16.</p>
<h4>Kesalahan umum</h4>
<p>Menggunakan Dijkstra untuk graf tanpa bobot (menambah faktor log V yang tidak perlu dibanding BFS O(V + E)), atau memakai BFS biasa untuk graf berbobot.</p>
</details>
<details>
<summary><h3>C. Pohon Keputusan Pola Backtracking & Divide-and-Conquer</h3></summary>
<p><strong>Catatan:</strong> Membedakan pola indeks start (kombinasi/subset) vs array used (permutasi) vs pemotongan string vs Divide & Conquer.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Memilih struktur parameter rekursi dan aturan deduplikasi yang tepat untuk masalah kombinatorial maupun pemecahan ekspresi.</p>
<h4>Poin bahasan</h4>
<ul><li>Subsets / Combinations (urutan tidak penting): gunakan parameter start, lanjut i + 1 (sekali pakai) atau i (boleh ulang)</li><li>Permutations (urutan penting): gunakan array used[i] atau Counter frekuensi</li><li>Input memiliki duplikat: wajib urutkan dulu, lalu lewati i &gt; start and nums[i] == nums[i-1] (atau not used[i-1] untuk permutasi)</li><li>Sub-masalah membagi ekspresi/rentang secara independen lalu menggabungkan hasilnya → Divide & Conquer + Memoization</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Taksonomi backtracking memisahkan pola berdasarkan dua hal: apakah urutan pemilihan membedakan hasil (permutasi vs kombinasi) dan apakah elemen boleh dipilih berulang.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Kombinasi unik = start + i + 1; Kombinasi ulang = start + i; Permutasi = loop 0..N-1 + used[]; Pemotongan string = loop end dari start..N-1 + cek valid(s[start:end+1]).</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada soal 'Generate Parentheses', tidak ada array input, melainkan dua penghitung invarian (open, close). Pada 'Palindrome Partitioning', tiap langkah memotong prefiks valid dan meneruskan start = end + 1. Latihan: Untuk membangkitkan semua subset unik dari array berduplikat, parameter dan kondisi skip apa yang wajib digunakan?</p>
<h4>Batas Cakupan</h4>
<p>Khusus pembangkitan struktur atau solusi lengkap (Bab 12–14); jika hanya menanyakan jumlah cara atau nilai optimum, beralih ke Buku 24.</p>
<h4>Keterkaitan</h4>
<p>Melengkapi pohon keputusan Tree (18.A) dan Graf (18.B) dengan taksonomi Backtracking sebelum tabel kompleksitas di 18.D. Sumber: Aziz dkk., Elements of Programming Interviews in Python (2016) §15; Laaksonen, Competitive Programmer's Handbook (2018) §5.</p>
<h4>Kesalahan umum</h4>
<p>Mencampur pola start (kombinasi) dengan array used (permutasi) sehingga menghasilkan sebagian subset yang hilang atau permutasi berduplikat.</p>
</details>
<details>
<summary><h3>D. Matriks Kompleksitas Waktu & Ruang 25 Pola Inti Buku 23</h3></summary>
<p><strong>Catatan:</strong> Referensi cepat satu halaman untuk mengkalibrasi ekspektasi kompleksitas sebelum dan sesudah menulis kode.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Merangkum kompleksitas waktu dan ruang terbaik yang dapat dicapai dari 25 pola inti Tree, BST, Linked List, Graph, dan Backtracking.</p>
<h4>Poin bahasan</h4>
<ul><li>Tree/BST DFS & BFS standar: Waktu O(N), Ruang O(H) atau O(W); Morris Traversal: Waktu O(N), Ruang O(1)</li><li>Grid BFS/DFS & Multi-Source BFS: Waktu O(R·C), Ruang O(R·C); Dijkstra Grid: Waktu O(R·C log(R·C))</li><li>Graf Eksplisit (Clone, Siklus, Bipartit, Kahn): Waktu O(V + E), Ruang O(V + E)</li><li>DSU: Waktu O(E · α(V)), Ruang O(V); Subsets: O(N · 2^N); Permutations: O(N · N!)</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Matriks kompleksitas menyajikan batas atas asimtotik ketat (Big-O) untuk waktu eksekusi dan ruang tambahan (auxiliary space termasuk call stack, di luar output bila standar).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Ringkasan kunci: Dijkstra = O((V+E) log V); Bellman-Ford K-stops = O(K·E); Hierholzer = O(E log E); Prim Dense = O(N²); Word Search II = O(R·C · 3^L); Longest Increasing Path = O(R·C).</p>
<h4>Contoh &amp; latihan</h4>
<p>Memeriksa solusi sebelum wawancara: jika N ≤ 10^5 pada graf, solusi wajib ≤ O((V+E) log V) (misal Dijkstra/Kahn/DSU); jika N ≤ 15, solusi O(2^N) atau O(N!) (Subsets/N-Queens) masih masuk batas waktu. Latihan: Bandingkan kompleksitas ruang tambahan antara Inorder DFS standar dan Morris Traversal pada pohon N simpul.</p>
<h4>Batas Cakupan</h4>
<p>Merangkum kompleksitas algoritma yang dibahas di Bab 1–14; tidak mencakup kompleksitas struktur data lanjut seperti Fenwick/Segment Tree (Buku 25).</p>
<h4>Keterkaitan</h4>
<p>Menyatukan seluruh kompleksitas pola dari 18.A–18.C ke dalam satu matriks referensi sebelum jembatan ke Buku 24 pada 18.E. Sumber: Cormen dkk., Intro. Algorithms Ed. 4 (2022) §3; Aziz dkk., Elements of Programming Interviews in Python (2016) §1–§18.</p>
<h4>Kesalahan umum</h4>
<p>Mengabaikan faktor panjang salinan (N) pada kompleksitas waktu Subsets/Permutations atau melupakan biaya call stack O(H) pada rekursi Tree.</p>
</details>
<details>
<summary><h3>E. Jembatan ke Buku 24: Transisi dari Pohon Rekursi ke Dynamic Programming</h3></summary>
<p><strong>Catatan:</strong> Setiap algoritma Dynamic Programming top-down merupakan pohon rekursi Buku 23 yang cabang kembarnya diringkas menjadi satu tabel.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mempersiapkan transisi mulus ke Buku 24 (Wawancara Teknis: Dynamic Programming) dengan mengenali anatomi transisi Rekursi → Memoization → Tabulation.</p>
<h4>Poin bahasan</h4>
<ul><li>Langkah 1 (Buku 23): Tulis relasi rekursi brute-force dan gambar pohon keputusannya (misal House Robber / Climbing Stairs)</li><li>Langkah 2 (Transisi): Identifikasi parameter minimal yang menentukan masa depan (indeks i, sisa target)</li><li>Langkah 3 (Buku 24 - Top-Down): Tambahkan kamus/array memo[state] untuk memangkas kompleksitas dari O(2^N) ke O(N)</li><li>Langkah 4 (Buku 24 - Bottom-Up): Balik arah pengisian menjadi iteratif 1D/2D serta kompresi ruang O(1)</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Dynamic Programming = Rekursi (pola pikir Buku 23) + Memoization (penyimpanan sub-masalah tumpang tindih) dengan syarat sifat substruktur optimal terpenuhi.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Contoh transisi dari Bottom-Up Tree (Diameter / Max Path Sum pada Bab 3.C) menuju Tree DP & Array DP di Buku 24: fungsi dfs(node) yang mengembalikan tupel status ke induk berkembang menjadi relasi dp[i] = max(dp[i-1], nums[i] + dp[i-2]) pada House Robber di Buku 24.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada masalah 'Climbing Stairs' atau 'Coin Change', pohon rekursi tanpa cache bercabang eksponensial O(2^N). Dengan memetakan state sisa langkah/target ke cache memo, jumlah state unik menjadi linear O(N) atau O(N · Amount) yang menjadi inti seluruh pembahasan Buku 24. Latihan: Sebutkan dua langkah kunci mengubah fungsi rekursif pohon keputusan (Buku 23) menjadi solusi Dynamic Programming (Buku 24).</p>
<h4>Batas Cakupan</h4>
<p>Hanya menjelaskan kerangka transisi konseptual; pembahasan mendalam 1D/2D DP, Knapsack, LIS, LCS, String DP, dan Bitmask DP disajikan lengkap pada Buku 24.</p>
<h4>Keterkaitan</h4>
<p>Menutup Buku 23 dengan menghubungkan pohon rekursi dan memoization (Bab 12–14) langsung menuju Dynamic Programming di Buku 24. Sumber: McDowell, Cracking the Coding Interview Ed. 6 (2015) §8.1–§8.2; Cormen dkk., Intro. Algorithms Ed. 4 (2022) §14.1–§14.3.</p>
<h4>Kesalahan umum</h4>
<p>Mencoba langsung menghafal tabel 2D bottom-up DP di Buku 24 tanpa menguasai cara merumuskan pohon rekursi dan base case terlebih dahulu.</p>
</details>
</details>
