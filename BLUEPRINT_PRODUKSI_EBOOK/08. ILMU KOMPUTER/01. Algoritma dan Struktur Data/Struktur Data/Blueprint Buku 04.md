<h1>Tree: BST, AVL, dan Red-Black Tree</h1>

<h2>Daftar Bab Buku 04</h2>

<p><strong>Batas Cakupan:</strong> Tree (BST, AVL, red-black, B-tree sekilas, trie sekilas); traversal (inorder, preorder, postorder, level-order); aplikasi (database index, autocomplete). TIDAK membahas graph (dibahas di Buku 11, rumpun Desain dan Analisis Algoritma (Graph Algorithms: BFS, DFS, dan Dijkstra))</p>


<details>
<summary><h2>Bab 1: Peta Konsep Tree, Terminologi, dan Representasi Memori</h2></summary>
<p><strong>Catatan:</strong> Bab pembuka ini menetapkan terminologi baku, posisi Buku 04 terhadap Buku 03 dan 11, batas matematis tinggi pohon, tipe Binary Tree, serta representasi memorinya.</p>
<details>
<summary><h3>A. Pengertian Tree Berakar dan Terminologi Dasar</h3></summary>
<p><strong>Catatan:</strong> Memahami kosakata baku struktur hierarkis sebelum memasuki algoritma pencarian.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mendefinisikan pohon berakar (rooted tree) beserta atribut setiap simpul: root, parent, child, sibling, leaf, depth, dan height.</p>
<h4>Poin bahasan</h4>
<ul><li>Definisi pohon berakar T dengan tepat satu akar (root) dan relasi parent-child asiklik.</li><li>Perbedaan simpul internal (memiliki ≥ 1 anak) dan daun/leaf (0 anak).</li><li>Perbedaan depth (jarak dari akar ke simpul) vs height (jarak terpanjang dari simpul ke daun).</li><li>Definisi subtree T_u yang berakar di simpul u.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Pohon berakar T = (V, E) adalah himpunan simpul V dengan satu simpul khusus r (root) di mana setiap simpul v ≠ r memiliki tepat satu parent, membentuk tepat satu lintasan unik dari r ke v. Depth(r) = 0; untuk v anak u, depth(v) = depth(u) + 1. Height(leaf) = 0, dan height(T) = height(r).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Height(u) = 0 jika u daun; selain itu height(u) = 1 + max_{c ∈ children(u)} height(c). Tinggi pohon kosong konvensinya −1, dan pohon 1 simpul memiliki tinggi 0.</p>
<h4>Contoh &amp; latihan</h4>
<p>Misal pohon berakar R dengan anak A dan B; A punya anak C dan D; C punya anak E. Maka depth(R)=0, depth(A)=1, depth(E)=3. Daunnya adalah B, D, E (height=0). Height(C)=1, height(A)=2, height(R)=3. Latihan: Hitung depth dan height setiap simpul pada pohon: akar P beranak Q dan S; Q beranak T; S beranak U dan V; V beranak W.</p>
<h4>Batas Cakupan</h4>
<p>Terbatas pada pohon berakar terurut/tak-berarah asiklik; pembahasan graf umum dan siklus berada di Buku 11.</p>
<h4>Keterkaitan</h4>
<p>Menjadi fondasi kosakata seluruh Bab 1–18 Buku 04 dan membedakan model hierarkis dari kamus datar Buku 03. Rujukan: Cormen dkk., Introduction to Algorithms, Edisi ke-4 (2022), §10.4; Goodrich dkk., Data Structures and Algorithms in Java, Edisi ke-6 (2014), §8.1.</p>
<h4>Kesalahan umum</h4>
<p>Menukar definisi depth dan height; ingat bahwa depth diukur turun dari root, sedangkan height diukur naik dari daun terdalam.</p>
</details>
<details>
<summary><h3>B. Posisi Buku 04: Batas Terhadap Graph (Buku 11) dan Sinergi dengan Hash Table (Buku 03)</h3></summary>
<p><strong>Catatan:</strong> Menempatkan struktur Tree di peta rumpun Struktur Data.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membedakan pohon berakar dari graf umum (Buku 11) serta memahami mengapa Tree melengkapi Hash Table (Buku 03).</p>
<h4>Poin bahasan</h4>
<ul><li>Tree adalah graf terhubung asiklik khusus dengan N simpul dan tepat N − 1 sisi.</li><li>Hash Table (Buku 03) memberi point lookup O(1) rata-rata, tetapi tidak menjaga keterurutan kunci.</li><li>Search Tree (Buku 04) menjaga urutan kunci untuk range query [a, b], predecessor, dan min/max dalam O(log n).</li><li>Batas cakupan tegas: TIDAK membahas algoritma graf seperti Dijkstra, MST, atau graf bersiklus (Buku 11).</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Dalam taksonomi struktur data, Search Tree menjaga himpunan dinamis terurut total atas kunci, memungkinkan pencarian kesetaraan, pencarian rentang, dan urutan terurut tanpa mengorbankan dinamisme insert/delete.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Perbandingan kompleksitas: Hash Table [Exact: O(1) avg, Range/Order: O(n)]; Balanced Search Tree [Exact: O(log n) worst-case, Range: O(log n + k), Min/Max: O(log n)].</p>
<h4>Contoh &amp; latihan</h4>
<p>Jika aplikasi menyimpan 1.000.000 timestamp transaksi: Hash Table cepat untuk cek ID eksak, namun butuh O(n) untuk kueri 'ambil transaksi antara 09:00 dan 09:05'. Balanced Tree menjawab kueri rentang k = 200 baris hanya dalam ~20 langkah ke akar + 200 langkah inorder. Latihan: Tentukan apakah masing-masing kasus cocok memakai Hash Table (Buku 03), Tree (Buku 04), atau Graph (Buku 11): (1) jaringan rute penerbangan antarkota, (2) indeks rentang harga e-commerce, (3) cache token sesi UUID.</p>
<h4>Batas Cakupan</h4>
<p>Menegaskan Batas Cakupan Buku 04: tidak membahas graf umum, shortest path, maupun MST (Buku 11).</p>
<h4>Keterkaitan</h4>
<p>Melanjutkan transisi langsung dari Buku 03 Bab 18 Subbab E dan menjadi kerangka komparatif menuju Bab 12 serta Bab 18 Subbab B. Rujukan: Sedgewick &amp; Wayne, Algorithms, Edisi ke-4 (2011), §3.2; Kleppmann, Designing Data-Intensive Applications (2017), Bab 3.</p>
<h4>Kesalahan umum</h4>
<p>Memakai algoritma graf umum seperti deteksi siklus DFS pada struktur Tree yang sudah terjamin asiklik, atau memakai BST untuk masalah rute jaringan bersiklus.</p>
</details>
<details>
<summary><h3>C. Properti Matematis Pohon: Simpul, Sisi, dan Batas Tinggi</h3></summary>
<p><strong>Catatan:</strong> Menghitung hubungan struktural yang mengatur efisiensi pencarian logaritmik.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membuktikan jumlah sisi N − 1 pada pohon dan menurunkan batas bawah serta atas jumlah simpul terhadap tinggi pohon berderajat m.</p>
<h4>Poin bahasan</h4>
<ul><li>Bukti induksi bahwa setiap pohon berakar dengan N ≥ 1 simpul memiliki tepat N − 1 sisi.</li><li>Jumlah simpul maksimum pada pohon berderajat cabang m dan tinggi h: (m^{h+1} − 1) / (m − 1).</li><li>Pada Binary Tree (m = 2): jumlah simpul minimum h + 1, maksimum 2^{h+1} − 1.</li><li>Implikasi batas bawah tinggi: h ≥ ⌈log₂(N + 1)⌉ − 1 untuk Binary Tree.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Pohon m-ary adalah pohon di mana setiap simpul memiliki paling banyak m anak. Pohon m-ary penuh (full) mewajibkan setiap simpul internal memiliki tepat m anak.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk Binary Tree (m = 2) dengan tinggi h dan jumlah simpul N: h + 1 ≤ N ≤ 2^{h+1} − 1, sehingga batas bawah tinggi adalah h ≥ ⌈log₂(N + 1)⌉ − 1. Jumlah daun L pada full binary tree dengan I simpul internal memenuhi L = I + 1.</p>
<h4>Contoh &amp; latihan</h4>
<p>Sebuah Binary Tree berkapasitas N = 1.023 simpul paling sedikit memiliki tinggi h = log₂(1024) − 1 = 9 (ketika terisi sempurna), dan paling tinggi h = 1.022 (ketika miring lurus menjadi rantai). Selisih kinerja pencarian adalah 10 langkah vs 1.023 langkah! Latihan: Hitung tinggi minimum yang mungkin untuk Binary Tree berisi N = 500.000 simpul, serta jumlah maksimum simpul pada 4-ary tree dengan tinggi h = 5.</p>
<h4>Batas Cakupan</h4>
<p>Membahas properti kombinatorial pohon berakar; analisis ekspektasi tinggi BST acak dibahas pada Bab 4 Subbab D.</p>
<h4>Keterkaitan</h4>
<p>Mendasari analisis kompleksitas pencarian O(h) pada Bab 3–4 dan motivasi faktor percabangan tinggi pada B-Tree Bab 10. Rujukan: Goodrich dkk., Data Structures and Algorithms in Java, Edisi ke-6 (2014), §8.1–8.2; Weiss, Data Structures and Algorithm Analysis in C++, Edisi ke-4 (2014), §4.1.</p>
<h4>Kesalahan umum</h4>
<p>Mengira tinggi pohon dengan 1 simpul adalah 1 alih-alih 0, yang menggeser semua rumus 2^{h+1} − 1 menjadi keliru satu tingkat (off-by-one).</p>
</details>
<details>
<summary><h3>D. Jenis Binary Tree: Full, Complete, Perfect, dan Degenerate</h3></summary>
<p><strong>Catatan:</strong> Mengklasifikasikan bentuk-bentuk Binary Tree yang menentukan perilaku memori dan waktu.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membedakan Binary Tree tipe Full, Complete, Perfect, dan Degenerate beserta sifat masing-masing.</p>
<h4>Poin bahasan</h4>
<ul><li>Full (Proper) Binary Tree: setiap simpul punya tepat 0 atau 2 anak.</li><li>Complete Binary Tree: seluruh level penuh kecuali mungkin level terakhir yang terisi rapat dari kiri.</li><li>Perfect Binary Tree: seluruh simpul internal punya 2 anak dan semua daun berada di kedalaman yang sama.</li><li>Degenerate (Skewed) Tree: setiap simpul internal hanya punya 1 anak (setara linked list).</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Binary Tree adalah struktur rekursif di mana setiap simpul memiliki paling banyak dua anak terurut: anak kiri (left) dan anak kanan (right). Klasifikasi bentuknya menentukan apakah pohon dapat dipadatkan ke larik atau terjebak di O(n).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pada Perfect Binary Tree ber-tinggi h: total simpul N = 2^{h+1} − 1, jumlah daun = 2^h (lebih dari separuh total simpul berada di level daun!). Pada Complete Binary Tree ber-N simpul: tinggi selalu ⌊log₂ N⌋.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pohon dengan 7 simpul penuh di level 0 (1), level 1 (2), dan level 2 (4) adalah Perfect, Complete, sekaligus Full. Jika 1 daun paling kanan dihapus (menjadi 6 simpul), pohon tetap Complete namun bukan Perfect dan bukan Full (karena induknya kini punya 1 anak). Latihan: Gambarkan contoh Binary Tree dengan 5 simpul yang memenuhi syarat Full tetapi bukan Complete, serta contoh 5 simpul yang Complete tetapi bukan Full.</p>
<h4>Batas Cakupan</h4>
<p>Terbatas pada taksonomi struktural Binary Tree; penggunaan Complete Binary Tree untuk Heap dibahas pada Buku 05.</p>
<h4>Keterkaitan</h4>
<p>Menyiapkan pembedaan antara pohon miring (Bab 4 Subbab D) dan pohon terimbang tinggi (Bab 5–8), serta menjadi jembatan awal ke Buku 05. Rujukan: Goodrich dkk., Data Structures and Algorithms in Java, Edisi ke-6 (2014), §8.2; Cormen dkk., Introduction to Algorithms, Edisi ke-4 (2022), §10.4.</p>
<h4>Kesalahan umum</h4>
<p>Menyamakan istilah Complete Binary Tree dengan Full Binary Tree; Complete mengizinkan tepat satu simpul hanya punya anak kiri di level kedua terbawah.</p>
</details>
<details>
<summary><h3>E. Representasi Memori Tree: Linked Node, Array Implisit, dan First-Child/Next-Sibling</h3></summary>
<p><strong>Catatan:</strong> Memilih cara menyimpan simpul dan pointer Tree di RAM secara efisien.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membandingkan representasi memori linked-node, larik implisit, dan first-child/next-sibling untuk Binary maupun General Tree.</p>
<h4>Poin bahasan</h4>
<ul><li>Linked Node Binary Tree: struct berisi key, left, right, dan opsional pointer parent.</li><li>Array Implisit (untuk Complete Binary Tree): anak kiri di 2i + 1, anak kanan di 2i + 2, induk di ⌊(i − 1)/2⌋.</li><li>Mengapa Array Implisit boros memori (hingga 2^n slot) jika dipakai pada BST miring.</li><li>First-Child / Next-Sibling untuk General Tree berjumlah anak tak terbatas dengan tepat 2 pointer per simpul.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Representasi Linked Node mengalokasikan objek simpul di heap dengan pointer eksplisit ke anak; First-Child/Next-Sibling menyandikan pohon berderajat bebas ke dalam struktur biner memakai pointer first_child dan next_sibling.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pada Array Implisit 0-indexed: left(i) = 2i + 1, right(i) = 2i + 2, parent(i) = ⌊(i − 1)/2⌋ untuk i &gt; 0. Pada Linked Node 64-bit tanpa parent pointer: 1 simpul memakan payload + 16 byte pointer (left, right); dengan parent pointer: +8 byte lagi.</p>
<h4>Contoh &amp; latihan</h4>
<p>Jika sebuah General Tree memiliki akar R dengan 3 anak (A, B, C): di representasi First-Child/Next-Sibling, R.first_child = A, A.next_sibling = B, B.next_sibling = C. Hanya butuh 2 pointer per simpul meski jumlah anak bisa mencapai 1.000. Latihan: Nyatakan indeks array 0-based untuk setiap simpul pada Complete Binary Tree [10, 20, 30, 40, 50, 60] dan verifikasi parent dari nilai 50 dan 60.</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada tata letak memori dasar; teknik arena/pool allocator untuk kinerja cache dibahas lebih lanjut pada Bab 15 Subbab A.</p>
<h4>Keterkaitan</h4>
<p>Mendasari implementasi seluruh struktur Tree Bab 2–14 dan analisis cache memori Bab 15. Rujukan: Cormen dkk., Introduction to Algorithms, Edisi ke-4 (2022), §10.4; Goodrich dkk., Data Structures and Algorithms in Java, Edisi ke-6 (2014), §8.3.</p>
<h4>Kesalahan umum</h4>
<p>Memakai representasi array implisit 2i+1 / 2i+2 untuk BST dinamis umum; pohon miring 30 simpul akan meminta alokasi array berukuran 2³⁰ sel kosong.</p>
</details>
</details>

<details>
<summary><h2>Bab 2: Traversal Tree: Preorder, Inorder, Postorder, dan Level-Order</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedah empat cara standar menelusuri setiap simpul pohon beserta implementasi iteratif, kompleksitas ruang, dan rekonstruksi struktur.</p>
<details>
<summary><h3>A. Preorder Traversal (Root–Left–Right): Rekursif, Iteratif, dan Serialisasi</h3></summary>
<p><strong>Catatan:</strong> Mengunjungi akar sebelum menelusuri cabang anak untuk menyalin atau menyerialisasi pohon.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mengimplementasikan Preorder Traversal secara rekursif maupun iteratif memakai Stack eksplisit serta menerapkannya pada serialisasi.</p>
<h4>Poin bahasan</h4>
<ul><li>Urutan kunjungan Preorder: (1) Proses Root, (2) Telusuri Left, (3) Telusuri Right.</li><li>Versi iteratif: dorong root ke Stack; pop u, proses u, dorong u.right dulu lalu u.left.</li><li>Kompleksitas waktu Θ(n) karena tiap simpul dikunjungi tepat satu kali; ruang tambahan Θ(h).</li><li>Aplikasi utama: menyalin struktur pohon persis dan mencetak daftar isi hierarkis.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Preorder Traversal adalah penelusuran Depth-First di mana setiap simpul dikunjungi sebelum seluruh keturunannya. Dalam versi iteratif, anak kanan didorong ke stack sebelum anak kiri agar LIFO memproses anak kiri lebih dahulu.</p>
<h4>Rumus &amp; prosedur</h4>
<p>preorder(u): jika u == NIL return; visit(u); preorder(u.left); preorder(u.right). Waktu T(n) = T(k) + T(n − k − 1) + c = Θ(n). Ruang tumpukan panggilan = O(h).</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada BST dengan akar 8, anak kiri 3 (anak 1, 6), anak kanan 10 (anak kanan 14): urutan Preorder adalah [8, 3, 1, 6, 10, 14]. Jika daftar ini disisipkan berurutan ke BST kosong, terbentuk kembali BST dengan bentuk topologi identik persis! Latihan: Telusuri isi Stack langkah demi langkah pada Preorder iteratif untuk pohon berakar 5 dengan anak kiri 2 (anak 1, 4) dan anak kanan 7.</p>
<h4>Batas Cakupan</h4>
<p>Terbatas pada traversal Preorder pada Binary/General Tree; rekonstruksi dari dua traversal dibahas pada Subbab E.</p>
<h4>Keterkaitan</h4>
<p>Mengawali seri 4 traversal pokok Bab 2 dan digunakan langsung untuk serialisasi hierarki pada Bab 14 Subbab E. Rujukan: Goodrich dkk., Data Structures and Algorithms in Java, Edisi ke-6 (2014), §8.4.1 &amp; §8.4.4; Weiss, Data Structures and Algorithm Analysis in C++, Edisi ke-4 (2014), §4.6.</p>
<h4>Kesalahan umum</h4>
<p>Mendorong anak kiri lebih dulu baru anak kanan ke dalam Stack pada versi iteratif; karena sifat LIFO stack, anak kanan justru diproses sebelum anak kiri.</p>
</details>
<details>
<summary><h3>B. Inorder Traversal (Left–Root–Right): Mengekstrak Urutan Terurut dari BST</h3></summary>
<p><strong>Catatan:</strong> Menghasilkan barisan kunci menaik dari Binary Search Tree dalam waktu linier.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menjelaskan mekanisme Inorder Traversal rekursif maupun iteratif serta membuktikan sifat terurutnya pada BST.</p>
<h4>Poin bahasan</h4>
<ul><li>Urutan kunjungan Inorder: (1) Telusuri Left, (2) Proses Root, (3) Telusuri Right.</li><li>Pada BST valid, Inorder Traversal selalu menghasilkan kunci terurut menaik (non-decreasing) dalam Θ(n).</li><li>Versi iteratif: terus dorong simpul kiri ke Stack hingga NIL, pop &amp; proses, lalu pindah ke u.right.</li><li>Penggunaan untuk mencari elemen ke-k atau mencetak ekspresi aritmetika infiks.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Inorder Traversal mengunjungi seluruh subtree kiri simpul u, lalu memproses u, kemudian mengunjungi seluruh subtree kanan u. Operasi ini terdefinisi secara alami pada Binary Tree.</p>
<h4>Rumus &amp; prosedur</h4>
<p>inorder(u): jika u == NIL return; inorder(u.left); visit(u); inorder(u.right). Kompleksitas waktu Θ(n) karena tiap sisi dilintasi tepat dua kali (turun dan naik); ruang tambahan O(h).</p>
<h4>Contoh &amp; latihan</h4>
<p>Untuk pohon BST akar 8, kiri 3 (anak 1, 6), kanan 10 (anak kanan 14): Inorder turun ke 8 → 3 → 1 (proses 1), kembali ke 3 (proses 3), turun ke 6 (proses 6), kembali ke 8 (proses 8), lalu 10 (proses 10) → 14 (proses 14). Hasil: [1, 3, 6, 8, 10, 14] terurut sempurna. Latihan: Simulasikan Inorder iteratif (tampilkan isi Stack saat tiap push/pop) untuk pohon akar 20, kiri 10 (kanan 15), kanan 30.</p>
<h4>Batas Cakupan</h4>
<p>Membahas Inorder standar dengan ruang O(h); varian Morris Traversal O(1) ruang dibahas di Bab 15 Subbab D.</p>
<h4>Keterkaitan</h4>
<p>Menjadi dasar pembuktian pelestarian urutan saat rotasi pada Bab 5 Subbab B dan validasi BST pada Bab 3 Subbab E. Rujukan: Cormen dkk., Introduction to Algorithms, Edisi ke-4 (2022), §12.1; Goodrich dkk., Data Structures and Algorithms in Java, Edisi ke-6 (2014), §8.4.3.</p>
<h4>Kesalahan umum</h4>
<p>Mencoba mendefinisikan Inorder secara langsung pada General Tree beranak 5 tanpa konversi biner; Inorder hanya bermakna jelas bila ada pemisahan kiri dan kanan.</p>
</details>
<details>
<summary><h3>C. Postorder Traversal (Left–Right–Root): Evaluasi Bawah-ke-Atas dan Cleanup Aman</h3></summary>
<p><strong>Catatan:</strong> Memproses seluruh anak sebelum induk untuk agregasi subtree dan pembebasan memori.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menerapkan Postorder Traversal untuk evaluasi bottom-up (tinggi, ukuran direktori, ekspresi postfix) dan penghapusan pohon.</p>
<h4>Poin bahasan</h4>
<ul><li>Urutan kunjungan Postorder: (1) Telusuri Left, (2) Telusuri Right, (3) Proses Root.</li><li>Sangat ideal untuk komputasi bottom-up karena hasil kedua anak sudah tersedia saat memproses induk.</li><li>Aplikasi wajib: membebaskan memori simpul (free/delete) tanpa meninggalkan dangling pointer.</li><li>Aplikasi sistem: menghitung total ukuran folder, evaluasi Expression Tree, dan konversi ke notasi RPN.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Postorder Traversal menunda pemrosesan simpul u hingga seluruh simpul di subtree kiri maupun subtree kanan u selesai diproses.</p>
<h4>Rumus &amp; prosedur</h4>
<p>postorder(u): jika u == NIL return; postorder(u.left); postorder(u.right); visit(u). Waktu Θ(n), ruang O(h). Pada penghitungan tinggi atau ukuran subtree: val(u) = f(val(u.left), val(u.right)).</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada pohon ekspresi akar '*', kiri '+' (anak '3', '4'), kanan '5': Postorder memproses '3', '4', '+' (hasil 7), lalu '5', terakhir '*' (7 × 5 = 35). Urutan keluaran [3, 4, +, 5, *] adalah Reverse Polish Notation (Postfix) yang langsung dievaluasi dengan 1 Stack. Latihan: Tuliskan urutan Postorder dari pohon ekspresi: akar '/', kiri '-' (anak '10', '2'), kanan '+' (anak '1', '3'), lalu hitung hasilnya.</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada Postorder rekursif dan kegunaannya; detail AST dan Expression Tree dibahas pada Bab 14 Subbab A–B.</p>
<h4>Keterkaitan</h4>
<p>Melengkapi Preorder/Inorder Subbab A–B dan menjadi prosedur wajib untuk penghapusan memori aman pada Bab 15 Subbab E. Rujukan: Goodrich dkk., Data Structures and Algorithms in Java, Edisi ke-6 (2014), §8.4.1 &amp; §8.4.5; Weiss, Data Structures and Algorithm Analysis in C++, Edisi ke-4 (2014), §4.6.</p>
<h4>Kesalahan umum</h4>
<p>Membebaskan (free) simpul induk sebelum membebaskan anak-anaknya (Preorder delete), yang memicu bug use-after-free saat mencoba membaca pointer u.left dan u.right.</p>
</details>
<details>
<summary><h3>D. Level-Order Traversal (Breadth-First pada Tree) dengan Queue</h3></summary>
<p><strong>Catatan:</strong> Menelusuri pohon lapis demi lapis dari akar menuju daun.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mengimplementasikan Level-Order Traversal memakai Queue FIFO serta menganalisis kompleksitas ruang terhadap lebar maksimum pohon.</p>
<h4>Poin bahasan</h4>
<ul><li>Mengunjungi seluruh simpul pada depth d sebelum menyentuh simpul mana pun pada depth d + 1.</li><li>Implementasi memakai Queue: enqueue root; selama queue tak kosong, dequeue u, proses u, lalu enqueue anak-anak u.</li><li>Menandai batas antar-level dengan mencatat len(queue) di awal tiap iterasi level.</li><li>Kompleksitas waktu Θ(n), tetapi kompleksitas ruang adalah O(w) di mana w adalah lebar maksimum pohon (bisa mencapai n/2).</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Level-Order Traversal memindai pohon berdasarkan kedalaman menaik (d = 0, 1, 2, ..., h) dari kiri ke kanan pada tiap tingkat, menggunakan antrean FIFO (Queue).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Waktu eksekusi Θ(n) (tiap simpul di-enqueue dan di-dequeue tepat satu kali). Ruang memori puncak adalah Θ(w), dengan w = max_d |level(d)|. Pada Perfect Binary Tree, level daun memiliki w = (n + 1)/2 = Θ(n), jauh lebih besar dari ruang O(log n) milik DFS traversal!</p>
<h4>Contoh &amp; latihan</h4>
<p>Untuk pohon akar 1, anak (2, 3), di mana 2 beranak (4, 5) dan 3 beranak (6): Queue awal [1] → pop 1, push 2,3 → [2,3] → pop 2, push 4,5 → [3,4,5] → pop 3, push 6 → [4,5,6] → pop 4,5,6. Keluaran per level: [[1], [2, 3], [4, 5, 6]]. Latihan: Jika sebuah Perfect Binary Tree memiliki 1.048.575 simpul (tinggi 19), bandingkan kebutuhan memori puncak (jumlah elemen) antara Inorder DFS Stack dan Level-Order Queue.</p>
<h4>Batas Cakupan</h4>
<p>Membatasi BFS pada struktur Tree asiklik; BFS pada graf umum dengan pelacakan visited dibahas pada Buku 11.</p>
<h4>Keterkaitan</h4>
<p>Melengkapi ketiga traversal DFS pada Subbab A–C dan mendasari serialisasi level-order serta iterasi autocomplete pada Bab 13–14. Rujukan: Goodrich dkk., Data Structures and Algorithms in Java, Edisi ke-6 (2014), §8.4.2; Cormen dkk., Introduction to Algorithms, Edisi ke-4 (2022), §10.4.</p>
<h4>Kesalahan umum</h4>
<p>Mengira Level-Order selalu lebih hemat memori daripada rekursi DFS; pada pohon seimbang berjuta-juta simpul, Queue level-order menyita RAM O(n/2) sedangkan DFS hanya O(log n).</p>
</details>
<details>
<summary><h3>E. Rekonstruksi Binary Tree dari Pasangan Traversal dan Batasannya</h3></summary>
<p><strong>Catatan:</strong> Menentukan kapan suatu pohon dapat dibangun ulang secara unik dari urutan linear.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Merekonstruksi Binary Tree unik dari pasangan (Preorder, Inorder) atau (Postorder, Inorder) serta menjelaskan mengapa (Preorder, Postorder) bersifat ambigu.</p>
<h4>Poin bahasan</h4>
<ul><li>Preorder/Postorder menentukan siapa Root, sedangkan Inorder membelah himpunan Left Subtree vs Right Subtree.</li><li>Algoritma rekursif O(n) dengan memanfaatkan Hash Map indeks Inorder (sinergi Buku 03).</li><li>Mengapa pasangan Preorder + Postorder saja TIDAK unik jika ada simpul beranak satu.</li><li>Pengecualian khusus: BST unik dapat direkonstruksi hanya dari Preorder saja (karena Inorder-nya otomatis = Preorder terurut).</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Untuk himpunan kunci unik, pasangan (Preorder, Inorder) atau (Postorder, Inorder) menentukan secara unik struktur topologi Binary Tree karena posisi akar membelah larik Inorder menjadi subtree kiri dan kanan secara deterministik.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Build(pre, in_start, in_end): ambil root = pre[pre_idx++]; cari pos = in_map[root] dalam O(1); root.left = Build(pre, in_start, pos − 1); root.right = Build(pre, pos + 1, in_end). Dengan Hash Map in_map, kompleksitas turun dari O(n²) menjadi Θ(n).</p>
<h4>Contoh &amp; latihan</h4>
<p>Diberikan Preorder = [3, 9, 20, 15, 7] dan Inorder = [9, 3, 15, 20, 7]. Elemen pertama Preorder adalah 3 (Root). Di Inorder, 3 membelah kiri = [9] dan kanan = [15, 20, 7]. Rekursi pada kanan mengambil 20 sebagai root berikutnya, membelah [15] (kiri) dan [7] (kanan). Latihan: Rekonstruksi Binary Tree dari Postorder = [4, 5, 2, 6, 3, 1] dan Inorder = [4, 2, 5, 1, 3, 6], lalu verifikasi hasilnya dengan mencetak Preorder-nya.</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada kunci unik; jika terdapat duplikat kunci, rekonstruksi tidak lagi unik.</p>
<h4>Keterkaitan</h4>
<p>Menggabungkan keempat traversal Subbab A–D dengan Hash Map O(1) dari Buku 03 untuk mencapai rekonstruksi Θ(n). Rujukan: Goodrich dkk., Data Structures and Algorithms in Java, Edisi ke-6 (2014), §8.4; Weiss, Data Structures and Algorithm Analysis in C++, Edisi ke-4 (2014), §4.6.</p>
<h4>Kesalahan umum</h4>
<p>Mencoba merekonstruksi Binary Tree umum hanya dari Preorder dan Postorder; pohon dengan akar 1 beranak kiri 2 menghasilkan Pre=[1,2], Post=[2,1], yang identik dengan akar 1 beranak kanan 2.</p>
</details>
</details>

