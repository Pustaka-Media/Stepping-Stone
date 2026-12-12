<h1>Graph Algorithms: BFS, DFS, dan Dijkstra</h1>
<h2>Daftar Bab Buku 11</h2>
<p><strong>Batas Cakupan:</strong> Algoritma graf komprehensif (representasi adjacency matrix/list/CSR, BFS, 0-1 BFS, DFS dan klasifikasi sisi, DAG &amp; Topological Sort Kahn/DFS, Tarjan Articulation Points &amp; Bridges, SCC Kosaraju/Tarjan, Dijkstra &amp; Dial, Bellman-Ford &amp; SPFA, Floyd-Warshall &amp; Johnson, implementasi MST Kruskal/Prim dengan DSU O(α(V)), Hierholzer Eulerian Path, Max-Flow Ford-Fulkerson/Edmonds-Karp/Dinic, Bipartite Matching &amp; MCMF, LCA Binary Lifting/Euler Tour, Bidirectional Dijkstra &amp; A*, serta 2-SAT). TIDAK membahas struktur data pohon dasar (Buku 01–05), bukti Teorema Master (Buku 06), Divide &amp; Conquer umum (Buku 07), tabel rekurensi DP penuh (Buku 08), bukti teori Matroid (Buku 09), atau Backtracking/Branch-and-Bound eksponensial di Buku 10.</p>
<details>
<summary><h2>Bab 1: Fondasi Graf & Representasi Memori</h2></summary>
<p><strong>Catatan:</strong> Membangun landasan definisi graf G = (V, E), pemilihan struktur penyimpanan memori (Matrix, List, Edge List), serta kelas graf khusus.</p>
<details>
<summary><h3>A. Definisi Formal Graf G = (V, E), Berarah vs Tak-Berarah, & Derajat Simpul</h3></summary>
<p><strong>Catatan:</strong> Memformalkan simpul, sisi berarah/tak-berarah, bobot, serta teorema jabat tangan (Handshaking Lemma).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu membedakan sifat graf berarah dan tak-berarah serta menghitung hubungan derajat simpul terhadap jumlah sisi.</p>
<h4>Poin bahasan</h4><ul><li>Graf G = (V, E) terdiri atas himpunan simpul V berorde n = |V| dan himpunan sisi E berukuran m = |E|.</li><li>Pada graf tak-berarah, tiap sisi {u, v} menyumbang 1 ke derajat u dan v sehingga ∑ deg(v) = 2|E|.</li><li>Pada graf berarah, tiap busur (u, v) dipisah menjadi out-degree(u) dan in-degree(v) dengan ∑ in(v) = ∑ out(v) = |E|.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Graf sederhana G = (V, E) tidak memiliki self-loop (u, u) maupun sisi ganda (multigraph); graf berbobot melengkapi fungsi w: E → ℝ.</p>
<h4>Rumus &amp; prosedur</h4><p>Handshaking Lemma: ∑_{v ∈ V} deg(v) = 2|E| (jumlah simpul berderajat ganjil selalu genap). Batas sisi graf sederhana: |E| ≤ |V|(|V|-1)/2 (tak-berarah) dan |V|(|V|-1) (berarah).</p>
<h4>Contoh &amp; latihan</h4><p>Sebuah jaringan 5 server terhubung dengan derajat [2, 3, 3, 2, 2]. Jumlah derajat = 2+3+3+2+2 = 12 (genap), sehingga tepat ada 12/2 = 6 kabel! Jika suatu graf diklaim berderajat [3, 3, 3, 2], jumlah derajatnya 11 (ganjil) → mustahil ada. Latihan: Berapa sisi maksimal pada graf berarah sederhana 10 simpul?</p>
<h4>Batas Cakupan</h4><p>Fokus: definisi dan invarian dasar graf; teori graf aljabar lanjutan (spektral/matriks Laplacian) di luar cakupan.</p>
<h4>Keterkaitan</h4><p>Menyambung transisi dari Buku 10 Bab 18.E menuju representasi memori graf di 1.B. Sumber: Cormen dkk., Intro. Algorithms Ed. 4 (2022) §B.4; Skiena, Algorithm Design Manual Ed. 3 (2020) §7.1.</p>
<h4>Kesalahan umum</h4><p>Lupa mengalikan 2 jumlah sisi graf tak-berarah saat mengalokasikan daftar ketetanggaan sehingga ruang memori hanya cukup separuh.</p>
</details>
<details>
<summary><h3>B. Representasi Adjacency Matrix vs Adjacency List vs Edge List</h3></summary>
<p><strong>Catatan:</strong> Membandingkan kompleksitas ruang dan waktu tiga struktur penyimpanan graf utama.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu memilih struktur penyimpanan graf paling tepat sesuai rasio kepadatan sisi m terhadap simpul n.</p>
<h4>Poin bahasan</h4><ul><li>Adjacency Matrix memakai tabel A[V][V]: cek keberadaan sisi (u, v) dalam O(1), tetapi butuh memori O(V^2) dan iterasi tetangga O(V).</li><li>Adjacency List memakai array daftar tetangga Adj[V]: hemat memori O(V + E) dan iterasi seluruh sisi hanya O(V + E).</li><li>Edge List menyimpan daftar pasangan (u, v, w): paling ringkas O(E) untuk diurutkan oleh Kruskal.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Graf jarang (sparse) memenuhi |E| ≪ |V|^2 (umumnya |E| = O(|V|)); graf padat (dense) memenuhi |E| = Θ(|V|^2).</p>
<h4>Rumus &amp; prosedur</h4><p>Ruang: Matrix O(V^2), List O(V + E), Edge List O(E). Cek sisi (u,v): Matrix O(1), List O(deg(u)).</p>
<h4>Contoh &amp; latihan</h4><p>Pada graf jalan raya n = 100.000 persimpangan dan m = 250.000 ruas jalan: Adjacency Matrix membutuhkan 10^{10} sel (~10 GB RAM, langsung crash!), sedangkan Adjacency List hanya menyimpan 100.000 kepala + 500.000 entri (~8 MB RAM)! Sebaliknya, pada graf lengkap n = 500 untuk Floyd-Warshall, Matrix 500×500 (~1 MB) lebih cepat. Latihan: Tentukan struktur terbaik untuk graf 2.000 simpul dan 1.500.000 sisi.</p>
<h4>Batas Cakupan</h4><p>Fokus: tiga representasi klasik; optimasi array datar CSR (Compressed Sparse Row) dibahas di Bab 17.A.</p>
<h4>Keterkaitan</h4><p>Mengimplementasikan graf 1.A ke memori sebelum memetakan kelas graf khusus di 1.C. Sumber: Cormen dkk., Intro. Algorithms Ed. 4 (2022) §20.1; Skiena, Algorithm Design Manual Ed. 3 (2020) §7.2.</p>
<h4>Kesalahan umum</h4><p>Memakai Adjacency Matrix untuk graf jarang berukuran V = 10^4 atau 10^5 yang memicu Memory Limit Exceeded dan O(V^2) pada BFS/DFS.</p>
</details>
<details>
<summary><h3>C. Graf Khusus: Graf Bipartit, DAG, Planar, & Pohon Rentang</h3></summary>
<p><strong>Catatan:</strong> Mengenali sifat struktural kelas graf khusus yang memungkinkan algoritma jauh lebih cepat dibanding graf umum.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu mengidentifikasi karakteristik graf Bipartit, DAG, Planar, dan Tree beserta batas sisinya.</p>
<h4>Poin bahasan</h4><ul><li>Graf Bipartit (V = L ∪ R, seluruh sisi antar-bagian) ekuivalen dengan graf yang tidak memiliki siklus berpanjang ganjil.</li><li>DAG (Directed Acyclic Graph) adalah graf berarah tanpa siklus berarah yang selalu memiliki urutan topologis.</li><li>Pohon (Tree) adalah graf tak-berarah terhubung tanpa siklus dengan tepat |E| = |V| - 1 sisi; graf planar memenuhi |E| ≤ 3|V| - 6.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Graf G = (V, E) adalah bipartit jika V dapat dipartisi menjadi L dan R sehingga semua (u,v) ∈ E menghubungkan L ke R; G adalah pohon jika terhubung dan asiklik.</p>
<h4>Rumus &amp; prosedur</h4><p>Pohon: |E| = |V| - 1. Planar sederhana (|V| ≥ 3): |E| ≤ 3|V| - 6 (dan ≤ 2|V| - 4 jika tanpa segitiga).</p>
<h4>Contoh &amp; latihan</h4><p>Graf siklus C_5 (5 simpul melingkar) memiliki siklus berpanjang ganjil (5) → bukan bipartit! Graf siklus C_4 (4 simpul) punya panjang 4 (genap) → bipartit dengan L={0,2}, R={1,3}. Pohon dengan 12 simpul pasti memiliki tepat 11 sisi dan selalu bersifat bipartit sekaligus planar! Latihan: Mengapa setiap pohon pasti merupakan graf bipartit?</p>
<h4>Batas Cakupan</h4><p>Fokus: pengenalan kelas graf khusus; algoritma pengujian dan aplikasinya dibahas di Bab 2, 4, 13, 14, dan 16.</p>
<h4>Keterkaitan</h4><p>Memilah jenis input graf setelah representasi 1.B, sebelum membedakan graf eksplisit dan implisit di 1.D. Sumber: Cormen dkk., Intro. Algorithms Ed. 4 (2022) §B.4–§B.5; Kleinberg & Tardos, Algorithm Design (2005) §3.4 & §3.6.</p>
<h4>Kesalahan umum</h4><p>Mengasumsikan graf berarah tanpa siklus yang graf dasarnya (undirected underlying graph) bersiklus bukan merupakan DAG.</p>
</details>
<details>
<summary><h3>D. Representasi Graf Implisit (Grid 2D & State Graph) vs Eksplisit</h3></summary>
<p><strong>Catatan:</strong> Mengolah graf yang simpul dan sisinya dibangkitkan dinamis di tempat (on-the-fly) tanpa pernah membangun Adjacency List.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu menelusuri grid 2D dan graf keadaan diskret memakai aturan transisi tetangga tanpa alokasi Adjacency List.</p>
<h4>Poin bahasan</h4><ul><li>Graf eksplisit menyimpan daftar simpul dan sisi secara fisik di memori sebelum algoritma dijalankan.</li><li>Graf implisit (seperti matriks peta R × C atau graf transformasi bitmask) menghitung tetangga melalui fungsi get_neighbors(u) saat simpul dikunjungi.</li><li>Pada grid R × C, menghindari pembangunan Adjacency List menghemat ~5× memori dan mempercepat akses cache.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Graf implisit didefinisikan secara intensional oleh keadaan awal s_0 dan fungsi pembangkit tetangga N(u), bukan daftar eksplisit E.</p>
<h4>Rumus &amp; prosedur</h4><p>Grid 4-arah R × C: setiap sel (r, c) terhubung ke (r+dr, c+dc) untuk (dr, dc) ∈ {(±1,0), (0,±1)} yang berada di dalam batas dan bukan halangan.</p>
<h4>Contoh &amp; latihan</h4><p>Pada peta 1000×1000 (10^6 sel): membangun Adjacency List menyimpan hingga 4·10^6 pointer (~64 MB ekstra), sedangkan BFS implisit cukup menyimpan array `dist[1000][1000]` dan antrean koordinat `(r, c)`. Pada masalah 'Open the Lock' (4 roda angka 0..9), 10.000 keadaan dibangkitkan implisit dengan mengubah ±1 tiap digit. Latihan: Tentukan ukuran ruang keadaan implisit pada graf transformasi kata 5 huruf.</p>
<h4>Batas Cakupan</h4><p>Fokus: graf implisit untuk BFS/Dijkstra; penelusuran ruang keputusan eksponensial (tanpa visited global) dibahas di Buku 10.</p>
<h4>Keterkaitan</h4><p>Menghubungkan graf keadaan Buku 10 Bab 18.D ke algoritma graf Buku 11, sebelum menegaskan batas cakupan di 1.E. Sumber: Skiena, Algorithm Design Manual Ed. 3 (2020) §7.5–§7.6; Laaksonen, Competitive Programmer's Handbook (2018) §12.1.</p>
<h4>Kesalahan umum</h4><p>Mengubah grid 2D statis menjadi Adjacency List lebih dulu tanpa alasan khusus, membuang waktu konstruksi dan memori.</p>
</details>
<details>
<summary><h3>E. Batas Cakupan Buku 11 vs Struktur Data Tree (Buku 01–05) & Backtracking (Buku 10)</h3></summary>
<p><strong>Catatan:</strong> Menetapkan batas wewenang Buku 11 sebagai panduan algoritma graf berwaktu polinomial dan pemisahan dengan buku sebelumnya.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu membedakan topik algoritma graf Buku 11 dari struktur data Tree dasar (Buku 01–05) dan pencarian kombinatorial (Buku 10).</p>
<h4>Poin bahasan</h4><ul><li>Buku 01–05 berfokus pada struktur data dasar (BST, AVL, Heap, Trie, Hash Table) sebagai blok bangunan.</li><li>Buku 10 berfokus pada Backtracking eksponensial (visited di-undo untuk eksplorasi semua lintasan/konfigurasi NP-Complete).</li><li>Buku 11 berfokus pada algoritma graf (BFS, DFS permanen, Shortest Path, MST, Flow, Matching, Tree Algorithms) dalam waktu polinomial.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Paradigma Graf Polinomial menandai tiap simpul visited secara permanen (atau memperbarui jarak terbaik) sehingga tiap simpul/sisi diproses terkendali dalam O(V+E) hingga O(V^3).</p>
<h4>Rumus &amp; prosedur</h4><p>Kontras utama: Backtracking (unchoose visited → O(b^d)); Graf Traversal (keep visited → O(V + E)).</p>
<h4>Contoh &amp; latihan</h4><p>Mencari apakah kota A terhubung ke kota B atau jarak terpendeknya pada peta 50.000 kota: wajib memakai BFS/Dijkstra di Buku 11 (beberapa milidetik). Sebaliknya, mencari apakah graf mempunyai Siklus Hamilton atau pewarnaan 3-warna merupakan masalah NP-Complete yang tetap berada di Buku 10. Latihan: Kelompokkan masalah Minimum Spanning Tree, Topological Sort, dan Sudoku ke Buku 09, 10, atau 11.</p>
<h4>Batas Cakupan</h4><p>Fokus: peta batas cakupan antar buku di bidang Ilmu Komputer.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 1 dan menautkan Buku 01–10, sebelum membedah algoritma BFS secara penuh di Bab 2.A. Sumber: Cormen dkk., Intro. Algorithms Ed. 4 (2022) Bab 20; Skiena, Algorithm Design Manual Ed. 3 (2020) Bab 7.</p>
<h4>Kesalahan umum</h4><p>Mencampuradukkan traversal BST/Heap dasar dengan algoritma graf umum, atau mencoba menyelesaikan lintasan terpendek graf dengan Backtracking.</p>
</details>
</details>
<details>
<summary><h2>Bab 2: Breadth-First Search (BFS) & Lapisan Jarak</h2></summary>
<p><strong>Catatan:</strong> Menguasai BFS sebagai penelusuran lapis demi lapis berbasis antrean FIFO, pembuktian jarak terpendek tak-berbobot, serta varian Multi-Source dan 0-1 BFS.</p>
<details>
<summary><h3>A. Mekanisme Antrean FIFO & Pewarnaan Simpul (White-Gray-Black) pada BFS</h3></summary>
<p><strong>Catatan:</strong> Melacak cara kerja antrean FIFO dan tiga status simpul agar tiap simpul tepat masuk antrean satu kali.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu menelusuri BFS langkah demi langkah dan membuktikan kompleksitas waktunya O(V + E).</p>
<h4>Poin bahasan</h4><ul><li>BFS menggunakan antrean FIFO (Queue) dan tiga status: WHITE (belum ditemukan), GRAY (di dalam antrean), BLACK (sudah selesai diproses).</li><li>Simpul wajib ditandai GRAY/visited SAAT DIMASUKKAN (enqueue) ke antrean, bukan saat dikeluarkan (dequeue), agar tidak masuk ganda!</li><li>Setiap simpul di-enqueue maksimal 1 kali dan setiap sisi diperiksa maksimal 2 kali (tak-berarah) → total waktu O(V + E).</li></ul>
<h4>Definisi &amp; notasi</h4><p>Breadth-First Search dari sumber s mengeksplorasi seluruh simpul pada jarak k (lapis ke-k) sebelum mengunjungi simpul mana pun pada jarak k + 1.</p>
<h4>Rumus &amp; prosedur</h4><p>Inisialisasi dist[s]=0, dist[v]=∞; push(s); selama Q tak kosong: u=pop(); untuk tiap v ∈ Adj[u]: jika dist[v]==∞: dist[v]=dist[u]+1, push(v).</p>
<h4>Contoh &amp; latihan</h4><p>Graf dengan sisi 0-1, 0-2, 1-3, 2-3, 3-4, sumber s = 0. Awal Q=[0] (dist[0]=0). Pop 0 → enqueue 1, 2 (dist=1), Q=[1, 2]. Pop 1 → 3 jadi GRAY (dist[3]=2), Q=[2, 3]. Pop 2 → 3 sudah GRAY sehingga TIDAK di-enqueue lagi! Pop 3 → enqueue 4 (dist[4]=3), Q=[4]. Pop 4 → selesai! Latihan: Mengapa menandai visited saat dequeue menyebabkan simpul 3 masuk antrean dua kali pada contoh ini?</p>
<h4>Batas Cakupan</h4><p>Fokus: mekanisme dasar BFS pada Adjacency List; BFS pada bobot {0,1} dibahas di 2.E.</p>
<h4>Keterkaitan</h4><p>Menerapkan representasi graf 1.B pada traversal berbasis antrean, sebelum membuktikan optimalitas jaraknya di 2.B. Sumber: Cormen dkk., Intro. Algorithms Ed. 4 (2022) §20.2; Kleinberg & Tardos, Algorithm Design (2005) §3.2.</p>
<h4>Kesalahan umum</h4><p>Menandai simpul visited hanya saat pop() dari antrean sehingga pada graf grid padat, antrean membengkak eksponensial dengan simpul duplikat.</p>
</details>
<details>
<summary><h3>B. Bukti Kebenaran BFS sebagai Pencari Jarak Terpendek Tak-Berbobot</h3></summary>
<p><strong>Catatan:</strong> Membuktikan sifat invarian antrean BFS dan teorema jarak terpendek δ(s, v) pada graf tanpa bobot.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu menjelaskan bukti bahwa isi antrean BFS selalu monoton tak-menurun dengan selisih jarak maksimal 1.</p>
<h4>Poin bahasan</h4><ul><li>Invarian Antrean: jika isi Q adalah (v_1, v_2, ..., v_r), maka d[v_r] ≤ d[v_1] + 1 dan d[v_i] ≤ d[v_{i+1}] untuk semua i.</li><li>Karena sifat monoton ini, tidak mungkin simpul berjarak k + 1 diproses sebelum semua simpul berjarak k habis dikeluarkan.</li><li>Dengan ketaksamaan segitiga δ(s, v) ≤ δ(s, u) + 1 dan induksi pada jarak δ, saat BFS berhenti selalu berlaku d[v] = δ(s, v).</li></ul>
<h4>Definisi &amp; notasi</h4><p>Jarak terpendek tak-berbobot δ(s, v) adalah jumlah sisi minimum pada lintasan dari s ke v (atau ∞ jika tak terjangkau).</p>
<h4>Rumus &amp; prosedur</h4><p>Sifat Lapisan BFS: untuk setiap sisi (u, v) ∈ E yang dieksplorasi pada graf tak-berarah, |δ(s, u) - δ(s, v)| ≤ 1.</p>
<h4>Contoh &amp; latihan</h4><p>Pada saat Q = [A(dist=2), B(dist=2), C(dist=3)]: elemen paling depan memiliki jarak 2 dan paling belakang 3 (selisih tepat 1). Ketika A di-pop, tetangga barunya mendapat jarak 2 + 1 = 3 dan diletakkan di belakang C(3) sehingga Q tetap terurut [2, 3, 3]! Baru setelah A dan B selesai, elemen berjarak 3 mulai diproses. Latihan: Tunjukkan pada graf berarah apakah mungkin suatu sisi mundur mengarah ke simpul dengan jarak jauh lebih kecil (misal dist 3 ke dist 0)?</p>
<h4>Batas Cakupan</h4><p>Fokus: bukti untuk graf tak-berbobot (semua bobot = 1); graf berbobot positif ≥ 0 membutuhkan Dijkstra di Bab 7.</p>
<h4>Keterkaitan</h4><p>Memvalidasi secara formal algoritma 2.A, sebelum membahas rekonstruksi lintasan nyatanya di 2.C. Sumber: Cormen dkk., Intro. Algorithms Ed. 4 (2022) §20.2; Dasgupta dkk., Algorithms (2008) §4.1–§4.2.</p>
<h4>Kesalahan umum</h4><p>Memakai BFS biasa untuk mencari jalur terpendek pada graf berbobot tidak seragam (misal bobot 1 dan 5), di mana jumlah sisi sedikit belum tentu biayanya paling kecil.</p>
</details>
<details>
<summary><h3>C. Rekonstruksi Lintasan Terpendek via Array Parent & Pohon BFS</h3></summary>
<p><strong>Catatan:</strong> Menyimpan penunjuk induk (predecessor) saat melakukan relaksasi BFS agar rute lengkap dari sumber ke tujuan dapat dicetak.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu membangun Breadth-First Tree melalui array parent[] dan membalikkan jejak dari simpul tujuan ke sumber.</p>
<h4>Poin bahasan</h4><ul><li>Setiap kali v ditemukan dari u (dist[v] == ∞), catat parent[v] = u bersamaan dengan pembaruan dist[v].</li><li>Himpunan sisi {(parent[v], v) : parent[v] ≠ None} membentuk Pohon BFS (Breadth-First Tree) berakar di sumber s.</li><li>Lintasan terpendek dari s ke target t diperoleh dengan menelusuri cur = t; cur = parent[cur] hingga s, lalu membalik urutannya.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Predecessor Subgraph G_π = (V_π, E_π) dari BFS memuat seluruh simpul yang terjangkau dari s serta tepat satu sisi masuk dari parent untuk tiap simpul v ≠ s.</p>
<h4>Rumus &amp; prosedur</h4><p>Rekonstruksi O(δ(s, t)): jalur = []; while cur != -1: jalur.append(cur); cur = parent[cur]; return jalur[::-1].</p>
<h4>Contoh &amp; latihan</h4><p>Dari contoh 2.A (0-1, 0-2, 1-3, 2-3, 3-4): parent[0]=-1, parent[1]=0, parent[2]=0, parent[3]=1 (karena 1 keluar sebelum 2!), parent[4]=3. Untuk merekonstruksi rute ke t = 4: telusuri 4 → parent[4]=3 → parent[3]=1 → parent[1]=0 → -1. Dibalik menjadi [0, 1, 3, 4]! (Rute [0, 2, 3, 4] sama panjangnya, tergantung urutan Adj[0]). Latihan: Jika Adj[0] menyimpan [2, 1], rute apa yang terbentuk ke simpul 4?</p>
<h4>Batas Cakupan</h4><p>Fokus: rekonstruksi satu lintasan terpendek; jika diminta menghitung *banyaknya* semua lintasan terpendek, tambahkan array ways[v] += ways[u] saat dist[v] == dist[u] + 1.</p>
<h4>Keterkaitan</h4><p>Melengkapi 2.B dengan keluaran jalur nyata, sebelum menerapkan BFS pada komponen terhubung dan bipartit di 2.D. Sumber: Cormen dkk., Intro. Algorithms Ed. 4 (2022) §20.2; Skiena, Algorithm Design Manual Ed. 3 (2020) §7.6.2.</p>
<h4>Kesalahan umum</h4><p>Lupa memeriksa apakah target t benar-benar terjangkau (dist[t] == ∞) sebelum melacak array parent[] yang masih berisi -1.</p>
</details>
<details>
<summary><h3>D. Deteksi Komponen Terhubung & Uji Graf Bipartit (2-Coloring) dengan BFS</h3></summary>
<p><strong>Catatan:</strong> Menggunakan loop luar BFS di seluruh simpul untuk menghitung komponen terhubung dan menguji apakah graf bebas siklus ganjil (bipartit).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu menjalankan BFS multi-komponen serta mengimplementasikan 2-Coloring Bipartite Check dalam O(V + E).</p>
<h4>Poin bahasan</h4><ul><li>Satu panggilan BFS hanya menjangkau satu komponen terhubung; membungkusnya dalam loop for u in 0..V-1 mengunjungi semua komponen dalam O(V + E).</li><li>Pada uji Bipartit, simpul sumber diberi warna 0; tiap tetangga v tak berwarna diberi warna 1 - color[u].</li><li>Jika ditemukan sisi (u, v) dengan color[u] == color[v], graf memuat siklus ganjil dan dipastikan BUKAN bipartit!</li></ul>
<h4>Definisi &amp; notasi</h4><p>2-Coloring BFS mempartisi setiap komponen terhubung menjadi dua kelas warna {0, 1} sehingga tidak ada sisi yang menghubungkan dua simpul sewarna.</p>
<h4>Rumus &amp; prosedur</h4><p>Aturan warna tetangga: jika color[v] == -1: color[v] = color[u] ^ 1, push(v); else if color[v] == color[u]: return False.</p>
<h4>Contoh &amp; latihan</h4><p>Graf dua komponen: Komponen 1 segitiga (0-1, 1-2, 2-0), Komponen 2 sisi tunggal (3-4). Komponen 1: color[0]=0 → color[1]=1, color[2]=1; saat pop 1, ia melihat tetangga 2 memiliki color[2] == color[1] == 1 → konfirmasi siklus ganjil, bukan bipartit! Jika segitiga (0-1-2) dihapus dan hanya tersisa (0-1, 1-2), color=[0,1,0] dan Komponen 2 [0,1] → Bipartit (2 komponen)! Latihan: Mengapa uji Bipartit juga wajib mengiterasi seluruh simpul 0..V-1 jika graf mungkin tak terhubung?</p>
<h4>Batas Cakupan</h4><p>Fokus: pewarnaan 2 warna (bipartit) via BFS; pewarnaan m ≥ 3 warna bersifat NP-Complete dan dibahas di Buku 10 Bab 9.A.</p>
<h4>Keterkaitan</h4><p>Menerapkan BFS 2.A pada sifat struktural 1.C, lalu memperkenalkan varian antrean ganda/Multi-Source di 2.E. Sumber: Kleinberg & Tardos, Algorithm Design (2005) §3.4; Skiena, Algorithm Design Manual Ed. 3 (2020) §7.7.</p>
<h4>Kesalahan umum</h4><p>Hanya menjalankan uji bipartit dari simpul 0 saja sehingga komponen kedua yang memuat siklus ganjil terlewat dan keliru mengembalikan True.</p>
</details>
<details>
<summary><h3>E. Varian BFS: Multi-Source BFS & 0-1 BFS Memakai Deque</h3></summary>
<p><strong>Catatan:</strong> Memecahkan masalah jarak ke sumber terdekat (Multi-Source) dan graf berbobot biner {0, 1} dalam waktu linear O(V + E).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu menginisialisasi Multi-Source BFS dan mengimplementasikan 0-1 BFS dengan Double-Ended Queue (Deque).</p>
<h4>Poin bahasan</h4><ul><li>Multi-Source BFS memasukkan SELURUH simpul sumber {s_1, ..., s_k} ke antrean awal dengan dist = 0 secara bersamaan (tanpa perlu memanggil BFS k kali!).</li><li>Jika graf memiliki bobot sisi hanya 0 atau 1, 0-1 BFS memakai Deque: relaksasi sisi berbobot 0 didorong ke DEPAN (push_front), sedangkan bobot 1 ke BELAKANG (push_back).</li><li>0-1 BFS menjaga invarian jarak monoton di dalam Deque sehingga berjalan O(V + E) — mengalahkan Dijkstra O((V+E) log V)!</li></ul>
<h4>Definisi &amp; notasi</h4><p>0-1 BFS adalah spesialisasi algoritma jalur terpendek untuk graf dengan w(e) ∈ {0, 1} menggunakan struktur data Deque yang mempertahankan maksimal dua nilai jarak berurutan d dan d + 1.</p>
<h4>Rumus &amp; prosedur</h4><p>Jika dist[u] + w &lt; dist[v]: dist[v] = dist[u] + w; jika w == 0: deque.appendleft(v); else: deque.append(v).</p>
<h4>Contoh &amp; latihan</h4><p>Pada masalah 'Minimum Cost to Make at Least One Valid Path in a Grid' (panah sel sesuai arah berbiaya 0, ubah arah berbiaya 1): dari (0,0) berjarak 0, melangkah mengikuti panah ke (0,1) berbiaya 0 masuk ke depan Deque (jarak tetap 0!), sedangkan belok ke (1,0) berbiaya 1 masuk ke belakang Deque (jarak 1). Simpul jarak 0 seluruhnya selesai sebelum jarak 1! Latihan: Mengapa 0-1 BFS harus memperbolehkan simpul yang sama masuk ke Deque lebih dari sekali jika ditemukan jalur berbiaya 0 lebih murah?</p>
<h4>Batas Cakupan</h4><p>Fokus: bobot {0, 1} dan multi-source; bobot bilangan bulat kecil {0..C} memakai Dial's Algorithm di Bab 7.D.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 2 dengan dua perluasan BFS yang paling sering muncul, lalu beralih ke Depth-First Search di Bab 3.A. Sumber: Laaksonen, Competitive Programmer's Handbook (2018) §12.2; Skiena, Algorithm Design Manual Ed. 3 (2020) §7.6.</p>
<h4>Kesalahan umum</h4><p>Memakai visited boolean biasa pada 0-1 BFS sehingga ketika simpul v pertama kali masuk lewat sisi bobot 1 lalu kemudian ditemukan jalur bobot 0 yang lebih pendek, v ditolak oleh visited!</p>
</details>
</details>
<details>
<summary><h2>Bab 3: Depth-First Search (DFS) & Klasifikasi Sisi</h2></summary>
<p><strong>Catatan:</strong> Membedah struktur penjelajahan DFS, pencatatan timestamp masuk-keluar, teorema tanda kurung, serta klasifikasi sisi untuk analisis topologi graf.</p>
<details>
<summary><h3>A. Mekanisme Rekursif/Stack DFS & Waktu Masuk-Keluar (Discovery/Finish Time)</h3></summary>
<p><strong>Catatan:</strong> Menelusuri graf sedalam mungkin sebelum mundur dan mencatat dua penanda waktu d[u] dan f[u] di setiap simpul.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu melacak pewarnaan WHITE-GRAY-BLACK beserta timestamp d[u] dan f[u] sepanjang eksekusi DFS dalam O(V + E).</p>
<h4>Poin bahasan</h4><ul><li>DFS selalu melangkah dari simpul GRAY terbaru ke tetangga WHITE pertama yang ditemui hingga buntu, lalu mundur.</li><li>Setiap simpul u mencatat discovery time d[u] (saat berubah dari WHITE ke GRAY) dan finishing time f[u] (saat seluruh tetangganya selesai dan berubah ke BLACK).</li><li>Seluruh timestamp membentuk rentang bilangan bulat unik 1 .. 2|V| dengan relasi ketat d[u] &lt; f[u].</li></ul>
<h4>Definisi &amp; notasi</h4><p>Depth-First Search menghasilkan hutan kedalaman (Depth-First Forest) G_π = (V, E_π) disertai pasangan interval waktu [d[u], f[u]] untuk setiap simpul u ∈ V.</p>
<h4>Rumus &amp; prosedur</h4><p>DFS-Visit(u): time += 1; d[u] = time; color[u] = GRAY; untuk v ∈ Adj[u]: jika WHITE → π[v]=u, DFS-Visit(v); color[u] = BLACK; time += 1; f[u] = time.</p>
<h4>Contoh &amp; latihan</h4><p>Graf berarah 0→1, 1→2, 0→2. Mulai DFS(0): d[0]=1 (GRAY) → ke 1: d[1]=2 → ke 2: d[2]=3 → tak ada tetangga: f[2]=4 (BLACK) → kembali ke 1: f[1]=5 → kembali ke 0, cek sisi 0→2 (2 sudah BLACK!): f[0]=6! Interval: 0:[1,6], 1:[2,5], 2:[3,4]. Latihan: Telusuri [d, f] jika Adj[0] dibalik menjadi [2, 1].</p>
<h4>Batas Cakupan</h4><p>Fokus: mekanisme dasar dan timestamp DFS graf; perbedaan DFS Backtracking ada di Buku 10.</p>
<h4>Keterkaitan</h4><p>Menyandingkan penelusuran berbasis Stack/Rekursi terhadap antrean BFS Bab 2, sebelum membuktikan struktur intervalnya di 3.B. Sumber: Cormen dkk., Intro. Algorithms Ed. 4 (2022) §20.3; Dasgupta dkk., Algorithms (2008) §3.2.</p>
<h4>Kesalahan umum</h4><p>Mengira f[u] dicatat sebelum memanggil rekursi anak-anak u, atau lupa menaikkan penghitung `time` saat finish.</p>
</details>
<details>
<summary><h3>B. Teorema Tanda Kurung (Parenthesis Theorem) & White-Path Theorem</h3></summary>
<p><strong>Catatan:</strong> Membuktikan sifat bersarang (nested intervals) dari pasangan waktu [d[u], f[u]] pada pohon DFS.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu menggunakan Parenthesis Theorem untuk menentukan apakah simpul u adalah leluhur (ancestor) dari v dalam O(1).</p>
<h4>Poin bahasan</h4><ul><li>Parenthesis Theorem: untuk sembarang dua simpul u dan v, interval [d[u], f[u]] dan [d[v], f[v]] bersifat saling lepas penuh ATAU salah satunya termuat sepenuhnya di dalam yang lain!</li><li>Tidak pernah ada dua interval waktu DFS yang tumpang tindih sebagian (overlapping).</li><li>White-Path Theorem: v merupakan keturunan u di hutan DFS jika dan hanya jika tepat saat d[u], ada jalur dari u ke v yang seluruh simpulnya berwarna WHITE.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Simpul u adalah leluhur sejati (proper ancestor) dari v di hutan DFS jika dan hanya jika d[u] &lt; d[v] &lt; f[v] &lt; f[u].</p>
<h4>Rumus &amp; prosedur</h4><p>Uji keturunan O(1) pasca-DFS (dasar Euler Tour Bab 14.B): is_ancestor(u, v) ⇔ (d[u] ≤ d[v] and f[v] ≤ f[u]).</p>
<h4>Contoh &amp; latihan</h4><p>Dari contoh 3.A: interval 0:[1,6], 1:[2,5], 2:[3,4]. Jika ditulis sebagai tanda kurung buka d dan tutup f: `(0 (1 (2 2) 1) 0)`. Terlihat jelas [3,4] ⊂ [2,5] ⊂ [1,6], yang langsung membuktikan dalam O(1) bahwa 0 adalah leluhur 2 dan 1 adalah leluhur 2! Latihan: Jika interval u=[1,4] dan v=[5,8], apakah u leluhur v?</p>
<h4>Batas Cakupan</h4><p>Fokus: sifat teoretis interval DFS; aplikasi Euler Tour pada Segment Tree/LCA dibahas di Bab 14.B.</p>
<h4>Keterkaitan</h4><p>Menurunkan sifat matematis dari timestamp 3.A sebagai alat klasifikasi sisi graf berarah di 3.C. Sumber: Cormen dkk., Intro. Algorithms Ed. 4 (2022) §20.3; Dasgupta dkk., Algorithms (2008) §3.2.</p>
<h4>Kesalahan umum</h4><p>Menguji relasi leluhur hanya dari d[u] &lt; d[v] tanpa mengecek f[v] &lt; f[u] (padahal jika u dan v berbeda cabang, d[u] &lt; d[v] tetap bisa terjadi dengan f[u] &lt; d[v]).</p>
</details>
<details>
<summary><h3>C. Klasifikasi Sisi Graf Berarah: Tree, Back, Forward, & Cross Edge</h3></summary>
<p><strong>Catatan:</strong> Mengelompokkan setiap sisi (u, v) pada graf berarah berdasarkan warna simpul v tepat saat sisi tersebut pertama kali dieksplorasi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu menentukan tipe sisi (Tree, Back, Forward, Cross) memakai warna simpul tujuan dan interval [d, f].</p>
<h4>Poin bahasan</h4><ul><li>Tree Edge: v berwarna WHITE saat (u, v) dijelajahi (membentuk hutan DFS).</li><li>Back Edge: v berwarna GRAY saat (u, v) dijelajahi (mengarah ke leluhur yang masih aktif di stack → menandakan SIKLUS!).</li><li>Forward Edge & Cross Edge: v berwarna BLACK; Forward jika d[u] &lt; d[v] (ke keturunan lewat pintas), Cross jika d[u] &gt; d[v] (antar cabang atau antar pohon).</li></ul>
<h4>Definisi &amp; notasi</h4><p>Klasifikasi sisi berarah saat DFS berada di u dan memeriksa sisi (u, v): WHITE → Tree; GRAY → Back; BLACK & d[u] &lt; d[v] → Forward; BLACK & d[u] &gt; d[v] → Cross.</p>
<h4>Rumus &amp; prosedur</h4><p>Sifat kunci DAG: Graf berarah G adalah asiklik (DAG) jika dan hanya jika DFS tidak menghasilkan satu pun Back Edge.</p>
<h4>Contoh &amp; latihan</h4><p>Pada graf 3.A (0→1, 1→2, 0→2): 0→1 dan 1→2 menemui simpul WHITE (Tree Edge); lalu saat DFS kembali ke 0 dan mengecek 0→2, simpul 2 sudah BLACK dengan d[0]=1 &lt; d[2]=3 → maka 0→2 adalah Forward Edge! Jika ditambah sisi 2→0, saat di simpul 2 (GRAY) ia melihat 0 yang masih GRAY → maka 2→0 adalah Back Edge (siklus 0→1→2→0!). Latihan: Gambarkan contoh kecil yang memicu sebuah Cross Edge.</p>
<h4>Batas Cakupan</h4><p>Fokus: graf berarah; graf tak-berarah memiliki klasifikasi lebih sederhana yang dibahas di 3.D.</p>
<h4>Keterkaitan</h4><p>Menggunakan teorema 3.B dan warna 3.A untuk membedah sisi berarah, lalu membandingkannya dengan graf tak-berarah di 3.D. Sumber: Cormen dkk., Intro. Algorithms Ed. 4 (2022) §20.3; Dasgupta dkk., Algorithms (2008) §3.3.</p>
<h4>Kesalahan umum</h4><p>Menganggap semua sisi menuju simpul yang sudah dikunjungi pada graf berarah merupakan siklus, padahal Forward dan Cross Edge mengarah ke simpul BLACK tanpa membentuk siklus!</p>
</details>
<details>
<summary><h3>D. Klasifikasi Sisi Graf Tak-Berarah (Hanya Tree & Back Edge)</h3></summary>
<p><strong>Catatan:</strong> Membuktikan mengapa Forward Edge dan Cross Edge mustahil muncul pada DFS graf tak-berarah.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu menjelaskan teorema klasifikasi sisi graf tak-berarah dan menggunakannya untuk deteksi siklus serta jembatan.</p>
<h4>Poin bahasan</h4><ul><li>Pada graf tak-berarah, setiap sisi (u, v) pasti hanya berupa Tree Edge atau Back Edge.</li><li>Mengapa tak ada Cross/Forward Edge? Karena jika (u, v) ada dan u dikunjungi lebih dulu, v tidak mungkin sudah BLACK sebelum u selesai mengeksplorasi semua tetangganya termasuk v!</li><li>Setiap sisi non-tree (u, v) menuju simpul v (selain parent langsung) selalu menghubungkan keturunan ke leluhurnya (Back Edge).</li></ul>
<h4>Definisi &amp; notasi</h4><p>Teorema Klasifikasi Tak-Berarah (CLRS Teorema 20.10): dalam penelusuran DFS atas graf tak-berarah G, setiap sisi G adalah Tree Edge atau Back Edge.</p>
<h4>Rumus &amp; prosedur</h4><p>Deteksi siklus tak-berarah: ada sisi ke simpul GRAY/visited v dengan v ≠ parent[u] ⇔ ada Back Edge ⇔ graf memiliki siklus.</p>
<h4>Contoh &amp; latihan</h4><p>Pada graf tak-berarah 0-1, 1-2, 2-0: DFS mulai di 0 → Tree Edge (0,1) → Tree Edge (1,2). Di simpul 2, tetangganya adalah 1 (parent langsung, diabaikan!) dan 0 (masih GRAY/visited dan bukan parent!) → (2,0) adalah Back Edge! Saat mundur ke 0 dan melihat (0,2), karena 2 sudah BLACK namun (2,0) sudah tercatat sebagai Back Edge arah sebaliknya, ia bukan Forward Edge baru. Latihan: Mengapa pada graf tak-berarah kita wajib mengecualikan `v == parent[u]` saat mendeteksi siklus?</p>
<h4>Batas Cakupan</h4><p>Fokus: sifat DFS graf tak-berarah; penerapan nilai low[u] pada Back Edge dibahas di Bab 5.B.</p>
<h4>Keterkaitan</h4><p>Menyederhanakan klasifikasi 3.C untuk graf tak-berarah dan menjadi fondasi Tarjan Bab 5, sebelum membandingkan BFS vs DFS di 3.E. Sumber: Cormen dkk., Intro. Algorithms Ed. 4 (2022) §20.3; Kleinberg & Tardos, Algorithm Design (2005) §3.3.</p>
<h4>Kesalahan umum</h4><p>Menolak mengecek `v != parent[u]` pada graf tak-berarah sehingga setiap sisi tunggal dianggap sebagai siklus berpanjang 2.</p>
</details>
<details>
<summary><h3>E. Perbandingan Struktural & Memori: BFS vs DFS pada Graf Jarang dan Padat</h3></summary>
<p><strong>Catatan:</strong> Menimbang kapan harus memilih BFS (antrean) dibanding DFS (rekursi/stack) berdasarkan tujuan masalah dan bentuk topologi graf.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu memilih antara BFS dan DFS berdasarkan jarak terpendek, konsumsi memori, serta kebutuhan struktur topologis.</p>
<h4>Poin bahasan</h4><ul><li>Keduanya berjalan O(V + E), tetapi BFS menjamin jalur terpendek tak-berbobot sementara DFS tidak.</li><li>Pada pohon sangat lebar berfaktor cabang besar dan kedalaman dangkal (misal depth 5, lebar 10^5), DFS jauh lebih hemat memori (O(depth)) dibanding antrean BFS (O(lebar)).</li><li>Sebaliknya, pada graf lintasan panjang N = 10^6, BFS iteratif aman sementara DFS rekursif berisiko Stack Overflow tanpa stack eksplisit.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Trade-off memori traversal: Memori puncak BFS sebanding dengan lebar lapisan maksimum W_max (hingga O(V)), sedangkan memori puncak DFS sebanding dengan panjang jalur terdalam D_max.</p>
<h4>Rumus &amp; prosedur</h4><p>Gunakan BFS untuk: jarak terpendek tak-berbobot, Multi-Source, 0-1 BFS. Gunakan DFS untuk: deteksi siklus berarah, Topological Sort, Bridges/SCC, Tree DP.</p>
<h4>Contoh &amp; latihan</h4><p>Pada graf bintang 100.000 daun berpusat di simpul 0: BFS memasukkan seluruh 100.000 daun ke antrean sekaligus (memori ~100.000 entri), sedangkan DFS hanya memakai stack berkedalaman 2! Sebaliknya, mencari jarak minimum keluar dari labirin 1000×1000 wajib memakai BFS karena DFS pertama kali bisa memutar menempuh jalan sepanjang 50.000 langkah sebelum mencapai pintu keluar yang sebenarnya berjarak 12 langkah! Latihan: Mana yang lebih cocok untuk memeriksa apakah sebuah graf terhubung saja?</p>
<h4>Batas Cakupan</h4><p>Fokus: perbandingan BFS dan DFS; implementasi DFS iteratif anti-stack-overflow diulas di Bab 17.C.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 3 dengan sintesis Bab 2 dan Bab 3, sebelum masuk ke DAG dan Topological Sort di Bab 4.A. Sumber: Skiena, Algorithm Design Manual Ed. 3 (2020) §7.6–§7.8; Laaksonen, Competitive Programmer's Handbook (2018) §12.1–§12.3.</p>
<h4>Kesalahan umum</h4><p>Memakai DFS untuk mencari jarak terpendek pada labirin atau graf tak-berbobot karena mengira jalur pertama yang ditemukan pasti yang terpendek.</p>
</details>
</details>
<details>
<summary><h2>Bab 4: Deteksi Siklus, DAG, & Topological Sort</h2></summary>
<p><strong>Catatan:</strong> Menggunakan DFS dan BFS untuk mendeteksi siklus, mengolah Directed Acyclic Graph (DAG), serta menghasilkan pengurutan topologis Kahn maupun DFS.</p>
<details>
<summary><h3>A. Deteksi Siklus pada Graf Tak-Berarah (Cek Parent) vs Berarah (3-Warna)</h3></summary>
<p><strong>Catatan:</strong> Membedakan aturan deteksi siklus dua-status pada graf tak-berarah dari tiga-status pada graf berarah.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu menulis deteksi siklus O(V + E) yang bebas false-positive baik untuk graf tak-berarah maupun berarah.</p>
<h4>Poin bahasan</h4><ul><li>Pada graf tak-berarah, status cukup 2 (visited / unvisited): siklus ada jika menemui tetangga visited selain parent langsung (kecuali multi-edge!).</li><li>Pada graf berarah, status 2 TIDAK cukup karena Cross Edge dan Forward Edge menuju simpul yang sudah selesai dikunjungi bukanlah siklus!</li><li>Graf berarah wajib memakai 3 warna (0=Unvisited, 1=Visiting/On-Stack, 2=Done): siklus ada jika dan hanya jika menemui simpul berstatus 1 (GRAY).</li></ul>
<h4>Definisi &amp; notasi</h4><p>Siklus pada graf berarah adalah lintasan tertutup berarah dengan minimal 1 sisi; pada graf tak-berarah sederhana, siklus memiliki minimal 3 sisi berbeda.</p>
<h4>Rumus &amp; prosedur</h4><p>Berarah 3-warna: saat di u (state[u]=1), jika state[v]==1 ⇒ SIKLUS!; jika state[v]==0 dan dfs(v) mengembalikan siklus ⇒ SIKLUS!; setelah loop set state[u]=2.</p>
<h4>Contoh &amp; latihan</h4><p>Graf berarah 'berlian' (0→1, 0→2, 1→3, 2→3): tidak ada siklus! Dengan 3 warna: DFS(0)→1→3 (set 3 jadi 2/Done, set 1 jadi 2/Done), lalu 0→2→3: dari 2 melihat 3 berstatus 2 (Done, bukan 1!), sehingga TIDAK dilaporkan sebagai siklus! Jika salah memakai 2 warna (visited saja), sisi 2→3 keliru dianggap siklus! Latihan: Bagaimana cara menangani multi-edge (dua sisi paralel antara u dan v) pada deteksi siklus tak-berarah?</p>
<h4>Batas Cakupan</h4><p>Fokus: deteksi siklus berbasis DFS; alternatif deteksi siklus tak-berarah via DSU dibahas di Bab 10.A.</p>
<h4>Keterkaitan</h4><p>Menerapkan langsung klasifikasi sisi 3.C–D menjadi algoritma deteksi siklus, sebelum mengkaji sifat DAG di 4.B. Sumber: Cormen dkk., Intro. Algorithms Ed. 4 (2022) §20.3–§20.4; Laaksonen, Competitive Programmer's Handbook (2018) §16.1.</p>
<h4>Kesalahan umum</h4><p>Menggunakan boolean `visited` tunggal pada graf berarah sehingga Cross Edge pada berlian (A→B→D, A→C→D) keliru memicu deteksi siklus palsu.</p>
</details>
<details>
<summary><h3>B. Directed Acyclic Graph (DAG) & Bukti Eksistensi Simpul Sumber (In-Degree 0)</h3></summary>
<p><strong>Catatan:</strong> Membuktikan sifat fundamental bahwa setiap DAG hingga minimal memiliki satu simpul tanpa ketergantungan masuk dan satu simpul tanpa keluaran.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu membuktikan eksistensi simpul in-degree 0 pada DAG dan sifat linearisasi parsialnya.</p>
<h4>Poin bahasan</h4><ul><li>Setiap DAG berhingga tak-kosong wajib memiliki minimal satu simpul sumber (in-degree = 0) dan satu simpul muara (out-degree = 0).</li><li>Bukti kontradiksi: jika semua simpul punya in-degree ≥ 1, berjalan mundur melawan arah sisi sebanyak |V| langkah memaksa pengulangan simpul oleh Prinsip Pigeonhole → terbentuk siklus!</li><li>Menghapus simpul ber-in-degree 0 dari DAG selalu menyisakan subgraf yang tetap merupakan DAG.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Directed Acyclic Graph (DAG) adalah graf berarah G = (V, E) tanpa siklus berarah, yang merepresentasikan relasi urutan parsial (partial order) di atas himpunan V.</p>
<h4>Rumus &amp; prosedur</h4><p>Sifat Topologis: G adalah DAG ⇔ setiap komponen terhubung kuatnya (SCC) berukuran tepat 1 simpul ⇔ G memiliki minimal satu Topological Ordering.</p>
<h4>Contoh &amp; latihan</h4><p>Graf prasyarat mata kuliah: A→B, B→C, A→C. In-degree: A=0, B=1, C=2; out-degree: A=2, B=1, C=0. Terbukti ada simpul sumber A (in=0) dan muara C (out=0). Jika ditambah sisi penutup C→A, in-degree menjadi A=1, B=1, C=2 (tidak ada in-degree 0!) dan terbentuk siklus A→B→C→A. Latihan: Tunjukkan bahwa setiap DAG juga pasti memiliki minimal satu simpul ber-out-degree 0.</p>
<h4>Batas Cakupan</h4><p>Fokus: sifat teoretis DAG; DP pada DAG dibahas pada Bab 8.D serta Buku 08.</p>
<h4>Keterkaitan</h4><p>Menyambung hasil uji asiklik 4.A dengan sifat struktural DAG sebagai dasar dua algoritma Topological Sort di 4.C dan 4.D. Sumber: Dasgupta dkk., Algorithms (2008) §3.3; Kleinberg & Tardos, Algorithm Design (2005) §3.6.</p>
<h4>Kesalahan umum</h4><p>Menganggap urutan topologis sebuah DAG selalu tunggal (padahal hanya tunggal jika DAG memuat lintasan Hamilton berarah).</p>
</details>
<details>
<summary><h3>C. Topological Sort Berbasis DFS (Urutan Finish Time Menurun)</h3></summary>
<p><strong>Catatan:</strong> Menghasilkan pengurutan linear DAG dalam O(V + E) dengan mencatat tiap simpul saat selesai (post-order) lalu membalik urutannya.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu membuktikan mengapa urutan menurun finish time f[u] pada DFS selalu merupakan Topological Sort yang valid.</p>
<h4>Poin bahasan</h4><ul><li>Topological Sort menyusun simpul v_1, ..., v_n sedemikian sehingga untuk setiap sisi berarah (u, v) ∈ E, u muncul sebelum v.</li><li>Pada DAG (tidak ada Back Edge), untuk tiap sisi (u, v) pasti berlaku f[v] &lt; f[u] (baik saat v WHITE menjadi Tree Edge maupun saat v BLACK menjadi Forward/Cross Edge).</li><li>Oleh karena itu, membalik daftar post-order DFS (atau mendorong ke stack saat f[u] selesai) langsung menghasilkan urutan topologis dalam O(V + E)!</li></ul>
<h4>Definisi &amp; notasi</h4><p>Algoritma DFS Topological Sort mengeksekusi DFS di seluruh simpul, menyisipkan u ke bagian depan linked list (atau push ke stack) tepat saat u berubah menjadi BLACK.</p>
<h4>Rumus &amp; prosedur</h4><p>Invarian kebenaran: ∀(u, v) ∈ E pada DAG ⇒ f[u] &gt; f[v] ⇒ pos(u) &lt; pos(v) dalam urutan menurun f[]. Kompleksitas: O(V + E).</p>
<h4>Contoh &amp; latihan</h4><p>DAG: 5→2, 5→0, 4→0, 4→1, 2→3, 3→1. Jalankan DFS dari 0..5: DFS(0)→finish 0; DFS(1)→finish 1; DFS(2)→3→(1 sudah BLACK)→finish 3, finish 2; DFS(4)→(0,1 BLACK)→finish 4; DFS(5)→(2,0 BLACK)→finish 5. Post-order: [0, 1, 3, 2, 4, 5]. Dibalik menjadi: [5, 4, 2, 3, 1, 0]! Semua panah bergerak dari kiri ke kanan! Latihan: Verifikasi tiap sisi (u, v) pada hasil [5, 4, 2, 3, 1, 0].</p>
<h4>Batas Cakupan</h4><p>Fokus: metode DFS post-order; varian Kahn berbasis in-degree (termasuk tie-breaking leksikografis) dibahas di 4.D.</p>
<h4>Keterkaitan</h4><p>Menerapkan timestamp f[u] 3.A dan sifat DAG 4.B, lalu menyandingkannya dengan Algoritma Kahn di 4.D. Sumber: Cormen dkk., Intro. Algorithms Ed. 4 (2022) §20.4; Dasgupta dkk., Algorithms (2008) §3.3.</p>
<h4>Kesalahan umum</h4><p>Mencatat simpul pada urutan pre-order (discovery time) alih-alih membalik post-order, yang dapat menempatkan anak sebelum orang tua keduanya.</p>
</details>
<details>
<summary><h3>D. Algoritma Kahn (Topological Sort Berbasis BFS & In-Degree)</h3></summary>
<p><strong>Catatan:</strong> Mengimplementasikan pengurutan topologis iteratif dengan memangkas simpul ber-in-degree 0 secara bertahap dan mendeteksi siklus otomatis.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu menjalankan Algoritma Kahn dengan Queue (atau Min-Heap untuk urutan leksikografis terkecil) dan mendeteksi siklus via jumlah hasil.</p>
<h4>Poin bahasan</h4><ul><li>Hitung in_degree[v] untuk semua simpul; masukkan seluruh simpul dengan in_degree == 0 ke dalam Queue.</li><li>Pop simpul u, tambahkan ke hasil, lalu kurangi in_degree[v] untuk tiap tetangga v; jika in_degree[v] menjadi 0, masukkan v ke Queue.</li><li>Keunggulan besar: jika jumlah simpul di hasil &lt; |V| saat antrean habis, graf PASTI mengandung siklus! Mengganti Queue dengan Min-Heap menghasilkan urutan topologis terkecil secara leksikografis dalam O((V+E) log V).</li></ul>
<h4>Definisi &amp; notasi</h4><p>Algoritma Kahn (1962) adalah algoritma pengurutan topologis berbasis BFS yang secara berulang mengeliminasi simpul sumber (in-degree 0) dan sisi keluarnya.</p>
<h4>Rumus &amp; prosedur</h4><p>Waktu O(V + E) dengan Queue biasa; O(V log V + E) dengan Min-Heap. Syarat DAG: len(topo_order) == |V|.</p>
<h4>Contoh &amp; latihan</h4><p>Graf prasyarat: 0→1, 0→2, 1→3, 2→3 (Course Schedule). In-degree awal: [0:0, 1:1, 2:1, 3:2]. Q=[0]. Pop 0 (hasil=[0]) → in_deg[1]=0, in_deg[2]=0 → Q=[1, 2]. Pop 1 (hasil=[0,1]) → in_deg[3]=1. Pop 2 (hasil=[0,1,2]) → in_deg[3]=0 → Q=[3]. Pop 3 → hasil=[0, 1, 2, 3] (panjang 4 == |V|, valid DAG!). Jika ada sisi 3→1, in_deg[1] menjadi 2 dan Q habis di [0, 2] (panjang 2 &lt; 4 → siklus!). Latihan: Gunakan Min-Heap Kahn untuk mencari urutan leksikografis terkecil pada 5→2, 5→0, 4→0, 4→1, 2→3, 3→1.</p>
<h4>Batas Cakupan</h4><p>Fokus: metode Kahn dan variasi leksikografis; aplikasi praktis penjadwalan dibahas di 4.E.</p>
<h4>Keterkaitan</h4><p>Menyandingkan pendekatan iteratif BFS 4.B terhadap DFS 4.C, sebelum mengaplikasikan keduanya ke sistem nyata di 4.E. Sumber: Kahn (1962), Communications of the ACM 5(11); Kleinberg & Tardos, Algorithm Design (2005) §3.6.</p>
<h4>Kesalahan umum</h4><p>Lupa mengecek `len(hasil) == V` sehingga tetap mengembalikan urutan parsial seolah-olah valid padahal graf bersiklus.</p>
</details>
<details>
<summary><h3>E. Aplikasi Topological Sort: Penjadwalan Prasyarat & Deteksi Deadlock</h3></summary>
<p><strong>Catatan:</strong> Menerapkan Topological Sort pada kompilator dependensi (build systems), evaluasi sel spreadsheet, dan analisis ketergantungan paralel.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu memodelkan sistem ketergantungan nyata ke DAG dan menghitung waktu penyelesaian paralel minimum (Critical Path).</p>
<h4>Poin bahasan</h4><ul><li>Build systems (Make, Bazel, npm) dan manajer paket menggunakan Kahn/DFS untuk memastikan modul prasyarat dikompilasi sebelum modul pemakainya.</li><li>Pada pemrosesan paralel (tiap tahap mengeksekusi semua simpul di lapisan Queue Kahn saat ini), jumlah lapisan gelombang BFS sama dengan panjang lintasan terpanjang di DAG!</li><li>Deteksi referensi melingkar (circular dependency / deadlock) langsung tertangkap oleh cek siklus 4.A/4.D.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Waktu selesai paling awal (Earliest Finish Time) pada DAG tugas berbobot durasi d[u] adalah E[v] = d[v] + max_{(u,v) ∈ E} E[u], dihitung secara linear dalam urutan topologis.</p>
<h4>Rumus &amp; prosedur</h4><p>Jalur Kritis (Critical Path) = max_{v ∈ V} E[v], dihitung dalam O(V + E) menggunakan relaksasi berurutan sesuai Topological Order.</p>
<h4>Contoh &amp; latihan</h4><p>Tugas kompilasi: A(2s)→C(4s), B(5s)→C(4s), C→D(3s). Urutan topologis: [A, B, C, D]. Tanpa paralel: 2+5+4+3 = 14 detik. Dengan eksekusi paralel: E[A]=2, E[B]=5, E[C] = 4 + max(2, 5) = 9, E[D] = 3 + 9 = 12 detik (Critical Path = B→C→D)! Jika tiba-tiba D→A ditambahkan, Kahn gagal mendeteksi 0 tugas in-degree 0 dan memblokir build sebagai circular dependency! Latihan: Hitung waktu paralel minimum jika tugas E(6s) juga bergantung pada A saja.</p>
<h4>Batas Cakupan</h4><p>Fokus: aplikasi Topological Sort dan Critical Path dasar; penjadwalan dengan kapasitas mesin terbatas dibahas di Buku 09/10.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 4 dengan aplikasi nyata 4.C–D, sebelum beralih ke analisis kerentanan graf tak-berarah (Articulation Points & Bridges) di Bab 5.A. Sumber: Cormen dkk., Intro. Algorithms Ed. 4 (2022) §22.2; Skiena, Algorithm Design Manual Ed. 3 (2020) §7.10.1.</p>
<h4>Kesalahan umum</h4><p>Memakai DFS rekursif untuk menghitung panjang lintasan kritis tanpa memoization atau urutan topologis sehingga memicu waktu eksponensial pada DAG berbentuk berlian berantai.</p>
</details>
</details>
<details>
<summary><h2>Bab 5: Konektivitas Graf: Articulation Points, Bridges, & BCC</h2></summary>
<p><strong>Catatan:</strong> Mengidentifikasi titik lemah (single points of failure) pada jaringan tak-berarah menggunakan algoritma Tarjan O(V + E) dan Biconnected Components.</p>
<details>
<summary><h3>A. Konsep Cut Vertex (Articulation Point) & Bridge pada Graf Tak-Berarah</h3></summary>
<p><strong>Catatan:</strong> Memformalkan simpul dan sisi kritis yang penghapusannya memecah graf menjadi lebih banyak komponen terhubung.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu mengenali Articulation Point dan Bridge pada graf kecil serta memahami mengapa graf jaringan toleran-gangguan tidak boleh memilikinya.</p>
<h4>Poin bahasan</h4><ul><li>Articulation Point (Cut Vertex) adalah simpul v yang penghapusannya (beserta seluruh sisinya) meningkatkan jumlah komponen terhubung graf.</li><li>Bridge (Cut Edge) adalah sisi e yang penghapusannya meningkatkan jumlah komponen terhubung graf.</li><li>Dua ujung sebuah Bridge (selain simpul berderajat 1/daun) selalu merupakan Articulation Point, namun graf dapat memiliki Articulation Point tanpa memiliki satu pun Bridge!</li></ul>
<h4>Definisi &amp; notasi</h4><p>Sebuah graf terhubung disebut biconnected (2-vertex-connected) jika tidak memiliki Articulation Point, dan 2-edge-connected jika tidak memiliki Bridge.</p>
<h4>Rumus &amp; prosedur</h4><p>Sisi e bukan Bridge ⇔ e berada di dalam minimal satu siklus sederhana pada G.</p>
<h4>Contoh &amp; latihan</h4><p>Graf 'dasi kupu-kupu' (dua segitiga 0-1-2 dan 0-3-4 bertemu di simpul 0): menghapus simpul 0 memecah graf menjadi dua komponen {1,2} dan {3,4} → simpul 0 adalah Articulation Point! Namun, setiap sisi berada di dalam sebuah segitiga sehingga graf ini TIDAK punya satu pun Bridge! Sebaliknya, jika dua segitiga dihubungkan oleh sisi (2, 3), maka (2, 3) adalah Bridge sekaligus simpul 2 dan 3 adalah Articulation Point. Latihan: Tunjukkan bahwa pohon berorde n ≥ 3 memiliki tepat n - 1 Bridge dan n - daun Articulation Point.</p>
<h4>Batas Cakupan</h4><p>Fokus: graf tak-berarah; pemutusan graf berarah (SCC & Min-Cut) dibahas pada Bab 6 dan Bab 12.</p>
<h4>Keterkaitan</h4><p>Memanfaatkan struktur Back Edge graf tak-berarah 3.D, sebelum menurunkan nilai tin[u] dan low[u] Tarjan di 5.B. Sumber: Cormen dkk., Intro. Algorithms Ed. 4 (2022) Soal 20-2; Skiena, Algorithm Design Manual Ed. 3 (2020) §7.9.2.</p>
<h4>Kesalahan umum</h4><p>Mengira simpul berderajat 2 pasti merupakan Articulation Point (padahal pada segitiga, semua simpul berderajat 2 dan tak satu pun Articulation Point).</p>
</details>
<details>
<summary><h3>B. Algoritma Tarjan O(V + E): Nilai disc[u] (tin) dan low[u]</h3></summary>
<p><strong>Catatan:</strong> Menghitung dua array penanda DFS (waktu temuan tin[u] dan waktu terendah terjangkau low[u]) dalam satu kali lintasan O(V + E).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu menurunkan makna dan pembaruan nilai low[u] pada Tree Edge maupun Back Edge.</p>
<h4>Poin bahasan</h4><ul><li>tin[u] (discovery time) mencatat urutan kunjungan DFS ke simpul u.</li><li>low[u] mencatat nilai tin terkecil yang dapat dicapai dari subpohon u melalui maksimal satu Back Edge (jalan pintas kembali ke leluhur).</li><li>Saat bertemu Tree Edge (u, v): jalankan dfs(v) lalu perbarui low[u] = min(low[u], low[v]); saat bertemu Back Edge (u, v) dengan v ≠ parent[u]: perbarui low[u] = min(low[u], tin[v])!</li></ul>
<h4>Definisi &amp; notasi</h4><p>low[u] = min(tin[u], min_{(u,w) Back Edge} tin[w], min_{(u,v) Tree Edge} low[v]).</p>
<h4>Rumus &amp; prosedur</h4><p>Pembaruan Back Edge wajib memakai tin[v] (BUKAN low[v]!), karena aturan hanya mengizinkan satu lompatan Back Edge dari subpohon untuk menghitung Articulation Point dengan benar.</p>
<h4>Contoh &amp; latihan</h4><p>Graf 0-1, 1-2, 2-0 (segitiga) dengan tambahan 2-3: mulai di 0 (tin=0, low=0) → ke 1 (tin=1, low=1) → ke 2 (tin=2, low=2). Dari 2 cek 0 (Back Edge): low[2] = min(2, tin[0]) = 0! Dari 2 ke 3 (Tree Edge): tin[3]=3, low[3]=3; balik ke 2 → low[2]=min(0, 3)=0. Balik ke 1 → low[1]=min(1, low[2])=0. Hasil: low=[0, 0, 0, 3]. Terlihat low[3]=3 &gt; tin[2]=2! Latihan: Mengapa memakai `low[v]` pada Back Edge aman untuk Bridge tetapi SALAH untuk Articulation Point?</p>
<h4>Batas Cakupan</h4><p>Fokus: definisi dan kalkulasi tin/low pada graf tak-berarah; penerapannya pada kondisi Bridge & Articulation Point di 5.C.</p>
<h4>Keterkaitan</h4><p>Mengimplementasikan dasar Teorema Tarjan dari konsep 5.A, sebelum merumuskan dua aturan keputusannya di 5.C. Sumber: Tarjan (1972), SIAM J. Comput. 1(2); Laaksonen, Competitive Programmer's Handbook (2018) §12.3.</p>
<h4>Kesalahan umum</h4><p>Memperbarui `low[u] = min(low[u], low[v])` saat menemui Back Edge (u, v) alih-alih `tin[v]`, yang dapat menyembunyikan Articulation Point di atas v!</p>
</details>
<details>
<summary><h3>C. Aturan Kondisi Bridge (low[v] &gt; tin[u]) & Articulation Point (low[v] ≥ tin[u] + Kasus Akar)</h3></summary>
<p><strong>Catatan:</strong> Membedakan secara tajam tanda ketaksamaan ketat (&gt;) untuk Bridge terhadap tanda tak-ketat (≥) plus kasus khusus akar pohon DFS untuk Articulation Point.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu menerapkan kedua syarat Tarjan pada simpul akar maupun bukan-akar dengan tepat.</p>
<h4>Poin bahasan</h4><ul><li>Sisi pohon (u, v) adalah Bridge jika dan hanya jika low[v] &gt; tin[u] (subpohon v tidak punya jalan kembali ke u maupun di atas u!).</li><li>Simpul non-akar u adalah Articulation Point jika ada minimal satu anak pohon v dengan low[v] ≥ tin[u] (subpohon v tidak bisa melompat melewati u ke atas).</li><li>Kasus khusus Akar Pohon DFS (root): karena tak ada simpul di atas root, low[v] ≥ tin[root] selalu benar! Jadi root adalah Articulation Point jika dan hanya jika memiliki ≥ 2 anak independen di pohon DFS.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Kriteria Tarjan: (1) Bridge(u, v) ⇔ low[v] &gt; tin[u]; (2) CutVertex(u ≠ root) ⇔ ∃v anak(u): low[v] ≥ tin[u]; (3) CutVertex(root) ⇔ children_in_DFS_tree(root) ≥ 2.</p>
<h4>Rumus &amp; prosedur</h4><p>Multi-edge handling untuk Bridge: jika graf boleh punya sisi paralel antara u dan v, abaikan hanya satu instans parent (atau pakai edge_id != parent_edge_id).</p>
<h4>Contoh &amp; latihan</h4><p>Pada contoh 5.B (segitiga 0-1-2 + ekor 2-3): tin=[0,1,2,3], low=[0,0,0,3]. Cek Bridge: pada (2,3), low[3]=3 &gt; tin[2]=2 → (2,3) BRIDGE! Pada (1,2), low[2]=0 ≤ tin[1]=1 → bukan Bridge. Cek Cut Vertex: root=0 hanya punya 1 anak DFS (yaitu 1) → 0 bukan Cut Vertex! Simpul 1: anak 2 punya low[2]=0 &lt; tin[1]=1 → bukan. Simpul 2: anak 3 punya low[3]=3 ≥ tin[2]=2 → simpul 2 adalah Articulation Point! Latihan: Apa yang terjadi jika contoh 5.B di-DFS mulai dari simpul 2?</p>
<h4>Batas Cakupan</h4><p>Fokus: Bridge dan Articulation Point pada graf tak-berarah; pengelompokan komponen Biconnected dibahas di 5.D.</p>
<h4>Keterkaitan</h4><p>Menyelesaikan algoritma Tarjan 5.B dengan kondisi keputusan akurat, sebelum mengekstrak blok Biconnected di 5.D. Sumber: Cormen dkk., Intro. Algorithms Ed. 4 (2022) Soal 20-2; Skiena, Algorithm Design Manual Ed. 3 (2020) §7.9.2.</p>
<h4>Kesalahan umum</h4><p>Menerapkan syarat `low[v] ≥ tin[u]` ke simpul akar DFS sehingga akar selalu salah dilaporkan sebagai Articulation Point walau hanya punya 1 cabang.</p>
</details>
<details>
<summary><h3>D. Biconnected Components (BCC) & Block-Cut Tree</h3></summary>
<p><strong>Catatan:</strong> Memecah graf tak-berarah menjadi blok-blok maksimal tanpa titik potong (BCC) menggunakan stack sisi selama DFS Tarjan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu mengekstrak seluruh Biconnected Components memakai stack sisi dan menyusunnya menjadi Block-Cut Tree.</p>
<h4>Poin bahasan</h4><ul><li>Setiap sisi graf tak-berarah berada di dalam tepat satu Biconnected Component (BCC), namun sebuah Articulation Point dapat dimiliki oleh beberapa BCC sekaligus!</li><li>Saat DFS menelusuri sisi (u, v) (baik Tree Edge maupun Back Edge baru), push sisi ke stack.</li><li>Ketika kondisi Cut Vertex `low[v] ≥ tin[u]` terpenuhi pada Tree Edge (u, v), pop sisi dari stack sampai sisi (u, v) terangkat → itu membentuk satu BCC utuh!</li></ul>
<h4>Definisi &amp; notasi</h4><p>Biconnected Component adalah subgraf terhubung maksimal yang tidak memiliki Articulation Point (termasuk komponen jembatan tunggal 2-simpul). Block-Cut Tree adalah pohon bipartit yang menghubungkan tiap BCC ke Articulation Point yang termuat di dalamnya.</p>
<h4>Rumus &amp; prosedur</h4><p>Kompleksitas ekstraksi BCC + Block-Cut Tree: O(V + E). Pada pohon Block-Cut, semua lintasan sederhana antara dua simpul pasti melewati himpunan Articulation Point yang sama.</p>
<h4>Contoh &amp; latihan</h4><p>Pada graf dasi kupu-kupu (segitiga 0-1-2 dan segitiga 0-3-4): ketika DFS dari 0 menelusuri 0-1, 1-2, 2-0 lalu kembali ke 0, anak 1 memenuhi low[1]=0 ≥ tin[0]=0 → pop stack sampai (0,1) menghasilkan BCC #1 = {(0,1), (1,2), (2,0)}. Berikutnya DFS ke 0-3, 3-4, 4-0 → pop menghasilkan BCC #2 = {(0,3), (3,4), (4,0)}. Block-Cut Tree-nya berbentuk B1 — (Cut 0) — B2! Latihan: Mengapa satu sisi tunggal Bridge juga dihitung sebagai satu BCC?</p>
<h4>Batas Cakupan</h4><p>Fokus: ekstraksi BCC berbasis sisi (vertex-biconnected); Bridge-Block Tree (2-edge-connected components) memakai konsep serupa tanpa sisi di cut.</p>
<h4>Keterkaitan</h4><p>Memperluas 5.C untuk memetakan struktur blok graf tak-berarah, sebelum membahas orientasi berarah pada jembatan di 5.E. Sumber: Cormen dkk., Intro. Algorithms Ed. 4 (2022) Soal 20-2; Hopcroft & Tarjan (1973), Comm. ACM 16(6).</p>
<h4>Kesalahan umum</h4><p>Menyimpan simpul di stack alih-alih sisi untuk Vertex-BCC sehingga Articulation Point yang dipakai bersama oleh dua blok terhapus dari blok kedua.</p>
</details>
<details>
<summary><h3>E. Orientasi Graf Tak-Berarah Menjadi Strongly Connected (Robbins' Theorem)</h3></summary>
<p><strong>Catatan:</strong> Mengubah jalan dua arah menjadi jalan satu arah seluruhnya agar semua kota tetap saling terjangkau — hanya mungkin jika tidak ada Bridge!</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu membuktikan Teorema Robbins dan mengarahkan sisi graf bebas-jembatan menggunakan arah Tree Edge dan Back Edge DFS.</p>
<h4>Poin bahasan</h4><ul><li>Teorema Robbins (1939): suatu graf tak-berarah terhubung dapat diberi arah pada seluruh sisinya menjadi Strongly Connected jika dan hanya jika graf tersebut bebas dari Bridge (2-edge-connected)!</li><li>Jika ada Bridge (u, v), mengarahkannya u → v memutus jalan balik dari v ke u (dan sebaliknya).</li><li>Konstruksi orientasi dalam O(V + E): pada DFS tunggal, arahkan semua Tree Edge menjauh dari akar (u → v) dan semua Back Edge kembali menuju leluhur (u → ancestor)!</li></ul>
<h4>Definisi &amp; notasi</h4><p>Strong Orientation adalah pemberian arah pada setiap sisi tak-berarah {u, v} ∈ E menjadi tepat satu busur berarah sehingga graf hasilnya terhubung kuat (SCC tunggal).</p>
<h4>Rumus &amp; prosedur</h4><p>Aturan DFS Robbins: untuk Tree Edge (u → v) arahkan u → v; untuk Back Edge antara u (lebih dalam) dan v (leluhur) arahkan u → v.</p>
<h4>Contoh &amp; latihan</h4><p>Pada siklus C_4 (0-1-2-3-0, tanpa Bridge): DFS mulai di 0 → Tree Edge arahkan 0→1, 1→2, 2→3. Di simpul 3 terdapat Back Edge ke leluhur 0 → arahkan 3→0! Seluruh graf kini membentuk siklus berarah 0→1→2→3→0 (Strongly Connected!). Jika ditambah daun 3-4, sisi (3,4) adalah Bridge → mustahil diarahkan agar 3 dan 4 saling menjangkau. Latihan: Terapkan aturan orientasi DFS pada graf dua segitiga yang berbagi sisi bersama.</p>
<h4>Batas Cakupan</h4><p>Fokus: konstruksi orientasi kuat pada graf bebas Bridge; teori komponen terhubung kuat (SCC) penuh dibahas di Bab 6.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 5 dengan menghubungkan Bridge 5.C ke konektivitas kuat graf berarah, sebagai transisi langsung menuju SCC di Bab 6.A. Sumber: Robbins (1939), American Mathematical Monthly 46(5); Kleinberg & Tardos, Algorithm Design (2005) §3.5.</p>
<h4>Kesalahan umum</h4><p>Mengarahkan Back Edge dari leluhur ke keturunan (sama arah dengan Tree Edge) yang gagal menyediakan jalan pulang ke akar.</p>
</details>
</details>
<details>
<summary><h2>Bab 6: Strongly Connected Components (SCC) & Kondensasi DAG</h2></summary>
<p><strong>Catatan:</strong> Memecah graf berarah menjadi komponen-komponen saling terjangkau (SCC) melalui Kosaraju dan Tarjan, mereduksinya ke DAG, serta memecahkan 2-SAT.</p>
<details>
<summary><h3>A. Definisi SCC & Graf Kondensasi (Condensation Graph) sebagai DAG</h3></summary>
<p><strong>Catatan:</strong> Memformalkan kelas ekuivalensi keterjangkauan dua arah pada graf berarah dan sifat asiklik dari graf hasil penyusutan komponennya.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu mendefinisikan SCC dan membuktikan mengapa menggabungkan tiap SCC menjadi satu simpul super selalu menghasilkan DAG.</p>
<h4>Poin bahasan</h4><ul><li>Dua simpul u dan v berada pada Strongly Connected Component (SCC) yang sama jika dan hanya jika u dapat menjangkau v DAN v dapat menjangkau u.</li><li>Relasi saling menjangkau adalah relasi ekuivalensi (refleksif, simetris, transitif) yang mempartisi V secara unik.</li><li>Jika setiap SCC C_i disusutkan menjadi satu simpul super, graf kondensasi G^{SCC} dijamin merupakan DAG (jika ada siklus antar C_i dan C_j, keduanya pasti menyatu menjadi satu SCC!).</li></ul>
<h4>Definisi &amp; notasi</h4><p>Strongly Connected Component adalah himpunan maksimal C ⊆ V sehingga ∀u, v ∈ C: u ⇝ v dan v ⇝ u. Condensation Graph G^{SCC} = (V^{SCC}, E^{SCC}) memiliki sisi (C_i, C_j) jika ∃u ∈ C_i, v ∈ C_j dengan (u, v) ∈ E.</p>
<h4>Rumus &amp; prosedur</h4><p>Sifat DAG G^{SCC}: setiap graf berarah G tersusun atas koleksi SCC yang mengalir satu arah secara topologis.</p>
<h4>Contoh &amp; latihan</h4><p>Graf 4 simpul: 0→1, 1→2, 2→0, dan 2→3. Simpul {0, 1, 2} saling menjangkau dalam siklus → membentuk SCC C_1 = {0, 1, 2}. Simpul 3 tidak punya jalan kembali ke {0, 1, 2} → membentuk SCC C_2 = {3}. Graf kondensasinya hanyalah dua simpul super dengan satu panah C_1 → C_2 (sebuah DAG!). Latihan: Tentukan SCC dan graf kondensasi jika ditambahkan sisi 3→1.</p>
<h4>Batas Cakupan</h4><p>Fokus: struktur ekuivalensi SCC; algoritma pencariannya dibahas di 6.B (Kosaraju) dan 6.C (Tarjan).</p>
<h4>Keterkaitan</h4><p>Menindaklanjuti konektivitas berarah 5.E menjadi dekomposisi graf berarah, sebelum mempelajari algoritma Kosaraju di 6.B. Sumber: Cormen dkk., Intro. Algorithms Ed. 4 (2022) §20.5; Dasgupta dkk., Algorithms (2008) §3.4.</p>
<h4>Kesalahan umum</h4><p>Mengira jika C_1 → C_2 ada di graf kondensasi maka harus ada jalan dari setiap simpul di C_1 ke C_2 tanpa melewati anggota lain di C_1.</p>
</details>
<details>
<summary><h3>B. Algoritma Kosaraju (Two-Pass DFS pada G dan Graf Transpos G^T)</h3></summary>
<p><strong>Catatan:</strong> Menemukan seluruh SCC dalam O(V + E) menggunakan dua lintasan DFS: pertama mencatat finish time di G, kedua menelusuri G^T dari f[u] terbesar.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu menelusuri dua fase Algoritma Kosaraju dan membuktikan mengapa urutan f[u] terbesar di G^T mengekstrak satu SCC bersih.</p>
<h4>Poin bahasan</h4><ul><li>Pass 1: Jalankan DFS pada G dan dorong simpul ke stack saat selesai (urutan finish time f[u] naik).</li><li>Buat graf transpos G^T (balik arah semua sisi (u, v) menjadi (v, u)); catatan: SCC milik G dan G^T persis identik!</li><li>Pass 2: Pop simpul u dari stack; jika belum dikunjungi di G^T, jalankan DFS(u) pada G^T → simpul yang keluar adalah tepat 1 SCC (sekaligus terurut topologis!).</li></ul>
<h4>Definisi &amp; notasi</h4><p>Algoritma Kosaraju-Sharir memanfaatkan fakta bahwa simpul dengan finish time terbesar di G pasti berada di 'source SCC' (in-degree 0 di G^{SCC}), yang menjadi 'sink SCC' (out-degree 0) di G^T.</p>
<h4>Rumus &amp; prosedur</h4><p>Kompleksitas: O(V + E) waktu (2× DFS + bangun G^T) dan O(V + E) memori. Bonus: urutan penemuan SCC di Pass 2 langsung sesuai Topological Sort G^{SCC}!</p>
<h4>Contoh &amp; latihan</h4><p>Graf 6.A (0→1→2→0, 2→3): Pass 1 mulai di 3 (stack=[3]), lalu ke 0→1→2 (stack=[3, 2, 1, 0]). Bangun G^T: 1→0, 2→1, 0→2, dan 3→2. Pass 2: pop 0 → DFS pada G^T menjangkau {0, 2, 1} (tidak bisa ke 3 karena sisi sekarang 3→2!) → SCC #1 = {0, 1, 2}. Pop 1, 2 (sudah visited). Pop 3 → DFS pada G^T hanya {3} → SCC #2 = {3}! Urutan [SCC #1, SCC #2] otomatis terurut topologis! Latihan: Mengapa Pass 2 Kosaraju GAGAL jika lupa membalik arah sisi menjadi G^T?</p>
<h4>Batas Cakupan</h4><p>Fokus: Kosaraju dua lintasan; algoritma satu lintasan tanpa membangun G^T dibahas di 6.C.</p>
<h4>Keterkaitan</h4><p>Memanfaatkan DFS post-order 4.C untuk membedah struktur 6.A, sebelum menyandingkannya dengan Tarjan SCC di 6.C. Sumber: Cormen dkk., Intro. Algorithms Ed. 4 (2022) §20.5; Dasgupta dkk., Algorithms (2008) §3.4.</p>
<h4>Kesalahan umum</h4><p>Menjalankan Pass 2 pada graf asli G alih-alih G^T (atau lupa membalik urutan stack dari Pass 1) sehingga seluruh graf tergabung ke satu komponen palsu.</p>
</details>
<details>
<summary><h3>C. Algoritma Tarjan Satu-Lintasan (One-Pass DFS + Stack Aktif)</h3></summary>
<p><strong>Catatan:</strong> Menemukan seluruh SCC hanya dalam satu kali lintasan DFS tanpa perlu membangun graf transpos G^T.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu memelihara stack aktif on_stack[] serta kondisi root SCC `low[u] == tin[u]` pada Algoritma Tarjan.</p>
<h4>Poin bahasan</h4><ul><li>Berbeda dari Bridge/BCC tak-berarah, pada graf berarah ada Cross Edge ke SCC lain yang sudah selesai — maka kita wajib memelihara boolean `on_stack[v]`!</li><li>Back/Cross Edge (u, v) hanya boleh memperbarui `low[u] = min(low[u], tin[v])` JIKA v masih berada di dalam stack (`on_stack[v] == True`)!</li><li>Saat selesai DFS(u), jika `low[u] == tin[u]`, u adalah kepala SCC: pop semua simpul dari stack sampai u keluar → membentuk 1 SCC (dalam urutan topologis terbalik).</li></ul>
<h4>Definisi &amp; notasi</h4><p>Algoritma Tarjan SCC mempertahankan invarian bahwa simpul yang berada di stack tepat merupakan simpul-simpul dari SCC yang belum selesai terekstrak.</p>
<h4>Rumus &amp; prosedur</h4><p>Waktu: O(V + E) dalam 1 lintasan DFS (lebih cepat konstan dan hemat memori dari Kosaraju karena tak perlu G^T). Syarat kepala SCC: low[u] == tin[u].</p>
<h4>Contoh &amp; latihan</h4><p>Graf 0→1→2→0 dan 2→3: DFS(0) push 0(tin=0,low=0) → ke 1 push 1(1,1) → ke 2 push 2(2,2) → ke 3 push 3(3,3). Simpul 3 tak punya jalan keluar: low[3]==tin[3]==3 → pop 3 sebagai SCC #1={3} (on_stack[3]=F)! Balik ke 2: low[2]=min(2, low[3]=3)=2; cek sisi 2→0 (0 masih on_stack!) → low[2]=min(2, tin[0])=0! Balik ke 1: low[1]=min(1,0)=0; balik ke 0: low[0]==tin[0]==0 → pop 2, 1, 0 sebagai SCC #2={0,1,2}! Latihan: Apa yang terjadi pada graf 0→1, 0→2, 2→1 jika `on_stack` tidak dicek?</p>
<h4>Batas Cakupan</h4><p>Fokus: Tarjan SCC 1-pass; perbandingan dengan Kosaraju untuk aplikasi 2-SAT dibahas di 6.D.</p>
<h4>Keterkaitan</h4><p>Mengadaptasi ide low/tin Tarjan 5.B ke graf berarah dan membandingkannya dengan Kosaraju 6.B, sebelum mengaplikasikannya pada 2-SAT di 6.D. Sumber: Tarjan (1972), SIAM J. Comput. 1(2); Laaksonen, Competitive Programmer's Handbook (2018) §17.2.</p>
<h4>Kesalahan umum</h4><p>Lupa mengecek `on_stack[v]` sebelum `low[u] = min(low[u], tin[v])`, menyebabkan Cross Edge ke SCC lain yang sudah di-pop menarik nilai low[u] ke bawah secara keliru.</p>
</details>
<details>
<summary><h3>D. Aplikasi SCC pada Masalah 2-SAT (Graf Implikasi)</h3></summary>
<p><strong>Catatan:</strong> Menyelesaikan sistem formula logika 2-CNF (2-SAT) dalam waktu linear O(N + M) menggunakan graf implikasi dan SCC.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu mengubah klausa (a ∨ b) menjadi dua busur implikasi serta menentukan kelayakan dan nilai kebenaran tiap variabel via urutan SCC.</p>
<h4>Poin bahasan</h4><ul><li>Setiap variabel boolean x_i dibuatkan 2 simpul: x_i (True) dan ¬x_i (False). Setiap klausa (a ∨ b) ekuivalen dengan dua implikasi: (¬a → b) dan (¬b → a).</li><li>Formula 2-SAT dapat dipenuhi (Satisfiable) jika dan hanya jika tidak ada variabel x_i di mana x_i dan ¬x_i berada pada SCC yang sama!</li><li>Jika layak, beri nilai x_i = True bila SCC(x_i) muncul SETELAH SCC(¬x_i) dalam urutan topologis (atau lebih awal di Tarjan yang urutannya terbalik).</li></ul>
<h4>Definisi &amp; notasi</h4><p>Graf Implikasi G_I untuk 2-SAT beranggotakan 2n simpul literal dan 2m busur implikasi berarah, di mana lintasan u ⇝ v berarti 'jika u benar maka v wajib benar'.</p>
<h4>Rumus &amp; prosedur</h4><p>Kelayakan: ∀i, comp[x_i] ≠ comp[¬x_i]. Penetapan nilai (dengan indeks Kosaraju menaik secara topologis): val[x_i] = (comp[x_i] &gt; comp[¬x_i]). Kompleksitas: O(n + m).</p>
<h4>Contoh &amp; latihan</h4><p>Formula (x ∨ y) ∧ (¬x ∨ y) ∧ (¬y ∨ ¬x): ubah ke implikasi: (¬x→y, ¬y→x), (x→y, ¬y→¬x), (y→¬x, x→¬y). Perhatikan dari x: x→y→¬x (berarti jika x=True maka x=False!), tetapi dari ¬x: ¬x→y→¬x (konsisten!) dan dari y: y→¬x→y (siklus {y, ¬x})! Uji SCC: {x} (topologi awal), {y, ¬x} (tengah), {¬y} (akhir? Cek: tidak ada ¬y→... ke y karena ¬y→x→¬y!). Karena x dan ¬x terpisah SCC, serta y dan ¬y terpisah SCC → SAT! Dengan urutan topologis comp[¬x] &gt; comp[x], maka x=False, y=True! Latihan: Uji apakah (x ∨ y) ∧ (x ∨ ¬y) ∧ (¬x ∨ y) ∧ (¬x ∨ ¬y) menghasilkan x dan ¬x di SCC yang sama.</p>
<h4>Batas Cakupan</h4><p>Fokus: pengantar formulasi 2-SAT via SCC; implementasi detail dan kasus terapan lanjutan diulas kembali di Bab 16.A.</p>
<h4>Keterkaitan</h4><p>Menjembatani Tarjan/Kosaraju 6.B–C ke pemecahan logika boolean polinomial (kontras dengan 3-SAT NP-Complete di Buku 10), sebelum mereduksi graf ke DAG + DP di 6.E. Sumber: Dasgupta dkk., Algorithms (2008) §3.4; Laaksonen, Competitive Programmer's Handbook (2018) §17.2.</p>
<h4>Kesalahan umum</h4><p>Memilih nilai x_i berdasarkan posisi lebih awal di urutan topologis (sehingga jika x_i → ¬x_i, menetapkan x_i = True langsung memicu kontradiksi).</p>
</details>
<details>
<summary><h3>E. Reduksi Masalah Jalur Graf Umum ke Kondensasi DAG + DP (Buku 08)</h3></summary>
<p><strong>Catatan:</strong> Memecahkan masalah optimasi pada graf berarah bersiklus (seperti pengumpulan koin maksimum di semua simpul terjangkau) dengan menyusutkan SCC terlebih dahulu.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu menggabungkan algoritma SCC, pembangunan Condensation DAG, dan Dynamic Programming pada DAG dalam O(V + E).</p>
<h4>Poin bahasan</h4><ul><li>Graf berarah umum dengan siklus tidak bisa langsung diproses oleh Topological Sort atau DP karena ketergantungan melingkar.</li><li>Jika sebuah siklus boleh dilewati bebas (misal mengumpulkan koin/poin di tiap simpul maksimal 1 kali), semua simpul dalam satu SCC dapat dikumpulkan sekaligus!</li><li>Susutkan tiap SCC menjadi simpul super berjumlah bobot = ∑ bobot anggota SCC, hilangkan sisi ganda antar-SCC, lalu jalankan DP pada Condensation DAG.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Kerangka SCC + DAG DP memetakan graf berarah berbobot simpul G = (V, E, c) menjadi G^{SCC} dengan bobot C_k = ∑_{v ∈ C_k} c(v) dan menyelesaikannya lewat dp[C_k] = C_k + max_{(C_j, C_k) ∈ E^{SCC}} dp[C_j].</p>
<h4>Rumus &amp; prosedur</h4><p>Total waktu tetap linear O(V + E): Tarjan/Kosaraju O(V + E) + bangun G^{SCC} O(V + E) + DP DAG O(V + E).</p>
<h4>Contoh &amp; latihan</h4><p>Graf 4 ruangan berkoin [4, 5, 2, 7] dengan jalan 0→1, 1→0, 1→2, 2→3: ruangan {0, 1} membentuk SCC C_0 dengan total koin 4 + 5 = 9! Dari C_0 keluar jalan ke C_1={2} (koin 2) lalu ke C_2={3} (koin 7). Pada DAG [C_0(9) → C_1(2) → C_2(7)], DP memberi koin maksimum 9 + 2 + 7 = 18! Latihan: Mengapa teknik ini tidak berlaku jika graf melarang mengunjungi simpul mana pun lebih dari satu kali pada lintasan?</p>
<h4>Batas Cakupan</h4><p>Fokus: reduksi graf bersiklus ke DAG; detail teknik DP sudah dibahas di Buku 08, lalu kita beralih ke Shortest Path Dijkstra di Bab 7.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 6 dengan jembatan dari SCC ke DAG DP Buku 08, sebelum memulai bab inti Algoritma Dijkstra di Bab 7.A. Sumber: Laaksonen, Competitive Programmer's Handbook (2018) §17.1; Dasgupta dkk., Algorithms (2008) §3.4.</p>
<h4>Kesalahan umum</h4><p>Lupa menghapus sisi internal di dalam SCC yang sama saat membangun graf kondensasi sehingga graf hasil masih memiliki self-loop dan gagal diurutkan Kahn.</p>
</details>
</details>
<details>
<summary><h2>Bab 7: Lintasan Terpendek Tak-Negatif: Algoritma Dijkstra</h2></summary>
<p><strong>Catatan:</strong> Mengupas algoritma Dijkstra untuk Single-Source Shortest Path pada bobot tak-negatif beserta varian struktur data dan batas kegagalannya.</p>
<details>
<summary><h3>A. Mekanisme Relaksasi Sisi & Invarian Himpunan Terselesaikan S</h3></summary>
<p><strong>Catatan:</strong> Memformalkan operasi relaksasi dan bukti kebenaran invarian himpunan simpul final S pada Dijkstra.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu menelusuri operasi relaksasi sisi dan membuktikan mengapa jarak simpul saat diekstrak sudah optimal.</p>
<h4>Poin bahasan</h4><ul><li>Inisialisasi dist[s] = 0 dan dist[v] = ∞ untuk v ≠ s; himpunan S menampung simpul berjarak final.</li><li>Relaksasi sisi (u, v) dengan bobot w ≥ 0 memperbarui dist[v] = min(dist[v], dist[u] + w) jika dist[u] + w &lt; dist[v].</li><li>Karena seluruh w ≥ 0, simpul u ber-dist[u] terkecil di luar S tak mungkin diperpendek lagi lewat simpul lain di V \ S.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Invarian Dijkstra: setiap kali simpul u diekstrak ke dalam S, berlaku dist[u] = δ(s, u) (jarak terpendek sejati dari s ke u).</p>
<h4>Rumus &amp; prosedur</h4><p>Kondisi relaksasi: jika dist[u] + w(u, v) &lt; dist[v], maka dist[v] ← dist[u] + w(u, v) dan pred[v] ← u.</p>
<h4>Contoh &amp; latihan</h4><p>Graf berarah dari s: s→A (4), s→B (2), B→A (1), A→C (3). Awal: dist=[s:0, A:∞, B:∞, C:∞]. Ekstrak s (0): relaksasi A=4, B=2. Ekstrak B (2): relaksasi A=min(4, 2+1)=3! Ekstrak A (3): relaksasi C=3+3=6. Ekstrak C (6). Jarak final: s=0, B=2, A=3, C=6. Latihan: Apa nilai pred[A] pada akhir eksekusi?</p>
<h4>Batas Cakupan</h4><p>Fokus: mekanika relaksasi dan invarian S pada bobot w ≥ 0; implementasi heap dan graf padat dibahas di 7.B dan 7.C.</p>
<h4>Keterkaitan</h4><p>Melanjutkan konsep BFS berbobot satuan dari Bab 2 menuju implementasi priority queue di 7.B. Sumber: Cormen dkk., Intro. Algorithms Ed. 4 (2022) §22.3; Dasgupta dkk., Algorithms (2008) §4.4.</p>
<h4>Kesalahan umum</h4><p>Menganggap simpul langsung optimal saat pertama kali masuk antrean (seperti BFS), padahal nilainya baru final saat diekstrak dari min-heap.</p>
</details>
<details>
<summary><h3>B. Implementasi Dijkstra dengan Binary Heap & Lazy Deletion O((V+E) log V)</h3></summary>
<p><strong>Catatan:</strong> Membandingkan operasi decrease-key murni dengan teknik lazy deletion pada min-heap standar.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu mengimplementasikan Dijkstra efisien menggunakan priority queue standar dengan strategi lazy deletion.</p>
<h4>Poin bahasan</h4><ul><li>Heap standar (seperti heapq Python atau priority_queue C++) tidak mendukung decrease-key O(log V) secara langsung.</li><li>Strategi lazy deletion mendorong pasangan (dist_baru, v) ke heap dan mengabaikan entri usang saat pop jika d &gt; dist[v].</li><li>Ukuran heap maksimal O(E) sehingga kompleksitas waktu menjadi O((V + E) log E) = O((V + E) log V) untuk graf sederhana.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Lazy deletion adalah pola pemrosesan antrean prioritas yang membiarkan entri kedaluwarsa tetap di heap dan menyaringnya saat ekstraksi.</p>
<h4>Rumus &amp; prosedur</h4><p>Kompleksitas: O((V + E) log V) dengan Binary Heap; secara teoretis O(V log V + E) dengan Fibonacci Heap.</p>
<h4>Contoh &amp; latihan</h4><p>Saat B→A (1) memperbaiki dist[A] dari 4 menjadi 3, heap berisi [(3, A), (4, A)]. Pop pertama mengambil (3, A) karena 3 == dist[A]; saat (4, A) keluar berikutnya, dicek 4 &gt; dist[A] (3) → dilewati dalam O(1) tanpa merelaksasi tetangga A dua kali. Latihan: Berapa kali maksimal satu simpul boleh memicu loop relaksasi tetangganya?</p>
<h4>Batas Cakupan</h4><p>Fokus: implementasi binary heap dan lazy deletion; struktur Fibonacci Heap tidak diimplementasikan rinci karena konstanta besar.</p>
<h4>Keterkaitan</h4><p>Menggunakan fondasi antrean prioritas dari Buku 03 dan disiapkan untuk perbandingan graf padat di 7.C. Sumber: Laaksonen, Competitive Programmer's Handbook (2018) §13.2; Cormen dkk., Intro. Algorithms Ed. 4 (2022) §22.3.</p>
<h4>Kesalahan umum</h4><p>Lupa menambahkan pemeriksaan if d &gt; dist[u]: continue setelah pop sehingga simpul usang diproses ulang dan merusak kompleksitas O((V+E) log V).</p>
</details>
<details>
<summary><h3>C. Varian Dijkstra O(V^2) untuk Graf Padat & Dial's Algorithm O(V + E + W)</h3></summary>
<p><strong>Catatan:</strong> Mengoptimalkan Dijkstra saat E ≈ V^2 atau saat bobot sisi berupa bilangan bulat kecil.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu memilih varian O(V^2) tanpa heap untuk graf padat atau Dial's Algorithm untuk bobot bulat kecil.</p>
<h4>Poin bahasan</h4><ul><li>Pada graf padat (E ≈ V^2), pencarian linier simpul minimum butuh O(V^2) total tanpa overhead log V dari heap.</li><li>Dial's Algorithm mengganti heap dengan array bucket berukuran V·W_max (atau W_max + 1 secara sirkular) untuk bobot bulat 0..W_max.</li><li>Karena setiap relaksasi hanya memajukan jarak maksimal W_max, Dial berjalan dalam O(V + E + V·W_max) atau O(V·W_max + E).</li></ul>
<h4>Definisi &amp; notasi</h4><p>Dial's Algorithm (1969) adalah implementasi Dijkstra berbasis bucket queue untuk graf berbobot bilangan bulat non-negatif kecil.</p>
<h4>Rumus &amp; prosedur</h4><p>Graf padat tanpa heap: T(V, E) = O(V^2 + E) = O(V^2). Dial sirkular: ruang bucket W_max + 1, waktu O(V·W_max + E).</p>
<h4>Contoh &amp; latihan</h4><p>Untuk graf lengkap V = 2.000 simpul dan E = 2.000.000 sisi, Binary Heap melakukan ~2×10^6 log2(2000) ≈ 2,2×10^7 operasi heap, sedangkan pemindaian array O(V^2) hanya melakukan 4×10^6 perbandingan berurutan yang ramah cache. Jika bobot sisi hanya {1, 2, 3}, array 4 bucket sirkular langsung mengekstrak minimum dalam O(1) amortisasi. Latihan: Kapan Dial's Algorithm lebih lambat dari Binary Heap?</p>
<h4>Batas Cakupan</h4><p>Fokus: Dijkstra O(V^2) dan Dial's Algorithm; multi-level bucket Radix Heap dibahas singkat pada Bab 15.C.</p>
<h4>Keterkaitan</h4><p>Melengkapi 7.B dengan sudut pandang graf padat dan bobot diskret; terhubung ke 0-1 BFS di Bab 15.C. Sumber: Skiena, Algorithm Design Manual Ed. 3 (2020) §8.3; Cormen dkk., Intro. Algorithms Ed. 4 (2022) §22.3.</p>
<h4>Kesalahan umum</h4><p>Memakai Dial's Algorithm ketika bobot sisi bernilai hingga 10^9 sehingga alokasi array bucket langsung kehabisan memori (MLE).</p>
</details>
<details>
<summary><h3>D. Mengapa Dijkstra Gagal pada Bobot Negatif & Bukti Kontra Formal</h3></summary>
<p><strong>Catatan:</strong> Menunjukkan secara matematis dan lewat graf kontra mengapa asumsi w ≥ 0 wajib bagi Dijkstra.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu mengonstruksi contoh kontra sederhana yang membuktikan kegagalan Dijkstra pada sisi berbobot negatif.</p>
<h4>Poin bahasan</h4><ul><li>Invarian Dijkstra bergantung pada sifat monotonik: menambah sisi tak-negatif ke jalur tidak pernah memperkecil total bobot.</li><li>Jika ada sisi negatif (u, v) dengan w &lt; 0, simpul di luar S dapat memiliki jalur ke anggota S yang totalnya lebih kecil.</li><li>Sekali simpul masuk S, Dijkstra tidak pernah mengevaluasinya ulang meskipun jaraknya masih bisa turun.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Sifat monotonisitas lintasan (path monotonicity) mensyaratkan setiap ekstensi lintasan tidak mengurangi total biaya kumulatif.</p>
<h4>Rumus &amp; prosedur</h4><p>Syarat kegagalan: ada jalur s ⇝ y → x dengan dist(s, x) &gt; dist(s, y) + w(y, x) padahal x sudah diekstrak sebelum y.</p>
<h4>Contoh &amp; latihan</h4><p>Graf 3 simpul: s→A (2), s→B (5), B→A (-4). Dijkstra mengekstrak s (0), lalu memilih minimum antara A(2) dan B(5), yaitu A(2) masuk S dengan jarak final 2. Berikutnya B(5) diekstrak dan mencoba relaksasi A menjadi 5 + (-4) = 1, tetapi A sudah dikunci di S (atau jika diproses ulang di luar aturan standar, kompleksitasnya rusak jadi eksponensial pada graf berantai negatif). Jarak sejati ke A adalah 1! Latihan: Mengapa membuang syarat himpunan S pada bobot negatif berbahaya bagi waktu eksekusi?</p>
<h4>Batas Cakupan</h4><p>Fokus: analisis kegagalan Dijkstra pada bobot negatif; algoritma pengganti (Bellman-Ford & SPFA) dibahas di Bab 8.</p>
<h4>Keterkaitan</h4><p>Menjelaskan batas kesahihan 7.A dan menjadi jembatan langsung menuju Bab 8 (Bellman-Ford). Sumber: Dasgupta dkk., Algorithms (2008) §4.4; Cormen dkk., Intro. Algorithms Ed. 4 (2022) §22.3.</p>
<h4>Kesalahan umum</h4><p>Tetap menjalankan Dijkstra dengan anggapan 'asal tidak ada siklus negatif, Dijkstra aman'—padahal satu sisi negatif tanpa siklus pun sudah cukup menggagalkan Dijkstra.</p>
</details>
<details>
<summary><h3>E. Rekonstruksi Lintasan Terpendek, Tie-Breaking Leksikografis, & Multi-Source Dijkstra</h3></summary>
<p><strong>Catatan:</strong> Menangani rekonstruksi jalur via array parent, pemecahan seri bobot sama, dan banyak titik asal sekaligus.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu merekonstruksi rute terpendek, menentukan rute leksikografis terkecil, dan menjalankan Multi-Source Dijkstra.</p>
<h4>Poin bahasan</h4><ul><li>Array pred[v] menyimpan pendahulu optimal; jalur dari s ke t didapat dengan menelusuri pred mundur hingga s lalu membalik urutan.</li><li>Untuk tie-breaking leksikografis terkecil, definisikan urutan perbandingan atau jalankan Dijkstra terbalik dari tujuan t.</li><li>Multi-Source Dijkstra memasukkan semua sumber s_1, ..., s_k ke min-heap dengan dist[s_i] = 0 secara bersamaan.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Multi-Source Shortest Path mencari jarak minimum δ(S, v) = min_{s ∈ S} δ(s, v) dari sekumpulan simpul sumber S.</p>
<h4>Rumus &amp; prosedur</h4><p>Inisialisasi Multi-Source: untuk setiap s_i ∈ S, dist[s_i] ← 0 dan push(0, s_i); kompleksitas tetap O((V + E) log V).</p>
<h4>Contoh &amp; latihan</h4><p>Tiga pemadam kebakaran berada di simpul {1, 4, 7} pada peta kota berbobot menit tempuh. Memasukkan (0, 1), (0, 4), (0, 7) sekaligus ke satu heap Dijkstra menemukan waktu respons tercepat ke seluruh gedung dalam sekali jalan—bukan 3 kali Dijkstra terpisah! Untuk rute leksikografis dari s ke t saat ada dua jalur 1→2→4 dan 1→3→4 berbobot sama, lakukan relaksasi mundur dari t dengan membandingkan pred[u] &lt; u baru. Latihan: Mengapa Dijkstra maju biasa sulit menjamin urutan leksikografis dari depan?</p>
<h4>Batas Cakupan</h4><p>Fokus: rekonstruksi rute, tie-breaking, dan multi-source pada bobot tak-negatif; rute dibatasi k-sisi dibahas di Bab 9.C.</p>
<h4>Keterkaitan</h4><p>Memperluas 7.B untuk kebutuhan praktis pemetaan dan terhubung ke State-Space Dijkstra di 7.F. Sumber: Laaksonen, Competitive Programmer's Handbook (2018) §13.2; Skiena, Algorithm Design Manual Ed. 3 (2020) §8.3.</p>
<h4>Kesalahan umum</h4><p>Membandingkan jalur leksikografis hanya di simpul akhir t padahal kedua jalur sudah bergabung di simpul tengah sehingga pred[t] sama-sama satu simpul.</p>
</details>
<details>
<summary><h3>F. Lintasan Terpendek Kedua (Second-Shortest Path) & State-Space Dijkstra</h3></summary>
<p><strong>Catatan:</strong> Memodelkan kendala tambahan (kupon diskon, bahan bakar, atau jalur kedua) sebagai graf ruang keadaan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu merancang state-space graph (v, state) untuk menyelesaikan varian lintasan terpendek berkendala.</p>
<h4>Poin bahasan</h4><ul><li>State-Space Dijkstra memperluas simpul v menjadi pasangan (v, k) di mana k mencatat status (misalnya sisa kupon atau paritas langkah).</li><li>Untuk Second-Shortest Path (strictly atau non-strictly), simpan dua jarak terbaik dist1[v] dan dist2[v] di tiap simpul.</li><li>Setiap relaksasi memperbarui dist1 atau dist2 dan mendorong keduanya ke heap secara terpisah.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Graf ruang keadaan (state-space graph) merepresentasikan setiap kondisi tambahan sebagai lapisan simpul terpisah dalam graf berdimensi V × K.</p>
<h4>Rumus &amp; prosedur</h4><p>Kompleksitas State-Space Dijkstra dengan K status: O((K·V + K·E) log(K·V)).</p>
<h4>Contoh &amp; latihan</h4><p>Misalkan tersedia 1 kupon diskon separuh harga pada graf s→A (10), A→t (4). Ruang keadaan (v, used ∈ {0,1}): dari (s,0) ke (A,0) biaya 10, atau pakai kupon ke (A,1) biaya 5. Dari (A,0) ke (t,1) biaya 10 + 4/2 = 12, sedangkan dari (A,1) ke (t,1) biaya 5 + 4 = 9. Jarak minimum ke t adalah 9! Latihan: Jika lintasan terpendek kedua tidak boleh mengulang simpul yang sama, apakah cukup menyimpan dist1 dan dist2 saja?</p>
<h4>Batas Cakupan</h4><p>Fokus: State-Space Dijkstra dan k-shortest sederhana (k=2); algoritma Yen untuk k-shortest simple paths di luar cakupan inti.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 7 dengan generalisasi graf berlapis sebelum beralih ke bobot negatif di Bab 8. Sumber: Laaksonen, Competitive Programmer's Handbook (2018) §13.2; Cormen dkk., Intro. Algorithms Ed. 4 (2022) §22.3.</p>
<h4>Kesalahan umum</h4><p>Menerapkan state greedy (memilih kupon di sisi termahal lintasan terpendek awal) yang gagal ketika jalur alternatif yang sedikit lebih panjang punya satu sisi super mahal.</p>
</details>
</details>
<details>
<summary><h2>Bab 8: Bobot Negatif & Graf Asiklik: Bellman-Ford, SPFA, dan DAG</h2></summary>
<p><strong>Catatan:</strong> Menyelesaikan lintasan terpendek pada graf berbobot negatif, mendeteksi siklus negatif, serta memanfaatkan topologi DAG.</p>
<details>
<summary><h3>A. Algoritma Bellman-Ford O(VE) & Relaksasi Iteratif V-1 Putaran</h3></summary>
<p><strong>Catatan:</strong> Membahas prinsip relaksasi menyeluruh V-1 kali pada seluruh sisi graf untuk menangani bobot negatif.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu menelusuri iterasi Bellman-Ford dan menjelaskan mengapa V-1 putaran menjamin konvergensi jika tanpa siklus negatif.</p>
<h4>Poin bahasan</h4><ul><li>Lintasan sederhana terpanjang di graf V simpul memuat maksimal V - 1 sisi.</li><li>Setiap putaran merelaksasi seluruh E sisi; setelah putaran ke-k, semua lintasan optimal berpanjang ≤ k sisi pasti konvergen.</li><li>Total waktu eksekusi O(V·E) dengan ruang O(V) untuk jarak dan pendahulu.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Algoritma Bellman-Ford adalah metode pemrograman dinamis iteratif untuk Single-Source Shortest Path pada graf berarah berbobot sembarang.</p>
<h4>Rumus &amp; prosedur</h4><p>Kompleksitas waktu: O(|V|·|E|); dapat dihentikan dini (early exit) jika dalam satu putaran penuh tidak ada relaksasi yang berhasil.</p>
<h4>Contoh &amp; latihan</h4><p>Graf 4 simpul s, A, B, C dengan sisi s→A (4), s→B (5), B→A (-3), A→C (2). Putaran 1: dist=[0, 4, 5, ∞], lalu B→A menurunkan A jadi 5+(-3)=2, A→C jadi 4. Putaran 2: tidak ada perubahan → berhenti dini! Hasil: s=0, A=2, B=5, C=4 (berhasil mengatasi sisi -3 yang menggagalkan Dijkstra). Latihan: Mengapa urutan pemrosesan sisi bisa mengubah jumlah putaran, tetapi tidak mengubah hasil akhir?</p>
<h4>Batas Cakupan</h4><p>Fokus: mekanika V-1 putaran dan konvergensi; deteksi siklus negatif dibahas khusus pada 8.B.</p>
<h4>Keterkaitan</h4><p>Menjawab kegagalan Dijkstra dari Bab 7.D dan menjadi dasar deteksi siklus negatif di 8.B. Sumber: Cormen dkk., Intro. Algorithms Ed. 4 (2022) §22.1; Dasgupta dkk., Algorithms (2008) §4.6.</p>
<h4>Kesalahan umum</h4><p>Hanya melakukan relaksasi dari simpul yang terhubung langsung ke sumber tanpa mengecek kondisi dist[u] ≠ ∞ sehingga ∞ + w (negatif) meluap atau berkurang semu.</p>
</details>
<details>
<summary><h3>B. Deteksi Siklus Negatif & Penelusuran Anggota Siklus dari Putaran ke-V</h3></summary>
<p><strong>Catatan:</strong> Menggunakan putaran ke-V pada Bellman-Ford untuk mendeteksi dan merekonstruksi simpul-simpul pembentuk siklus negatif.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu mendeteksi keberadaan siklus negatif yang terjangkau dan mengekstrak daftar simpul penyusunnya.</p>
<h4>Poin bahasan</h4><ul><li>Jika pada putaran ke-V masih ada sisi (u, v) yang bisa direlaksasi, pasti terdapat siklus berbobot negatif yang terjangkau dari s.</li><li>Untuk mendeteksi siklus negatif di mana pun (tak harus terjangkau dari s), inisialisasi seluruh dist[v] = 0 (super-source virtual).</li><li>Melacak simpul x yang diperbarui pada putaran ke-V, mundur V langkah lewat pred[], lalu telusuri siklus hingga kembali ke simpul sama.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Siklus negatif adalah siklus berarah C dengan jumlah bobot seluruh sisinya ∑_{e ∈ C} w(e) &lt; 0 sehingga jarak terpendek tak terdefinisi (-∞).</p>
<h4>Rumus &amp; prosedur</h4><p>Rekonstruksi siklus: mulai dari x yang terelaksasi di putaran V, lakukan y ← pred[y] sebanyak |V| kali agar y pasti berada di dalam siklus.</p>
<h4>Contoh &amp; latihan</h4><p>Siklus A→B (2), B→C (-5), C→A (1) memiliki total bobot 2 - 5 + 1 = -2 &lt; 0. Pada V=3, setelah 2 putaran awal, putaran ke-3 masih menurunkan jarak C→A. Mengambil x=A lalu mundur V=3 kali lewat pred memastikan titik masuk berada tepat di siklus [A, B, C], bukan di ekor menuju siklus. Latihan: Mengapa kita harus mundur sebanyak V kali sebelum merekam anggota siklus?</p>
<h4>Batas Cakupan</h4><p>Fokus: deteksi dan ekstraksi siklus negatif; penerapannya pada arbitrase valuta asing dibahas sebagai ilustrasi domain.</p>
<h4>Keterkaitan</h4><p>Melanjutkan 8.A dan menjadi syarat pra-pemrosesan sebelum algoritma Johnson di Bab 9.D. Sumber: Cormen dkk., Intro. Algorithms Ed. 4 (2022) §22.1; Laaksonen, Competitive Programmer's Handbook (2018) §13.1.</p>
<h4>Kesalahan umum</h4><p>Menganggap simpul x yang terelaksasi di putaran ke-V otomatis merupakan anggota siklus, padahal x bisa saja hanya simpul hilir yang menerima penurunan dari siklus.</p>
</details>
<details>
<summary><h3>C. Shortest Path Faster Algorithm (SPFA): Antrean & Batas Kasus Terburuk</h3></summary>
<p><strong>Catatan:</strong> Mengoptimalkan Bellman-Ford di rata-rata kasus lewat antrean simpul berubah sambil mewaspadai degradasi O(VE).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu mengimplementasikan SPFA dengan pelacakan jumlah relaksasi dan mengetahui kapan harus menghindarinya.</p>
<h4>Poin bahasan</h4><ul><li>SPFA hanya mendorong simpul v ke antrean FIFO jika dist[v] baru saja turun dan v belum ada di antrean.</li><li>Pada banyak graf acak, rata-rata tiap simpul diproses konstan sehingga waktu empiris mendekati O(E).</li><li>Namun pada graf grid atau graf yang dirancang khusus (anti-SPFA), kompleksitas kasus terburuk tetap Θ(V·E).</li></ul>
<h4>Definisi &amp; notasi</h4><p>SPFA adalah varian berbasis antrean dari Bellman-Ford yang menghindari pemindaian ulang sisi dari simpul yang jaraknya tidak berubah.</p>
<h4>Rumus &amp; prosedur</h4><p>Deteksi siklus negatif di SPFA: jika cnt[v] ≥ |V| (simpul v direlaksasi minimal V kali), siklus negatif terdeteksi.</p>
<h4>Contoh &amp; latihan</h4><p>Pada graf jarang 10.000 simpul tanpa jebakan adversarial, SPFA rata-rata hanya memproses ~2E relaksasi, jauh lebih cepat daripada 9.999 × E pada Bellman-Ford polos. Namun pada graf rantai dengan cabang bobot besar yang berulang kali memicu relaksasi hilir, SPFA jatuh ke ~5×10^7 operasi (TLE pada batas ketat). Latihan: Mengapa memakai SPFA pada graf ber-bobot tak-negatif tetap berisiko dibanding Dijkstra?</p>
<h4>Batas Cakupan</h4><p>Fokus: mekanika antrean SPFA dan analisis risiko kasus terburuk; heuristik SLF/LLL hanya disebut sekilas.</p>
<h4>Keterkaitan</h4><p>Merupakan optimasi praktis dari 8.A yang berhadapan dengan Dijkstra (Bab 7) dalam pemilihan algoritma. Sumber: Laaksonen, Competitive Programmer's Handbook (2018) §13.1; Skiena, Algorithm Design Manual Ed. 3 (2020) §8.3.</p>
<h4>Kesalahan umum</h4><p>Lupa menyimpan array boolean in_queue[v] sehingga satu simpul masuk antrean berkali-kali dalam gelombang yang sama.</p>
</details>
<details>
<summary><h3>D. Lintasan Terpendek pada DAG dalam O(V + E) via Topological Sort</h3></summary>
<p><strong>Catatan:</strong> Memanfaatkan ketiadaan siklus pada DAG untuk menghitung lintasan terpendek maupun terpanjang secara linier.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu menghitung lintasan terpendek dan lintasan kritis (terpanjang) pada DAG berbobot sembarang dalam O(V + E).</p>
<h4>Poin bahasan</h4><ul><li>Karena DAG bebas siklus, seluruh dependensi pendahulu suatu simpul v pasti sudah muncul lebih awal dalam urutan topologis.</li><li>Cukup satu kali lintasan pada urutan topologis dari s untuk merelaksasi setiap sisi keluar sekali dalam O(V + E).</li><li>Berlaku pula untuk bobot negatif dan dapat dibalik menjadi Longest Path (Critical Path Method) dengan menukar min menjadi max.</li></ul>
<h4>Definisi &amp; notasi</h4><p>DAG Shortest Path adalah metode satu-lintasan linier berbasis pengurutan topologis untuk graf berarah asiklik berbobot sembarang.</p>
<h4>Rumus &amp; prosedur</h4><p>Kompleksitas: O(V + E) (topological sort + satu kali sapuan relaksasi). Longest Path pada DAG: ubah tanda bobot w menjadi -w atau pakai max().</p>
<h4>Contoh &amp; latihan</h4><p>DAG proyek berurutan topologis [A, B, C, D] dengan durasi sisi A→B (3), A→C (5), B→D (4), C→D (-1). Menghitung jalur terpendek dari A: A=0, proses A → B=3, C=5; proses B → D=7; proses C → D=min(7, 5-1)=4. Selesai dalam tepat 4 langkah tanpa heap! Jika mencari jalur kritis (terpanjang), D = max(3+4, 5-1) = 7. Latihan: Bisakah metode ini dipakai jika graf memiliki satu siklus positif?</p>
<h4>Batas Cakupan</h4><p>Fokus: lintasan terpendek dan terpanjang pada DAG; algoritma Topological Sort Kahn/DFS sudah dibahas di Bab 4.</p>
<h4>Keterkaitan</h4><p>Menggabungkan Topological Sort (Bab 4) dengan relaksasi sisi (Bab 7.A) dan mendasari DP on DAG di Buku 08. Sumber: Cormen dkk., Intro. Algorithms Ed. 4 (2022) §22.2; Dasgupta dkk., Algorithms (2008) §4.7.</p>
<h4>Kesalahan umum</h4><p>Memulai relaksasi dari simpul sebelum s dalam urutan topologis tanpa menyaring dist[u] = ∞ sehingga nilai tak hingga ikut menyebar.</p>
</details>
<details>
<summary><h3>E. Sistem Kendala Selisih (Difference Constraints) via Bellman-Ford</h3></summary>
<p><strong>Catatan:</strong> Merumuskan pertidaksamaan linier berbentuk x_j - x_i ≤ b_k menjadi graf berarah berbobot untuk diselesaikan oleh Bellman-Ford.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu menerjemahkan sistem kendala selisih ke dalam graf kendala dan menentukan kelayakan solusinya.</p>
<h4>Poin bahasan</h4><ul><li>Setiap variabel x_i dipetakan ke simpul v_i, dan pertidaksamaan x_j - x_i ≤ w dipetakan ke sisi berarah v_i → v_j berbobot w.</li><li>Tambahkan simpul sumber virtual v_0 dengan sisi nol v_0 → v_i berbobot 0 ke seluruh simpul agar semua komponen terjangkau.</li><li>Sistem memiliki solusi layak jika dan hanya jika graf kendala tidak mengandung siklus negatif; vektor dist[] adalah salah satu solusi valid.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Sistem kendala selisih (system of difference constraints) adalah himpunan m pertidaksamaan linier dengan setiap baris berbentuk x_j - x_i ≤ b_k.</p>
<h4>Rumus &amp; prosedur</h4><p>x_j - x_i ≤ w(i, j) ⇔ dist[j] ≤ dist[i] + w(i, j) (tepat merupakan invarian ketaksamaan segitiga lintasan terpendek!).</p>
<h4>Contoh &amp; latihan</h4><p>Tiga tugas jadwal memenuhi x2 - x1 ≤ 4, x3 - x2 ≤ -2, x1 - x3 ≤ -3. Graf memiliki siklus 1→2 (4), 2→3 (-2), 3→1 (-3) dengan total bobot 4 - 2 - 3 = -1 &lt; 0. Karena muncul siklus negatif, sistem pertidaksamaan ini tidak memiliki solusi real! Jika sisi 3→1 diubah menjadi -1, total siklus = 1 ≥ 0 dan Bellman-Ford dari v_0 menghasilkan [0, 0, -2] yang memenuhi semua kendala. Latihan: Bagaimana mengubah kendala x_j - x_i ≥ 5 ke bentuk standar ≤?</p>
<h4>Batas Cakupan</h4><p>Fokus: reduksi pertidaksamaan selisih 2-variabel ke Bellman-Ford; pemrograman linier umum (Simpleks) di luar cakupan.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 8 dengan aplikasi pemodelan matematis dari Bellman-Ford sebelum beralih ke APSP di Bab 9. Sumber: Cormen dkk., Intro. Algorithms Ed. 4 (2022) §22.4; Skiena, Algorithm Design Manual Ed. 3 (2020) §8.3.</p>
<h4>Kesalahan umum</h4><p>Terbalik arah panah saat memodelkan x_j - x_i ≤ w (menulis j → i alih-alih i → j) sehingga seluruh tanda solusi terbalik.</p>
</details>
</details>
<details>
<summary><h2>Bab 9: All-Pairs Shortest Paths: Floyd-Warshall & Johnson</h2></summary>
<p><strong>Catatan:</strong> Menghitung lintasan terpendek antar seluruh pasangan simpul pada graf padat maupun jarang.</p>
<details>
<summary><h3>A. Algoritma Floyd-Warshall O(V^3): Pemrograman Dinamis Perantara Simpul k</h3></summary>
<p><strong>Catatan:</strong> Membangun tabel jarak semua-pasangan menggunakan iterasi simpul perantara k dari 1 hingga V.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu menuliskan relasi rekurensi Floyd-Warshall dan menjelaskan mengapa loop k wajib berada di posisi terluar.</p>
<h4>Poin bahasan</h4><ul><li>Keadaan d[k][i][j] menyatakan jarak terpendek dari i ke j yang hanya boleh memakai simpul perantara dari {1..k}.</li><li>Relasi DP: jalur terbaik bisa melewati k (d[i][k] + d[k][j]) atau tidak melewatinya (d[i][j]).</li><li>Karena pembaruan lapis k hanya membaca baris k dan kolom k yang tidak berubah pada iterasi k, matriks bisa diperbarui in-place O(V^2).</li></ul>
<h4>Definisi &amp; notasi</h4><p>Algoritma Floyd-Warshall adalah metode pemrograman dinamis berwaktu O(V^3) untuk menyelesaikan All-Pairs Shortest Paths (APSP).</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk k = 1..V, i = 1..V, j = 1..V: d[i][j] ← min(d[i][j], d[i][k] + d[k][j]). Kompleksitas: O(V^3) waktu, O(V^2) ruang.</p>
<h4>Contoh &amp; latihan</h4><p>Graf 3 simpul: 1→2 (3), 2→3 (2), 1→3 (8), diagonal 0. Awal d[1][3] = 8. Pada k=1: tidak ada perbaikan. Pada k=2: d[1][3] = min(8, d[1][2] + d[2][3]) = min(8, 3 + 2) = 5! Jika loop i, j ditaruh di luar k, saat menghitung d[1][3] mungkin d[1][2] belum selesai diperbarui untuk k yang lebih kecil. Latihan: Mengapa d[i][i] harus diinisialisasi 0 dan sisi tak ada diisi ∞ (bukan 0)?</p>
<h4>Batas Cakupan</h4><p>Fokus: formulasi DP dan urutan loop Floyd-Warshall; rekonstruksi jalur dan penutupan transitif dibahas di 9.B.</p>
<h4>Keterkaitan</h4><p>Menyambung pendekatan DP tabel dari Buku 08 ke masalah graf APSP serta mendasari 9.B dan 9.C. Sumber: Cormen dkk., Intro. Algorithms Ed. 4 (2022) §23.2; Laaksonen, Competitive Programmer's Handbook (2018) §13.3.</p>
<h4>Kesalahan umum</h4><p>Menaruh loop k di paling dalam (i, j, k) sehingga algoritma gagal mempertimbangkan jalur multi-perantara secara bertahap.</p>
</details>
<details>
<summary><h3>B. Rekonstruksi Jalur Floyd-Warshall, Transitive Closure (Warshall), & Siklus Negatif</h3></summary>
<p><strong>Catatan:</strong> Menambahkan matriks next[i][j] untuk merekonstruksi rute, mengecek keterjangkauan biner, dan mendeteksi siklus negatif.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu merekonstruksi rute APSP, menghitung Transitive Closure dengan operasi bitwise, dan mendeteksi siklus negatif di diagonal.</p>
<h4>Poin bahasan</h4><ul><li>Simpan matriks next[i][j] (diinisialisasi j jika ada sisi i→j); tiap kali d[i][k] + d[k][j] &lt; d[i][j], set next[i][j] = next[i][k].</li><li>Transitive Closure (Algoritma Warshall) mengganti min/+ menjadi OR/AND: R[i][j] |= (R[i][k] & R[k][j]) yang bisa dipercepat bitset O(V^3 / 64).</li><li>Siklus negatif terdeteksi setelah loop selesai jika terdapat simpul i dengan d[i][i] &lt; 0.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Transitive Closure dari graf berarah G adalah graf G* di mana sisi (i, j) ada jika dan hanya jika ada lintasan berarah dari i ke j di G.</p>
<h4>Rumus &amp; prosedur</h4><p>Deteksi keterjangkauan lewat siklus negatif: pasangan (i, j) punya jarak -∞ jika ada k dengan d[i][k] &lt; ∞, d[k][j] &lt; ∞, dan d[k][k] &lt; 0.</p>
<h4>Contoh &amp; latihan</h4><p>Pada contoh 9.A (1→2→3), awal next[1][3] = 3. Saat k=2 memperbaiki d[1][3] menjadi 5, next[1][3] diperbarui menjadi next[1][2] = 2. Penelusuran dari 1 ke 3: u=1 → u=next[1][3]=2 → u=next[2][3]=3 → jalur [1, 2, 3]. Jika ada sisi 3→1 (-6), maka d[1][1] = min(0, 5 + (-6)) = -1 &lt; 0 yang menandakan siklus negatif. Latihan: Bagaimana cara memakai bitset 64-bit untuk mempercepat Warshall pada V = 2.000?</p>
<h4>Batas Cakupan</h4><p>Fokus: rekonstruksi rute, Warshall bitset, dan deteksi siklus negatif; varian minimax/k-edge dibahas di 9.C.</p>
<h4>Keterkaitan</h4><p>Melengkapi 9.A dengan fitur produksi rute dan deteksi anomali sebelum varian aljabar matriks di 9.C. Sumber: Cormen dkk., Intro. Algorithms Ed. 4 (2022) §23.2; Skiena, Algorithm Design Manual Ed. 3 (2020) §8.3.</p>
<h4>Kesalahan umum</h4><p>Mengalami integer overflow saat menjumlahkan ∞ + (-w) jika ∞ dipakai terlalu besar (misalnya INT_MAX alih-alih 10^15 pada 64-bit) atau lupa mengecek d[i][k] &lt; ∞ dan d[k][j] &lt; ∞.</p>
</details>
<details>
<summary><h3>C. Aplikasi Minimax/Maximin Path & Lintasan Tepat k Sisi via Eksponensiasi Matriks</h3></summary>
<p><strong>Catatan:</strong> Memperluas semiring (min, +) ke (min, max) untuk bottleneck path dan perkalian matriks cepat untuk tepat k langkah.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu memodifikasi operator Floyd-Warshall untuk minimax/maximin dan menghitung lintasan tepat k sisi dalam O(V^3 log k).</p>
<h4>Poin bahasan</h4><ul><li>Minimax Path (kapasitas botol-leher terkecil): ganti d[i][k] + d[k][j] dengan max(d[i][k], d[k][j]) dan ambil min-nya.</li><li>Maximin Path (lebar jalan maksimum): ganti menjadi d[i][j] = max(d[i][j], min(d[i][k], d[k][j])).</li><li>Untuk lintasan tepat k sisi, pakai perkalian matriks semiring (min, +) dengan binary exponentiation dalam O(V^3 log k).</li></ul>
<h4>Definisi &amp; notasi</h4><p>Semiring tropis (min, +) mendefinisikan operasi penjumlahan sebagai min dan perkalian sebagai + pada perkalian matriks jarak graf.</p>
<h4>Rumus &amp; prosedur</h4><p>Perkalian matriks jarak (W^(m))[i][j] = min_{1 ≤ p ≤ V} (W^(m-1)[i][p] + W[p][j]); pangkat ke-k dihitung dalam O(V^3 log k).</p>
<h4>Contoh &amp; latihan</h4><p>Jaringan pipa dengan kapasitas sisi 1→2 (10), 2→3 (4), 1→3 (3). Untuk Maximin (debit maksimum) dari 1 ke 3: jalur langsung 1→3 kapasitasnya 3; lewat 2 kapasitasnya min(10, 4) = 4. Jadi d[1][3] = max(3, 4) = 4! Sementara untuk menghitung jarak terpendek dengan tepat k = 8 sisi, cukup 3 kali kuadrat matriks (W → W^2 → W^4 → W^8). Latihan: Mengapa Floyd-Warshall standar tidak bisa dipakai untuk mencari lintasan dengan tepat k sisi?</p>
<h4>Batas Cakupan</h4><p>Fokus: semiring (min, max), (max, min), dan matrix exponentiation (min, +); teori aljabar semiring abstrak di luar cakupan.</p>
<h4>Keterkaitan</h4><p>Menghubungkan APSP graf dengan eksponensiasi matriks dari Buku 06 dan menjadi pembanding Bottleneck MST di Bab 10.D. Sumber: Cormen dkk., Intro. Algorithms Ed. 4 (2022) §23.1; Laaksonen, Competitive Programmer's Handbook (2018) §13.3.</p>
<h4>Kesalahan umum</h4><p>Memakai matriks identitas biasa (1 di diagonal) saat eksponensiasi semiring (min, +), padahal elemen netral perkalian semiring (min, +) adalah 0 di diagonal dan ∞ di luar diagonal.</p>
</details>
<details>
<summary><h3>D. Algoritma Johnson O(V^2 log V + VE): Reweighting Bebas Siklus Negatif untuk Graf Jarang</h3></summary>
<p><strong>Catatan:</strong> Menggabungkan Bellman-Ford dan V kali Dijkstra lewat teknik reweighting potensial h(v) agar bobot tetap tak-negatif.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu menjalankan reweighting Johnson dan mengembalikan jarak asli antar semua pasangan simpul.</p>
<h4>Poin bahasan</h4><ul><li>Tambahkan simpul virtual q dengan sisi q→v berbobot 0 ke semua v ∈ V, lalu jalankan Bellman-Ford untuk mendapat h(v) = δ(q, v).</li><li>Ubah setiap bobot sisi menjadi w'(u, v) = w(u, v) + h(u) - h(v) ≥ 0 (dijamin tak-negatif oleh ketaksamaan segitiga).</li><li>Jalankan Dijkstra dari setiap simpul u dengan bobot w', lalu kembalikan jarak sejati: δ(u, v) = δ'(u, v) - h(u) + h(v).</li></ul>
<h4>Definisi &amp; notasi</h4><p>Reweighting Johnson adalah transformasi potensial simpul yang menjaga urutan semua lintasan antara u dan v tetap identik sambil membuat seluruh bobot sisi ≥ 0.</p>
<h4>Rumus &amp; prosedur</h4><p>w'(u, v) = w(u, v) + h(u) - h(v) ≥ 0. Kompleksitas total: O(V·E + V(V + E) log V) = O(V^2 log V + VE).</p>
<h4>Contoh &amp; latihan</h4><p>Graf dengan sisi 1→2 (-2), 2→3 (4). Simpul virtual 0 punya sisi nol ke 1, 2, 3. Bellman-Ford menghasilkan h = [1:0, 2:-2, 3:0]. Bobot baru: w'(1, 2) = -2 + 0 - (-2) = 0 ≥ 0; w'(2, 3) = 4 + (-2) - 0 = 2 ≥ 0. Dijkstra dari 1 menghasilkan δ'(1, 3) = 0 + 2 = 2, dikembalikan ke asli: 2 - h(1) + h(3) = 2 - 0 + 0 = 2 (cocok dengan -2 + 4 = 2!). Latihan: Mengapa jumlah telescoping h(u) - h(v) sepanjang jalur tetap bergantung hanya pada ujung awal dan akhir?</p>
<h4>Batas Cakupan</h4><p>Fokus: mekanika reweighting Johnson dan analisis graf jarang; kasus siklus negatif ditolak langsung oleh tahap Bellman-Ford.</p>
<h4>Keterkaitan</h4><p>Menyatukan Bellman-Ford (Bab 8.A) dan Dijkstra (Bab 7.B) dalam satu alur kerja APSP graf jarang. Sumber: Cormen dkk., Intro. Algorithms Ed. 4 (2022) §23.3; Dasgupta dkk., Algorithms (2008) §4.6.</p>
<h4>Kesalahan umum</h4><p>Lupa mengurangkan h(u) dan menambahkan h(v) kembali setelah Dijkstra selesai sehingga jarak akhir masih dalam skala potensial w'.</p>
</details>
<details>
<summary><h3>E. Matriks Pemilihan APSP: V × Dijkstra vs Floyd-Warshall vs Johnson</h3></summary>
<p><strong>Catatan:</strong> Membandingkan efisiensi waktu, ruang, dan dukungan bobot negatif ketiga strategi APSP.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu memilih algoritma APSP paling efisien berdasarkan kepadatan graf (E vs V^2) dan tanda bobot sisi.</p>
<h4>Poin bahasan</h4><ul><li>Jika seluruh bobot ≥ 0 dan graf jarang (E = O(V)): V × Dijkstra butuh O(VE log V), jauh lebih cepat dari O(V^3).</li><li>Jika graf padat (E ≈ V^2) atau V ≤ 500: Floyd-Warshall O(V^3) unggul karena konstanta loop sangat kecil dan ramah cache.</li><li>Jika ada bobot negatif pada graf jarang berorde ribuan simpul: Johnson O(V^2 log V + VE) mengalahkan Floyd-Warshall.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Matriks pemilihan APSP memetakan parameter |V|, |E|, dan keberadaan bobot negatif ke algoritma berkinerja terbaik.</p>
<h4>Rumus &amp; prosedur</h4><p>Ambang batas kasar: untuk V = 1.000, V^3 = 10^9 (lambat ~1-2 detik), sedangkan jika E = 3.000 maka V(V+E) log V ≈ 4×10^7 (cepat).</p>
<h4>Contoh &amp; latihan</h4><p>Pada jaringan jalan 2.000 persimpangan dan 5.000 ruas jalan (tak-negatif), Floyd-Warshall melakukan 8×10^9 operasi (TLE), sedangkan 2.000 × Dijkstra melakukan ~2000 × 7000 × 11 ≈ 1,5×10^8 operasi (aman). Sebaliknya untuk graf lengkap V = 400 dengan bobot negatif, Floyd-Warshall (6,4×10^7 operasi sederhana) lebih ringkas daripada Johnson. Latihan: Algoritma apa yang paling tepat jika V = 300 dan hanya butuh keterjangkauan biner?</p>
<h4>Batas Cakupan</h4><p>Fokus: trade-off praktis antar algoritma APSP; tabel matriks lengkap lintas seluruh masalah graf dirangkum di Bab 18.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 9 dengan sintesis pemilihan APSP sebelum beralih ke implementasi Minimum Spanning Tree di Bab 10. Sumber: Cormen dkk., Intro. Algorithms Ed. 4 (2022) §23; Skiena, Algorithm Design Manual Ed. 3 (2020) §8.3.</p>
<h4>Kesalahan umum</h4><p>Memaksakan Floyd-Warshall untuk V = 2.000 hanya karena kodenya 4 baris tanpa menghitung V^3 = 8×10^9.</p>
</details>
</details>
<details>
<summary><h2>Bab 10: Implementasi Minimum Spanning Tree: Kruskal, Prim, & DSU</h2></summary>
<p><strong>Catatan:</strong> Mengimplementasikan konstruksi pohon rentang minimum secara efisien menggunakan Disjoint Set Union dan Heap.</p>
<details>
<summary><h3>A. Disjoint Set Union (DSU): Path Compression & Union by Rank/Size O(α(V))</h3></summary>
<p><strong>Catatan:</strong> Membangun struktur data Union-Find berkecepatan hampir konstan untuk pengecekan konektivitas dinamis.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu mengimplementasikan DSU dengan Path Compression serta Union by Rank/Size dan memahami kompleksitas α(V).</p>
<h4>Poin bahasan</h4><ul><li>Operasi find(x) memampatkan jalur (path compression) dengan mengarahkan setiap simpul yang dilalui langsung ke akar komponen.</li><li>Operasi union(x, y) menggabungkan pohon ber-rank/ukuran lebih kecil di bawah pohon yang lebih besar.</li><li>Kombinasi keduanya memberi kompleksitas amortisasi O(α(V)) per operasi, di mana fungsi Ackermann terbalik α(V) ≤ 4 secara praktis.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Disjoint Set Union (Union-Find) adalah struktur data himpunan saling lepas yang mendukung operasi penggabungan dan kueri perwakilan komponen.</p>
<h4>Rumus &amp; prosedur</h4><p>m operasi find/union pada n elemen: waktu total O(m · α(n)) dengan α(n) &lt; 5 untuk seluruh n ≤ 10^80.</p>
<h4>Contoh &amp; latihan</h4><p>Misalkan 5 simpul {1..5} awal terpisah: size=[1,1,1,1,1]. union(1,2) → akar 1 (size 2); union(3,4) → akar 3 (size 2); union(4,5) → find(4)=3, gabung 5 ke 3 (size 3); union(2,5) → find(2)=1 (size 2) digabung ke find(5)=3 (size 3) → akar akhir 3 (size 5). Panggilan find(2) berikutnya langsung memampatkan parent[2] = 3. Latihan: Mengapa Path Compression saja tanpa Union by Rank menghasilkan O(log n) amortisasi, bukan O(α(n))?</p>
<h4>Batas Cakupan</h4><p>Fokus: DSU standar untuk Kruskal; varian DSU with Rollback untuk offline dynamic connectivity dibahas di Bab 16.B.</p>
<h4>Keterkaitan</h4><p>Menjadi tulang punggung implementasi Kruskal di 10.B dan dipakai ulang pada DSU Rollback di Bab 16.B. Sumber: Cormen dkk., Intro. Algorithms Ed. 4 (2022) §19.1–§19.3; Laaksonen, Competitive Programmer's Handbook (2018) §15.2.</p>
<h4>Kesalahan umum</h4><p>Menggabungkan dua simpul secara acak tanpa Union by Rank/Size sehingga pohon DSU miring dan berisiko stack overflow pada find rekursif jika tanpa path compression.</p>
</details>
<details>
<summary><h3>B. Implementasi Algoritma Kruskal O(E log E) & Strategi Tepi Berbobot Sama</h3></summary>
<p><strong>Catatan:</strong> Mengurutkan sisi berdasarkan bobot dan memilih sisi tanpa membentuk siklus memakai DSU.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu mengimplementasikan algoritma Kruskal serta menangani kasus tepi berbobot sama untuk mengecek keunikan MST.</p>
<h4>Poin bahasan</h4><ul><li>Urutkan seluruh E sisi secara menaik menurut bobotnya dalam O(E log E).</li><li>Iterasi sisi (u, v): jika find(u) ≠ find(v), tambahkan sisi ke MST dan lakukan union(u, v); berhenti saat V - 1 sisi terpilih.</li><li>Jika total sisi terpilih &lt; V - 1 pada akhir loop, graf asli tidak terhubung (membentuk Minimum Spanning Forest).</li></ul>
<h4>Definisi &amp; notasi</h4><p>Algoritma Kruskal membangun MST secara global dengan memilih sisi teringan yang menghubungkan dua komponen berbeda.</p>
<h4>Rumus &amp; prosedur</h4><p>Kompleksitas: O(E log E + E·α(V)) = O(E log V); memori O(V + E) menggunakan Edge List.</p>
<h4>Contoh &amp; latihan</h4><p>Graf 4 simpul dengan sisi: (1,2,1), (2,3,2), (1,3,2), (3,4,3). Urutan: (1,2,1) diambil → komponen {1,2}; (2,3,2) diambil → {1,2,3}; (1,3,2) ditolak karena find(1)==find(3); (3,4,3) diambil → {1,2,3,4}. Total bobot = 1+2+3 = 6. Karena ada dua sisi berbobot 2 yang menghubungkan komponen yang sama sebelum digabung, MST tidak unik! Latihan: Jika seluruh bobot sisi berbeda, apakah MST selalu unik?</p>
<h4>Batas Cakupan</h4><p>Fokus: implementasi Kruskal dan penanganan graf tak terhubung; bukti Cut/Cycle Property tidak diulang karena telah dibahas di Buku 09.</p>
<h4>Keterkaitan</h4><p>Mengaplikasikan DSU dari 10.A dan terhubung ke Prim di 10.C serta Second-Best MST di 10.D. Sumber: Cormen dkk., Intro. Algorithms Ed. 4 (2022) §21.2; Skiena, Algorithm Design Manual Ed. 3 (2020) §8.1.</p>
<h4>Kesalahan umum</h4><p>Memproses sisi berbobot sama satu per satu saat mengecek keunikan MST, padahal pengecekan keunikan harus memproses satu kelompok bobot sama secara serentak.</p>
</details>
<details>
<summary><h3>C. Implementasi Algoritma Prim: Binary Heap O(E log V) vs Dense O(V^2)</h3></summary>
<p><strong>Catatan:</strong> Menumbuhkan satu pohon MST dari satu simpul awal dengan membandingkan versi heap untuk graf jarang dan array untuk graf padat.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu mengimplementasikan algoritma Prim dan menentukan kapan Prim O(V^2) mengungguli Kruskal.</p>
<h4>Poin bahasan</h4><ul><li>Prim menumbuhkan pohon dari simpul awal r dengan selalu memilih sisi termurah yang menyeberangi potongan (S, V \ S).</li><li>Berbeda dengan Dijkstra yang menyimpan jarak kumulatif dist[s] + w, Prim menyimpan bobot sisi tunggal min_edge[v] ke S.</li><li>Untuk graf jarang pakai Binary Heap O((V+E) log V); untuk graf padat (E ≈ V^2), Prim tanpa heap O(V^2) mengalahkan Kruskal O(E log E).</li></ul>
<h4>Definisi &amp; notasi</h4><p>Algoritma Prim adalah algoritma rakus berbasis perluasan pohon tunggal yang menjaga himpunan simpul terhubung S.</p>
<h4>Rumus &amp; prosedur</h4><p>Prim Binary Heap: O((V + E) log V). Prim Dense Array: O(V^2) waktu dengan O(V) ruang tambahan (atau O(V^2) matriks).</p>
<h4>Contoh &amp; latihan</h4><p>Untuk graf lengkap Euclidean 3.000 titik di bidang 2D, terdapat E ≈ 4,5×10^6 sisi. Kruskal butuh mengurutkan 4,5 juta sisi (~O(E log E) dan memori Edge List besar), sedangkan Prim O(V^2) cukup menghitung jarak titik saat iterasi dalam ~9×10^6 operasi dengan memori O(V)! Latihan: Apa perbedaan tunggal pada baris relaksasi antara Prim dan Dijkstra?</p>
<h4>Batas Cakupan</h4><p>Fokus: implementasi Prim versi heap dan dense; perbandingan konseptual rakus tidak diulang dari Buku 09.</p>
<h4>Keterkaitan</h4><p>Melengkapi Kruskal (10.B) dan memiliki pola struktur data yang mirip dengan Dijkstra (Bab 7.B–7.C). Sumber: Cormen dkk., Intro. Algorithms Ed. 4 (2022) §21.2; Dasgupta dkk., Algorithms (2008) §5.1.</p>
<h4>Kesalahan umum</h4><p>Menjumlahkan min_edge[u] + w(u, v) seperti Dijkstra alih-alih cukup membandingkan w(u, v) &lt; min_edge[v].</p>
</details>
<details>
<summary><h3>D. Variasi MST: Second-Best MST, Bottleneck Spanning Tree, & Maximum Spanning Tree</h3></summary>
<p><strong>Catatan:</strong> Memecahkan variasi MST menggunakan pertukaran sisi siklus dan Binary Lifting pada pohon MST.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu mencari Second-Best MST dalam O(E log V) serta mengidentifikasi hubungan MST dengan Bottleneck Spanning Tree.</p>
<h4>Poin bahasan</h4><ul><li>Maximum Spanning Tree cukup membalik tanda bobot (-w) atau mengurutkan sisi secara menurun pada Kruskal.</li><li>Setiap MST otomatis merupakan Minimum Bottleneck Spanning Tree (pohon rentang dengan bobot sisi maksimum terkecil).</li><li>Second-Best MST diperoleh dengan mengganti sisi terberat (atau terbesar &lt; w(e)) pada jalur u–v di MST untuk setiap sisi non-MST e = (u, v).</li></ul>
<h4>Definisi &amp; notasi</h4><p>Second-Best MST adalah pohon rentang berbobot total ≥ MST utama yang diperoleh lewat pertukaran tepat satu pasang sisi (e_masuk, e_keluar).</p>
<h4>Rumus &amp; prosedur</h4><p>Δ(e) = w(e) - max_{f ∈ path_MST(u, v)} w(f); jika ingin strictly second-best dan w(e) == max_f, pakai sisi terberat kedua (&lt; w(e)) di jalur.</p>
<h4>Contoh &amp; latihan</h4><p>MST memiliki sisi (1,2,1), (2,3,2), (3,4,3) dengan total = 6. Sisi non-MST e = (1,3,4): jalur 1–3 di MST melewati sisi berbobot [1, 2], maksimumnya 2. Mengganti sisi berbobot 2 dengan (1,3,4) memberi total 6 + 4 - 2 = 8. Untuk sisi (2,4,5): jalur 2–4 punya maksimum 3, sehingga total = 6 + 5 - 3 = 8. Jadi Second-Best MST = 8. Latihan: Apakah setiap Bottleneck Spanning Tree merupakan MST?</p>
<h4>Batas Cakupan</h4><p>Fokus: variasi langsung MST berbasis Kruskal/LCA; algoritma Binary Lifting untuk query max jalur dirinci di Bab 14.C.</p>
<h4>Keterkaitan</h4><p>Memperluas 10.B dengan teknik pertukaran sisi dan menjadi motivasi untuk LCA Binary Lifting di Bab 14.C. Sumber: Cormen dkk., Intro. Algorithms Ed. 4 (2022) §21; Laaksonen, Competitive Programmer's Handbook (2018) §15.</p>
<h4>Kesalahan umum</h4><p>Mengira Second-Best MST selalu berbeda di lebih dari satu sisi, padahal secara matematis selalu ada Second-Best MST yang hanya berjarak 1 pertukaran sisi dari MST.</p>
</details>
<details>
<summary><h3>E. Keterkaitan Cut/Cycle Property (Buku 09) dengan Pembaruan Dinamis MST</h3></summary>
<p><strong>Catatan:</strong> Menerapkan sifat potongan dan siklus untuk memperbarui MST secara inkremental saat ada sisi baru atau penurunan bobot.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu memperbarui MST saat sebuah sisi ditambahkan atau dikurangi bobotnya tanpa menghitung ulang dari nol.</p>
<h4>Poin bahasan</h4><ul><li>Ketika sisi baru e = (u, v) berbobot w ditambahkan, ia membentuk tepat satu siklus unik bersama jalur u–v di MST.</li><li>Berdasarkan Cycle Property (Buku 09), cukup hapus sisi terberat pada siklus tersebut (jika &gt; w) dalam O(V) atau O(log V) via LCA.</li><li>Sebaliknya, jika sebuah sisi di dalam MST dihapus atau bobotnya naik, MST terpecah menjadi dua komponen dan butuh sisi pengganti termurah yang menyeberangi cut.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Pembaruan inkremental MST mempertahankan optimalitas pohon rentang setelah modifikasi lokal pada graf tanpa menjalankan Kruskal penuh.</p>
<h4>Rumus &amp; prosedur</h4><p>Penambahan 1 sisi: O(V) dengan DFS jalur u–v (atau O(log V) dengan Link-Cut Tree). Penghapusan 1 sisi MST: O(E) pemindaian cut atau O(log^2 V) offline.</p>
<h4>Contoh &amp; latihan</h4><p>MST saat ini memuat jalur 1–2(5)–3(7)–4(4). Sisi baru (1, 4) berbobot 6 masuk. Siklus {1–2–3–4–1} memiliki sisi terberat (2,3) berbobot 7 &gt; 6. Hapus (2,3) dan masukkan (1,4): total bobot turun 7 - 6 = 1! Latihan: Apa yang terjadi jika sisi baru (1,4) berbobot 8?</p>
<h4>Batas Cakupan</h4><p>Fokus: konsep pembaruan inkremental 1-sisi; struktur data Link-Cut Tree dinamis penuh berada di luar cakupan buku.</p>
<h4>Keterkaitan</h4><p>Menjembatani teori Cut/Cycle Property dari Buku 09 dengan praktik implementasi DSU dan offline dynamic connectivity di Bab 16.B. Sumber: Cormen dkk., Intro. Algorithms Ed. 4 (2022) §21.1; Kleinberg & Tardos, Algorithm Design (2006) §4.5.</p>
<h4>Kesalahan umum</h4><p>Membangun ulang Kruskal O(E log E) di setiap kueri penambahan sisi ketika hanya satu sisi yang berubah.</p>
</details>
</details>
<details>
<summary><h2>Bab 11: Lintasan & Sirkuit Eulerian</h2></summary>
<p><strong>Catatan:</strong> Membahas karakterisasi derajat simpul, algoritma Hierholzer O(V+E), serta aplikasinya pada perakitan string dan rute.</p>
<details>
<summary><h3>A. Syarat Perlu dan Cukup Sirkuit/Lintasan Euler pada Graf Tak-Berarah & Berarah</h3></summary>
<p><strong>Catatan:</strong> Memverifikasi syarat derajat simpul dan konektivitas komponen bersisi untuk menjamin keberadaan tur Eulerian.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu memeriksa dalam O(V + E) apakah suatu graf memiliki sirkuit atau lintasan Euler serta menentukan titik awal-akhirnya.</p>
<h4>Poin bahasan</h4><ul><li>Graf tak-berarah memiliki Sirkuit Euler jika dan hanya jika seluruh simpul berderajat genap dan semua simpul berderajat &gt; 0 berada dalam satu komponen terhubung.</li><li>Graf tak-berarah memiliki Lintasan Euler (bukan sirkuit) jika dan hanya jika tepat ada 2 simpul berderajat ganjil (sebagai awal dan akhir).</li><li>Graf berarah memiliki Sirkuit Euler jika in(v) = out(v) untuk semua v dan komponen bersisi terhubung lemah (otomatis kuat).</li></ul>
<h4>Definisi &amp; notasi</h4><p>Lintasan Eulerian melewati setiap sisi tepat satu kali; Sirkuit Eulerian adalah lintasan Eulerian yang kembali ke simpul awal.</p>
<h4>Rumus &amp; prosedur</h4><p>Lintasan Euler berarah: tepat 1 simpul dengan out - in = 1 (awal), tepat 1 simpul dengan in - out = 1 (akhir), dan lainnya in = out.</p>
<h4>Contoh &amp; latihan</h4><p>Graf Jembatan Königsberg memiliki 4 simpul dengan derajat [3, 3, 3, 5] (semuanya ganjil → 4 simpul ganjil &gt; 2), sehingga mustahil memiliki lintasan maupun sirkuit Euler! Sebaliknya pada graf 4 simpul dengan sisi 1-2, 2-3, 3-4, 4-1, 1-3: derajatnya [3, 2, 3, 2] → tepat 2 simpul ganjil (1 dan 3), sehingga ada Lintasan Euler dari 1 ke 3. Latihan: Apakah simpul terisolasi berderajat 0 membatalkan Sirkuit Euler?</p>
<h4>Batas Cakupan</h4><p>Fokus: kriteria derajat dan konektivitas komponen bersisi; konstruksi lintasannya dibahas di 11.B.</p>
<h4>Keterkaitan</h4><p>Menggunakan Handshaking Lemma dari Bab 1.A dan konektivitas DFS dari Bab 3 sebagai syarat awal bagi Hierholzer di 11.B. Sumber: Laaksonen, Competitive Programmer's Handbook (2018) §19.1; Skiena, Algorithm Design Manual Ed. 3 (2020) §7.</p>
<h4>Kesalahan umum</h4><p>Menolak graf hanya karena memiliki simpul berderajat 0 (terisolasi), padahal Euler hanya mewajibkan simpul yang memiliki sisi (&gt; 0) terhubung satu sama lain.</p>
</details>
<details>
<summary><h3>B. Algoritma Hierholzer O(V + E): Konstruksi Sirkuit Euler dengan Stack</h3></summary>
<p><strong>Catatan:</strong> Mengkonstruksi tur Euler secara linier dengan menelusuri sisi belum terpakai dan membalik urutan backtrack.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu mengimplementasikan algoritma Hierholzer secara iteratif (stack) dalam O(V + E) termasuk penghapusan sisi cepat.</p>
<h4>Poin bahasan</h4><ul><li>Mulai dari simpul awal, telusuri sisi keluar yang belum dipakai hingga buntu (karena in = out atau genap, kebuntuan hanya terjadi di awal/akhir).</li><li>Saat simpul u tidak punya sisi tersisa, pop u dari stack dan masukkan ke daftar hasil (post-order).</li><li>Balik daftar hasil di akhir; untuk graf tak-berarah gunakan penanda id sisi used_edge[id] dan pointer indeks adj agar total waktu O(V + E).</li></ul>
<h4>Definisi &amp; notasi</h4><p>Algoritma Hierholzer adalah prosedur O(V + E) yang menggabungkan sub-sirkuit secara otomatis lewat penumpukan stack.</p>
<h4>Rumus &amp; prosedur</h4><p>Kompleksitas: O(V + E) dengan pointer maju ptr[u] pada daftar ketetanggaan (tanpa menghapus elemen di tengah list).</p>
<h4>Contoh &amp; latihan</h4><p>Graf berarah: 1→2, 2→3, 3→1, 2→4, 4→2. Stack mulai [1]: maju 1→2→3→1 (buntu di 1) → pop 1 ke hasil [1]. Kembali ke 3 (buntu) → pop 3 → hasil [1, 3]. Kembali ke 2, masih ada 2→4→2! Maju ke 4→2 (buntu di 2) → pop 2, 4, 2 → hasil [1, 3, 2, 4, 2]. Terakhir balik hasil → [2, 4, 2, 3, 1] (atau mulai pop dari stack: 1→2→4→2→3→1). Semua 5 sisi terpakai tepat sekali! Latihan: Mengapa kita tidak boleh mengambil jembatan sebelum jalan lain habis (ide algoritma Fleury)?</p>
<h4>Batas Cakupan</h4><p>Fokus: implementasi Hierholzer berbasis stack dan edge ID; algoritma Fleury O(E^2) hanya disebut sebagai kontras historis.</p>
<h4>Keterkaitan</h4><p>Mewujudkan kriteria 11.A menjadi konstruksi nyata dan langsung dipakai pada Graf De Bruijn di 11.C. Sumber: Laaksonen, Competitive Programmer's Handbook (2018) §19.1; Skiena, Algorithm Design Manual Ed. 3 (2020) §7.</p>
<h4>Kesalahan umum</h4><p>Memakai DFS standar yang hanya menandai simpul visited[v] alih-alih sisi used_edge[e] sehingga simpul yang dilewati berkali-kali terblokir.</p>
</details>
<details>
<summary><h3>C. Aplikasi Graf De Bruijn untuk Perakitan Sekuens & String Terpendek</h3></summary>
<p><strong>Catatan:</strong> Memodelkan k-mer atau kombinasi digit sebagai sisi pada graf berarah untuk menghasilkan De Bruijn sequence.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu membentuk graf De Bruijn berorde k-1 dan mengekstrak string terpendek yang memuat seluruh k-mer.</p>
<h4>Poin bahasan</h4><ul><li>Graf De Bruijn B(A, k) merepresentasikan setiap string panjang k - 1 atas alfabet A sebagai simpul (total |A|^{k-1} simpul).</li><li>Setiap string panjang k (k-mer) menjadi sisi berarah dari prefiks panjang k-1 ke sufiks panjang k-1.</li><li>Karena setiap simpul memiliki in-degree = out-degree = |A|, graf pasti memiliki Sirkuit Euler sepanjang |A|^k sisi.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Sekuens De Bruijn B(A, k) adalah string siklik terpendek berpanjang |A|^k yang mengandung seluruh kemungkinan substring panjang k atas alfabet A tepat satu kali.</p>
<h4>Rumus &amp; prosedur</h4><p>Jumlah simpul = |A|^{k-1}, jumlah sisi = |A|^k, panjang string linier (non-siklik) = |A|^k + (k - 1).</p>
<h4>Contoh &amp; latihan</h4><p>Untuk alfabet biner A = {0, 1} dan k = 3: simpul adalah string panjang 2 ({00, 01, 10, 11}). Sisi dari 00 adalah 00→00 (label 0, membentuk 000) dan 00→01 (label 1, membentuk 001). Setiap dari 4 simpul ber-derajat masuk 2 dan keluar 2. Hierholzer menghasilkan sekuens siklik panjang 2^3 = 8: 00010111 (atau string linier panjang 10: 0001011100 yang memuat ke-8 tripel biner!). Latihan: Berapa panjang string linier terpendek untuk seluruh PIN 4-digit (A={0..9}, k=4)?</p>
<h4>Batas Cakupan</h4><p>Fokus: pemodelan perakitan sekuens bebas-kesalahan sebagai Eulerian circuit; assembly genom dengan noise/error nyata di luar cakupan.</p>
<h4>Keterkaitan</h4><p>Penerapan langsung Hierholzer (11.B) dalam domain bioinformatika dan kombinatorika string. Sumber: Laaksonen, Competitive Programmer's Handbook (2018) §19.2; Compeau & Pevzner, Bioinformatics Algorithms (2015) §3.</p>
<h4>Kesalahan umum</h4><p>Menjadikan k-mer sebagai simpul alih-alih sisi—hal tersebut mengubah masalah menjadi Hamiltonian Cycle yang NP-Complete alih-alih Eulerian O(V+E).</p>
</details>
<details>
<summary><h3>D. Pengantar Chinese Postman Problem (Route Inspection) pada Graf Tak-Berarah</h3></summary>
<p><strong>Catatan:</strong> Menentukan tur terpendek yang melewati setiap sisi minimal sekali dengan menggandakan lintasan antar simpul ganjil.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu menjelaskan reduksi Chinese Postman pada graf tak-berarah ke pencocokan minimum antar simpul berderajat ganjil.</p>
<h4>Poin bahasan</h4><ul><li>Jika seluruh simpul berderajat genap, jawaban langsung sama dengan jumlah total bobot seluruh sisi graf.</li><li>Jika ada 2k simpul berderajat ganjil (selalu genap sesuai Handshaking Lemma), kita harus menduplikasi jalur antar pasangan simpul ganjil.</li><li>Hitung APSP antar ke-2k simpul ganjil, lalu cari Minimum Weight Perfect Matching pada 2k simpul tersebut untuk meminimalkan tambahan bobot.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Chinese Postman Problem (CPP) mencari tur tertutup berbobot total minimum yang mengunjungi setiap sisi graf minimal satu kali.</p>
<h4>Rumus &amp; prosedur</h4><p>Total biaya CPP = ∑_{e ∈ E} w(e) + biaya Minimum Weight Perfect Matching antar simpul berderajat ganjil.</p>
<h4>Contoh &amp; latihan</h4><p>Graf 4 simpul membentuk bujur sangkar 1-2(3), 2-3(4), 3-4(3), 4-1(4) ditambah diagonal 1-3(5). Total bobot sisi = 19. Derajat: [1:3, 2:2, 3:3, 4:2] → tepat 2 simpul ganjil (1 dan 3). Jarak terpendek 1 ke 3 adalah 5 (lewat diagonal 1-3, lebih murah daripada 3+4=7). Dengan menduplikasi sisi 1-3, biaya CPP minimum = 19 + 5 = 24. Latihan: Untuk 4 simpul ganjil, berapa banyak cara memasangkan mereka secara sempurna?</p>
<h4>Batas Cakupan</h4><p>Fokus: konsep CPP pada graf tak-berarah dengan jumlah simpul ganjil kecil (DP bitmask); algoritma Blossom Edmonds umum di luar cakupan.</p>
<h4>Keterkaitan</h4><p>Menggabungkan Handshaking Lemma (Bab 1.A), APSP (Bab 9), dan teori Eulerian (11.A–11.B). Sumber: Skiena, Algorithm Design Manual Ed. 3 (2020) §7; Edmonds & Johnson, Math. Programming (1973).</p>
<h4>Kesalahan umum</h4><p>Mengira duplikasi hanya boleh memakai sisi langsung antar dua simpul ganjil, padahal dua simpul ganjil bisa dipasangkan lewat lintasan terpendek multi-sisi.</p>
</details>
<details>
<summary><h3>E. Kontras Eulerian Path (O(V+E)) vs Hamiltonian Cycle (NP-Complete di Buku 10)</h3></summary>
<p><strong>Catatan:</strong> Membandingkan sifat lokal derajat pada masalah Eulerian dengan kendala global pada masalah Hamiltonian.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu membedakan pemodelan Eulerian vs Hamiltonian agar tidak keliru mereduksi persoalan ke kelas kompleksitas yang salah.</p>
<h4>Poin bahasan</h4><ul><li>Eulerian mengunjungi setiap sisi tepat sekali dan memiliki karakterisasi lokal (derajat in/out) sehingga terpecahkan dalam O(V + E).</li><li>Hamiltonian mengunjungi setiap simpul tepat sekali, tidak punya karakterisasi derajat lokal, dan termasuk NP-Complete (Buku 10).</li><li>Banyak teka-teki (seperti menyusun domino atau kata berantai) tampak seperti Hamiltonian jika huruf jadi simpul, tetapi menjadi Eulerian jika huruf jadi simpul dan kata jadi sisi!</li></ul>
<h4>Definisi &amp; notasi</h4><p>Dikotomi Eulerian–Hamiltonian menunjukkan pergeseran dramatis kompleksitas komputasi hanya dari perubahan pemetaan objek ke simpul vs sisi.</p>
<h4>Rumus &amp; prosedur</h4><p>Eulerian: O(V + E) polinomial; Hamiltonian umum: O(n^2 · 2^n) via DP Bitmask (Held-Karp) atau Backtracking (Buku 10).</p>
<h4>Contoh &amp; latihan</h4><p>Diberikan 1.000 potongan domino [a|b] untuk disusun berantai. Jika tiap domino dijadikan simpul dan kecocokan ujung dijadikan sisi, mencari rantai terpanjang menjadi Hamiltonian Path pada 1.000 simpul (mustahil diselesaikan eksak dalam 1 detik). Sebaliknya, jika angka ujung {0..6} dijadikan simpul dan tiap domino [a|b] dijadikan sisi, soal langsung menjadi Eulerian Path pada 7 simpul dan 1.000 sisi yang selesai dalam &lt; 1 ms! Latihan: Bagaimana memodelkan masalah penyusunan kata-kata berdasarkan huruf awal dan akhir menjadi graf Eulerian?</p>
<h4>Batas Cakupan</h4><p>Fokus: perbandingan konseptual dan pemodelan graf; algoritma eksponensial Hamiltonian/TSP dibahas di Buku 10.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 11 sekaligus menghubungkan kembali batas tractable vs NP-Complete dengan Buku 10 dan Bab 16.E. Sumber: Skiena, Algorithm Design Manual Ed. 3 (2020) §7; Cormen dkk., Intro. Algorithms Ed. 4 (2022) §34.</p>
<h4>Kesalahan umum</h4><p>Memodelkan item yang harus dipakai tepat sekali sebagai simpul padahal item tersebut memiliki dua ujung relasi yang cocok dijadikan sisi.</p>
</details>
</details>
<details>
<summary><h2>Bab 12: Aliran Maksimum (Maximum Flow) pada Jaringan</h2></summary>
<p><strong>Catatan:</strong> Membahas model jaringan aliran, graf residual, Ford-Fulkerson, Edmonds-Karp, Max-Flow Min-Cut, dan algoritma Dinic.</p>
<details>
<summary><h3>A. Model Flow Network, Kapasitas, Konservasi Aliran, & Graf Residual</h3></summary>
<p><strong>Catatan:</strong> Memformalkan jaringan kapasitas berarah, kendala aliran, serta sisi balik (reverse edge) pada graf residual.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu memverifikasi kelayakan fungsi aliran dan menyusun graf residual G_f lengkap dengan sisi balik.</p>
<h4>Poin bahasan</h4><ul><li>Jaringan aliran (G, s, t, c) memiliki sumber s, muara t, dan kapasitas sisi c(u, v) ≥ 0.</li><li>Aliran f layak harus memenuhi batas kapasitas 0 ≤ f(u, v) ≤ c(u, v) dan konservasi aliran: ∑ f_masuk(u) = ∑ f_keluar(u) untuk u ≠ s, t.</li><li>Graf residual G_f memuat sisi maju berkapasitas sisa c(u, v) - f(u, v) dan sisi balik (v, u) berkapasitas f(u, v) untuk membatalkan aliran keliru.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Graf residual G_f merepresentasikan sisa ruang dorong maju dan besarnya aliran yang dapat ditarik mundur (undo) di setiap sisi.</p>
<h4>Rumus &amp; prosedur</h4><p>c_f(u, v) = c(u, v) - f(u, v) untuk sisi maju; c_f(v, u) = f(u, v) untuk sisi balik. Nilai aliran |f| = ∑_v f(s, v) - ∑_v f(v, s).</p>
<h4>Contoh &amp; latihan</h4><p>Jika pipa u→v berkapasitas 10 telah dialiri 6 satuan, maka di graf residual G_f muncul sisi maju u→v berkapasitas sisa 10 - 6 = 4, dan sisi balik v→u berkapasitas 6. Jika jalur penambah berikutnya melewati v→u sebesar 2 satuan, aliran neto pada u→v berkurang menjadi 6 - 2 = 4 (tetap layak!). Latihan: Mengapa tanpa sisi balik kita tidak bisa menemukan aliran maksimum pada graf berlian 4 simpul?</p>
<h4>Batas Cakupan</h4><p>Fokus: definisi flow network dan graf residual; algoritma pencari augmenting path dibahas di 12.B–12.E.</p>
<h4>Keterkaitan</h4><p>Membuka tema aliran jaringan yang akan menjadi mesin utama di Bab 12 dan Bab 13. Sumber: Cormen dkk., Intro. Algorithms Ed. 4 (2022) §24.1; Kleinberg & Tardos, Algorithm Design (2006) §7.1.</p>
<h4>Kesalahan umum</h4><p>Lupa menambahkan sisi balik berkapasitas awal 0 saat membangun daftar ketetanggaan sehingga tidak ada cara membatalkan aliran yang salah arah.</p>
</details>
<details>
<summary><h3>B. Metode Ford-Fulkerson & Jebakan Augmenting Path pada Kapasitas Irasional/Besar</h3></summary>
<p><strong>Catatan:</strong> Menjelaskan metode umum pencarian augmenting path dan analisis mengapa pemilihan jalur DFS naif bisa lambat.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu menelusuri iterasi Ford-Fulkerson dan menjelaskan mengapa kompleksitasnya bergantung pada nilai aliran maksimum |f*|.</p>
<h4>Poin bahasan</h4><ul><li>Ford-Fulkerson mencari lintasan s→t di G_f (augmenting path) dengan kapasitas bottleneck b &gt; 0, lalu mendorong b satuan aliran.</li><li>Untuk kapasitas bilangan bulat, setiap iterasi menambah aliran minimal 1 sehingga total iterasi ≤ |f*| dan waktu O(E · |f*|).</li><li>Jika ada dua jalan kapasitas besar (10^9) dihubungkan jembatan tengah kapasitas 1, DFS naif bisa bolak-balik membatalkan jembatan 2×10^9 kali!</li></ul>
<h4>Definisi &amp; notasi</h4><p>Augmenting path adalah lintasan sederhana dari sumber s ke muara t pada graf residual G_f yang seluruh sisinya memiliki kapasitas residual positif.</p>
<h4>Rumus &amp; prosedur</h4><p>Kompleksitas Ford-Fulkerson dengan kapasitas bulat: O(E · |f*|); pada kapasitas irasional, algoritma bisa tidak berhenti (konvergen ke batas sub-optimal).</p>
<h4>Contoh &amp; latihan</h4><p>Graf berlian s→A (1000), s→B (1000), A→B (1), A→t (1000), B→t (1000). Jika DFS terus memilih zig-zag s→A→B→t (+1), lalu s→B→A→t (+1 lewat sisi balik B→A), dibutuhkan 2.000 iterasi untuk mencapai aliran 2.000! Jika kapasitas dinaikkan menjadi 10^9, Ford-Fulkerson DFS akan TLE. Latihan: Bagaimana teknik Capacity Scaling memperbaiki jumlah iterasi menjadi O(E log U)?</p>
<h4>Batas Cakupan</h4><p>Fokus: mekanika augmenting path dan batas kasus buruk O(E|f*|); perbaikan via BFS dibahas di 12.C.</p>
<h4>Keterkaitan</h4><p>Menjelaskan motivasi lahirnya Edmonds-Karp (12.C) dan Dinic (12.E). Sumber: Cormen dkk., Intro. Algorithms Ed. 4 (2022) §24.2; Kleinberg & Tardos, Algorithm Design (2006) §7.1 & §7.3.</p>
<h4>Kesalahan umum</h4><p>Memakai Ford-Fulkerson DFS polos pada graf berkapasitas besar (10^9) dan mengira waktunya polinomial terhadap V dan E.</p>
</details>
<details>
<summary><h3>C. Algoritma Edmonds-Karp O(VE^2) dengan Pencarian BFS Lintasan Terpendek</h3></summary>
<p><strong>Catatan:</strong> Memperbaiki Ford-Fulkerson dengan memilih augmenting path terpendek (jumlah sisi paling sedikit) via BFS.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu mengimplementasikan Edmonds-Karp dan membuktikan secara ringkas mengapa ia berhenti dalam waktu polinomial O(VE^2).</p>
<h4>Poin bahasan</h4><ul><li>Edmonds-Karp membatasi setiap augmenting path sebagai lintasan dengan jumlah sisi minimum di G_f menggunakan BFS.</li><li>Jarak BFS δ_f(s, v) untuk setiap simpul v tidak pernah menurun (monotonik tak-turun) antar iterasi augmentasi.</li><li>Setiap sisi dapat menjadi bottleneck maksimal V/2 kali sehingga total augmentasi ≤ O(VE) dan total waktu O(V·E^2).</li></ul>
<h4>Definisi &amp; notasi</h4><p>Algoritma Edmonds-Karp adalah spesialisasi Ford-Fulkerson yang selalu memilih augmenting path terpendek (dalam jumlah hop) memakai BFS.</p>
<h4>Rumus &amp; prosedur</h4><p>Kompleksitas: O(V · E^2) independen terhadap besarnya kapasitas sisi (strongly polynomial).</p>
<h4>Contoh &amp; latihan</h4><p>Pada graf berlian kapasitas 10^9 di 12.B, BFS pertama menemukan jalur 2-hop s→A→t (aliran +10^9), BFS kedua menemukan jalur 2-hop s→B→t (aliran +10^9). Total hanya 2 kali BFS untuk aliran 2×10^9, bebas dari jebakan jembatan tengah berkapasitas 1! Latihan: Mengapa penambahan sisi balik pada G_f tidak pernah mengurangi jarak BFS δ_f(s, v)?</p>
<h4>Batas Cakupan</h4><p>Fokus: implementasi Edmonds-Karp dan sifat monotonisitas jarak; percepatan blocking flow dibahas di 12.E.</p>
<h4>Keterkaitan</h4><p>Menggabungkan BFS (Bab 2) dengan Ford-Fulkerson (12.B) sebelum ditingkatkan ke Dinic di 12.E. Sumber: Cormen dkk., Intro. Algorithms Ed. 4 (2022) §24.2; Laaksonen, Competitive Programmer's Handbook (2018) §20.1.</p>
<h4>Kesalahan umum</h4><p>Memakai bobot kapasitas sebagai jarak pada Dijkstra alih-alih jumlah sisi (BFS), padahal Dijkstra memaksimalkan bottleneck tidak menjamin batas O(VE) augmentasi.</p>
</details>
<details>
<summary><h3>D. Teorema Max-Flow Min-Cut & Ekstraksi Potongan Minimum dari Graf Residual</h3></summary>
<p><strong>Catatan:</strong> Membuktikan ekuivalensi nilai aliran maksimum dan kapasitas potongan s-t minimum serta cara mengekstrak sisi potongan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu menggunakan Teorema Max-Flow Min-Cut untuk menentukan kapasitas dan daftar sisi pembentuk min-cut.</p>
<h4>Poin bahasan</h4><ul><li>Setiap s-t cut (A, B) mempartisi V dengan s ∈ A dan t ∈ B; kapasitas cut c(A, B) adalah jumlah kapasitas sisi dari A ke B.</li><li>Teorema Max-Flow Min-Cut: nilai |f*| maksimum selalu tepat sama dengan kapasitas c(A*, B*) minimum.</li><li>Setelah max-flow konvergen, jalankan BFS/DFS dari s pada G_f: semua simpul terjangkau membentuk A*, dan sisi asli dari A* ke V \ A* adalah min-cut.</li></ul>
<h4>Definisi &amp; notasi</h4><p>s-t Cut (A, B) adalah partisi himpunan simpul V menjadi A dan B dengan s ∈ A dan t ∈ B; sisi jenuh dari A ke B membentuk bottleneck jaringan.</p>
<h4>Rumus &amp; prosedur</h4><p>|f*| = min_{(A, B)} c(A, B) = ∑_{u ∈ A*, v ∈ B*, (u, v) ∈ E} c(u, v).</p>
<h4>Contoh &amp; latihan</h4><p>Graf 4 simpul dengan kapasitas s→A(3), s→B(2), A→B(1), A→t(2), B→t(4) mencapai aliran maksimum 5 (lewat s→A→t: 2, s→A→B→t: 1, s→B→t: 2). Pada G_f akhir, sisi s→A (sisa 0) dan s→B (sisa 0) sama-sama jenuh. Akibatnya BFS dari s hanya menjangkau A* = {s}, sedangkan B* = {A, B, t}; sisi min-cut adalah {s→A, s→B} dengan total kapasitas 3 + 2 = 5 (sama dengan max-flow!). Latihan: Apakah min-cut suatu jaringan selalu unik?</p>
<h4>Batas Cakupan</h4><p>Fokus: Max-Flow Min-Cut dan ekstraksi sisi cut; penerapannya pada pemilihan proyek atau segmentasi citra disebut ringkas.</p>
<h4>Keterkaitan</h4><p>Menyambung hasil konvergensi 12.C menuju aplikasi pemisahan himpunan dan pencocokan di Bab 13. Sumber: Cormen dkk., Intro. Algorithms Ed. 4 (2022) §24.2; Kleinberg & Tardos, Algorithm Design (2006) §7.2.</p>
<h4>Kesalahan umum</h4><p>Memasukkan sisi yang mengarah dari B* kembali ke A* ke dalam penjumlahan kapasitas potongan, padahal definisi kapasitas cut hanya menghitung sisi dari A* ke B*.</p>
</details>
<details>
<summary><h3>E. Algoritma Dinic O(V^2 E): Level Graph, Blocking Flow, & Pointer Kemajuan</h3></summary>
<p><strong>Catatan:</strong> Mempercepat pencarian aliran maksimum dengan membangun Level Graph via BFS dan mendorong Blocking Flow via DFS.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu mengimplementasikan algoritma Dinic beserta optimasi current-arc pointer ptr[u] dan memahami batas O(E√V) pada graf unit.</p>
<h4>Poin bahasan</h4><ul><li>Setiap fase Dinic membangun Level Graph menggunakan BFS (simpul hanya boleh maju dari level[u] ke level[u] + 1).</li><li>DFS kemudian mencari banyak lintasan sekaligus hingga mencapai Blocking Flow (tidak ada lagi lintasan s→t di Level Graph saat ini).</li><li>Optimasi ptr[u] memastikan sisi buntu tidak diperiksa ulang dalam fase sama sehingga satu fase DFS butuh O(VE) dan total O(V^2 E).</li></ul>
<h4>Definisi &amp; notasi</h4><p>Blocking Flow adalah aliran pada Level Graph sedemikian rupa sehingga setiap lintasan s→t di Level Graph tersebut memuat minimal satu sisi jenuh.</p>
<h4>Rumus &amp; prosedur</h4><p>Kompleksitas umum Dinic: O(V^2 E). Pada jaringan berkapasitas satuan (unit capacity): O(E · min(V^{2/3}, E^{1/2})); pada graf bipartit: O(E √V).</p>
<h4>Contoh &amp; latihan</h4><p>Pada jaringan bipartit 1.000 simpul dan 10.000 sisi berkapasitas 1, Edmonds-Karp O(VE^2) bisa menyentuh 10^11 operasi (TLE), sedangkan Dinic menyelesaikan seluruh jaringan dalam maksimal ~√1000 ≈ 32 fase level graph (&lt; 10 ms!). Tanpa pointer kemajuan ptr[u], DFS bisa mengulang sisi buntu berkali-kali dalam satu fase dan melambat drastis. Latihan: Kapan level[t] berhenti terjangkau saat fase BFS berlangsung?</p>
<h4>Batas Cakupan</h4><p>Fokus: algoritma Dinic (Level Graph + Blocking Flow + current-arc optimization); Push-Relabel hanya disebut sebagai alternatif paralel.</p>
<h4>Keterkaitan</h4><p>Merupakan puncak efisiensi Bab 12 dan menjadi mesin utama Bipartite Matching serta Hopcroft-Karp di Bab 13. Sumber: Laaksonen, Competitive Programmer's Handbook (2018) §20.1; Dinic (1970) & Even (2011) Graph Algorithms §5.</p>
<h4>Kesalahan umum</h4><p>Lupa mereset array ptr[u] = 0 sebelum setiap fase DFS baru sehingga simpul langsung melewati sisi yang baru terbuka di level graph berikutnya.</p>
</details>
</details>
<details>
<summary><h2>Bab 13: Pencocokan Bipartit (Bipartite Matching) & Aliran Berbiaya</h2></summary>
<p><strong>Catatan:</strong> Menerapkan model jaringan aliran pada pencocokan bipartit, teorema König–Hall, path cover DAG, dan pengantar Min-Cost Max-Flow.</p>
<details>
<summary><h3>A. Reduksi Maximum Bipartite Matching ke Max-Flow (Sumber s & Muara t)</h3></summary>
<p><strong>Catatan:</strong> Mengubah graf bipartit (L, R, E) menjadi jaringan aliran berkapasitas satuan untuk mencari pasangan maksimum.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu memodelkan pencocokan bipartit dan pencocokan berkapasitas (b-matching) sebagai masalah Max-Flow.</p>
<h4>Poin bahasan</h4><ul><li>Tambahkan sumber super s terhubung ke setiap u ∈ L berkapasitas 1, dan setiap v ∈ R terhubung ke muara t berkapasitas 1.</li><li>Setiap sisi bipartit (u, v) diarahkan dari L ke R dengan kapasitas 1 (atau ∞).</li><li>Karena seluruh kapasitas bilangan bulat, Teorema Integrality menjamin setiap aliran maksimum bulat berkorespondensi 1-ke-1 dengan matching maksimum.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Maximum Bipartite Matching mencari himpunan sisi M ⊆ E berukuran terbesar di mana tidak ada dua sisi berbagi simpul yang sama.</p>
<h4>Rumus &amp; prosedur</h4><p>|M*| = |f*| pada jaringan (s → L → R → t) berkapasitas satuan; diselesaikan Dinic dalam O(E √V).</p>
<h4>Contoh &amp; latihan</h4><p>Misalkan pelamar L = {A, B} dan pekerjaan R = {1, 2} dengan sisi A–1, A–2, B–1. Pada jaringan aliran s→A(1), s→B(1), A→1(1), A→2(1), B→1(1), 1→t(1), 2→t(1): aliran 1 mengalir s→A→1→t, lalu augmenting path s→B→1→(balik 1→A)→A→2→t menghasilkan aliran total 2! Pasangan akhir: (B, 1) dan (A, 2). Latihan: Bagaimana memodifikasi model jika tiap pekerjaan boleh menerima hingga k pelamar?</p>
<h4>Batas Cakupan</h4><p>Fokus: reduksi bipartit ke max-flow; pencocokan pada graf non-bipartit umum (Edmonds Blossom) di luar cakupan.</p>
<h4>Keterkaitan</h4><p>Mengaplikasikan Dinic (Bab 12.E) dan menjadi dasar algoritma Kuhn/Hopcroft-Karp di 13.B. Sumber: Cormen dkk., Intro. Algorithms Ed. 4 (2022) §24.3; Kleinberg & Tardos, Algorithm Design (2006) §7.5.</p>
<h4>Kesalahan umum</h4><p>Menggunakan graf tak-berarah tanpa mengarahkan sisi dari L ke R atau lupa membuktikan sifat bipartit graf terlebih dahulu.</p>
</details>
<details>
<summary><h3>B. Algoritma Kuhn O(VE) & Hopcroft-Karp O(E√V)</h3></summary>
<p><strong>Catatan:</strong> Mengimplementasikan pencarian augmenting path langsung pada graf bipartit tanpa overhead jaringan aliran penuh.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu menulis algoritma Kuhn DFS dalam ~15 baris serta memahami percepatan multi-jalur pada Hopcroft-Karp.</p>
<h4>Poin bahasan</h4><ul><li>Algoritma Kuhn menjalankan DFS dari setiap simpul u ∈ L untuk mencari alternating/augmenting path menuju simpul bebas di R.</li><li>Optimasi acak atau greedy initial matching mempercepat Kuhn secara empiris, namun batas terburuknya tetap O(V·E).</li><li>Hopcroft-Karp mencari sekumpulan lintasan pengaugmentasi terpendek yang saling lepas secara serentak (mirip Dinic) dalam O(E √V).</li></ul>
<h4>Definisi &amp; notasi</h4><p>Augmenting path dalam matching adalah lintasan yang bergantian antara sisi non-matching dan sisi matching serta berujung pada dua simpul bebas.</p>
<h4>Rumus &amp; prosedur</h4><p>Kuhn: O(V·E) waktu, O(V + E) ruang. Hopcroft-Karp: O(E √V) waktu, maksimal O(√V) fase BFS+DFS.</p>
<h4>Contoh &amp; latihan</h4><p>Pada graf bipartit dengan |L| = |R| = 500 dan E = 5.000, Kuhn melakukan ~500 × 5.000 ≈ 2,5×10^6 langkah sederhana (sangat cepat dan ringkas). Namun saat |L| = |R| = 50.000 dan E = 200.000, Kuhn bisa mencapai 10^10 operasi (TLE), sedangkan Hopcroft-Karp hanya butuh ~√100.000 ≈ 316 fase (~6×10^7 operasi, lulus!). Latihan: Mengapa array visited pada Kuhn cukup memakai nomor iterasi (timer) alih-alih memset ulang?</p>
<h4>Batas Cakupan</h4><p>Fokus: implementasi Kuhn dan mekanika fase Hopcroft-Karp; pembuktian batas O(√V) fase mengikuti analisis Dinic unit-network.</p>
<h4>Keterkaitan</h4><p>Menyederhanakan 13.A untuk kasus bipartit murni dan mendasari konstruksi Minimum Vertex Cover di 13.C. Sumber: Laaksonen, Competitive Programmer's Handbook (2018) §20.2; Cormen dkk., Intro. Algorithms Ed. 4 (2022) §24.3.</p>
<h4>Kesalahan umum</h4><p>Memakai graf yang belum diuji bipartit-nya (mengandung siklus ganjil) ke algoritma Kuhn sehingga matching gagal total.</p>
</details>
<details>
<summary><h3>C. Teorema König (Minimum Vertex Cover) & Teorema Hall (Syarat Pernikahan)</h3></summary>
<p><strong>Catatan:</strong> Menghubungkan ukuran matching maksimum dengan penutup simpul minimum dan syarat keberadaan matching sempurna.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu mengekstrak himpunan Minimum Vertex Cover dari hasil matching dan memverifikasi Teorema Hall.</p>
<h4>Poin bahasan</h4><ul><li>Teorema König: pada setiap graf bipartit, ukuran Minimum Vertex Cover tepat sama dengan ukuran Maximum Matching |M*|.</li><li>Konstruksi MVC: jalankan DFS/BFS alternating dari semua simpul bebas di L; ambil simpul L yang tidak terkunjungi bersama simpul R yang terkunjungi.</li><li>Teorema Hall: matching mencakup seluruh L ada jika dan hanya jika untuk setiap subset S ⊆ L berlaku |N(S)| ≥ |S|.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Vertex Cover adalah himpunan simpul C ⊆ V sehingga setiap sisi (u, v) ∈ E memiliki minimal satu ujung di C.</p>
<h4>Rumus &amp; prosedur</h4><p>Pada graf bipartit: |MVC| = |M*| dan |Maximum Independent Set| = |V| - |M*|.</p>
<h4>Contoh &amp; latihan</h4><p>Papan catur 3×3 memiliki benteng musuh di (1,1), (1,2), (2,2), (3,3). Baris {1,2,3} menjadi L dan kolom {1,2,3} menjadi R. Sisi ada di (1,1), (1,2), (2,2), (3,3) dengan matching maksimum berukuran 3: {(1,1), (2,2), (3,3)}. Menurut Teorema König, minimal dibutuhkan tepat 3 sapuan baris/kolom untuk membersihkan seluruh benteng! Untuk Teorema Hall, jika 3 pelamar hanya menyukai total 2 pekerjaan (|N(S)| = 2 &lt; 3), mustahil semua diterima. Latihan: Bagaimana menemukan Maximum Independent Set pada graf bipartit 100 simpul?</p>
<h4>Batas Cakupan</h4><p>Fokus: König dan Hall pada graf bipartit; pada graf non-bipartit Minimum Vertex Cover adalah NP-Complete.</p>
<h4>Keterkaitan</h4><p>Merupakan dualitas langsung dari Max-Flow Min-Cut (Bab 12.D) pada jaringan bipartit 13.A. Sumber: Kleinberg & Tardos, Algorithm Design (2006) §7.5; Laaksonen, Competitive Programmer's Handbook (2018) §20.2.</p>
<h4>Kesalahan umum</h4><p>Mengambil satu simpul ujung sembarangan dari setiap sisi matching sebagai Vertex Cover—hal ini bisa gagal menutupi sisi non-matching yang menempel di ujung lainnya.</p>
</details>
<details>
<summary><h3>D. Minimum Path Cover pada DAG via Bipartite Matching</h3></summary>
<p><strong>Catatan:</strong> Memecah DAG menjadi himpunan lintasan paling sedikit menggunakan duplikasi simpul L–R dan matching bipartit.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu menghitung Node-Disjoint dan General Path Cover pada DAG melalui reduksi ke graf bipartit.</p>
<h4>Poin bahasan</h4><ul><li>Untuk Node-Disjoint Path Cover pada DAG berorde V: pecah tiap simpul u menjadi u_out ∈ L dan u_in ∈ R; tiap sisi u→v jadi u_out → v_in.</li><li>Setiap sisi dalam matching M* menggabungkan dua lintasan menjadi satu sehingga jumlah lintasan minimum adalah V - |M*|.</li><li>Untuk General Path Cover (simpul boleh dilewati ulang), hitung Transitive Closure DAG (Bab 9.B) lebih dulu sebelum membentuk graf bipartit.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Minimum Path Cover pada DAG adalah himpunan lintasan berarah paling sedikit yang mencakup seluruh simpul DAG.</p>
<h4>Rumus &amp; prosedur</h4><p>Minimum Node-Disjoint Path Cover = |V| - |M*| (berkaitan dengan Teorema Dilworth: ukuran antichain maksimum = General Path Cover minimum).</p>
<h4>Contoh &amp; latihan</h4><p>DAG 4 simpul dengan sisi 1→2, 1→3, 2→4, 3→4. Graf bipartit memiliki sisi 1_out→2_in, 1_out→3_in, 2_out→4_in, 3_out→4_in. Matching maksimum berukuran 2, misalnya {1_out→2_in, 2_out→4_in}. Maka Node-Disjoint Path Cover minimum butuh 4 - 2 = 2 lintasan: (1→2→4) dan (3). Pada General Path Cover, tetap butuh 2 lintasan karena 2 dan 3 tak saling menjangkau (antichain berukuran 2). Latihan: Mengapa reduksi ini tidak boleh diterapkan pada graf yang memiliki siklus berarah?</p>
<h4>Batas Cakupan</h4><p>Fokus: reduksi Path Cover pada DAG; untuk graf berarah umum ber-siklus, masalah ini tergolong NP-Hard (mencakup Hamiltonian Path).</p>
<h4>Keterkaitan</h4><p>Menghubungkan DAG (Bab 4 & 8.D), Transitive Closure (Bab 9.B), dan Bipartite Matching (13.A–13.B). Sumber: Laaksonen, Competitive Programmer's Handbook (2018) §20.3; Kleinberg & Tardos, Algorithm Design (2006) §7.</p>
<h4>Kesalahan umum</h4><p>Menggunakan graf asli langsung pada General Path Cover tanpa Transitive Closure sehingga jalur yang harus melompati simpul terpakai gagal terhubung.</p>
</details>
<details>
<summary><h3>E. Pengantar Min-Cost Max-Flow (MCMF): Potensial Johnson + Dijkstra pada Graf Residual</h3></summary>
<p><strong>Catatan:</strong> Menambahkan biaya per satuan aliran pada setiap sisi serta menyelesaikannya dengan Successive Shortest Path.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu memodelkan Min-Cost Max-Flow dan memperbarui potensial Johnson di setiap iterasi agar Dijkstra tetap valid.</p>
<h4>Poin bahasan</h4><ul><li>Setiap sisi (u, v) memiliki kapasitas c(u, v) dan biaya per unit aliran cost(u, v); sisi balik (v, u) memiliki biaya -cost(u, v).</li><li>Algoritma Successive Shortest Path berulang kali mencari augmenting path termurah dari s ke t pada graf residual G_f.</li><li>Karena sisi balik berbiaya negatif, pakai potensial Johnson h(v) (diinisialisasi via Bellman-Ford bila ada biaya awal negatif) lalu perbarui h(v) ← h(v) + dist'(v) agar seluruh biaya reduksi tetap ≥ 0 untuk Dijkstra.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Min-Cost Max-Flow (MCMF) mencari aliran maksimum dari s ke t dengan total biaya ∑ f(u, v) · cost(u, v) sekecil mungkin.</p>
<h4>Rumus &amp; prosedur</h4><p>Kompleksitas Successive Shortest Path dengan Dijkstra + potensial: O(|f*| · (V + E) log V) atau O(F · E log V).</p>
<h4>Contoh &amp; latihan</h4><p>Dua kurir (s→1, s→2 kapasitas 1 biaya 0) menuju dua gudang (A→t, B→t kapasitas 1 biaya 0) dengan biaya rute 1→A(5), 1→B(2), 2→A(1), 2→B(6). Iterasi 1 memilih lintasan termurah s→2→A→t berbiaya 1. Iterasi 2 memilih s→1→B→t berbiaya 2. Total max-flow = 2 dengan biaya minimum 1 + 2 = 3 (Assignment Problem!). Latihan: Apa yang terjadi jika graf residual awal mengandung siklus berbiaya negatif?</p>
<h4>Batas Cakupan</h4><p>Fokus: Successive Shortest Path dengan potensial Johnson untuk MCMF; algoritma Cycle-Canceling dan Network Simplex di luar cakupan.</p>
<h4>Keterkaitan</h4><p>Menyatukan Reweighting Johnson (Bab 9.D), Dijkstra (Bab 7.B), dan Graf Residual (Bab 12.A). Sumber: Kleinberg & Tardos, Algorithm Design (2006) §7.13; Laaksonen, Competitive Programmer's Handbook (2018) §20.</p>
<h4>Kesalahan umum</h4><p>Memakai Dijkstra polos pada graf residual MCMF tanpa potensial Johnson sehingga sisi balik berbiaya negatif merusak kebenaran Dijkstra.</p>
</details>
</details>
<details>
<summary><h2>Bab 14: Algoritma Pohon Lanjutan: Diameter, Euler Tour, & LCA</h2></summary>
<p><strong>Catatan:</strong> Membahas struktur pohon sebagai graf terhubung asiklik beserta teknik flattening, Binary Lifting, dan RMQ O(1).</p>
<details>
<summary><h3>A. Diameter Pohon (Two-BFS vs Tree DP) & Center of a Tree</h3></summary>
<p><strong>Catatan:</strong> Menemukan lintasan terpanjang di pohon dan simpul tengah yang meminimalkan eksentrisitas maksimum.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu menghitung diameter pohon ber-bobot maupun tak-berbobot serta menentukan center pohon dalam O(V).</p>
<h4>Poin bahasan</h4><ul><li>Pada pohon berbobot tak-negatif: jalankan BFS/DFS dari sembarang simpul x untuk menemukan simpul terjauh y, lalu jalankan lagi dari y ke z; jarak(y, z) adalah diameter.</li><li>Jika pohon punya bobot sisi negatif, metode Two-BFS gagal; gunakan Tree DP yang menyimpan dua kedalaman sub-pohon terbesar di tiap simpul.</li><li>Center pohon berada tepat di tengah lintasan diameter (1 simpul jika panjang genap, 2 simpul jika ganjil).</li></ul>
<h4>Definisi &amp; notasi</h4><p>Diameter pohon adalah jarak maksimum antara dua simpul mana pun di pohon; Center adalah simpul dengan eksentrisitas (jarak ke simpul terjauh) terkecil.</p>
<h4>Rumus &amp; prosedur</h4><p>Kompleksitas Two-BFS maupun Tree DP: O(V) waktu dan O(V) ruang (karena pada pohon |E| = |V| - 1).</p>
<h4>Contoh &amp; latihan</h4><p>Pohon 5 simpul dengan sisi 1-2, 2-3, 3-4, 2-5. Mulai dari simpul 1: terjauh adalah 4 (jarak 3). Mulai dari simpul 4: jalur terjauh adalah 4-3-2-1 dan 4-3-2-5, keduanya berjarak 3. Jadi diameter = 3, dan pasangan center pohon adalah {2, 3} yang berjarak maksimal 2 ke semua simpul lain. Latihan: Mengapa Two-BFS gagal pada graf umum yang mengandung siklus?</p>
<h4>Batas Cakupan</h4><p>Fokus: diameter dan center pohon; centroid decomposition penuh dibahas ringkas di 14.E sebagai jembatan.</p>
<h4>Keterkaitan</h4><p>Memanfaatkan BFS/DFS dari Bab 2–3 pada kasus khusus pohon sebelum membahas Euler Tour di 14.B. Sumber: Laaksonen, Guide to Competitive Programming (2018) §10.1; Skiena, Algorithm Design Manual Ed. 3 (2020) §7.</p>
<h4>Kesalahan umum</h4><p>Menggunakan Two-BFS pada pohon ber-bobot negatif padahal asumsi kebenaran Two-BFS mensyaratkan bobot sisi ≥ 0.</p>
</details>
<details>
<summary><h3>B. Euler Tour Flattening: Mengubah Kueri Subtree menjadi Rentang Array</h3></summary>
<p><strong>Catatan:</strong> Memetakan waktu masuk tin[u] dan keluar tout[u] DFS pohon ke rentang indeks linier agar kompatibel dengan Fenwick/Segment Tree.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu meratakan pohon menjadi array linier untuk menjawab kueri jumlah/pembaruan subtree dan jalur ke akar dalam O(log V).</p>
<h4>Poin bahasan</h4><ul><li>Saat DFS mengunjungi u: catat waktu masuk tin[u] = ++timer, telusuri anak-anak, lalu catat tout[u] = timer.</li><li>Seluruh simpul di dalam subtree u menempati rentang indeks kontinu [tin[u], tout[u]] dalam array datar.</li><li>Dengan Fenwick Tree atau Segment Tree (Buku 04) pada array tersebut, kueri jumlah subtree dan update nilai simpul berjalan dalam O(log V).</li></ul>
<h4>Definisi &amp; notasi</h4><p>Euler Tour Flattening adalah linearisasi struktur pohon berakar ke dalam array berdimensi satu berbasis urutan DFS pre-order.</p>
<h4>Rumus &amp; prosedur</h4><p>Subtree(u) ⇔ [tin[u], tout[u]]; simpul u merupakan leluhur v jika dan hanya jika tin[u] ≤ tin[v] dan tout[v] ≤ tout[u].</p>
<h4>Contoh &amp; latihan</h4><p>Pohon berakar di 1 dengan anak 2 dan 3, serta 2 punya anak 4. Urutan masuk-keluar: tin[1]=1, tin[2]=2, tin[4]=3, tout[4]=3, tout[2]=3, tin[3]=4, tout[3]=4, tout[1]=4. Subtree simpul 2 adalah rentang [2, 3] (memuat simpul 2 dan 4), sedangkan subtree 1 adalah [1, 4]. Untuk mengecek apakah 2 leluhur 4: 2 ≤ 3 ≤ 3 (benar!). Latihan: Bagaimana memakai selisih +val di tin[u] dan -val di tout[u]+1 untuk kueri jalur dari akar?</p>
<h4>Batas Cakupan</h4><p>Fokus: linearisasi subtree dan pengecekan ancestor O(1); struktur Segment Tree/Fenwick Tree sendiri mengacu ke Buku 04.</p>
<h4>Keterkaitan</h4><p>Menghubungkan DFS timestamps (Bab 3.B) dengan struktur rentang array (Buku 04) dan LCA RMQ di 14.D. Sumber: Laaksonen, Guide to Competitive Programming (2018) §10.2; Cormen dkk., Intro. Algorithms Ed. 4 (2022) §20.3.</p>
<h4>Kesalahan umum</h4><p>Memajukan timer pada saat keluar jika memakai array berukuran V sehingga indeks out-of-bounds (pakai ukuran 2V jika timer naik di masuk dan keluar).</p>
</details>
<details>
<summary><h3>C. Lowest Common Ancestor (LCA) via Binary Lifting O(log V) & Kueri Jalur</h3></summary>
<p><strong>Catatan:</strong> Menyimpan tabel leluhur pangkat dua up[u][k] untuk melompat naik ke leluhur persekutuan terdekat dalam O(log V).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu membangun tabel Binary Lifting O(V log V) dan menjawab kueri LCA serta agregat jalur (jarak, bobot maks) dalam O(log V).</p>
<h4>Poin bahasan</h4><ul><li>Prekomputasi up[u][k] = leluhur ke-2^k dari u lewat rekurensi up[u][k] = up[up[u][k-1]][k-1] dalam O(V log V).</li><li>Untuk mencari LCA(u, v): samakan kedalaman simpul yang lebih dalam menggunakan bit-bit selisih depth[u] - depth[v].</li><li>Jika u ≠ v setelah sejajar, lompat turun dari k = ⌊log2 V⌋ ke 0 setiap kali up[u][k] ≠ up[v][k]; akhirnya kembalikan up[u][0].</li></ul>
<h4>Definisi &amp; notasi</h4><p>Lowest Common Ancestor (LCA) dari u dan v pada pohon berakar adalah simpul terdalam yang menjadi leluhur bagi u sekaligus v.</p>
<h4>Rumus &amp; prosedur</h4><p>Jarak di pohon: dist(u, v) = depth[u] + depth[v] - 2 · depth[LCA(u, v)]. Waktu: pra-komputasi O(V log V), kueri O(log V).</p>
<h4>Contoh &amp; latihan</h4><p>Pada pohon 1–2–3–4 (akar 1, depth=[1:0, 2:1, 3:2, 4:3]) dan cabang 2–5 (depth[5]=2): mencari LCA(4, 5). Naikkan 4 sebesar 3 - 2 = 1 langkah → 3 (depth 2). Karena 3 ≠ 5, lompat k=0: up[3][0]=2 == up[5][0]=2 (tidak pindah), sehingga hasil = up[3][0] = 2! Jarak(4, 5) = 3 + 2 - 2(1) = 3. Latihan: Bagaimana menyimpan bobot sisi maksimum di sepanjang jalur u–v untuk Second-Best MST (Bab 10.D)?</p>
<h4>Batas Cakupan</h4><p>Fokus: Binary Lifting untuk LCA dan agregat jalur statis; pembaruan dinamis bobot sisi dibahas via HLD di 14.E.</p>
<h4>Keterkaitan</h4><p>Menyediakan mesin kueri jalur O(log V) yang dibutuhkan oleh Second-Best MST di Bab 10.D. Sumber: Laaksonen, Guide to Competitive Programming (2018) §10.2; Skiena, Algorithm Design Manual Ed. 3 (2020) §7.</p>
<h4>Kesalahan umum</h4><p>Melompat saat up[u][k] == up[v][k] yang justru melewati LCA ke arah akar, atau lupa menangani kasus ketika u sudah merupakan leluhur v.</p>
</details>
<details>
<summary><h3>D. LCA O(1) via Euler Tour + Sparse Table RMQ (Bender–Farach-Colton)</h3></summary>
<p><strong>Catatan:</strong> Merangkum reduksi LCA ke Range Minimum Query (RMQ) pada tur Euler berpanjang 2V - 1 agar tiap kueri berjalan O(1).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu mereduksi LCA menjadi RMQ pada array kedalaman Euler Tour dan menjawab kueri dalam waktu konstan O(1).</p>
<h4>Poin bahasan</h4><ul><li>Rekam setiap simpul ke array euler[] setiap kali dikunjungi (saat masuk dan setiap kali kembali dari anak) sepanjang 2V - 1.</li><li>Simpan indeks kemunculan pertama first[u] dari setiap simpul u.</li><li>LCA(u, v) tepat adalah simpul ber-depth terkecil di rentang euler[first[u] .. first[v]], yang dijawab O(1) oleh Sparse Table.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Reduksi LCA-to-RMQ mengubah kueri leluhur pohon menjadi pencarian indeks minimum pada array kedalaman tur Euler.</p>
<h4>Rumus &amp; prosedur</h4><p>Pra-komputasi Sparse Table: O(V log V) waktu dan ruang; kueri LCA: O(1) per pasang simpul (dengan log2 precomputed).</p>
<h4>Contoh &amp; latihan</h4><p>Pohon 1–2, 1–3, 2–4 memiliki tur Euler [1, 2, 4, 2, 1, 3, 1] dengan kedalaman [0, 1, 2, 1, 0, 1, 0] dan first = {1:0, 2:1, 4:2, 3:5}. Mencari LCA(4, 3): cek rentang indeks [2..5] yaitu simpul [4, 2, 1, 3] ber-kedalaman [2, 1, 0, 1]. Minimumnya bernilai 0 pada simpul 1 → LCA(4, 3) = 1 dalam O(1)! Latihan: Mengapa array tur Euler LCA berpanjang 2V - 1?</p>
<h4>Batas Cakupan</h4><p>Fokus: reduksi Euler Tour + Sparse Table O(V log V) / O(1); varian blok Farach-Colton O(V) penuh cukup disebut sebagai referensi teoretis.</p>
<h4>Keterkaitan</h4><p>Menggabungkan Euler Tour (14.B) dan Sparse Table (Buku 04) untuk melampaui kecepatan Binary Lifting (14.C). Sumber: Bender & Farach-Colton (2000), J. Algorithms §2; Laaksonen, Guide to Competitive Programming (2018) §10.2.</p>
<h4>Kesalahan umum</h4><p>Lupa memastikan first[u] ≤ first[v] sebelum memanggil RMQ (harus swap jika first[u] &gt; first[v]).</p>
</details>
<details>
<summary><h3>E. Jembatan ke Tree DP Lanjutan & Heavy-Light Decomposition (HLD)</h3></summary>
<p><strong>Catatan:</strong> Memetakan dekomposisi pohon tingkat lanjut untuk pembaruan jalur dinamis dan kueri berjarak seimbang.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu mengidentifikasi kapan masalah pohon membutuhkan HLD atau Centroid Decomposition alih-alih Euler Tour atau Binary Lifting biasa.</p>
<h4>Poin bahasan</h4><ul><li>Euler Tour biasa menangani update titik + kueri subtree, namun gagal jika ada update jalur dinamis u–v sekaligus kueri jalur.</li><li>Heavy-Light Decomposition (HLD) memecah pohon menjadi rantai-rantai berat (heavy chains) sehingga setiap jalur u–v hanya melintasi ≤ O(log V) rantai.</li><li>Digabung dengan Segment Tree, HLD mendukung update dan kueri jalur dinamis dalam O(log^2 V) (atau O(log V) dengan trik khusus).</li></ul>
<h4>Definisi &amp; notasi</h4><p>Heavy-Light Decomposition (HLD) memilih tepat satu sisi menuju anak ber-subtree terbesar (heavy edge) untuk menyusun array linier berantai kontinu.</p>
<h4>Rumus &amp; prosedur</h4><p>Jumlah light edge di sepanjang sembarang jalur dari simpul mana pun ke akar maksimal ⌊log2 V⌋.</p>
<h4>Contoh &amp; latihan</h4><p>Jika sebuah aplikasi jaringan sensor pohon meminta dua operasi berulang: (1) ubah kapasitas kabel (u, v), dan (2) cari kapasitas bottleneck maksimum di jalur (a, b), Binary Lifting statis tidak bisa diperbarui dalam O(log V). HLD meratakan heavy chains sehingga tiap lintasan a–b dipecah menjadi ≤ 2 log2(V) segmen kontinu pada Segment Tree. Latihan: Kapan Centroid Decomposition lebih cocok daripada HLD?</p>
<h4>Batas Cakupan</h4><p>Fokus: peta konseptual dan kriteria pemilihan HLD vs Centroid Decomposition; implementasi penuhnya menjadi latihan lanjutan di Buku 22–23.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 14 dengan menghubungkan struktur pohon ke Buku 04 dan Rumpun Kompetisi Pemrograman (Buku 22–23). Sumber: Laaksonen, Guide to Competitive Programming (2018) §10.2; Sleator & Tarjan (1983), JCSS.</p>
<h4>Kesalahan umum</h4><p>Menggunakan HLD yang rumit untuk soal statis tanpa pembaruan nilai sisi/simpul padahal Binary Lifting atau LCA O(1) jauh lebih cepat dan pendek.</p>
</details>
</details>
<details>
<summary><h2>Bab 15: Heuristik & Skala Peta Jalan: A*, Bidirectional Dijkstra, & CH</h2></summary>
<p><strong>Catatan:</strong> Mempercepat pencarian lintasan terpendek pada peta jalan berorde jutaan simpul melalui heuristik dan pra-komputasi.</p>
<details>
<summary><h3>A. Algoritma A* pada Peta Jalan: Heuristik Admissible & Consistent</h3></summary>
<p><strong>Catatan:</strong> Mengarahkan prioritas pencarian Dijkstra menuju simpul tujuan t menggunakan fungsi heuristik f(v) = g(v) + h(v).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu mendefinisikan syarat admissible dan consistent pada heuristik A* serta membuktikan keoptimalannya.</p>
<h4>Poin bahasan</h4><ul><li>A* memprioritaskan simpul di min-heap berdasarkan f(v) = dist(s, v) + h(v), di mana h(v) adalah taksiran jarak ke tujuan t.</li><li>Heuristik admissible tidak pernah melebih-lebihkan jarak sebenarnya (h(v) ≤ δ(v, t)); syarat ini menjamin A* optimal saat t diekstrak.</li><li>Heuristik consistent (monotonik) memenuhi ketaksamaan segitiga h(u) ≤ w(u, v) + h(v), menjamin setiap simpul hanya diekstrak sekali.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Algoritma A* adalah perluasan terarah dari Dijkstra yang memakai fungsi potensi heuristik h(v) untuk memangkas ruang pencarian.</p>
<h4>Rumus &amp; prosedur</h4><p>f(v) = g(v) + h(v). Pada peta 2D/bumi: h(v) = jarak Euclidean atau jarak Haversine dibagi kecepatan maksimum.</p>
<h4>Contoh &amp; latihan</h4><p>Pada peta koordinat 2D dengan kecepatan maks 1 unit/detik, jarak ke t=(10,0) dari u=(6,3) memiliki h(u) = √((10-6)^2 + 3^2) = √25 = 5 ≤ jarak jalan sebenarnya. Jika ada sisi menuju t atau menjauh dari t, f(v) memandu ekspansi hanya di sekitar elips s–t alih-alih lingkaran penuh Dijkstra! Jika kita salah memakai h(u) = 2 × jarak Euclidean (tidak admissible), rute sub-optimal bisa langsung keluar sebagai pemenang. Latihan: Mengapa A* dengan h(v) = 0 identik dengan Dijkstra?</p>
<h4>Batas Cakupan</h4><p>Fokus: syarat matematis admissible & consistent serta aplikasi peta; varian Weighted A* (sub-optimal) disebut ringkas.</p>
<h4>Keterkaitan</h4><p>Menyambung mekanika heap Dijkstra (Bab 7.B) dengan teknik percepatan ALT di 15.D. Sumber: Russell & Norvig, AI: A Modern Approach Ed. 4 (2020) §3.5; Goldberg & Harrelson (2005), SODA.</p>
<h4>Kesalahan umum</h4><p>Memakai jarak Manhattan pada graf yang mengizinkan gerakan diagonal berbobot √2 atau jalan miring sehingga heuristik melebihi jarak asli (inadmissible).</p>
</details>
<details>
<summary><h3>B. Bidirectional Dijkstra: Pencarian Maju-Mundur & Kondisi Berhenti yang Benar</h3></summary>
<p><strong>Catatan:</strong> Menjalankan Dijkstra serentak dari s pada G dan dari t pada G^T serta mencegah jebakan penghentian prematur.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu mengimplementasikan Bidirectional Dijkstra dengan syarat berhenti yang benar agar tetap optimal.</p>
<h4>Poin bahasan</h4><ul><li>Secara geometris, dua lingkaran berjari-jari R/2 memiliki luas total 2·π(R/2)^2 = ½ πR^2 (memangkas ~50% ruang pencarian di peta 2D).</li><li>Pencarian maju memakai dist_f[] pada G dan pencarian mundur memakai dist_b[] pada graf transpos G^T.</li><li>Jebakan fatal: berhenti tepat saat kedua pencarian menyentuh simpul v yang sama belum tentu optimal! Harus simpan μ = min(dist_f[x] + dist_b[x]) dan berhenti hanya bila top_f + top_b ≥ μ.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Bidirectional Dijkstra mencari pertemuan dua front gelombang jarak terpendek dari arah sumber s dan arah muara t.</p>
<h4>Rumus &amp; prosedur</h4><p>Syarat terminasi optimal: d_f(top_f) + d_b(top_b) ≥ μ, dengan μ diperbarui setiap kali sisi (u, v) direlaksasi dan v sudah dikunjungi sisi lawan.</p>
<h4>Contoh &amp; latihan</h4><p>Misalkan s→A(3), A→t(3) (total 6) dan s→B(1), B→C(1), C→t(1) (total 3). Jika pencarian maju dan mundur bergantian 1 langkah: maju ekstrak s(0) relaksasi A=3, B=1; mundur ekstrak t(0) relaksasi A=3, C=1; maju ekstrak B(1) relaksasi C=2; mundur ekstrak C(1) bertemu B(dist_f=1, dist_b=2 → μ=3), lalu C bertemu C (μ=3). Jika dulu sempat bertemu di A dengan μ=6 lebih awal sebelum B selesai, berhenti langsung di pertemuan pertama akan memberi jawaban salah 6! Syarat top_f + top_b ≥ μ menjaga pencarian terus berjalan hingga jalur terpendek 3 ditemukan. Latihan: Mengapa Bidirectional A* membutuhkan penyesuaian potensial agar konsisten?</p>
<h4>Batas Cakupan</h4><p>Fokus: Bidirectional Dijkstra pada G dan G^T; sinkronisasi Bidirectional A* hanya disinggung sebagai catatan potensi.</p>
<h4>Keterkaitan</h4><p>Membangun di atas graf transpos (Bab 4.C) dan Dijkstra (Bab 7.B), serta menjadi mesin kueri Contraction Hierarchies di 15.D. Sumber: Goldberg & Harrelson (2005), SODA; Geisberger dkk. (2008), WEA §4.</p>
<h4>Kesalahan umum</h4><p>Langsung mengembalikan dist_f[v] + dist_b[v] pada simpul pertama v yang sama-sama diekstrak maju dan mundur tanpa memeriksa kondisi top_f + top_b ≥ μ.</p>
</details>
<details>
<summary><h3>C. 0-1 BFS (Deque), Dial's, & Multi-Level Bucket untuk Bobot Terbatas</h3></summary>
<p><strong>Catatan:</strong> Memanfaatkan struktur antrean khusus (deque dan bucket hierarkis) untuk mencapai kompleksitas linier pada bobot diskret.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu menerapkan 0-1 BFS dalam O(V + E) dan memahami cara kerja Multi-Level Bucket (Radix Heap).</p>
<h4>Poin bahasan</h4><ul><li>Jika bobot sisi hanya {0, 1}, pakai deque: sisi berbobot 0 didorong ke depan (push_front), sisi berbobot 1 didorong ke belakang (push_back).</li><li>Setiap simpul diproses maksimal 1 kali dari depan deque sehingga kompleksitas murni O(V + E) tanpa log V.</li><li>Untuk rentang bobot integer besar [0..C], Radix Heap (Multi-Level Bucket) mengelompokkan jarak ke dalam ⌈log2 C⌉ bucket berpangkat dua dalam O(E + V log C).</li></ul>
<h4>Definisi &amp; notasi</h4><p>0-1 BFS adalah spesialisasi Dijkstra menggunakan double-ended queue (deque) ketika seluruh bobot sisi bernilai 0 atau 1.</p>
<h4>Rumus &amp; prosedur</h4><p>0-1 BFS: O(V + E). Dial sirkular: O(V·W_max + E). Radix Heap: O(E + V log C).</p>
<h4>Contoh &amp; latihan</h4><p>Pada jaringan grid rintangan di mana pindah ke petak kosong berbiaya 0 dan meruntuhkan tembok berbiaya 1, 0-1 BFS dengan deque langsung menaruh petak berbiaya 0 di depan antrean sehingga jarak 0 diproses sebelum jarak 1 dalam O(V + E). Pada 10^6 petak, ini ~10x lebih cepat dibanding Priority Queue! Latihan: Mengapa pada 0-1 BFS satu simpul bisa masuk ke deque lebih dari satu kali sebelum diekstrak?</p>
<h4>Batas Cakupan</h4><p>Fokus: 0-1 BFS penuh dan konsep dasar Radix Heap; detail implementasi bit-manipulation Radix Heap di luar cakupan.</p>
<h4>Keterkaitan</h4><p>Melengkapi Dial's Algorithm (Bab 7.C) dan BFS (Bab 2) dalam spektrum priority queue khusus. Sumber: Laaksonen, Competitive Programmer's Handbook (2018) §13; Ahuja dkk. (1990), J. ACM (Radix Heaps).</p>
<h4>Kesalahan umum</h4><p>Memakai array visited boolean saat push ke deque pada 0-1 BFS seperti BFS biasa, padahal simpul yang awalnya masuk lewat sisi 1 (push_back) bisa diperbaiki nanti lewat sisi 0 (push_front) sebelum di-pop.</p>
</details>
<details>
<summary><h3>D. Pengantar Contraction Hierarchies (CH) & ALT (Landmarks + Triangle Inequality)</h3></summary>
<p><strong>Catatan:</strong> Memperkenalkan teknik pra-komputasi modern yang memangkas waktu kueri peta benua dari ratusan milidetik menjadi mikrodetik.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu menjelaskan mekanisme shortcut node contraction pada CH dan batas bawah ketaksamaan segitiga pada ALT.</p>
<h4>Poin bahasan</h4><ul><li>ALT (A*, Landmarks, Triangle Inequality): pilih k simpul landmark L_i, lalu simpan jarak dari/ke semua simpul; h(v) = max_i |dist(v, L_i) - dist(t, L_i)|.</li><li>Contraction Hierarchies (CH): urutkan simpul berdasarkan kepentingan (edge difference), lalu kontrak simpul satu per satu dengan menambah sisi shortcut (u, w) jika jalur terpendek u→v→w melewati v.</li><li>Saat kueri di CH, jalankan Bidirectional Dijkstra hanya melewati sisi yang mengarah ke simpul lebih penting (upward graph G↑ dan downward graph G↓).</li></ul>
<h4>Definisi &amp; notasi</h4><p>Contraction Hierarchies (CH) adalah metode routing hierarkis yang mengganti simpul kurang penting dengan shortcut sehingga ruang pencarian kueri menyusut drastis.</p>
<h4>Rumus &amp; prosedur</h4><p>Ketaksamaan segitiga ALT: dist(v, t) ≥ |dist(v, L) - dist(t, L)| (selalu admissible dan consistent untuk bobot ≥ 0).</p>
<h4>Contoh &amp; latihan</h4><p>Pada peta Eropa (~18 juta simpul, ~42 juta sisi), Dijkstra standar mengunjungi jutaan simpul (~2 detik). Dengan CH, simpul jalan perumahan dikontrak lebih dulu sambil menambahkan shortcut jalan tol antar persimpangan utama. Saat kueri s→t dijalankan dengan Bidirectional Dijkstra pada graf upward/downward, jumlah simpul yang dikunjungi turun dari jutaan menjadi hanya ratusan (~0,1 ms)! Latihan: Mengapa menambahkan shortcut pada CH tidak mengubah jarak terpendek asli?</p>
<h4>Batas Cakupan</h4><p>Fokus: arsitektur konseptual CH dan ALT; implementasi penuh witness search & stalling CH menjadi proyek terpisah.</p>
<h4>Keterkaitan</h4><p>Menggabungkan A* (15.A) dan Bidirectional Dijkstra (15.B) untuk menjawab kebutuhan skala industri. Sumber: Geisberger dkk., Contraction Hierarchies (2008) §2–§4; Goldberg & Harrelson (2005), SODA.</p>
<h4>Kesalahan umum</h4><p>Menjalankan pencarian CH pada seluruh sisi asli tanpa membatasi arah ke simpul berperingkat lebih tinggi (menghilangkan keunggulan hierarki).</p>
</details>
<details>
<summary><h3>E. Studi Perbandingan Kinerja pada Peta Jalan Skala Jutaan Simpul</h3></summary>
<p><strong>Catatan:</strong> Membandingkan waktu pra-komputasi, memori tambahan, dan latensi kueri antara Dijkstra, A*, Bidirectional, ALT, dan CH.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu memilih arsitektur routing yang tepat berdasarkan frekuensi perubahan bobot (macet real-time) vs latensi kueri.</p>
<h4>Poin bahasan</h4><ul><li>Dijkstra & Bidirectional Dijkstra tidak butuh pra-komputasi (0 ms setup) sehingga cocok saat bobot jalan berubah setiap detik.</li><li>A* Haversine gratis secara memori dan memangkas 2–5x ruang pencarian pada kueri jarak jauh tanpa pra-komputasi.</li><li>ALT dan CH memberi percepatan 10x hingga 10.000x saat kueri, tetapi butuh waktu pra-komputasi bila topologi atau bobot berubah drastis.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Trade-off pra-komputasi vs kueri menentukan keseimbangan antara biaya membangun indeks peta dan kecepatan menjawab satu rute pengguna.</p>
<h4>Rumus &amp; prosedur</h4><p>Perkiraan ruang pencarian rata-rata peta benua: Dijkstra (100%), Bidirectional (~50%), A* (~20-40%), ALT (~5-10%), CH (&lt; 0,01%).</p>
<h4>Contoh &amp; latihan</h4><p>Sebuah aplikasi navigasi harus melayani 50.000 kueri rute per detik pada peta 20 juta persimpangan. Dijkstra (~1 detik/kueri) membutuhkan puluhan ribu inti CPU, sedangkan Contraction Hierarchies (~0,1 ms/kueri) hanya butuh beberapa server. Namun bila jalan mendadak ditutup karena banjir, peta lokal di sekitarnya cukup dihitung ulang atau memakai Customizable Route Planning. Latihan: Algoritma mana yang dipilih untuk game RTS ber-peta 1.000×1.000 yang petaknya sering berubah?</p>
<h4>Batas Cakupan</h4><p>Fokus: analisis komparatif latensi vs fleksibilitas; Customizable Route Planning (CRP) hanya disebut sebagai pengembangan lanjutan CH.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 15 dengan sintesis rekayasa rute sebelum masuk ke topik khusus graf di Bab 16. Sumber: Bast dkk., Route Planning in Transportation Networks (2016) §2–§4; Geisberger dkk. (2008).</p>
<h4>Kesalahan umum</h4><p>Membangun indeks CH penuh setiap kali ada satu kueri tunggal (biaya pra-komputasi jauh melampaui satu kali Bidirectional Dijkstra).</p>
</details>
</details>
<details>
<summary><h2>Bab 16: Topik Khusus Graf: 2-SAT, Rollback DSU, Planar, & Fungsional</h2></summary>
<p><strong>Catatan:</strong> Membahas empat pola graf berdaya guna tinggi di luar shortest path dan flow: 2-SAT, DSU Rollback, graf planar, dan graf fungsional.</p>
<details>
<summary><h3>A. Masalah 2-SAT Lengkap via Implication Graph & Kosaraju/Tarjan SCC</h3></summary>
<p><strong>Catatan:</strong> Menerjemahkan klausa Boolean dua-literal menjadi implikasi berarah dan menentukan nilai kebenaran lewat urutan topologis SCC.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu membangun Implication Graph 2-SAT, menguji keterpenuhan (satisfiability), dan menetapkan nilai Boolean setiap variabel.</p>
<h4>Poin bahasan</h4><ul><li>Setiap variabel x_i punya dua simpul: literal positif x_i dan negasi ¬x_i; setiap klausa (a ∨ b) diubah menjadi dua implikasi: (¬a → b) dan (¬b → a).</li><li>Formula 2-SAT terpenuhi jika dan hanya jika tidak ada variabel x_i yang berada dalam satu SCC yang sama dengan ¬x_i.</li><li>Jika terpenuhi, tetapkan x_i = True bila comp[x_i] muncul lebih akhir dalam urutan topologis SCC (Tarjan/Kosaraju) dibanding comp[¬x_i].</li></ul>
<h4>Definisi &amp; notasi</h4><p>2-SAT (2-Satisfiability) adalah masalah menentukan penugasan nilai Boolean bagi konjungsi klausa-klausa disjungsi 2 literal.</p>
<h4>Rumus &amp; prosedur</h4><p>(a ∨ b) ≡ (¬a ⇒ b) ∧ (¬b ⇒ a). Kompleksitas total via Tarjan/Kosaraju: O(V + M) untuk V variabel dan M klausa.</p>
<h4>Contoh &amp; latihan</h4><p>Formula: (x1 ∨ x2) ∧ (¬x1 ∨ x2) ∧ (¬x2 ∨ ¬x1). Implikasi: ¬x1→x2, ¬x2→x1; x1→x2, ¬x2→¬x1; x2→¬x1, x1→¬x2. Dari implikasi kedua dan ketiga: x1→x2→¬x1 dan ¬x1→x2? Tidak ada jalur ¬x1→x1, tapi x1→¬x1! Cek ¬x2: ¬x2→x1→x2 (tidak kembali ke ¬x2). Jadi x1 dan ¬x1 berbeda SCC (comp[x1] sebelum comp[¬x1] → x1 = False!), dan x2 muncul setelah ¬x2 → x2 = True! Uji: (F∨T) ∧ (T∨T) ∧ (F∨T) = True. Latihan: Bagaimana menuliskan syarat 'tepat satu dari a dan b bernilai True' dalam 2-SAT?</p>
<h4>Batas Cakupan</h4><p>Fokus: reduksi dan penetapan nilai 2-SAT; masalah 3-SAT termasuk NP-Complete dan tidak dapat diselesaikan dengan SCC.</p>
<h4>Keterkaitan</h4><p>Menerapkan secara langsung algoritma SCC Kosaraju/Tarjan dari Bab 5. Sumber: Laaksonen, Competitive Programmer's Handbook (2018) §17.2; Papadimitriou, Computational Complexity (1994) §9.</p>
<h4>Kesalahan umum</h4><p>Terbalik aturan penetapan nilai (memilih True jika comp[x] lebih awal padahal urutan topologis mengarah dari False ke True agar implikasi False→True tidak dilanggar).</p>
</details>
<details>
<summary><h3>B. DSU with Rollback untuk Offline Dynamic Connectivity</h3></summary>
<p><strong>Catatan:</strong> Menggunakan DSU tanpa path compression serta stack riwayat perubahan untuk mendukung penghapusan sisi secara offline.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu mengimplementasikan DSU with Rollback O(log V) dan Divide & Conquer pada rentang waktu kueri.</p>
<h4>Poin bahasan</h4><ul><li>DSU standar tidak mendukung penghapusan sisi; untuk membatalkan union, simpan perubahan (parent, size) di stack dan buang Path Compression.</li><li>Dengan Union by Size saja, tinggi pohon ≤ log2 V sehingga find dan union tetap O(log V) dan rollback satu langkah hanya O(1).</li><li>Pada Divide & Conquer on Time (Segment Tree waktu [1..Q]), setiap sisi aktif dipecah ke O(log Q) node, disatukan saat turun DFS, lalu di-rollback saat naik.</li></ul>
<h4>Definisi &amp; notasi</h4><p>DSU with Rollback adalah varian Union-Find persisten parsial yang mampu membatalkan operasi union terakhir dalam waktu O(1).</p>
<h4>Rumus &amp; prosedur</h4><p>Kompleksitas Offline Dynamic Connectivity untuk Q kueri tambah/hapus/cek: O(Q log Q · log V).</p>
<h4>Contoh &amp; latihan</h4><p>Sebuah graf kosong menerima kueri: t=1 tambah (1,2), t=2 tambah (2,3), t=3 tanya terhubung(1,3)?, t=4 hapus (1,2), t=5 tanya terhubung(1,3)?. Sisi (1,2) aktif di rentang waktu [1, 3] dan (2,3) aktif di [2, 5]. Pada pohon waktu [1..5], cabang kiri [1..3] menerapkan union(1,2) lalu di t=3 menjawab Ya; saat keluar dari cabang [1..3] menuju [4..5], union(1,2) di-rollback sehingga di t=5 jawaban menjadi Tidak! Latihan: Mengapa Path Compression dilarang pada DSU with Rollback?</p>
<h4>Batas Cakupan</h4><p>Fokus: Offline Dynamic Connectivity berbasis Segment Tree waktu + Rollback DSU; Online Dynamic Connectivity (Euler Tour Tree / HDT) di luar cakupan.</p>
<h4>Keterkaitan</h4><p>Memperluas DSU Bab 10.A dan terhubung ke struktur Segment Tree (Buku 04) serta Divide & Conquer (Buku 07). Sumber: Laaksonen, Competitive Programmer's Handbook (2018) §15; Holm, de Lichtenberg, Thorup (2001).</p>
<h4>Kesalahan umum</h4><p>Memakai Path Compression di dalam find(x) saat memakai DSU Rollback sehingga operasi pemampatan memodifikasi puluhan pointer tanpa tercatat di stack rollback.</p>
</details>
<details>
<summary><h3>C. Graf Planar: Rumus Euler V - E + F = 2, Ketaksamaan E ≤ 3V - 6, & Teorema Kuratowski</h3></summary>
<p><strong>Catatan:</strong> Mengidentifikasi sifat kerapatan sisi graf planar yang dapat digambar tanpa perpotongan sisi pada bidang datar.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu menggunakan batas sisi E ≤ 3V - 6 untuk membuktikan ketidakplanaran dan memanfaatkan ketersediaan simpul berderajat ≤ 5.</p>
<h4>Poin bahasan</h4><ul><li>Rumus Euler untuk graf planar terhubung dengan F bidang (faces): V - E + F = 2 (atau V - E + F = C + 1 untuk C komponen).</li><li>Karena setiap bidang dibatasi minimal 3 sisi (dan 4 sisi jika bebas segitiga), berlaku E ≤ 3V - 6 (dan E ≤ 2V - 4 jika bipartit/bebas segitiga).</li><li>Teorema Kuratowski: suatu graf planar jika dan hanya jika tidak memuat sub-graf hasil subdivisi K_5 atau K_{3,3}.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Graf planar adalah graf yang dapat ditanamkan pada bidang dua dimensi sehingga tidak ada dua sisi yang saling berpotongan kecuali di simpul ujung.</p>
<h4>Rumus &amp; prosedur</h4><p>Batas sisi planar sederhana (V ≥ 3): E ≤ 3V - 6; jika bebas siklus ganjil/segitiga: E ≤ 2V - 4. Selalu ada simpul berderajat ≤ 5.</p>
<h4>Contoh &amp; latihan</h4><p>Uji K_5 (V=5, E=10): batas planar maksimal 3(5) - 6 = 9 &lt; 10 → K_5 mustahil planar! Uji K_{3,3} (V=6, E=9, graf bipartit bebas segitiga): batas bebas segitiga 2(6) - 4 = 8 &lt; 9 → K_{3,3} juga mustahil planar! Selain itu, karena E = O(V), Dijkstra pada graf planar berjalan dalam O(V log V) bahkan tanpa mengkhawatirkan E = V^2. Latihan: Berapa jumlah sisi maksimal graf planar sederhana dengan 100 simpul?</p>
<h4>Batas Cakupan</h4><p>Fokus: rumus Euler, batas kerapatan sisi, dan teorema Kuratowski; algoritma pengujian planaritas linier Hopcroft-Tarjan di luar cakupan.</p>
<h4>Keterkaitan</h4><p>Menghubungkan batas sisi Bab 1.A dan sifat graf khusus menuju analisis kompleksitas graf jarang. Sumber: Cormen dkk., Intro. Algorithms Ed. 4 (2022) §B.4; Diestel, Graph Theory Ed. 5 (2017) §4.2 & §4.4.</p>
<h4>Kesalahan umum</h4><p>Menggunakan batas E ≤ 3V - 6 pada K_{3,3} (9 ≤ 12, tampak lolos!) tanpa mengecek bahwa K_{3,3} bebas segitiga sehingga batas sebenarnya adalah E ≤ 2V - 4.</p>
</details>
<details>
<summary><h3>D. Graf Fungsional (Out-Degree 1) & Deteksi Siklus Floyd (Tortoise and Hare)</h3></summary>
<p><strong>Catatan:</strong> Menganalisis graf di mana setiap simpul punya tepat satu sisi keluar dan mendeteksi siklus dalam memori konstan O(1).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu menelusuri struktur komponen graf fungsional (rho-shape) dan mengimplementasikan algoritma Floyd dalam ruang O(1).</p>
<h4>Poin bahasan</h4><ul><li>Pada graf fungsional f: V → V (out-degree = 1), setiap komponen terhubung lemah terdiri atas tepat satu siklus berarah dan pohon-pohon yang mengarah masuk ke siklus.</li><li>Algoritma Floyd (Tortoise and Hare) menggerakkan pointer lambat x = f(x) (1 langkah) dan cepat y = f(f(y)) (2 langkah) hingga bertemu.</li><li>Setelah bertemu, reset salah satu pointer ke awal s dan majukan keduanya 1 langkah; titik temu kedua adalah pintu masuk siklus dalam O(λ + μ) waktu dan O(1) ruang.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Graf fungsional (successor graph) adalah graf berarah dengan setiap simpul memiliki tepat satu sisi keluar f(u).</p>
<h4>Rumus &amp; prosedur</h4><p>Jika panjang ekor = μ dan panjang siklus = λ: fase 1 bertemu di jarak kelipatan λ, fase 2 menemukan pintu siklus dalam μ langkah (total ruang O(1)).</p>
<h4>Contoh &amp; latihan</h4><p>Fungsi f(1)=2, f(2)=3, f(3)=4, f(4)=5, f(5)=3 (ekor 1→2→3 sepanjang μ=2, siklus 3→4→5→3 sepanjang λ=3). Mulai dari 1: (x,y) bergerak: (2,3) → (3,5) → (4,4) bertemu di 4! Reset x=1, biarkan y=4, majukan 1 langkah: (2,5) → (3,3) bertemu di simpul 3 (pintu masuk siklus!). Untuk kueri lompatan f^k(u) ber-k besar (10^18), gunakan Binary Lifting suksesor. Latihan: Mengapa saat fase 2 kecepatan kedua pointer harus sama-sama 1 langkah?</p>
<h4>Batas Cakupan</h4><p>Fokus: struktur graf fungsional dan Floyd Cycle Detection O(1) space; aplikasi kriptografi Pollard's rho di luar cakupan.</p>
<h4>Keterkaitan</h4><p>Menyambungkan deteksi siklus DFS (Bab 3.C) dan Binary Lifting (Bab 14.C) untuk kasus spesial out-degree 1. Sumber: Laaksonen, Competitive Programmer's Handbook (2018) §16.3; Knuth, TAOCP Vol. 2 (1997) §3.1.</p>
<h4>Kesalahan umum</h4><p>Mengalokasikan array visited[N] padahal soal membatasi memori O(1) atau rentang state 10^12 yang hanya bisa dipecahkan oleh Floyd Cycle Detection.</p>
</details>
<details>
<summary><h3>E. Batas Polinomial Graf vs Masalah NP-Complete (Keterkaitan ke Buku 10)</h3></summary>
<p><strong>Catatan:</strong> Memetakan pasangan masalah graf yang mirip secara permukaan tetapi terpisah jurang kompleksitas P vs NP-Complete.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu membedakan varian masalah graf yang dapat diselesaikan dalam waktu polinomial dari varian NP-Complete.</p>
<h4>Poin bahasan</h4><ul><li>Pasangan klasik: Eulerian Path (P, O(V+E)) vs Hamiltonian Path (NP-Complete); 2-SAT (P) vs 3-SAT (NP-Complete).</li><li>Shortest Simple Path tak-negatif (P, Dijkstra) vs Longest Simple Path pada graf bersiklus (NP-Complete); Min-Cut (P) vs Max-Cut (NP-Complete).</li><li>Spanning Tree (P, Kruskal/Prim) vs Traveling Salesman Problem / Steiner Tree (NP-Complete); Bipartite Matching (P) vs 3-Dimensional Matching (NP-Complete).</li></ul>
<h4>Definisi &amp; notasi</h4><p>Batas traktabilitas graf memisahkan persoalan berstruktur polinomial (Buku 11) dari persoalan optimasi kombinatorial eksponensial (Buku 10).</p>
<h4>Rumus &amp; prosedur</h4><p>Perubahan kecil kendala (misalnya k=2 ke k=3 pada k-Coloring/k-SAT, atau min ke max pada Cut/Path) memindahkan masalah dari P ke NP-Complete.</p>
<h4>Contoh &amp; latihan</h4><p>Seorang insinyur diminta mencari jalur terpanjang tanpa mengulang simpul antar dua gudang. Jika graf berupa DAG (Bab 8.D), masalah selesai dalam O(V+E) via Topological Sort. Namun begitu ada satu siklus positif di graf jalan raya, masalah langsung berubah menjadi NP-Hard (reduksi dari Hamiltonian Path), sehingga untuk N = 500 ia harus memakai heuristik/aproksimasi atau membatasi diri ke DP Bitmask N ≤ 20 (Buku 10). Latihan: Mengapa Longest Path pada DAG polinomial sedangkan pada graf umum NP-Hard?</p>
<h4>Batas Cakupan</h4><p>Fokus: pengenalan batas P vs NP-Complete pada graf; bukti reduksi formal NP-Completeness dibahas di Buku 10.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 16 dengan menjembatani seluruh algoritma polinomial Buku 11 kembali ke ranah eksponensial Buku 10. Sumber: Cormen dkk., Intro. Algorithms Ed. 4 (2022) §34; Kleinberg & Tardos, Algorithm Design (2006) §8.</p>
<h4>Kesalahan umum</h4><p>Mencoba membalik tanda bobot menjadi negatif lalu menjalankan Dijkstra/Bellman-Ford untuk mencari Longest Simple Path pada graf yang memiliki siklus.</p>
</details>
</details>
<details>
<summary><h2>Bab 17: Rekayasa Performa, Struktur Memori, & Pengujian Graf</h2></summary>
<p><strong>Catatan:</strong> Mengoptimalkan tata letak memori ramah cache (CSR), mencegah bug klasik graf, dan memverifikasi kode lewat stress-testing.</p>
<details>
<summary><h3>A. Struktur Memori Ramah Cache: Compressed Sparse Row (CSR) vs Vector vs Matrix</h3></summary>
<p><strong>Catatan:</strong> Mengganti array-of-vectors dinamis dengan CSR satu array datar kontinu untuk memangkas cache miss pada graf statis besar.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu membangun representasi Compressed Sparse Row (CSR) dalam O(V + E) dan membandingkan jejak memorinya dengan std::vector.</p>
<h4>Poin bahasan</h4><ul><li>Array-of-vectors (vector&lt;vector&lt;int&gt;&gt;) menyebar alokasi heap tiap simpul dan memicu banyak pointer chasing serta cache miss.</li><li>CSR menyimpan seluruh tetangga dalam satu array datar adj[E] dan batas indeks tiap simpul dalam head[V + 1] (prefix sum derajat).</li><li>Selain menghemat ~50–70% memori objek, CSR mempercepat BFS/DFS/Dijkstra pada graf jutaan simpul karena akses sekuensial ramah L1/L2 cache.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Compressed Sparse Row (CSR) adalah format penyimpanan graf statis terkompresi menggunakan dua array kontinu: offset simpul dan daftar sisi datar.</p>
<h4>Rumus &amp; prosedur</h4><p>Tetangga simpul u berada pada rentang adj[head[u] .. head[u + 1] - 1]; total memori 4(V + 1) + 4E byte (32-bit int).</p>
<h4>Contoh &amp; latihan</h4><p>Graf berarah 3 simpul dengan sisi 0→1, 0→2, 2→1 memiliki derajat keluar [2, 0, 1]. Prefix sum menghasilkan head = [0, 2, 2, 3] dan array datar adj = [1, 2, 1]. Tetangga simpul 0 dibaca langsung di adj[0..1] = [1, 2], simpul 1 di adj[2..1] (kosong), dan simpul 2 di adj[2..2] = [1]. Untuk 10^6 simpul dan 10^7 sisi, CSR hanya butuh ~44 MB dibanding &gt; 120 MB pada jutaan vector terpisah! Latihan: Apa kekurangan utama CSR bila graf sering menerima sisi baru secara dinamis?</p>
<h4>Batas Cakupan</h4><p>Fokus: konstruksi CSR dua-lintasan (two-pass prefix sum) untuk graf statis; struktur graf dinamis GPU di luar cakupan.</p>
<h4>Keterkaitan</h4><p>Menyempurnakan pembahasan representasi dasar di Bab 1.B untuk kebutuhan skala produksi 17.E. Sumber: Kepner & Gilbert, Graph Algorithms in the Language of Linear Algebra (2011) §2; Cormen dkk., Intro. Algorithms Ed. 4 (2022) §20.1.</p>
<h4>Kesalahan umum</h4><p>Mengalokasikan head berukuran V alih-alih V + 1 sehingga akses batas akhir head[u + 1] pada simpul terakhir keluar batas array.</p>
</details>
<details>
<summary><h3>B. Jebakan Implementasi: Multi-Edge, Self-Loop, Graf Tak Terhubung, & Overflow 64-Bit</h3></summary>
<p><strong>Catatan:</strong> Mengaudit empat sumber bug paling sering muncul pada implementasi algoritma graf di produksi maupun kompetisi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu mengidentifikasi dan menulis pertahanan kode terhadap multi-edge, self-loop, komponen terputus, dan integer overflow.</p>
<h4>Poin bahasan</h4><ul><li>Graf tak terhubung: selalu iterasi for v in 0..V-1 saat menjalankan DFS, BFS komponen, SCC, atau Topological Sort.</li><li>Multi-edge & self-loop: pada Adjacency Matrix, selalu ambil min(A[u][v], w) dan set A[u][u] = 0 agar sisi sejajar terberat tidak menimpa yang teringan.</li><li>Overflow 64-bit: jumlah bobot lintasan hingga 10^5 × 10^9 = 10^14 melampaui batas 32-bit (2×10^9); gunakan tipe 64-bit dan INF ≈ 4×10^18 (bukan LLONG_MAX agar INF + w tidak wrap-around).</li></ul>
<h4>Definisi &amp; notasi</h4><p>Defensive graph coding adalah praktik memvalidasi asumsi masukan (konektivitas, kesederhanaan graf, dan rentang aritmetika) sebelum memproses graf.</p>
<h4>Rumus &amp; prosedur</h4><p>Batas aman penjumlahan INF: pilih INF ≤ (2^63 - 1) / 2 - W_max (misal 10^18 atau 4×10^18) dan cek dist[u] &lt; INF sebelum relaksasi.</p>
<h4>Contoh &amp; latihan</h4><p>Pada Floyd-Warshall dengan bobot negatif -5 dan INF = INT_MAX (2.147.483.647), kondisi d[i][k] + d[k][j] jika tidak dicek != INF akan menghasilkan 2.147.483.647 + (-5) dan masih besar, tetapi dua kali INF menjadi -2 (overflow negatif!) yang merusak seluruh tabel jarak. Memakai long long (64-bit) dengan INF = 10^15 serta guard if (d[i][k] &lt; INF && d[k][j] &lt; INF) menghilangkan bug ini sepenuhnya. Latihan: Apa dampak self-loop berbobot negatif pada Bellman-Ford?</p>
<h4>Batas Cakupan</h4><p>Fokus: pencegahan bug numerik dan topologi masukan; sanitasi parser file masukan di luar cakupan.</p>
<h4>Keterkaitan</h4><p>Menyintesis catatan kesalahan umum dari Bab 1–16 menjadi daftar periksa defensif sebelum benchmarking. Sumber: Laaksonen, Competitive Programmer's Handbook (2018) §11–§13; Skiena, Algorithm Design Manual Ed. 3 (2020) §7.</p>
<h4>Kesalahan umum</h4><p>Menggunakan 0x3f3f3f3f (10^9) sebagai INF pada graf ber-bobot 10^9 per sisi sehingga panjang jalur valid 2×10^9 dianggap melampaui tak hingga.</p>
</details>
<details>
<summary><h3>C. Mengatasi Stack Overflow pada Graf Dalam (N = 10^6): DFS Iteratif & Simulasi Frame</h3></summary>
<p><strong>Catatan:</strong> Mengganti rekursi sistem dengan stack eksplisit agar graf jalur (bamboo) 10^6 simpul tidak memicu segmentation fault.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu mengonversi DFS rekursif (termasuk post-order tin/tout untuk Tarjan/Hierholzer) menjadi DFS iteratif aman stack.</p>
<h4>Poin bahasan</h4><ul><li>Batas stack sistem bawaan (sering 1–8 MB) hanya menampung ~10^4–10^5 pemanggilan rekursif DFS sebelum crash (Stack Overflow).</li><li>Untuk DFS pre-order sederhana, cukup simpan (simpul) di stack eksplisit; namun untuk post-order (Topological Sort, Euler Tour, Tarjan), simpan (simpul, indeks_tetangga) atau penanda fase masuk/keluar.</li><li>Menyimpan frame {u, edge_idx} di stack heap memungkinkan kedalaman 10^6 tanpa batas stack OS dan tanpa duplikasi fungsi.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Simulasi frame DFS iteratif memindahkan tumpukan aktivasi fungsi dari call-stack OS ke struktur std::vector/list di memori heap.</p>
<h4>Rumus &amp; prosedur</h4><p>Kedalaman maksimum graf rantai = V; ruang call-stack ≈ 64·V byte (64 MB untuk V=10^6), sedangkan stack frame {u, ptr} hanya ~8·V byte (8 MB).</p>
<h4>Contoh &amp; latihan</h4><p>Graf garis 1–2–3–...–10^6 memiliki kedalaman rekursi 1.000.000. Pada Python (batas rekursi bawaan 1.000) atau sistem berbatas stack 8 MB, DFS rekursif langsung crash. Dengan stack eksplisit menyimpan pasangan [u, idx] di heap: saat idx == 0 catat tin[u]; selama idx &lt; deg(u) majukan idx dan dorong anak; saat idx == deg(u) catat tout[u] dan pop! Semua berjalan mulus dalam ~40 ms. Latihan: Mengapa Python tetap berisiko MemoryError meski sys.setrecursionlimit dinaikkan ke 10^6?</p>
<h4>Batas Cakupan</h4><p>Fokus: konversi DFS rekursif ke iteratif berbasis frame; optimasi tail-call di kompiler tidak membantu DFS bercabang dua atau lebih.</p>
<h4>Keterkaitan</h4><p>Mengamankan implementasi DFS (Bab 3), Tarjan (Bab 5), Hierholzer (Bab 11.B), dan Euler Tour (Bab 14.B) pada skala 10^6. Sumber: Sedgewick & Wayne, Algorithms Ed. 4 (2011) §4.1; Cormen dkk., Intro. Algorithms Ed. 4 (2022) §20.3.</p>
<h4>Kesalahan umum</h4><p>Mendorong semua tetangga ke stack eksplisit sekaligus saat mengonversi DFS post-order tanpa fase keluar sehingga urutan tout[u] dan low[u] Tarjan menjadi kacau.</p>
</details>
<details>
<summary><h3>D. Stress-Testing Algoritma Graf dengan Generator Acak (Tree, DAG, Sparse, Dense)</h3></summary>
<p><strong>Catatan:</strong> Membangun penguji otomatis yang membangkitkan graf acak terstruktur dan membandingkan solusi cepat melawan brute-force.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu membuat generator graf acak (Prufer/random parent untuk Tree, permutasi acak untuk DAG) untuk stress-testing.</p>
<h4>Poin bahasan</h4><ul><li>Tree acak mudah dibangkitkan dengan memilih parent p[i] ∈ [0, i-1] atau lewat kode Prüfer (distribusi seragam atas semua pohon berlabel).</li><li>DAG acak dibentuk dengan mengacak permutasi simpul lalu hanya mengizinkan sisi dari indeks lebih kecil ke lebih besar.</li><li>Jalankan ratusan ribu kasus uji kecil (V ≤ 10) membandingkan algoritma cepat (misalnya Dinic/Johnson) melawan brute-force/Bellman-Ford untuk menemukan edge-case tersembunyi.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Stress-testing adalah pengujian diferensial otomatis antara implementasi berkinerja tinggi dan implementasi naif yang dijamin benar pada masukan kecil.</p>
<h4>Rumus &amp; prosedur</h4><p>Kode Prüfer berpanjang V - 2 berkorespondensi 1-ke-1 dengan tepat V^{V-2} pohon berlabel (Teorema Cayley).</p>
<h4>Contoh &amp; latihan</h4><p>Saat menguji algoritma Johnson (Bab 9.D), bangkitkan 10.000 graf acak V=6, E=10 berbobot [-5..10] tanpa siklus negatif, lalu bandingkan seluruh matriks jarak Johnson melawan Floyd-Warshall 3-baris. Jika di kasus ke-412 muncul selisih pada d[2][5], kita langsung mendapat graf kecil 6 simpul untuk di-debug dalam hitungan detik! Latihan: Mengapa generator p[i] = rand() % i menghasilkan pohon berdiameter jauh lebih pendek daripada kode Prüfer?</p>
<h4>Batas Cakupan</h4><p>Fokus: desain generator graf acak dan differential testing; fuzzing berbasis cakupan cabang (libFuzzer) di luar cakupan.</p>
<h4>Keterkaitan</h4><p>Menyediakan jaring pengaman kebenaran sebelum melakukan profiling performa di 17.E. Sumber: Laaksonen, Competitive Programmer's Handbook (2018) §1; Skiena, Algorithm Design Manual Ed. 3 (2020) §7.</p>
<h4>Kesalahan umum</h4><p>Hanya menguji algoritma pada graf acak seragam sehingga kasus ekstrem seperti graf garis (bamboo), bintang (star), atau graf anti-SPFA tidak pernah teruji.</p>
</details>
<details>
<summary><h3>E. Benchmarking & Profiling Empiris Kompleksitas Jarang vs Padat</h3></summary>
<p><strong>Catatan:</strong> Mengukur waktu eksekusi nyata berbagai algoritma graf pada spektrum kepadatan E = 2V hingga E = V(V-1)/2.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu merancang eksperimen benchmark yang memvalidasi titik potong empiris antara varian jarang dan padat.</p>
<h4>Poin bahasan</h4><ul><li>Notasi O-besar menyembunyikan konstanta tersembunyi seperti alokasi heap, branch misprediction, dan cache miss.</li><li>Pada graf padat V = 2.000, E = 2×10^6, ukur secara empiris Prim/Dijkstra O(V^2) (tanpa heap) vs versi Binary Heap dan Kruskal.</li><li>Gunakan ukuran masukan bertingkat (10^3, 10^4, 10^5) dan isolasi waktu baca I/O dari waktu algoritma murni.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Profiling empiris graf mengukur waktu CPU dan alokasi memori nyata untuk memetakan ambang batas pergantian algoritma pada perangkat keras target.</p>
<h4>Rumus &amp; prosedur</h4><p>Titik potong empiris Heap vs Dense O(V^2): terjadi sekitar E ≈ V^2 / log2(V) (secara praktis lebih awal karena konstanta cache array datar lebih kecil).</p>
<h4>Contoh &amp; latihan</h4><p>Benchmark 1.000 simpul dengan E bertambah dari 2.000 ke 499.500: pada E = 5.000, Dijkstra Heap (~0,4 ms) mengalahkan Dijkstra Array (~1,2 ms); namun saat E melewati ~80.000, Dijkstra Array datar tetap konstan ~1,2 ms sementara Dijkstra Heap melonjak melewati ~4 ms karena ratusan ribu operasi push heap! Latihan: Mengapa waktu I/O membaca 10^6 sisi sering lebih lama daripada menjalankan BFS itu sendiri?</p>
<h4>Batas Cakupan</h4><p>Fokus: metodologi pengukuran empiris algoritma graf; optimasi instruksi SIMD tingkat rendah di luar cakupan.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 17 dengan validasi empiris atas analisis teoritis di Bab 1, 7, 9, dan 10. Sumber: Skiena, Algorithm Design Manual Ed. 3 (2020) §7–§8; Cormen dkk., Intro. Algorithms Ed. 4 (2022) §22.</p>
<h4>Kesalahan umum</h4><p>Menyimpulkan algoritma X lebih cepat hanya dari 1 ukuran graf kecil atau mencampurkan waktu parsing teks input ke dalam pengukuran inti.</p>
</details>
</details>
<details>
<summary><h2>Bab 18: Peta Jalan Pemilihan Algoritma Graf & Sintesis Rumpun</h2></summary>
<p><strong>Catatan:</strong> Merangkum seluruh algoritma Buku 11 dalam pohon keputusan praktis, tabel kompleksitas, serta sintesis lintas buku 06–11 dan 22–23.</p>
<details>
<summary><h3>A. Pohon Keputusan Pemilihan Algoritma Lintasan Terpendek</h3></summary>
<p><strong>Catatan:</strong> Menyediakan alur tanya-jawab deterministik untuk memilih BFS, 0-1 BFS, Dijkstra, Bellman-Ford, DAG, Floyd-Warshall, atau Johnson.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu menentukan algoritma lintasan terpendek paling tepat dalam &lt; 30 detik berdasarkan spesifikasi masalah.</p>
<h4>Poin bahasan</h4><ul><li>Single-Source: bobot semua 1 → BFS O(V+E); bobot {0,1} → 0-1 BFS O(V+E); DAG → Toposort O(V+E).</li><li>Single-Source berbobot umum: semua w ≥ 0 → Dijkstra Heap (jarang) atau Dense O(V^2) (padat); ada w &lt; 0 → Bellman-Ford O(VE).</li><li>All-Pairs: V ≤ 500 atau padat → Floyd-Warshall O(V^3); V besar & jarang & w ≥ 0 → V×Dijkstra; V besar & jarang & ada w &lt; 0 → Johnson.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Pohon keputusan lintasan terpendek adalah panduan cabang biner berdasarkan jumlah sumber, topologi DAG, kepadatan E, dan tanda bobot.</p>
<h4>Rumus &amp; prosedur</h4><p>Aturan cepat: selalu cek apakah graf berupa Pohon/DAG atau bobotnya seragam sebelum langsung memakai Dijkstra atau Bellman-Ford.</p>
<h4>Contoh &amp; latihan</h4><p>Kasus: diberikan peta 100.000 persimpangan dan 150.000 jalan satu arah dengan tarif tol positif dan beberapa subsidi (negatif), ditanya jarak termurah dari satu titik s ke seluruh simpul, dan dijamin jalan selalu menurun ketinggiannya (tak mungkin bersiklus). Karena graf merupakan DAG, kita langsung melompati Dijkstra (salah pada bobot negatif!) dan Bellman-Ford (O(10^5 × 1,5×10^5) = TLE!), lalu memilih DAG Shortest Path O(V+E) yang selesai dalam 15 ms! Latihan: Algoritma apa yang dipilih jika graf punya siklus, w ∈ {0, 1}, dan ditanya jarak antar semua pasang untuk V = 300?</p>
<h4>Batas Cakupan</h4><p>Fokus: sintesis pemilihan seluruh algoritma Bab 2, 4, 7, 8, 9, dan 15; kueri dinamis peta jutaan simpul mengacu ke Bab 15.</p>
<h4>Keterkaitan</h4><p>Merangkum seluruh alur Shortest Path dari Bab 2–9 dan 15 sebelum melengkapi pohon keputusan aliran/konektivitas di 18.B. Sumber: Cormen dkk., Intro. Algorithms Ed. 4 (2022) §22–§23; Laaksonen, Competitive Programmer's Handbook (2018) §13.</p>
<h4>Kesalahan umum</h4><p>Memakai Bellman-Ford pada graf asiklik (DAG) 10^5 simpul hanya karena melihat ada bobot negatif, padahal DAG Shortest Path berjalan linier O(V+E).</p>
</details>
<details>
<summary><h3>B. Pohon Keputusan Konektivitas, MST, Eulerian, & Aliran</h3></summary>
<p><strong>Catatan:</strong> Memetakan masalah struktur graf non-jarak ke DFS/Tarjan, Kruskal/Prim, Hierholzer, atau Dinic/Kuhn.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu memetakan persoalan konektivitas, pohon rentang, tur sisi, dan optimasi aliran ke algoritma optimalnya.</p>
<h4>Poin bahasan</h4><ul><li>Konektivitas & siklus: komponen/bipartit → BFS/DFS; jembatan/titik artikulasi/BCC → Tarjan; kelompok saling jangkau berarah → Kosaraju/Tarjan SCC.</li><li>Pohon rentang & tur: MST jarang → Kruskal+DSU; MST padat → Prim O(V^2); lewati tiap sisi sekali → Hierholzer O(V+E).</li><li>Optimasi kapasitas & pemasangan: Max-Flow/Min-Cut → Dinic O(V^2 E); Bipartite Matching → Kuhn (kecil) / Hopcroft-Karp (besar); dengan biaya → MCMF.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Pohon keputusan struktur dan aliran mengelompokkan persoalan graf berdasarkan tujuan optimasi: keterhubungan, penanaman pohon, tur sisi, atau kapasitas.</p>
<h4>Rumus &amp; prosedur</h4><p>Sinyal reduksi Max-Flow/Min-Cut: pembagian dua himpunan (A, B) dengan biaya penalti antar elemen, atau kendala kapasitas/ketergantungan biner.</p>
<h4>Contoh &amp; latihan</h4><p>Sebuah perusahaan ingin memilih proyek yang memberi laba, tetapi beberapa proyek mensyaratkan proyek prasyarat lain yang berbiaya. Alih-alih mencoba 2^N kombinasi (Buku 10), masalah Project Selection ini langsung direduksi menjadi Min-Cut (Bab 12.D) dan diselesaikan dalam milidetik oleh Dinic! Sementara jika diminta menjamin jaringan tetap terhubung bila 1 kabel putus, kita langsung memanggil Tarjan Bridge Finding (Bab 5.B). Latihan: Kapan sebuah persoalan pencocokan jadwal memilih Kuhn dibanding MCMF?</p>
<h4>Batas Cakupan</h4><p>Fokus: pemetaan masalah ke algoritma polinomial Buku 11; masalah NP-Complete dikembalikan ke Buku 10.</p>
<h4>Keterkaitan</h4><p>Menyintesis Bab 3, 5, 6, 10, 11, 12, dan 13 menuju tabel kompleksitas di 18.C. Sumber: Kleinberg & Tardos, Algorithm Design (2006) §7; Skiena, Algorithm Design Manual Ed. 3 (2020) §7–§8.</p>
<h4>Kesalahan umum</h4><p>Mencoba menyelesaikan masalah Min-Cut/Project Selection dengan algoritma rakus lokal padahal hanya Max-Flow Min-Cut yang menjamin keoptimalan global.</p>
</details>
<details>
<summary><h3>C. Matriks Ringkas Kompleksitas Waktu & Ruang Seluruh Algoritma Graf Buku 11</h3></summary>
<p><strong>Catatan:</strong> Menyajikan tabel referensi cepat kompleksitas waktu, ruang, dan prasyarat untuk ke-25+ algoritma inti graf.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu mengecek batas atas ukuran masukan V dan E yang aman dalam batas waktu 1 detik bagi setiap algoritma graf.</p>
<h4>Poin bahasan</h4><ul><li>Kelas Linier O(V + E): BFS, 0-1 BFS, DFS, Kahn/DFS Toposort, Tarjan Bridges/SCC, Kosaraju, Hierholzer, DAG Shortest Path (aman hingga V, E ≈ 10^6).</li><li>Kelas Kuasi-Linier O((V+E) log V): Dijkstra Heap, Prim Heap, Kruskal O(E log E), LCA Binary Lifting (aman hingga ~2–5 × 10^5).</li><li>Kelas Polinomial Tinggi: Bellman-Ford O(VE) (V, E ≤ 5.000), Floyd-Warshall O(V^3) (V ≤ 500), Dinic O(V^2 E) (umum ≤ 1.000, unit/bipartit ≤ 50.000).</li></ul>
<h4>Definisi &amp; notasi</h4><p>Matriks kompleksitas adalah peta referensi batas skala (V, E) berdasarkan anggaran ~10^8 operasi sederhana per detik.</p>
<h4>Rumus &amp; prosedur</h4><p>Aturan 10^8 operasi/detik: O(V+E) → 10^6; O(E log V) → 3×10^5; O(V^2) → 5.000; O(VE) → 5.000; O(V^3) → 500.</p>
<h4>Contoh &amp; latihan</h4><p>Saat menghadapi soal dengan batasan V = 400 dan E = 80.000 yang meminta jarak antar semua pasangan simpul (termasuk bobot negatif): cek matriks → Floyd-Warshall O(V^3) = 400^3 = 6,4×10^7 operasi (&lt; 1 detik!), sementara V × Bellman-Ford = 400 × 400 × 80.000 = 1,28×10^10 (TLE!). Latihan: Jika batasan V = 10^5 dan E = 2×10^5, kelas kompleksitas mana saja yang pasti TLE?</p>
<h4>Batas Cakupan</h4><p>Fokus: referensi cepat kompleksitas teoretis dan batas empiris 1 detik; konstanta bahasa pemrograman (C++ vs Python) ikut memengaruhi faktor 5–10x.</p>
<h4>Keterkaitan</h4><p>Menyediakan lembar contekan komprehensif atas seluruh materi Bab 1–17 untuk persiapan wawancara dan kompetisi di 18.E. Sumber: Laaksonen, Competitive Programmer's Handbook (2018) §1; Cormen dkk., Intro. Algorithms Ed. 4 (2022) §20–§24.</p>
<h4>Kesalahan umum</h4><p>Mengabaikan faktor log V atau kepadatan E = V^2 pada graf lengkap sehingga mengira O(E log V) aman untuk V = 10^4 dan E = 5×10^7.</p>
</details>
<details>
<summary><h3>D. Sintesis Lintas Rumpun Desain dan Analisis Algoritma (Buku 06–11)</h3></summary>
<p><strong>Catatan:</strong> Merajut enam buku dalam rumpun Desain dan Analisis Algoritma menjadi satu kerangka berpikir algoritmik yang utuh.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu melihat bagaimana teknik analisis asimtotik, D&C, DP, rakus, dan backtracking saling menopang di dalam algoritma graf.</p>
<h4>Poin bahasan</h4><ul><li>Buku 06 (Asimtotik & Matriks): menyediakan analisis kompleksitas O(α(V)), eksponensiasi matriks (min, +), dan batas rekurensi.</li><li>Buku 07 (Divide & Conquer) & Buku 08 (DP): melahirkan D&C Offline Dynamic Connectivity, Floyd-Warshall, Bellman-Ford, serta Tree DP / DAG DP.</li><li>Buku 09 (Rakus) & Buku 10 (Backtracking/NP): memberi bukti Cut/Cycle Property untuk Kruskal/Prim/Dijkstra serta batas NP-Complete bagi Hamiltonian/TSP.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Sintesis rumpun menyatukan paradigma umum perancangan algoritma (Buku 06–10) dengan domain relasional graf berstruktur kompleks (Buku 11).</p>
<h4>Rumus &amp; prosedur</h4><p>Paradigma → Wujud Graf: D&C → Rollback DSU; DP → Bellman-Ford/FW/Tree DP; Greedy → Dijkstra/Kruskal/Prim; NP-Complete → Hamiltonian/3-SAT.</p>
<h4>Contoh &amp; latihan</h4><p>Sebuah masalah optimasi jaringan kota sering menuntut gabungan lintas buku: kurangi ukuran peta dengan SCC (Buku 11 Bab 5) membentuk DAG, cari jarak antar gerbang dengan Floyd-Warshall (DP Buku 08 + Bab 9), lalu pilih subset gerbang optimal berukuran K ≤ 15 dengan DP Bitmask / Branch-and-Bound (Buku 10). Latihan: Sebutkan dua paradigma dari Buku 06–10 yang berpadu di dalam algoritma Johnson (Bab 9.D)!</p>
<h4>Batas Cakupan</h4><p>Fokus: integrasi konseptual Buku 06–11 sebagai penutup rumpun Desain dan Analisis Algoritma.</p>
<h4>Keterkaitan</h4><p>Menyatukan keseluruhan seri Buku 06–11 sekaligus menyiapkan transisi ke rumpun berikutnya di 18.E. Sumber: Cormen dkk., Intro. Algorithms Ed. 4 (2022) §1–§24; Kleinberg & Tardos, Algorithm Design (2006) §1–§8.</p>
<h4>Kesalahan umum</h4><p>Memandang algoritma graf sebagai hafalan resep terpisah alih-alih perwujudan paradigma DP, Greedy, dan D&C pada struktur relasi (V, E).</p>
</details>
<details>
<summary><h3>E. Jembatan menuju Rumpun Berikutnya: Soal Wawancara Teknis & Kompetisi Pemrograman (Buku 22–23)</h3></summary>
<p><strong>Catatan:</strong> Memetakan penerapan seluruh fondasi graf Buku 11 ke dalam pola soal wawancara kerja teknologi (FAANG) dan kontes pemrograman (ICPC/IOI).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu mengenali pola tersembunyi graf dalam soal cerita wawancara teknis maupun kontes pemrograman.</p>
<h4>Poin bahasan</h4><ul><li>Banyak soal wawancara teknis menyamarkan graf sebagai matriks grid (pulau, labirin), daftar kata (Word Ladder), atau urutan prasyarat (Course Schedule).</li><li>Kompetisi pemrograman (Buku 22–23) memadukan teknik Buku 11 seperti State-Space Dijkstra, HLD, 2-SAT, dan Dinic dengan trik pengkodean cepat.</li><li>Langkah baku menyelesaikan soal cerita: identifikasi apa yang menjadi simpul (state), apa yang menjadi sisi (transisi), dan pilih algoritma dari pohon keputusan 18.A–18.B.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Pemodelan graf implisit adalah keterampilan menerjemahkan persoalan non-graf (teks, jadwal, kisi, permainan) menjadi graf (V, E) berstruktur jelas.</p>
<h4>Rumus &amp; prosedur</h4><p>Alur baku: State → Simpul; Transisi/Kendala → Sisi; Pertanyaan → Shortest Path / Toposort / SCC / Matching / Max-Flow.</p>
<h4>Contoh &amp; latihan</h4><p>Soal wawancara 'Word Ladder' meminta jumlah perubahan 1 huruf minimum dari 'hit' ke 'cog' lewat kamus 5.000 kata. Dengan memodelkan setiap kata sebagai simpul dan perbedaan 1 huruf sebagai sisi tak-berbobot, soal langsung terpecahkan oleh BFS (atau Bidirectional BFS Bab 15.B)! Sementara soal 'Alien Dictionary' memetakan perbandingan huruf berurutan menjadi sisi berarah dan menyelesaikannya lewat Topological Sort (Bab 4). Latihan: Bagaimana memodelkan soal pembagian kelompok tim dengan daftar pasangan musuh menjadi pengecekan graf bipartit?</p>
<h4>Batas Cakupan</h4><p>Fokus: transisi pemodelan soal cerita dan jembatan ke Buku 22–23; pembahasan bank soal wawancara dan kontes penuh berada di rumpun berikutnya.</p>
<h4>Keterkaitan</h4><p>Menutup Blueprint Buku 11 dan mengantar estafet langsung menuju Rumpun Soal Wawancara Teknis dan Kompetisi Pemrograman (Buku 22–23). Sumber: Laaksonen, Competitive Programmer's Handbook (2018) §1–§20; McDowell, Cracking the Coding Interview Ed. 6 (2015) §4.</p>
<h4>Kesalahan umum</h4><p>Langsung menulis simulasi brute-force pada soal grid atau transformasi string tanpa menyadari bahwa masalah tersebut adalah graf implisit yang selesai oleh BFS/Dijkstra/Toposort.</p>
</details>
</details>