<details>
<summary><h2>Bab 3: Binary Search Tree (BST): Invarian dan Operasi Pencarian</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedah invarian dasar BST serta seluruh operasi baca: Search, Min/Max, Successor/Predecessor, Floor/Ceiling, Range Query, dan Validasi BST.</p>
<details>
<summary><h3>A. Properti Invarian Binary Search Tree (BST)</h3></summary>
<p><strong>Catatan:</strong> Mengubah pohon biner biasa menjadi struktur pencarian terurut.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Merumuskan sifat invarian BST dan membedakannya secara tegas dari syarat lokal maupun struktur Heap.</p>
<h4>Poin bahasan</h4>
<ul><li>Invarian global BST: untuk setiap simpul x, seluruh kunci di subtree kiri ≤ x.key ≤ seluruh kunci di subtree kanan.</li><li>Konvensi penanganan kunci duplikat: tolak (set), simpan counter frekuensi, atau taruh konsisten di satu sisi.</li><li>Perbedaan mendasar BST (kiri ≤ induk ≤ kanan) vs Max-Heap (anak ≤ induk, tanpa urutan kiri-kanan).</li><li>Kesetaraan Inorder Traversal terurut dengan validitas invarian BST.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Binary Search Tree (BST) adalah Binary Tree di mana setiap simpul x memenuhi properti BST: jika y berada di subtree kiri x maka y.key ≤ x.key; jika y berada di subtree kanan x maka y.key ≥ x.key (atau ketat &lt; dan &gt; untuk kunci unik).</p>
<h4>Rumus &amp; prosedur</h4>
<p>∀ x ∈ T: (∀ y ∈ x.left: y.key &lt; x.key) ∧ (∀ z ∈ x.right: z.key &gt; x.key). Akibatnya, fungsi Inorder(T) pasti mengeluarkan barisan terurut menaik secara monoton.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada himpunan kunci {5, 10, 15, 20, 25}: jika 15 menjadi akar, 10 (beranak 5) di kiri dan 20 (beranak kanan 25) di kanan adalah BST valid. Namun bila 10 memiliki anak kanan 18, meskipun 18 &gt; 10 secara lokal, 18 &gt; 15 sehingga melanggar invarian global terhadap akar 15. Latihan: Susun dua bentuk BST yang berbeda (keduanya valid) untuk himpunan kunci {2, 4, 6, 8, 10}, masing-masing memiliki tinggi 2 dan tinggi 4.</p>
<h4>Batas Cakupan</h4>
<p>Membahas definisi dan invarian BST dasar; operasi modifikasi (insert/delete) dibahas pada Bab 4.</p>
<h4>Keterkaitan</h4>
<p>Mengaitkan Inorder Traversal Bab 2 Subbab B dengan struktur BST serta menjadi dasar seluruh algoritma pencarian Bab 3–8. Rujukan: Cormen dkk., Introduction to Algorithms, Edisi ke-4 (2022), §12.1; Sedgewick &amp; Wayne, Algorithms, Edisi ke-4 (2011), §3.2.</p>
<h4>Kesalahan umum</h4>
<p>Mengira bahwa aturan BST cukup memeriksa x.left.key &lt; x.key &lt; x.right.key pada masing-masing anak langsung tanpa memperhitungkan seluruh keturunan di dalam subtree.</p>
</details>
<details>
<summary><h3>B. Pencarian (Search), Minimum, dan Maximum pada BST dalam O(h)</h3></summary>
<p><strong>Catatan:</strong> Menelusuri satu lintasan tunggal dari akar menuju target.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mengimplementasikan fungsi Search (rekursif &amp; iteratif), Minimum, dan Maximum pada BST dengan kompleksitas waktu O(h).</p>
<h4>Poin bahasan</h4>
<ul><li>Algoritma Tree-Search(x, k): bandingkan k dengan x.key lalu belok tepat ke satu cabang (kiri atau kanan).</li><li>Keunggulan versi iteratif (O(1) ruang tambahan) dibanding rekursif (O(h) stack frame).</li><li>Tree-Minimum(x): ikuti x.left terus-menerus hingga NIL.</li><li>Tree-Maximum(x): ikuti x.right terus-menerus hingga NIL.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Pencarian pada BST memangkas ruang pencarian secara dikotomis di setiap simpul sepanjang satu lintasan tunggal berpanjang maksimal h + 1 simpul dari akar.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Tree-Search(x, k): selama x ≠ NIL dan k ≠ x.key: jika k &lt; x.key maka x ← x.left; else x ← x.right; return x. Tree-Minimum(x): selama x.left ≠ NIL: x ← x.left; return x. Waktu kasus terburuk ketiga operasi adalah O(h).</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada BST akar 15, kiri 6 (anak 3, 7; 7 beranak kanan 13 → 9), kanan 18 (anak 17, 20): mencari k = 13 menempuh lintasan 15 → 6 → 7 → 13 (4 perbandingan). Minimum berada di ujung paling kiri (15 → 6 → 3 = 3), dan Maximum di ujung paling kanan (15 → 18 → 20 = 20). Latihan: Telusuri lintasan pencarian untuk k = 9 dan k = 14 pada BST di atas, serta tuliskan versi iteratif Tree-Maximum(x).</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada kueri eksak dan ekstremum BST; kueri rentang dibahas pada Subbab D.</p>
<h4>Keterkaitan</h4>
<p>Mengaplikasikan invarian Subbab A dan menjadi komponen wajib pencarian Successor pada Subbab C serta penghapusan pada Bab 4. Rujukan: Cormen dkk., Introduction to Algorithms, Edisi ke-4 (2022), §12.2; Weiss, Data Structures and Algorithm Analysis in C++, Edisi ke-4 (2014), §4.3.</p>
<h4>Kesalahan umum</h4>
<p>Menggunakan rekursi pada BST yang berpotensi miring sedalam 100.000 simpul, yang memicu stack overflow padahal loop while iteratif bekerja dengan ruang O(1).</p>
</details>
<details>
<summary><h3>C. Inorder Successor dan Inorder Predecessor dalam O(h)</h3></summary>
<p><strong>Catatan:</strong> Menemukan tetangga terdekat lebih besar atau lebih kecil di dalam pohon terurut.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Merumuskan dan menelusuri algoritma mencari Inorder Successor dan Predecessor untuk simpul mana pun pada BST.</p>
<h4>Poin bahasan</h4>
<ul><li>Definisi Successor(x): simpul dengan kunci terkecil yang lebih besar dari x.key.</li><li>Kasus 1 (x.right ≠ NIL): Successor(x) adalah Tree-Minimum(x.right).</li><li>Kasus 2 (x.right == NIL): naik ke parent berulang kali hingga x merupakan anak kiri dari parent-nya.</li><li>Simetri Predecessor(x): Tree-Maximum(x.left) atau naik hingga x adalah anak kanan.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Inorder Successor dari simpul x adalah simpul tepat setelah x dalam urutan Inorder Traversal, sedangkan Inorder Predecessor adalah simpul tepat sebelum x.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Tree-Successor(x): jika x.right ≠ NIL return Tree-Minimum(x.right); else y ← x.parent; selama y ≠ NIL dan x == y.right: x ← y; y ← y.parent; return y. Waktu kasus terburuk O(h) karena hanya bergerak ke bawah atau ke atas.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada BST akar 15, kiri 6 (anak 3, 7; 7 beranak kanan 13 → 9), kanan 18 (anak 17, 20): Successor(15) = Minimum(subtree 18) = 17. Successor(13) (tak punya anak kanan): naik ke 7 (13 anak kanan 7, terus), naik ke 6 (7 anak kanan 6, terus), naik ke 15 (6 anak kiri 15, berhenti!) → Successor(13) = 15. Latihan: Tentukan Inorder Successor untuk simpul 9 dan 20, serta Inorder Predecessor untuk simpul 17 dan 6 pada BST di contoh di atas.</p>
<h4>Batas Cakupan</h4>
<p>Membahas pencarian Successor dengan atau tanpa pointer parent (versi tanpa parent melacak kandidat saat turun dari root).</p>
<h4>Keterkaitan</h4>
<p>Menggunakan Tree-Minimum/Maximum Subbab B dan dipakai langsung untuk penghapusan kasus 2-anak pada Bab 4 Subbab C. Rujukan: Cormen dkk., Introduction to Algorithms, Edisi ke-4 (2022), §12.2; Goodrich dkk., Data Structures and Algorithms in Java, Edisi ke-6 (2014), §11.1.</p>
<h4>Kesalahan umum</h4>
<p>Mengira Successor dari simpul tanpa anak kanan selalu merupakan x.parent secara langsung; jika x adalah anak kanan dari parent-nya, parent justru lebih kecil daripada x.</p>
</details>
<details>
<summary><h3>D. Operasi Floor, Ceiling, dan Range Query [L, R] pada BST</h3></summary>
<p><strong>Catatan:</strong> Mengambil seluruh data dalam rentang nilai tanpa memindai satu pohon penuh.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mengimplementasikan operasi Floor, Ceiling, dan Range Query [L, R] yang memangkas cabang tak relevan dalam O(h + k).</p>
<h4>Poin bahasan</h4>
<ul><li>Floor(k): kunci terbesar ≤ k; Ceiling(k): kunci terkecil ≥ k.</li><li>Strategi Range Query [L, R]: hanya telusuri x.left bila x.key &gt; L, dan x.right bila x.key &lt; R.</li><li>Kompleksitas waktu output-sensitive O(h + k) dengan k adalah jumlah kunci yang masuk rentang [L, R].</li><li>Keunggulan mutlak atas Hash Table (O(n) untuk range query).</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Floor(k) pada BST mencari kunci maksimum ≤ k (atau NIL jika semua kunci &gt; k), sedangkan RangeQuery(x, L, R) menelusuri secara Inorder terpotong untuk melaporkan seluruh kunci v dengan L ≤ v ≤ R.</p>
<h4>Rumus &amp; prosedur</h4>
<p>RangeQuery(x, L, R): jika x == NIL return; jika L &lt; x.key: RangeQuery(x.left, L, R); jika L ≤ x.key ≤ R: laporkan x; jika x.key &lt; R: RangeQuery(x.right, L, R). Biaya total adalah O(h + k).</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada BST akar 20, kiri 10 (anak 5, 15), kanan 30 (anak 25, 35): untuk rentang [12, 26], dari 20 cek 12 &lt; 20 → turun ke 10; di 10, 12 &lt; 10 salah jadi cabang 5 DIPANGKAS! Lanjut ke kanan 15 (masuk [12,26]); di kanan 20 masuk, turun ke 30 (30 &gt; 26, cabang 35 DIPANGKAS!), kiri 25 (masuk). Hasil: [15, 20, 25]. Latihan: Telusuri fungsi Floor(18) dan RangeQuery pada BST [20, 10, 30, 5, 15, 25, 35] untuk rentang [6, 16] beserta simpul mana saja yang dipangkas.</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada range query di BST memori utama; optimasi range scan berantai pada disk dibahas pada B+-Tree Bab 10 Subbab E dan Bab 12 Subbab B.</p>
<h4>Keterkaitan</h4>
<p>Memperlihatkan keunggulan utama Search Tree dibanding Hash Table Buku 03 (Bab 1 Subbab B) dan melengkapi operasi kueri dasar Subbab B–C. Rujukan: Sedgewick &amp; Wayne, Algorithms, Edisi ke-4 (2011), §3.2; Goodrich dkk., Data Structures and Algorithms in Java, Edisi ke-6 (2014), §11.1.</p>
<h4>Kesalahan umum</h4>
<p>Melakukan Inorder Traversal penuh O(n) lalu memfilter elemen di antara L dan R, yang membuang-buang waktu mengunjungi jutaan simpul di luar rentang.</p>
</details>
<details>
<summary><h3>E. Validasi Keabsahan BST: Jebakan Cek Lokal vs Rentang Batas [min, max]</h3></summary>
<p><strong>Catatan:</strong> Memastikan integritas struktur BST sebelum menjalankan algoritma lanjutan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menulis algoritma validasi BST yang benar dalam Θ(n) menggunakan propagasi batas rentang (min_bound, max_bound) atau Inorder sebelumnya.</p>
<h4>Poin bahasan</h4>
<ul><li>Mengapa memeriksa hanya (x.left.key &lt; x.key &lt; x.right.key) secara lokal gagal menangkap pelanggaran nenek moyang.</li><li>Metode 1: Propagasi rentang (low, high) ke bawah: anak kiri mewarisi (low, x.key), anak kanan (x.key, high).</li><li>Metode 2: Inorder Traversal sambil menjaga nilai prev dan memastikan prev &lt; curr.key.</li><li>Kasus tepi nilai batas tipe data (INT_MIN / INT_MAX) sehingga lebih aman memakai pointer/Optional daripada konstanta.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Validasi BST memeriksa apakah seluruh simpul dalam Binary Tree T memenuhi invarian BST global. Pengecekan rentang menurunkan batas atas dan batas bawah yang diizinkan di setiap langkah rekursi.</p>
<h4>Rumus &amp; prosedur</h4>
<p>isValidBST(x, min_val, max_val): jika x == NIL return true; jika (min_val ≠ NIL ∧ x.key ≤ min_val) ∨ (max_val ≠ NIL ∧ x.key ≥ max_val) return false; return isValidBST(x.left, min_val, x.key) ∧ isValidBST(x.right, x.key, max_val). Waktu Θ(n), ruang O(h).</p>
<h4>Contoh &amp; latihan</h4>
<p>Pohon: akar 10, anak kiri 5, anak kanan 15 (15 punya anak kiri 6 dan anak kanan 20). Pengecekan lokal melihat 6 &lt; 15 &lt; 20 (tampak sah!). Namun propagasi rentang memberi batas (10, +∞) kepada subtree kanan 15, lalu (10, 15) kepada anak kiri 6; karena 6 ≤ 10, validasi langsung mendeteksi CACAT! Latihan: Tentukan apakah pohon dengan akar 50, anak kiri 30 (kanan 55), anak kanan 70 (kiri 60, kanan 80) adalah BST valid menggunakan tabel rentang (min, max) di tiap simpul.</p>
<h4>Batas Cakupan</h4>
<p>Membahas validasi keabsahan struktur BST polos; verifikasi keseimbangan tinggi AVL/Red-Black dibahas pada Bab 16 Subbab A.</p>
<h4>Keterkaitan</h4>
<p>Menutup Bab 3 dengan menguji langsung invarian Subbab A dan Inorder Bab 2 Subbab B, serta menjadi bagian dari suite pengujian Bab 16. Rujukan: Cormen dkk., Introduction to Algorithms, Edisi ke-4 (2022), §12.1; Goodrich dkk., Data Structures and Algorithms in Java, Edisi ke-6 (2014), §11.1.</p>
<h4>Kesalahan umum</h4>
<p>Menggunakan konstanta integer seperti −2³¹ dan 2³¹ − 1 sebagai sentinel awal lalu menolak simpul sah yang kebetulan bernilai tepat INT_MIN atau INT_MAX.</p>
</details>
</details>

<details>
<summary><h2>Bab 4: Penyisipan, Penghapusan, dan Degradasi Tinggi pada BST</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas modifikasi struktur BST (Insert, Transplant, Delete 3 kasus), degradasi rantai O(n), serta alasan diperlukannya mekanisme penyeimbang diri.</p>
<details>
<summary><h3>A. Penyisipan (Insert) pada BST: Penelusuran Hingga Daun</h3></summary>
<p><strong>Catatan:</strong> Menambah kunci baru ke posisi daun tanpa mengubah susunan simpul lama.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mengimplementasikan penyisipan BST secara iteratif dan rekursif dalam O(h) sambil menjaga invarian urutan.</p>
<h4>Poin bahasan</h4>
<ul><li>Pencarian posisi kosong NIL dengan dua pointer pelacak: x (saat ini) dan y (induk trailing).</li><li>Simpul baru z selalu disisipkan sebagai daun baru (anak kiri atau kanan dari y).</li><li>Kasus khusus pohon kosong (T.root == NIL): z langsung menjadi root.</li><li>Ketergantungan bentuk pohon terhadap urutan kedatangan data.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Tree-Insert(T, z) menelusuri BST dari akar menggunakan perbandingan kunci hingga mencapai posisi NIL, lalu menautkan simpul baru z sebagai anak kiri atau kanan dari simpul terakhir y.</p>
<h4>Rumus &amp; prosedur</h4>
<p>y ← NIL; x ← T.root; selama x ≠ NIL: y ← x; jika z.key &lt; x.key: x ← x.left; else x ← x.right. z.parent ← y; jika y == NIL: T.root ← z; elif z.key &lt; y.key: y.left ← z; else y.right ← z. Kompleksitas O(h).</p>
<h4>Contoh &amp; latihan</h4>
<p>Sisip berurutan [10, 5, 15, 12] ke BST kosong: 10 jadi akar; 5 &lt; 10 → kiri 10; 15 &gt; 10 → kanan 10; 12 &gt; 10 lalu 12 &lt; 15 → kiri 15. Tidak ada simpul lama yang bergeser posisinya. Latihan: Gambarkan BST hasil penyisipan berurutan [8, 3, 10, 1, 6, 14, 4, 7] dan hitung tingginya.</p>
<h4>Batas Cakupan</h4>
<p>Membahas penyisipan BST polos tanpa rotasi penyeimbangan; penyeimbangan dibahas pada Bab 5–8.</p>
<h4>Keterkaitan</h4>
<p>Menggunakan pola penelusuran Bab 3 Subbab B dan menjadi pasangan prosedur penghapusan pada Subbab B–C. Rujukan: Cormen dkk., Introduction to Algorithms, Edisi ke-4 (2022), §12.3; Sedgewick &amp; Wayne, Algorithms, Edisi ke-4 (2011), §3.2.</p>
<h4>Kesalahan umum</h4>
<p>Lupa memperbarui pointer T.root ketika pohon masih kosong atau lupa mengatur z.parent = y pada implementasi yang memakai parent pointer.</p>
</details>
<details>
<summary><h3>B. Penghapusan (Delete) BST Kasus 1 &amp; 2 dan Prosedur Transplant</h3></summary>
<p><strong>Catatan:</strong> Mencabut daun atau simpul beranak satu dengan menyambungkan ulang sub-pohon anak.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menggunakan sub-prosedur Transplant(T, u, v) untuk menangani penghapusan simpul tanpa anak dan simpul beranak satu.</p>
<h4>Poin bahasan</h4>
<ul><li>Prosedur Transplant(T, u, v) menggantikan subtree berakar u dengan subtree berakar v.</li><li>Kasus 1 (z tak punya anak): cukup panggil Transplant(T, z, NIL).</li><li>Kasus 2a (z hanya punya anak kanan): Transplant(T, z, z.right).</li><li>Kasus 2b (z hanya punya anak kiri): Transplant(T, z, z.left).</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Transplant(T, u, v) memutuskan tautan u dari induknya u.parent dan memasang v di posisi tersebut (memperbarui T.root jika u adalah akar).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Transplant(T, u, v): jika u.parent == NIL: T.root ← v; elif u == u.parent.left: u.parent.left ← v; else u.parent.right ← v; jika v ≠ NIL: v.parent ← u.parent. Kompleksitas O(1).</p>
<h4>Contoh &amp; latihan</h4>
<p>BST berakar 15, kiri 6 (anak kanan 7), kanan 18: menghapus 6 (hanya punya anak kanan 7) memanggil Transplant(T, 6, 7), sehingga 15.left kini menunjuk langsung ke 7 dan 7.parent = 15. Urutan Inorder tetap valid. Latihan: Telusuri perubahan pointer saat menghapus akar bernilai 10 pada BST yang hanya memiliki satu anak kiri bernilai 4.</p>
<h4>Batas Cakupan</h4>
<p>Terbatas pada Kasus 1 dan Kasus 2 penghapusan BST; Kasus 3 (dua anak) dibahas pada Subbab C.</p>
<h4>Keterkaitan</h4>
<p>Menyiapkan sub-prosedur wajib untuk penghapusan penuh Kasus 3 pada Subbab C serta diadaptasi pada Red-Black Delete Bab 8. Rujukan: Cormen dkk., Introduction to Algorithms, Edisi ke-4 (2022), §12.3; Goodrich dkk., Data Structures and Algorithms in Java, Edisi ke-6 (2014), §11.1.2.</p>
<h4>Kesalahan umum</h4>
<p>Mengira Transplant sudah ikut memindahkan anak-anak u ke v; Transplant hanya mengganti penunjuk induk ke v sehingga hanya aman untuk simpul dengan paling banyak 1 anak.</p>
</details>
<details>
<summary><h3>C. Penghapusan BST Kasus 3: Simpul Beranak Dua via Inorder Successor</h3></summary>
<p><strong>Catatan:</strong> Mengganti simpul tengah tanpa merusak kedua cabang anak.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menyelesaikan penghapusan simpul beranak dua pada BST menggunakan Inorder Successor dan Transplant.</p>
<h4>Poin bahasan</h4>
<ul><li>Temukan y = Tree-Minimum(z.right) yang dijamin tidak memiliki anak kiri.</li><li>Sub-kasus 3a (y == z.right): langsung Transplant(T, z, y) dan tautkan z.left ke y.left.</li><li>Sub-kasus 3b (y ≠ z.right): Transplant(T, y, y.right) dulu, ambil alih z.right oleh y, lalu Transplant(T, z, y).</li><li>Alternatif simetris menggunakan Inorder Predecessor (Tree-Maximum(z.left)).</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Saat menghapus simpul z dengan dua anak, z digantikan oleh Inorder Successor y = Minimum(z.right) karena y pasti lebih besar dari seluruh z.left dan lebih kecil dari sisa z.right.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Jika y ≠ z.right: Transplant(T, y, y.right); y.right ← z.right; y.right.parent ← y. Kemudian (berlaku untuk 3a &amp; 3b): Transplant(T, z, y); y.left ← z.left; y.left.parent ← y. Total biaya O(h).</p>
<h4>Contoh &amp; latihan</h4>
<p>Hapus akar z = 15 yang beranak kiri 6 dan anak kanan 18 (18 beranak kiri 17 → anak kanan 17 adalah 17.5). Successor y = 17 (≠ 18). Pertama, Transplant(17, 17.5) menaruh 17.5 ke kiri 18; lalu 17 mengambil alih anak kanan (18) dan anak kiri (6) milik 15. Latihan: Simulasikan penghapusan simpul z = 20 pada BST: akar 20, kiri 10 (anak 5, 15), kanan 30 (anak 25, 35; 25 punya anak kanan 27).</p>
<h4>Batas Cakupan</h4>
<p>Membahas penghapusan BST standar; penghapusan bergantian Successor/Predecessor (Hibbard deletion) disinggung kaitannya dengan bias tinggi di Subbab D.</p>
<h4>Keterkaitan</h4>
<p>Menggabungkan Tree-Minimum Bab 3 Subbab B–C dan Transplant Subbab B. Rujukan: Cormen dkk., Introduction to Algorithms, Edisi ke-4 (2022), §12.3; Weiss, Data Structures and Algorithm Analysis in C++, Edisi ke-4 (2014), §4.3.</p>
<h4>Kesalahan umum</h4>
<p>Melupakan langkah Transplant(T, y, y.right) ketika y bukan anak langsung z.right; anak kanan y akan terputus dan hilang bersama seluruh keturunannya.</p>
</details>
<details>
<summary><h3>D. Degradasi BST Menjadi Rantai O(n) vs Tinggi Rata-Rata BST Acak</h3></summary>
<p><strong>Catatan:</strong> Mengapa data terurut melumpuhkan BST polos dan apa jaminan input acak.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menganalisis kasus terburuk BST miring Θ(n) dan membuktikan ekspektasi tinggi Θ(log n) pada BST yang dibangun secara acak.</p>
<h4>Poin bahasan</h4>
<ul><li>Input terurut menaik [1, 2, 3, ..., n] atau menurun menghasilkan tinggi h = n − 1.</li><li>Pada BST miring, Search/Insert/Delete merosot dari O(log n) ke Θ(n).</li><li>Teorema Cormen §12.4: tinggi ekspektasi BST dari permutasi acak seragam adalah O(log n) (≈ 2,99 log₂ n).</li><li>Asimetri Hibbard Deletion (selalu pakai Successor) perlahan mendorong tinggi acak menjadi O(√n).</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Randomly Built BST adalah BST yang dibentuk dengan menyisipkan n kunci dalam urutan acak seragam dari n! permutasi yang mungkin, tanpa operasi penghapusan.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Kasus terburuk tinggi h_max = n − 1. Untuk BST acak: ekspektasi kedalaman rata-rata ≈ 1,386 log₂ n dan ekspektasi tinggi E[h] ≤ 4,311 ln n ≈ 2,99 log₂ n = O(log n).</p>
<h4>Contoh &amp; latihan</h4>
<p>Menyisipkan 100.000 ID auto-increment [1 .. 100.000] ke BST polos menciptakan rantai kanan sepanjang 100.000 simpul: 1 pencarian butuh 100.000 langkah (≈ 50 ms) dan rekursi memicu Stack Overflow. Pada permutasi acak, tinggi sekitar ~30–50 langkah. Latihan: Hitung perkiraan jumlah perbandingan rata-rata pada BST acak berisi n = 1.048.576 kunci dibanding BST miring sempurna.</p>
<h4>Batas Cakupan</h4>
<p>Terbatas pada analisis tinggi BST tanpa penyeimbang; algoritma penyeimbang deterministik dibahas pada Bab 5–8.</p>
<h4>Keterkaitan</h4>
<p>Menjelaskan masalah degradasi yang memotivasi seluruh Bab 5–8 dan membandingkannya dengan batas bawah Bab 1 Subbab C. Rujukan: Cormen dkk., Introduction to Algorithms, Edisi ke-4 (2022), §12.4; Sedgewick &amp; Wayne, Algorithms, Edisi ke-4 (2011), §3.2.</p>
<h4>Kesalahan umum</h4>
<p>Mengandalkan asumsi bahwa data dunia nyata selalu acak; di aplikasi nyata, timestamp, ID sekuensial, dan nama terurut hampir selalu memicu kasus terburuk BST.</p>
</details>
<details>
<summary><h3>E. Mengapa BST Polos Membutuhkan Penyeimbangan Diri</h3></summary>
<p><strong>Catatan:</strong> Jembatan konseptual menuju AVL Tree dan Red-Black Tree.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Merumuskan syarat penyeimbang diri (self-balancing) agar operasi dinamis tetap terjamin O(log n) di kasus terburuk.</p>
<h4>Poin bahasan</h4>
<ul><li>Kegagalan jaminan acak saat ada pola input adversarial atau penghapusan berulang.</li><li>Dua filosofi keseimbangan: ketat berdasarkan tinggi (AVL) vs longgar berdasarkan warna/black-height (Red-Black).</li><li>Syarat operasi perbaikan lokal: harus berjalan dalam O(log n) sepanjang jalur kembali ke akar.</li><li>Peran rotasi O(1) sebagai primitif pengubah topologi tanpa merusak urutan Inorder.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Self-Balancing BST adalah BST yang mempertahankan invarian keseimbangan tambahan secara otomatis setelah setiap operasi Insert dan Delete, sehingga tinggi pohon selalu terjaga h = O(log n) pada setiap urutan input.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Syarat efisiensi: Search = O(log n) terjamin; Insert/Delete = O(log n) untuk penelusuran + biaya perbaikan (rotasi &amp; pembaruan metadata) yang dibatasi O(log n) atau O(1) rotasi.</p>
<h4>Contoh &amp; latihan</h4>
<p>Dengan 1.000.000 kunci berurutan masuk: BST polos mencapai tinggi 999.999, sedangkan Self-Balancing BST menjamin tinggi maksimal ≤ 28 (AVL) atau ≤ 39 (Red-Black), menjaga latensi tetap stabil sub-mikrodetik. Latihan: Sebutkan tiga contoh urutan input di aplikasi nyata yang dapat merusak BST polos menjadi O(n) jika tanpa penyeimbangan diri.</p>
<h4>Batas Cakupan</h4>
<p>Merupakan bab transisi menuju mekanisme rotasi di Bab 5; belum membahas detail rotasi atau warna.</p>
<h4>Keterkaitan</h4>
<p>Menutup Bab 4 dan menjadi pengantar langsung bagi Bab 5 (Rotasi) serta Bab 6–8 (AVL &amp; Red-Black). Rujukan: Goodrich dkk., Data Structures and Algorithms in Java, Edisi ke-6 (2014), §11.2; Sedgewick &amp; Wayne, Algorithms, Edisi ke-4 (2011), §3.3.</p>
<h4>Kesalahan umum</h4>
<p>Mencoba menyeimbangkan ulang seluruh pohon dengan membangun ulang dari larik Inorder O(n) setiap kali Insert, yang membuat kompleksitas sisip merosot menjadi Θ(n).</p>
</details>
</details>

<details>
<summary><h2>Bab 5: Rotasi Pohon dan Konsep Keseimbangan Tinggi</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperkenalkan primitif rotasi O(1), bukti pelestarian Inorder, rotasi ganda, Balance Factor, serta pembuktian batas tinggi Fibonacci.</p>
<details>
<summary><h3>A. Rotasi Kiri (Left-Rotate) dan Rotasi Kanan (Right-Rotate) dalam O(1)</h3></summary>
<p><strong>Catatan:</strong> Mengubah kedalaman cabang pohon secara lokal tanpa memutus urutan kunci.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mengimplementasikan operasi Left-Rotate(T, x) dan Right-Rotate(T, y) dengan pembaruan seluruh pointer dalam O(1).</p>
<h4>Poin bahasan</h4>
<ul><li>Left-Rotate(T, x) mengasumsikan x.right ≠ NIL; mempromosikan y = x.right menggantikan x.</li><li>Subtree tengah β = y.left dipindahkan menjadi anak kanan x (x.right = β).</li><li>Right-Rotate(T, y) adalah operasi invers persis dari Left-Rotate(T, x).</li><li>Total pembaruan: tepat 6 pointer (atau 3 pasang parent-child) dalam waktu O(1).</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Rotasi Pohon adalah transformasi topologi lokal O(1) yang memindahkan satu simpul anak naik satu tingkat menggantikan induknya sambil menurunkan induk menjadi anak di sisi berlawanan.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Left-Rotate(T, x): y ← x.right; x.right ← y.left; jika y.left ≠ NIL: y.left.parent ← x; y.parent ← x.parent; tautkan x.parent ke y (atau T.root ← y); y.left ← x; x.parent ← y.</p>
<h4>Contoh &amp; latihan</h4>
<p>Diberikan x = 10 dengan anak kiri α = [5] dan anak kanan y = 20 (y punya anak kiri β = [15], kanan γ = [25]). Setelah Left-Rotate(T, 10): akar menjadi 20, anak kiri 20 adalah 10 (dengan anak kiri [5] dan anak kanan [15]), dan anak kanan 20 adalah [25]. Latihan: Terapkan Right-Rotate(T, 20) pada pohon hasil contoh di atas untuk membuktikan bahwa struktur kembali persis ke bentuk semula.</p>
<h4>Batas Cakupan</h4>
<p>Terbatas pada rotasi tunggal; komposisi rotasi ganda dibahas pada Subbab C.</p>
<h4>Keterkaitan</h4>
<p>Menjadi operasi primitif utama bagi seluruh pohon seimbang Bab 6–9 serta dibuktikan pelestarian urutannya pada Subbab B. Rujukan: Cormen dkk., Introduction to Algorithms, Edisi ke-4 (2022), §13.2; Weiss, Data Structures and Algorithm Analysis in C++, Edisi ke-4 (2014), §4.4.</p>
<h4>Kesalahan umum</h4>
<p>Lupa mengecek apakah β = y.left bernilai NIL sebelum menulis y.left.parent = x, atau lupa mengarahkan pointer T.root ke y saat x adalah akar pohon.</p>
</details>
<details>
<summary><h3>B. Pembuktian Pelestarian Urutan Inorder dan Pembaruan Atribut Lokal</h3></summary>
<p><strong>Catatan:</strong> Menjamin rotasi tidak pernah merusak properti BST.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membuktikan bahwa Left-Rotate dan Right-Rotate melestarikan urutan Inorder serta merumuskan urutan pembaruan tinggi/atribut node.</p>
<h4>Poin bahasan</h4>
<ul><li>Representasi Inorder sebelum rotasi: Inorder(α), x, Inorder(β), y, Inorder(γ).</li><li>Representasi Inorder sesudah Left-Rotate: Inorder(α), x, Inorder(β), y, Inorder(γ) — identik!</li><li>Dampak tinggi cabang: tinggi α bertambah +1, tinggi γ berkurang −1, tinggi β tetap.</li><li>Aturan pembaruan tinggi: perbarui tinggi x (anak baru) lebih dulu, baru tinggi y (induk baru).</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Suatu transformasi pohon dikatakan order-preserving jika urutan Inorder seluruh kunci sebelum dan sesudah transformasi tetap identik.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Sebelum Left-Rotate(x): urutan Inorder(T_x) = [α, x, β, y, γ]. Sesudah Left-Rotate(x) (berakar di y): Inorder(y.left) = [α, x, β], diikuti y, diikuti γ → [α, x, β, y, γ]. Pembaruan tinggi wajib bottom-up: h(x) = 1 + max(h(α), h(β)), lalu h(y) = 1 + max(h(x), h(γ)).</p>
<h4>Contoh &amp; latihan</h4>
<p>Misal sebelum Left-Rotate(10): h(α)=0, h(β)=1, h(γ)=2 → h(20)=3, h(10)=4. Setelah Left-Rotate(10): hitung h(10) dulu = 1 + max(0, 1) = 2, baru hitung h(20) = 1 + max(h(10)=2, h(γ)=2) = 3. Tinggi keseluruhan turun dari 4 menjadi 3! Latihan: Buktikan pelestarian urutan Inorder untuk Right-Rotate(T, y) menggunakan dekomposisi subtree [α, x, β, y, γ].</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada bukti Inorder dan pembaruan tinggi; pembaruan atribut augmentasi seperti size/max dibahas pada Bab 9.</p>
<h4>Keterkaitan</h4>
<p>Melengkapi mekanisme pointer Subbab A dan menjadi syarat kebenaran pada Bab 6 (AVL) serta Bab 7–8 (Red-Black). Rujukan: Cormen dkk., Introduction to Algorithms, Edisi ke-4 (2022), §13.2; Goodrich dkk., Data Structures and Algorithms in Java, Edisi ke-6 (2014), §11.2.</p>
<h4>Kesalahan umum</h4>
<p>Memperbarui tinggi simpul y (induk baru) sebelum memperbarui tinggi simpul x (anak baru); y akan membaca nilai tinggi x yang sudah usang.</p>
</details>
<details>
<summary><h3>C. Rotasi Ganda (Double Rotation): Left-Right dan Right-Left</h3></summary>
<p><strong>Catatan:</strong> Meluruskan cabang zig-zag sebelum merotasi puncak ketidakseimbangan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menerapkan komposisi dua rotasi berurutan untuk menangani pola ketidakseimbangan zig-zag (LR dan RL).</p>
<h4>Poin bahasan</h4>
<ul><li>Mengapa rotasi tunggal gagal menyeimbangkan cabang berbentuk zig-zag (misal anak kiri punya beban di kanan).</li><li>Left-Right (LR) pada z: Left-Rotate(z.left), lalu Right-Rotate(z).</li><li>Right-Left (RL) pada z: Right-Rotate(z.right), lalu Left-Rotate(z).</li><li>Hasil akhirnya: cucu tengah naik ke posisi z dan kedua subtree anak terbagi seimbang.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Double Rotation adalah komposisi dua rotasi tunggal berlawanan arah yang mempromosikan cucu dalam (inner grandchild) dua tingkat ke atas menjadi puncak subtree lokal.</p>
<h4>Rumus &amp; prosedur</h4>
<p>LR(z) = Right-Rotate(z) ∘ Left-Rotate(z.left). RL(z) = Left-Rotate(z) ∘ Right-Rotate(z.right). Kompleksitas tetap O(1) dengan tetap melestarikan urutan Inorder [α, x, β₁, w, β₂, z, γ].</p>
<h4>Contoh &amp; latihan</h4>
<p>Pohon zig-zag: z = 30, anak kiri x = 10, anak kanan x adalah w = 20 (α, β₁, β₂, γ kosong). Jika langsung Right-Rotate(30), 20 pindah ke kiri 30 (masih miring!). Dengan LR(30): Left-Rotate(10) meluruskan menjadi 30 ← 20 ← 10, lalu Right-Rotate(30) menghasilkan puncak 20 dengan anak kiri 10 dan kanan 30. Latihan: Telusuri RL(10) langkah demi langkah pada pohon: akar 10, anak kanan 30 (dengan anak kiri 20 yang punya anak 15 dan 25).</p>
<h4>Batas Cakupan</h4>
<p>Membahas komposisi rotasi ganda murni; pemicu kondisionalnya pada AVL Tree dibahas di Bab 6.</p>
<h4>Keterkaitan</h4>
<p>Memperluas rotasi tunggal Subbab A–B dan langsung diterapkan pada Kasus LR/RL AVL Bab 6 Subbab B serta zig-zag Splay Tree Bab 9 Subbab C. Rujukan: Weiss, Data Structures and Algorithm Analysis in C++, Edisi ke-4 (2014), §4.4.2; Goodrich dkk., Data Structures and Algorithms in Java, Edisi ke-6 (2014), §11.3.</p>
<h4>Kesalahan umum</h4>
<p>Hanya memanggil satu kali rotasi tunggal pada kasus zig-zag, yang hanya memindahkan ketimpangan tinggi dari kiri ke kanan tanpa mengurangi tinggi subtree.</p>
</details>
<details>
<summary><h3>D. Balance Factor (BF) vs Keseimbangan Terlonggar</h3></summary>
<p><strong>Catatan:</strong> Mengukur ketimpangan tinggi antar-cabang secara kuantitatif.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mendefinisikan Balance Factor dan membandingkan filosofi keseimbangan tinggi ketat dengan keseimbangan tinggi hitam longgar.</p>
<h4>Poin bahasan</h4>
<ul><li>Balance Factor simpul u: BF(u) = height(u.left) − height(u.right) (atau sebaliknya secara konsisten).</li><li>Simpul disebut height-balanced (syarat AVL) jika BF(u) ∈ {−1, 0, +1}.</li><li>BF = +2 berarti berat ke kiri (left-heavy); BF = −2 berarti berat ke kanan (right-heavy).</li><li>Perbandingan filosofi: AVL menjaga |BF| ≤ 1 ketat, sementara Red-Black mengizinkan satu cabang hingga 2× lebih panjang dari lainnya.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Balance Factor (BF) pada simpul u adalah selisih tinggi antara subtree kiri dan subtree kanan: BF(u) = h(u.left) − h(u.right), dengan h(NIL) = −1.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Jika h(u.left) = 2 dan h(u.right) = 0, maka BF(u) = 2 − 0 = +2 (tak seimbang). Untuk daun, h(NIL) − h(NIL) = (−1) − (−1) = 0. Syarat keseimbangan ketat: ∀ u ∈ T: |BF(u)| ≤ 1.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada pohon berakar 10, kiri 5 (beranak kiri 2, dan 2 beranak kiri 1), kanan 15 (daun): h(1)=0, h(2)=1, h(5)=2, h(15)=0. Maka BF(5) = 1 − (−1) = +2 (sudah melanggar!), dan BF(10) = 2 − 0 = +2. Latihan: Hitung tinggi dan Balance Factor setiap simpul pada pohon: akar 20, kiri 10 (anak 5), kanan 30 (anak 25, 40; 40 beranak 35).</p>
<h4>Batas Cakupan</h4>
<p>Membahas metrik keseimbangan tinggi lokal; aturan black-height Red-Black dibahas penuh pada Bab 7.</p>
<h4>Keterkaitan</h4>
<p>Menjembatani rotasi Subbab A–C dengan algoritma penyeimbangan AVL pada Bab 6 dan menjadi pembanding konseptual terhadap Bab 7. Rujukan: Weiss, Data Structures and Algorithm Analysis in C++, Edisi ke-4 (2014), §4.4; Goodrich dkk., Data Structures and Algorithms in Java, Edisi ke-6 (2014), §11.3.</p>
<h4>Kesalahan umum</h4>
<p>Menggunakan nilai h(NIL) = 0 ketika tinggi daun = 0; jika h(daun) = 0, maka h(NIL) wajib −1 agar simpul dengan 1 anak daun memiliki BF = ±1 (0 − (−1) = 1).</p>
</details>
<details>
<summary><h3>E. Bilangan Fibonacci dan Batas Tinggi Maksimum Pohon Seimbang Tinggi</h3></summary>
<p><strong>Catatan:</strong> Membuktikan mengapa syarat |BF| ≤ 1 menjamin tinggi logaritmik.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menurunkan rumus jumlah simpul minimum N(h) pohon seimbang tinggi menggunakan deret Fibonacci hingga batas h &lt; 1,44 log₂(n + 2).</p>
<h4>Poin bahasan</h4>
<ul><li>Pohon AVL paling renggang ber-tinggi h memiliki dua anak ber-tinggi h − 1 dan h − 2.</li><li>Relasi rekurensi minimum simpul: N(h) = 1 + N(h − 1) + N(h − 2), dengan N(0) = 1, N(1) = 2.</li><li>Kaitan tepat dengan Bilangan Fibonacci: N(h) = F_{h+3} − 1 ≈ φ^{h+3} / √5 − 1.</li><li>Batas atas tinggi: h &lt; 1,4404 log₂(n + 2) − 0,328 = O(log n).</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Pohon Fibonacci ber-tinggi h adalah pohon AVL dengan jumlah simpul paling sedikit N(h) yang masih memenuhi |BF| ≤ 1 di seluruh simpul.</p>
<h4>Rumus &amp; prosedur</h4>
<p>N(h) = 1 + N(h − 1) + N(h − 2) = F_{h+3} − 1 (dengan F₀=0, F₁=1, F₂=1, F₃=2). Karena F_k ≥ φ^k / √5 (φ = (1 + √5)/2 ≈ 1,618), diperoleh n ≥ φ^{h+3}/√5 − 1 ⇒ h &lt; 1,44 log₂(n + 2) − 0,328.</p>
<h4>Contoh &amp; latihan</h4>
<p>Untuk tinggi h = 5, pohon AVL paling kurus minimal berisi N(5) = F₈ − 1 = 21 − 1 = 20 simpul. Sebaliknya, pada n = 1.000.000 simpul, tinggi terburuk AVL dijamin tidak pernah melebihi 1,44 · log₂(10⁶ + 2) − 0,328 ≈ 28,4 → maksimal 28 tingkat! Latihan: Hitung jumlah simpul minimum N(6) dan N(7) pada pohon AVL, lalu hitung batas atas tinggi AVL untuk n = 100.000 simpul.</p>
<h4>Batas Cakupan</h4>
<p>Terbatas pada bukti batas tinggi pohon seimbang |BF| ≤ 1; bukti batas tinggi Red-Black Tree dibahas pada Bab 7 Subbab B.</p>
<h4>Keterkaitan</h4>
<p>Memberi landasan teoretis bagi metrik BF Subbab D dan jaminan O(log n) pada AVL Tree Bab 6. Rujukan: Goodrich dkk., Data Structures and Algorithms in Java, Edisi ke-6 (2014), §11.3; Weiss, Data Structures and Algorithm Analysis in C++, Edisi ke-4 (2014), §4.4.</p>
<h4>Kesalahan umum</h4>
<p>Mengira tinggi AVL selalu persis ⌊log₂ n⌋ seperti Complete Binary Tree; AVL masih mengizinkan tinggi hingga ~44% lebih dalam dari tinggi ideal minimum.</p>
</details>
</details>

<details>
<summary><h2>Bab 6: AVL Tree: Struktur, Rotasi Tunggal, dan Rotasi Ganda</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengupas tuntas AVL Tree: pembaruan tinggi bottom-up, empat kasus rotasi Insert (LL, RR, LR, RL), sifat 1-rotasi Insert, propagasi Delete, dan profil kinerjanya.</p>
<details>
<summary><h3>A. Definisi AVL Tree dan Pembaruan Tinggi Bottom-Up</h3></summary>
<p><strong>Catatan:</strong> Mengenal pohon pencarian seimbang pertama dalam sejarah ilmu komputer.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mendefinisikan struktur simpul AVL Tree dan mengimplementasikan pembaruan tinggi serta Balance Factor secara bottom-up.</p>
<h4>Poin bahasan</h4>
<ul><li>Invarian AVL (Adelson-Velsky dan Landis, 1962): setiap simpul u memenuhi |BF(u)| ≤ 1.</li><li>Setiap simpul menyimpan atribut tinggi u.height (atau 2-bit balance factor).</li><li>Pembaruan tinggi secara bottom-up sepanjang jalur kembali dari simpul baru ke akar.</li><li>Penghentian dini (early stop) pada insert jika tinggi subtree tidak berubah setelah pembaruan atau rotasi.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>AVL Tree adalah Binary Search Tree di mana untuk setiap simpul u berlaku |height(u.left) − height(u.right)| ≤ 1.</p>
<h4>Rumus &amp; prosedur</h4>
<p>update_height(u): u.height ← 1 + max(height(u.left), height(u.right)); bf(u) ← height(u.left) − height(u.right). Kompleksitas pemeriksaan naik ke akar adalah O(log n) karena tinggi terjamin &lt; 1,44 log₂ n.</p>
<h4>Contoh &amp; latihan</h4>
<p>Simpul u memiliki anak kiri bertinggi 1 dan anak kanan bertinggi 0 (bf(u) = +1). Setelah satu daun baru masuk di kiri sehingga anak kiri naik ke tinggi 2, update_height menaikkan bf(u) menjadi +2 — menandai u sebagai simpul pertama dari bawah yang melanggar syarat AVL. Latihan: Berapa byte tambahan per simpul jika kita menyimpan tinggi (int 1 byte) dibanding menyimpan hanya 2-bit status BF ∈ {−1, 0, +1}?</p>
<h4>Batas Cakupan</h4>
<p>Membahas representasi dan pembaruan tinggi dasar AVL; kasus rotasi Insert dan Delete dibahas pada Subbab B–D.</p>
<h4>Keterkaitan</h4>
<p>Menerapkan Balance Factor Bab 5 Subbab D dan batas tinggi Bab 5 Subbab E ke struktur AVL nyata. Rujukan: Weiss, Data Structures and Algorithm Analysis in C++, Edisi ke-4 (2014), §4.4; Goodrich dkk., Data Structures and Algorithms in Java, Edisi ke-6 (2014), §11.3.</p>
<h4>Kesalahan umum</h4>
<p>Menghitung height(u) dengan memanggil fungsi rekursif O(n) setiap kali menyisip; tinggi wajib disimpan di dalam simpul agar pembacaan BF berjalan O(1).</p>
</details>
<details>
<summary><h3>B. Empat Kasus Ketidakseimbangan Insert AVL: LL, RR, LR, dan RL</h3></summary>
<p><strong>Catatan:</strong> Memulihkan keseimbangan AVL tepat di simpul pelanggar terdalam.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mengidentifikasi pola LL, RR, LR, dan RL saat Insert AVL serta menerapkan rotasi tunggal atau ganda yang tepat.</p>
<h4>Poin bahasan</h4>
<ul><li>Kasus LL (BF(z) = +2 dan BF(z.left) ≥ 0): selesaikan dengan Right-Rotate(z).</li><li>Kasus RR (BF(z) = −2 dan BF(z.right) ≤ 0): selesaikan dengan Left-Rotate(z).</li><li>Kasus LR (BF(z) = +2 dan BF(z.left) &lt; 0): selesaikan dengan Left-Rotate(z.left) lalu Right-Rotate(z).</li><li>Kasus RL (BF(z) = −2 dan BF(z.right) &gt; 0): selesaikan dengan Right-Rotate(z.right) lalu Left-Rotate(z).</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Saat penyisipan mengganggu keseimbangan di simpul terdalam z (|BF(z)| == 2), arah anak berat dan cucu berat menentukan salah satu dari empat kasus rotasi (LL, RR, LR, RL).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Aturan deteksi di simpul z (saat BF(z) = +2): jika BF(z.left) ≥ 0 → LL (Right-Rotate(z)); jika BF(z.left) &lt; 0 → LR (Left-Rotate(z.left), Right-Rotate(z)). Simetris saat BF(z) = −2: jika BF(z.right) ≤ 0 → RR (Left-Rotate(z)); jika BF(z.right) &gt; 0 → RL (Right-Rotate(z.right), Left-Rotate(z)).</p>
<h4>Contoh &amp; latihan</h4>
<p>Sisip berurutan [30, 10, 20] ke AVL kosong: 30 (akar), 10 (kiri 30), 20 (kanan 10). Cek dari bawah ke atas: BF(20)=0, BF(10)=−1, BF(30)=+2. Karena BF(30)=+2 dan BF(10)=−1 (&lt; 0), ini kasus LR: Left-Rotate(10) → [30 ← 20 ← 10], lalu Right-Rotate(30) → akar 20 dengan anak 10 dan 30 (semua BF=0). Latihan: Simulasikan penyisipan berurutan [10, 20, 30, 15, 25, 22] ke AVL Tree kosong dan sebutkan jenis rotasi (LL/RR/LR/RL) di tiap langkah yang memicu rotasi.</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada 4 kasus rotasi Insert AVL; kasus penghapusan dibahas pada Subbab D.</p>
<h4>Keterkaitan</h4>
<p>Mengaplikasikan rotasi tunggal Bab 5 Subbab A dan ganda Bab 5 Subbab C pada AVL Tree. Rujukan: Weiss, Data Structures and Algorithm Analysis in C++, Edisi ke-4 (2014), §4.4.1–4.4.2; Goodrich dkk., Data Structures and Algorithms in Java, Edisi ke-6 (2014), §11.3.1.</p>
<h4>Kesalahan umum</h4>
<p>Menerapkan rotasi LL pada pola LR; hasilnya hanya membalikkan kemiringan dari +2 menjadi −2 tanpa memulihkan keseimbangan.</p>
</details>
<details>
<summary><h3>C. Kompleksitas Insert AVL: Mengapa Maksimal 1 Kali Perbaikan Cukup</h3></summary>
<p><strong>Catatan:</strong> Membuktikan bahwa satu rotasi tunggal atau ganda selalu menghentikan propagasi ketimpangan Insert.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menjelaskan mengapa operasi Insert AVL hanya membutuhkan paling banyak 1 rotasi (tunggal atau ganda) untuk memulihkan seluruh pohon.</p>
<h4>Poin bahasan</h4>
<ul><li>Sebelum insert, subtree di z memiliki tinggi h_lama.</li><li>Penyisipan menaikkan tinggi subtree z menjadi h_lama + 1 dan memicu |BF(z)| = 2.</li><li>Setelah rotasi LL/RR/LR/RL di z, tinggi subtree puncak baru tepat kembali menjadi h_lama!</li><li>Karena tinggi kembali ke h_lama, seluruh leluhur di atas z otomatis tetap seimbang tanpa perlu rotasi lagi.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Properti Restorasi Tinggi Insert AVL menyatakan bahwa rotasi tunggal atau ganda pada simpul tak seimbang terdalam z mengembalikan tinggi subtree tersebut persis ke tingginya sebelum penyisipan.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Jika h_sebelum(z) = h, penyisipan menaikkan ke h + 1; setelah rotasi di z, puncak baru w memiliki h_sesudah(w) = h. Oleh karena itu, nenek moyang z melihat tinggi yang tidak berubah (Δh = 0), sehingga jumlah rotasi per Insert selalu ≤ 1 (O(1) rotasi) dan total waktu O(log n).</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada contoh [30, 10] (tinggi = 1), menyisip 20 membuat tinggi sementara menjadi 2 (BF(30)=+2). Setelah LR, akar 20 beranak 10 dan 30 memiliki tinggi kembali 1 — sama seperti sebelum 20 disisipkan, sehingga leluhur di atasnya (bila ada) tidak berubah BF-nya. Latihan: Tunjukkan pada kasus umum LL dengan tinggi subtree α = k+1, β = k, γ = k bahwa tinggi puncak baru setelah Right-Rotate tepat kembali ke k + 2 (sama dengan sebelum α bertambah).</p>
<h4>Batas Cakupan</h4>
<p>Berlaku khusus untuk operasi Insert AVL; pada Delete AVL sifat penghentian dini ini TIDAK selalu berlaku (Subbab D).</p>
<h4>Keterkaitan</h4>
<p>Melengkapi mekanisme rotasi Subbab B dan menjadi kontras langsung terhadap perilaku Delete pada Subbab D. Rujukan: Goodrich dkk., Data Structures and Algorithms in Java, Edisi ke-6 (2014), §11.3.1; Weiss, Data Structures and Algorithm Analysis in C++, Edisi ke-4 (2014), §4.4.</p>
<h4>Kesalahan umum</h4>
<p>Tetap melakukan pengecekan dan rotasi di seluruh leluhur ke atas setelah rotasi Insert pertama selesai, padahal memutus loop tepat setelah 1 rotasi sudah dijamin benar.</p>
</details>
<details>
<summary><h3>D. Penghapusan (Delete) pada AVL Tree dan Propagasi Rotasi O(log n)</h3></summary>
<p><strong>Catatan:</strong> Mengapa mencabut simpul pada AVL dapat memicu rotasi berantai hingga ke akar.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mengimplementasikan Delete pada AVL Tree dan menjelaskan mengapa perbaikan bisa merambat naik hingga O(log n) rotasi.</p>
<h4>Poin bahasan</h4>
<ul><li>Langkah 1: hapus simpul seperti BST standar (Kasus 1, 2, atau 3 via Inorder Successor).</li><li>Langkah 2: naik dari simpul induk posisi yang terhapus menuju akar, perbarui tinggi dan cek |BF|.</li><li>Perbedaan kunci: jika BF(z) = +2 dan BF(z.left) == 0, pakai Right-Rotate (LL), dan tinggi subtree tidak menyusut.</li><li>Jika tinggi subtree setelah rotasi menyusut −1, periksa terus ke atas karena leluhur bisa ikut menjadi ±2 (maksimal O(log n) rotasi).</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Delete AVL menghapus simpul secara BST lalu menelusuri jalur leluhur menuju akar untuk memperbarui tinggi dan merotasi setiap simpul ber-|BF| = 2. Berbeda dari Insert, satu rotasi Delete dapat menurunkan tinggi subtree sebesar 1 dan memicu ketidakseimbangan di leluhur berikutnya.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Saat naik di simpul z dengan BF(z) = +2: cek BF(z.left); jika BF(z.left) ≥ 0 lakukan LL (Right-Rotate); jika BF(z.left) == −1 lakukan LR. Jika tinggi puncak baru tetap sama (terjadi saat BF anak = 0), loop berhenti; jika tinggi berkurang 1, lanjutkan ke z.parent.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada pohon Fibonacci tinggi 4 (N(4)=12 simpul), menghapus 1 daun di cabang terpendek membuat induk ber-BF=+2; setelah rotasi, tinggi subtree menyusut dari 2 menjadi 1, yang langsung membuat kakek ber-BF=+2, dan merambat hingga akar (2 rotasi dalam kasus N=12). Latihan: Simulasikan penghapusan kunci terkecil pada pohon AVL tinggi 3 berakar 10 (kiri 5, kanan 15; 5 beranak 2; 15 beranak 12, 20; 20 beranak 25) dan catat setiap rotasi yang terjadi.</p>
<h4>Batas Cakupan</h4>
<p>Membahas penghapusan AVL klasik; perbandingan frekuensi rotasinya terhadap Red-Black Tree dibahas pada Bab 8 Subbab C–D.</p>
<h4>Keterkaitan</h4>
<p>Menggabungkan Delete BST Bab 4 Subbab C dengan rotasi AVL Subbab B dan menunjukkan kontras langsung terhadap Subbab C. Rujukan: Goodrich dkk., Data Structures and Algorithms in Java, Edisi ke-6 (2014), §11.3.1; Weiss, Data Structures and Algorithm Analysis in C++, Edisi ke-4 (2014), §4.4.</p>
<h4>Kesalahan umum</h4>
<p>Berhenti setelah melakukan 1 rotasi pada operasi Delete AVL (menyalin logika Insert); akibatnya simpul leluhur di atasnya tetap memiliki |BF| = 2 dan merusak invarian AVL.</p>
</details>
<details>
<summary><h3>E. Evaluasi AVL Tree: Keunggulan Pencarian vs Biaya Tulis</h3></summary>
<p><strong>Catatan:</strong> Menilai kapan keseimbangan ketat AVL menjadi keuntungan atau beban.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mengevaluasi profil kinerja AVL Tree untuk beban kerja read-heavy vs write-heavy.</p>
<h4>Poin bahasan</h4>
<ul><li>Tinggi AVL lebih pendek (~1,44 log₂ n) dibanding batas terburuk Red-Black (~2 log₂ n).</li><li>Keunggulan: lookup rata-rata dan kasus terburuk sedikit lebih cepat (~20–30% lebih dangkal).</li><li>Kelemahan: operasi Delete dapat memicu hingga O(log n) rotasi serta lebih sering merotasi saat Insert.</li><li>Cocok untuk tabel simbol statis/semi-statis atau kamus in-memory yang didominasi operasi baca.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Profil kinerja AVL Tree ditandai oleh keseimbangan tinggi paling ketat di antara BST seimbang populer, menukar tambahan rotasi saat modifikasi demi kedalaman pencarian minimum.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk n = 10⁶ simpul: tinggi sempurna = 19, tinggi maksimum AVL ≤ 28, tinggi maksimum Red-Black ≤ 39. Biaya lookup AVL O(log n) dengan konstanta 1,44; biaya Delete hingga O(log n) rotasi.</p>
<h4>Contoh &amp; latihan</h4>
<p>Jika sebuah kamus routing in-memory berisi 1.000.000 entri menerima 98% lookup dan 2% update/delete, AVL Tree memangkas panjang lintasan pencarian terburuk hingga ~28 langkah dibanding ~39 langkah, memberikan throughput baca lebih tinggi. Latihan: Jelaskan mengapa sistem penjadwalan proses kernel (yang melakukan ribuan insert/delete per detik) cenderung menghindari AVL Tree dan memilih struktur lain.</p>
<h4>Batas Cakupan</h4>
<p>Merupakan evaluasi penutup Bab 6; perbandingan langsung head-to-head dengan Red-Black Tree dibahas pada Bab 8 Subbab D.</p>
<h4>Keterkaitan</h4>
<p>Menutup bahasan AVL Tree dan menyiapkan perbandingan objektif terhadap Red-Black Tree pada Bab 7–8. Rujukan: Goodrich dkk., Data Structures and Algorithms in Java, Edisi ke-6 (2014), §11.3 &amp; §11.6; Sedgewick &amp; Wayne, Algorithms, Edisi ke-4 (2011), §3.3.</p>
<h4>Kesalahan umum</h4>
<p>Memilih AVL secara membabi buta hanya karena namanya paling terkenal tanpa memeriksa rasio operasi tulis/hapus pada beban kerja.</p>
</details>
</details>

<details>
<summary><h2>Bab 7: Red-Black Tree: Properti, Isomorfisme 2-3 Tree, dan Insert</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedah lima properti Red-Black Tree, bukti tinggi 2 log₂(n+1), isomorfisme 2-3-4 Tree, serta algoritma lengkap RB-Insert-Fixup.</p>
<details>
<summary><h3>A. Lima Properti Red-Black Tree dan Konsep Black-Height</h3></summary>
<p><strong>Catatan:</strong> Mengenal aturan pewarnaan simpul yang menjaga keseimbangan tanpa menghitung tinggi eksak.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Merumuskan lima properti wajib Red-Black Tree dan menghitung nilai black-height bh(x) sebuah simpul.</p>
<h4>Poin bahasan</h4>
<ul><li>Properti 1: setiap simpul berwarna Merah (RED) atau Hitam (BLACK).</li><li>Properti 2 &amp; 3: akar (root) selalu Hitam, dan setiap daun sentinel T.nil berwarna Hitam.</li><li>Properti 4: jika simpul berwarna Merah, kedua anaknya wajib berwarna Hitam (tidak boleh ada dua Merah berturut-turut).</li><li>Properti 5: seluruh lintasan sederhana dari simpul x ke daun T.nil mengandung jumlah simpul Hitam sama persis (black-height bh(x)).</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Red-Black Tree adalah BST yang setiap simpulnya menyimpan 1-bit atribut warna (RED/BLACK) dan memenuhi kelima properti Red-Black dengan daun eksternal sentinel T.nil (BLACK).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Black-height bh(x) adalah banyaknya simpul BLACK (termasuk T.nil, tidak termasuk x sendiri) pada sembarang lintasan dari x ke daun keturunan. Penggunaan sentinel tunggal T.nil menyederhanakan pemeriksaan batas pointer NIL.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada pohon berakar 10 (BLACK), anak kiri 5 (RED, anak 2 BLACK, 7 BLACK), anak kanan 15 (BLACK): cek dari akar ke T.nil mana pun: 10 → 5(R) → 2(B) → T.nil(B) melewati 2 hitam (2 dan T.nil); 10 → 15(B) → T.nil(B) juga melewati 2 hitam (15 dan T.nil). Maka bh(10) = 2 dan kelima properti terpenuhi. Latihan: Hitung nilai bh(x) setiap simpul pada Red-Black Tree: akar 20(B), kiri 10(B) beranak T.nil, kanan 30(R) beranak 25(B) dan 40(B).</p>
<h4>Batas Cakupan</h4>
<p>Membahas lima properti dasar dan definisi bh(x); pembuktian batas tinggi dibahas pada Subbab B.</p>
<h4>Keterkaitan</h4>
<p>Memperkenalkan model keseimbangan longgar yang dikontraskan dengan AVL Bab 6 dan menjadi dasar pembuktian Subbab B. Rujukan: Cormen dkk., Introduction to Algorithms, Edisi ke-4 (2022), §13.1; Goodrich dkk., Data Structures and Algorithms in Java, Edisi ke-6 (2014), §11.6.</p>
<h4>Kesalahan umum</h4>
<p>Mengabaikan daun sentinel T.nil dalam memverifikasi Properti 5 atau membiarkan satu anak kosong dianggap setara tinggi 0 sementara anak lain hitam beranak NIL.</p>
</details>
<details>
<summary><h3>B. Bukti Batas Tinggi Red-Black Tree: h ≤ 2 log₂(n + 1)</h3></summary>
<p><strong>Catatan:</strong> Membuktikan jaminan waktu O(log n) kasus terburuk dari kelima properti warna.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membuktikan secara induksi bahwa Red-Black Tree dengan n simpul internal memiliki tinggi h ≤ 2 log₂(n + 1).</p>
<h4>Poin bahasan</h4>
<ul><li>Lema Induksi: subtree berakar di x memuat minimal 2^{bh(x)} − 1 simpul internal.</li><li>Basis induksi pada h(x) = 0 (x = T.nil): 2⁰ − 1 = 0 simpul internal.</li><li>Langkah induksi: tiap anak x ber-black-height minimal bh(x) − 1, sehingga total simpul ≥ (2^{bh(x)−1} − 1) + (2^{bh(x)−1} − 1) + 1 = 2^{bh(x)} − 1.</li><li>Properti 4 menjamin minimal separuh simpul lintasan ke akar adalah Hitam: bh(root) ≥ h / 2.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Batas tinggi Red-Black Tree menyatakan bahwa tidak ada lintasan dari akar ke daun yang panjangnya lebih dari dua kali lintasan terpendek, sehingga tinggi maksimum h tetap logaritmik.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Karena bh(root) ≥ h / 2 dan n ≥ 2^{bh(root)} − 1 ≥ 2^{h/2} − 1, maka n + 1 ≥ 2^{h/2} ⇒ h/2 ≤ log₂(n + 1) ⇒ h ≤ 2 log₂(n + 1) = O(log n).</p>
<h4>Contoh &amp; latihan</h4>
<p>Untuk n = 1.000.000 simpul internal: h ≤ 2 · log₂(1.000.001) ≈ 39,86 → tinggi paling buruk tidak pernah melebihi 39 langkah. Oleh sebab itu, Search/Min/Max/Successor dijamin selesai dalam ≤ 40 perbandingan. Latihan: Hitung batas atas tinggi h pada Red-Black Tree untuk n = 63 dan n = 1.048.575, serta jelaskan apa yang terjadi bila seluruh simpul berwarna Hitam.</p>
<h4>Batas Cakupan</h4>
<p>Terbatas pada pembuktian batas tinggi teoritis; aturan rotasi saat Insert dibahas pada Subbab D–E.</p>
<h4>Keterkaitan</h4>
<p>Menjawab secara matematis mengapa properti Subbab A menjamin kinerja logaritmik setara AVL Bab 5 Subbab E. Rujukan: Cormen dkk., Introduction to Algorithms, Edisi ke-4 (2022), §13.1; Sedgewick &amp; Wayne, Algorithms, Edisi ke-4 (2011), §3.3.</p>
<h4>Kesalahan umum</h4>
<p>Menulis batas tinggi sebagai h ≤ log₂(n + 1) tanpa faktor pengali 2; faktor 2 muncul karena setengah lintasan terpanjang boleh diisi simpul Merah.</p>
</details>
<details>
<summary><h3>C. Isomorfisme 2-3 / 2-3-4 Tree dan Left-Leaning Red-Black Tree (LLRB)</h3></summary>
<p><strong>Catatan:</strong> Memahami intuisi di balik aturan warna Merah-Hitam lewat pohon multi-arah.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menjelaskan korespondensi 1-ke-1 antara 2-3-4 Tree (atau 2-3 Tree) dengan Red-Black Tree serta simplifikasi Left-Leaning RB.</p>
<h4>Poin bahasan</h4>
<ul><li>Ide 2-3-4 Tree: tiap simpul dapat menampung 1 kunci (2-node), 2 kunci (3-node), atau 3 kunci (4-node) dengan semua daun di kedalaman sama.</li><li>Pemetaan ke Red-Black: tautan/simpul Merah mengikat kunci di dalam satu 3-node atau 4-node ke induk Hitamnya.</li><li>Left-Leaning Red-Black Tree (Sedgewick): membatasi tautan Merah hanya condong ke kiri (kecuali sementara saat split 4-node).</li><li>Keuntungan LLRB: kode penyisipan menyusut drastis menjadi 3 aturan pendek (rotateLeft, rotateRight, flipColors).</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Isomorfisme 2-3-4 ↔ Red-Black memetakan setiap 3-node menjadi 1 simpul Hitam + 1 anak Merah, dan setiap 4-node menjadi 1 simpul Hitam + 2 anak Merah, sehingga kedalaman Hitam identik dengan tinggi 2-3-4 Tree.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pada LLRB (Sedgewick §3.3): (1) Jika anak kanan Merah dan anak kiri Hitam → RotateLeft(h); (2) Jika anak kiri dan cucu kiri-kiri keduanya Merah → RotateRight(h); (3) Jika kedua anak Merah → FlipColors(h) (anak jadi Hitam, h jadi Merah).</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada 2-3-4 Tree, sebuah 4-node [10, 20, 30] setara dengan simpul 20(BLACK) beranak 10(RED) dan 30(RED). Saat disisipkan kunci baru ke 4-node penuh, FlipColors mengubah 10 dan 30 menjadi BLACK dan mendorong 20(RED) naik bergabung ke induknya — identik persis dengan node split! Latihan: Gambarkan representasi LLRB untuk sebuah 2-3 Tree yang terdiri atas akar 2-node [20], anak kiri 3-node [10, 15], dan anak kanan 2-node [30].</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada model konseptual isomorfisme dan LLRB; varian klasik Cormen §13.3 dibahas pada Subbab D–E.</p>
<h4>Keterkaitan</h4>
<p>Memberi intuisi visual bagi Properti 4–5 Subbab A dan menjadi jembatan konseptual menuju multi-way B-Tree pada Bab 10. Rujukan: Sedgewick &amp; Wayne, Algorithms, Edisi ke-4 (2011), §3.3; Goodrich dkk., Data Structures and Algorithms in Java, Edisi ke-6 (2014), §11.5–11.6.</p>
<h4>Kesalahan umum</h4>
<p>Mengizinkan dua anak Merah di LLRB tetap bertahan setelah operasi selesai; pada LLRB murni (2-3 tree), kondisi dua anak Merah (4-node sementara) wajib langsung di-flip naik.</p>
</details>
<details>
<summary><h3>D. Penyisipan Red-Black Tree: Node Baru Merah dan Kasus 1 (Paman Merah)</h3></summary>
<p><strong>Catatan:</strong> Menjaga Properti 5 dengan menyisipkan simpul Merah, lalu memperbaiki pelanggaran Merah-Merah.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menjelaskan alasan simpul baru berwarna Merah dan mengeksekusi RB-Insert-Fixup Kasus 1 ketika simpul paman (uncle) berwarna Merah.</p>
<h4>Poin bahasan</h4>
<ul><li>Simpul baru z selalu disisipkan berwarna RED agar tidak melanggar Properti 5 (black-height).</li><li>Satu-satunya pelanggaran yang mungkin muncul adalah Properti 4 (z Merah dan z.parent Merah) atau Properti 2 (z akar).</li><li>Identifikasi Paman y = saudara dari z.parent.</li><li>Kasus 1 (y berwarna RED): ubah warna z.parent dan y menjadi BLACK, ubah z.parent.parent (kakek) menjadi RED, lalu geser z ← kakek.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Dalam RB-Insert-Fixup(T, z), selama z.parent berwarna RED, Kasus 1 menangani situasi di mana paman y juga berwarna RED hanya melalui pewarnaan ulang (recoloring) tanpa rotasi.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Kasus 1 (y.color == RED): z.parent.color ← BLACK; y.color ← BLACK; z.parent.parent.color ← RED; z ← z.parent.parent. Black-height seluruh jalur tetap terjaga, dan loop berlanjut ke atas hingga T.root.color ← BLACK.</p>
<h4>Contoh &amp; latihan</h4>
<p>Misal kakek 20(B) punya anak kiri 10(R) dan kanan 30(R) (paman). Sisip 5(R) di kiri 10(R) melanggar Properti 4. Karena paman 30 berwarna RED (Kasus 1): 10 dan 30 diubah ke BLACK, 20 diubah ke RED. Karena 20 adalah akar, di akhir prosedur 20 dipaksa kembali ke BLACK (black-height naik 1). Latihan: Telusuri perubahan warna jika kita menyisipkan 35(R) ke pohon: akar 20(B), kiri 10(B), kanan 30(B) dengan anak 25(R) dan 40(R), lalu menyisipkan 35(R) di kiri 40(R).</p>
<h4>Batas Cakupan</h4>
<p>Terbatas pada Kasus 1 (Paman Merah); Kasus 2 dan 3 (Paman Hitam) dibahas pada Subbab E.</p>
<h4>Keterkaitan</h4>
<p>Menerapkan BST Insert Bab 4 Subbab A dengan aturan pewarnaan Subbab A dan dilanjutkan langsung ke Subbab E. Rujukan: Cormen dkk., Introduction to Algorithms, Edisi ke-4 (2022), §13.3; Goodrich dkk., Data Structures and Algorithms in Java, Edisi ke-6 (2014), §11.6.1.</p>
<h4>Kesalahan umum</h4>
<p>Menyisipkan simpul baru sebagai BLACK; hal itu langsung melanggar Properti 5 pada satu cabang dan jauh lebih sulit diperbaiki daripada pelanggaran Properti 4.</p>
</details>
<details>
<summary><h3>E. Penyisipan Red-Black Tree: Kasus 2 (Segitiga) dan Kasus 3 (Garis Lurus)</h3></summary>
<p><strong>Catatan:</strong> Menggunakan maksimal dua rotasi untuk memutus pelanggaran Merah-Merah saat Paman Hitam.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menyelesaikan RB-Insert-Fixup Kasus 2 dan Kasus 3 menggunakan rotasi dan pewarnaan ulang hingga loop berhenti.</p>
<h4>Poin bahasan</h4>
<ul><li>Kondisi prasyarat Kasus 2 &amp; 3: z.parent adalah RED, sedangkan paman y adalah BLACK (bisa T.nil).</li><li>Kasus 2 (Segitiga / zig-zag, misal z adalah anak kanan dari anak kiri): geser z ← z.parent lalu Left-Rotate(z) untuk meluruskan menjadi Kasus 3.</li><li>Kasus 3 (Garis lurus, misal z anak kiri dari anak kiri): ubah z.parent ke BLACK, kakek ke RED, lalu Right-Rotate(kakek).</li><li>Begitu Kasus 3 dieksekusi, z.parent menjadi BLACK sehingga loop while langsung berhenti (total ≤ 2 rotasi).</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Kasus 2 dan Kasus 3 menangani pelanggaran Merah-Merah saat paman berwarna BLACK. Kasus 2 mengonversi bentuk zig-zag menjadi garis lurus (Kasus 3), dan Kasus 3 menuntaskan perbaikan dengan 1 rotasi serta pertukaran warna induk-kakek.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Saat z.parent == z.p.p.left dan y.color == BLACK: jika z == z.p.right (Kasus 2) → z ← z.p; Left-Rotate(T, z). Lalu (Kasus 3): z.p.color ← BLACK; z.p.p.color ← RED; Right-Rotate(T, z.p.p). Simetris untuk sisi kanan.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pohon: 20(B) beranak kiri 10(R), kanan T.nil(B). Sisip 15(R) di kanan 10(R): Paman (20.right = T.nil) adalah BLACK. Bentuk 20–10–15 adalah segitiga (Kasus 2) → Left-Rotate(10) meluruskan jadi 20(B)–15(R)–10(R). Masuk Kasus 3: 15 jadi BLACK, 20 jadi RED, Right-Rotate(20) → akar 15(B) beranak 10(R) dan 20(R). Latihan: Simulasikan penyisipan berurutan [1, 2, 3, 4, 5] ke Red-Black Tree kosong dengan mencatat warna dan rotasi di setiap langkah.</p>
<h4>Batas Cakupan</h4>
<p>Menuntaskan seluruh kasus penyisipan Red-Black Tree standar Cormen; penghapusan dibahas pada Bab 8.</p>
<h4>Keterkaitan</h4>
<p>Melengkapi Kasus 1 Subbab D dengan rotasi Bab 5 Subbab A–C dan menyiapkan struktur untuk Delete pada Bab 8. Rujukan: Cormen dkk., Introduction to Algorithms, Edisi ke-4 (2022), §13.3; Sedgewick &amp; Wayne, Algorithms, Edisi ke-4 (2011), §3.3.</p>
<h4>Kesalahan umum</h4>
<p>Lupa bahwa daun T.nil bertindak sebagai paman berwarna BLACK pada Kasus 2/3, atau lupa mengubah warna akar menjadi BLACK setelah Kasus 1 merambat ke atas.</p>
</details>
</details>

<details>
<summary><h2>Bab 8: Red-Black Tree: Penghapusan dan Perbandingan dengan AVL</h2></summary>
<p><strong>Catatan:</strong> Bab ini menuntaskan algoritma RB-Delete-Fixup dengan konsep double black, membuktikan batas rotasi O(1), membandingkannya dengan AVL, serta meninjau implementasi STL dan Linux.</p>
<details>
<summary><h3>A. Penghapusan Red-Black Tree: Konsep 'Double Black'</h3></summary>
<p><strong>Catatan:</strong> Melacak kekurangan satu simpul Hitam setelah penghapusan BST.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menjelaskan kapan penghapusan pada Red-Black Tree memicu pelanggaran black-height (double black) dan bagaimana simpul x melacaknya.</p>
<h4>Poin bahasan</h4>
<ul><li>Hapus simpul secara BST menggunakan RB-Transplant dan catat warna asli simpul yang tercabut/berpindah (y_original_color).</li><li>Jika y_original_color == RED: seluruh Properti 1–5 tetap terjaga, tidak perlu fixup!</li><li>Jika y_original_color == BLACK: jalur yang melewati pengganti x kehilangan 1 simpul Hitam (pelanggaran Properti 5).</li><li>Konsep 'Double Black': simpul x menanggung beban 1 Hitam ekstra hingga dapat diserap oleh simpul Merah atau didorong ke akar.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Dalam RB-Delete(T, z), jika simpul yang secara fisik hilang atau berpindah memiliki warna asli BLACK, simpul penggantinya x diberi status konseptual 'ekstra hitam' (double black bila x sudah BLACK, atau red-and-black bila x RED) untuk memulihkan black-height.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Jika x berwarna RED saat dipanggil ke RB-Delete-Fixup, cukup ubah x.color ← BLACK dan selesai. Jika x berwarna BLACK (dan x ≠ T.root), jalankan loop perbaikan berdasar warna saudara w = sibling(x).</p>
<h4>Contoh &amp; latihan</h4>
<p>Menghapus daun 7(RED) pada pohon 10(B) → 5(R) → 7(R) tidak mengubah black-height lintasan mana pun sehingga selesai instan. Sebaliknya, menghapus daun 2(BLACK) meninggalkan T.nil di posisi tersebut dengan status double black agar lintasan tetap terhitung punya jumlah hitam setara saudaranya. Latihan: Pada Red-Black Tree yang seluruh simpulnya kecuali 1 daun berwarna Hitam, sebutkan operasi hapus mana yang memicu fixup dan mana yang tidak.</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada identifikasi kondisi pemicu fixup dan konsep double black; empat kasus RB-Delete-Fixup dibahas pada Subbab B.</p>
<h4>Keterkaitan</h4>
<p>Mengadaptasi BST Delete + Transplant Bab 4 Subbab B–C ke dalam Red-Black Tree dan mengantarkan langsung ke Subbab B. Rujukan: Cormen dkk., Introduction to Algorithms, Edisi ke-4 (2022), §13.4; Goodrich dkk., Data Structures and Algorithms in Java, Edisi ke-6 (2014), §11.6.1.</p>
<h4>Kesalahan umum</h4>
<p>Memeriksa warna simpul z yang dihapus pada Kasus 2-anak alih-alih warna asli Inorder Successor y yang berpindah posisi; yang meninggalkan lubang hitam adalah posisi lama y.</p>
</details>
<details>
<summary><h3>B. Empat Kasus RB-Delete-Fixup: Saudara Merah vs Saudara Hitam</h3></summary>
<p><strong>Catatan:</strong> Menghilangkan status double black dengan maksimal 3 rotasi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menelusuri keempat kasus RB-Delete-Fixup(T, x) berdasarkan warna saudara w dan kedua anak w.</p>
<h4>Poin bahasan</h4>
<ul><li>Kasus 1 (Saudara w berwarna RED): tukar warna w dan x.p, Left-Rotate(x.p) → mengubah saudara baru menjadi BLACK (masuk Kasus 2, 3, atau 4).</li><li>Kasus 2 (w BLACK, kedua anak w BLACK): warnai w menjadi RED dan geser beban ekstra hitam naik ke x ← x.p.</li><li>Kasus 3 (w BLACK, anak dalam w.left RED, anak luar w.right BLACK): tukar warna w dan w.left, Right-Rotate(w) → menjadi Kasus 4.</li><li>Kasus 4 (w BLACK, anak luar w.right RED): w.color ← x.p.color, x.p.color ← BLACK, w.right.color ← BLACK, Left-Rotate(x.p), lalu x ← T.root (selesai!).</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>RB-Delete-Fixup menyelesaikan status double black pada x dengan menganalisis saudara w (untuk x = x.p.left; simetris untuk kanan). Hanya Kasus 2 yang memindahkan masalah naik ke induk; Kasus 4 langsung menghentikan seluruh loop.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Urutan transisi antar-kasus: Kasus 1 (1 rotasi) → masuk Kasus 2/3/4; Kasus 2 (0 rotasi) → naik ke x.p; Kasus 3 (1 rotasi) → masuk Kasus 4; Kasus 4 (1 rotasi) → selesai mutlak. Setelah loop, pastikan x.color ← BLACK.</p>
<h4>Contoh &amp; latihan</h4>
<p>Misal x(double black) anak kiri 20(B), saudara w = 30(B) punya anak kiri 25(B) dan kanan 40(R). Karena anak luar w.right (40) berwarna RED, langsung masuk Kasus 4: 30 mewarisi warna 20 (B), 20 jadi B, 40 jadi B, Left-Rotate(20). Hasilnya akar 30(B), kiri 20(B) beranak x &amp; 25(B), kanan 40(B) — black-height pulih total dalam 1 rotasi! Latihan: Telusuri RB-Delete-Fixup ketika x(double black) anak kiri 10(R), saudara w = 20(B) memiliki kedua anak 15(B) dan 25(B).</p>
<h4>Batas Cakupan</h4>
<p>Membahas empat kasus standar Cormen untuk x sebagai anak kiri; sisi kanan adalah cermin persisnya.</p>
<h4>Keterkaitan</h4>
<p>Menuntaskan mekanisme RB-Delete dari Subbab A dan menjelaskan jaminan O(1) rotasi pada Subbab C. Rujukan: Cormen dkk., Introduction to Algorithms, Edisi ke-4 (2022), §13.4; Goodrich dkk., Data Structures and Algorithms in Java, Edisi ke-6 (2014), §11.6.1.</p>
<h4>Kesalahan umum</h4>
<p>Lupa mengatur x.parent saat x adalah sentinel T.nil sebelum memanggil RB-Delete-Fixup; fixup membaca x.parent untuk menemukan saudara w dan induknya.</p>
</details>
<details>
<summary><h3>C. Jaminan Jumlah Rotasi Terikat O(1) pada Red-Black Tree</h3></summary>
<p><strong>Catatan:</strong> Mengapa sistem write-heavy menyukai batas rotasi konstan Red-Black Tree.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membuktikan bahwa RB-Insert memerlukan maksimal 2 rotasi dan RB-Delete memerlukan maksimal 3 rotasi.</p>
<h4>Poin bahasan</h4>
<ul><li>Pada RB-Insert-Fixup: hanya Kasus 1 yang mengulang ke atas (0 rotasi), sedangkan Kasus 2 + 3 hanya berjalan sekali (≤ 2 rotasi) lalu berhenti.</li><li>Pada RB-Delete-Fixup: hanya Kasus 2 yang mengulang ke atas (0 rotasi), sedangkan jalur terpanjang rotasi adalah Kasus 1 (1) → Kasus 3 (1) → Kasus 4 (1) = maksimal 3 rotasi.</li><li>Perbandingan kritis dengan Delete AVL yang bisa memicu hingga Θ(log n) rotasi.</li><li>Implikasi pada sistem konkuren: lebih sedikit kunci/latch yang harus ditahan selama modifikasi.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Batas rotasi terikat konstan menyatakan bahwa meskipun fase pewarnaan ulang pada Red-Black Tree bisa merambat hingga O(log n) tingkat, jumlah perubahan topologi struktural (rotasi pointer) per operasi dibatasi konstanta mutlak.</p>
<h4>Rumus &amp; prosedur</h4>
<p>RB-Insert: ≤ 2 rotasi (O(1) rotasi), ≤ O(log n) recolor. RB-Delete: ≤ 3 rotasi (O(1) rotasi), ≤ O(log n) recolor. Sebaliknya, AVL Delete dapat memicu hingga ⌊h / 2⌋ = Θ(log n) rotasi.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada pohon berisi 10 juta simpul (h ≈ 46): saat Delete pada AVL terburuk, hingga ~20 simpul mengalami rotasi pointer sepanjang jalur ke akar. Pada Red-Black Tree, paling banyak 3 rotasi pointer yang pernah terjadi, sehingga bagian atas pohon tetap stabil. Latihan: Tunjukkan jalur transisi kasus RB-Delete-Fixup yang tepat membutuhkan 3 rotasi sekaligus, dan jelaskan mengapa Kasus 1 tidak bisa diikuti oleh Kasus 2 lalu Kasus 3 lagi.</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada batas jumlah rotasi; perbandingan menyeluruh dengan AVL dibahas pada Subbab D.</p>
<h4>Keterkaitan</h4>
<p>Menyimpulkan analisis Subbab B dan Bab 7 Subbab E serta menjadi argumen kunci pada perbandingan Subbab D dan Bab 17. Rujukan: Cormen dkk., Introduction to Algorithms, Edisi ke-4 (2022), §13.3–13.4; Sedgewick &amp; Wayne, Algorithms, Edisi ke-4 (2011), §3.3.</p>
<h4>Kesalahan umum</h4>
<p>Mengira bahwa total kompleksitas waktu RB-Insert/Delete adalah O(1) karena rotasinya O(1); penelusuran posisi dari akar dan recoloring ke atas tetap memakan O(log n).</p>
</details>
<details>
<summary><h3>D. Perbandingan Kuantitatif: AVL Tree vs Red-Black Tree</h3></summary>
<p><strong>Catatan:</strong> Menimbang kecepatan lookup melawan biaya penyeimbangan pada beban kerja nyata.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membandingkan AVL Tree dan Red-Black Tree di lima dimensi: tinggi maksimum, lookup, insert/delete, memori metadata, dan konkurensi.</p>
<h4>Poin bahasan</h4>
<ul><li>Tinggi maksimum: AVL ≤ 1,44 log₂ n vs Red-Black ≤ 2,00 log₂ n.</li><li>Kecepatan Lookup: AVL unggul tipis (~10–25% lebih sedikit perbandingan pada data sangat besar).</li><li>Biaya Tulis/Hapus: Red-Black unggul (≤ 2 rotasi insert, ≤ 3 rotasi delete) vs AVL (hingga O(log n) rotasi delete).</li><li>Metadata per simpul: AVL butuh 2 bit BF (atau 1 byte height), Red-Black cukup 1 bit warna (bisa disematkan ke LSB pointer).</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Pemilihan antara AVL dan Red-Black Tree adalah trade-off klasik antara keketatan keseimbangan (mempercepat pembacaan) dan kelonggaran keseimbangan (meminimalkan rotasi saat penulisan).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pada n = 2²⁰ (1 juta): tinggi ideal = 20, tinggi terburuk AVL = 28, tinggi terburuk Red-Black = 39. Biaya rotasi Delete: AVL = O(log n), Red-Black = O(1) (≤ 3).</p>
<h4>Contoh &amp; latihan</h4>
<p>Untuk basis data in-memory yang di-build sekali dan dibaca 100 juta kali per jam, AVL memberi lintasan rata-rata sedikit lebih pendek. Untuk peta memori dinamis yang mengalami 50.000 insert/delete per detik, Red-Black memangkas rotasi hingga 3–5× dan lebih ramah terhadap lock/path-copying. Latihan: Rekomendasikan AVL atau Red-Black beserta alasannya untuk: (1) kamus kata statis yang hanya dimuat saat startup; (2) tabel timer aktif jaringan yang menambah dan membatalkan ribuan timer per detik.</p>
<h4>Batas Cakupan</h4>
<p>Terbatas pada perbandingan AVL vs Red-Black di RAM; struktur berbasis disk dibahas pada Bab 10.</p>
<h4>Keterkaitan</h4>
<p>Menyatukan seluruh analisis Bab 6 dan Bab 7–8 serta mendasari studi kasus pustaka produksi pada Subbab E dan matriks Bab 18. Rujukan: Goodrich dkk., Data Structures and Algorithms in Java, Edisi ke-6 (2014), §11.3 &amp; §11.6; Weiss, Data Structures and Algorithm Analysis in C++, Edisi ke-4 (2014), §4.4.</p>
<h4>Kesalahan umum</h4>
<p>Menyangka perbedaan kecepatan lookup antara AVL dan Red-Black mencapai orde magnitudo; keduanya sama-sama O(log n) dan selisihnya hanya faktor konstan kecil.</p>
</details>
<details>
<summary><h3>E. Adopsi Red-Black Tree di Industri: C++ std::map dan Kernel Linux</h3></summary>
<p><strong>Catatan:</strong> Melihat alasan pustaka standar dan kernel sistem operasi memilih Red-Black Tree.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menjelaskan bagaimana C++ std::map/std::set dan Kernel Linux (CFS, epoll, VMA) mengimplementasikan serta memanfaatkan Red-Black Tree.</p>
<h4>Poin bahasan</h4>
<ul><li>C++ STL (std::map, std::set): menjamin O(log n) worst-case dan stabilitas iterator selama insert/delete.</li><li>Kernel Linux rbtree (include/linux/rbtree.h): intrusive node (struct rb_node tertanam di struct data, tanpa alokasi wrapper).</li><li>Pointer tagging di Linux: bit 0 dari __rb_parent_color menyimpan warna (0=RED, 1=BLACK) karena pointer ter-align ≥ 4 byte (0 byte tambahan!).</li><li>Penggunaan nyata: Completely Fair Scheduler (mengambil task dengan vruntime terkecil O(1) via cached rb_leftmost), epoll, dan Virtual Memory Areas.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Intrusive Red-Black Tree menanamkan struct rb_node langsung di dalam objek pengguna dan memanfaatkan bit terendah pointer parent (yang selalu 0 akibat alignment memori) untuk menyimpan bit warna tanpa overhead byte ekstra.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pada struct rb_node 64-bit: __rb_parent_color (8 B) + *rb_right (8 B) + *rb_left (8 B) = 24 byte total. Warna diekstrak via (__rb_parent_color &amp; 1) dan alamat parent via (__rb_parent_color &amp; ~3UL).</p>
<h4>Contoh &amp; latihan</h4>
<p>Di Linux CFS (atau EEVDF), ratusan proses aktif disimpan terurut berdasarkan virtual runtime di dalam rbtree, dengan pointer cached leftmost menunjuk langsung ke proses berikutnya yang berhak mendapat CPU dalam O(1), sementara insert/requeue hanya butuh ≤ 2–3 rotasi. Latihan: Hitung persentase penghematan memori pada 1.000.000 simpul struct rb_node 64-bit jika bit warna disematkan ke LSB pointer parent dibanding menambah 1 field `int color` (4 byte + 4 byte alignment padding).</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada desain struktur Red-Black Tree di pustaka dan kernel; detail algoritma penjadwalan proses berada di luar cakupan.</p>
<h4>Keterkaitan</h4>
<p>Mengakhiri pembahasan Red-Black Tree Bab 7–8 dengan bukti adopsi produksi nyata dan relevan dengan optimasi memori Bab 15. Rujukan: Cormen dkk., Introduction to Algorithms, Edisi ke-4 (2022), §13.1; Sedgewick &amp; Wayne, Algorithms, Edisi ke-4 (2011), §3.3.</p>
<h4>Kesalahan umum</h4>
<p>Mengalokasikan node wrapper terpisah di dalam kernel (yang tak punya GC dan harus menghindari fragmentasi); pendekatan intrusive + pointer tagging memangkas alokasi dan overhead byte.</p>
</details>
</details>

<details>
<summary><h2>Bab 9: Augmentasi Tree, Splay Tree, dan Treap</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengeksplorasi cara memperkaya BST dengan atribut tambahan (Order-Statistic &amp; Interval Tree) serta varian adaptif/acak seperti Splay Tree dan Treap.</p>
<details>
<summary><h3>A. Metodologi Augmentasi Pohon dan Order-Statistic Tree</h3></summary>
<p><strong>Catatan:</strong> Menjawab kueri elemen ke-k dan peringkat kunci dalam O(log n).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menerapkan metodologi 4 langkah augmentasi Cormen untuk membangun Order-Statistic Tree dengan operasi OS-Select dan OS-Rank.</p>
<h4>Poin bahasan</h4>
<ul><li>4 langkah augmentasi: (1) pilih struktur dasar (RB Tree), (2) tentukan info tambahan (size), (3) verifikasi bisa dipelihara saat modifikasi/rotasi, (4) buat operasi baru.</li><li>Atribut size(x) = size(x.left) + size(x.right) + 1 (dengan size(T.nil) = 0).</li><li>OS-Select(x, i): mencari elemen terkecil ke-i dalam O(log n) memakai r = size(x.left) + 1.</li><li>OS-Rank(T, x): menghitung peringkat Inorder simpul x dalam O(log n) dengan naik ke akar.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Order-Statistic Tree adalah Red-Black Tree yang diaugmentasi dengan field x.size pada tiap simpul yang mencatat jumlah simpul internal di dalam subtree berakar x.</p>
<h4>Rumus &amp; prosedur</h4>
<p>OS-Select(x, i): r ← x.left.size + 1; jika i == r return x; elif i &lt; r return OS-Select(x.left, i); else return OS-Select(x.right, i − r). Saat Left-Rotate(x) ke y: y.size ← x.size; x.size ← x.left.size + x.right.size + 1 (O(1)!).</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada pohon berakar 26 (size=7) dengan anak kiri 17 (size=4: kiri 14(size=2), kanan 21(size=1)) dan anak kanan 41 (size=2): mencari elemen ke-3 (OS-Select(26, 3)) melihat r = 4 + 1 = 5; karena 3 &lt; 5 turun ke 17; di 17, r = 2 + 1 = 3 == 3 → langsung ketemu kunci 17! Latihan: Telusuri OS-Select(root, 6) dan OS-Rank(T, 21) pada Order-Statistic Tree di contoh di atas.</p>
<h4>Batas Cakupan</h4>
<p>Membahas Order-Statistic Tree berbasis Red-Black; implementasi interval dibahas pada Subbab B.</p>
<h4>Keterkaitan</h4>
<p>Memperlihatkan cara memperkaya Red-Black Tree Bab 7–8 dengan pembaruan atribut rotasi dari Bab 5 Subbab B. Rujukan: Cormen dkk., Introduction to Algorithms, Edisi ke-4 (2022), §14.1–14.2; Goodrich dkk., Data Structures and Algorithms in Java, Edisi ke-6 (2014), §11.2.</p>
<h4>Kesalahan umum</h4>
<p>Menyimpan peringkat (rank) absolut di tiap simpul alih-alih ukuran subtree (size); menyisipkan 1 elemen terkecil akan memaksa pembaruan rank seluruh n simpul (Θ(n)).</p>
</details>
<details>
<summary><h3>B. Interval Tree: Pencarian Tumpang-Tindih Interval dalam O(log n)</h3></summary>
<p><strong>Catatan:</strong> Mengindeks rentang waktu [low, high] seperti jadwal rapat atau segmen memori.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Merancang Interval Tree berbasis Red-Black Tree dengan atribut max_high untuk menemukan interval yang tumpang tindih dalam O(log n).</p>
<h4>Poin bahasan</h4>
<ul><li>Kunci utama pengurutan BST adalah batas bawah interval (i.low).</li><li>Atribut augmentasi x.max = max(x.int.high, x.left.max, x.right.max).</li><li>Interval-Search(T, i): jika x.left ≠ NIL dan x.left.max ≥ i.low, turun ke kiri; jika tidak, turun ke kanan.</li><li>Teorema: jika pencarian membelok ke kiri namun tak menemukan kecocokan, dijamin tak ada kecocokan di kanan.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Interval Tree adalah Red-Black Tree di mana tiap simpul x menyimpan interval [x.low, x.high] (diurutkan berdasar x.low) dan atribut x.max berupa nilai high maksimum di seluruh subtree x.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Interval-Search(T, i): x ← T.root; selama x ≠ T.nil dan i tidak overlap x.int: jika x.left ≠ T.nil dan x.left.max ≥ i.low: x ← x.left; else x ← x.right; return x. Dua interval [a, b] dan [c, d] overlap ⇔ a ≤ d ∧ c ≤ b. Waktu O(log n).</p>
<h4>Contoh &amp; latihan</h4>
<p>Pohon menyimpan [16, 21](max=30) di akar, kiri [8, 9](max=23: anak [5, 8], [15, 23]), kanan [25, 30](max=30). Mencari overlap dengan i = [22, 25]: cek akar [16, 21] (tak overlap); cek x.left.max = 23 ≥ 22 → belok ke kiri [8, 9] (tak overlap), x.left.max([5,8]) = 8 &lt; 22 → belok kanan [15, 23] → overlap! (22 ≤ 23 ∧ 15 ≤ 25). Latihan: Telusuri Interval-Search untuk kueri i = [11, 14] pada Interval Tree di contoh di atas dan jelaskan ke mana arah belokan di tiap langkah.</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada Interval Tree untuk mencari 1 atau k interval tumpang tindih; struktur Segment Tree / Fenwick Tree berada di luar cakupan utama.</p>
<h4>Keterkaitan</h4>
<p>Mengaplikasikan teorema augmentasi Subbab A pada data interval 2D serta menjadi latar untuk skenario penjadwalan Bab 18 Subbab D. Rujukan: Cormen dkk., Introduction to Algorithms, Edisi ke-4 (2022), §14.3; Sedgewick &amp; Wayne, Algorithms, Edisi ke-4 (2011), §3.3.</p>
<h4>Kesalahan umum</h4>
<p>Mengira bahwa bila pencarian berbelok ke kiri karena x.left.max ≥ i.low lalu tidak menemukan overlap, algoritma harus melakukan backtracking ke kanan; teorema Cormen §14.3 membuktikan backtracking tidak pernah diperlukan untuk mencari satu kecocokan.</p>
</details>
<details>
<summary><h3>C. Splay Tree: Prinsip Move-to-Root (Zig, Zig-Zig, Zig-Zag) dan Amortisasi O(log n)</h3></summary>
<p><strong>Catatan:</strong> Menyesuaikan bentuk pohon secara dinamis mengikuti pola akses panas tanpa bit warna.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menjelaskan operasi Splaying (zig, zig-zig, zig-zag) pada Splay Tree beserta jaminan kompleksitas amortisasi O(log n).</p>
<h4>Poin bahasan</h4>
<ul><li>Tanpa metadata tinggi atau warna: Splay Tree cukup memakai pointer BST standar.</li><li>Setiap akses (Search, Insert, Delete) memindahkan simpul target ke akar melalui operasi Splay.</li><li>Tiga langkah Splay: Zig (anak akar), Zig-Zig (lurus: rotasi kakek dulu baru induk!), Zig-Zag (rotasi ganda).</li><li>Mengapa Zig-Zig harus merotasi kakek lebih dulu (berbeda dari move-to-root naif) demi jaminan amortisasi O(log n).</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Splay Tree (Sleator &amp; Tarjan, 1985) adalah BST penyeimbang mandiri yang memindahkan simpul yang baru diakses ke akar melalui urutan rotasi berpasangan (splaying) sehingga item yang sering diakses tetap dekat dengan akar.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah Splay(x): jika x.p == root → Zig (1 rotasi); jika x dan x.p searah (kiri-kiri atau kanan-kanan) → Zig-Zig (rotasi x.p dulu, lalu rotasi x); jika berlawanan arah → Zig-Zag (rotasi x dua kali). Biaya amortisasi per operasi adalah O(log n).</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada pohon miring 4 ← 3 ← 2 ← 1 (1 di paling kiri bawah): mengakses 1 memicu Zig-Zig(3, 2) lalu Zig-Zig ke atas, yang tidak hanya menaikkan 1 ke akar tetapi juga membelah kedalaman rantai hampir menjadi separuhnya (tinggi turun dari 3 menjadi 2). Latihan: Bandingkan hasil pohon saat memindahkan simpul 1 ke akar dari rantai kiri 4 → 3 → 2 → 1 memakai Splay Zig-Zig vs rotasi tunggal berulang dari bawah (move-to-root naif).</p>
<h4>Batas Cakupan</h4>
<p>Terbatas pada mekanisme splaying dan intuisi amortisasi; pembuktian fungsi potensial rinci dapat merujuk pada literatur asli.</p>
<h4>Keterkaitan</h4>
<p>Menggunakan komposisi rotasi Bab 5 Subbab A–C untuk membentuk struktur cache-aware self-adjusting yang berbeda filosofi dari AVL/Red-Black. Rujukan: Weiss, Data Structures and Algorithm Analysis in C++, Edisi ke-4 (2014), §4.5; Goodrich dkk., Data Structures and Algorithms in Java, Edisi ke-6 (2014), §11.4.</p>
<h4>Kesalahan umum</h4>
<p>Memakai Splay Tree di lingkungan multi-thread read-heavy; karena operasi Search sekalipun mengubah struktur akar pohon, pembaca tidak bisa berjalan paralel tanpa lock tulis.</p>
</details>
<details>
<summary><h3>D. Treap (Tree + Heap): Keseimbangan Probabilistik via Prioritas Acak</h3></summary>
<p><strong>Catatan:</strong> Menggabungkan sifat BST dan Heap untuk meniru BST acak tanpa peduli urutan input.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Merancang struktur Treap yang menjaga keseimbangan probabilistik O(log n) hanya dengan rotasi tunggal sederhana.</p>
<h4>Poin bahasan</h4>
<ul><li>Setiap simpul menyimpan pasangan (key, priority), di mana priority dipilih acak seragam.</li><li>Invarian ganda: memenuhi sifat BST terhadap key dan sifat Max-Heap (atau Min-Heap) terhadap priority.</li><li>Insert: sisipkan sebagai daun sesuai key (BST), lalu rotasi ke atas (rotate up) selama priority anak &gt; induk.</li><li>Delete: rotasi simpul target ke bawah (pilih anak dengan priority lebih besar) hingga menjadi daun, lalu buang.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Treap adalah struktur data hibrida yang secara simultan merupakan BST berdasarkan atribut key dan Heap berdasarkan atribut priority acak.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Karena struktur Treap identik persis dengan BST yang dibangun dengan menyisipkan kunci dalam urutan prioritas menurun, maka untuk prioritas acak independen tinggi ekspektasinya adalah O(log n) (≈ 2,99 log₂ n) tanpa memandang urutan kedatangan kunci!</p>
<h4>Contoh &amp; latihan</h4>
<p>Sisip (key=10, prio=20) lalu (key=20, prio=50): 20 masuk kanan 10 secara BST. Karena prio(20)=50 &gt; prio(10)=20 (melanggar Max-Heap), lakukan Left-Rotate(10): kini 20 di akar (prio=50) dengan anak kiri 10 (prio=20) — kedua invarian BST dan Heap terpenuhi. Latihan: Simulasikan penyisipan berurutan ke Max-Treap kosong: (A, 30), (B, 10), (C, 50), (D, 40) dengan urutan kunci A &lt; B &lt; C &lt; D.</p>
<h4>Batas Cakupan</h4>
<p>Membahas Treap berbasis prioritas acak; implementasi Implicit Treap atau persiapan Heap murni dibahas pada Buku 05.</p>
<h4>Keterkaitan</h4>
<p>Menjembatani hasil BST acak Bab 4 Subbab D dengan teknik rotasi Bab 5 Subbab A dan menjadi pengantar konseptual Heap menuju Buku 05. Rujukan: Cormen dkk., Introduction to Algorithms, Edisi ke-4 (2022), §12.4; Sedgewick &amp; Wayne, Algorithms, Edisi ke-4 (2011), §3.2–3.3.</p>
<h4>Kesalahan umum</h4>
<p>Menggunakan generator acak ber-period pendek atau lupa mengganti prioritas acak saat membuat kunci, yang memicu benturan prioritas dan ketidakseimbangan.</p>
</details>
<details>
<summary><h3>E. Kapan Memilih Augmented BST, Splay Tree, atau Treap</h3></summary>
<p><strong>Catatan:</strong> Menentukan varian BST non-standar yang tepat untuk kebutuhan spesifik.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mengevaluasi skenario pemakaian Order-Statistic Tree, Interval Tree, Splay Tree, dan Treap dibanding AVL/Red-Black standar.</p>
<h4>Poin bahasan</h4>
<ul><li>Order-Statistic Tree: wajib saat butuh kueri rank/select ke-k dinamis selain lookup biasa.</li><li>Interval Tree: wajib untuk mendeteksi tumpang-tindih rentang waktu atau segmen 1D secara dinamis.</li><li>Splay Tree: unggul ketika 90% trafik hanya mengakses 10% kunci (akses sangat miring/temporal locality tinggi) di single-thread.</li><li>Treap: sangat mudah diimplementasikan serta mendukung operasi split dan merge dua pohon dalam O(log n).</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Pemilihan varian BST lanjutan bergantung pada apakah masalah membutuhkan kueri ekstra (rank/interval), optimasi pola akses miring (splay), atau kemudahan operasi pemisahan/penggabungan (treap).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Operasi split(T, k) dan merge(T₁, T₂) pada Treap berjalan dalam O(log n) — cukup sisipkan simpul dummy dengan priority +∞ di kunci k untuk membelah pohon dalam satu lintasan ke akar.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada sistem pemesanan ruang rapat dengan 50.000 reservasi aktif, Red-Black standar hanya bisa mencari waktu mulai eksak; mengaugmentasinya menjadi Interval Tree memungkinkan deteksi bentrok jadwal baru dalam ~16 perbandingan. Sementara di kompetisi pemrograman, Treap dipilih bila perlu membelah dan menggabung rentang pohon dalam O(log n). Latihan: Tentukan varian BST terbaik untuk: (1) mencari persentil ke-95 latensi secara dinamis dari aliran data masuk; (2) cache DNS lokal single-thread dengan 5% domain menerima 95% kueri.</p>
<h4>Batas Cakupan</h4>
<p>Menutup bahasan pohon pencarian biner lanjutan di RAM sebelum memasuki pohon multi-arah untuk disk pada Bab 10.</p>
<h4>Keterkaitan</h4>
<p>Merangkum Bab 9 Subbab A–D dan menjadi masukan untuk matriks keputusan Bab 18 Subbab A. Rujukan: Cormen dkk., Introduction to Algorithms, Edisi ke-4 (2022), §14.1–14.3; Weiss, Data Structures and Algorithm Analysis in C++, Edisi ke-4 (2014), §4.5.</p>
<h4>Kesalahan umum</h4>
<p>Mengimplementasikan Splay Tree atau Treap untuk kamus umum multi-thread di produksi padahal pustaka standar sudah menyediakan Red-Black atau B-Tree yang lebih aman.</p>
</details>
</details>

<details>
<summary><h2>Bab 10: B-Tree dan B+-Tree (Multiway Search Tree)</h2></summary>
<p><strong>Catatan:</strong> B-Tree dan B+-Tree mengoptimalkan akses blok disk dengan faktor percabangan tinggi agar tinggi pohon tetap dangkal pada skala jutaan hingga miliaran kunci.</p>
<details>
<summary><h3>A. Motivasi I/O Disk dan Faktor Percabangan vs Binary Tree</h3></summary>
<p><strong>Catatan:</strong> Satu pembacaan halaman disk 4–16 KiB mengambil ratusan kunci sekaligus sehingga node lebar jauh lebih cepat daripada pointer-chasing biner.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menghitung perbedaan jumlah akses disk antara BST biner dan B-Tree berfaktor percabangan besar.</p>
<h4>Poin bahasan</h4>
<ul><li>Hierarki memori: RAM (~100 ns) vs NVMe (~50 µs) vs HDD (~5–10 ms)</li><li>Halaman (page) 4–16 KiB menampung ratusan kunci dan pointer anak</li><li>Perbandingan tinggi log₂(n) pada BST vs log_t(n) pada multiway tree</li><li>Lokalitas spasial dalam satu halaman memori</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Faktor percabangan (fan-out) B adalah jumlah maksimum anak per node internal. Jika halaman berukuran P bita, kunci K bita, dan pointer A bita, batas pasangan per node ialah sekitar P / (K + A).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Dengan n = 10⁹ kunci: tinggi AVL ≈ 1,44·log₂(10⁹) ≈ 43 level (43 I/O terburuk). Pada B-Tree dengan fan-out b = 500, tinggi ≤ ⌈log₅₀₀(10⁹)⌉ = 4 level; halaman atas di-cache di RAM sehingga tersisa 1–2 I/O.</p>
<h4>Contoh &amp; latihan</h4>
<p>Halaman 4.096 bita (header 64 bita), kunci 8 bita, pointer 8 bita: kapasitas maks = ⌊(4.096 − 64) / 16⌋ = 252 entri. Dengan isi 70%, fan-out ≈ 176. Untuk n = 50.000.000, 176³ = 5.451.776 dan 176⁴ ≈ 9,59×10⁸, sehingga tinggi = 4 level. Latihan: Hitung jumlah level untuk n = 2.000.000.000 kunci jika halaman 8.192 bita (header 128 bita) menyimpan kunci 8 bita dan pointer 8 bita pada tingkat isi 60%.</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada model halaman blok dan fan-out; protokol B-Link concurrency dibahas di Bab 17.</p>
<h4>Keterkaitan</h4>
<p>Melanjutkan perbandingan pohon memori internal (Bab 5–9) menuju pohon berbasis blok; rujukan: Thomas H. Cormen dkk., Introduction to Algorithms, Ed. 4 (2022), §18.1; Martin Kleppmann, Designing Data-Intensive Applications (2017), Bab 3.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap Big-O CPU identik dengan waktu nyata di disk, padahal satu akses disk mendominasi ribuan perbandingan kunci di RAM.</p>
</details>
<details>
<summary><h3>B. Definisi Formal B-Tree berderajat minimum t dan Batas Tinggi O(log_t n)</h3></summary>
<p><strong>Catatan:</strong> B-Tree berderajat minimum t ≥ 2 memaksa setiap node selain akar terisi [t − 1, 2t − 1] kunci dan semua daun berada pada kedalaman sama.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu memverifikasi aksioma B-Tree derajat minimum t dan menurunkan batas tinggi maksimum.</p>
<h4>Poin bahasan</h4>
<ul><li>Lima properti formal B-Tree derajat minimum t ≥ 2</li><li>Kunci per node: [t − 1, 2t − 1] (akar minimal 1 kunci bila tak kosong)</li><li>Semua daun pada kedalaman h yang sama (perfectly height-balanced)</li><li>Batas atas tinggi h ≤ log_t((n + 1)/2)</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Pada B-Tree derajat minimum t ≥ 2: setiap node x punya x.n kunci terurut menaik, x.n + 1 anak bila internal, kunci pemisah membatasi subpohon anak, semua daun berkedalaman h, dan t − 1 ≤ x.n ≤ 2t − 1 (kecuali akar: 1 ≤ akar.n ≤ 2t − 1).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Jumlah kunci minimum untuk tinggi h ≥ 1 terjadi saat akar punya 1 kunci dan node lain punya t − 1 kunci: n ≥ 2t^h − 1, sehingga h ≤ ⌊log_t((n + 1)/2)⌋.</p>
<h4>Contoh &amp; latihan</h4>
<p>Untuk t = 4 dan tinggi h = 3: kunci minimum = 2·4³ − 1 = 127, maksimum (penuh 7 kunci/node, 8 anak) = 8⁴ − 1 = 4.095. Jika t = 100 dan n = 10⁶, maka h ≤ ⌊log₁₀₀(500.000,5)⌋ = 2. Latihan: Tentukan rentang jumlah kunci yang sah pada B-Tree berderajat minimum t = 3 dan tinggi h = 2.</p>
<h4>Batas Cakupan</h4>
<p>Menggunakan konvensi derajat minimum t (CLRS), bukan order M (Knuth).</p>
<h4>Keterkaitan</h4>
<p>Menjadi landasan operasi sisip (Subbab 10.C) dan hapus (Subbab 10.D); rujukan: Thomas H. Cormen dkk., Introduction to Algorithms, Ed. 4 (2022), §18.1; Mark Allen Weiss, Data Structures and Algorithm Analysis in C++, Ed. 4 (2014), §4.7.</p>
<h4>Kesalahan umum</h4>
<p>Mencampuradukkan derajat minimum t (maks 2t − 1 kunci) dengan order M (maks M anak dan M − 1 kunci), yang membuat syarat split meleset setengah.</p>
</details>
<details>
<summary><h3>C. Pencarian B-Tree dan Penyisipan Proaktif B-Tree-Split-Child</h3></summary>
<p><strong>Catatan:</strong> Penyisipan proaktif memecah node penuh (2t − 1 kunci) saat turun dari akar sehingga tidak pernah memerlukan pemecahan berantai ke atas.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menelusuri B-Tree-Search dan B-Tree-Insert dengan pemecahan proaktif satu lintasan.</p>
<h4>Poin bahasan</h4>
<ul><li>Binary search di array kunci node: O(log t) CPU, O(1) I/O per level</li><li>B-Tree-Split-Child membagi node penuh (2t − 1) menjadi dua node (t − 1)</li><li>Promosi kunci median ke-t ke induk (atau akar baru bila akar penuh)</li><li>Single-pass downward tanpa backtracking</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>B-Tree-Split-Child(x, i) mengambil anak penuh y = x.c_i (2t − 1 kunci), membuat node baru z, memindahkan t − 1 kunci terbesar ke z, menaikkan median y.key_t ke x.key_i, dan memindahkan t anak kanan bila internal.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Jika akar r penuh, buat akar baru s dengan anak r lalu Split-Child(s, 1). 2) Turun menuju daun; sebelum masuk ke anak penuh c_i, panggil Split-Child lebih dulu agar tujuan punya &lt; 2t − 1 kunci.</p>
<h4>Contoh &amp; latihan</h4>
<p>Untuk t = 2 (maks 3 kunci), akar [10, 20, 30] dan sisip 25: Split-Child mengangkat 20 ke akar baru [20] dengan anak kiri [10] dan kanan [30], lalu 25 masuk ke kanan menjadi [25, 30]. Latihan: Dengan t = 3 (maks 5 kunci), mulai dari akar [10, 20, 30, 40, 50], sisipkan 35 lalu 60 dan tulis keadaan akhir semua node.</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada penyisipan proaktif satu lintasan; varian bottom-up hanya dicatat sebagai alternatif.</p>
<h4>Keterkaitan</h4>
<p>Berpasangan dengan operasi hapus (Subbab 10.D) dan paralel dengan 2-3 tree (Bab 7); rujukan: Thomas H. Cormen dkk., Introduction to Algorithms, Ed. 4 (2022), §18.2; Robert Sedgewick &amp; Kevin Wayne, Algorithms, Ed. 4 (2011), §6.2.</p>
<h4>Kesalahan umum</h4>
<p>Menunda split hingga daun padahal induk juga penuh, atau lupa memindahkan t pointer anak kanan saat memecah node internal.</p>
</details>
<details>
<summary><h3>D. Penghapusan pada B-Tree: Borrow dari Saudara dan Merge</h3></summary>
<p><strong>Catatan:</strong> Penghapusan proaktif menjamin setiap node yang dilalui saat turun memiliki minimal t kunci agar penghapusan tidak melanggar batas bawah t − 1.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu memilih antara kasus daun, predecessor/successor internal, borrow, dan merge saat menghapus kunci.</p>
<h4>Poin bahasan</h4>
<ul><li>Kasus 1: hapus langsung di daun (node dijamin ≥ t kunci)</li><li>Kasus 2a/2b: ganti kunci internal dengan predecessor/successor bila anak punya ≥ t kunci</li><li>Kasus 2c: bila kedua anak mengapit k punya t − 1 kunci, gabungkan keduanya + k</li><li>Kasus 3: sebelum turun ke anak c_i berjumlah t − 1, borrow dari saudara ≥ t atau merge</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Sebelum turun ke anak c_i dengan t − 1 kunci: bila saudara langsung punya ≥ t kunci, turunkan pemisah induk ke c_i dan naikkan ujung saudara ke induk (borrow). Bila kedua saudara punya t − 1 kunci, gabungkan c_i, pemisah induk, dan satu saudara menjadi 2t − 1 kunci (merge).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Kompleksitas penghapusan B-Tree ialah O(t · log_t n) operasi CPU dan O(log_t n) disk I/O.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada t = 3 (min 2 kunci), induk [..., 25, ...], c₁ = [10, 15], c₂ = [30, 35, 40]. Untuk menghapus 10 di c₁: karena c₂ punya 3 ≥ t kunci, borrow menurunkan 25 ke c₁ ([10, 15, 25]) dan menaikkan 30 ke induk (c₂ = [35, 40]). Lalu hapus 10 → c₁ = [15, 25]. Latihan: Pada t = 2, induk [20], anak kiri [10], anak kanan [30]. Hapus 10 dengan langkah merge dan jelaskan bagaimana tinggi pohon berkurang 1.</p>
<h4>Batas Cakupan</h4>
<p>Mengikuti single-pass downward deletion (CLRS); tidak membahas tombstone pada LSM-Tree.</p>
<h4>Keterkaitan</h4>
<p>Melengkapi B-Tree (Subbab 10.B–10.C) dan kontras dengan B+-Tree (Subbab 10.E); rujukan: Thomas H. Cormen dkk., Introduction to Algorithms, Ed. 4 (2022), §18.3; Mark Allen Weiss, Data Structures and Algorithm Analysis in C++, Ed. 4 (2014), §4.7.</p>
<h4>Kesalahan umum</h4>
<p>Menghapus kunci dari node berjumlah t − 1 tanpa borrow/merge dulu, atau lupa menurunkan kunci pemisah induk saat merge.</p>
</details>
<details>
<summary><h3>E. B+-Tree: Kunci Pemisah di Internal dan Daun Berantai untuk Range Scan</h3></summary>
<p><strong>Catatan:</strong> B+-Tree menyimpan seluruh payload/RID hanya di node daun yang terhubung berantai sehingga range scan cukup menelusuri daun secara sekuensial.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu membedakan tata letak node internal dan daun pada B+-Tree serta menelusuri range query.</p>
<h4>Poin bahasan</h4>
<ul><li>Node internal hanya berisi routing keys + pointer anak (tanpa payload baris)</li><li>Node daun menyimpan seluruh (key, value/RID) dan terhubung via sibling pointer</li><li>Fan-out internal lebih tinggi daripada B-Tree</li><li>Range query [a, b]: satu lookup ke daun a + scan linear O(k)</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Pada B+-Tree, node internal hanya menyimpan kunci pemisah dan pointer anak, sedangkan semua kunci beserta nilai/RID berada di daun yang tertaut lewat pointer `next` (dan sering `prev`).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Jika payload berukuran R bita, fan-out internal B+-Tree meningkat tajam menjadi ≈ P / (K + A). Biaya range query [a, b] dengan k hasil ialah O(log_B n + k / B_leaf) pembacaan halaman.</p>
<h4>Contoh &amp; latihan</h4>
<p>Halaman 4.096 bita (header 64 bita), kunci 8 bita, pointer 8 bita, payload 240 bita: B-Tree butuh 256 bita/entri internal (fan-out maks 15). B+-Tree hanya butuh 16 bita/entri internal (fan-out maks 252), sehingga 3 level menampung &gt; 15 juta kunci. Latihan: Daun B+-Tree menyimpan [10, 12, 15] -&gt; [18, 22, 25] -&gt; [30, 35]. Telusuri `WHERE key BETWEEN 14 AND 26` dan hitung jumlah daun yang dikunjungi.</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada struktur B+-Tree; optimasi page split, fill factor, dan clustered index dibahas di Bab 12.</p>
<h4>Keterkaitan</h4>
<p>Menjadi jembatan dari teori ke indeks basis data (Bab 12); rujukan: Abraham Silberschatz, Henry F. Korth, &amp; S. Sudarshan, Database System Concepts, Ed. 7 (2019), Bab 14; Martin Kleppmann, Designing Data-Intensive Applications (2017), Bab 3.</p>
<h4>Kesalahan umum</h4>
<p>Menghapus kunci pemandu di node internal B+-Tree saat kunci dihapus di daun, padahal kunci internal boleh tetap menjadi pembatas rute yang sah.</p>
</details>
<details>
<summary><h3>F. Perbandingan B-Tree, B+-Tree, dan Red-Black Tree dalam Pemilihan Sistem</h3></summary>
<p><strong>Catatan:</strong> Red-Black Tree unggul untuk data in-memory dengan pointer stability, sedangkan B+-Tree unggul untuk penyimpanan blok maupun index cache-aware.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu memilih antara Red-Black Tree, B-Tree, dan B+-Tree berdasar media penyimpanan dan pola kueri.</p>
<h4>Poin bahasan</h4>
<ul><li>Alokasi: 1 node per objek (RB) vs 1 halaman per banyak kunci (B/B+)</li><li>Range scan: pointer chasing (RB) vs sequential leaf scan (B+-Tree)</li><li>B-Tree in-memory (mis. BTreeMap Rust) mengalahkan RB Tree berkat cache line CPU</li><li>Kebutuhan pointer stability vs efisiensi memori</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Kompromi utama ialah biaya pergeseran O(B) elemen di dalam array node (sangat cepat di L1 cache) melawan biaya cache miss / disk I/O saat melompati pointer antar-node.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pada node B-Tree berukuran 64–256 bita di RAM, pergeseran 15–30 kunci sangat cepat di L1 cache sehingga B-Tree in-memory sering 2–4× lebih cepat daripada Red-Black Tree.</p>
<h4>Contoh &amp; latihan</h4>
<p>Untuk 10.000.000 integer 64-bit di RAM: RB Tree butuh ~400 MB dengan ~20 cache miss acak per lookup. B-Tree node 256 bita (B=15) hanya butuh ~4–5 hop cache line dan jauh lebih cepat untuk iterasi rentang. Latihan: Pilih struktur terbaik untuk: (a) std::map C++ yang menjamin referensi elemen tetap valid saat insert, dan (b) indeks SQL 500 juta baris di SSD.</p>
<h4>Batas Cakupan</h4>
<p>Terbatas pada perbandingan RB, B-Tree, dan B+-Tree; Hash Table dan Trie dirangkum di Bab 12 dan Bab 18.</p>
<h4>Keterkaitan</h4>
<p>Menutup pohon pencarian seimbang berbasis kunci terurut sebelum masuk ke Trie (Bab 11); rujukan: Martin Kleppmann, Designing Data-Intensive Applications (2017), Bab 3; Thomas H. Cormen dkk., Introduction to Algorithms, Ed. 4 (2022), §13.1 &amp; §18.1.</p>
<h4>Kesalahan umum</h4>
<p>Memakai B-Tree in-memory saat kode pemanggil menyimpan pointer langsung ke elemen dan mengharapkan alamatnya tidak bergeser saat insert/split.</p>
</details>
</details>
<details>
<summary><h2>Bab 11: Trie dan Radix Tree (Pohon Pencarian String)</h2></summary>
<p><strong>Catatan:</strong> Trie memisahkan kunci string per karakter sehingga waktu pencarian bergantung pada panjang string L, bukan jumlah kata n.</p>
<details>
<summary><h3>A. BST O(L log n) vs Trie O(L): Dekomposisi Kunci Berbasis Prefiks</h3></summary>
<p><strong>Catatan:</strong> Pencarian string pada BST membandingkan hingga L karakter di setiap O(log n) node, sedangkan Trie mengonsumsi tiap karakter sekali dalam O(L) langkah.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menjelaskan mengapa Trie menghilangkan faktor log n pada pencarian string.</p>
<h4>Poin bahasan</h4>
<ul><li>Biaya perbandingan string O(L) di tiap node BST pada prefiks bersama panjang</li><li>Dekomposisi kunci karakter demi karakter dari akar</li><li>Prefix sharing menghemat perbandingan ulang</li><li>Terbatas pada kunci sekuensial (string, bit, byte)</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Pada BST berisi n string berpanjang L, pencarian memakan O(L log n) karena tiap node membandingkan hingga L karakter. Pada Trie, tiap sisi dilabeli satu simbol dari alfabet Σ sehingga pencarian mengunjungi ≤ L node.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Kompleksitas waktu pencarian, penyisipan, dan penghapusan Trie ialah Θ(L) jika transisi anak berbiaya O(1), independen terhadap jumlah kunci n.</p>
<h4>Contoh &amp; latihan</h4>
<p>Untuk n = 1.048.576 URL berprefiks sama sepanjang 34 karakter + 10 karakter ID (L = 44): BST melakukan ~20 perbandingan string × 34+ karakter ≈ 700 perbandingan karakter. Trie melewati 34 node prefiks sekali saja dan selesai dalam 44 langkah. Latihan: Hitung rasio perkiraan perbandingan karakter antara BST seimbang (n = 2²⁰) dan Trie untuk kata berpanjang L = 25 yang berbagi 15 karakter prefiks pertama.</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada kompleksitas teoretis string; aspek memori dibahas di Subbab 11.B.</p>
<h4>Keterkaitan</h4>
<p>Membuka topik Trie sesuai Batas Cakupan dan kontras terhadap BST (Bab 3); rujukan: Robert Sedgewick &amp; Kevin Wayne, Algorithms, Ed. 4 (2011), §5.2; Michael T. Goodrich, Roberto Tamassia, &amp; Michael H. Goldwasser, Data Structures and Algorithms in Java, Ed. 6 (2014), §13.3.</p>
<h4>Kesalahan umum</h4>
<p>Menyamakan perbandingan integer O(1) di BST dengan perbandingan string, sehingga melupakan faktor L pada O(L log n).</p>
</details>
<details>
<summary><h3>B. Struktur Node Trie: Array Berukuran |Σ| vs Hash Map vs Sorted Array</h3></summary>
<p><strong>Catatan:</strong> Pemilihan struktur anak pada node Trie menentukan keseimbangan antara kecepatan akses O(1) dan pemborosan memori per node.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menghitung jejak memori per node Trie untuk array tetap, hash map, dan sorted array.</p>
<h4>Poin bahasan</h4>
<ul><li>Fixed array berukuran |Σ| (26 untuk a–z, 256 untuk byte)</li><li>Hash map per node untuk alfabet Unicode besar</li><li>Sorted dynamic array + binary search untuk menghemat RAM</li><li>Flag is_end / payload pada node terminal</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Setiap node Trie menyimpan flag `is_end` dan peta transisi karakter c ∈ Σ ke anak. Pada fixed array, tiap node mengalokasikan |Σ| pointer meski hanya 1–2 slot terisi.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Memori total fixed array ialah N_node × (|Σ| × ukuran_pointer + ukuran_flag).</p>
<h4>Contoh &amp; latihan</h4>
<p>Kamus 100.000 kata ASCII (350.000 node): (a) array 26 pointer 8-bita ≈ 75,6 MB; (b) array 256 pointer ≈ 719,6 MB; (c) sorted vector (rata-rata 1,5 anak, ~40 bita/node) ≈ 14 MB. Latihan: Hitung kebutuhan memori 500.000 node Trie dengan alfabet ASCII-128 (pointer 8 bita) vs alfabet 26 huruf (indeks arena 4 bita).</p>
<h4>Batas Cakupan</h4>
<p>Terbatas pada representasi node standar; Ternary Search Trie dibahas di Subbab 11.E.</p>
<h4>Keterkaitan</h4>
<p>Menghubungkan desain node ke alokasi arena (Bab 15); rujukan: Robert Sedgewick &amp; Kevin Wayne, Algorithms, Ed. 4 (2011), §5.2; Michael T. Goodrich, Roberto Tamassia, &amp; Michael H. Goldwasser, Data Structures and Algorithms in Java, Ed. 6 (2014), §13.3.</p>
<h4>Kesalahan umum</h4>
<p>Memakai array berukuran 65.536 untuk UTF-16 secara naif per node, yang langsung menghabiskan ratusan megabita untuk sedikit kata.</p>
</details>
<details>
<summary><h3>C. Operasi Dasar Trie: Insert, Search, StartsWith, dan Delete Aman</h3></summary>
<p><strong>Catatan:</strong> Penghapusan kata pada Trie tidak boleh memutus jalur bagi kata lain yang berbagi prefiks pada cabang yang sama.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu mengimplementasikan insert, search exact, startsWith, dan delete tanpa merusak kata tetangga.</p>
<h4>Poin bahasan</h4>
<ul><li>Insert: buat node baru bila belum ada, tandai is_end = true di akhir</li><li>Search vs StartsWith: perbedaan pemeriksaan is_end</li><li>Delete: kata sebagai prefiks kata lain vs kata punya prefiks di atasnya</li><li>Pembersihan orphan nodes secara bottom-up saat delete</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>`search(w)` mengembalikan true hanya jika seluruh karakter w ditemukan dan `is_end == true`. `startsWith(p)` cukup memastikan seluruh karakter p ditemukan.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Saat menghapus w sepanjang L: set `is_end = false` di akhir, lalu saat unwind dari L − 1 ke 0 hapus anak `node.children[w[i]]` hanya jika `is_end == false` dan anaknya kosong.</p>
<h4>Contoh &amp; latihan</h4>
<p>Masukkan `apa` dan `apakah`. Menghapus `apa` hanya mengubah `is_end` di node `a` kedua menjadi `false` (node tetap ada karena punya anak `k`). Menghapus `apakah` kemudian membersihkan `h, a, k` hingga node di atasnya yang masih aktif. Latihan: Simulasikan isi Trie setelah: `insert(data)`, `insert(database)`, `insert(date)`, `delete(data)`, `search(data)`, `startsWith(dat)`.</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada Trie standar; penghapusan Radix Tree perlu edge merging.</p>
<h4>Keterkaitan</h4>
<p>Menjadi dasar autocomplete dan spell-check di Bab 13; rujukan: Robert Sedgewick &amp; Kevin Wayne, Algorithms, Ed. 4 (2011), §5.2; Michael T. Goodrich, Roberto Tamassia, &amp; Michael H. Goldwasser, Data Structures and Algorithms in Java, Ed. 6 (2014), §13.3.</p>
<h4>Kesalahan umum</h4>
<p>Langsung memutus pointer cabang dari akar saat menghapus kata tanpa memeriksa apakah masih ada anak lain atau penanda `is_end`.</p>
</details>
<details>
<summary><h3>D. Compressed Trie (Radix Tree / Patricia Trie) dengan Path Compression</h3></summary>
<p><strong>Catatan:</strong> Radix Tree memampatkan rantai node beranak tunggal menjadi satu sisi berlabel substring sehingga total node dibatasi 2n.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu melakukan penyisipan dan edge splitting pada Radix Tree.</p>
<h4>Poin bahasan</h4>
<ul><li>Masalah rantai panjang node berderajat-keluar 1 pada Trie standar</li><li>Path compression: label sisi berupa substring</li><li>Edge splitting saat kata baru berbagi sebagian prefiks label sisi</li><li>Batas jumlah node ≤ 2n</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Radix Tree melarang node internal non-terminal beranak tunggal dengan menggabungkan rantai karakter menjadi satu edge berlabel string. Node internal hanya muncul di titik percabangan atau akhir kata.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk n kunci (tanpa satu kunci menjadi prefiks lainnya), jumlah node internal ≤ n − 1 dan total node ≤ 2n − 1, tidak bergantung pada panjang string L.</p>
<h4>Contoh &amp; latihan</h4>
<p>Akar punya edge `komputer` (terminal). Menyisipkan `komponen` mencari Longest Common Prefix (`komp`), memecah edge menjadi `komp` menuju node internal baru, lalu bercabang menjadi `uter` (terminal lama) dan `onen` (terminal baru). Latihan: Gambarkan Radix Tree setelah menyisipkan `server`, `service`, `serialize`, dan `set`. Hitung total node dibanding Trie standar.</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada Radix Tree string; binary Radix Tree untuk IP dibahas di Subbab 13.C.</p>
<h4>Keterkaitan</h4>
<p>Mengatasi boros memori Trie standar (Subbab 11.B) dan mendasari LPM (Bab 13); rujukan: Robert Sedgewick &amp; Kevin Wayne, Algorithms, Ed. 4 (2011), §5.2; Michael T. Goodrich, Roberto Tamassia, &amp; Michael H. Goldwasser, Data Structures and Algorithms in Java, Ed. 6 (2014), §13.3.</p>
<h4>Kesalahan umum</h4>
<p>Lupa memindahkan status `is_end` atau payload asli dari ujung edge lama ke ujung cabang baru saat edge splitting.</p>
</details>
<details>
<summary><h3>E. Ternary Search Trie (TST): Kompromi Memori BST dan Kecepatan Prefiks Trie</h3></summary>
<p><strong>Catatan:</strong> Ternary Search Trie mengganti array |Σ| pointer dengan tepat tiga pointer (left, mid, right) per node.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menelusuri TST dan membandingkan ruangnya dengan Trie ber-array dan BST.</p>
<h4>Poin bahasan</h4>
<ul><li>Tiga cabang: left (&lt; char), mid (== char, lanjut i+1), right (&gt; char)</li><li>Ukuran node konstan kecil (1 char + 3 pointer + flag)</li><li>Kompleksitas pencarian O(L + log n) rata-rata</li><li>Efisien untuk alfabet besar seperti Unicode</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Setiap node TST menyimpan karakter `c`, flag akhir kata, serta `left` (lebih kecil pada indeks sama), `mid` (cocok, maju ke indeks + 1), dan `right` (lebih besar pada indeks sama).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Ukuran node TST konstan (~28–32 bita), tidak bergantung pada |Σ|.</p>
<h4>Contoh &amp; latihan</h4>
<p>Masukkan `cat`, `cup`, `bug`: akar `c`→mid `a`→mid `t`. `cup` di `c`→mid `a`, `u&gt;a`→right `u`→mid `p`. `bug` di `c`, `b&lt;c`→left `b`→mid `u`→mid `g`. Total 9 node (~288 bita) vs 9 node array-26 (~1.944 bita). Latihan: Telusuri pencarian `car` dan `bat` pada TST berisi `cat`, `cup`, dan `bug`.</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada TST standar; penyeimbangan ulang cabang horizontal hanya disinggung singkat.</p>
<h4>Keterkaitan</h4>
<p>Melengkapi Bab 11 sebelum aplikasi di Bab 12–13; rujukan: Robert Sedgewick &amp; Kevin Wayne, Algorithms, Ed. 4 (2011), §5.2; Thomas H. Cormen dkk., Introduction to Algorithms, Ed. 4 (2022), §12.2.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap `left` dan `right` memajukan indeks karakter string `i + 1`; hanya `mid` yang memajukan indeks karakter.</p>
</details>
</details>
<details>
<summary><h2>Bab 12: Aplikasi I — Indeks Basis Data (Database Indexes)</h2></summary>
<p><strong>Catatan:</strong> Mesin basis data relasional mengandalkan B+-Tree untuk melayani pencarian titik, pengurutan, dan kueri rentang secara efisien di disk.</p>
<details>
<summary><h3>A. Clustered Index vs Secondary Index (Non-Clustered) pada B+-Tree</h3></summary>
<p><strong>Catatan:</strong> Clustered index menyimpan baris tabel langsung di daun B+-Tree, sedangkan secondary index menyimpan rujukan kunci primer atau RID untuk lookup kedua.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu membedakan biaya pembacaan halaman antara clustered index, secondary index lookup, dan covering index.</p>
<h4>Poin bahasan</h4>
<ul><li>Clustered index: daun B+-Tree memuat baris lengkap terurut menurut primary key</li><li>Secondary index: daun menyimpan (secondary_key, primary_key/RID)</li><li>Bookmark lookup saat kolom SELECT tidak ada di secondary index</li><li>Covering index menghindari lookup kedua (index-only scan)</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Clustered index menyusun penyimpanan fisik baris tabel di daun B+-Tree kunci utamanya. Secondary index adalah B+-Tree terpisah yang daunnya hanya menyimpan pasangan kunci sekunder dan rujukan baris.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Lookup lewat clustered index = H_primary halaman; lewat secondary index non-covering = H_secondary + H_primary halaman per baris yang diambil.</p>
<h4>Contoh &amp; latihan</h4>
<p>Tabel `orders` (clustered height=4, secondary `customer_id` height=3): `SELECT * WHERE customer_id=42` (50 baris) butuh ~3 I/O indeks sekunder + hingga 50×4 probe clustered index. Covering index `(customer_id, total_amount)` untuk `SELECT total_amount` menghapus seluruh 50 probe tersebut. Latihan: Bandingkan pembacaan halaman terburuk untuk 20 baris lewat secondary index non-covering vs covering index (clustered height=4, secondary height=3).</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada indeks B+-Tree relasional; inverted index di luar cakupan.</p>
<h4>Keterkaitan</h4>
<p>Menerapkan B+-Tree (Subbab 10.E) pada storage engine nyata; rujukan: Abraham Silberschatz, Henry F. Korth, &amp; S. Sudarshan, Database System Concepts, Ed. 7 (2019), Bab 14; Martin Kleppmann, Designing Data-Intensive Applications (2017), Bab 3.</p>
<h4>Kesalahan umum</h4>
<p>Membuat indeks pada satu kolom lalu mengira `SELECT *` akan menjadi index-only scan.</p>
</details>
<details>
<summary><h3>B. Mengapa B+-Tree Unggul untuk BETWEEN, ORDER BY, dan LIKE 'abc%'</h3></summary>
<p><strong>Catatan:</strong> Keterurutan kunci pada daun B+-Tree dan tautan berantai memungkinkan kueri rentang dan pengurutan berjalan tanpa sorting tambahan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu mengevaluasi kesesuaian indeks komposit B+-Tree (leftmost prefix rule) untuk predikat SQL.</p>
<h4>Poin bahasan</h4>
<ul><li>Predikat BETWEEN / &lt; / &gt; via satu titik awal + scan daun</li><li>Penghapusan filesort untuk ORDER BY searah urutan indeks</li><li>Prefiks `LIKE 'abc%'` sebagai rentang leksikografis `['abc', 'abd')`</li><li>Aturan leftmost prefix pada indeks komposit `(A, B, C)`</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Pada indeks komposit `(A, B, C)`, entri diurutkan leksikografis dari kiri ke kanan. Kueri memanfaatkan indeks mulai dari prefiks paling kiri yang tidak terputus kondisi rentang.</p>
<h4>Rumus &amp; prosedur</h4>
<p>`WHERE A = x AND B &gt; y ORDER BY B` memakai `(A, B)` tanpa sorting; sebaliknya `WHERE B = y` tidak bisa melompat langsung karena nilai `B` tersebar di seluruh nilai `A`.</p>
<h4>Contoh &amp; latihan</h4>
<p>Indeks `(department, salary, hire_date)`: (1) `WHERE department='IT' AND salary BETWEEN 10 AND 20` efisien; (2) `WHERE department='IT' AND hire_date&gt;'2024-01-01'` hanya memakai `department` di indeks; (3) `WHERE name LIKE '%son'` gagal memakai B+-Tree standar karena wildcard di awal. Latihan: Evaluasi apakah indeks `(country, city, age)` optimal untuk: (a) `WHERE country='ID' ORDER BY city`, dan (b) `WHERE country IN ('ID','SG') AND age &gt; 25`.</p>
<h4>Batas Cakupan</h4>
<p>Terbatas pada B+-Tree single/composite index; tidak membahas GIN/GiST/bitmap.</p>
<h4>Keterkaitan</h4>
<p>Menjelaskan keunggulan fungsional B+-Tree atas Hash Index (Subbab 12.D); rujukan: Abraham Silberschatz, Henry F. Korth, &amp; S. Sudarshan, Database System Concepts, Ed. 7 (2019), Bab 14; Martin Kleppmann, Designing Data-Intensive Applications (2017), Bab 3.</p>
<h4>Kesalahan umum</h4>
<p>Menempatkan kolom berpredikat rentang di depan kolom kesetaraan pada indeks komposit, memutus leftmost prefix.</p>
</details>
<details>
<summary><h3>C. Page Split, Fill Factor, Fragmentasi, dan Write Amplification</h3></summary>
<p><strong>Catatan:</strong> Penyisipan kunci acak ke halaman B+-Tree penuh memicu page split 50-50 dan write amplification bila fill factor tidak diatur.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menghitung dampak page split pada kunci acak (UUIDv4) dibanding kunci sekuensial dan menentukan fill factor.</p>
<h4>Poin bahasan</h4>
<ul><li>Page split: halaman penuh dipecah dua (~50% isi awal)</li><li>Kunci acak (UUIDv4) vs kunci monotonik (auto-increment / UUIDv7)</li><li>Fill Factor (70%–85%) menyisakan ruang bagi UPDATE yang membesar</li><li>Write amplification: 1 baris 100 B memicu tulis halaman 16 KiB + WAL</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Page split terjadi saat halaman daun penuh menerima sisipan baru di tengah: sistem mengalokasikan halaman baru, memindahkan separuh kunci, memperbarui pointer daun, dan mempromosikan kunci pemisah.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Kunci sekuensial menaik menjaga utilisasi ~95–100% di halaman kanan terakhir; kunci acak murni (UUIDv4) menstabilkan utilisasi rata-rata sekitar ln(2) ≈ 69,3% dengan banyak split.</p>
<h4>Contoh &amp; latihan</h4>
<p>Tabel 100 juta baris (halaman 16 KiB): UUIDv4 acak (~69% isi) memakai ~44% lebih banyak halaman daripada kunci terurut (95%), dan tiap split menulis ulang 2 daun (32 KiB) + 1 induk (16 KiB) + WAL — write amplification &gt; 300× untuk baris 150 bita. Latihan: Tabel menerima 80% UPDATE yang memperpanjang VARCHAR dan 20% INSERT acak. Mengapa Fill Factor 75% mengurangi latensi dibanding 100%?</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada page split B+-Tree; tidak membahas MVCC/vacuum secara mendalam.</p>
<h4>Keterkaitan</h4>
<p>Mengaitkan split teoretis (Subbab 10.C) dengan performa disk (Subbab 10.A); rujukan: Martin Kleppmann, Designing Data-Intensive Applications (2017), Bab 3; Abraham Silberschatz, Henry F. Korth, &amp; S. Sudarshan, Database System Concepts, Ed. 7 (2019), Bab 14.</p>
<h4>Kesalahan umum</h4>
<p>Memakai UUIDv4 acak sebagai primary key clustered B+-Tree besar tanpa menyadari fragmentasi ~31% dan turunnya cache hit buffer pool.</p>
</details>
<details>
<summary><h3>D. Sinergi Buku 03: Kapan Memilih B+-Tree vs Hash Index di Basis Data</h3></summary>
<p><strong>Catatan:</strong> Hash Index memberi O(1) rata-rata untuk kesetaraan murni tetapi gagal pada pengurutan, rentang, dan prefiks tempat B+-Tree bersinar.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu memilih antara B+-Tree Index dan Hash Index berdasar pola kueri SQL.</p>
<h4>Poin bahasan</h4>
<ul><li>Kesetaraan (`=`): O(1) Hash vs O(log_B n) B+-Tree</li><li>Ketidakmampuan Hash Index pada `BETWEEN`, `&lt;`, `&gt;`, `ORDER BY`, `LIKE 'abc%'`</li><li>Keterbatasan crash-recovery pada beberapa Hash Index klasik</li><li>B+-Tree sebagai indeks serbaguna default di RDBMS</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Hash Index memetakan kunci lewat fungsi hash yang mengacak urutan, sehingga kedekatan leksikografis atau numerik antar-kunci hilang total.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Lookup titik Hash Index butuh 1–2 hop, sedangkan B+-Tree butuh log_B(n) hop (~3–4 level, dengan level atas di RAM sehingga I/O riil juga 1–2 akses).</p>
<h4>Contoh &amp; latihan</h4>
<p>Tabel `sessions(token_hash, user_id, expires_at)` 50 juta baris: `WHERE token_hash = ?` cocok dengan Hash atau B+-Tree, tetapi pembersihan `DELETE WHERE expires_at &lt; NOW()` wajib memakai B+-Tree karena Hash Index memaksa full scan 50 juta baris. Latihan: Untuk `url_shortener(short_code, long_url, created_at)`, tentukan tipe indeks bagi `short_code` dan `created_at`.</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada indeks basis data; teori tabel hash dibahas di Buku 03.</p>
<h4>Keterkaitan</h4>
<p>Menghubungkan Hash Table (Buku 03, Bab 12–13) dengan B+-Tree (Buku 04, Bab 10); rujukan: Abraham Silberschatz, Henry F. Korth, &amp; S. Sudarshan, Database System Concepts, Ed. 7 (2019), Bab 14; Martin Kleppmann, Designing Data-Intensive Applications (2017), Bab 3.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap Hash Index selalu lebih cepat untuk semua kueri, padahal untuk kueri rentang atau urutan Hash Index tidak bisa digunakan.</p>
</details>
<details>
<summary><h3>E. Gambaran Singkat LSM-Tree vs B-Tree pada Storage Engine Modern</h3></summary>
<p><strong>Catatan:</strong> LSM-Tree mengubah penulisan acak menjadi penulisan berurutan lewat MemTable dan SSTable di disk, dengan kompromi read amplification.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu membandingkan B-Tree (update-in-place) dan LSM-Tree (append-only + compaction).</p>
<h4>Poin bahasan</h4>
<ul><li>B-Tree: update-in-place, baca cepat dan terprediksi</li><li>LSM-Tree: tulis ke WAL + MemTable (Skip List / RB Tree) lalu flush ke SSTable</li><li>Compaction menggabungkan SSTable dan membuang entri usang</li><li>Kompromi Read, Write, dan Space Amplification</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>LSM-Tree menyimpan tulis terbaru di MemTable (lazimnya Skip List atau Red-Black Tree) dan log sekuensial, lalu mem-flush ke SSTable immutable yang berkala digabung lewat compaction.</p>
<h4>Rumus &amp; prosedur</h4>
<p>B-Tree unggul pada read amplification rendah; LSM-Tree unggul pada throughput tulis sekuensial tinggi namun baca dapat memeriksa beberapa SSTable sebelum terbantu Bloom filter.</p>
<h4>Contoh &amp; latihan</h4>
<p>Beban telemetri IoT 200.000 write/detik ber-ID acak: B-Tree di SSD jenuh oleh IOPS acak page split, sedangkan LSM-Tree menyerap write di RAM dan menulis SSTable berurutan 5–10× lebih kencang. Latihan: Mengapa sistem OLTP berlatensi baca p99 ketat sering memilih B+-Tree, sedangkan time-series write-heavy lebih sering memilih LSM-Tree?</p>
<h4>Batas Cakupan</h4>
<p>Pengenalan konseptual sesuai Batas Cakupan B-Tree sekilas; detail strategi compaction di luar cakupan.</p>
<h4>Keterkaitan</h4>
<p>Memadukan Red-Black Tree (Bab 7–8) sebagai MemTable dengan B+-Tree (Bab 10–12) dan Bloom Filter (Buku 03); rujukan: Martin Kleppmann, Designing Data-Intensive Applications (2017), Bab 3; Thomas H. Cormen dkk., Introduction to Algorithms, Ed. 4 (2022), §13.1 &amp; §18.1.</p>
<h4>Kesalahan umum</h4>
<p>Mengira LSM-Tree bebas biaya tulis karena append-only, padahal compaction di latar belakang tetap memicu write amplification bila tidak dikendalikan.</p>
</details>
</details>

<details>
<summary><h2>Bab 13: Aplikasi II — Autocomplete, Spell Check, dan Routing Prefiks</h2></summary>
<p><strong>Catatan:</strong> Trie dan Radix Tree menjadi mesin utama fitur pelengkapan otomatis, koreksi ejaan berjarak edit kecil, dan pencocokan prefiks terpanjang pada router jaringan.</p>
<details>
<summary><h3>A. Autocomplete Dasar: Navigasi Prefiks O(L) dan Pengumpulan Kandidat</h3></summary>
<p><strong>Catatan:</strong> Autocomplete menelusuri prefiks sepanjang p karakter lalu menjalankan DFS/BFS terbatas di subpohon hasil untuk mengumpulkan kandidat kata.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu merancang alur autocomplete dari node prefiks hingga pengurutan kandidat berdasarkan skor popularitas.</p>
<h4>Poin bahasan</h4>
<ul><li>Langkah 1: navigasi akar mengikuti p karakter prefiks dalam O(|p|)</li><li>Langkah 2: jelajahi seluruh subpohon di bawah node prefiks (DFS/BFS)</li><li>Penyimpanan skor frekuensi atau bobot pada node terminal (is_end)</li><li>Pembatasan hasil dengan min-heap ukuran K (atau pengurutan parsial)</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Diberikan string prefiks p, `autocomplete(p, K)` turun dari akar ke node u yang merepresentasikan p. Bila u tidak ada, kembalikan daftar kosong. Bila ada, seluruh kata berprefiks p adalah terminal yang berada di subpohon berakar u.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Waktu pencarian total ialah O(|p| + M_u + R log K), dengan M_u jumlah node di subpohon u dan R jumlah kata terminal yang ditemukan; tanpa cache di u, |p| pendek (mis. 1 huruf) membuat M_u sangat besar.</p>
<h4>Contoh &amp; latihan</h4>
<p>Kamus memuat (`java`: 80, `javascript`: 95, `jakarta`: 60, `jam`: 40). Untuk prefiks `ja` (|p| = 2), node `j`→`a` menjadi akar subpohon berisi 4 terminal tersebut. Bila K = 2, kandidat diambil dari subpohon lalu dipilih 2 skor tertinggi: [`javascript`, `java`]. Latihan: Jika subpohon di bawah prefiks `a` berisi 200.000 kata dan K = 5, mengapa DFS penuh pada setiap ketukan tombol melanggar target latensi 20 ms?</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada mekanisme dasar tanpa pre-cache; optimasi Top-K tercache dibahas di Subbab 13.B.</p>
<h4>Keterkaitan</h4>
<p>Menggunakan operasi dasar Trie (Subbab 11.C) serta melengkapi Priority Queue di Buku 05; rujukan: Robert Sedgewick &amp; Kevin Wayne, Algorithms, Ed. 4 (2011), §5.2; Michael T. Goodrich, Roberto Tamassia, &amp; Michael H. Goldwasser, Data Structures and Algorithms in Java, Ed. 6 (2014), §13.3.</p>
<h4>Kesalahan umum</h4>
<p>Menjalankan DFS penuh pada seluruh Trie atau mengurutkan seluruh R kandidat ketika hanya butuh 5 hasil teratas.</p>
</details>
<details>
<summary><h3>B. Optimasi Top-K Autocomplete: Daftar Kandidat Tercache di Setiap Node</h3></summary>
<p><strong>Catatan:</strong> Menyimpan daftar K saran teratas langsung di setiap node internal Trie menurunkan latensi kueri autocomplete menjadi O(|p|) tanpa menelusuri subpohon.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menghitung biaya memori tambahan dan prosedur pembaruan skor saat menggunakan Top-K pre-cached Trie.</p>
<h4>Poin bahasan</h4>
<ul><li>Pre-komputasi K kata tersering pada tiap node selama fase build/update</li><li>Latensi kueri turun menjadi O(|p|) murni dengan pembacaan array statis di node p</li><li>Trade-off memori: K pointer/indeks tambahan per node</li><li>Pembaruan inkremental: propagasi skor naik dari daun ke akar saat frekuensi berubah</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Setiap node Trie menyimpan daftar `top_k` berisi maksimal K entri `(word_id, weight)` terbaik di dalam subpohonnya. Saat pengguna mengetik prefiks p, sistem cukup membaca `node(p).top_k`.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Kompleksitas kueri menjadi O(|p| + K), independen terhadap jumlah total kata di subpohon. Penambahan memori tambahan adalah O(N_node · K) pointer atau ID integer 4-bita.</p>
<h4>Contoh &amp; latihan</h4>
<p>Untuk K = 5, N_node = 1.000.000 node, dan ID kata 4 bita + skor 4 bita (8 bita/entri): overhead per node = 40 bita, total 40 MB RAM. Kueri 1 huruf `s` langsung mengembalikan 5 kata terpopuler dalam 1 langkah pointer (~50 ns), alih-alih menjelajahi 80.000 kata berawalan `s`. Latihan: Jelaskan cara memperbarui daftar `top_k` pada jalur akar→`k`→`o`→`t`→`a` ketika bobot kata `kota` naik dari 10 menjadi 500.</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada struktur statis/semi-statis di RAM; pembaruan terdistribusi real-time di luar cakupan buku.</p>
<h4>Keterkaitan</h4>
<p>Mengatasi bottleneck subpohon besar (Subbab 13.A) dengan prinsip pre-agregasi node (Subbab 9.A); rujukan: Robert Sedgewick &amp; Kevin Wayne, Algorithms, Ed. 4 (2011), §5.2; Thomas H. Cormen dkk., Introduction to Algorithms, Ed. 4 (2022), §14.1.</p>
<h4>Kesalahan umum</h4>
<p>Menyimpan salinan string utuh berulang kali di daftar `top_k` setiap node (boros memori), padahal cukup menyimpan ID integer ke tabel kamus kata.</p>
</details>
<details>
<summary><h3>C. Longest Prefix Matching (LPM) pada Routing IP dengan Binary Radix Tree</h3></summary>
<p><strong>Catatan:</strong> Router jaringan memakai binary Radix Tree (Patricia Trie) untuk menemukan aturan rute IP dengan prefiks biner terpanjang dalam O(32) atau O(128) langkah.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menelusuri pencarian Longest Prefix Match (LPM) untuk alamat IPv4 pada binary Radix Tree.</p>
<h4>Poin bahasan</h4>
<ul><li>Representasi alamat IPv4 (32-bit) atau IPv6 (128-bit) sebagai jalur bit 0/1 dari MSB ke LSB</li><li>Pencocokan prefiks terpanjang (CIDR /8, /16, /24) mengalahkan aturan yang lebih umum</li><li>Kompresi jalur bit beranak tunggal (Patricia Trie) menghemat node</li><li>Pencatatan kandidat terbaik terakhir (last_matched_route) saat turun ke daun</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Setiap node pada binary Radix Tree bercabang dua (bit 0 dan bit 1) dengan lompatan panjang bit (skip count) pada rantai tunggal. Selama turun mengikuti bit alamat tujuan, setiap node yang memiliki aturan rute valid memperbarui variabel `best_match`.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk IPv4 (W = 32 bit), pencarian LPM mengunjungi maksimal 32 node (O(W)) tanpa bergantung pada apakah tabel routing berisi 1.000 atau 1.000.000 prefiks BGP.</p>
<h4>Contoh &amp; latihan</h4>
<p>Tabel rute memiliki `10.0.0.0/8 → A` dan `10.20.0.0/16 → B`. Untuk paket tujuan `10.20.5.1`, penelusuran melewati bit `10` (8 bit pertama) mencatat `best_match = A`, lalu berlanjut hingga bit ke-16 (`10.20`) dan memperbarui `best_match = B`. Cabang bit ke-17 (`0`) tidak memiliki rute lebih spesifik sehingga hasil akhir adalah B. Latihan: Jika ditambahkan aturan `10.20.5.0/24 → C`, telusuri perubahan `best_match` untuk paket `10.20.5.9` dan `10.20.6.1`.</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada binary Radix Tree di RAM; optimasi perangkat keras TCAM atau multi-bit stride hanya disebut sebagai catatan.</p>
<h4>Keterkaitan</h4>
<p>Penerapan langsung Compressed Trie / Radix Tree (Subbab 11.D); rujukan: Robert Sedgewick &amp; Kevin Wayne, Algorithms, Ed. 4 (2011), §5.2; Michael T. Goodrich, Roberto Tamassia, &amp; Michael H. Goldwasser, Data Structures and Algorithms in Java, Ed. 6 (2014), §13.3.</p>
<h4>Kesalahan umum</h4>
<p>Berhenti pada kecocokan prefiks pertama yang ditemui dari atas (first match) alih-alih terus turun mencatat kecocokan terdalam (longest match).</p>
</details>
<details>
<summary><h3>D. Koreksi Ejaan (Spell Check) Berbasis Trie dengan Batas Jarak Edit</h3></summary>
<p><strong>Catatan:</strong> Penelusuran Trie yang dipadukan dengan pemangkasan batas jarak edit (Levenshtein ≤ 1 atau ≤ 2) menghindari perbandingan ke seluruh kata di kamus.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menelusuri cabang Trie yang valid untuk mencari kata berjarak edit ≤ d dari kata salah eja.</p>
<h4>Poin bahasan</h4>
<ul><li>Jarak edit Levenshtein: substitusi, penyisipan, dan penghapusan karakter</li><li>Pemangkasan cabang (branch pruning): hentikan DFS pada node bila biaya edit minimum baris sudah &gt; d</li><li>Keunggulan Trie: awalan bersama hanya dihitung baris DP-nya satu kali</li><li>Batas praktis d = 1 atau d = 2 untuk menjaga ruang pencarian tetap sempit</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Alih-alih menghitung jarak Levenshtein terhadap n kata secara terpisah (O(n·L²)), algoritma melakukan DFS pada Trie sambil meneruskan satu baris vektor DP dari induk ke anak. Jika seluruh elemen vektor DP pada node saat ini bernilai &gt; d, subpohon di bawahnya dipangkas.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Setiap langkah ke anak berlabel karakter c menghitung baris DP baru sepanjang |q| + 1 dalam O(|q|) waktu. Pemangkasan terjadi segera saat `min(baris_DP) &gt; d`.</p>
<h4>Contoh &amp; latihan</h4>
<p>Kamus berisi `buku`, `batu`, `kuda` dan pengguna mengetik `bku` dengan batas d = 1. Pada cabang `k` (`kuda`), pada huruf pertama jarak sudah ≥ 1 dan huruf kedua `u` memberi min jarak = 1, namun huruf ketiga `d` membuat `min(baris_DP) = 2 &gt; 1` sehingga cabang `da` langsung dipangkas. Cabang `b`→`u`→`k`→`u` menghasilkan jarak 1 (sisip `u`) dan diterima. Latihan: Jelaskan mengapa untuk d = 1 pada kata `algoritma`, cabang Trie berawalan `x` tetap diuji pada level 1 (mengingat substitusi huruf pertama) sebelum dipangkas di level 2 bila huruf keduanya tidak cocok.</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada Trie + DP baris Levenshtein untuk d kecil; struktur BK-Tree (metric tree) tidak dibahas detail.</p>
<h4>Keterkaitan</h4>
<p>Memanfaatkan struktur prefiks Trie (Bab 11) dan menjadi pendahulu teknik DP pada Buku 10; rujukan: Robert Sedgewick &amp; Kevin Wayne, Algorithms, Ed. 4 (2011), §5.2; Michael T. Goodrich, Roberto Tamassia, &amp; Michael H. Goldwasser, Data Structures and Algorithms in Java, Ed. 6 (2014), §13.3.</p>
<h4>Kesalahan umum</h4>
<p>Melakukan pemangkasan berdasarkan nilai elemen terakhir baris DP saja (`row[-1] &gt; d`) bukan `min(row) &gt; d`, sehingga kehilangan kecocokan yang membutuhkan penyisipan/penghapusan karakter di tengah.</p>
</details>
<details>
<summary><h3>E. Kamus Kata, Filter Kata Terlarang, dan Pemindai Leksikal Deterministik</h3></summary>
<p><strong>Catatan:</strong> Trie menyediakan pencocokan multipola deterministik dalam satu lintasan teks tanpa kompilasi ekspresi reguler yang berat.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu merancang pemindai teks satu-lintasan berbasis Trie untuk mendeteksi daftar kata terlarang atau kata kunci bahasa pemrograman.</p>
<h4>Poin bahasan</h4>
<ul><li>Pemindaian teks panjang T terhadap kamus K kata secara terpadu</li><li>Pencocokan dari setiap indeks awal teks i dengan batas panjang kata maksimum L_max</li><li>Perbedaan kebutuhan dengan Aho-Corasick (failure link) untuk T dan K sangat besar</li><li>Pemisahan batas kata (word boundary) agar kata aman tidak salah terdeteksi</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Untuk memindai teks berpanjang T terhadap himpunan kata kamus S, pemindai berjalan dari indeks i = 0..T−1, memulai penelusuran Trie dari akar pada `T[i]`, dan berhenti segera ketika tidak ada transisi atau mencapai akhir kata (`is_end`).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Kompleksitas kasus terburuk pemindaian naif di atas Trie adalah O(T · L_max), namun rata-rata mendekati O(T) karena sebagian besar indeks awal langsung gagal pada 1–2 karakter pertama.</p>
<h4>Contoh &amp; latihan</h4>
<p>Teks: `sistem aman terkendali`, kamus terlarang: {`spam`, `scam`}. Pada indeks 0 (`s`), karakter kedua `i` gagal di anak `s` (hanya ada `p` dan `c`), sehingga langsung maju ke indeks 1 dalam 2 langkah konstan. Total pemeriksaan karakter untuk seluruh kalimat hanya ~25 langkah. Latihan: Mengapa mencocokkan kata `ass` tanpa memeriksa batas kata (spasi/tanda baca) menyebabkan false positive pada kata `class` atau `assist`, dan bagaimana memperbaikinya?</p>
<h4>Batas Cakupan</h4>
<p>Terbatas pada pemindai Trie langsung; konstruksi automata Aho-Corasick penuh dengan failure transition berada di luar cakupan buku.</p>
<h4>Keterkaitan</h4>
<p>Menutup aplikasi Trie (Bab 13) sebelum beralih ke Expression Tree dan AST (Bab 14); rujukan: Robert Sedgewick &amp; Kevin Wayne, Algorithms, Ed. 4 (2011), §5.2; Michael T. Goodrich, Roberto Tamassia, &amp; Michael H. Goldwasser, Data Structures and Algorithms in Java, Ed. 6 (2014), §13.3.</p>
<h4>Kesalahan umum</h4>
<p>Menggunakan `regex` gabungan ribuan pola `w1|w2|...|w5000` yang memicu backtracking lambat, padahal satu Trie dapat menguji seluruh kamus sekaligus secara deterministik.</p>
</details>
</details>
<details>
<summary><h2>Bab 14: Aplikasi III — Expression Tree, AST, dan Representasi Hierarki</h2></summary>
<p><strong>Catatan:</strong> Struktur pohon umum dan biner menjadi tulang punggung evaluasi ekspresi aritmetika, parser bahasa pemrograman, dokumen DOM, dan serialisasi hierarki.</p>
<details>
<summary><h3>A. Expression Tree: Evaluasi Aritmetika dan Konversi Infix, Prefix, Postfix</h3></summary>
<p><strong>Catatan:</strong> Expression Tree merepresentasikan ekspresi matematika secara bebas-tanda-kurung dengan operator di node internal dan operan di daun.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu membangun Expression Tree dari ekspresi postfix serta menghasilkan notasi prefix, infix berkurung, dan postfix lewat traversal.</p>
<h4>Poin bahasan</h4>
<ul><li>Node daun = konstanta/variabel (operan); node internal = operator biner/uner</li><li>Preorder → notasi Prefix (Polish); Postorder → notasi Postfix (RPN); Inorder → Infix</li><li>Evaluasi nilai ekspresi secara bottom-up melalui postorder traversal O(n)</li><li>Konstruksi Expression Tree dari notasi postfix menggunakan satu Stack</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Expression Tree menghilangkan ambiguitas prioritas operator (presedensi) dan tanda kurung melalui struktur kedalaman pohon: subpohon lebih dalam dievaluasi lebih dahulu sebelum hasilnya digabungkan oleh operator di induknya.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk ekspresi dengan n token, pembangunan dari postfix via Stack dan evaluasi postorder masing-masing memakan waktu Θ(n) dan ruang Θ(n) (atau Θ(h) stack rekursi).</p>
<h4>Contoh &amp; latihan</h4>
<p>Ekspresi postfix `3 4 + 2 * 7 -`: baca `3`, `4` (push), baca `+` (pop 4 dan 3 → simpul `+(3,4)`, push). Baca `2` (push), baca `*` (pop 2 dan `+` → `*(+,2)`, push). Baca `7` (push), baca `-` (pop 7 dan `*` → `-(*,7)`). Evaluasi postorder: `3+4=7`, `7*2=14`, `14-7=7`. Inorder berkurung: `((3 + 4) * 2) - 7`. Latihan: Bangun Expression Tree untuk postfix `5 1 2 + 4 * + 3 -` lalu hitung hasil evaluasinya langkah demi langkah.</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada ekspresi aritmetika biner/uner dasar; optimasi kompilator penuh berada di Subbab 14.B.</p>
<h4>Keterkaitan</h4>
<p>Menerapkan langsung tiga traversal DFS dari Bab 2 pada struktur pohon non-BST; rujukan: Mark Allen Weiss, Data Structures and Algorithm Analysis in C++, Ed. 4 (2014), §4.2; Michael T. Goodrich, Roberto Tamassia, &amp; Michael H. Goldwasser, Data Structures and Algorithms in Java, Ed. 6 (2014), §8.4.</p>
<h4>Kesalahan umum</h4>
<p>Mencetak hasil inorder traversal Expression Tree tanpa menambahkan tanda kurung, sehingga `3 + 4 * 2` kehilangan pengelompokan `(3 + 4) * 2`.</p>
</details>
<details>
<summary><h3>B. Abstract Syntax Tree (AST) dalam Parser dan Kompilator</h3></summary>
<p><strong>Catatan:</strong> AST menyederhanakan pohon sintaks konkret dengan membuang token tanda baca murni dan menyimpan hanya struktur semantik program.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu membedakan Parse Tree dan AST serta menjelaskan peran traversal pada analisis semantik dan optimasi.</p>
<h4>Poin bahasan</h4>
<ul><li>Parse Tree (Concrete Syntax Tree) vs Abstract Syntax Tree (AST)</li><li>Node AST bertipe heterogen: BinaryExpr, AssignStmt, IfStmt, FuncDecl</li><li>Constant folding dan dead-code elimination via postorder AST pass</li><li>Pencetakan kode (pretty-printing) dan pengecekan tipe via visitor/traversal</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>AST adalah pohon berakar berorder (ordered multiway tree) yang node-node-nya mewakili konstruksi bahasa pemrograman. Tanda kurung, titik koma, dan kata kunci pembatas tidak menjadi node tersendiri melainkan tersirat dalam hubungan induk-anak.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Analisis semantik dan optimasi lokal berjalan dalam satu atau beberapa lintasan O(|AST|): postorder pass mengevaluasi subekspresi konstan (constant folding) dari daun ke atas, sedangkan preorder pass menyebarkan tabel simbol cakupan (scope) dari akar ke bawah.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pernyataan `x = (2 + 3) * y;` menghasilkan node `Assign(Ident(x), Mul(Add(Lit(2), Lit(3)), Ident(y)))`. Saat postorder constant-folding pass mengunjungi `Add(Lit(2), Lit(3))`, node itu diringkas menjadi `Lit(5)`, menyederhanakan AST menjadi `Assign(Ident(x), Mul(Lit(5), Ident(y)))` sebelum pembuatan kode mesin. Latihan: Untuk `if (a &gt; 0) { b = 1 + 2; }`, sebutkan node apa saja yang muncul di AST dan mana traversal yang cocok untuk (a) memeriksa deklarasi variabel dengan scope, dan (b) constant folding.</p>
<h4>Batas Cakupan</h4>
<p>Pengenalan peran pohon dalam kompilator; tata bahasa bebas konteks (CFG) dan parser LL/LR di luar cakupan buku.</p>
<h4>Keterkaitan</h4>
<p>Memperluas Expression Tree (Subbab 14.A) ke pohon umum n-ary (Bab 1); rujukan: Michael T. Goodrich, Roberto Tamassia, &amp; Michael H. Goldwasser, Data Structures and Algorithms in Java, Ed. 6 (2014), §8.1 &amp; §8.4; Mark Allen Weiss, Data Structures and Algorithm Analysis in C++, Ed. 4 (2014), §4.2.</p>
<h4>Kesalahan umum</h4>
<p>Menyamakan AST dengan BST sehingga mencari properti pengurutan kunci pada AST, padahal urutan anak AST ditentukan oleh tata bahasa, bukan nilai kunci.</p>
</details>
<details>
<summary><h3>C. Pohon DOM HTML/XML dan Hierarki Direktori Sistem Berkas</h3></summary>
<p><strong>Catatan:</strong> Dokumen web (DOM) dan direktori sistem berkas merupakan contoh nyata ordered/unordered general tree yang bergantung pada traversal preorder dan postorder.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menerapkan traversal yang tepat untuk tugas pencetakan direktori, kalkulasi ukuran folder, dan kueri selektor DOM.</p>
<h4>Poin bahasan</h4>
<ul><li>Representasi first-child/next-sibling untuk node dengan jumlah anak dinamis</li><li>Preorder untuk menampilkan struktur pohon berindentasi (seperti perintah `tree`)</li><li>Postorder untuk menghitung total ukuran direktori (du) atau menghapus folder secara aman</li><li>Level-order (BFS) untuk pencarian file terdekat dari direktori root</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Pada pohon hierarki umum (DOM atau direktori), setiap node menyimpan daftar anak (vector/linked list) dan opsional pointer ke induk (`parent`) untuk navigasi naik (event bubbling di DOM atau `cd ..` di sistem berkas).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Menghitung total ukuran direktori D membutuhkan ukuran seluruh subdirektori anak terlebih dahulu — pola murni postorder O(n). Mencetak daftar berindentasi harus mencetak nama folder sebelum anak-anaknya — pola murni preorder O(n).</p>
<h4>Contoh &amp; latihan</h4>
<p>Direktori `/app` (0 B intrinsik) berisi `/app/src` (berkas `main.py` 12 KB, `util.py` 8 KB) dan `/app/README.md` (4 KB). Traversal postorder menghitung `/app/src` = 12 + 8 = 20 KB terlebih dahulu, lalu mengembalikan 20 + 4 = 24 KB ke `/app`. Sebaliknya, `tree /app` memakai preorder untuk mencetak `/app` dulu baru menjorok ke `/app/src`. Latihan: Jika ingin mencari berkas `config.json` yang berada pada kedalaman paling dangkal dari `/root`, traversal mana yang paling sesuai dan mengapa?</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada struktur pohon direktori tanpa symlink siklik; penanganan symlink membentuk graf (DAG) yang masuk ke cakupan Buku 11.</p>
<h4>Keterkaitan</h4>
<p>Menghubungkan representasi LCRS (Subbab 1.D) dan traversal (Bab 2) ke sistem operasi dan web; rujukan: Mark Allen Weiss, Data Structures and Algorithm Analysis in C++, Ed. 4 (2014), §4.1; Thomas H. Cormen dkk., Introduction to Algorithms, Ed. 4 (2022), §10.4.</p>
<h4>Kesalahan umum</h4>
<p>Mencoba menghapus direktori induk secara preorder sebelum isi anaknya dihapus, yang gagal atau meninggalkan file yatim pada sistem berkas.</p>
</details>
<details>
<summary><h3>D. Decision Tree Aturan Deterministik (Non-ML) dan Evaluasi Keputusan</h3></summary>
<p><strong>Catatan:</strong> Decision tree berbasis aturan bisnis memetakan kombinasi syarat boolean atau rentang ke aksi akhir secara transparan dalam O(kedalaman).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menyusun dan menelusuri pohon keputusan aturan bisnis serta memverifikasi kelengkapan cabangnya.</p>
<h4>Poin bahasan</h4>
<ul><li>Node internal = predikat kondisi (mis. usia ≥ 17, saldo &gt; batas)</li><li>Node daun = hasil keputusan atau aksi deterministik</li><li>Kompleksitas evaluasi = O(h), di mana h panjang jalur akar-ke-daun</li><li>Pemeriksaan kelengkapan cabang (exhaustiveness) agar tidak ada input menggantung</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Decision tree deterministik adalah pohon berakar tempat setiap node internal menguji satu atribut input dan memilih satu cabang keluar yang saling lepas (mutually exclusive), hingga mencapai daun yang mengembalikan keputusan akhir.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Jika pohon aturan memiliki h level, setiap evaluasi input hanya menguji paling banyak h kondisi (O(h)), bukan menguji seluruh M aturan if-else terpisah secara linear.</p>
<h4>Contoh &amp; latihan</h4>
<p>Sistem tarif pengiriman: akar menguji `berat ≤ 1 kg` (Ya → `Rp10.000`; Tidak → uji `zona == Lokal`: Ya → `Rp15.000`, Tidak → uji `ekspres?`: Ya → `Rp35.000`, Tidak → `Rp22.000`). Paket 2,5 kg, non-lokal, reguler dievaluasi dalam 3 perbandingan menuju daun `Rp22.000`. Latihan: Periksa apakah aturan `nilai &gt;= 80 -&gt; A` dan `nilai &gt; 60 -&gt; B` sudah saling lepas dan lengkap untuk seluruh rentang nilai [0, 100]; perbaiki agar tidak ada tumpang tindih atau celah.</p>
<h4>Batas Cakupan</h4>
<p>Terbatas pada pohon aturan logika deterministik; algoritma pelatihan ML (ID3/CART/Gini impurity) tidak dibahas.</p>
<h4>Keterkaitan</h4>
<p>Menunjukkan penggunaan pohon biner/multiway di luar pencarian kunci terurut; rujukan: Michael T. Goodrich, Roberto Tamassia, &amp; Michael H. Goldwasser, Data Structures and Algorithms in Java, Ed. 6 (2014), §8.1; Thomas H. Cormen dkk., Introduction to Algorithms, Ed. 4 (2022), §10.4.</p>
<h4>Kesalahan umum</h4>
<p>Membiarkan rentang syarat antar-cabang bertumpang tindih atau memiliki celah (misalnya hanya menguji `&lt; 10` dan `&gt; 10` tanpa `== 10`), yang memicu bug tak terduga.</p>
</details>
<details>
<summary><h3>E. Serialisasi Pohon ke Format Teks/JSON dan Rekonstruksi Deterministik</h3></summary>
<p><strong>Catatan:</strong> Memindahkan pohon dari RAM ke jaringan atau disk memerlukan format serialisasi yang menyertakan penanda null atau struktur bersarang agar pohon dapat dibangun kembali persis sama.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu melakukan serialisasi dan deserialisasi pohon biner secara unik menggunakan preorder + sentinel atau level-order.</p>
<h4>Poin bahasan</h4>
<ul><li>Mengapa preorder saja (tanpa penanda null) ambigu bagi pohon umum</li><li>Preorder dengan penanda sentinel `#` (null) merekonstruksi pohon biner secara unik dalam O(n)</li><li>Level-order serialisasi (gaya heap/LeetCode) vs preorder sentinel pada pohon miring</li><li>Serialisasi JSON bersarang untuk pohon multiway / AST</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Untuk pohon biner sembarang (bukan BST), satu urutan preorder tanpa penanda null bersifat ambigu karena ukuran subpohon kiri tidak diketahui. Menambahkan simbol sentinel `#` untuk setiap anak kosong menyematkan topologi lengkap ke dalam aliran token.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Serialisasi preorder dengan sentinel menghasilkan tepat 2n + 1 token untuk pohon biner ber-n node (n node + n + 1 pointer null) dan dibangun kembali dalam O(n) waktu dan O(h) ruang stack.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pohon biner dengan akar `1`, anak kiri `2` (tanpa anak), anak kanan `3` (anak kiri `4`, anak kanan kosong): serialisasi preorder sentinel = `[1, 2, #, #, 3, 4, #, #, #]`. Saat deserialisasi membaca `1`, ia rekursif membangun kiri (`2`, lalu `#`, `#` menutup node 2) lalu membangun kanan (`3`, lalu kiri `4` + `#` + `#`, lalu kanan `#`). Total 4 + 5 = 9 token. Latihan: Lakukan deserialisasi aliran token preorder `[10, 5, #, 7, #, #, 15, #, #]` dan tentukan kedalaman maksimum pohon hasilnya.</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada serialisasi pohon biner dan multiway; rekonstruksi BST khusus tanpa sentinel sudah dibahas di Subbab 2.E.</p>
<h4>Keterkaitan</h4>
<p>Melengkapi rekonstruksi traversal (Bab 2) dengan solusi umum memakai penanda null; rujukan: Michael T. Goodrich, Roberto Tamassia, &amp; Michael H. Goldwasser, Data Structures and Algorithms in Java, Ed. 6 (2014), §8.4; Thomas H. Cormen dkk., Introduction to Algorithms, Ed. 4 (2022), §10.4.</p>
<h4>Kesalahan umum</h4>
<p>Menggunakan level-order array padat (indeks 2i+1, 2i+2) untuk menserialisasi pohon miring ber-1.000 node, yang memaksa alokasi array berukuran 2¹⁰⁰⁰.</p>
</details>
</details>
<details>
<summary><h2>Bab 15: Implementasi Praktis, Memori, dan Traversal Non-Rekursif</h2></summary>
<p><strong>Catatan:</strong> Kualitas implementasi pohon di produksi ditentukan oleh tata letak memori, lokalitas cache CPU, keamanan stack terhadap input dalam, dan pembersihan memori bebas kebocoran.</p>
<details>
<summary><h3>A. Alokasi Heap Pointer Eksplisit vs Arena / Pool Array Berindeks Integer</h3></summary>
<p><strong>Catatan:</strong> Menyimpan node di dalam satu array kontigu (Arena) dan merujuk anak dengan indeks 32-bit memangkas ukuran pointer setengahnya serta menghilangkan fragmentasi heap.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu membandingkan alokasi `malloc/new` per node terhadap indeks array (Arena Allocator) dalam hal memori dan kecepatan.</p>
<h4>Poin bahasan</h4>
<ul><li>Overhead alokasi heap standar: header allocator + fragmentasi + pointer 64-bit (8 bita)</li><li>Arena/Slab allocator: vektor kontigu node + indeks `int32_t` (4 bita) + sentinel `-1` untuk null</li><li>Penghapusan seluruh pohon dalam O(1) dengan membuang arena sekaligus</li><li>Daftar bebas (free-list) untuk mendaur ulang slot node yang dihapus</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Arena allocator menyimpan seluruh node pohon di dalam satu `std::vector` atau array dinamis bersebelahan. Pointer `left`/`right`/`parent` (masing-masing 8 bita pada arsitektur 64-bit) diganti dengan indeks integer 32-bit (4 bita, mendukung hingga ~2,1 miliar node).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Node BST 64-bit dengan 3 pointer (left, right, parent) + key 8-bita memakan 32 bita + header allocator ~16 bita = 48 bita di heap. Dengan arena 32-bit (3 indeks × 4 bita + key 8 bita + padding = 24 bita), pemakaian memori turun 50% dan alokasi 1 juta node ratusan kali lebih cepat.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada sistem 64-bit dengan 4.000.000 node Red-Black Tree: pointer heap (48 bita/node) = 192 MB tersebar acak di RAM. Arena berindeks `uint32_t` (24 bita/node) = 96 MB dalam blok memori berdekatan, dan pemusnahan pohon cukup 1 panggilan `arena.clear()` tanpa 4.000.000 panggilan `free()`. Latihan: Hitung penghematan memori untuk 2.000.000 node AVL (key 8 bita, height 4 bita, left, right) antara alokasi pointer 64-bit (asumsikan header heap 16 bita) dan arena indeks 32-bit.</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada pola arena untuk struktur data pohon; manajemen GC bahasa tingkat tinggi tidak dibahas rinci.</p>
<h4>Keterkaitan</h4>
<p>Mengoptimalkan struktur node Bab 1 dan Trie Bab 11 (Subbab 11.B); rujukan: Thomas H. Cormen dkk., Introduction to Algorithms, Ed. 4 (2022), §10.4; Mark Allen Weiss, Data Structures and Algorithm Analysis in C++, Ed. 4 (2014), §4.1.</p>
<h4>Kesalahan umum</h4>
<p>Menyimpan pointer mentah `Node*` ke elemen di dalam `std::vector` yang masih dapat melakukan realokasi (resize), karena realokasi membatalkan seluruh pointer mentah (sedangkan indeks integer tetap valid).</p>
</details>
<details>
<summary><h3>B. Lokalitas Cache CPU: Mengapa Pointer-Chasing Biner Lambat vs Node Lebar</h3></summary>
<p><strong>Catatan:</strong> Setiap lompatan pointer acak pada pohon biner berisiko memicu cache miss L3 ke RAM (~80–100 ns), jauh lebih lambat dari operasi aritmetika CPU.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menghitung dampak cache line (64 bita) pada traversal BST dibanding node multi-kunci.</p>
<h4>Poin bahasan</h4>
<ul><li>Ukuran cache line CPU modern (umumnya 64 bita) dan biaya RAM miss (~60–100 ns)</li><li>Pointer chasing: ketergantungan data (data dependency) mencegah CPU melakukan prefetch paralel</li><li>Tata letak memori B-Tree/van Emde Boas/Eytzinger untuk meningkatkan cache hit</li><li>Keunggulan B-Tree in-memory (mis. BTreeMap) pada traversal berurutan</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Ketika CPU membaca `node-&gt;left`, ia belum mengetahui alamat memori langkah berikutnya sampai pointer tersebut selesai diambil dari RAM. Pola serial ini disebut pointer-chasing dan melumpuhkan pipeline prefetch perangkat keras.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pada cache line 64 bita, satu node BST 32 bita hanya mengisi setengah cache line sementara separuh lainnya terbuang atau berisi data acak lain. Sebaliknya, node B-Tree seukuran 256 bita (4 cache line) memuat 15–30 kunci sekaligus dalam sekali ambil.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pencarian pada 16 juta kunci (2²⁴): BST seimbang butuh 24 lompatan pointer; jika 18 level bawah miss ke RAM (@ 80 ns), waktu pencarian ≈ 1.440 ns. B-Tree in-memory dengan 15 kunci/node hanya butuh ⌈log₁₆(16.777.216)⌉ = 6 level; 3 level atas muat di L1/L2 cache, menyisakan ≤ 3 miss ke RAM (≈ 240 ns) — ~6× lebih cepat. Latihan: Mengapa pohon statis yang disusun dalam array secara level-order (Eytzinger layout) jauh lebih ramah cache untuk binary search dibanding BST berpointer?</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada pengaruh hierarki cache CPU terhadap desain node pohon; detail mikroarsitektur CPU spesifik vendor di luar cakupan.</p>
<h4>Keterkaitan</h4>
<p>Menjelaskan secara fisik mengapa B-Tree in-memory mengalahkan Red-Black Tree (Subbab 10.F); rujukan: Martin Kleppmann, Designing Data-Intensive Applications (2017), Bab 3; Mark Allen Weiss, Data Structures and Algorithm Analysis in C++, Ed. 4 (2014), §4.7.</p>
<h4>Kesalahan umum</h4>
<p>Mengukur performa BST dan B-Tree hanya pada dataset kecil 1.000 elemen yang muat seluruhnya di L1 cache (32 KB), lalu menyimpulkan hasilnya berlaku untuk 10 juta elemen.</p>
</details>
<details>
<summary><h3>C. Traversal Iteratif dengan Stack Eksplisit untuk Menghindari Stack Overflow</h3></summary>
<p><strong>Catatan:</strong> Traversal rekursif pada pohon miring setinggi ratusan ribu node memicu stack overflow; traversal iteratif memindahkan tumpukan ke heap secara aman.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menulis traversal inorder, preorder, dan postorder secara iteratif menggunakan Stack eksplisit.</p>
<h4>Poin bahasan</h4>
<ul><li>Batas call stack OS default (umumnya 1–8 MB, cukup untuk ~30.000–200.000 frame)</li><li>Preorder iteratif: push root, pop, proses, push right lalu left</li><li>Inorder iteratif: dorong seluruh anak kiri ke stack, pop &amp; proses, pindah ke kanan</li><li>Postorder iteratif: pelacakan `last_visited` atau flag status pada stack</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Call stack sistem operasi berukuran terbatas dan kaku. Dengan mengganti rekursi implisit memakai struktur `Stack` di memori heap (atau parent pointer), kedalaman pohon hingga jutaan node dapat ditelusuri tanpa risiko crash.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Kompleksitas waktu tetap Θ(n) dan ruang bantu tetap Θ(h) di heap. Untuk inorder iteratif: selama `curr != null` atau stack tidak kosong, turun ke `curr-&gt;left` sambil push; saat null, pop `node`, kunjungi, lalu set `curr = node-&gt;right`.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada pohon miring kiri ber-100.000 node (100.000 → 99.999 → ... → 1): fungsi rekursif dengan frame 64 bita butuh 6,4 MB call stack dan langsung memicu `Segmentation fault` pada batas stack Linux 8 MB jika ada variabel lokal tambahan. Versi iteratif memakai heap `std::vector` 800 KB dan selesai mulus dalam ~2 ms. Latihan: Telusuri isi Stack pada setiap langkah inorder iteratif untuk BST berakar `5`, anak kiri `3` (kanan `4`), anak kanan `8`.</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada traversal iteratif berbasis Stack eksplisit; traversal O(1) space dibahas di Subbab 15.D.</p>
<h4>Keterkaitan</h4>
<p>Menjaga keamanan traversal Bab 2 saat berhadapan dengan pohon tak seimbang (Bab 4); rujukan: Thomas H. Cormen dkk., Introduction to Algorithms, Ed. 4 (2022), §12.1; Mark Allen Weiss, Data Structures and Algorithm Analysis in C++, Ed. 4 (2014), §4.6.</p>
<h4>Kesalahan umum</h4>
<p>Dalam preorder iteratif, melakukan `push(left)` sebelum `push(right)`, yang menyebabkan anak kanan dikunjungi lebih dulu daripada anak kiri (kebalikan urutan preorder).</p>
</details>
<details>
<summary><h3>D. Morris Traversal: Traversal Inorder dalam Ruang Ekstra O(1)</h3></summary>
<p><strong>Catatan:</strong> Morris Traversal memanfaatkan sementara pointer kanan yang kosong pada inorder predecessor untuk kembali ke node induk tanpa Stack maupun rekursi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menelusuri algoritma Morris Inorder Traversal dan memverifikasi bahwa struktur pohon kembali utuh setelah selesai.</p>
<h4>Poin bahasan</h4>
<ul><li>Ide threaded binary tree sementara: tautkan `predecessor-&gt;right = curr`</li><li>Deteksi kunjungan pertama (`pred-&gt;right == null`) vs kunjungan balik (`pred-&gt;right == curr`)</li><li>Pemulihan pointer `pred-&gt;right = null` agar pohon tidak rusak</li><li>Kompleksitas waktu Θ(n) amortisasi dan ruang tambahan O(1) konstan</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Pada setiap node `curr`, jika `curr-&gt;left == null`, kunjungi `curr` dan maju ke `curr-&gt;right`. Jika `curr-&gt;left != null`, cari inorder predecessor `pred` (paling kanan di subpohon kiri). Bila `pred-&gt;right == null`, buat benang `pred-&gt;right = curr` lalu turun ke `curr-&gt;left`; bila `pred-&gt;right == curr`, hapus benang `pred-&gt;right = null`, kunjungi `curr`, dan maju ke `curr-&gt;right`.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Setiap sisi pohon dilalui maksimal 3 kali (mencari predecessor saat turun, menghapus tautan saat naik, dan menelusuri jalur utama), sehingga total waktu Θ(n) dengan ruang bantu persis O(1).</p>
<h4>Contoh &amp; latihan</h4>
<p>BST: akar `4`, kiri `2` (kiri `1`, kanan `3`), kanan `5`. Di `curr=4`, `pred` adalah `3`; set `3-&gt;right = 4`, turun ke `2`. Di `curr=2`, `pred` adalah `1`; set `1-&gt;right = 2`, turun ke `1`. Di `1` (left null): cetak `1`, ikut benang ke `2`. Di `2`: `pred` (`1`) punya `1-&gt;right == 2` → reset `1-&gt;right = null`, cetak `2`, maju ke `3`. Di `3`: cetak `3`, ikut benang ke `4` → reset `3-&gt;right = null`, cetak `4`, lanjut ke `5` → cetak `5`. Latihan: Mengapa Morris Traversal tidak aman dijalankan secara bersamaan oleh dua thread pembaca pada pohon yang sama meskipun secara logis operasi itu read-only?</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada Morris Inorder Traversal; varian preorder dan postorder bekerja dengan prinsip benang serupa.</p>
<h4>Keterkaitan</h4>
<p>Melengkapi teknik non-rekursif (Subbab 15.C) dan menjadi kontras terhadap read concurrency di Bab 17; rujukan: Thomas H. Cormen dkk., Introduction to Algorithms, Ed. 4 (2022), §12.1; Robert Sedgewick &amp; Kevin Wayne, Algorithms, Ed. 4 (2011), §3.2.</p>
<h4>Kesalahan umum</h4>
<p>Menghentikan Morris Traversal di tengah jalan (early exit saat nilai ditemukan) tanpa memutus benang `pred-&gt;right = curr` yang sudah dibuat, sehingga meninggalkan siklus di dalam pohon.</p>
</details>
<details>
<summary><h3>E. Manajemen Siklus Hidup Node: Penghapusan Pohon Aman Tanpa Rekursi</h3></summary>
<p><strong>Catatan:</strong> Menghapus seluruh pohon biner berjuta node secara rekursif berisiko stack overflow; rotasi tulang punggung atau traversal iteratif membebaskan memori dalam O(1) ruang atau tanpa stack sistem.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu mengimplementasikan penghapusan seluruh pohon secara aman bebas kebocoran memori (memory leak) dan bebas stack overflow.</p>
<h4>Poin bahasan</h4>
<ul><li>Bahaya destruktor rekursif standar (`delete left; delete right;`) pada pohon miring dalam</li><li>Teknik rotasi kanan berulang pada akar (Dilation / Morris-style flattening) dalam O(1) ruang ekstra</li><li>Alternatif stack eksplisit postorder di heap untuk membebaskan node</li><li>Kapan Arena Allocator membuat pembersihan node per-item tidak diperlukan</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Destruktor rekursif memang ringkas, tetapi pada pohon sangat dalam memicu stack overflow dan menyisakan kebocoran memori bila gagal di tengah. Dua solusi aman adalah: (1) stack eksplisit di heap untuk postorder free, atau (2) rotasi kanan terus-menerus bila `root-&gt;left != null` hingga akar tidak punya anak kiri, lalu hapus akar dan geser ke `root-&gt;right` (ruang ekstra O(1)).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Teknik rotasi-lalu-hapus berjalan dalam waktu tepat Θ(n) (tiap node paling banyak sekali diputar ke atas dan sekali dihapus) dan ruang tambahan O(1).</p>
<h4>Contoh &amp; latihan</h4>
<p>Pohon: akar `10`, kiri `5` (kanan `7`), kanan `15`. Langkah 1: `10` punya kiri `5` → rotasi kanan di `10` menjadikan `5` akar baru dengan kanan `10` (kiri `7`, kanan `15`). Langkah 2: `5` tidak punya kiri → hapus `5`, akar menjadi `10`. Langkah 3: `10` punya kiri `7` → rotasi kanan menjadikan `7` akar baru dengan kanan `10`. Hapus `7`, lalu `10`, lalu `15`. Seluruh node bersih dalam 0 alokasi stack. Latihan: Bandingkan kelebihan dan kekurangan pembersihan pohon dengan (a) rotasi O(1) space, (b) stack eksplisit di heap, dan (c) Arena Allocator.</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada bahasa dengan manajemen memori manual (C/C++/Rust unsafe); pada bahasa ber-GC, pemutusan akar sudah cukup selama tidak ada siklus referensi eksternal.</p>
<h4>Keterkaitan</h4>
<p>Menyatukan rotasi kanan (Subbab 5.A) dengan praktik keamanan memori Bab 15; rujukan: Mark Allen Weiss, Data Structures and Algorithm Analysis in C++, Ed. 4 (2014), §4.1 &amp; §4.3; Thomas H. Cormen dkk., Introduction to Algorithms, Ed. 4 (2022), §12.1.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap destruktor rekursif pada kelas Node C++ aman untuk semua kasus, padahal satu pohon miring berisi 200.000 node cukup menjatuhkan proses dengan stack overflow saat variabel pohon keluar dari scope.</p>
</details>
</details>

<details>
<summary><h2>Bab 16: Pengujian, Verifikasi Invarian, dan Debugging Pohon</h2></summary>
<p><strong>Catatan:</strong> Bug rotasi atau pemutusan pointer sering tersembunyi hingga ribuan operasi berikutnya; verifikasi invarian otomatis dan differential fuzzing menangkapnya seketika.</p>
<details>
<summary><h3>A. Fungsi verify_invariants() Otomatis untuk BST, AVL, dan Red-Black Tree</h3></summary>
<p><strong>Catatan:</strong> Pemeriksaan invarian pasca-mutasi memvalidasi batas kunci BST, balance factor AVL, atau lima aksioma Red-Black secara rekursif.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menulis validator struktural O(n) yang mengembalikan status valid dan tinggi/black-height.</p>
<h4>Poin bahasan</h4>
<ul><li>Validasi batas (min, max) BST secara rekursif</li><li>Validasi tinggi aktual dan |BF| ≤ 1 pada setiap node AVL</li><li>Validasi 5 aksioma Red-Black dan kesamaan black-height</li><li>Pemeriksaan konsistensi pointer parent (left-&gt;parent == node)</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>`verify(node, lo, hi)` untuk RB Tree mengembalikan `(ok, black_height)`: memeriksa `lo &lt; node.key &lt; hi`, tidak ada dua node merah berturutan, kedua anak memiliki `black_height` sama, dan mengembalikan `bh + (1 if BLACK else 0)`.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Validasi berjalan dalam Θ(n); memanggil `assert(verify(root))` setelah setiap mutasi saat pengujian langsung mengisolasi operasi yang merusak pohon.</p>
<h4>Contoh &amp; latihan</h4>
<p>Node `10(B)` punya anak kiri `5(R)` dengan anak kiri `2(R)` dan kanan `7(B)`. `verify(5)` mendeteksi pelanggaran merah-merah dan ketimpangan black-height (kiri bh=1, kanan bh=2), langsung gagal seketika. Latihan: Tulis aturan pemeriksaan dasar untuk `verify_avl(node)` yang mengembalikan `(is_valid, actual_height)`.</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada validator in-memory; konsistensi halaman disk di luar cakupan.</p>
<h4>Keterkaitan</h4>
<p>Menguji invarian Bab 3, Bab 6, dan Bab 7–8; rujukan: Thomas H. Cormen dkk., Introduction to Algorithms, Ed. 4 (2022), §13.1; Robert Sedgewick &amp; Kevin Wayne, Algorithms, Ed. 4 (2011), §3.3.</p>
<h4>Kesalahan umum</h4>
<p>Hanya mengecek `left-&gt;key &lt; node-&gt;key &lt; right-&gt;key` pada `verify_bst()`, sehingga gagal menangkap anak kanan subpohon kiri yang lebih besar dari akar.</p>
</details>
<details>
<summary><h3>B. Property-Based Testing dan Differential Fuzzing Melawan Oracle</h3></summary>
<p><strong>Catatan:</strong> Menjalankan ribuan urutan insert/delete/range acak pada pohon uji dan himpunan terurut oracle membongkar edge case langka.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu merancang differential fuzzing untuk membandingkan implementasi pohon terhadap oracle.</p>
<h4>Poin bahasan</h4>
<ul><li>Oracle referensi: `std::set` / `TreeSet` / `sorted list`</li><li>Generator operasi acak: sisip duplikat, hapus akar, hapus berurutan, range query</li><li>Pengecekan kesetaraan keluaran dan inorder setiap langkah</li><li>Shrinking kasus uji gagal ke urutan terpendek</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Differential fuzzing menjalankan aliran perintah acak ber-seed identik pada pohon uji `T` dan oracle `O`, lalu membandingkan nilai kembali, inorder penuh, serta `verify_invariants(T)`.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Dengan 50.000 operasi acak berbenih tetap, kasus langka seperti Double Black Kasus 3 diikuti rotasi akar tertangkap dalam &lt; 1 detik.</p>
<h4>Contoh &amp; latihan</h4>
<p>Fuzzer gagal di langkah ke-38 (`delete(42)`). Dengan shrinking, urutan 40 langkah menyusut menjadi 6 langkah: `[insert(10), insert(20), insert(5), insert(15), delete(10), delete(42)]` sehingga bug mudah dilacak. Latihan: Mengapa menguji hanya dengan data terurut `1..1000` sering melewatkan bug rotasi ganda LR/RL dan RB delete?</p>
<h4>Batas Cakupan</h4>
<p>Terbatas pada pengujian unit deterministik; fuzzing konkuren dibahas di Bab 17.</p>
<h4>Keterkaitan</h4>
<p>Melengkapi validator Bab 16.A; rujukan: Robert Sedgewick &amp; Kevin Wayne, Algorithms, Ed. 4 (2011), §3.2–§3.3; Mark Allen Weiss, Data Structures and Algorithm Analysis in C++, Ed. 4 (2014), §4.3.</p>
<h4>Kesalahan umum</h4>
<p>Membuat uji acak tanpa menyimpan `seed` PRNG sehingga kegagalan tidak bisa direproduksi.</p>
</details>
<details>
<summary><h3>C. Bug Klasik Rotasi: Pointer Parent, Tinggi Node, dan Atribut Augmented</h3></summary>
<p><strong>Catatan:</strong> Kesalahan rotasi paling sering ialah lupa memperbarui `parent` cucu tengah atau menghitung ulang `height`/`size` terbalik.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu mengaudit fungsi rotasi agar seluruh pointer, tinggi, dan atribut augmented tetap konsisten.</p>
<h4>Poin bahasan</h4>
<ul><li>Pembaruan 6 pointer saat rotasi (termasuk `B-&gt;parent = x`)</li><li>Pembaruan `tree-&gt;root = y` bila `x` adalah akar</li><li>Hitung ulang bottom-up: `x` dulu baru `y`</li><li>Sinkronisasi sentinel `NIL` pada Red-Black Tree</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Pada rotasi kiri di `x` dengan anak kanan `y` dan subpohon tengah `B = y.left`: `x` menjadi anak kiri `y` dan `B` menjadi anak kanan `x`. Jika `B != NIL`, `B.parent` wajib menunjuk ke `x`.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Karena `x` menjadi anak `y`, atribut agregat `x` (`height`/`size`) wajib dihitung ulang sebelum `y`.</p>
<h4>Contoh &amp; latihan</h4>
<p>Jika `x` (`size=5`) punya `left` (`size=1`) dan `y` (`size=3`, `B=1`, `right=1`), memperbarui `y.size` sebelum `x.size` menulis `5+1+1 = 7` (korup), padahal `x.size` baru = `3` dan `y.size` seharusnya `5`. Latihan: Sebutkan keenam pointer yang harus diperbarui pada rotasi kanan di `y` dengan anak kiri `x` dan `B = x.right`.</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada rotasi biner; pemecahan B-Tree mengikuti prinsip serupa di Bab 10.</p>
<h4>Keterkaitan</h4>
<p>Mengaudit rotasi Bab 5–9; rujukan: Thomas H. Cormen dkk., Introduction to Algorithms, Ed. 4 (2022), §13.2; Mark Allen Weiss, Data Structures and Algorithm Analysis in C++, Ed. 4 (2014), §4.4.</p>
<h4>Kesalahan umum</h4>
<p>Lupa mengecek `if (B != null)` sebelum `B-&gt;parent = x`, memicu null dereference saat `B` kosong.</p>
</details>
<details>
<summary><h3>D. Bug Klasik Penghapusan: Transplant, Pengganti Beranak, dan Update Akar</h3></summary>
<p><strong>Catatan:</strong> Penghapusan node beranak dua rawan bug ketika successor `y` bukan anak kanan langsung dari node terhapus `z`.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu membedakan dua subkasus successor saat penghapusan dan memeriksa konsistensi pointer.</p>
<h4>Poin bahasan</h4>
<ul><li>Subkasus A: `y == z.right` (cukup transplant `z` dengan `y`)</li><li>Subkasus B: `y != z.right` (transplant `y` dengan `y.right` dulu, baru pasang `y.right = z.right`)</li><li>Pelacakan `x` dan `x.parent` untuk `RB-Delete-Fixup`</li><li>Pembaruan `root` dan `NIL.parent` saat akar/node akhir dihapus</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Saat menghapus `z` beranak dua dan `y = minimum(z.right)` punya `y.parent != z`, lepas `y` dulu via `Transplant(y, y.right)`, lalu ambil alih `z.right` dan `z.left` sebelum menggantikan `z`.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pada RB-Delete, bila `y_original_color == BLACK`, `x` (anak kanan `y` semula, bisa `NIL`) menjadi titik awal fixup dan `x.parent` wajib di-set ke induk barunya.</p>
<h4>Contoh &amp; latihan</h4>
<p>Hapus `z=10` (`left=5`, `right=20`, `20.left=15`, `15.right=17`). Successor `y=15` bukan anak langsung `10`. Bila lupa `Transplant(15, 17)`, node `17` hilang dan `20-&gt;left` masih menunjuk ke `15` (siklus). Latihan: Apa akibatnya pada `RB-Delete-Fixup` jika saat `y == z.right` dan `x == NIL`, kita lupa menetapkan `x.parent = y`?</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada debugging penghapusan BST/RB; AVL mengikuti alur serupa naik dari induk fisik.</p>
<h4>Keterkaitan</h4>
<p>Membedah titik rawan Subbab 4.B dan 8.A; rujukan: Thomas H. Cormen dkk., Introduction to Algorithms, Ed. 4 (2022), §12.3 &amp; §13.4; Robert Sedgewick &amp; Kevin Wayne, Algorithms, Ed. 4 (2011), §3.2.</p>
<h4>Kesalahan umum</h4>
<p>Menukar nilai `z.key = y.key` saat ada pointer atau iterator eksternal yang menunjuk langsung ke node `y`.</p>
</details>
<details>
<summary><h3>E. Visualisasi ASCII / Graphviz DOT untuk Pelacakan Langkah</h3></summary>
<p><strong>Catatan:</strong> Mencetak pohon ke ASCII miring atau berkas Graphviz DOT sebelum dan sesudah rotasi mempercepat diagnosis bug struktur.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menghasilkan representasi DOT/ASCII beserta kunci, warna/BF, dan indikator kesalahan.</p>
<h4>Poin bahasan</h4>
<ul><li>Cetak ASCII miring 90° (right-root-left) ke terminal</li><li>Ekspor Graphviz DOT dengan atribut `color=red/black`</li><li>Menyorot pointer `parent` asimetris dengan panah putus-putus</li><li>Snapshot sebelum-sesudah di sekitar operasi gagal pada fuzzer</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Format Graphviz DOT menyatakan node dan sisi sebagai teks sederhana (`10 -&gt; 5;`) untuk inspeksi visual cepat tanpa menulis GUI.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Traversal `kanan → akar → kiri` dengan indentasi proporsional kedalaman mencetak pohon horizontal di terminal dalam Θ(n).</p>
<h4>Contoh &amp; latihan</h4>
<p>Untuk `10(B)` → kiri `5(R)`, kanan `15(B)`: ASCII mencetak baris `    15(B)`, `10(B)`, `    5(R)`. Saat `verify_invariants()` gagal di langkah ke-17, snapshot DOT sebelum-sesudah langsung menunjukkan sisi yang putus. Latihan: Tuliskan sintaks Graphviz DOT untuk node akar `20` (Hitam) dengan anak kiri `10` (Merah) dan kanan `30` (Hitam).</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada alat bantu debug; bukan pustaka tata letak graf umum.</p>
<h4>Keterkaitan</h4>
<p>Menutup Bab 16 sebelum konkurensi multi-thread (Bab 17); rujukan: Robert Sedgewick &amp; Kevin Wayne, Algorithms, Ed. 4 (2011), §3.3; Mark Allen Weiss, Data Structures and Algorithm Analysis in C++, Ed. 4 (2014), §4.6.</p>
<h4>Kesalahan umum</h4>
<p>Mengandalkan pencetakan `inorder` 1-baris untuk debug struktur; dua pohon bertopologi berbeda bisa punya inorder persis sama.</p>
</details>
</details>
<details>
<summary><h2>Bab 17: Konkurensi dan Skalabilitas Pohon pada Multi-Thread</h2></summary>
<p><strong>Catatan:</strong> Mengakses pohon dari banyak thread menuntut pengendalian penguncian cermat agar pembaca tidak melihat pointer terputus dan penulis tidak saling memblokir di akar.</p>
<details>
<summary><h3>A. Keterbatasan Global RWLock dan Bottleneck pada Rotasi Akar</h3></summary>
<p><strong>Catatan:</strong> Mengunci seluruh pohon dengan satu RWLock memblokir semua pembaca setiap kali satu penulis memodifikasi daun atau merotasi akar.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menghitung penurunan throughput akibat contention penulis pada pohon ber-RWLock global.</p>
<h4>Poin bahasan</h4>
<ul><li>Global RWLock: pembaca paralel, tetapi 1 penulis menghentikan seluruh pohon</li><li>Writer vs Reader starvation pada kebijakan RWLock</li><li>Cache-line bouncing pada counter atomic pembaca RWLock</li><li>Memadai hanya bila rasio baca &gt; 99% dan dataset kecil</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Pada Global RWLock, `search` mengambil shared read lock dan `insert`/`delete` mengambil exclusive write lock. Skalabilitas tulis berhenti pada 1 thread.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Menurut hukum Amdahl, porsi eksklusif s = 10% pada 16 core membatasi percepatan di ~6,4×, ditambah cache bouncing counter reader.</p>
<h4>Contoh &amp; latihan</h4>
<p>RB Tree ber-RWLock global pada 16 thread (90% lookup 300 ns, 10% insert 500 ns): setiap insert menghentikan 15 thread pembaca lain sehingga throughput tertahan di ~2–3 juta ops/detik. Latihan: Mengapa pohon AVL lebih rentan memicu lock contention berkepanjangan dibanding RB Tree pada penguncian berbutir halus?</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada penguncian kasar; alternatif berbutir halus di Subbab 17.B–17.D.</p>
<h4>Keterkaitan</h4>
<p>Menghubungkan biaya rotasi Bab 6–8 ke multi-core; rujukan: Martin Kleppmann, Designing Data-Intensive Applications (2017), Bab 7; Abraham Silberschatz, Henry F. Korth, &amp; S. Sudarshan, Database System Concepts, Ed. 7 (2019), Bab 14.</p>
<h4>Kesalahan umum</h4>
<p>Mengira RWLock membuat operasi baca selalu berskala linear, padahal pembaruan counter atomic shared lock memicu ping-pong cache line.</p>
</details>
<details>
<summary><h3>B. Hand-over-Hand Latch Coupling dan Pengaruh Batas Rotasi RB</h3></summary>
<p><strong>Catatan:</strong> Latch coupling mengunci anak sebelum melepas induk, dan dapat melepas kunci leluhur lebih awal bila node aman dari split atau penggabungan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menjelaskan protokol crabbing dan keuntungan rotasi O(1) Red-Black Tree.</p>
<h4>Poin bahasan</h4>
<ul><li>Protokol crabbing: acquire(child) sebelum release(parent)</li><li>Safe node: lepas kunci leluhur bila anak tidak penuh (insert) atau &gt; min (delete)</li><li>Optimistic Latching: turun dengan read latch hingga daun, ulangi hanya jika butuh split</li><li>Keunggulan ≤ 3 rotasi RB Tree vs O(log n) rotasi AVL</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Latch coupling mencegah thread lain mengubah node yang sedang dilalui. Thread cukup menahan write latch pada node aman terbawah dan melepas semua latch di atasnya.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pada RB Tree, penghapusan melakukan ≤ 3 rotasi (O(1)). Dengan optimistic read-latching di B+-Tree, ~99% operasi tidak mengambil write latch di akar.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada B+-Tree berderajat 100: peluang node akar/level 1 penuh dan butuh split &lt; 0,5%. Dengan optimistic crabbing, 16 thread penulis dapat bekerja paralel di daun berbeda. Latihan: Dalam B+-Tree crabbing untuk `insert`, kapan node `C` dianggap 'aman' sehingga seluruh latch leluhur di atas `C` boleh dilepas?</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada prinsip latch coupling; optimasi versi mesin basis data spesifik di luar cakupan.</p>
<h4>Keterkaitan</h4>
<p>Menerapkan rotasi O(1) (Subbab 8.B) dan B+-Tree (Bab 10); rujukan: Abraham Silberschatz, Henry F. Korth, &amp; S. Sudarshan, Database System Concepts, Ed. 7 (2019), Bab 14; Thomas H. Cormen dkk., Introduction to Algorithms, Ed. 4 (2022), §13.4.</p>
<h4>Kesalahan umum</h4>
<p>Mengambil latch anak dalam urutan berbeda antar-thread, berpotensi memicu deadlock.</p>
</details>
<details>
<summary><h3>C. B-Link Tree (High Key dan Right-Link) pada Basis Data Konkuren</h3></summary>
<p><strong>Catatan:</strong> B-Link Tree menambahkan `high key` dan `right-link` di tiap halaman sehingga pembaca tidak perlu menahan latch induk saat halaman dipecah.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menelusuri pencarian B-Link Tree ketika halaman tujuan baru dipecah oleh penulis lain.</p>
<h4>Poin bahasan</h4>
<ul><li>Penambahan `high key` dan `right-link` ke saudara kanan</li><li>Pembaca turun tanpa crabbing (maks 1 read latch per waktu)</li><li>Jika `k &gt; page.high_key`, pembaca mengikuti `right-link`</li><li>Dipakai pada indeks B-Tree PostgreSQL (Lehman-Yao)</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Dalam B-Link Tree, saat halaman P dipecah menjadi P dan P', separuh kanan pindah ke P', `P.right_link = P'`, dan `P.high_key` diturunkan.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pembaca yang mendarat di P sebelum induk diperbarui mendeteksi `k &gt; P.high_key` lalu bergeser ke kanan lewat `P.right_link` dalam O(1) hop tanpa terkunci split.</p>
<h4>Contoh &amp; latihan</h4>
<p>Halaman `P=[10,20,30,40]` (`high_key=50`) dipecah menjadi `P=[10,20]` (`high_key=25`, `right_link→P'`) dan `P'=[30,40]` (`high_key=50`). Pembaca `35` yang mendarat di P melihat `35 &gt; 25`, lalu langsung melompat ke P' menemukan `35`. Latihan: Mengapa halaman P' harus ditautkan (`P.right_link = P'`) *sebelum* `P.high_key` diturunkan dan induk diperbarui?</p>
<h4>Batas Cakupan</h4>
<p>Pengenalan konsep B-Link Tree; WAL recovery untuk B-Link di luar cakupan.</p>
<h4>Keterkaitan</h4>
<p>Menyempurnakan B+-Tree konkuren (Subbab 17.B); rujukan: Abraham Silberschatz, Henry F. Korth, &amp; S. Sudarshan, Database System Concepts, Ed. 7 (2019), Bab 14; Martin Kleppmann, Designing Data-Intensive Applications (2017), Bab 3.</p>
<h4>Kesalahan umum</h4>
<p>Memperbarui induk lebih dulu sebelum halaman kanan P' siap dan ditautkan via `right_link`.</p>
</details>
<details>
<summary><h3>D. Immutable / Persistent Search Tree (Path Copying) untuk Lock-Free Reads</h3></summary>
<p><strong>Catatan:</strong> Persistent Search Tree menyalin hanya O(log n) node sepanjang jalur ubah sehingga pembaca lama melihat snapshot konsisten tanpa kunci.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menghitung biaya ruang dan waktu per mutasi pada Persistent Tree dengan Path Copying.</p>
<h4>Poin bahasan</h4>
<ul><li>Immutability: node tidak pernah dimodifikasi setelah dibuat</li><li>Path Copying: salin O(log n) node sepanjang jalur ubah</li><li>Structural sharing dengan seluruh subpohon versi sebelumnya</li><li>Atomic swap pointer akar (RCU/CAS) untuk memublikasikan versi baru</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Setiap mutasi pada Persistent BST/RB Tree membuat node baru sepanjang jalur daun ke `root_v2`, sambil berbagi seluruh subpohon lain yang tidak berubah.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Tiap mutasi menciptakan O(log n) node baru dalam O(log n) waktu; pembaca mengakses `root_v1` atau `root_v2` secara lock-free sepenuhnya.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada RB Tree 1.048.576 node (tinggi ~20): satu `insert` Path Copying hanya mengalokasikan ~20 node baru (~640 B) dan berbagi 1.048.556 node sisanya, lalu dipublikasi dengan satu `root.store(new_root)`. Latihan: Hitung perkiraan jumlah node baru untuk 100 kali `insert` berurutan pada Persistent AVL Tree berukuran awal 1.000.000 node.</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada Path Copying; epoch-based reclamation untuk GC versi lama hanya disinggung singkat.</p>
<h4>Keterkaitan</h4>
<p>Alternatif elegan terhadap penguncian (Subbab 17.A–17.C); rujukan: Michael T. Goodrich, Roberto Tamassia, &amp; Michael H. Goldwasser, Data Structures and Algorithms in Java, Ed. 6 (2014), §11.6; Martin Kleppmann, Designing Data-Intensive Applications (2017), Bab 7.</p>
<h4>Kesalahan umum</h4>
<p>Menyimpan `parent` pointer di node Persistent Tree, yang merusak structural sharing di seluruh subpohon.</p>
</details>
<details>
<summary><h3>E. Memilih Strategi Konkurensi: RWLock vs Sharded Tree vs Lock-Free</h3></summary>
<p><strong>Catatan:</strong> Pilihan primitif konkurensi bergantung pada rasio baca/tulis, kebutuhan range scan konsisten, dan jumlah core CPU.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu memilih arsitektur konkurensi pohon yang tepat untuk skenario produksi.</p>
<h4>Poin bahasan</h4>
<ul><li>Global RWLock: sederhana untuk write sangat jarang</li><li>Sharded Trees (`hash(key) % K`): cepat untuk lookup titik, merusak range scan global</li><li>B-Link / Optimistic Crabbing: skala tinggi dengan urutan global</li><li>Persistent Path-Copying + RCU: pembaca 0-lock</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Sharding memecah pohon menjadi K pohon independen untuk memangkas contention, tetapi menghilangkan kemampuan range scan terurut dalam satu pohon.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Jika kueri hanya `get`/`put`, 64 shard memangkas contention 64×; jika range scan konsisten wajib, B-Link Tree atau Persistent Tree menjadi pilihan utama.</p>
<h4>Contoh &amp; latihan</h4>
<p>Konfigurasi routing dibaca 1M×/s, tulis 1×/menit → Persistent Path-Copying. Indeks OLTP 64-core dengan `BETWEEN` → B-Link Tree. Cache TTL per sesi → 64 Sharded RB Tree. Latihan: Mengapa `Sharded Red-Black Tree` (16 partisi hash) tidak cocok jika aplikasi butuh kueri `range(low, high)` dalam O(log n + k)?</p>
<h4>Batas Cakupan</h4>
<p>Terbatas pada perbandingan arsitektur pohon; primitif OS low-level di luar cakupan.</p>
<h4>Keterkaitan</h4>
<p>Menutup Bab 17 dan menghubungkan sharding dengan Buku 03; rujukan: Martin Kleppmann, Designing Data-Intensive Applications (2017), Bab 3 &amp; Bab 7; Abraham Silberschatz, Henry F. Korth, &amp; S. Sudarshan, Database System Concepts, Ed. 7 (2019), Bab 14.</p>
<h4>Kesalahan umum</h4>
<p>Memakai sharding berbasis hash di atas pohon terurut lalu mengira `ORDER BY key` masih berjalan dalam satu traversal O(log n + k).</p>
</details>
</details>
<details>
<summary><h2>Bab 18: Matriks Keputusan, Sintesis Buku 04, dan Jembatan ke Buku 05</h2></summary>
<p><strong>Catatan:</strong> Bab penutup merangkum seluruh varian pohon ke matriks keputusan praktis serta menyiapkan transisi menuju Heap dan Priority Queue pada Buku 05.</p>
<details>
<summary><h3>A. Matriks Keputusan Varian Tree: BST, AVL, Red-Black, Splay, B+-Tree, dan Trie</h3></summary>
<p><strong>Catatan:</strong> Setiap varian memprioritaskan dimensi berbeda: tinggi terketat (AVL), biaya tulis rendah (RB), lokalitas temporal (Splay), I/O blok (B+-Tree), atau panjang string (Trie).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu membandingkan keenam varian pohon utama secara kuantitatif.</p>
<h4>Poin bahasan</h4>
<ul><li>BST biasa: rentan degenerasi O(n) pada input terurut</li><li>AVL: tinggi terketat (~1,44 log₂ n), unggul read-heavy di RAM</li><li>Red-Black: ≤ 3 rotasi per mutasi, standar pustaka (std::map, TreeMap)</li><li>Splay vs B+-Tree vs Trie berdasar pola akses dan tipe kunci</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Pilihan ringkas: In-memory read-heavy → AVL; baca/tulis seimbang &amp; pointer stability → Red-Black; skewed temporal → Splay; disk/cache-aware range scan → B+-Tree; prefiks/string/IP → Trie/Radix.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Tinggi terburuk: BST = n; Splay = n (amortisasi O(log n)); RB ≤ 2·log₂(n+1); AVL ≤ 1,44·log₂(n+2); B+-Tree ≤ log_t((n+1)/2); Trie = L.</p>
<h4>Contoh &amp; latihan</h4>
<p>Untuk 10.000.000 kunci: tinggi terburuk AVL ≤ 33, RB ≤ 46, B+-Tree (t=128) ≤ 4, sedangkan BST pada input menaik memburuk menjadi 10.000.000. Latihan: Dari keenam varian di atas, mana yang paling tidak cocok untuk sistem real-time yang melarang lonjakan latensi tunggal (p99,9), dan mengapa?</p>
<h4>Batas Cakupan</h4>
<p>Merangkum pohon pencarian Buku 04; tidak mencakup graf umum (Buku 11).</p>
<h4>Keterkaitan</h4>
<p>Menyintesis Bab 3–11 dalam satu kerangka; rujukan: Thomas H. Cormen dkk., Introduction to Algorithms, Ed. 4 (2022), §12–§13 &amp; §18; Robert Sedgewick &amp; Kevin Wayne, Algorithms, Ed. 4 (2011), §3.2–§3.3 &amp; §5.2.</p>
<h4>Kesalahan umum</h4>
<p>Memilih AVL otomatis karena faktor 1,44 vs 2,0 tanpa menghitung biaya rotasi O(log n) saat delete atau cache miss dibanding B-Tree in-memory.</p>
</details>
<details>
<summary><h3>B. Matriks Lintas Buku: Hash Table (Buku 03) vs Search Tree (Buku 04) vs Trie</h3></summary>
<p><strong>Catatan:</strong> Pilihan antara Hash Table, Balanced Search Tree, dan Trie ditentukan oleh kebutuhan pengurutan, rentang/prefiks, dan jaminan kasus terburuk.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menentukan batas pemakaian Hash Table dan pohon pencarian pada sistem nyata.</p>
<h4>Poin bahasan</h4>
<ul><li>Lookup titik: O(1) rata-rata (Hash) vs O(log n) (RB/AVL) vs O(L) (Trie)</li><li>Kueri terurut (min, max, range, order-by): tidak didukung Hash Table</li><li>Risiko O(n) hash flooding vs jaminan O(log n) Red-Black</li><li>Pencocokan prefiks O(p + k) pada Trie</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Hash Table mengorbankan keterurutan demi akses rata-rata O(1). Balanced Search Tree menjaga urutan penuh untuk predecessor, successor, dan rentang dalam O(log n) deterministik.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Kompromi hibrida memadukan keduanya: Trie untuk autocomplete prefiks atau Hash Map menuju node LRU, sementara indeks terurut memakai B+-Tree atau Red-Black Tree.</p>
<h4>Contoh &amp; latihan</h4>
<p>Untuk input kunci publik tanpa hash acak kuat, Hash Table rentan DoS hash-collision O(n), sedangkan Red-Black Tree tetap terkunci O(log n) (alasan Linux kernel memakai rbtree). Latihan: Anda membangun layanan yang hanya butuh `get(user_id)` dan `set(user_id)` untuk 50 juta sesi tanpa pengurutan/rentang. Pilih Hash Table atau Red-Black Tree dan jelaskan.</p>
<h4>Batas Cakupan</h4>
<p>Menghubungkan Buku 03 dan Buku 04; perbandingan dengan Heap di Subbab 18.E.</p>
<h4>Keterkaitan</h4>
<p>Memperkuat jembatan Hash Table (Buku 03) ke Buku 04; rujukan: Robert Sedgewick &amp; Kevin Wayne, Algorithms, Ed. 4 (2011), §3.2–§3.4 &amp; §5.2; Martin Kleppmann, Designing Data-Intensive Applications (2017), Bab 3.</p>
<h4>Kesalahan umum</h4>
<p>Memakai Red-Black Tree untuk lookup kesetaraan murni di RAM ketika Hash Table memberi waktu O(1) dan memori lebih hemat.</p>
</details>
<details>
<summary><h3>C. Daftar Periksa Rekayasa Produksi sebelum Menulis Tree Sendiri</h3></summary>
<p><strong>Catatan:</strong> Di produksi, pustaka standar teruji hampir selalu mengalahkan implementasi buatan sendiri kecuali butuh augmented node atau arena kustom.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu mengevaluasi keputusan pakai pustaka vs bangun sendiri dengan checklist terukur.</p>
<h4>Poin bahasan</h4>
<ul><li>Utamakan pustaka standar (`std::map`, `BTreeMap`, `TreeMap`)</li><li>Alasan sah bangun sendiri: Interval/Order-Statistic Tree, Arena 32-bit, Lock-Free</li><li>Syarat wajib: `verify_invariants()`, fuzzing 100k+ op, destruktor non-rekursif</li><li>Benchmark melampaui kapasitas L3 cache CPU</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Menulis RB Tree atau B+-Tree kustom tanpa suite uji invarian otomatis hampir selalu menyisakan bug penghapusan atau pointer yang muncul di produksi.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Checklist minimum: (1) validator invarian O(n), (2) fuzzer deterministik vs oracle, (3) destruktor bebas stack-overflow, (4) benchmark di atas ukuran L3 cache.</p>
<h4>Contoh &amp; latihan</h4>
<p>Untuk mencari irisan 500.000 jadwal real-time, `std::map` tidak menyimpan `max_high`. Membangun Augmented Interval RB Tree dibenarkan—asalkan dilengkapi validator Bab 16.A dan fuzzer Bab 16.B. Latihan: Sebutkan tiga alasan teknis untuk tidak menulis Red-Black Tree sendiri pada proyek aplikasi bisnis standar.</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada keputusan rekayasa praktis untuk struktur pohon.</p>
<h4>Keterkaitan</h4>
<p>Merangkum implementasi (Bab 15) dan pengujian (Bab 16); rujukan: Thomas H. Cormen dkk., Introduction to Algorithms, Ed. 4 (2022), §14.1–§14.3; Mark Allen Weiss, Data Structures and Algorithm Analysis in C++, Ed. 4 (2014), §4.4.</p>
<h4>Kesalahan umum</h4>
<p>Menulis ulang RB Tree dari nol hanya untuk key-value biasa, lalu mengujinya hanya dengan 5 unit test manual.</p>
</details>
<details>
<summary><h3>D. Tiga Skenario Terpadu: Indeks SQL, Autocomplete 10 Juta Frasa, dan Penjadwal Interval</h3></summary>
<p><strong>Catatan:</strong> Tiga studi kasus menunjukkan integrasi B+-Tree, Radix/Top-K Trie, dan Augmented Interval Tree untuk memecahkan masalah produksi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu memetakan kebutuhan fungsional dan SLA latensi ke arsitektur pohon yang tepat.</p>
<h4>Poin bahasan</h4>
<ul><li>Skenario 1: Indeks SQL `WHERE merchant_id = ? AND created_at BETWEEN ? AND ?`</li><li>Skenario 2: Autocomplete 10 juta frasa berlatensi p99 &lt; 5 ms</li><li>Skenario 3: Penjadwal ruang rapat real-time O(log n)</li><li>Verifikasi memori, I/O, dan pembaruan</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Skenario 1 memakai B+-Tree komposit `(merchant_id, created_at)`. Skenario 2 memakai Compressed Radix Trie + `top_k` tercache. Skenario 3 memakai Augmented Interval Red-Black Tree (`max_high`).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Latensi perkiraan: Skenario 1 ~2–4 halaman; Skenario 2 ~O(|p| + K) &lt; 100 µs; Skenario 3 ~O(log n) ≈ 25 langkah untuk 1 juta jadwal.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada 10 juta frasa rata-rata 25 karakter: Trie mentah butuh &gt; 80 juta node (&gt; 2 GB). Radix Trie + Arena 32-bit + Top-5 ID tercache menyusut ke ~14 juta node (~560 MB), melayani kueri &lt; 1 ms. Latihan: Pada Skenario 1, mengapa `(created_at, merchant_id)` jauh lebih buruk daripada `(merchant_id, created_at)`?</p>
<h4>Batas Cakupan</h4>
<p>Sintesis aplikasi Bab 9, 12, 13, dan 15; tidak membahas sistem terdistribusi.</p>
<h4>Keterkaitan</h4>
<p>Mengintegrasikan seluruh aplikasi Buku 04; rujukan: Silberschatz, Korth, &amp; Sudarshan, Database System Concepts, Ed. 7 (2019), Bab 14; Sedgewick &amp; Wayne, Algorithms, Ed. 4 (2011), §5.2; Cormen dkk., Introduction to Algorithms, Ed. 4 (2022), §14.3.</p>
<h4>Kesalahan umum</h4>
<p>Memakai B+-Tree untuk Skenario 3 dengan hanya mengindeks `start_time`, yang gagal mendeteksi interval panjang yang dimulai jauh sebelumnya.</p>
</details>
<details>
<summary><h3>E. Rangkuman Buku 04 dan Jembatan ke Buku 05 (Heap dan Priority Queue)</h3></summary>
<p><strong>Catatan:</strong> Buku 04 menguasai pencarian terurut penuh O(log n) dan prefiks O(L); Buku 05 berfokus pada pohon khusus pelacak ekstremum via Heap.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu membedakan Balanced Search Tree (urutan penuh) dan Binary Heap (ekstremum saja) menuju Buku 05.</p>
<h4>Poin bahasan</h4>
<ul><li>Rekap Buku 04: Traversal, BST, AVL, RB, B/B+-Tree, Trie, dan aplikasi</li><li>Kapan urutan penuh berlebihan: bila hanya butuh `find-min` dan `extract-min`</li><li>Binary Heap: array kontigu tanpa pointer, `find-min` O(1), `build-heap` O(n)</li><li>Peta jalan menuju Buku 05: Heap dan Priority Queue</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Balanced Search Tree menjaga urutan total seluruh n elemen dengan overhead pointer (~24–40 B/node). Bila hanya butuh prioritas tertinggi berulang kali, Binary Heap cukup memakai array padat ber-`find-min` O(1).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Membangun Binary Heap dari n elemen acak memakan Θ(n) (Floyd's heapify), lebih cepat daripada n penyisipan ke RB Tree sebesar Θ(n log n).</p>
<h4>Contoh &amp; latihan</h4>
<p>Antrean 1.000.000 item yang hanya butuh `push` dan `pop_min`: RB Tree butuh ~40 MB pointer + alokasi heap, sedangkan Binary Heap di array hanya butuh 8 MB memori kontigu, 0 pointer, dan `peek_min` O(1) — topik utama Buku 05. Latihan: Jika aplikasi butuh `pop_min()`, `pop_max()`, dan `predecessor(x)` sekaligus, mengapa Binary Heap tunggal tidak cukup?</p>
<h4>Batas Cakupan</h4>
<p>Menutup Buku 04 menuju Buku 05 (Heap dan Priority Queue); tidak membahas graph (Buku 11).</p>
<h4>Keterkaitan</h4>
<p>Menutup Buku 04 menuju Buku 05 dalam rumpun Struktur Data; rujukan: Thomas H. Cormen dkk., Introduction to Algorithms, Ed. 4 (2022), §12–§13; Robert Sedgewick &amp; Kevin Wayne, Algorithms, Ed. 4 (2011), §3.2–§3.3.</p>
<h4>Kesalahan umum</h4>
<p>Memakai Balanced Search Tree untuk antrean prioritas murni tanpa kueri rentang, membuang memori pointer dan lokalitas cache array Heap.</p>
</details>
</details>
