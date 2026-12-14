<h1>Heap: Priority Queue dan Heapsort</h1>

<h2>Daftar Bab Buku 05</h2>

<p><strong>Batas Cakupan:</strong> Heap (min/max heap, insert, extract-min, heapify, heapsort, priority queue); aplikasi (Dijkstra, event simulation, scheduling); aplikasi di industri. TIDAK membahas tree seimbang (dibahas di Buku 04)</p>


<details>
<summary><h2>Bab 1: Peta Konsep Heap, ADT Priority Queue, dan Posisi terhadap Buku 04</h2></summary>
<p><strong>Catatan:</strong> Heap adalah struktur data berbasis pohon biner lengkap yang mengimplementasikan Abstract Data Type (ADT) Priority Queue untuk mengambil nilai paling ekstrem dalam waktu O(1) tanpa menjaga urutan total.</p>
<details>
<summary><h3>A. Peta Bahasan dan Batas Cakupan Buku 05</h3></summary>
<p><strong>Catatan:</strong> Buku 05 membedah Heap dan Priority Queue beserta aplikasinya di simulasi, penjadwalan, dan industri, tanpa mengulang teori pohon pencarian seimbang dari Buku 04.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu memetakan ruang lingkup materi Heap, Heapsort, dan Priority Queue serta batas tegasnya terhadap Buku 04 dan Buku 11.</p>
<h4>Poin bahasan</h4>
<ul><li>Cakupan inti: Min/Max Heap, insert, extract, buildHeap O(n), Heapsort, dan Indexed PQ</li><li>Varian lanjutan: d-ary Heap, Min-Max Heap, Dual-Heap, dan Mergeable Heap sekilas</li><li>Aplikasi: Top-K, K-way merge, relaksasi jarak Dijkstra, event simulation, dan OS scheduling</li><li>Batas tegas: tidak membahas BST/AVL/Red-Black (Buku 04) maupun teori graf umum (Buku 11)</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Priority Queue adalah ADT yang memprioritaskan elemen berdasarkan kunci (prioritas) bukan urutan kedatangan FIFO atau LIFO. Implementasi paling standar dan ramah memori ialah Binary Heap.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Jika n elemen hanya membutuhkan `find-min`/`extract-min` dan `insert`, Binary Heap memberi `find-min` O(1), `buildHeap` Θ(n), dan 0 pointer anak, jauh lebih ringkas daripada Red-Black Tree (Buku 04).</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada antrean 1.000.000 tugas berprioritas (integer 8 bita): Red-Black Tree butuh ~40 MB untuk pointer `left/right/parent/color`, sedangkan Binary Heap dalam array cukup 8 MB kontigu dan membangunnya dari data acak hanya butuh Θ(n) (~2×10⁶ perbandingan), bukan Θ(n log n) (~2×10⁷ perbandingan). Latihan: Sebutkan tiga contoh masalah nyata yang cukup diselesaikan dengan Priority Queue tanpa memerlukan BST/AVL dari Buku 04.</p>
<h4>Batas Cakupan</h4>
<p>Pengantar peta bab Buku 05; detail implementasi tiap operasi dibahas pada Bab 2–17.</p>
<h4>Keterkaitan</h4>
<p>Menjembatani struktur pohon terurut (Buku 04, Bab 18.E) menuju struktur ekstremum khusus; rujukan: Thomas H. Cormen dkk., Introduction to Algorithms, Ed. 4 (2022), §6.1 &amp; §6.5; Robert Sedgewick &amp; Kevin Wayne, Algorithms, Ed. 4 (2011), §2.4.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap Heap sebagai pengganti BST untuk kueri rentang `BETWEEN a AND b` atau `predecessor(x)`.</p>
</details>
<details>
<summary><h3>B. ADT Priority Queue vs Queue, Stack, dan Balanced Search Tree</h3></summary>
<p><strong>Catatan:</strong> ADT Priority Queue memisahkan antarmuka logis (`insert`, `peek`, `extract`) dari implementasi fisik sehingga pengembang bisa membandingkan array tak terurut, array terurut, BST, dan Heap.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu membandingkan kompleksitas operasi ADT Priority Queue pada empat struktur dasar.</p>
<h4>Poin bahasan</h4>
<ul><li>Operasi inti ADT Priority Queue: `insert`, `find_extreme` (peek), `extract_extreme`</li><li>Unordered array: `insert` O(1), `extract` O(n)</li><li>Ordered array: `insert` O(n), `extract` O(1)</li><li>Binary Heap: `insert` O(log n), `extract` O(log n), `peek` O(1), `build` O(n)</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Suatu Priority Queue menyimpan pasangan `(key, value)` dengan relasi urutan total pada `key`. Kebijakan antrean selalu mengeluarkan elemen dengan `key` terkecil (Min-PQ) atau terbesar (Max-PQ).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk n operasi `insert` disusul n operasi `extract`: unordered array dan ordered array sama-sama memakan Θ(n²), sedangkan Binary Heap memakan Θ(n log n).</p>
<h4>Contoh &amp; latihan</h4>
<p>Jika n = 100.000: `insert` + `extract` pada ordered array butuh ~100.000² / 4 = 2,5×10⁹ pergeseran elemen (~2,5 detik), sedangkan Binary Heap hanya butuh ~100.000 × 17 ≈ 1,7×10⁶ operasi (~15 milidetik). Latihan: Kapan array tak terurut justru lebih cepat daripada Binary Heap jika terdapat 10.000.000 `insert` dan hanya 3 kali `find_max`?</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada perbandingan antarmuka dan kompleksitas dasar; implementasi detail array Heap dibahas di Bab 2.</p>
<h4>Keterkaitan</h4>
<p>Membandingkan langsung Stack/Queue (Buku 01–02) dan BST (Buku 04) terhadap PQ; rujukan: Mark Allen Weiss, Data Structures and Algorithm Analysis in C++, Ed. 4 (2014), §6.1–§6.2; Michael T. Goodrich, Roberto Tamassia, &amp; Michael H. Goldwasser, Data Structures and Algorithms in Java, Ed. 6 (2014), §9.1–§9.2.</p>
<h4>Kesalahan umum</h4>
<p>Memilih `sorted list` atau array terurut untuk beban kerja campuran `insert` dan `extract` dengan n besar karena tergiur `peek` O(1).</p>
</details>
<details>
<summary><h3>C. Dua Aksioma Binary Heap: Structure Property dan Heap-Order Property</h3></summary>
<p><strong>Catatan:</strong> Binary Heap bertumpu pada dua invarian sekaligus: bentuk pohon biner lengkap (structure property) dan relasi urutan induk-anak (heap-order property).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu membedakan dua aksioma Binary Heap dan memeriksa keabsahan suatu pohon terhadap keduanya.</p>
<h4>Poin bahasan</h4>
<ul><li>Structure property: seluruh level terisi penuh kecuali level terbawah yang diisi rapat dari kiri</li><li>Heap-order property (Min-Heap): `key(parent) ≤ key(child)` untuk setiap node non-akar</li><li>Heap-order property (Max-Heap): `key(parent) ≥ key(child)` untuk setiap node non-akar</li><li>Ketiadaan syarat urutan antara anak kiri dan anak kanan</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Pohon biner adalah Binary Heap jika dan hanya jika: (1) ia adalah Complete Binary Tree (semua daun berada di kedalaman h atau h − 1, dan level h terisi dari kiri ke kanan tanpa celah), serta (2) memenuhi sifat urutan heap di seluruh sisi induk-anak.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Karena sifat Complete Binary Tree, tinggi h untuk n node terkunci persis pada h = ⌊log₂ n⌋, menjamin tidak ada jalur akar-ke-daun yang lebih panjang dari ⌊log₂ n⌋ + 1 node.</p>
<h4>Contoh &amp; latihan</h4>
<p>Array `[3, 8, 5, 12, 10, 7]` membentuk Min-Heap valid: akar `3` ≤ anak `8, 5`; `8` ≤ anak `12, 10`; `5` ≤ anak kiri `7`; dan tidak ada celah di level terbawah. Perhatikan bahwa anak kanan akar (`5`) lebih kecil dari anak kiri (`8`) — ini sepenuhnya sah pada Heap! Latihan: Periksa apakah array `[4, 9, 6, 15, 7, 8]` memenuhi kedua aksioma Min-Heap; jelaskan di indeks mana pelanggaran terjadi bila ada.</p>
<h4>Batas Cakupan</h4>
<p>Terbatas pada Binary Heap standar; aturan khusus Min-Max Heap dibahas di Bab 9.</p>
<h4>Keterkaitan</h4>
<p>Menetapkan syarat invarian yang diaudit ulang di Bab 17; rujukan: Mark Allen Weiss, Data Structures and Algorithm Analysis in C++, Ed. 4 (2014), §6.3.1–§6.3.2; Thomas H. Cormen dkk., Introduction to Algorithms, Ed. 4 (2022), §6.1.</p>
<h4>Kesalahan umum</h4>
<p>Mengira pada Min-Heap anak kiri harus selalu lebih kecil daripada anak kanan (mencampuradukkan invarian Heap dengan BST).</p>
</details>
<details>
<summary><h3>D. Min-Heap vs Max-Heap dan Generalisasi Comparator</h3></summary>
<p><strong>Catatan:</strong> Min-Heap dan Max-Heap identik secara algoritmik dan hanya berbeda pada arah operator perbandingan (`&lt;` vs `&gt;`), yang mudah digeneralisasi melalui fungsi comparator.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu mengonversi algoritma Min-Heap ke Max-Heap serta menulis comparator aman untuk objek majemuk.</p>
<h4>Poin bahasan</h4>
<ul><li>Dualitas Min-Heap (`a &lt; b`) dan Max-Heap (`a &gt; b`)</li><li>Negasi kunci numerik sebagai trik cepat (dengan kewaspadaan overflow `INT_MIN`)</li><li>Comparator majemuk untuk tuple `(prioritas, timestamp, id)`</li><li>Konvensi pustaka standar: `heapq` Python (Min) vs `std::priority_queue` C++ (Max)</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Operator pembanding `less_priority(a, b)` menentukan apakah elemen `a` lebih berhak naik ke akar daripada `b`. Mengubah Min-Heap menjadi Max-Heap cukup membalik hasil fungsi pembanding tersebut.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Waspada trik negasi `-x` pada integer bertanda 32-bit (`int32_t`): negasi `INT32_MIN` (`-2.147.483.648`) tidak muat di `+2.147.483.647` dan memicu undefined behavior atau tetap negatif.</p>
<h4>Contoh &amp; latihan</h4>
<p>Untuk antrean cetak dengan `prioritas` kecil dulu dan `id` kecil dulu saat seri: `cmp(A, B)` mengembalikan `(A.prio, A.id) &lt; (B.prio, B.id)`. Tugas `(1, 105)` mengalahkan `(1, 112)` dan `(2, 10)`. Latihan: Tulis aturan comparator untuk Max-Heap berdasarkan `skor` tertinggi, dan jika `skor` seri, pilih `waktu_submit` paling awal (terkecil).</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada definisi relasi urutan total; masalah stabilitas tie-breaking dengan counter dibahas lebih lanjut di Bab 16.</p>
<h4>Keterkaitan</h4>
<p>Menjelaskan perbedaan konvensi antar-bahasa (Bab 16.B); rujukan: Robert Sedgewick &amp; Kevin Wayne, Algorithms, Ed. 4 (2011), §2.4; Michael T. Goodrich, Roberto Tamassia, &amp; Michael H. Goldwasser, Data Structures and Algorithms in Java, Ed. 6 (2014), §9.1.</p>
<h4>Kesalahan umum</h4>
<p>Melakukan `return a - b;` sebagai comparator integer di C/Java yang rentan integer overflow ketika `a = -2×10⁹` dan `b = +2×10⁹`.</p>
</details>
<details>
<summary><h3>E. Mengapa Heap Bukan Struktur Total-Order: Implikasi pada Pencarian &amp; Kueri</h3></summary>
<p><strong>Catatan:</strong> Heap hanya menjaga urutan parsial sepanjang jalur vertikal akar-ke-daun sehingga pencarian nilai sembarang atau elemen terbesar di Min-Heap membutuhkan O(n).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menentukan operasi mana yang cepat dan mana yang lambat pada Binary Heap serta alasan matematisnya.</p>
<h4>Poin bahasan</h4>
<ul><li>Urutan parsial: setiap subpohon independen satu sama lain secara horizontal</li><li>Lokasi elemen maksimum pada Min-Heap ber-n elemen: pasti di salah satu dari ⌈n/2⌉ daun</li><li>Pencarian nilai `x` sembarang tetap Ω(n) pada kasus terburuk</li><li>Penghapusan/iterasi terurut tanpa merusak heap tidak bisa dilakukan dalam O(n)</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Berbeda dari BST yang menerapkan total order secara inorder, Min-Heap hanya menjamin jalur akar-ke-daun terurut menaik. Dua subpohon saudara tidak memiliki relasi urutan apa pun.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pada Min-Heap berukuran n, elemen maksimum berada di salah satu daun (indeks `⌊n/2⌋` sampai `n − 1`), sehingga menemukannya tanpa struktur tambahan membutuhkan pemindaian Θ(n/2) = Θ(n) elemen.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada Min-Heap 1.000.000 elemen: `find_min()` selesai dalam 1 pembacaan (`A[0]`, ~1 ns), sedangkan `find_max()` harus memeriksa 500.000 daun terakhir (~500 µs), dan membaca seluruh array secara berurutan `A[0..n-1]` tidak menghasilkan urutan terurut menaik. Latihan: Pada Min-Heap `[2, 5, 4, 10, 8, 9, 6]`, di indeks mana saja elemen terbesar mungkin berada, dan berapa elemen yang harus diperiksa untuk menemukannya?</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada keterbatasan sifat parsial Binary Heap standar; solusi dua-ekstremum dibahas di Bab 9.</p>
<h4>Keterkaitan</h4>
<p>Mempertegas batas fungsional terhadap BST/RB (Buku 04); rujukan: Thomas H. Cormen dkk., Introduction to Algorithms, Ed. 4 (2022), §6.1; Mark Allen Weiss, Data Structures and Algorithm Analysis in C++, Ed. 4 (2014), §6.3.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap array internal Binary Heap `[A[0], A[1], ..., A[n-1]]` sudah terurut menaik dan langsung melakukan binary search di atasnya.</p>
</details>
</details>
<details>
<summary><h2>Bab 2: Representasi Array Heap, Indeks 0-based vs 1-based, dan Cache Locality</h2></summary>
<p><strong>Catatan:</strong> Kepadatan Complete Binary Tree memungkinkan seluruh topologi Heap disimpan di dalam satu array datar tanpa satu pun pointer `left`, `right`, atau `parent`.</p>
<details>
<summary><h3>A. Pemetaan Indeks Array: 0-based vs 1-based Indexing</h3></summary>
<p><strong>Catatan:</strong> Rumus aritmetika indeks sederhana menghubungkan setiap node dengan induk dan kedua anaknya secara instan dalam O(1).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menurunkan dan mengonversi rumus indeks induk/anak pada konvensi 0-based dan 1-based.</p>
<h4>Poin bahasan</h4>
<ul><li>Konvensi 0-based: `parent = (i - 1) // 2`, `left = 2*i + 1`, `right = 2*i + 2`</li><li>Konvensi 1-based (sentinel di indeks 0): `parent = i // 2`, `left = 2*i`, `right = 2*i + 1`</li><li>Optimasi bit-shift: `i &gt;&gt; 1`, `i &lt;&lt; 1`, `(i &lt;&lt; 1) | 1` pada 1-based</li><li>Indeks batas daun pertama: `n // 2` (0-based) vs `n // 2 + 1` (1-based)</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Karena Complete Binary Tree terisi rapat dari kiri ke kanan per level (level-order), posisi setiap node ke-i unik dan dapat dihitung secara aritmetika langsung tanpa menyimpan pointer.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pada 0-based (ukuran n): node internal berada di `0 .. ⌊n/2⌋ − 1`, dan daun berada di `⌊n/2⌋ .. n − 1`. Pada 1-based (ukuran n, indeks `1..n`): node internal di `1 .. ⌊n/2⌋`, dan daun di `⌊n/2⌋ + 1 .. n`.</p>
<h4>Contoh &amp; latihan</h4>
<p>Misalkan array 0-based berpanjang n = 7: `[10, 15, 20, 30, 25, 40, 50]`. Untuk node `i = 1` (`15`): `parent = (1−1)//2 = 0` (`10`), `left = 2(1)+1 = 3` (`30`), `right = 2(1)+2 = 4` (`25`). Daun dimulai pada indeks `7 // 2 = 3` (nilai `30, 25, 40, 50`). Latihan: Konversikan indeks anak kiri, anak kanan, dan induk dari node `i = 5` pada array 0-based ke posisinya jika array memakai 1-based indexing.</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada pemetaan Binary Heap; rumus umum d-ary Heap dibahas di Subbab 8.A.</p>
<h4>Keterkaitan</h4>
<p>Menerapkan representasi array Complete Binary Tree (Buku 04, Bab 1.D) ke Heap; rujukan: Thomas H. Cormen dkk., Introduction to Algorithms, Ed. 4 (2022), §6.1; Robert Sedgewick &amp; Kevin Wayne, Algorithms, Ed. 4 (2011), §2.4.</p>
<h4>Kesalahan umum</h4>
<p>Mencampur rumus 0-based dan 1-based (misalnya memakai `left = 2*i` pada array 0-based, sehingga akar di indeks 0 terus-menerus menunjuk ke dirinya sendiri `2*0 = 0`).</p>
</details>
<details>
<summary><h3>B. Sifat Complete Binary Tree dan Pembuktian Tinggi ⌊log₂ n⌋</h3></summary>
<p><strong>Catatan:</strong> Kepadatan Complete Binary Tree memastikan jumlah node pada setiap tinggi tertentu terjaga ketat sehingga tinggi pohon tidak pernah melebihi ⌊log₂ n⌋.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menghitung jumlah node minimum/maksimum pada tinggi h serta jumlah node pada ketinggian tertentu.</p>
<h4>Poin bahasan</h4>
<ul><li>Hubungan tinggi h dan jumlah node: `2^h ≤ n ≤ 2^(h+1) - 1`</li><li>Pembuktian tinggi eksak `h = ⌊log₂ n⌋`</li><li>Batas jumlah node dengan tinggi subpohon `k`: maksimal `⌈n / 2^(k+1)⌉`</li><li>Implikasi langsung pada batas langkah `sift-up` dan `sift-down`</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Tinggi suatu pohon dengan n ≥ 1 node adalah panjang jalur terpanjang dari akar ke daun. Pada Complete Binary Tree, level 0..h−1 penuh berisi `2^h − 1` node, dan level h berisi antara `1` hingga `2^h` node.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Dari `2^h ≤ n &lt; 2^(h+1)`, mengambil logaritma basis 2 menghasilkan `h ≤ log₂ n &lt; h + 1`, sehingga `h = ⌊log₂ n⌋`. Selain itu, jumlah node ber-tinggi k (diukur dari bawah) paling banyak `⌈n / 2^(k+1)⌉`.</p>
<h4>Contoh &amp; latihan</h4>
<p>Untuk n = 100.000: `2^16 = 65.536 ≤ 100.000 &lt; 131.072 = 2^17`, sehingga tinggi eksak = 16. Jumlah daun (k=0) = `⌈100.000 / 2⌉ = 50.000`, node ber-tinggi 1 (k=1) ≤ `25.000`, dan seterusnya. Latihan: Hitung tinggi eksak h serta batas maksimum node dengan tinggi subpohon k = 2 pada Heap berisi n = 500 elemen.</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada sifat kombinatorial Binary Heap; pembuktian jumlah biaya buildHeap penuh dilanjutkan di Bab 5.</p>
<h4>Keterkaitan</h4>
<p>Menjadi dasar pembuktian `buildHeap` Θ(n) (Bab 5.C); rujukan: Thomas H. Cormen dkk., Introduction to Algorithms, Ed. 4 (2022), §6.1 &amp; §6.3; Mark Allen Weiss, Data Structures and Algorithm Analysis in C++, Ed. 4 (2014), §6.3.1.</p>
<h4>Kesalahan umum</h4>
<p>Menghitung tinggi pohon dari jumlah node termasuk 1 saat n = 1 (mengira heap 1 elemen punya tinggi 1 alih-alih 0).</p>
</details>
<details>
<summary><h3>C. Kepadatan Memori Tanpa Pointer vs Pohon Berpointer (BST/AVL/RB)</h3></summary>
<p><strong>Catatan:</strong> Menghilangkan seluruh pointer struktural membuat Binary Heap memakai memori 3–6× lebih hemat per elemen dibanding Balanced Search Tree.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menghitung jejak memori (memory footprint) Binary Heap vs Red-Black Tree pada arsitektur 64-bit.</p>
<h4>Poin bahasan</h4>
<ul><li>Overhead node RB/AVL 64-bit: 3 pointer (24 B) + warna/tinggi + header malloc (~16 B)</li><li>Binary Heap dalam `std::vector`: hanya payload murni + faktor kapasitas dinamis (~1–2×)</li><li>Ketiadaan fragmentasi heap allocator saat push/pop berulang</li><li>Penghematan TLB (Translation Lookaside Buffer) miss pada array kontigu</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Pada sistem 64-bit, setiap node terpisah di heap allocator membutuhkan pointer `left` (8 B), `right` (8 B), `parent` (8 B), metadata warna/tinggi (4–8 B), serta header allocator (~8–16 B). Array Binary Heap menyimpan 0 B overhead struktural per elemen.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk N elemen bertipe `int64_t` (8 B): Binary Heap butuh tepat `8N` bita (atau hingga `16N` bita bila kapasitas array dinamis baru digandakan). Red-Black Tree butuh `~48N` hingga `~56N` bita tersebar di heap.</p>
<h4>Contoh &amp; latihan</h4>
<p>Menyimpan N = 8.000.000 elemen 8-bita: Binary Heap memakan ~64 MB dalam satu blok kontigu (~32 halaman huge-page 2 MB / 16.384 halaman 4 KB). Red-Black Tree memakan ~384–448 MB tersebar di ratusan ribu halaman memori, memicu jauh lebih banyak TLB miss. Latihan: Hitung rasio pemakaian RAM antara Binary Heap dan AVL Tree (asumsikan 3 pointer 8 B, `int height` + padding 8 B, header malloc 16 B) untuk 4.000.000 kunci 8-bita.</p>
<h4>Batas Cakupan</h4>
<p>Terbatas pada perbandingan memori in-place; arena allocator untuk pohon seimbang dibahas di Buku 04 (Bab 15.A).</p>
<h4>Keterkaitan</h4>
<p>Membandingkan langsung jejak memori struktur array vs pointer-based (Buku 04, Bab 15.A); rujukan: Mark Allen Weiss, Data Structures and Algorithm Analysis in C++, Ed. 4 (2014), §6.3; Michael T. Goodrich, Roberto Tamassia, &amp; Michael H. Goldwasser, Data Structures and Algorithms in Java, Ed. 6 (2014), §9.3.</p>
<h4>Kesalahan umum</h4>
<p>Mengabaikan overhead allocator per objek (`malloc` header + alignment padding) saat menghitung pemakaian memori node terpisah di RAM.</p>
</details>
<details>
<summary><h3>D. Lokalitas Cache CPU pada Level Atas Heap dan Efek Prefetch</h3></summary>
<p><strong>Catatan:</strong> Beberapa level teratas Binary Heap (indeks 0..63) menempati sedikit cache line L1 yang selalu panas, sedangkan akses tingkat dalam tetap lebih ramah cache daripada pointer acak.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menganalisis pola akses cache line CPU selama `sift-up` dan `sift-down` pada Binary Heap.</p>
<h4>Poin bahasan</h4>
<ul><li>Level 0–3 (15 elemen pertama, 120 B untuk `int64`) muat dalam 2 cache line L1</li><li>Komparasi dua anak bersebelahan (`2i+1` dan `2i+2`) berada di cache line yang sama</li><li>Akses indeks berurutan saat `sift-up` vs loncatan indeks saat `sift-down` pada array besar</li><li>Mengapa `sift-up` dan `sift-down` pada level bawah tetap lebih sedikit miss daripada RB Tree</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Dalam cache line CPU berukuran 64 bita, elemen `A[2i+1]` dan `A[2i+2]` selalu bersebelahan secara fisik. Satu kali pembacaan memori untuk anak kiri otomatis membawa anak kanan ke dalam L1 cache secara gratis.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk tipe 8-bita: 7 level teratas (127 elemen = 1.016 bita) muat di 16 cache line (~1 KB, jauh di bawah L1 cache 32–64 KB). Hanya 3–4 langkah terakhir menuju dasar array berjuta elemen yang berpotensi menyentuh L3/RAM.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada Heap berisi 1.048.576 `int64_t` (8 MB, 20 level): 12 level teratas (4.095 elemen = 32 KB) muat di L1 cache, dan 15 level teratas (32.767 elemen = 256 KB) muat di L2 cache. Artinya 75% jalur `sift-down` berjalan pada latensi L1/L2 (~1–4 ns), dan tiap pasang anak selalu berbagi 1 cache line. Latihan: Berapa banyak elemen bertipe `uint32_t` (4 bita) yang dapat dibaca bersama dalam satu cache line 64 bita saat mengakses anak `A[2i+1]`?</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada cache locality Binary Heap; optimasi d-ary Heap untuk cache line dibahas di Subbab 8.C.</p>
<h4>Keterkaitan</h4>
<p>Melengkapi analisis cache CPU dari Buku 04 (Bab 15.B); rujukan: Robert Sedgewick &amp; Kevin Wayne, Algorithms, Ed. 4 (2011), §2.4; Mark Allen Weiss, Data Structures and Algorithm Analysis in C++, Ed. 4 (2014), §6.3.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap `sift-down` pada array 10 juta elemen memicu 23 cache miss ke RAM; kenyataannya separuh lebih langkah atas selalu berada di L1/L2 cache.</p>
</details>
<details>
<summary><h3>E. Validasi Properti Heap is_heap() dalam Waktu Θ(n)</h3></summary>
<p><strong>Catatan:</strong> Memeriksa apakah sebuah array acak membentuk Min-Heap atau Max-Heap valid cukup menguji tiap node internal terhadap kedua anaknya dalam satu lintasan linear.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menulis fungsi `is_min_heap(A)` dalam Θ(n) waktu dan O(1) ruang tambahan.</p>
<h4>Poin bahasan</h4>
<ul><li>Cukup iterasi node internal `i = 0 .. ⌊n/2⌋ - 1` (0-based)</li><li>Uji `A[i] ≤ A[2i+1]` dan (bila `2i+2 &lt; n`) `A[i] ≤ A[2i+2]`</li><li>Berhenti seketika (early exit) pada pelanggaran pertama</li><li>Aplikasi sebagai assertion otomatis pada pengujian unit</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Suatu array A berukuran n memenuhi Min-Heap invariant jika dan hanya jika untuk setiap node internal `i` (`0 ≤ i &lt; ⌊n/2⌋`), nilai `A[i]` tidak lebih besar daripada anak kiri `A[2i+1]` maupun anak kanan `A[2i+2]` (bila ada).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Karena hanya menguji paling banyak `2 · ⌊n/2⌋ ≤ n` perbandingan dalam satu loop tanpa rekursi, kompleksitasnya persis O(n) waktu dan O(1) ruang.</p>
<h4>Contoh &amp; latihan</h4>
<p>Uji `A = [2, 5, 4, 8, 9, 3, 7]` (n = 7, internal `i = 0, 1, 2`): `i=0`: `2 ≤ 5` dan `2 ≤ 4` (ok); `i=1`: `5 ≤ 8` dan `5 ≤ 9` (ok); `i=2`: `4 ≤ 3` SALAH! Fungsi langsung mengembalikan `false` pada `i = 2`. Latihan: Berapa jumlah perbandingan maksimal yang dilakukan `is_min_heap()` pada array valid berukuran n = 16?</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada verifikasi array Heap standar; differential fuzzing penuh dibahas di Bab 17.</p>
<h4>Keterkaitan</h4>
<p>Menjadi fondasi penguji otomatis Bab 17.A; rujukan: Robert Sedgewick &amp; Kevin Wayne, Algorithms, Ed. 4 (2011), §2.4; Thomas H. Cormen dkk., Introduction to Algorithms, Ed. 4 (2022), §6.1.</p>
<h4>Kesalahan umum</h4>
<p>Lupa mengecek batas `2*i + 2 &lt; n` pada node internal terakhir saat n genap, yang menyebabkan pembacaan di luar batas array (out-of-bounds read).</p>
</details>
</details>
<details>
<summary><h2>Bab 3: Operasi Dasar I — Penyisipan (insert) dan Sift-Up (percolateUp)</h2></summary>
<p><strong>Catatan:</strong> Penyisipan pada Binary Heap menjaga bentuk Complete Binary Tree dengan menaruh elemen baru di ujung array lalu menaikkannya (`sift-up`) hingga syarat urutan pulih.</p>
<details>
<summary><h3>A. Mekanisme insert(x) di Ujung Array dan Sift-Up Langkah demi Langkah</h3></summary>
<p><strong>Catatan:</strong> Menambahkan elemen ke slot kosong paling akhir menjaga kepadatan pohon, lalu `sift-up` menukar elemen ke atas selama ia lebih ekstrem daripada induknya.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menelusuri penyisipan elemen baru ke Min-Heap maupun Max-Heap langkah demi langkah.</p>
<h4>Poin bahasan</h4>
<ul><li>Tambahkan `x` di indeks `n`, naikkan `n ← n + 1` (menjaga Complete Binary Tree)</li><li>Loop `sift-up`: selama `i &gt; 0` dan `A[i] &lt; A[parent(i)]` (Min-Heap)</li><li>Berhenti saat `i == 0` atau `A[parent(i)] ≤ A[i]`</li><li>Invarian dipulihkan hanya sepanjang jalur ke akar (≤ ⌊log₂ n⌋ langkah)</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Operasi `insert(x)` menempatkan `x` pada indeks `n` dan memanggil `sift_up(n)`. Selama node di indeks `i` bukan akar dan melanggar urutan terhadap `parent = (i - 1) // 2`, keduanya bertukar tempat dan `i` bergerak ke `parent`.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Kompleksitas waktu kasus terburuk ialah Θ(log n) karena tinggi Complete Binary Tree adalah ⌊log₂ n⌋, dan ruang bantu adalah O(1) (iteratif).</p>
<h4>Contoh &amp; latihan</h4>
<p>Min-Heap awal: `[5, 10, 8, 15, 20]` (n=5). Sisipkan `4` di `i=5`: `parent(5) = 2` (`8`). Karena `4 &lt; 8`, tukar → `[5, 10, 4, 15, 20, 8]`, `i=2`. `parent(2) = 0` (`5`). Karena `4 &lt; 5`, tukar → `[4, 10, 5, 15, 20, 8]`, `i=0`. Berhenti. Hasil akhir: `[4, 10, 5, 15, 20, 8]`. Latihan: Mulai dari Min-Heap `[4, 10, 5, 15, 20, 8]`, sisipkan `6` lalu `2`. Tunjukkan isi array setelah setiap penyisipan.</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada penyisipan ke array dinamis standar; optimasi pengurangan penulisan memori dibahas di Subbab 3.D.</p>
<h4>Keterkaitan</h4>
<p>Pasangan langsung dari operasi `extract` (Bab 4) dan `decrease-key` (Bab 6); rujukan: Mark Allen Weiss, Data Structures and Algorithm Analysis in C++, Ed. 4 (2014), §6.3.3; Robert Sedgewick &amp; Kevin Wayne, Algorithms, Ed. 4 (2011), §2.4.</p>
<h4>Kesalahan umum</h4>
<p>Menaruh elemen baru di awal array atau membiarkan celah kosong saat menyisipkan, yang langsung merusak Structure Property.</p>
</details>
<details>
<summary><h3>B. Analisis Kompleksitas: Kasus Terbaik O(1) vs Kasus Terburuk O(log n)</h3></summary>
<p><strong>Catatan:</strong> Penyisipan hanya naik setinggi jumlah pelanggaran terhadap leluhur, sehingga berbiaya O(1) bila elemen baru tidak lebih ekstrem dari induk akhirnya.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu membedakan input yang memicu kasus terbaik O(1) dan kasus terburuk Θ(log n) pada `insert`.</p>
<h4>Poin bahasan</h4>
<ul><li>Kasus terbaik: `x ≥ A[parent(n)]` (Min-Heap) → 1 perbandingan, 0 pertukaran (O(1))</li><li>Kasus terburuk: `x` menjadi minimum baru → naik tepat ⌊log₂ n⌋ tingkat (Θ(log n))</li><li>Urutan input menaik pada Min-Heap selalu memicu O(1) per insert</li><li>Urutan input menurun pada Min-Heap selalu memicu Θ(log n) per insert</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Jika elemen yang disisipkan lebih besar atau sama dengan induk daunnya pada Min-Heap, loop `sift-up` langsung berhenti pada pemeriksaan pertama. Sebaliknya, menyisipkan nilai minimum baru memaksa elemen berjalan sampai ke akar (`i = 0`).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Membangun Min-Heap dengan n kali `insert` berurutan memakan Θ(n) jika input sudah terurut menaik, dan Θ(n log n) jika input terurut menurun.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada Min-Heap berisi 1.023 elemen (tinggi 9): menyisipkan `999.999` membandingkan dengan `A[511]` saja (1 perbandingan, O(1)). Menyisipkan `-1` memaksa 10 perbandingan dan 10 pertukaran naik hingga indeks 0 (Θ(log n)). Latihan: Berikan contoh urutan 7 bilangan yang saat dimasukkan satu per satu ke Min-Heap kosong menghasilkan total tepat 0 pertukaran.</p>
<h4>Batas Cakupan</h4>
<p>Analisis deterministik kasus terbaik dan terburuk; analisis rata-rata untuk distribusi acak dibahas di Subbab 3.C.</p>
<h4>Keterkaitan</h4>
<p>Menjadi kontras terhadap `buildHeap` bottom-up (Bab 5.A); rujukan: Thomas H. Cormen dkk., Introduction to Algorithms, Ed. 4 (2022), §6.5; Mark Allen Weiss, Data Structures and Algorithm Analysis in C++, Ed. 4 (2014), §6.3.3.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap setiap operasi `insert` pada Heap selalu memakan waktu tepat log₂ n langkah tanpa melihat nilai kunci.</p>
</details>
<details>
<summary><h3>C. Mengapa Rata-Rata Penyisipan Acak Berbiaya O(1) Konstan</h3></summary>
<p><strong>Catatan:</strong> Untuk kunci acak yang terdistribusi seragam, lebih dari separuh elemen Heap berada di level terbawah sehingga rata-rata `sift-up` hanya naik ~1,6 hingga 2 tingkat.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menjelaskan intuisi probabilistik mengapa `insert` acak berbiaya ekspektasi O(1).</p>
<h4>Poin bahasan</h4>
<ul><li>Lebih dari 50% node berada di level daun terakhir dan 75% di dua level terbawah</li><li>Probabilitas elemen acak baru lebih kecil dari induknya di suatu level k</li><li>Jumlah pertukaran ekspektasi konvergen ke konstanta kecil (&lt; 2 pertukaran)</li><li>Perbedaan asumsi: input acak i.i.d. vs input adversarial/terurut terbalik</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Karena separuh elemen Heap berada di daun dan nilai di level atas sudah tersaring kecil (pada Min-Heap), elemen acak baru cenderung lebih besar daripada induk atau kakeknya sehingga cepat berhenti.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Secara analitis (Porter &amp; Simon), rata-rata jumlah pertukaran saat menyisipkan elemen acak seragam ke Heap berukuran besar konvergen ke konstanta ≈ 1,61 (O(1) ekspektasi).</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada Min-Heap acak berukuran 1.000.000 (tinggi 19): nilai rata-rata di level 18 berada di persentil atas (~70%–90%), sedangkan elemen acak baru rata-rata berada di persentil ke-50; peluang elemen baru naik menembus lebih dari 3 level ke atas kurang dari ~12%. Latihan: Mengapa rata-rata O(1) pada `insert` acak tidak berarti n kali `insert` selalu aman diasumsikan O(n) untuk input produksi adversarial (seperti stream waktu terbalik)?</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada intuisi probabilistik dan batas asumsi distribusi acak; pembuktian teori bilangan penuh di luar cakupan.</p>
<h4>Keterkaitan</h4>
<p>Melengkapi analisis Subbab 3.B dan Bab 5; rujukan: Robert Sedgewick &amp; Kevin Wayne, Algorithms, Ed. 4 (2011), §2.4; Mark Allen Weiss, Data Structures and Algorithm Analysis in C++, Ed. 4 (2014), §6.3.3.</p>
<h4>Kesalahan umum</h4>
<p>Mengandalkan klaim rata-rata O(1) untuk menggantikan `buildHeap` O(n) saat membangun Heap dari data yang berpotensi terurut terbalik.</p>
</details>
<details>
<summary><h3>D. Optimasi Hole-Assignment: Mengganti Swap 3-Tulis dengan Shift 1-Tulis</h3></summary>
<p><strong>Catatan:</strong> Mengganti `swap(A[i], A[parent])` (3 kali tulis memori per level) dengan teknik pergeseran lubang (`hole`) memangkas penulisan memori hampir tiga kali lipat.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menulis `sift-up` dengan metode hole-assignment dan menghitung penghematan penulisan memori.</p>
<h4>Poin bahasan</h4>
<ul><li>Swap standar: `tmp = A[i]; A[i] = A[p]; A[p] = tmp` (3 writes per level)</li><li>Hole-assignment: simpan `x = A[i]` di register sekali, geser `A[i] = A[p]` (1 write per level)</li><li>Tulis `x` satu kali di posisi akhir saat loop selesai</li><li>Sangat efektif untuk tipe struct besar (bukan hanya `int`)</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Dalam teknik hole-assignment (disebut juga `percolateUp` Weiss), elemen baru `x` disimpan di variabel lokal sementara. Di setiap tingkat yang dinaiki, nilai induk cukup disalin turun ke `A[hole]`, lalu `x` ditulis tepat satu kali setelah posisi final ditemukan.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk kenaikan setinggi k level: metode swap melakukan `3k` penulisan array, sedangkan metode hole melakukan `k + 1` penulisan array.</p>
<h4>Contoh &amp; latihan</h4>
<p>Jika elemen baru berupa struct 32 bita naik k = 15 level: `swap` menulis `3 × 15 × 32 = 1.440` bita ke array, sedangkan hole-assignment hanya menulis `(15 + 1) × 32 = 512` bita (hemat ~64% bandwidth tulis). Latihan: Telusuri nilai array pada setiap langkah saat menyisipkan `3` ke `[5, 10, 8, 15, 20]` menggunakan teknik hole-assignment.</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada optimasi `sift-up`; teknik identik diterapkan pada `sift-down` di Bab 4.</p>
<h4>Keterkaitan</h4>
<p>Mengikuti implementasi klasik Mark Allen Weiss, Data Structures and Algorithm Analysis in C++, Ed. 4 (2014), §6.3.3; serta Michael T. Goodrich, Roberto Tamassia, &amp; Michael H. Goldwasser, Data Structures and Algorithms in Java, Ed. 6 (2014), §9.3.</p>
<h4>Kesalahan umum</h4>
<p>Lupa menulis `A[hole] = x` setelah loop berakhir, yang meninggalkan duplikat nilai induk di posisi terakhir.</p>
</details>
<details>
<summary><h3>E. Alokasi Kapasitas Array Dinamis dan Penanganan Resize saat Insert</h3></summary>
<p><strong>Catatan:</strong> Saat array Heap penuh, penggandaan kapasitas menjaga biaya insert tetap O(log n) amortisasi, sedangkan `reserve(n)` di awal mencegah realokasi sama sekali.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menghitung biaya amortisasi realokasi dan memilih strategi kapasitas untuk beban kerja latensi ketat.</p>
<h4>Poin bahasan</h4>
<ul><li>Pertumbuhan kapasitas geometrik (2× atau 1,5×): biaya salin amortisasi O(1)</li><li>Lonjakan latensi tunggal (tail latency spike) saat resize array jutaan elemen</li><li>Pre-alokasi (`reserve`) bila batas atas ukuran antrean diketahui</li><li>Bounded Max-Size Heap untuk Top-K tanpa realokasi</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Array dinamis mengalokasikan blok memori baru berukuran `2 * cap` saat `size == cap`, menyalin seluruh `n` elemen lama, lalu membebaskan blok lama.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Meskipun biaya amortisasi tetap O(1) per elemen, satu kali resize pada `n = 8.388.608` (64 MB) menyalin 64 MB RAM secara sinkron, memicu lonjakan latensi p99,9 beberapa milidetik.</p>
<h4>Contoh &amp; latihan</h4>
<p>Dalam sistem Top-1000 atau simulator dengan batas diketahui 1.000.000 event: memanggil `reserve(1_000_000)` saat inisialisasi menghilangkan 20 kali realokasi dan menjaga seluruh `insert` bebas jeda alokasi memori. Latihan: Mengapa menumbuhkan kapasitas array Heap sebesar `+100` elemen tetap setiap penuh (bukan 2×) mengubah biaya total n kali `insert` dari O(n log n) menjadi Θ(n²)?</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada manajemen memori array Heap; struktur chunked/segmented vector di luar cakupan.</p>
<h4>Keterkaitan</h4>
<p>Menghubungkan array dinamis (Buku 01) dengan operasi `insert` Heap; rujukan: Thomas H. Cormen dkk., Introduction to Algorithms, Ed. 4 (2022), §6.5 &amp; §16.4; Michael T. Goodrich, Roberto Tamassia, &amp; Michael H. Goldwasser, Data Structures and Algorithms in Java, Ed. 6 (2014), §9.3.</p>
<h4>Kesalahan umum</h4>
<p>Melakukan realokasi dengan penambahan konstan `cap += C` di dalam loop `insert` jutaan elemen.</p>
</details>
</details>

<details>
<summary><h2>Bab 4: Operasi Dasar II — Ekstraksi Ekstremum (extract) dan Sift-Down</h2></summary>
<p><strong>Catatan:</strong> Mengambil dan menghapus elemen akar tanpa merusak bentuk Complete Binary Tree dilakukan dengan memindahkan elemen paling akhir ke akar lalu menurunkannya (`sift-down`).</p>
<details>
<summary><h3>A. Mekanisme peek O(1) dan extract_min/max O(log n)</h3></summary>
<p><strong>Catatan:</strong> Elemen paling ekstrem selalu berada di indeks 0 (`peek` O(1)), sedangkan `extract` memindahkannya keluar dan memulihkan heap lewat `sift-down`.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu membedakan `peek` dan `extract` serta menangani kasus tepi heap kosong atau berukuran 1.</p>
<h4>Poin bahasan</h4>
<ul><li>`peek()` mengembalikan `A[0]` tanpa memodifikasi array (O(1))</li><li>`extract()` menyimpan `root = A[0]`, menaruh `A[n-1]` ke `A[0]`, menurunkan `n`</li><li>Panggil `sift_down(0)` hanya jika `n &gt; 0` setelah pengurangan ukuran</li><li>Penanganan error/exception pada kondisi underflow (`n == 0`)</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Operasi `extract_min()` mengambil nilai minimum dari `A[0]`, memindahkan elemen terakhir `A[n - 1]` ke `A[0]`, mengecilkan ukuran `n ← n - 1`, lalu memanggil `sift_down(0)` untuk mengembalikan sifat urutan.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pembacaan `peek()` berbiaya Θ(1), sedangkan `extract_min()` berbiaya Θ(log n) pada kasus terburuk karena `sift_down` turun paling banyak ⌊log₂ n⌋ tingkat.</p>
<h4>Contoh &amp; latihan</h4>
<p>Min-Heap `[2, 5, 4, 10, 8, 9]` (n=6): `extract_min()` menyimpan `2`, menaruh `9` ke `A[0]` → `[9, 5, 4, 10, 8]` (n=5). `sift_down(0)` membandingkan anak `5` dan `4`, memilih anak terkecil `4`, tukar → `[4, 5, 9, 10, 8]`. Di `i=2`, tidak ada anak (`2*2+1 = 5 ≥ 5`), selesai. Nilai kembali `2`. Latihan: Mulai dari Max-Heap `[50, 30, 40, 10, 20, 15]`, lakukan dua kali `extract_max()` dan tuliskan isi array setelah masing-masing operasi.</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada kontrak dan alur `peek`/`extract`; optimasi tanpa perbandingan ulang dibahas di Subbab 4.D.</p>
<h4>Keterkaitan</h4>
<p>Melengkapi operasi `insert` (Bab 3) dan dipakai berulang di Heapsort (Bab 7); rujukan: Thomas H. Cormen dkk., Introduction to Algorithms, Ed. 4 (2022), §6.2 &amp; §6.5; Robert Sedgewick &amp; Kevin Wayne, Algorithms, Ed. 4 (2011), §2.4.</p>
<h4>Kesalahan umum</h4>
<p>Langsung mengakses `A[0]` tanpa memeriksa `n == 0`, atau menggeser seluruh array `A[1..n-1]` ke kiri (O(n)) alih-alih memindahkan `A[n-1]` ke `A[0]`.</p>
</details>
<details>
<summary><h3>B. Mengapa Elemen Terakhir Dipindah ke Akar (Menjaga Structure Property)</h3></summary>
<p><strong>Catatan:</strong> Jika penghapusan akar langsung menaikkan anak terkecil berantai ke atas tanpa mengambil elemen terakhir, lubang kosong akan muncul di tengah level bawah.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu membuktikan mengapa hanya elemen indeks `n - 1` yang dapat mengisi akar sambil mempertahankan kepadatan Complete Binary Tree.</p>
<h4>Poin bahasan</h4>
<ul><li>Mempromosikan anak terkecil secara langsung meninggalkan celah (hole) di daun</li><li>Celah di tengah array memutus rumus aritmetika indeks `2i + 1` dan `2i + 2`</li><li>Menghapus elemen paling akhir `A[n - 1]` satu-satunya cara mengecilkan Complete Binary Tree menjadi ukuran `n - 1`</li><li>Keterpisahan peran: struktur dipertahankan lebih dulu, urutan dipulihkan kemudian</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Dalam Complete Binary Tree berukuran n, satu-satunya node yang penghapusannya tetap menghasilkan Complete Binary Tree sah berukuran n − 1 adalah node paling akhir di indeks `n − 1`.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Memindahkan `A[n − 1]` ke indeks 0 mempertahankan Structure Property secara instan dalam O(1), lalu `sift_down(0)` memulihkan Heap-Order Property dalam O(log n).</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada heap `[1, 3, 2, 7, 5, 6, 4]` (n=7): bila kita mempromosikan `2` ke akar lalu `4` naik menggantikan `2`, slot indeks 6 memang kosong (kebetulan aman). Namun bila kita mempromosikan `2` lalu `6` (bila `6 &lt; 4`), slot indeks 5 kosong sementara indeks 6 masih berisi `4` — array menjadi berlubang dan melanggar Complete Binary Tree! Latihan: Tunjukkan pada heap 6 elemen `[1, 4, 2, 8, 9, 5]` mengapa menaikkan anak terkecil secara langsung tanpa memindah `A[5]` menciptakan celah ilegal.</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada justifikasi struktural Binary Heap array.</p>
<h4>Keterkaitan</h4>
<p>Menegaskan kembali aksioma Complete Binary Tree (Subbab 1.C); rujukan: Mark Allen Weiss, Data Structures and Algorithm Analysis in C++, Ed. 4 (2014), §6.3.3; Michael T. Goodrich, Roberto Tamassia, &amp; Michael H. Goldwasser, Data Structures and Algorithms in Java, Ed. 6 (2014), §9.3.</p>
<h4>Kesalahan umum</h4>
<p>Mencoba mengisi posisi akar yang kosong dengan menggeser subpohon ke atas tanpa menyisipkan `A[n - 1]`, yang merusak pemetaan indeks.</p>
</details>
<details>
<summary><h3>C. Logika Sift-Down: Memilih Anak Paling Ekstrem dan Kasus 1 Anak</h3></summary>
<p><strong>Catatan:</strong> Saat menurunkan elemen pada Min-Heap, kita wajib membandingkannya dengan anak yang lebih kecil di antara kedua anaknya agar sifat heap terhadap anak lainnya ikut terjaga.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menulis loop `sift_down` yang aman terhadap node dengan 2 anak, 1 anak kiri saja, maupun 0 anak.</p>
<h4>Poin bahasan</h4>
<ul><li>Hitung `left = 2*i + 1` dan `right = 2*i + 2`</li><li>Pilih `best = left`; jika `right &lt; n` dan `A[right] &lt; A[left]`, set `best = right`</li><li>Jika `A[i] ≤ A[best]`, berhenti (invarian sudah pulih)</li><li>Tukar `A[i]` dan `A[best]`, lanjutkan dengan `i = best`</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Loop `sift_down(i)` berjalan selama node `i` masih memiliki minimal satu anak (`2*i + 1 &lt; n`). Di setiap iterasi, kita menentukan anak yang lebih ekstrem (`best`) lalu menukarnya bila `A[i]` kalah prioritas dari `A[best]`.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Di setiap level, diperlukan maksimal 2 perbandingan (1 antar-anak bila `right &lt; n`, 1 induk vs `best`), sehingga total perbandingan ≤ `2 · ⌊log₂ n⌋`.</p>
<h4>Contoh &amp; latihan</h4>
<p>Min-Heap `[12, 5, 7, 10, 15]` (n=5, `i=0`): `left=1` (`5`), `right=2` (`7`). Karena `5 &lt; 7`, `best=1`. `12 &gt; 5` → tukar → `[5, 12, 7, 10, 15]`, `i=1`. Sekarang `left=3` (`10`), `right=4` (`15`), `best=3`. `12 &gt; 10` → tukar → `[5, 10, 7, 12, 15]`, `i=3`. Karena `2*3+1 = 7 ≥ 5`, berhenti. Latihan: Mengapa kita tidak boleh menukar `A[i]` dengan anak kiri yang lebih kecil dari `A[i]` jika anak kanan ternyata jauh lebih kecil lagi dari anak kiri?</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada `sift_down` standar dua-perbandingan per level; varian Floyd dibahas di Subbab 4.D.</p>
<h4>Keterkaitan</h4>
<p>Merupakan `Max-Heapify` / `Min-Heapify` inti pada Thomas H. Cormen dkk., Introduction to Algorithms, Ed. 4 (2022), §6.2; dan `sink` pada Robert Sedgewick &amp; Kevin Wayne, Algorithms, Ed. 4 (2011), §2.4.</p>
<h4>Kesalahan umum</h4>
<p>Lupa memeriksa `right &lt; n` sebelum membandingkan `A[right]` dan `A[left]`, atau menukar dengan anak pertama yang lebih kecil alih-alih anak paling ekstrem.</p>
</details>
<details>
<summary><h3>D. Optimasi Floyd's Bottom-Up Sift-Down (Menghemat Setengah Perbandingan)</h3></summary>
<p><strong>Catatan:</strong> Karena elemen yang dipindahkan dari `A[n - 1]` hampir selalu berakhir di dekat daun, `sift-down` gaya Floyd turun lurus ke daun dengan 1 perbandingan per level lalu naik sedikit via `sift-up`.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menjelaskan mekanisme Floyd's bounce heuristic dan menghitung pengurangan jumlah perbandingan pada `extract` dan Heapsort.</p>
<h4>Poin bahasan</h4>
<ul><li>Fakta empiris: elemen dari `A[n - 1]` cenderung bernilai besar (pada Min-Heap)</li><li>Fase 1: turun langsung memilih anak terkecil tanpa membandingkan dengan `x` (1 perbandingan/level)</li><li>Fase 2: setelah mencapai daun, lakukan `sift-up` untuk menempatkan `x` (~1–2 langkah rata-rata)</li><li>Mengurangi jumlah perbandingan `extract` dan Heapsort dari ~2 log₂ n menjadi ~1 log₂ n</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Dalam `sift_down` standar, tiap level melakukan 2 perbandingan (`anak kiri vs anak kanan` dan `anak terbaik vs x`). Pada metode Floyd, fase turun hanya membandingkan `anak kiri vs anak kanan` untuk menggeser anak terbaik ke atas hingga daun, lalu `x` ditempatkan di daun dan dinaikkan via `sift_up`.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Total perbandingan turun dari `2 log₂ n` menjadi `log₂ n + O(1)` rata-rata (~50% penghematan), sangat menguntungkan bila fungsi pembanding mahal (misalnya membandingkan string panjang atau objek kompleks).</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada `n = 1.048.576` (`log₂ n = 20`): `extract_min` standar melakukan ~40 perbandingan (38–40 perbandingan). Dengan bottom-up Floyd, fase turun melakukan tepat 20 perbandingan dan fase `sift-up` rata-rata hanya ~1–2 perbandingan (~22 perbandingan total). Latihan: Jika biaya perbandingan `cmp()` 10× lebih mahal daripada penyalinan pointer (misalnya kunci string 100 karakter), berapa persen percepatan rata-rata yang didapat dari optimasi Floyd pada n = 10⁶?</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada optimasi perbandingan `sift_down`; digunakan juga pada varian Heapsort (Bab 7).</p>
<h4>Keterkaitan</h4>
<p>Menyempurnakan `sift_down` standar (Subbab 4.C); rujukan: Robert Sedgewick &amp; Kevin Wayne, Algorithms, Ed. 4 (2011), §2.4; Thomas H. Cormen dkk., Introduction to Algorithms, Ed. 4 (2022), §6.2 &amp; §6.4.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap optimasi Floyd mempercepat kompleksitas asimtotik menjadi di bawah O(log n); kompleksitas tetap Θ(log n), namun faktor konstantanya terpangkas hampir separuh.</p>
</details>
<details>
<summary><h3>E. Operasi Gabungan replace(x) / heapreplace dan pushpop dalam Satu Lintasan</h3></summary>
<p><strong>Catatan:</strong> Menggabungkan `extract` dan `insert` menjadi `replace(x)` atau `pushpop(x)` hanya memerlukan satu kali `sift_down`, bukan dua kali operasi O(log n) terpisah.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu membedakan `pushpop(x)` (push dulu lalu pop) dan `replace(x)` (pop dulu lalu push) serta memilih yang tepat untuk streaming Top-K.</p>
<h4>Poin bahasan</h4>
<ul><li>`replace(x)`: ambil `A[0]`, timpa `A[0] = x`, jalankan `sift_down(0)` (1 lintasan)</li><li>`pushpop(x)`: jika `x ≤ A[0]` (Min-Heap), langsung kembalikan `x` (O(1)!); jika tidak, jalankan `replace(x)`</li><li>Penghematan: 1 kali `sift_down` vs 1 `sift_down` + 1 `sift_up`</li><li>Pola standar `heapq.heapreplace` dan `heapq.heappushpop` di Python</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>`replace(x)` mengembalikan nilai akar lama dan memasukkan `x` langsung di posisi akar diikuti satu `sift_down(0)`. `pushpop(x)` secara logis memasukkan `x` lalu mengeluarkan nilai ekstrem: jika `x` sendiri sudah lebih ekstrem dari `A[0]`, heap tidak berubah dan `x` langsung dikembalikan dalam O(1).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pada algoritma Top-K terbesar menggunakan Min-Heap ukuran K: memanggil `if x &gt; heap[0]: heapreplace(heap, x)` (atau `heappushpop(heap, x)`) menghindari pembengkakan heap menjadi ukuran K + 1 dan memangkas separuh pekerjaan dibanding `insert` diikuti `extract`.</p>
<h4>Contoh &amp; latihan</h4>
<p>Min-Heap ukuran K=3 berisi `[10, 25, 18]`. Data baru `x = 7` datang: `heappushpop(7)` melihat `7 ≤ 10`, langsung mengembalikan `7` dalam O(1) tanpa menyentuh array! Data berikutnya `x = 20` datang: `20 &gt; 10`, sehingga `10` dikeluarkan, `20` ditaruh di `A[0]`, dan `sift_down(0)` menghasilkan `[18, 25, 20]` dalam 1 lintasan. Latihan: Jelaskan perbedaan hasil `heapreplace(H, 5)` dan `heappushpop(H, 5)` pada Min-Heap `H = [10, 20, 30]`.</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada antarmuka gabungan satu-lintasan; aplikasi penuh Top-K dibahas di Bab 11.</p>
<h4>Keterkaitan</h4>
<p>Menghubungkan `insert` (Bab 3) dan `extract` (Bab 4) menuju algoritma streaming (Bab 11.A–11.B); rujukan: Robert Sedgewick &amp; Kevin Wayne, Algorithms, Ed. 4 (2011), §2.4; Mark Allen Weiss, Data Structures and Algorithm Analysis in C++, Ed. 4 (2014), §6.4.1.</p>
<h4>Kesalahan umum</h4>
<p>Tertukar antara `heapreplace` dan `heappushpop` pada streaming Top-K sehingga elemen baru yang lebih kecil dari `heap[0]` tetap masuk dan mengusir elemen yang lebih besar.</p>
</details>
</details>
<details>
<summary><h2>Bab 5: Konstruksi Heap Linear buildHeap (Algoritma Floyd) dalam Θ(n)</h2></summary>
<p><strong>Catatan:</strong> Membangun Heap dari array acak berukuran n tidak membutuhkan Θ(n log n); algoritma bottom-up `buildHeap` menyelesaikannya tepat dalam waktu linear Θ(n).</p>
<details>
<summary><h3>A. Mengapa n Kali Insert Memakan Θ(n log n) pada Kasus Terburuk</h3></summary>
<p><strong>Catatan:</strong> Menyisipkan elemen satu per satu dari atas (`top-down`) memaksa setengah dari total elemen yang berada di level bawah berpotensi naik hingga kedalaman log₂ n.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menghitung batas bawah Ω(n log n) untuk pembangunan Heap secara top-down pada input terurut terbalik.</p>
<h4>Poin bahasan</h4>
<ul><li>Separuh elemen (n/2 elemen terakhir) masuk ke level terdalam h = ⌊log₂ n⌋</li><li>Pada Min-Heap dengan input menurun, tiap elemen baru naik penuh ke akar</li><li>Jumlah langkah total = Σ_{i=1}^{n} ⌊log₂ i⌋ = Θ(n log n)</li><li>Kebutuhan algoritma lebih baik saat seluruh n elemen sudah tersedia di awal</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Jika n elemen disisipkan ke Min-Heap kosong satu demi satu dalam urutan menurun (`n, n−1, ..., 1`), setiap elemen ke-i lebih kecil dari semua elemen sebelumnya dan naik sepanjang tinggi saat itu ⌊log₂ i⌋.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Total pertukaran ialah `Σ_{i=1}^{n} ⌊log₂ i⌋ ≥ (n/2) · ⌊log₂(n/2)⌋ = Ω(n log n)`.</p>
<h4>Contoh &amp; latihan</h4>
<p>Untuk n = 1.024 dengan input menurun `1024..1`: 512 elemen terakhir masing-masing naik 9–10 tingkat (~4.800+ pertukaran), sehingga total langkah mendekati ~8.200 pertukaran. Latihan: Hitung jumlah pasti pertukaran saat membangun Min-Heap dari `[7, 6, 5, 4, 3, 2, 1]` menggunakan 7 kali `insert` berurutan.</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada batas bawah konstruksi top-down sebagai motivasi algoritma Floyd.</p>
<h4>Keterkaitan</h4>
<p>Kontras langsung terhadap Subbab 3.B dan pembuka Subbab 5.B; rujukan: Thomas H. Cormen dkk., Introduction to Algorithms, Ed. 4 (2022), §6.3; Mark Allen Weiss, Data Structures and Algorithm Analysis in C++, Ed. 4 (2014), §6.3.4.</p>
<h4>Kesalahan umum</h4>
<p>Mengira karena rata-rata `insert` acak adalah O(1) maka `n` kali `insert` pasti selalu O(n) pada semua jenis input.</p>
</details>
<details>
<summary><h3>B. Algoritma Bottom-Up buildHeap Mulai dari Indeks ⌊n/2⌋ − 1</h3></summary>
<p><strong>Catatan:</strong> Seluruh daun sudah merupakan Heap berukuran 1 yang valid; `buildHeap` cukup memanggil `sift_down` mundur dari node internal terakhir hingga akar.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menelusuri eksekusi `buildHeap` bottom-up pada array sembarang.</p>
<h4>Poin bahasan</h4>
<ul><li>Daun (`⌊n/2⌋ .. n − 1`) sudah memenuhi invarian heap secara trivial</li><li>Loop mundur `i = ⌊n/2⌋ - 1` turun hingga `0`: panggil `sift_down(i)`</li><li>Invarian loop: semua node &gt; i sudah menjadi akar sub-heap yang valid</li><li>Sifat in-place tanpa memerlukan array baru</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Algoritma Floyd (`Build-Min-Heap`) melewati seluruh daun karena node tanpa anak tidak bisa melanggar heap-order. Ia memanggil `sift_down(i)` dari indeks `⌊n/2⌋ − 1` mundur ke `0`, menggabungkan dua sub-heap anak yang sudah valid pada setiap langkah.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Setiap panggilan `sift_down(i)` bekerja pada node ber-tinggi `h_i` dan melakukan paling banyak `h_i` langkah turun (≤ `2·h_i` perbandingan).</p>
<h4>Contoh &amp; latihan</h4>
<p>Ubah `A = [9, 6, 5, 2, 8, 1, 7]` (n=7) menjadi Min-Heap. Node internal: `i = 2, 1, 0`. `i=2` (`5`): anak `1` dan `7` → tukar `5` dan `1` → `[9, 6, 1, 2, 8, 5, 7]`. `i=1` (`6`): anak `2` dan `8` → tukar `6` dan `2` → `[9, 2, 1, 6, 8, 5, 7]`. `i=0` (`9`): anak `2` dan `1` → tukar `9` dan `1`, lalu turun lagi tukar `9` dan `5` → `[1, 2, 5, 6, 8, 9, 7]`. Latihan: Jalankan `buildMinHeap` bottom-up pada `[10, 3, 8, 9, 4, 2, 1, 6]` (n=8) dan tampilkan array setelah setiap iterasi `i`.</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada prosedur bottom-up; pembuktian kompleksitas Θ(n) dibahas di Subbab 5.C.</p>
<h4>Keterkaitan</h4>
<p>Merupakan `Build-Max-Heap` di Thomas H. Cormen dkk., Introduction to Algorithms, Ed. 4 (2022), §6.3; serta `buildHeap` di Mark Allen Weiss, Data Structures and Algorithm Analysis in C++, Ed. 4 (2014), §6.3.4.</p>
<h4>Kesalahan umum</h4>
<p>Memulai loop dari `i = 0` naik ke `⌊n/2⌋ − 1` dengan `sift_down`, yang tidak menggabungkan sub-heap yang valid sehingga menghasilkan heap rusak.</p>
</details>
<details>
<summary><h3>C. Pembuktian Matematis Kompleksitas Θ(n): Deret Σ h / 2^h = 2</h3></summary>
<p><strong>Catatan:</strong> Mayoritas node pada Heap berada dekat daun dengan tinggi 0 atau 1, sehingga jumlah total langkah turun di seluruh node konvergen ke batas linear ≤ 2n.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menurunkan batas atas Θ(n) pada `buildHeap` menggunakan deret geometri terdiferensiasi.</p>
<h4>Poin bahasan</h4>
<ul><li>Jumlah node pada ketinggian h (dari bawah): paling banyak `⌈n / 2^(h+1)⌉`</li><li>Biaya `sift_down` pada ketinggian h: O(h)</li><li>Total biaya ≤ `n · Σ_{h=0}^{⌊log₂ n⌋} h / 2^(h+1)`</li><li>Identitas deret tak hingga: `Σ_{h=0}^{∞} h / 2^h = 2`, sehingga total biaya = O(n)</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Untuk x = 1/2, turunan deret geometri `Σ_{k=0}^{∞} x^k = 1/(1−x)` memberikan `Σ_{k=0}^{∞} k · x^k = x / (1−x)²`. Substitusi `x = 1/2` menghasilkan `(1/2) / (1/4) = 2`.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Dengan demikian, total pekerjaan `buildHeap` dibatasi oleh `Σ_{h=0}^{⌊log₂ n⌋} ⌈n / 2^(h+1)⌉ · O(h) = O(n · Σ_{h=0}^{∞} h / 2^(h+1)) = O(n · 1) = Θ(n)`.</p>
<h4>Contoh &amp; latihan</h4>
<p>Uji angka untuk n = 1.023 (tinggi 9): 512 daun (0 langkah), 256 node tinggi 1 (≤ 256 langkah), 128 node tinggi 2 (≤ 256), 64 tinggi 3 (≤ 192), ..., 1 akar tinggi 9 (9). Jumlah = `256 + 256 + 192 + 128 + 80 + 48 + 28 + 16 + 9 = 1.013` langkah (&lt; n = 1.023!). Latihan: Hitung jumlah langkah `sift_down` maksimum teoretis (`Σ h · jumlah_node_tinggi_h`) untuk n = 31 (pohon sempurna tinggi 4).</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada bukti analitik `buildHeap` biner; generalisasi d-ary Heap mengikuti deret `h / d^h`.</p>
<h4>Keterkaitan</h4>
<p>Bukti klasik dari Thomas H. Cormen dkk., Introduction to Algorithms, Ed. 4 (2022), §6.3; serta Mark Allen Weiss, Data Structures and Algorithm Analysis in C++, Ed. 4 (2014), §6.3.4.</p>
<h4>Kesalahan umum</h4>
<p>Mengalikan jumlah node n dengan tinggi maksimum pohon log₂ n sehingga salah menyimpulkan `buildHeap` berbiaya Θ(n log n).</p>
</details>
<details>
<summary><h3>D. Perbandingan Empiris Θ(n) buildHeap vs Θ(n log n) Top-Down</h3></summary>
<p><strong>Catatan:</strong> Secara teoretis maupun di CPU modern, `buildHeap` bottom-up jauh lebih cepat daripada `n` kali `insert`, terutama pada data besar atau terurut terbalik.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu membandingkan jumlah perbandingan, pertukaran, dan perilaku cache antara kedua metode konstruksi.</p>
<h4>Poin bahasan</h4>
<ul><li>Top-down `n × insert`: O(n log n) terburuk, ~2–3× lebih lambat pada data menurun</li><li>Bottom-up `buildHeap`: selalu ≤ 2n perbandingan, Θ(n) pada semua permutasi</li><li>Keunggulan Python `heapq.heapify(list)` dan C++ `std::make_heap`</li><li>Kapan top-down terpaksa dipakai: saat data datang sebagai stream tak diketahui panjangnya</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>`buildHeap` memproses elemen yang sudah ada di array secara in-place dan hanya menyentuh node dekat daun sekali. Sebaliknya, top-down memaksa elemen baru menembus dari bawah ke atas berulang kali.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk n = 10.000.000 elemen terurut terbalik: top-down melakukan ~2,2×10⁸ perbandingan, sedangkan `buildHeap` bottom-up maksimal 2×10⁷ perbandingan (~11× lebih sedikit pekerjaan).</p>
<h4>Contoh &amp; latihan</h4>
<p>Di Python, membangun heap dari daftar 1.000.000 angka dengan `for x in data: heapq.heappush(h, x)` jauh lebih lambat (dan mengalokasikan resize list) dibanding `heapq.heapify(data)` yang mengeksekusi Floyd `buildHeap` di level C dalam waktu linear. Latihan: Jika Anda memiliki 5.000.000 log dalam array dan ingin mengambil 100 elemen terkecil, mana yang lebih cepat: `heapify` array 5 juta lalu 100× `extract_min`, atau memakai Min/Max-Heap ukuran 100?</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada perbandingan konstruksi batch vs inkremental.</p>
<h4>Keterkaitan</h4>
<p>Menghubungkan teori Subbab 5.C dengan praktik pustaka standar (Bab 16.B) dan Top-K (Bab 11.A); rujukan: Michael T. Goodrich, Roberto Tamassia, &amp; Michael H. Goldwasser, Data Structures and Algorithms in Java, Ed. 6 (2014), §9.3; Robert Sedgewick &amp; Kevin Wayne, Algorithms, Ed. 4 (2011), §2.4.</p>
<h4>Kesalahan umum</h4>
<p>Memakai loop `push()` berulang kali untuk mengonversi array yang sudah lengkap di RAM menjadi Priority Queue alih-alih memanggil `heapify` / `make_heap`.</p>
</details>
<details>
<summary><h3>E. Heapification In-Place Tanpa Alokasi Memori Baru</h3></summary>
<p><strong>Catatan:</strong> Karena `buildHeap` bekerja langsung di atas array masukan, aplikasi beranggaran memori ketat dapat mengubah buffer mentah menjadi Priority Queue dengan ruang tambahan O(1).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu memanfaatkan in-place heapification pada sistem embedded dan buffer tetap.</p>
<h4>Poin bahasan</h4>
<ul><li>Zero-allocation `heapify(buf, n)`: 0 panggilan `malloc` tambahan</li><li>Konversi langsung buffer jaringan/sensor menjadi Min-Heap</li><li>Kompatibel dengan array statis di sistem embedded / real-time</li><li>Peringatan: memodifikasi urutan array sumber secara destruktif</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>In-place `buildHeap` hanya membutuhkan satu atau dua variabel register sementara untuk proses `sift_down` (hole-assignment). Tidak ada alokasi array pembantu atau call stack rekursi bila ditulis iteratif.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Ruang tambahan persis O(1) (32–64 bita variabel lokal), sehingga aman dijalankan bahkan pada mikrokontroler tanpa heap allocator dinamis.</p>
<h4>Contoh &amp; latihan</h4>
<p>Sensor memantau 4.096 sampel dalam buffer statis `int16_t buf[4096]` (8 KB). Memanggil `make_min_heap_inplace(buf, 4096)` mengubah buffer menjadi Min-Heap dalam ~6.000 siklus CPU dengan 0 bita RAM tambahan; namun bila pemanggil masih butuh urutan kronologis asli `buf`, array harus disalin dulu. Latihan: Mengapa `buildHeap` iteratif lebih disukai daripada `buildHeap` rekursif pada sistem embedded yang memiliki batas stack hanya 4 KB?</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada in-place heapification; pengurutan penuh in-place dibahas di Bab 7 (Heapsort).</p>
<h4>Keterkaitan</h4>
<p>Menjadi langkah Fase 1 pada Heapsort (Subbab 7.A); rujukan: Thomas H. Cormen dkk., Introduction to Algorithms, Ed. 4 (2022), §6.3–§6.4; Mark Allen Weiss, Data Structures and Algorithm Analysis in C++, Ed. 4 (2014), §6.3.4.</p>
<h4>Kesalahan umum</h4>
<p>Melakukan `heapify` in-place langsung pada array yang masih dirujuk oleh indeks eksternal atau masih dibutuhkan dalam urutan kedatangan aslinya.</p>
</details>
</details>
<details>
<summary><h2>Bab 6: Operasi Lanjutan — Increase-Key, Decrease-Key, dan Arbitrary Delete</h2></summary>
<p><strong>Catatan:</strong> Mengubah prioritas atau menghapus item tertentu yang berada di tengah Heap memerlukan indeks posisi langsung (`pos[id]`) agar tetap berjalan dalam O(log n) tanpa pemindaian O(n).</p>
<details>
<summary><h3>A. Mengapa Pencarian Kunci Sembarang O(n) dan Solusi Indexed Priority Queue</h3></summary>
<p><strong>Catatan:</strong> Heap standar tidak tahu di indeks array mana suatu item berada; Indexed Priority Queue menambahkan peta `pos[id]` untuk melacak lokasi tiap item secara real-time.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu merancang struktur Indexed Priority Queue dengan array `heap[]`, `key[]`, dan `pos[]`.</p>
<h4>Poin bahasan</h4>
<ul><li>Kelemahan heap biasa: menemukan ID tugas tertentu butuh scan linear O(n)</li><li>Tiga array paralel (atau struct): `pq[k] = id`, `qp[id] = k` (posisi di heap), `keys[id]`</li><li>Invarian sinkronisasi: `pq[qp[id]] == id` dan `qp[pq[k]] == k`</li><li>Setiap pertukaran dua elemen di `sift_up`/`sift_down` wajib memperbarui `qp[]`</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Indexed Priority Queue (Sedgewick `IndexMinPQ` / Goodrich Adaptable PQ) memisahkan identitas logis `id` (0..N−1 atau handle) dari posisi fisiknya di array heap `k`. Array invers `qp[id]` selalu menyimpan indeks `k` saat ini.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Biaya tambahan memori ialah 1 array integer `qp` berukuran N (`4N` bita untuk `uint32_t`). Sebagai imbalan, `contains(id)`, `decrease_key(id, v)`, `increase_key(id, v)`, dan `delete(id)` semuanya berjalan dalam O(log n) (atau O(1) untuk `contains`).</p>
<h4>Contoh &amp; latihan</h4>
<p>Misalkan `pq = [id2, id0, id1]` dengan `keys = [15, 20, 10]`. Maka `qp[id2]=0, qp[id0]=1, qp[id1]=2`. Jika `id0` dan `id2` bertukar di heap, fungsi `swap_heap(0, 1)` memperbarui `pq = [id0, id2, id1]` sekaligus `qp[id0]=0` dan `qp[id2]=1`. Latihan: Diberikan `pq = [3, 1, 0, 2]` (0-based), tuliskan isi array invers `qp[0..3]` dan periksa invarian `pq[qp[i]] == i`.</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada Indexed PQ berbasis array ID padat; bila ID berupa kunci acak besar, `qp` diganti Hash Map.</p>
<h4>Keterkaitan</h4>
<p>Menjadi fondasi operasi `decrease-key` di Dijkstra (Bab 12.C) dan pembatalan timer (Bab 14.C); rujukan: Robert Sedgewick &amp; Kevin Wayne, Algorithms, Ed. 4 (2011), §2.4; Michael T. Goodrich, Roberto Tamassia, &amp; Michael H. Goldwasser, Data Structures and Algorithms in Java, Ed. 6 (2014), §9.5.</p>
<h4>Kesalahan umum</h4>
<p>Memperbarui posisi `pq[]` di `sift_up`/`sift_down` tetapi lupa memperbarui array invers `qp[]`, yang langsung merusak pemetaan handle.</p>
</details>
<details>
<summary><h3>B. Operasi decrease-key pada Min-Heap (dan increase-key pada Max-Heap)</h3></summary>
<p><strong>Catatan:</strong> Ketika nilai kunci di Min-Heap diperkecil, item menjadi lebih prioritas sehingga hanya mungkin melanggar urutan ke atas (induk) dan dipulihkan dengan `sift_up`.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menelusuri `decrease_key(id, new_key)` pada Min-Heap dan memverifikasi arah pergerakannya.</p>
<h4>Poin bahasan</h4>
<ul><li>Validasi syarat: `new_key &lt; keys[id]` pada Min-Heap</li><li>Perbarui `keys[id] = new_key`</li><li>Ambil posisi `k = qp[id]` lalu panggil `sift_up(k)`</li><li>Subpohon di bawah `k` tetap valid karena kunci `k` mengecil (makin kecil dari anak)</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Jika kunci pada node `k` di Min-Heap diperkecil, relasi `keys[k] ≤ keys[children]` pasti tetap terjaga (karena `new_key &lt; old_key ≤ keys[children]`). Pelanggaran hanya mungkin terjadi terhadap `parent(k)` sehingga cukup memanggil `sift_up(k)`.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Kompleksitas waktu `decrease_key` adalah O(log n) kasus terburuk dan O(1) ruang.</p>
<h4>Contoh &amp; latihan</h4>
<p>Min-Heap `pq = [id1(5), id2(12), id3(8), id0(20)]` (`qp[id0] = 3`). Panggil `decrease_key(id0, 3)`: ubah kunci `id0` menjadi `3`, lalu `sift_up(3)` membandingkan dengan induk `i=1` (`id2=12`) → tukar; lalu induk `i=0` (`id1=5`) → tukar. Hasil: `pq = [id0(3), id1(5), id3(8), id2(12)]`, `qp[id0]=0`. Latihan: Pada Max-Heap `[50, 30, 40, 10, 20]`, nilai `10` (indeks 3) dinaikkan menjadi `60` (`increase_key`). Telusuri perubahan isi array hingga selesai.</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada arah penguatan prioritas (`decrease-key` di Min-Heap, `increase-key` di Max-Heap).</p>
<h4>Keterkaitan</h4>
<p>Operasi kunci pada algoritma relaksasi jarak (Bab 12); rujukan: Thomas H. Cormen dkk., Introduction to Algorithms, Ed. 4 (2022), §6.5; Robert Sedgewick &amp; Kevin Wayne, Algorithms, Ed. 4 (2011), §2.4.</p>
<h4>Kesalahan umum</h4>
<p>Memanggil `sift_down` saat kunci diperkecil di Min-Heap, atau menerima `new_key &gt; old_key` pada fungsi `decrease_key` tanpa validasi.</p>
</details>
<details>
<summary><h3>C. Operasi increase-key pada Min-Heap (dan decrease-key pada Max-Heap)</h3></summary>
<p><strong>Catatan:</strong> Ketika kunci di Min-Heap diperbesar, prioritasnya melemah sehingga relasi terhadap induk tetap aman dan pelanggaran hanya mungkin terjadi ke bawah lewat `sift_down`.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menelusuri `increase_key(id, new_key)` pada Min-Heap dan menyatukannya menjadi fungsi umum `change_key`.</p>
<h4>Poin bahasan</h4>
<ul><li>Validasi syarat: `new_key &gt; keys[id]` pada Min-Heap</li><li>Perbarui `keys[id] = new_key` lalu panggil `sift_down(qp[id])`</li><li>Relasi dengan induk tetap sah karena `new_key &gt; old_key ≥ keys[parent]`</li><li>Penggabungan ke `change_key(id, new_key)`: pilih `sift_up` atau `sift_down` berdasar selisih</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Memperbesar kunci di Min-Heap tidak pernah melanggar syarat terhadap induk, tetapi dapat membuat node tersebut lebih besar dari satu atau kedua anaknya. Oleh sebab itu `sift_down(qp[id])` memulihkan invarian dalam satu lintasan turun.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Fungsi umum `change_key(id, new_key)` cukup menguji: jika `new_key &lt; old_key`, jalankan `sift_up(qp[id])`; jika `new_key &gt; old_key`, jalankan `sift_down(qp[id])` — keduanya O(log n).</p>
<h4>Contoh &amp; latihan</h4>
<p>Min-Heap `[4, 8, 6, 15, 12, 9]`. Kunci di indeks `0` (`4`) diperbesar menjadi `11`: `sift_down(0)` memilih anak terkecil `6` (indeks 2) → tukar `[6, 8, 11, 15, 12, 9]`; di indeks `2`, anak tunggal `9` &lt; `11` → tukar `[6, 8, 9, 15, 12, 11]`. Selesai. Latihan: Jika pada antrean tugas berbasis Min-Heap suatu tugas diturunkan prioritasnya (nilai bobot diperbesar dari 2 menjadi 25), fungsi mana yang dipanggil dan ke arah mana elemen bergerak?</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada pelemahan prioritas; aplikasi aging/penurunan prioritas dibahas di Bab 14.</p>
<h4>Keterkaitan</h4>
<p>Pasangan dari Subbab 6.B dan dasar `changeKey` di Robert Sedgewick &amp; Kevin Wayne, Algorithms, Ed. 4 (2011), §2.4; serta Michael T. Goodrich, Roberto Tamassia, &amp; Michael H. Goldwasser, Data Structures and Algorithms in Java, Ed. 6 (2014), §9.5.</p>
<h4>Kesalahan umum</h4>
<p>Menukar arah `sift_up` dan `sift_down` saat membungkus `change_key`.</p>
</details>
<details>
<summary><h3>D. Penghapusan Elemen Sembarang delete(id) via Swap Ujung + Sift Dua Arah</h3></summary>
<p><strong>Catatan:</strong> Menghapus elemen di tengah Heap pada indeks `k` dilakukan dengan menukarnya dengan elemen terakhir `n - 1`, mengecilkan ukuran, lalu memanggil `sift_up(k)` dan `sift_down(k)`.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menelusuri `delete(id)` pada indeks tengah dan menjelaskan mengapa elemen pengganti bisa naik maupun turun.</p>
<h4>Poin bahasan</h4>
<ul><li>Cari indeks `k = qp[id]`, tukar `pq[k]` dengan `pq[n - 1]`</li><li>Kurangi `n ← n - 1` dan tandai `qp[id] = -1` (tidak ada di heap)</li><li>Jika `k &lt; n`, pulihkan invarian dengan `sift_up(k)` diikuti `sift_down(k)`</li><li>Alternatif trik: `decrease_key(id, -∞)` lalu `extract_min()`</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Berbeda dengan `extract_min` di akar yang hanya bisa turun, elemen pengganti `A[n - 1]` yang ditaruh di indeks tengah `k` bisa lebih kecil dari induk `parent(k)` (harus naik) atau lebih besar dari anak `k` (harus turun), meskipun tidak pernah keduanya sekaligus.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Menjalankan `sift_up(k)` lalu `sift_down(k)` (hanya salah satu yang benar-benar bergerak) memulihkan heap dalam tepat O(log n) waktu tanpa perlu memeriksa nilai lama.</p>
<h4>Contoh &amp; latihan</h4>
<p>Min-Heap `[2, 5, 20, 10, 12, 30, 25, 14, 15]` (n=9). Hapus indeks `k=2` (`20`): tukar dengan ujung `A[8]` (`15`) → `n=8`, indeks 2 berisi `15`. Induknya `A[0]=2 ≤ 15` (tidak naik), anaknya `30` dan `25` ≥ `15` (tidak turun). Sebaliknya, pada Min-Heap `[1, 10, 2, 15, 20, 3, 4]` (n=7), menghapus `k=3` (`15`) menaruh ujung `A[6]=4` di indeks 3; karena `4 &lt; parent(3)=10`, ia naik lewat `sift_up(3)` menjadi `[1, 4, 2, 10, 20, 3]`. Latihan: Uji kasus di mana elemen `A[n - 1]` yang dipindah ke `k` harus melakukan `sift_up` pada Min-Heap `[1, 10, 2, 15, 20, 3, 4]` saat menghapus indeks `k = 1` (`10`).</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada penghapusan langsung berbasis Indexed PQ; teknik lazy deletion (tombstone) dibahas di Subbab 6.E dan Bab 9.D.</p>
<h4>Keterkaitan</h4>
<p>Melengkapi operasi Adaptable Priority Queue; rujukan: Michael T. Goodrich, Roberto Tamassia, &amp; Michael H. Goldwasser, Data Structures and Algorithms in Java, Ed. 6 (2014), §9.5; Robert Sedgewick &amp; Kevin Wayne, Algorithms, Ed. 4 (2011), §2.4.</p>
<h4>Kesalahan umum</h4>
<p>Hanya memanggil `sift_down(k)` saat menghapus elemen di tengah Heap, sehingga ketika `A[n - 1]` lebih kecil dari `parent(k)`, invarian heap rusak.</p>
</details>
<details>
<summary><h3>E. Alternatif Tanpa Indexed PQ: Lazy Deletion (Tombstone / Duplicate Entry)</h3></summary>
<p><strong>Catatan:</strong> Saat struktur Heap standar tidak mendukung `qp[id]` (seperti `heapq` Python), penghapusan dan pembaruan kunci disimulasikan lewat Lazy Deletion dengan menandai entri usang.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menerapkan Lazy Deletion dengan `deleted_set` atau versi generasi serta menghitung dampaknya pada ukuran heap.</p>
<h4>Poin bahasan</h4>
<ul><li>Lazy deletion: tandai ID sebagai terhapus/usang di struktur luar (Hash Set / array versi)</li><li>Saat `peek()` atau `extract()`, buang entri teratas selama ia berstatus usang</li><li>Update kunci: cukup sisipkan entri baru `(new_key, id, version++)`</li><li>Trade-off: sederhana, tetapi ukuran fisik heap dapat membengkak menjadi O(total_updates)</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Pada Lazy Deletion, modifikasi di tengah array heap dihindari sepenuhnya. Penghapusan hanya mencatat `tombstone` (misalnya `latest_version[id]++`), dan saat elemen muncul di puncak `A[0]`, entri yang versinya kedaluwarsa dibuang diam-diam.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Biaya per operasi menjadi O(log M) di mana M adalah total entri aktif + usang yang belum dibersihkan. Jika M melampaui `2 × jumlah_aktif`, heap dapat di-rebuild ulang dalam O(M) untuk menekan memori.</p>
<h4>Contoh &amp; latihan</h4>
<p>Antrean `heapq` memiliki 10.000 tugas aktif, lalu ada 90.000 pembaruan prioritas. Tanpa rebuild, ukuran fisik heap membengkak ke 100.000 entri (`log₂(100.000) ≈ 17` vs `13`). Memanggil rebuild saat `len(heap) &gt; 2 * len(active)` menjaga overhead memori ≤ 2×. Latihan: Mengapa `peek()` pada Priority Queue yang memakai Lazy Deletion harus melakukan loop pembersihan entri usang di puncak sebelum mengembalikan nilai?</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada pola Lazy Deletion umum; penerapannya pada Sliding Window Median dan Dijkstra dibahas di Bab 9.D dan 12.C.</p>
<h4>Keterkaitan</h4>
<p>Alternatif praktis terhadap Indexed PQ (Subbab 6.A–6.D); rujukan: Mark Allen Weiss, Data Structures and Algorithm Analysis in C++, Ed. 4 (2014), §6.4; Robert Sedgewick &amp; Kevin Wayne, Algorithms, Ed. 4 (2011), §4.4.</p>
<h4>Kesalahan umum</h4>
<p>Membaca `heap[0]` langsung pada `peek()` tanpa membuang entri usang di puncak, sehingga mengembalikan item yang sebenarnya sudah dihapus.</p>
</details>
</details>

<details>
<summary><h2>Bab 7: Heapsort — Algoritma Pengurutan In-Place Θ(n log n)</h2></summary>
<p><strong>Catatan:</strong> Heapsort mengubah array menjadi Max-Heap dalam Θ(n), lalu menukar akar dengan ujung belakang secara berulang untuk mengurutkan array secara in-place dalam Θ(n log n) terburuk.</p>
<details>
<summary><h3>A. Fase 1 (buildMaxHeap) dan Fase 2 (Ekstraksi Mundur In-Place)</h3></summary>
<p><strong>Catatan:</strong> Untuk mengurutkan menaik (ascending) secara in-place, Heapsort memakai Max-Heap agar elemen terbesar langsung diletakkan di akhir array.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menelusuri dua fase Heapsort langkah demi langkah pada array kecil.</p>
<h4>Poin bahasan</h4>
<ul><li>Fase 1: `buildMaxHeap(A)` menaruh elemen terbesar di `A[0]` dalam Θ(n)</li><li>Fase 2: untuk `end = n - 1` turun ke `1`, tukar `A[0]` dan `A[end]`</li><li>Kurangi ukuran aktif heap menjadi `end`, lalu panggil `sift_down(0, end)`</li><li>Bagian terurut menumpuk dari kanan ke kiri (`A[end..n-1]`)</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Menggunakan Max-Heap (bukan Min-Heap) memungkinkan pengurutan menaik tanpa array tambahan: elemen maksimum di `A[0]` ditukar langsung ke posisi finalnya di `A[end]`, lalu batas ukuran heap menyusut satu.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Invarian loop Fase 2: sub-array `A[0..end]` adalah Max-Heap elemen tersisa, dan `A[end+1..n-1]` berisi elemen terbesar dalam urutan menaik final.</p>
<h4>Contoh &amp; latihan</h4>
<p>Array `[4, 10, 3, 5, 1]` (n=5). Fase 1 (`buildMaxHeap`): `[10, 5, 3, 4, 1]`. Fase 2: tukar `10` &amp; `1` (`[1, 5, 3, 4 | 10]`) → `sift_down(0, 4)` → `[5, 4, 3, 1 | 10]`; tukar `5` &amp; `1` (`[1, 4, 3 | 5, 10]`) → `sift_down(0, 3)` → `[4, 1, 3 | 5, 10]`; tukar `4` &amp; `3` → `[3, 1 | 4, 5, 10]`; tukar `3` &amp; `1` → `[1, 3, 4, 5, 10]`. Latihan: Lacak Fase 1 dan Fase 2 Heapsort menaik pada array `[7, 2, 9, 4, 5]`.</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada algoritma Heapsort standar; varian Floyd dan peran di Introsort dibahas di Subbab 7.D–7.E.</p>
<h4>Keterkaitan</h4>
<p>Menggabungkan `buildHeap` (Bab 5) dan `sift_down` (Bab 4); rujukan: Thomas H. Cormen dkk., Introduction to Algorithms, Ed. 4 (2022), §6.4; Robert Sedgewick &amp; Kevin Wayne, Algorithms, Ed. 4 (2011), §2.4.</p>
<h4>Kesalahan umum</h4>
<p>Memakai Min-Heap untuk mengurutkan menaik secara in-place, yang menghasilkan urutan menurun atau memaksa alokasi array output kedua.</p>
</details>
<details>
<summary><h3>B. Analisis Kompleksitas Θ(n log n) Kasus Terburuk dan Ruang O(1)</h3></summary>
<p><strong>Catatan:</strong> Heapsort menjamin waktu Θ(n log n) di semua kasus—terbaik, rata-rata, maupun terburuk—dengan ruang tambahan persis O(1).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu membuktikan batas waktu Θ(n log n) dan menjelaskan mengapa batas bawah perbandingan Ω(n log n) tercapai.</p>
<h4>Poin bahasan</h4>
<ul><li>Fase 1: Θ(n) waktu</li><li>Fase 2: `n - 1` iterasi `sift_down` pada ukuran `i` → `Σ log₂ i = Θ(n log n)`</li><li>Batas terbaik pada elemen berbeda tetap Ω(n log n) (bukan adaptif)</li><li>Ruang tambahan O(1) (jika `sift_down` ditulis iteratif)</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Fase 1 memakan Θ(n), sedangkan Fase 2 menjalankan `n − 1` kali `sift_down` pada heap berukuran `n − 1` turun ke `2`. Karena separuh ekstraksi bekerja pada heap berukuran ≥ n/2, total perbandingan ialah Ω(n log n) dan O(n log n).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Jika semua elemen identik (`A[i] == c`), `sift_down` berhenti di level pertama sehingga waktu menjadi Θ(n); namun bila semua kunci berbeda, elemen yang dipindahkan dari daun belakang hampir selalu turun kembali ke dekat dasar sehingga bahkan array yang sudah terurut tetap memakan Θ(n log n).</p>
<h4>Contoh &amp; latihan</h4>
<p>Untuk n = 1.000.000 elemen berbeda yang sudah terurut menaik `[1..1.000.000]`: Insertion Sort butuh ~10⁶ langkah (O(n)), tetapi Heapsort tetap membalik seluruhnya ke Max-Heap lalu mengekstrak ~1,9×10⁷ perbandingan (Θ(n log n)). Latihan: Mengapa `buildMaxHeap` hanya memakan Θ(n) sedangkan seluruh Heapsort memakan Θ(n log n)?</p>
<h4>Batas Cakupan</h4>
<p>Analisis asimtotik teoretis Heapsort.</p>
<h4>Keterkaitan</h4>
<p>Menegaskan batas atas worst-case yang dipakai sebagai pengaman di Subbab 7.E; rujukan: Thomas H. Cormen dkk., Introduction to Algorithms, Ed. 4 (2022), §6.4; Mark Allen Weiss, Data Structures and Algorithm Analysis in C++, Ed. 4 (2014), §7.5.1.</p>
<h4>Kesalahan umum</h4>
<p>Mengira Heapsort bersifat adaptif (menjadi O(n) saat array input sudah hampir terurut).</p>
</details>
<details>
<summary><h3>C. Ketidakstabilan Heapsort (Non-Stable Sort) dan Penyebabnya</h3></summary>
<p><strong>Catatan:</strong> Pertukaran jarak jauh selama `buildHeap` dan ekstraksi akar membuat Heapsort tidak mempertahankan urutan relatif elemen yang memiliki kunci sama.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu membuktikan dengan contoh kontra bahwa Heapsort tidak stabil serta cara menstabilkannya bila perlu.</p>
<h4>Poin bahasan</h4>
<ul><li>Definisi stable sort: bila `A[i].key == A[j].key` dan `i &lt; j`, urutan relatif tetap</li><li>Pertukaran jarak jauh (`A[0]` ↔ `A[end]`) melompati banyak elemen bernilai sama</li><li>Contoh kontra sederhana ber-3 elemen</li><li>Cara membuat stabil: menyertakan indeks asli `(key, original_index)` (menambah ruang O(n))</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Suatu pengurutan disebut stabil jika elemen dengan kunci identik tetap muncul sesuai urutan awal mereka. Heapsort memindahkan elemen secara non-lokal melintasi level pohon dan menukar `A[0]` ke `A[end]`, sehingga urutan asli rusak.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Menstabilkan Heapsort tanpa merusak O(n log n) membutuhkan penyertaan indeks awal pada kunci, yang menaikkan ruang tambahan dari O(1) menjadi O(n) — menghilangkan keunggulan utama in-place Heapsort.</p>
<h4>Contoh &amp; latihan</h4>
<p>Input berpasangan `(key, tag)`: `[(5, a), (5, b), (2, c)]`. `buildMaxHeap` sudah menempatkan `(5, a)` di indeks 0. Saat Fase 2 menukar `A[0]` (`(5, a)`) dengan `A[2]` (`(2, c)`), `(5, a)` pindah ke indeks terakhir (`2`), sementara `(5, b)` akhirnya mendarat di indeks `1`. Hasil: `[(2, c), (5, b), (5, a)]` — posisi `a` dan `b` terbalik! Latihan: Uji kestabilan Heapsort pada input `[(10, x), (10, y), (10, z), (5, w)]` dan catat urutan akhir tag `x, y, z`.</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada sifat stabilitas Heapsort; pengurutan stabil in-place atau Mergesort bukan fokus buku ini.</p>
<h4>Keterkaitan</h4>
<p>Berkaitan dengan tie-breaking stabil di Bab 16.A; rujukan: Robert Sedgewick &amp; Kevin Wayne, Algorithms, Ed. 4 (2011), §2.4–§2.5; Michael T. Goodrich, Roberto Tamassia, &amp; Michael H. Goldwasser, Data Structures and Algorithms in Java, Ed. 6 (2014), §9.4.</p>
<h4>Kesalahan umum</h4>
<p>Memakai Heapsort untuk mengurutkan tabel berdasarkan kolom kedua setelah sebelumnya diurutkan berdasarkan kolom pertama sambil mengharapkan urutan kolom pertama bertahan.</p>
</details>
<details>
<summary><h3>D. Heapsort vs Quicksort vs Mergesort dari Sisi Cache Miss CPU</h3></summary>
<p><strong>Catatan:</strong> Meskipun sama-sama O(n log n), Heapsort umumnya 2–3× lebih lambat daripada Quicksort di CPU modern karena lompatan indeks `2i + 1` menghasilkan banyak cache miss pada array besar.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menjelaskan perbedaan perilaku cache dan jumlah cabang antara Heapsort, Quicksort, dan Mergesort.</p>
<h4>Poin bahasan</h4>
<ul><li>Quicksort: pemindaian sekuensial berlawanan arah (ramah hardware prefetcher)</li><li>Mergesort: pemindaian sekuensial murni, namun butuh buffer O(n)</li><li>Heapsort: akses melompat eksponensial `i → 2i → 4i` di seluruh array</li><li>Pengaruh Floyd bottom-up Heapsort untuk memotong separuh perbandingan</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Quicksort memindai array secara linear bersebelahan sehingga hampir 100% aksesnya adalah sequential cache hit. Sebaliknya, setiap `sift_down` pada Heapsort melompat dari indeks kecil ke indeks `2i+1`, `4i+3`, hingga jutaan elemen jauhnya.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Ketika ukuran array melampaui kapasitas L3 cache (misalnya 32–128 MB), separuh bawah jalur `sift_down` memicu cache miss dan TLB miss berulang, membuat konstanta waktu Heapsort lebih tinggi dibanding Quicksort.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada pengurutan 10.000.000 `int64_t` (80 MB &gt; L3 cache): Quicksort rata-rata selesai dalam ~0,65 detik (~1,8×10⁸ perbandingan berurutan), sedangkan Heapsort standar butuh ~1,65 detik (~4,2×10⁸ perbandingan melompat). Dengan optimasi Floyd bottom-up, waktu Heapsort turun ke ~1,15 detik. Latihan: Mengapa perbedaan kecepatan antara Heapsort dan Quicksort menyusut drastis ketika perbandingan kunci mahal (misalnya membandingkan string panjang)?</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada trade-off arsitektural perangkat keras; detail Quicksort/Mergesort bukan cakupan utama buku ini.</p>
<h4>Keterkaitan</h4>
<p>Melengkapi analisis cache Heap (Subbab 2.D); rujukan: Mark Allen Weiss, Data Structures and Algorithm Analysis in C++, Ed. 4 (2014), §7.5–§7.7; Robert Sedgewick &amp; Kevin Wayne, Algorithms, Ed. 4 (2011), §2.4.</p>
<h4>Kesalahan umum</h4>
<p>Memilih Heapsort sebagai algoritma sort default untuk data besar yang muat di RAM tanpa mempertimbangkan perilaku cache Quicksort/Timsort.</p>
</details>
<details>
<summary><h3>E. Introsort: Peran Vital Heapsort sebagai Pengaman Quicksort di Pustaka Standar</h3></summary>
<p><strong>Catatan:</strong> Introsort (algoritma di balik `std::sort` C++) menjalankan Quicksort secara default, lalu langsung beralih ke Heapsort bila kedalaman rekursi melampaui `2 · ⌊log₂ n⌋`.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menjelaskan arsitektur hibrida Introsort yang menggabungkan kecepatan Quicksort dan jaminan O(n log n) Heapsort.</p>
<h4>Poin bahasan</h4>
<ul><li>Kelemahan Quicksort murni: kasus terburuk Θ(n²) dan stack overflow pada pivot buruk</li><li>Keunggulan Heapsort: jaminan keras Θ(n log n) dan ruang O(1)</li><li>Batas kedalaman Introsort: `depth_limit = 2 * floor(log2(n))`</li><li>Fallback ke `make_heap` + `sort_heap` pada partisi bermasalah saja</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Introsort (Introspective Sort, Musser 1997) memantau kedalaman rekursi Quicksort. Pada input normal (99,9% kasus), Quicksort selesai sebelum batas tercapai. Jika input adversarial (anti-quicksort killer sequence) memaksa partisi timpang berulang hingga kedalaman `0`, sub-array itu segera diurutkan dengan Heapsort.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Dengan batas kedalaman `2 · ⌊log₂ n⌋`, kompleksitas kasus terburuk Introsort terkunci di Θ(n log n) dengan ruang stack maksimum O(log n), sambil mempertahankan kecepatan rata-rata Quicksort.</p>
<h4>Contoh &amp; latihan</h4>
<p>Untuk `n = 1.048.576`, `depth_limit = 2 × 20 = 40`. Bila penyerang mengirim input killer sequence yang membuat Quicksort murni butuh `10⁶` rekursi (`~5×10¹¹` operasi, &gt; 100 detik), Introsort memotong di kedalaman 40 dan menyelesaikan sisa partisi via Heapsort dalam &lt; 0,2 detik total. Latihan: Mengapa Introsort tidak langsung menggunakan Heapsort sejak awal, dan mengapa tidak menggunakan Mergesort sebagai fallback?</p>
<h4>Batas Cakupan</h4>
<p>Menutup bahasan Heapsort dengan aplikasinya di pustaka standar.</p>
<h4>Keterkaitan</h4>
<p>Menunjukkan sinergi praktis Heapsort (Subbab 7.A–7.D) di `std::sort`; rujukan: Mark Allen Weiss, Data Structures and Algorithm Analysis in C++, Ed. 4 (2014), §7.5 &amp; §7.7; Thomas H. Cormen dkk., Introduction to Algorithms, Ed. 4 (2022), §6.4.</p>
<h4>Kesalahan umum</h4>
<p>Mengimplementasikan `std::sort` / Quicksort kustom pada sistem publik tanpa fallback Heapsort atau randomisasi pivot, sehingga rentan serangan DoS Θ(n²).</p>
</details>
</details>
<details>
<summary><h2>Bab 8: Varian Heap I — d-ary Heap (4-Heap, 8-Heap) dan Optimasi Cache Line</h2></summary>
<p><strong>Catatan:</strong> d-ary Heap menggeneralisasi Binary Heap agar setiap node memiliki hingga d anak, memangkas tinggi pohon menjadi log_d(n) dan menyelaraskan anak dengan cache line CPU.</p>
<details>
<summary><h3>A. Struktur d-ary Heap dan Rumus Indeks d·i + k</h3></summary>
<p><strong>Catatan:</strong> Dengan memperlebar jumlah anak dari 2 menjadi d, d-ary Heap menurunkan tinggi pohon dari log₂ n menjadi log_d n dalam satu array datar.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menurunkan rumus indeks induk dan ke-d anak pada 0-based d-ary Heap.</p>
<h4>Poin bahasan</h4>
<ul><li>Setiap node internal memiliki hingga `d` anak (mis. `d = 4` atau `d = 8`)</li><li>Rumus 0-based: `parent(i) = (i - 1) // d`, anak ke-k (`1 ≤ k ≤ d`): `d * i + k`</li><li>Tinggi pohon: `⌊log_d((d - 1)n)⌋ = Θ(log_d n)`</li><li>Batas node internal terakhir: `(n - 2) // d`</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Pada d-ary Heap 0-based, level ke-L menampung hingga `d^L` node. Anak-anak dari node `i` terletak bersebelahan secara kontigu pada indeks `d*i + 1` hingga `d*i + d`.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk `d = 4` dan `n = 1.048.576`: tinggi Binary Heap = `20`, sedangkan tinggi 4-Heap hanya `log₄(1.048.576) = 10` (separuh tinggi!). Untuk `d = 8`, tinggi turun lagi menjadi `⌈log₈(10⁶)⌉ = 7`.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada 4-ary Min-Heap 0-based `[2, 5, 8, 4, 7, 10, 12, 9, 15]` (n=9): anak dari akar `i=0` (`2`) adalah indeks `1, 2, 3, 4` (`5, 8, 4, 7`). Anak dari `i=1` (`5`) adalah indeks `5, 6, 7, 8` (`10, 12, 9, 15`). Induk dari `i=7` (`9`) adalah `(7 - 1) // 4 = 1` (`5`). Latihan: Pada 5-ary Heap 0-based berukuran n = 30, tentukan rentang indeks anak-anak dari `i = 3` dan indeks induk dari `i = 23`.</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada pemetaan indeks d-ary Heap; analisis trade-off operasi dibahas di Subbab 8.B.</p>
<h4>Keterkaitan</h4>
<p>Menggeneralisasi Binary Heap (Bab 2.A); rujukan: Mark Allen Weiss, Data Structures and Algorithm Analysis in C++, Ed. 4 (2014), §6.5; Thomas H. Cormen dkk., Introduction to Algorithms, Ed. 4 (2022), Soal §6-2.</p>
<h4>Kesalahan umum</h4>
<p>Memakai rumus `i // d` pada array 0-based (rumus itu hanya benar untuk 1-based; 0-based wajib `(i - 1) // d`).</p>
</details>
<details>
<summary><h3>B. Trade-Off Asimtotik: insert O(log_d n) vs extract O(d log_d n)</h3></summary>
<p><strong>Catatan:</strong> Melebarkan percabangan ke d mempercepat `sift-up` (`insert` &amp; `decrease-key`), tetapi memaksa `sift-down` (`extract`) memeriksa hingga d anak di setiap level.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menghitung jumlah perbandingan pada `insert` dan `extract` untuk nilai d yang berbeda.</p>
<h4>Poin bahasan</h4>
<ul><li>`insert` &amp; `decrease-key` (`sift-up`): hanya 1 perbandingan per level → `O(log_d n)`</li><li>`extract` (`sift-down`): mencari minimum dari `d` anak → `O(d · log_d n)`</li><li>Rasio perbandingan extract vs Binary Heap: `(d / log₂ d) · log₂ n`</li><li>Titik optimal teoretis: `d = 2` vs `d = 4` (sama-sama `2 log₂ n` perbandingan!)</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Saat `sift-up`, sebuah node hanya membandingkan dirinya dengan tepat 1 induk, sehingga tinggi lebih dangkal `log_d n` langsung mempercepat `insert` dan `decrease-key`. Saat `sift-down`, ia harus memindai semua `d` anak untuk mencari yang paling ekstrem.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Perhatikan keunikan `d = 4`: jumlah perbandingan terburuk `extract` pada 4-Heap ialah `4 · log₄ n = 4 · (log₂ n / 2) = 2 log₂ n` — sama persis dengan Binary Heap (`2 log₂ n`), sementara `insert` dan `decrease-key` jauh lebih cepat (`0,5 log₂ n`)!</p>
<h4>Contoh &amp; latihan</h4>
<p>Untuk `n = 1.048.576` (`log₂ n = 20`): Binary Heap butuh ~20 langkah `sift-up` dan ~40 perbandingan `sift-down`. 4-Heap butuh ~10 langkah `sift-up` dan `4 × 10 = 40` perbandingan `sift-down`. 8-Heap butuh ~7 langkah `sift-up` tetapi `8 × 7 = 56` perbandingan `sift-down`. Latihan: Bandingkan total perbandingan `insert` + `extract` untuk `d = 2, 4, 8, 16` pada `n = 65.536` (`log₂ n = 16`).</p>
<h4>Batas Cakupan</h4>
<p>Analisis perbandingan abstrak sebelum memperhitungkan cache line CPU (Subbab 8.C).</p>
<h4>Keterkaitan</h4>
<p>Menjelaskan secara matematis mengapa 4-Heap menjadi pilihan populer; rujukan: Mark Allen Weiss, Data Structures and Algorithm Analysis in C++, Ed. 4 (2014), §6.5; Thomas H. Cormen dkk., Introduction to Algorithms, Ed. 4 (2022), Soal §6-2.</p>
<h4>Kesalahan umum</h4>
<p>Memilih `d = 32` atau `d = 64` secara membabi buta demi tinggi pohon sangat dangkal, padahal `extract` menjadi sangat lambat akibat memindai 64 anak per level.</p>
</details>
<details>
<summary><h3>C. Penyelarasan d = 4 atau d = 8 dengan Cache Line CPU 64 Bita</h3></summary>
<p><strong>Catatan:</strong> Menaruh seluruh d anak dari satu node ke dalam satu cache line 64 bita yang sama membuat pemindaian d anak hampir gratis secara memori.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menghitung ukuran d optimal agar `d` anak bersebelahan muat dalam 1 cache line 64 bita.</p>
<h4>Poin bahasan</h4>
<ul><li>Ukuran cache line CPU standar: 64 bita</li><li>Untuk elemen 8 bita (`int64`/pasangan `(dist, id)` 8 B): 8 elemen muat di 1 cache line</li><li>Untuk elemen 16 bita: 4 anak muat tepat di 1 cache line (64 B)</li><li>Menggeser indeks awal array (mis. padding 1–7 slot) agar grup anak aligned ke batas 64 B</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Dalam Binary Heap, setiap langkah `sift-down` hanya memanfaatkan 16 bita dari 64 bita cache line yang diambil dari RAM (untuk elemen 8 B). Pada 4-ary atau 8-ary Heap, sekali mengambil cache line langsung memuat keempat atau kedelapan anak sekaligus.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Dengan perataan memori (cache-line alignment), 4-ary dan 8-ary Heap memangkas jumlah cache miss saat `extract_min` hingga ~30–50% dibanding Binary Heap meski jumlah perbandingan CPU sama atau sedikit lebih banyak.</p>
<h4>Contoh &amp; latihan</h4>
<p>Elemen antrean Dijkstra berupa struct `(uint32_t dist, uint32_t node)` = 8 bita. Satu cache line 64 bita memuat tepat 8 elemen. Menggunakan 8-ary Heap dengan offset padding membuat anak `8i+1..8i+8` berada di satu cache line tunggal, sehingga untuk n = 16 juta hanya butuh ~8 hop memori alih-alih 24 hop pada Binary Heap. Latihan: Jika tiap elemen Heap berukuran 16 bita, berapakah nilai `d` maksimum agar seluruh anak satu node muat dalam 1 cache line 64 bita?</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada penyelarasan memori CPU modern; tidak membahas optimasi SIMD AVX spesifik vendor.</p>
<h4>Keterkaitan</h4>
<p>Mengaitkan analisis cache Subbab 2.D dengan desain d-ary Heap; rujukan: Mark Allen Weiss, Data Structures and Algorithm Analysis in C++, Ed. 4 (2014), §6.5; Robert Sedgewick &amp; Kevin Wayne, Algorithms, Ed. 4 (2011), §2.4.</p>
<h4>Kesalahan umum</h4>
<p>Lupa bahwa node indeks `0` tidak memiliki saudara di grup anak pertama, sehingga tanpa padding kecil grup anak `d*i+1..d*i+d` melintasi batas dua cache line (cache-line split).</p>
</details>
<details>
<summary><h3>D. Kapan d-ary Heap Mengalahkan Binary Heap pada Dijkstra dan Graf Padat</h3></summary>
<p><strong>Catatan:</strong> Pada algoritma dengan jumlah `decrease-key` jauh lebih banyak daripada `extract-min` (seperti Dijkstra pada graf padat), d-ary Heap mengalahkan Binary Heap secara asimtotik.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu memilih nilai d optimal berdasar rasio jumlah `insert`/`decrease-key` (m) terhadap `extract-min` (n).</p>
<h4>Poin bahasan</h4>
<ul><li>Pada graf ber-n simpul dan m sisi: `n` kali `extract-min` + hingga `m` kali `decrease-key`</li><li>Total waktu d-ary Heap: `O((m + d·n) log_d n)`</li><li>Pilihan optimal teoretis: `d = max(2, ⌈m / n⌉)` → `O(m log_{m/n} n)`</li><li>Pada graf sangat padat (`m = Θ(n²)`), `d = n` membuat Dijkstra O(n²) tanpa Fibonacci Heap</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Ketika `decrease-key` terjadi jauh lebih sering daripada `extract-min` (misalnya `m ≫ n`), penghematan pada `sift-up` (`log_d n`) jauh lebih dominan daripada tambahan biaya pada `extract-min` (`d log_d n`).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Menyetel `d ≈ m / n` menyeimbangkan dua suku `m log_d n` dan `d·n log_d n` menjadi `O(m log_{m/n} n)`, mengungguli Binary Heap `O(m log n)` ketika `m = n^(1+ε)`.</p>
<h4>Contoh &amp; latihan</h4>
<p>Misalkan graf jalan raya memiliki `n = 100.000` simpul dan `m = 2.000.000` sisi (rasio `m/n = 20`), dengan ~1.500.000 operasi `sift-up` dan 100.000 `extract-min`. Binary Heap butuh ~1,5M×17 + 100k×34 ≈ 28,9M operasi; 4-Heap butuh ~1,5M×8,5 + 100k×34 ≈ 16,1M operasi (~44% lebih sedikit). Latihan: Jika suatu beban kerja melakukan 1.000.000 `extract_min` tetapi hanya 100.000 `decrease_key`, apakah d = 16 lebih cepat atau lebih lambat daripada d = 2?</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada analisis rasio operasi PQ; detail relaksasi Dijkstra dibahas di Bab 12.</p>
<h4>Keterkaitan</h4>
<p>Menjadi dasar pemilihan 4-ary Heap pada Bab 12.D; rujukan: Mark Allen Weiss, Data Structures and Algorithm Analysis in C++, Ed. 4 (2014), §6.5; Thomas H. Cormen dkk., Introduction to Algorithms, Ed. 4 (2022), Soal §6-2 &amp; §24.3.</p>
<h4>Kesalahan umum</h4>
<p>Menggunakan `d` besar pada beban kerja yang didominasi `extract_min` (bukan `decrease-key`), yang justru memperlambat sistem.</p>
</details>
<details>
<summary><h3>E. Penerapan 4-Heap dan 8-Heap di Mesin Basis Data dan Pustaka C++/Rust</h3></summary>
<p><strong>Catatan:</strong> Banyak mesin produksi (termasuk `BTree`/storage engine, compiler, dan router) memilih 4-ary atau 8-ary Heap sebagai pengganti drop-in Binary Heap demi latensi cache yang lebih rendah.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu mengevaluasi implementasi d-ary Heap kustom vs Binary Heap bawaan pustaka standar.</p>
<h4>Poin bahasan</h4>
<ul><li>Kesederhanaan konversi kode Binary Heap menjadi 4-Heap (ubah konstanta 2 → 4)</li><li>Pengurangan tinggi pohon 50% pada 4-Heap tanpa kompleksitas pointer</li><li>Kapan tetap pakai `std::priority_queue` / `BinaryHeap` bawaan</li><li>Benchmarking nyata sebelum mengganti Binary Heap</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Berbeda dari Fibonacci Heap yang membutuhkan puluhan pointer dan alokasi node, 4-Heap tetap berupa satu `std::vector` atau array datar yang hanya mengubah `2*i + 1` menjadi `4*i + 1..4` dengan `min` loop unrolled 4-arah.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Loop `sift_down` untuk `d = 4` dapat ditulis tanpa loop dalam (unrolled 4 perbandingan) sehingga ramah branch predictor dan compiler vectorization.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada antrean event simulator berisi 2.000.000 event (struct 16 B): mengganti Binary Heap dengan 4-Heap ber-hole-assignment menurunkan tinggi dari 21 menjadi 10,5 dan memangkas waktu simulasi rata-rata 25%–35% dengan kode tambahan kurang dari 25 baris. Latihan: Sebutkan dua syarat kapan mengganti `std::priority_queue` bawaan dengan 4-Heap kustom layak dilakukan.</p>
<h4>Batas Cakupan</h4>
<p>Penutup Bab 8 sebelum masuk ke Double-Ended PQ dan Dual-Heap di Bab 9.</p>
<h4>Keterkaitan</h4>
<p>Menghubungkan teori d-ary Heap (Subbab 8.A–8.D) ke praktik rekayasa (Bab 16); rujukan: Mark Allen Weiss, Data Structures and Algorithm Analysis in C++, Ed. 4 (2014), §6.5; Robert Sedgewick &amp; Kevin Wayne, Algorithms, Ed. 4 (2011), §2.4.</p>
<h4>Kesalahan umum</h4>
<p>Menulis d-ary Heap dengan `d` dinamis di runtime (`vector` anak) yang menghilangkan keuntungan compiler unrolling untuk `d = 4` atau `d = 8`.</p>
</details>
</details>
<details>
<summary><h2>Bab 9: Varian Heap II — Min-Max Heap, Double-Ended PQ, dan Median Heap</h2></summary>
<p><strong>Catatan:</strong> Ketika aplikasi butuh mengakses nilai minimum dan maksimum sekaligus, atau memantau median secara real-time, Binary Heap tunggal tidak cukup dan digantikan Min-Max Heap atau Dual-Heap.</p>
<details>
<summary><h3>A. Min-Max Heap: Level Genap Min, Level Ganjil Max dalam Satu Array</h3></summary>
<p><strong>Catatan:</strong> Min-Max Heap menyimpan kedua ekstremum sekaligus dalam satu Complete Binary Tree ber-array tunggal dengan membedakan aturan urutan di level genap dan level ganjil.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu memverifikasi invarian Min-Max Heap dan menemukan `find-min` serta `find-max` dalam O(1).</p>
<h4>Poin bahasan</h4>
<ul><li>Level genap (0, 2, 4, ...): `min-level` — setiap node ≤ semua keturunannya</li><li>Level ganjil (1, 3, 5, ...): `max-level` — setiap node ≥ semua keturunannya</li><li>`find-min()` selalu berada di `A[0]` (O(1))</li><li>`find-max()` adalah `max(A[1], A[2])` (atau `A[0]` bila `n == 1`) (O(1))</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Min-Max Heap (Atkinson dkk., 1986) adalah Complete Binary Tree tempat node pada kedalaman genap lebih kecil atau sama dengan seluruh keturunannya (anak, cucu, dst.), sedangkan node pada kedalaman ganjil lebih besar atau sama dengan seluruh keturunannya.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Deteksi level dapat dilakukan dengan bit-trick `floor(log₂(i + 1)) % 2 == 0` (atau melacak level saat turun). Baik `find-min` maupun `find-max` berbiaya tepat O(1).</p>
<h4>Contoh &amp; latihan</h4>
<p>Array `[4, 70, 50, 8, 12, 15, 20]` (n=7): level 0 = `4` (≤ semua); level 1 = `70, 50` (70 ≥ 8, 12; 50 ≥ 15, 20); level 2 = `8, 12, 15, 20` (semua ≥ 4). `find_min = A[0] = 4`, `find_max = max(A[1], A[2]) = max(70, 50) = 70`. Latihan: Periksa apakah array `[5, 60, 40, 10, 20, 45, 30]` adalah Min-Max Heap yang valid.</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada struktur dan query O(1) Min-Max Heap; mutasi insert/delete dibahas di Subbab 9.B.</p>
<h4>Keterkaitan</h4>
<p>Memperluas batasan Binary Heap tunggal (Subbab 1.E); rujukan: Mark Allen Weiss, Data Structures and Algorithm Analysis in C++, Ed. 4 (2014), §6.3 &amp; Soal Bab 6; Thomas H. Cormen dkk., Introduction to Algorithms, Ed. 4 (2022), §6.1.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap pada Min-Max Heap node di level genap hanya perlu ≤ anak langsungnya; padahal ia harus ≤ *seluruh* keturunan (termasuk cucu dan cicit).</p>
</details>
<details>
<summary><h3>B. Operasi Insert, Extract-Min, dan Extract-Max pada Min-Max Heap</h3></summary>
<p><strong>Catatan:</strong> Penyisipan dan penghapusan pada Min-Max Heap membandingkan node dengan kakek (grandparent) dua level di atas atau di bawahnya untuk menjaga paritas level min/max.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menelusuri `insert` dan `extract_min` pada Min-Max Heap dalam waktu O(log n).</p>
<h4>Poin bahasan</h4>
<ul><li>`insert`: bandingkan dengan induk dulu untuk menentukan jalur min-level atau max-level, lalu naik ke kakek-kakek (`grandparent`) sejenis</li><li>`extract_min`: taruh `A[n-1]` di `A[0]`, cari elemen terkecil di antara anak dan cucu (`2` generasi)</li><li>Jika terkecil adalah cucu dan ditukar ke `A[0]`, periksa apakah elemen baru di cucu &gt; induknya (swap jika perlu)</li><li>Semua operasi tetap O(log n) waktu dan O(1) ruang tambahan</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Saat `insert(x)` di posisi `i`: jika `i` di min-level dan `x &gt; A[parent]`, tukar keduanya lalu naik ke kakek-kakek pada max-level (`verify_max`). Jika `x ≤ A[parent]`, naik ke kakek-kakek pada min-level (`verify_min`).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Saat `push_down_min(i)`: temukan `m` = elemen terkecil di antara anak dan cucu `i`. Jika `m` adalah cucu dan `A[m] &lt; A[i]`, tukar `A[m]` dan `A[i]`; lalu jika `A[m] &gt; A[parent(m)]`, tukar keduanya sebelum melanjutkan `push_down_min(m)`.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada Min-Max Heap `[4, 70, 50, 8, 12, 15, 20]` (n=7), sisipkan `80` di `i=7` (level 3 = max-level, `parent = 3` (`8`) di min-level). `80 &gt; 8` (sah terhadap induk min-level), lalu naik ke kakek di max-level (`i=1`, `70`): `80 &gt; 70` → tukar → `80` naik ke `i=1`, `70` turun ke `i=7`. Hasil: `find_max()` kini mengembalikan `80`! Latihan: Pada `[4, 70, 50, 8, 12, 15, 20]`, lakukan `extract_min()` (taruh `20` di akar `0`) dan telusuri langkah `push_down_min(0)`.</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada Min-Max Heap; alternatif Double-Ended PQ berbasis dua heap sinkron disebut singkat sebagai pembanding.</p>
<h4>Keterkaitan</h4>
<p>Melengkapi Subbab 9.A; rujukan: Mark Allen Weiss, Data Structures and Algorithm Analysis in C++, Ed. 4 (2014), §6.3 &amp; Soal Bab 6; Michael T. Goodrich, Roberto Tamassia, &amp; Michael H. Goldwasser, Data Structures and Algorithms in Java, Ed. 6 (2014), §9.3.</p>
<h4>Kesalahan umum</h4>
<p>Mengabaikan pemeriksaan `A[m] &gt; A[parent(m)]` saat menukar cucu ke akar, yang merusak invarian max-level pada `parent(m)`.</p>
</details>
<details>
<summary><h3>C. Dual-Heap (Max-Heap Bawah + Min-Heap Atas) untuk Streaming Median</h3></summary>
<p><strong>Catatan:</strong> Memelihara separuh data terbawah di Max-Heap dan separuh teratas di Min-Heap memungkinkan pembacaan median aliran data secara real-time dalam O(1).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu merancang algoritma `add_num(x)` dan `find_median()` menggunakan Dual-Heap dalam O(log n) per angka.</p>
<h4>Poin bahasan</h4>
<ul><li>`low`: Max-Heap berisi ⌈n/2⌉ elemen terkecil</li><li>`high`: Min-Heap berisi ⌊n/2⌋ elemen terbesar</li><li>Invarian ukuran: `0 ≤ len(low) - len(high) ≤ 1`</li><li>Invarian nilai: `low.peek() ≤ high.peek()`; median = `low.peek()` (ganjil) atau rata-rata dua puncak (genap)</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Dual-Heap mempartisi data menjadi dua himpunan seimbang tanpa mengurutkan isi masing-masing himpunan. Puncak `low` adalah nilai terbesar di separuh kiri, dan puncak `high` adalah nilai terkecil di separuh kanan.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk menyisipkan `x`: masukkan ke `low` (atau `high` sesuai perbandingan puncak), lalu seimbangkan ulang dengan memindahkan puncak heap yang kelebihan ke heap pasangannya agar selisih ukuran tetap ≤ 1. Setiap `add_num` memakan O(log n) dan `find_median` memakan O(1).</p>
<h4>Contoh &amp; latihan</h4>
<p>Aliran masuk `[5, 15, 1, 3]`: (1) `5` → `low=[5], high=[]`, median `5`. (2) `15` → `low=[5], high=[15]`, median `(5+15)/2 = 10`. (3) `1` → masuk `low=[5, 1]`, `high=[15]`, median `5`. (4) `3` → masuk `low=[5, 3, 1]` (selisih 2!), pindah puncak `5` ke `high` → `low=[3, 1], high=[5, 15]`, median `(3+5)/2 = 4`. Latihan: Lanjutkan aliran di atas dengan menyisipkan `8` lalu `2`, dan catat isi `low`, `high`, serta nilai mediannya.</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada stream tanpa penghapusan (append-only); jendela geser (sliding window) dibahas di Subbab 9.D.</p>
<h4>Keterkaitan</h4>
<p>Penerapan kreatif dua Binary Heap standar (Bab 3–4); rujukan: Robert Sedgewick &amp; Kevin Wayne, Algorithms, Ed. 4 (2011), §2.4–§2.5; Mark Allen Weiss, Data Structures and Algorithm Analysis in C++, Ed. 4 (2014), §6.4.1.</p>
<h4>Kesalahan umum</h4>
<p>Menyisipkan angka baru langsung ke heap yang lebih sedikit tanpa memastikan `low.peek() ≤ high.peek()`, yang membalik batas dua partisi.</p>
</details>
<details>
<summary><h3>D. Lazy Deletion pada Dual-Heap untuk Sliding Window Median</h3></summary>
<p><strong>Catatan:</strong> Menghitung median pada jendela geser berukuran W membutuhkan penghapusan elemen yang keluar dari jendela menggunakan Lazy Deletion dan pencatatan saldo logis.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu melacak ukuran efektif (`valid_low`, `valid_high`) saat memakai Lazy Deletion pada Sliding Window Median.</p>
<h4>Poin bahasan</h4>
<ul><li>Pelacakan jumlah elemen *logis* (bukan panjang fisik array) di `low` dan `high`</li><li>Tabel hash `delayed[val]++` untuk menandai elemen kadaluarsa</li><li>Fungsi `prune(heap)` membuang puncak berstatus `delayed &gt; 0` setelah penyeimbangan</li><li>Kompleksitas O(N log W) untuk N elemen dengan jendela W</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Saat elemen `out` keluar dari jendela, kita tidak menghapusnya langsung dari tengah array heap. Kita cukup mengecek apakah `out ≤ low.peek()`: bila ya, `valid_low--`, bila tidak, `valid_high--`, dan menaikkan `delayed[out]++`.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Penyeimbangan ulang tetap berpatokan pada `valid_low` dan `valid_high`, dan `prune()` wajib dipanggil pada puncak yang menjadi kandidat `peek()` sebelum membaca median atau membandingkan batas.</p>
<h4>Contoh &amp; latihan</h4>
<p>Jendela W = 3 pada `[1, 3, -1, -3, 5]`: jendela `[1, 3, -1]` → `low=[1, -1]`, `high=[3]`, median `1`. Geser ke `[3, -1, -3]`: `1` keluar (`delayed[1]=1`, `valid_low` turun ke 1), `-3` masuk ke `low` (`valid_low=2`). `low.peek()` ternyata `1` (`delayed[1]&gt;0`) → `prune(low)` membuang `1` sehingga puncak `low` menjadi `-1`, `high=[3]`, median `-1`. Latihan: Mengapa setelah memindahkan puncak dari `low` ke `high` saat rebalancing Sliding Window Median, kita wajib memanggil `prune(low)` lagi?</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada Sliding Window Median dengan Dual-Heap; teknik serupa berlaku untuk kuartil/persentil.</p>
<h4>Keterkaitan</h4>
<p>Menggabungkan Lazy Deletion (Subbab 6.E) dan Dual-Heap (Subbab 9.C); rujukan: Mark Allen Weiss, Data Structures and Algorithm Analysis in C++, Ed. 4 (2014), §6.4; Robert Sedgewick &amp; Kevin Wayne, Algorithms, Ed. 4 (2011), §2.4.</p>
<h4>Kesalahan umum</h4>
<p>Memakai `len(low)` dan `len(high)` fisik sebagai syarat penyeimbangan alih-alih jumlah elemen valid logis, yang membuat median meleset saat elemen usang menumpuk di salah satu heap.</p>
</details>
<details>
<summary><h3>E. Perbandingan Dual-Heap vs Order-Statistic Tree (Buku 04) untuk Kueri Peringkat</h3></summary>
<p><strong>Catatan:</strong> Dual-Heap mengalahkan Order-Statistic Tree dalam kecepatan dan memori untuk median murni, namun kalah fleksibel jika persentil target berubah-ubah dinamis.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu memilih antara Dual-Heap dan Order-Statistic Tree (Buku 04) berdasar jenis kueri peringkat.</p>
<h4>Poin bahasan</h4>
<ul><li>Median/persentil tetap (mis. p50 atau p95): Dual-Heap O(1) peek, tanpa pointer</li><li>Banyak persentil sekaligus (`p50, p90, p99` atau `rank(x)` sembarang): Order-Statistic Tree O(log n)</li><li>Sliding window penghapusan langsung: OST hapus pasti O(log W) tanpa penumpukan tombstone</li><li>Keunggulan memori &amp; cache Dual-Heap (~3–5× lebih ringkas)</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Order-Statistic Tree (AVL/Red-Black dengan `size` di setiap node, Buku 04 Bab 9.A) menjawab kueri `select(k)` untuk `k` sembarang dalam O(log n). Dual-Heap hanya mengekspose titik potong tunggal antara dua heap dalam O(1).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk rasio tetap seperti p95 (`len(low) ≈ 19 · len(high)`), Dual-Heap tetap bekerja dalam O(log n) per insert dan O(1) per `peek_p95()`. Namun untuk 10 persentil berbeda sekaligus, 10 pasang Dual-Heap tidak praktis dibanding 1 Order-Statistic Tree.</p>
<h4>Contoh &amp; latihan</h4>
<p>Sistem telemetri hanya memantau p50 (median) dari 1.000.000 metrik/detik: Dual-Heap memakai ~8 MB array kontigu dan menjawab median dalam 1 pembacaan (O(1)), ~4× lebih cepat daripada Order-Statistic RB Tree (~48 MB). Latihan: Pilih struktur terbaik untuk: (a) menghitung median saja dari stream 10 juta sensor, dan (b) papan peringkat gim real-time yang mendukung `get_rank(player_id)` dan `get_player_at_rank(k)`.</p>
<h4>Batas Cakupan</h4>
<p>Menutup Bab 9 dengan batas jelas terhadap Buku 04.</p>
<h4>Keterkaitan</h4>
<p>Menjembatani Order-Statistic Tree (Buku 04, Bab 9.A) dengan Dual-Heap (Subbab 9.C); rujukan: Thomas H. Cormen dkk., Introduction to Algorithms, Ed. 4 (2022), §17.1; Mark Allen Weiss, Data Structures and Algorithm Analysis in C++, Ed. 4 (2014), §6.4.</p>
<h4>Kesalahan umum</h4>
<p>Membangun Order-Statistic Red-Black Tree kustom hanya untuk mencari median murni ketika Dual-Heap berbaris 30 kode dapat dibangun di atas Heap standar.</p>
</details>
</details>

<details>
<summary><h2>Bab 10: Varian Heap III — Mergeable Heaps (Leftist, Skew, Binomial, dan Fibonacci)</h2></summary>
<p><strong>Catatan:</strong> Ketika dua Priority Queue berukuran besar harus digabung (`merge`) secara rutin, Binary Heap memakan O(n) sedangkan Mergeable Heaps menyelesaikannya dalam O(log n) atau O(1).</p>
<details>
<summary><h3>A. Masalah Merge(H₁, H₂) pada Binary Heap vs Kebutuhan Sublinear</h3></summary>
<p><strong>Catatan:</strong> Menggabungkan dua Binary Heap berukuran n₁ dan n₂ memaksa penyalinan array dan `buildHeap` ulang dalam Θ(n₁ + n₂), terlalu lambat bila penggabungan sering terjadi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menghitung biaya penggabungan Binary Heap dan mengidentifikasi kapan Mergeable Heap dibutuhkan.</p>
<h4>Poin bahasan</h4>
<ul><li>Binary Heap `merge`: gabung dua array lalu `buildHeap` → Θ(n₁ + n₂)</li><li>Alternatif `n₂ × insert` ke `H₁` → O(n₂ log(n₁ + n₂))</li><li>Aplikasi butuh merge cepat: simulasi terdistribusi, antrean per-worker (work stealing), algoritma graf tertentu</li><li>Target Mergeable Heap: `merge` dalam O(log n) atau O(1) amortisasi</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Mergeable Heap mendukung `insert`, `find_min`, `extract_min`, dan `merge(H₁, H₂)` (sering disebut `meld`). Pada Binary Heap array, menyambungkan dua array merusak struktur complete tree sekaligus heap-order.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Jika terdapat K kali penggabungan dua antrean masing-masing berukuran N: Binary Heap menghabiskan Θ(K · N), sedangkan Leftist/Skew/Binomial Heap hanya menghabiskan O(K · log N).</p>
<h4>Contoh &amp; latihan</h4>
<p>Dua antrean tugas berjumlah masing-masing 500.000 item perlu digabung setiap detik saat node worker mati: Binary Heap butuh `buildHeap` 1.000.000 elemen (~15 ms), sedangkan Binomial Heap menggabungkan keduanya hanya dengan menyambung ≤ 20 akar pohon binomial (&lt; 1 µs). Latihan: Untuk `n₁ = 1.000.000` dan `n₂ = 50`, mana lebih cepat: menggabung lalu `buildHeap` Θ(n₁ + n₂) atau menyisipkan 50 elemen ke `H₁`?</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada motivasi teoretis dan praktis Mergeable Heaps; struktur spesifik dibahas pada Subbab 10.B–10.E.</p>
<h4>Keterkaitan</h4>
<p>Membuka topik Mergeable Heaps; rujukan: Mark Allen Weiss, Data Structures and Algorithm Analysis in C++, Ed. 4 (2014), §6.6; Thomas H. Cormen dkk., Introduction to Algorithms, Ed. 3 (2009), §19.</p>
<h4>Kesalahan umum</h4>
<p>Mencoba menggabungkan dua array Binary Heap hanya dengan menyambung ujung ke ujung tanpa memanggil `buildHeap`, yang langsung merusak Heap-Order Property.</p>
</details>
<details>
<summary><h3>B. Leftist Heap: Null-Path Length npl(x) dan Merge Rekursif O(log n)</h3></summary>
<p><strong>Catatan:</strong> Leftist Heap adalah pohon biner berpointer yang sengaja dibuat condong ke kiri sehingga jalur tulang punggung kanan (right spine) selalu pendek ≤ ⌊log₂(n + 1)⌋.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menghitung `npl(x)` dan menelusuri operasi `merge` pada Leftist Heap.</p>
<h4>Poin bahasan</h4>
<ul><li>Definisi `npl(x)` (Null-Path Length): jarak terpendek dari `x` ke node dengan &lt; 2 anak</li><li>Aturan Leftist: `npl(left(x)) ≥ npl(right(x))` di setiap node</li><li>Bukti batas right spine: pohon dengan right spine r memiliki ≥ `2^r - 1` node → `r ≤ log₂(n + 1)`</li><li>`merge`, `insert`, dan `extract_min` semuanya direduksi menjadi `merge` di right spine</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Pada Leftist Heap, `npl(null) = -1` dan `npl(x) = 1 + min(npl(x.left), npl(x.right))`. Karena `npl(left) ≥ npl(right)`, maka `npl(x) = 1 + npl(x.right)`. Jalur paling kanan pasti ialah jalur terpendek menuju node tak penuh.</p>
<h4>Rumus &amp; prosedur</h4>
<p>`merge(H₁, H₂)` memilih akar lebih kecil (mis. `H₁`), lalu secara rekursif menggabungkan `H₁.right` dengan `H₂`. Jika setelah penggabungan `npl(H₁.left) &lt; npl(H₁.right)`, tukar anak kiri dan kanan `H₁`, lalu perbarui `npl(H₁)`.</p>
<h4>Contoh &amp; latihan</h4>
<p>H₁: akar `3` (`left=10`, `right=8`, `npl=1`). H₂: akar `6` (`left=12`, `right=null`, `npl=0`). `merge(3, 6)` memilih `3`, menggabungkan `right(8)` dengan `6` → akar baru `6` (`left=12`, `right=8`). Di `3`: `npl(left=10)=0 &lt; npl(right=6)=1` → tukar anak! Hasil akar `3` punya `left=6` (`npl=1`) dan `right=10` (`npl=0`). Latihan: Jelaskan mengapa `insert(x)` dan `extract_min()` pada Leftist Heap dapat ditulis hanya dengan 1–2 baris memanggil `merge()`.</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada Leftist Heap berpointer; varian self-adjusting tanpa `npl` dibahas di Subbab 10.C.</p>
<h4>Keterkaitan</h4>
<p>Mengikuti definisi Weiss; rujukan: Mark Allen Weiss, Data Structures and Algorithm Analysis in C++, Ed. 4 (2014), §6.6.1–§6.6.2; Thomas H. Cormen dkk., Introduction to Algorithms, Ed. 3 (2009), §19.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap Leftist Heap harus berbentuk Complete Binary Tree; justru Leftist Heap sangat miring ke kiri agar jalur kanannya logaritmik.</p>
</details>
<details>
<summary><h3>C. Skew Heap: Self-Adjusting Merge Amortisasi O(log n) Tanpa Metadata</h3></summary>
<p><strong>Catatan:</strong> Skew Heap menyederhanakan Leftist Heap dengan membuang atribut `npl` dan selalu menukar anak kiri-kanan di sepanjang jalur penggabungan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menelusuri `merge` pada Skew Heap dan menjelaskan sifat amortisasinya.</p>
<h4>Poin bahasan</h4>
<ul><li>Menghilangkan field `npl` (hemat memori &amp; kode lebih ringkas)</li><li>Aturan tunggal: setelah menggabungkan jalur kanan, *selalu* tukar anak kiri dan kanan</li><li>Kasus terburuk tunggal bisa O(n), tetapi amortisasi O(log n) per operasi</li><li>Mirip filosofi Splay Tree (Buku 04 Bab 9) yang self-adjusting</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Skew Heap melakukan penggabungan identik dengan Leftist Heap (menelusuri right spine), kecuali ia tidak menyimpan maupun mengecek `npl`: setiap node pada jalur penggabungan yang dikunjungi langsung ditukar anak kiri dan kanannya tanpa syarat.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Dengan fungsi potensial Φ = jumlah *heavy node* (node yang `size(right) &gt; size(left)`), satu `merge` tunggal bisa menempuh O(n) langkah pada jalur berat, namun menukar semua anak pada jalur itu mengubah heavy node menjadi light node sehingga biaya amortisasi terbukti O(log n).</p>
<h4>Contoh &amp; latihan</h4>
<p>Sisip beruntun `1, 2, 3, 4` ke Skew Heap: (1) `[1]`; (2) merge `1` dan `2` → `1` punya `right=2` → swap → `1` punya `left=2`; (3) merge dengan `3` → `1` punya `right=3` → swap → `1` punya `left=3, right=2`; (4) merge dengan `4` → `2` mendapat `right=4` → swap menjadi `left=4`, lalu `1` swap `left=2(4), right=3`. Pohon tetap seimbang rata-rata tanpa field `npl`. Latihan: Mengapa Skew Heap tidak cocok untuk sistem real-time yang melarang satu operasi tunggal berdurasi O(n), meskipun amortisasinya O(log n)?</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada mekanisme Skew Heap; tidak membahas pembuktian potensial penuh secara panjang.</p>
<h4>Keterkaitan</h4>
<p>Pasangan self-adjusting dari Leftist Heap (Subbab 10.B) dan paralel dengan Splay Tree (Buku 04, Bab 9.D); rujukan: Mark Allen Weiss, Data Structures and Algorithm Analysis in C++, Ed. 4 (2014), §6.7; Robert Sedgewick &amp; Kevin Wayne, Algorithms, Ed. 4 (2011), §2.4.</p>
<h4>Kesalahan umum</h4>
<p>Mengira `swap` pada Skew Heap hanya dilakukan bila `right` lebih besar; pada Skew Heap, swap dilakukan tanpa syarat di sepanjang jalur kanan yang digabung.</p>
</details>
<details>
<summary><h3>D. Binomial Heap: Hutan Pohon Binomial dan Analogi Penjumlahan Biner</h3></summary>
<p><strong>Catatan:</strong> Binomial Heap adalah himpunan pohon binomial `B_k` (masing-masing berorde tepat `2^k`) yang menggabungkan dua heap persis seperti penjumlahan dua bilangan biner.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menghitung ukuran pohon `B_k` dan menelusuri `merge` dua Binomial Heap berdasar representasi biner ukuran N.</p>
<h4>Poin bahasan</h4>
<ul><li>Definisi rekursif Pohon Binomial `B_k`: `B_0` = 1 node; `B_k` = dua `B_{k-1}` dihubungkan di akar</li><li>Sifat `B_k`: tepat `2^k` node, tinggi `k`, dan `C(k, i)` node pada kedalaman `i`</li><li>Representasi unik n elemen lewat bit `1` pada representasi biner n (maks `⌊log₂ n⌋ + 1` pohon)</li><li>`merge` menggabungkan pohon berorde sama seperti carry pada penjumlahan biner → O(log n)</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Suatu Binomial Heap berukuran n memuat pohon `B_k` jika dan hanya jika bit ke-k pada representasi biner n bernilai 1. Dua pohon `B_k` dengan akar `r₁ ≤ r₂` digabung menjadi `B_{k+1}` dalam O(1) dengan menjadikan `r₂` anak paling kiri dari `r₁`.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Kompleksitas kasus terburuk `insert`, `merge`, `extract_min`, dan `decrease_key` adalah O(log n), sedangkan `insert` beruntun ke heap kosong memakan amortisasi O(1) (analog inkremen biner).</p>
<h4>Contoh &amp; latihan</h4>
<p>Menggabungkan Binomial Heap `H₁` berukuran `n₁ = 11` (`1011₂` → punya `B₃, B₁, B₀`) dan `H₂` berukuran `n₂ = 6` (`0110₂` → punya `B₂, B₁`): total = 17 (`10001₂`). `B₁ + B₁` memberi carry `B₂`; `B₂ + B₂` memberi carry `B₃`; `B₃ + B₃` memberi carry `B₄`, menyisakan tepat `B₄` (16 node) dan `B₀` (1 node). Latihan: Jika Binomial Heap berukuran `n = 23`, pohon binomial `B_k` mana saja yang ada di dalamnya, dan berapa jumlah total akarnya?</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada struktur pohon binomial dan mekanisme merge biner.</p>
<h4>Keterkaitan</h4>
<p>Menjadi pendahulu konseptual Fibonacci Heap (Subbab 10.E); rujukan: Mark Allen Weiss, Data Structures and Algorithm Analysis in C++, Ed. 4 (2014), §6.8 &amp; §11.4; Thomas H. Cormen dkk., Introduction to Algorithms, Ed. 3 (2009), §19.</p>
<h4>Kesalahan umum</h4>
<p>Mencoba menyimpan Binomial Heap dalam satu array datar seperti Binary Heap; Binomial Heap butuh daftar akar (atau representasi Left-Child Right-Sibling).</p>
</details>
<details>
<summary><h3>E. Fibonacci Heap Sekilas: Decrease-Key O(1) Amortisasi dan Peran Teoretis</h3></summary>
<p><strong>Catatan:</strong> Fibonacci Heap menunda konsolidasi pohon hingga `extract_min` dan memotong node yang kuncinya diturunkan (cascading cut), memberi `insert`, `merge`, dan `decrease-key` O(1) amortisasi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menjelaskan intuisi mengapa `decrease-key` pada Fibonacci Heap berbiaya O(1) amortisasi dan peran teoretisnya.</p>
<h4>Poin bahasan</h4>
<ul><li>Lazy insertion &amp; merge: cukup tambahkan akar baru ke doubly-linked list akar dalam O(1)</li><li>Konsolidasi derajat akar hanya dijalankan saat `extract_min` (O(log n) amortisasi)</li><li>`decrease_key`: bila melanggar induk, potong subpohon dan pindahkan ke daftar akar (cascading cut dengan bit `mark`)</li><li>Menurunkan kompleksitas teoretis Dijkstra menjadi `O(m + n log n)`</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Fibonacci Heap melonggarkan aturan Binomial Heap: akar dengan derajat sama dibiarkan menumpuk sampai `extract_min` membersihkannya. Pada `decrease_key`, node yang melanggar urutan induk langsung dipotong menjadi akar baru; induk yang kehilangan anak kedua kalinya ikut dipotong (`cascading cut`).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Kompleksitas amortisasi: `insert` O(1), `find_min` O(1), `merge` O(1), `decrease_key` O(1), `extract_min` O(log n).</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada graf sangat padat `n = 10.000`, `m = 20.000.000`: secara teoretis Binary Heap Dijkstra butuh `O((m + n) log n) ≈ 20M × 13,3 ≈ 266M` operasi, sedangkan Fibonacci Heap butuh `O(m + n log n) ≈ 20M + 133k` operasi teoretis. Latihan: Mengapa `extract_min` pada Fibonacci Heap memiliki batas waktu amortisasi O(log n) alih-alih O(1)?</p>
<h4>Batas Cakupan</h4>
<p>Pengenalan sekilas sesuai kebutuhan pemahaman batas teoretis; detail bukti rasio emas φ^(k) di luar cakupan.</p>
<h4>Keterkaitan</h4>
<p>Menjelaskan konteks teoretis untuk Bab 12.C–12.D; rujukan: Thomas H. Cormen dkk., Introduction to Algorithms, Ed. 3 (2009), §19; Mark Allen Weiss, Data Structures and Algorithm Analysis in C++, Ed. 4 (2014), §6.8 &amp; §11.4.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap `O(1)` amortisasi pada Fibonacci Heap otomatis membuatnya lebih cepat daripada Binary/4-ary Heap pada implementasi nyata.</p>
</details>
<details>
<summary><h3>F. Mengapa Binary dan 4-ary Heap Tetap Menang di Praktik atas Fibonacci Heap</h3></summary>
<p><strong>Catatan:</strong> Konstanta tersembunyi akibat 4 pointer per node, alokasi heap acak, dan cache miss membuat Fibonacci Heap hampir selalu lebih lambat daripada Binary/4-ary Heap di CPU modern.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menjelaskan faktor perangkat keras dan konstanta tersembunyi yang membuat Binary/4-ary Heap unggul di dunia nyata.</p>
<h4>Poin bahasan</h4>
<ul><li>Jejak memori node Fibonacci Heap: 4 pointer (`parent, child, left, right`) + `degree` + `mark` (~40–48 B/node)</li><li>Cache miss akibat pointer chasing acak saat konsolidasi dan `extract_min`</li><li>Graf dunia nyata (jalan raya, internet, sosial) umumnya sparse (`m ≈ 2n..10n`) sehingga `O(m)` vs `O(m log n)` kecil</li><li>4-ary Heap dan Lazy-Deletion Binary Heap jauh lebih sederhana dan 3–10× lebih cepat di benchmark</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Analisis Big-O mengasumsikan setiap akses memori berbiaya sama (model RAM seragam). Pada arsitektur CPU nyata, akses array sekuensial di L1 cache (~1 ns) 80–100× lebih cepat daripada pointer miss ke RAM (~80 ns).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Bahkan pada graf berjuta sisi, `log₄(10⁶) = 10` dengan array kontigu jauh lebih cepat daripada menelusuri doubly-linked list berpointer Fibonacci Heap.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada graf jalan raya Amerika Serikat (~24 juta simpul, ~58 juta sisi): Dijkstra memakai 4-ary Heap kontigu selesai jauh lebih cepat dengan konsumsi RAM ~400 MB, sedangkan Fibonacci Heap menghabiskan &gt; 2 GB hanya untuk pointer node dan lambat akibat cache miss saat `extract_min`. Latihan: Sebutkan dua alasan praktis mengapa pustaka standar C++, Rust, Python, dan Java tidak menyediakan `FibonacciHeap` sebagai Priority Queue default.</p>
<h4>Batas Cakupan</h4>
<p>Menutup Bab 10 dengan kesimpulan rekayasa praktis untuk Heap.</p>
<h4>Keterkaitan</h4>
<p>Menghubungkan analisis cache (Subbab 2.D &amp; 8.C) dengan pemilihan struktur di Bab 12 dan 18; rujukan: Robert Sedgewick &amp; Kevin Wayne, Algorithms, Ed. 4 (2011), §2.4 &amp; §4.4; Mark Allen Weiss, Data Structures and Algorithm Analysis in C++, Ed. 4 (2014), §6.5, §6.8, &amp; §11.4.</p>
<h4>Kesalahan umum</h4>
<p>Memilih Fibonacci Heap untuk proyek produksi hanya karena kompleksitas teoretis `decrease-key` O(1) tanpa mengukur benchmark cache nyata.</p>
</details>
</details>
<details>
<summary><h2>Bab 11: Aplikasi I — Algoritma Top-K, Streaming Selection, dan K-Way Merge</h2></summary>
<p><strong>Catatan:</strong> Mengambil K item teratas dari aliran data raksasa atau menggabungkan K sumber terurut adalah aplikasi Priority Queue yang paling sering ditemui di pengolahan data.</p>
<details>
<summary><h3>A. Masalah Selection dan Top-K Terbesar dengan Min-Heap Ukuran K</h3></summary>
<p><strong>Catatan:</strong> Untuk mencari K elemen terbesar dari N data, gunakan Min-Heap berkapasitas tepat K (bukan Max-Heap berukuran N) agar ruang terjaga O(K) dan waktu O(N log K).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu memilih arah Heap yang tepat (Min-Heap untuk Top-K terbesar, Max-Heap untuk Top-K terkecil) dan menelusuri algoritmanya.</p>
<h4>Poin bahasan</h4>
<ul><li>Gunakan Min-Heap ukuran K untuk mencari K *terbesar* (puncak heap = ambang masuk)</li><li>Gunakan Max-Heap ukuran K untuk mencari K *terkecil*</li><li>Bila `x &gt; heap[0]` (untuk Top-K terbesar), panggil `heapreplace(heap, x)`</li><li>Kompleksitas: waktu O(N log K), ruang O(K) — tidak tergantung N!</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Puncak Min-Heap berukuran K selalu menyimpan elemen *terkecil* di antara K kandidat terbaik sejauh ini (penjaga gerbang). Elemen baru `x` berhak masuk menggantikan kandidat terlemah tersebut hanya jika `x &gt; heap[0]`.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Jika `K ≪ N` (mis. K = 100 dari N = 100.000.000), waktu O(N log K) hanya sekitar ~7N langkah dengan memori konstan 800 bita, dan bahkan banyak elemen ditolak langsung lewat `if x &gt; heap[0]` dalam O(1) tanpa menyentuh heap.</p>
<h4>Contoh &amp; latihan</h4>
<p>Cari Top-3 terbesar dari aliran `[12, 4, 19, 7, 25, 15, 30]`. Isi Min-Heap awal dari 3 item pertama: `[4, 12, 19]`. `7 &gt; 4` → `heapreplace` → `[7, 12, 19]`. `25 &gt; 7` → `[12, 19, 25]`. `15 &gt; 12` → `[15, 19, 25]`. `30 &gt; 15` → `[19, 25, 30]`. Hasil akhir Top-3: `{19, 25, 30}`. Latihan: Terapkan algoritma untuk mencari Top-3 *terkecil* dari aliran `[18, 5, 22, 9, 3, 14]` memakai Max-Heap ukuran 3.</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada Top-K dasar; perbandingan dengan Quickselect dan Max-Heap ukuran N dibahas di Subbab 11.B &amp; 11.E.</p>
<h4>Keterkaitan</h4>
<p>Menerapkan `heapreplace` (Subbab 4.E); rujukan: Mark Allen Weiss, Data Structures and Algorithm Analysis in C++, Ed. 4 (2014), §6.4.1; Robert Sedgewick &amp; Kevin Wayne, Algorithms, Ed. 4 (2011), §2.4–§2.5.</p>
<h4>Kesalahan umum</h4>
<p>Memakai Max-Heap untuk mencari Top-K terbesar, yang membuat elemen terbesar berada di puncak dan tidak bisa menyaring ambang bawah kandidat K tanpa membuang elemen terbaik.</p>
</details>
<details>
<summary><h3>B. Mengapa Min-Heap Ukuran K Mengalahkan Max-Heap Ukuran N pada Streaming</h3></summary>
<p><strong>Catatan:</strong> Memasukkan seluruh N item ke Max-Heap berukuran N butuh memori O(N) dan gagal total pada aliran tak terbatas (infinite stream), sedangkan Min-Heap ukuran K bekerja dalam O(K) memori.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menguji dua pendekatan Top-K berdasar konsumsi memori, waktu, dan kompatibilitas streaming.</p>
<h4>Poin bahasan</h4>
<ul><li>Pendekatan Max-Heap N: `buildHeap` Θ(N) + K×`extract` O(K log N) → butuh seluruh data di RAM</li><li>Pendekatan Min-Heap K: cukup O(K) RAM, bekerja one-pass pada stream tak terbatas</li><li>Kapan Max-Heap N menang: bila N sudah di RAM dan K sangat kecil (mis. K=5, N=10⁶, 1 pass `buildHeap`)</li><li>Bila K besar mendekati N/2, pendekatan heap kalah dari sorting/Quickselect</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Jika seluruh N elemen tidak muat di RAM atau datang sebagai stream jaringan terus-menerus, menyimpan N elemen ke dalam satu heap mustahil dilakukan. Min-Heap ukuran K hanya menyimpan K pemenang sementara.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pada data acak i.i.d. berukuran N: probabilitas elemen ke-i lebih besar dari `heap[0]` adalah K/i, sehingga jumlah pemanggilan `sift_down` hanyalah `Σ_{i=K+1}^{N} K/i ≈ K · ln(N/K)` — waktu ekspektasi total menjadi `O(N + K log K log(N/K))`!</p>
<h4>Contoh &amp; latihan</h4>
<p>Untuk N = 100.000.000 log (8 GB) dan K = 100: Max-Heap N butuh 8 GB RAM (gagal di mesin 4 GB). Min-Heap ukuran 100 hanya butuh 800 bita di L1 cache dan rata-rata hanya melakukan `100 × ln(10⁶) ≈ 1.380` kali `sift_down` sepanjang 100 juta baris! Latihan: Hitung perkiraan jumlah pemanggilan `sift_down` pada streaming Top-50 dari 10.000.000 angka acak memakai aproksimasi `K · ln(N/K)`.</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada pemilihan strategi Top-K antara batch dan streaming.</p>
<h4>Keterkaitan</h4>
<p>Menghubungkan `buildHeap` (Bab 5) dengan streaming (Subbab 11.A); rujukan: Mark Allen Weiss, Data Structures and Algorithm Analysis in C++, Ed. 4 (2014), §6.4.1; Thomas H. Cormen dkk., Introduction to Algorithms, Ed. 4 (2022), §6.3 &amp; §6.5.</p>
<h4>Kesalahan umum</h4>
<p>Menyimpan seluruh stream ke daftar di memori lalu mengurutkannya (`sort(data)[-K:]`) ketika hanya butuh 10 elemen teratas.</p>
</details>
<details>
<summary><h3>C. K-Way Merge untuk External Sorting dan Penggabungan Log Terurut</h3></summary>
<p><strong>Catatan:</strong> Menggabungkan K aliran atau berkas yang masing-masing sudah terurut butuh Min-Heap berukuran K untuk memilih elemen terkecil berikutnya dalam O(log K).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu merancang algoritma K-Way Merge dan menghitung kompleksitasnya untuk N total elemen dari K sumber.</p>
<h4>Poin bahasan</h4>
<ul><li>Setiap elemen di Min-Heap berpasangan `(nilai, id_sumber, iter_pos)`</li><li>Inisialisasi: ambil elemen pertama dari masing-masing K sumber → `buildHeap` O(K)</li><li>Loop: `extract_min` ke output, lalu ambil elemen berikutnya dari `id_sumber` yang sama dan `insert`</li><li>Total waktu O(N log K) dan ruang RAM O(K) (di luar buffer I/O)</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Jika kita menggabungkan K daftar terurut secara naif dengan memindai K kepala daftar setiap langkah, total waktunya adalah O(N·K). Memakai Min-Heap ukuran K menjaga seluruh kepala daftar terurut sehingga pemilihan pemenang turun menjadi O(log K).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk external merge sort berkas 100 GB yang dipecah menjadi K = 100 run terurut berukuran 1 GB: K-Way Merge cukup menampung 1 elemen (+ buffer baca kecil) per berkas dan menulis keluaran terurut penuh dalam satu lintasan O(N log₁₀₀).</p>
<h4>Contoh &amp; latihan</h4>
<p>Gabungkan 3 daftar terurut: L₀=`[1, 8, 12]`, L₁=`[2, 5, 15]`, L₂=`[3, 9]`. Heap awal: `[(1,L0), (2,L1), (3,L2)]`. Pop `(1,L0)` → output `1`, dorong `(8,L0)`. Heap: `[(2,L1), (3,L2), (8,L0)]`. Pop `(2,L1)` → output `2`, dorong `(5,L1)`. Demikian seterusnya memberi `[1, 2, 3, 5, 8, 9, 12, 15]`. Latihan: Berapa perbandingan yang dihemat K-Way Merge dibanding penggabungan linear naif jika K = 1.024 berkas dan total N = 10.000.000 rekaman?</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada algoritma K-Way Merge berbasis Heap; detail manajemen buffer disk SSD di luar cakupan.</p>
<h4>Keterkaitan</h4>
<p>Merupakan `Multiway` merge di Robert Sedgewick &amp; Kevin Wayne, Algorithms, Ed. 4 (2011), §2.4; serta dasar compaction SSTable (Bab 15.B).</p>
<h4>Kesalahan umum</h4>
<p>Menggabungkan K berkas terurut secara berpasangan (2-way merge berulang log₂ K kali), yang memaksa seluruh 100 GB data dibaca dan ditulis ke disk log₂ K = 7 kali lipat lebih banyak.</p>
</details>
<details>
<summary><h3>D. Streaming Persentil Umum dan Sliding Window Extremum</h3></summary>
<p><strong>Catatan:</strong> Selain median (p50), Priority Queue mendukung pemantauan sliding window minimum/maksimum dan estimasi persentil teratur.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu membedakan kapan sliding window extremum cukup memakai Monotonic Deque O(N) vs Heap O(N log W).</p>
<h4>Poin bahasan</h4>
<ul><li>Sliding Window Min/Max ukuran tetap W: Monotonic Deque O(N) vs Heap Lazy Deletion O(N log W)</li><li>Kapan Heap tetap diperlukan: jendela berdasar selisih waktu tak seragam atau butuh Top-K di jendela</li><li>Dual-Heap untuk persentil tetap p90 / p95 (rasio ukuran 9:1 atau 19:1)</li><li>Kompromi memori persis vs sketsa aproksimasi (t-digest / DDSketch) pada skala miliaran</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Jika jendela geser hanya butuh 1 nilai minimum pada panjang tetap W, Monotonic Deque (Buku 02) bekerja dalam O(N) amortisasi. Namun jika jendela butuh Top-K, median (Dual-Heap), atau penghapusan berdasar kondisi acak, Heap dengan Lazy Deletion tetap menjadi solusi persis.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pada Dual-Heap untuk persentil ke-p (`0 &lt; p &lt; 1`): jaga ukuran `valid_low = ⌈p · n⌉` dan `valid_high = n - valid_low`, sehingga puncak `low` selalu mengembalikan persentil ke-p eksak dalam O(1).</p>
<h4>Contoh &amp; latihan</h4>
<p>Memantau persentil latensi p95 eksak pada jendela 1.000 permintaan terakhir: `valid_low` dijaga pada 950 elemen terkecil dan `valid_high` pada 50 elemen terbesar. Setiap permintaan baru cukup O(log 1000) ≈ 10 langkah untuk memperbarui `p95 = low.peek()`. Latihan: Mengapa untuk sekadar mencari nilai maksimum dari 100 angka terakhir (`Sliding Window Maximum`), Monotonic Deque lebih cepat secara asimtotik daripada Max-Heap?</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada batas pemakaian Heap di masalah window dan persentil.</p>
<h4>Keterkaitan</h4>
<p>Menghubungkan Monotonic Deque (Buku 02) dengan Dual-Heap (Bab 9.C–9.D); rujukan: Mark Allen Weiss, Data Structures and Algorithm Analysis in C++, Ed. 4 (2014), §6.4; Robert Sedgewick &amp; Kevin Wayne, Algorithms, Ed. 4 (2011), §2.5.</p>
<h4>Kesalahan umum</h4>
<p>Memakai Heap untuk Sliding Window Maximum sederhana tanpa menyadari Monotonic Deque menyelesaikannya dalam O(1) amortisasi per elemen.</p>
</details>
<details>
<summary><h3>E. Perbandingan Quickselect O(n) vs Heap O(n log k) untuk Selection</h3></summary>
<p><strong>Catatan:</strong> Jika seluruh N data sudah tersedia di RAM dan urutan Top-K tidak harus terurut, Quickselect menemukan elemen ke-K dalam O(n) rata-rata, mengalahkan Heap saat K besar.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu memilih antara Quickselect, Min-Heap ukuran K, dan `buildHeap` + K×`extract`.</p>
<h4>Poin bahasan</h4>
<ul><li>Quickselect (Hoare/Introselect): O(N) rata-rata (O(N) worst-case dengan Median-of-Medians), butuh seluruh N di RAM</li><li>Min-Heap ukuran K: O(N log K), ruang hanya O(K), mendukung streaming</li><li>Jika K &gt; N / log₂ N (mis. K = 10% dari N): Quickselect jauh lebih cepat daripada Heap</li><li>Jika K sangat kecil (mis. K = 10 dari N = 10⁷): Min-Heap K sangat ringan &amp; satu lintasan</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Quickselect mempartisi array di tempat seperti Quicksort tetapi hanya masuk ke satu sisi partisi yang mengandung indeks ke-K. Setelah elemen ke-K ditemukan, seluruh K elemen di sisi kanan sudah ialah Top-K (meski belum terurut satu sama lain).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Perbandingan praktis: untuk `N = 10⁶` dan `K = 100.000`, `N log₂ K ≈ 1,66 × 10⁷` operasi Heap dengan banyak `sift_down`, sedangkan Quickselect hanya melakukan `~2N = 2 × 10⁶` perbandingan sekuensial ramah cache.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada `N = 10.000.000` di RAM: jika diminta mencari median tunggal (`K = 5.000.000`), `std::nth_element` (Introselect) selesai dalam ~0,08 detik, sedangkan Heap berukuran `5.000.000` butuh ~1,2 detik dan memori ekstra. Sebaliknya, jika `K = 10` pada stream jaringan, Min-Heap ukuran 10 selesai tanpa menyimpan 10 juta item. Latihan: Pilih metode tercepat untuk: (a) mengambil 500.000 skor teratas dari array 1.000.000 skor di RAM, dan (b) mengambil 20 pesan terbaru dengan skor tertinggi dari stream Kafka.</p>
<h4>Batas Cakupan</h4>
<p>Menutup Bab 11 tentang selection dan penggabungan.</p>
<h4>Keterkaitan</h4>
<p>Menghubungkan selection (Subbab 11.A–11.B) dengan algoritma partisi; rujukan: Thomas H. Cormen dkk., Introduction to Algorithms, Ed. 4 (2022), §6.5 &amp; §9.2; Mark Allen Weiss, Data Structures and Algorithm Analysis in C++, Ed. 4 (2014), §6.4.1 &amp; §7.7.6.</p>
<h4>Kesalahan umum</h4>
<p>Memakai Heap berukuran N/2 untuk mencari median statis dari array yang sudah lengkap di RAM alih-alih `nth_element` (Quickselect/Introselect) yang berjalan linear O(N).</p>
</details>
</details>
<details>
<summary><h2>Bab 12: Aplikasi II — Algoritma Dijkstra dengan Priority Queue</h2></summary>
<p><strong>Catatan:</strong> Algoritma jalur terpendek Dijkstra bergantung langsung pada Min-Priority Queue untuk selalu mengekstrak simpul berjarak tentatif terkecil berikutnya secara greedy.</p>
<details>
<summary><h3>A. Peran Min-Heap pada Relaksasi Jarak Dijkstra (Fokus Antrean Prioritas)</h3></summary>
<p><strong>Catatan:</strong> Setiap langkah Dijkstra meminta Priority Queue mengembalikan simpul belum final dengan jarak terpendek, lalu memperbarui estimasi jarak tetangga lewat `decrease-key` atau penyisipan baru.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menjelaskan peran tepat operasi `extract_min` dan `decrease_key`/`insert` di dalam kerangka Dijkstra.</p>
<h4>Poin bahasan</h4>
<ul><li>Antrean menyimpan pasangan `(jarak_tentatif, id_simpul)` berurut `jarak_tentatif` terkecil</li><li>Setiap iterasi utama memanggil `extract_min()` untuk mengunci jarak final satu simpul</li><li>Saat sisi `(u, v)` merelaksasi `dist[v] &gt; dist[u] + w`, prioritas `v` di heap diperbarui</li><li>Batas cakupan: teori pembuktian graf penuh &amp; graf berbobot negatif dibahas di Buku 11</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Tanpa Priority Queue, mencari simpul dengan jarak minimum di setiap langkah memakan O(V) per iterasi sehingga total menjadi O(V²). Dengan Min-Heap, pencarian simpul minimum turun menjadi O(log V) per iterasi.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pada graf dengan V simpul dan E sisi berjarak non-negatif, Dijkstra melakukan maksimal `V` kali `extract_min` dan maksimal `E` kali pembaruan prioritas, memberi kompleksitas total `O((V + E) log V)`.</p>
<h4>Contoh &amp; latihan</h4>
<p>Jika jaringan kota memiliki V = 100.000 persimpangan dan E = 250.000 ruas jalan: tanpa Heap (scan linear O(V²)), dibutuhkan ~10¹⁰ operasi (~10 detik). Dengan Binary Min-Heap, jumlah langkah turun menjadi `(100k + 250k) × 17 ≈ 6 × 10⁶` operasi (~5 milidetik). Latihan: Mengapa Priority Queue pada Dijkstra harus bertipe Min-Heap (bukan Max-Heap) dan mengapa relaksasi tidak pernah menurunkan prioritas simpul yang sudah diekstrak pada bobot ≥ 0?</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada antrean prioritas Dijkstra; teori graf lengkap, BFS/DFS, dan Bellman-Ford dibahas di Buku 11.</p>
<h4>Keterkaitan</h4>
<p>Menerapkan Min-Heap (Bab 4 &amp; 6) pada kasus klasik paling terkenal; rujukan: Thomas H. Cormen dkk., Introduction to Algorithms, Ed. 4 (2022), §22.3; Robert Sedgewick &amp; Kevin Wayne, Algorithms, Ed. 4 (2011), §4.4.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap Priority Queue pada Dijkstra adalah komponen graf yang hanya dipakai sekali, padahal performa antreanlah penentu kecepatan Dijkstra pada peta skala besar.</p>
</details>
<details>
<summary><h3>B. Lazy Deletion (Duplicate Entries) vs Decrease-Key via Indexed PQ</h3></summary>
<p><strong>Catatan:</strong> Dijkstra di produksi sering memilih Binary Heap dengan penyisipan entri duplikat (Lazy Deletion) alih-alih Indexed PQ karena lebih kecil di cache dan tidak butuh array invers `qp[]`.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menguji ukuran heap, jumlah operasi, dan kompleksitas kode antara pendekatan Lazy Deletion dan Indexed PQ pada Dijkstra.</p>
<h4>Poin bahasan</h4>
<ul><li>Pendekatan Indexed PQ: ukuran heap ≤ V, update in-place via `decrease_key(v, new_dist)`</li><li>Pendekatan Lazy Deletion: sisipkan `(new_dist, v)` baru tanpa menghapus yang lama; ukuran heap ≤ E</li><li>Filter saat `extract_min`: `if d &gt; dist[v]: continue` (buang entri usang dalam O(1))</li><li>Kompleksitas sama `O((V + E) log V)` karena `log E ≤ 2 log V` pada graf sederhana</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Pada Indexed PQ, setiap simpul muncul maksimal satu kali di heap (`size ≤ V`), tetapi butuh array `qp[V]` dan pembaruan `qp` di tiap pertukaran. Pada Lazy Deletion, heap standar menyimpan hingga E pasangan `(d, v)`; entri lama yang jaraknya sudah kalah dari `dist[v]` langsung diabaikan saat keluar di puncak.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Karena untuk graf sederhana `E ≤ V²`, maka `log₂ E ≤ 2 log₂ V`, sehingga batas asimtotik keduanya identik `O((V + E) log V)` — namun Lazy Deletion hanya memakai array 8-bita per item tanpa pointer/indeks balik.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada graf jalan raya sparse (V = 1.000.000, E = 2.500.000): rata-rata hanya ~15% sisi yang berhasil merelaksasi lebih dari sekali, sehingga ukuran puncak Lazy Heap hanya ~1,2×V, bukan E penuh, dan loop `sift_up` tanpa pembaruan `qp[]` berjalan 20–30% lebih cepat. Latihan: Tulis kondisi 1-baris tepat setelah `d, u = heappop(pq)` pada Dijkstra versi Lazy Deletion untuk membuang entri usang, dan jelaskan mengapa kondisi `d != dist[u]` (atau `d &gt; dist[u]`) bekerja.</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada implementasi Priority Queue Dijkstra.</p>
<h4>Keterkaitan</h4>
<p>Membandingkan langsung Indexed PQ (Bab 6.A–6.B) dengan Lazy Deletion (Bab 6.E); rujukan: Robert Sedgewick &amp; Kevin Wayne, Algorithms, Ed. 4 (2011), §4.4; Thomas H. Cormen dkk., Introduction to Algorithms, Ed. 4 (2022), §22.3.</p>
<h4>Kesalahan umum</h4>
<p>Menggunakan pendekatan Lazy Deletion tetapi lupa mengecek `if d &gt; dist[u]: continue` setelah `pop`, sehingga simpul yang sama memicu relaksasi ulang berkali-kali (berpotensi melambat ke eksponensial/kuadratik).</p>
</details>
<details>
<summary><h3>C. Dampak Kepadatan Graf (Sparse vs Dense) terhadap Pilihan Binary vs 4-ary Heap</h3></summary>
<p><strong>Catatan:</strong> Rasio sisi E terhadap simpul V menentukan apakah Binary Heap, 4-ary Heap, atau bahkan tanpa Heap (array linear) yang paling cepat pada Dijkstra.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu memilih varian Heap untuk Dijkstra berdasar rasio kepadatan graf `E / V`.</p>
<h4>Poin bahasan</h4>
<ul><li>Graf sangat sparse (`E ≈ 2V..5V`, mis. peta jalan): Binary Heap atau 4-ary Heap dengan Lazy Deletion</li><li>Graf agak padat (`E ≈ 20V..100V`): 4-ary / 8-ary Indexed PQ memangkas biaya `decrease_key`</li><li>Graf sangat padat (`E = Θ(V²)`): scan array linear `O(V²)` mengalahkan Heap `O(V² log V)`!</li><li>Peran `early exit` saat simpul tujuan tunggal `target` di-extract</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Pada graf padat dengan `E ≈ V²/2`, melakukan `O(E log V)` di Heap lebih lambat daripada memeriksa `V` sel array jarak secara berurutan sebanyak `V` kali (`O(V²)`). Sebaliknya pada graf sparse (`E = O(V)`), Heap menang mutlak.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Dengan 4-ary Indexed Heap, biaya `O((E + 4V) log₄ V)` menyusutkan konstanta `decrease_key` ke setengahnya dibanding Binary Heap ketika `E ≫ V`.</p>
<h4>Contoh &amp; latihan</h4>
<p>Graf `V = 5.000`: (a) jika `E = 15.000` (sparse), Binary/4-ary Heap memakan ~200.000 operasi (&lt; 1 ms) vs scan linear 25.000.000 operasi (~15 ms). (b) jika `E = 12.000.000` (padat), Lazy Heap bisa membengkak dan melakukan `12M × 23 ≈ 276M` operasi, sedangkan scan linear array `dist[5000]` hanya 25M operasi sequential! Latihan: Untuk `V = 10.000` dan `E = 40.000.000`, struktur mana yang lebih cepat untuk Dijkstra: Binary Min-Heap atau array linear `O(V²)`? Berikan perhitungannya.</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada dampak struktur PQ terhadap kepadatan sisi.</p>
<h4>Keterkaitan</h4>
<p>Mengaplikasikan analisis d-ary Heap (Subbab 8.D); rujukan: Mark Allen Weiss, Data Structures and Algorithm Analysis in C++, Ed. 4 (2014), §6.5; Thomas H. Cormen dkk., Introduction to Algorithms, Ed. 4 (2022), §22.3.</p>
<h4>Kesalahan umum</h4>
<p>Memakai Lazy Deletion Binary Heap pada graf hampir lengkap (`E ≈ V²`), sehingga heap membengkak ke jutaan entri duplikat dan memicu OOM atau perlambatan jauh di bawah versi `O(V²)`.</p>
</details>
<details>
<summary><h3>D. Simulasi Langkah Numerik Antrean Prioritas pada Relaksasi Jarak</h3></summary>
<p><strong>Catatan:</strong> Melacak isi Min-Heap langkah demi langkah memperlihatkan kapan simpul masuk, diperbarui, atau dibuang sebagai entri usang.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menyimulasikan evolusi isi Priority Queue selama eksekusi Dijkstra pada graf berbobot kecil.</p>
<h4>Poin bahasan</h4>
<ul><li>Inisialisasi `dist[s] = 0`, simpul lain `∞`, `pq = [(0, s)]`</li><li>Setiap `extract_min` mengunci simpul dan memeriksa tetangga</li><li>Pelacakan isi `pq` baik pada mode Indexed PQ maupun Lazy Deletion</li><li>Verifikasi urutan keluar simpul yang selalu monotonik menaik</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Karena seluruh bobot sisi non-negatif, nilai jarak `d` yang dikeluarkan oleh `extract_min()` pada Dijkstra selalu membentuk barisan monotonik tak-menurun. Ini menjamin simpul yang sudah diekstrak tidak akan pernah mendapat jarak lebih pendek lagi.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pada mode Lazy Deletion, jumlah entri di `pq` bisa sementara lebih besar dari `V`, tetapi urutan ekstraksi efektif tetap identik.</p>
<h4>Contoh &amp; latihan</h4>
<p>Simpul `{A, B, C, D}`, start `A`. Sisi: `A→B(4), A→C(1), C→B(2), B→D(1), C→D(5)`. Awal: `pq=[(0,A)]`. Pop `(0,A)`: relaksasi B(4), C(1) → `pq=[(1,C), (4,B)]`. Pop `(1,C)`: relaksasi B(1+2=3 &lt; 4!), D(1+5=6) → (Lazy) `pq=[(3,B), (4,B), (6,D)]`. Pop `(3,B)`: relaksasi D(3+1=4 &lt; 6!) → `pq=[(4,B), (4,D), (6,D)]`. Pop `(4,B)`: `4 &gt; dist[B]=3` → buang! Pop `(4,D)`: kunci `dist[D]=4`. Pop `(6,D)`: buang. Latihan: Ulangi simulasi di atas dengan Indexed PQ (`decrease_key` in-place) dan bandingkan ukuran maksimum `pq` pada tiap langkah.</p>
<h4>Batas Cakupan</h4>
<p>Contoh simulasi kecil sebatas memperjelas cara kerja Priority Queue.</p>
<h4>Keterkaitan</h4>
<p>Mengonkretkan Subbab 12.A–12.B; rujukan: Robert Sedgewick &amp; Kevin Wayne, Algorithms, Ed. 4 (2011), §4.4; Michael T. Goodrich, Roberto Tamassia, &amp; Michael H. Goldwasser, Data Structures and Algorithms in Java, Ed. 6 (2014), §9.5.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap entri `(4, B)` yang sudah ada di heap harus langsung dihapus sebelum `(3, B)` dimasukkan pada versi Lazy Deletion.</p>
</details>
<details>
<summary><h3>E. Dial's Algorithm dan Radix Heap untuk Bobot Integer Kecil</h3></summary>
<p><strong>Catatan:</strong> Ketika bobot sisi berupa bilangan bulat kecil `0..C`, bucket array (Dial) atau Radix Heap dapat menggantikan Binary Heap menjadi O(E + V·C) atau O(E + V log C).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu mengenali kapan struktur bucket/Radix Heap mengalahkan Comparison-based Binary Heap.</p>
<h4>Poin bahasan</h4>
<ul><li>Batas bawah comparison heap: Ω(log V) per ekstraksi</li><li>Dial's Algorithm: array bucket `0 .. V·C` (atau melingkar ukuran `C + 1`), `insert` &amp; `decrease-key` O(1)</li><li>Radix Heap: bucket berjenjang pangkat dua `0, 1, 2..3, 4..7, ...` berbasis XOR bit tertinggi</li><li>Syarat mutlak: bobot integer non-negatif dan jarak ekstraksi monotonik</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Binary Heap hanya mengandalkan perbandingan `&lt;`, sehingga terikat batas bawah Ω(log n). Jika kunci berupa integer dalam rentang terbatas `[0, C]` dan nilai yang diekstrak selalu monotonik menaik (sifat Dijkstra!), bucket berbasis nilai kunci memotong biaya perbandingan.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Dial's algorithm memakai `C + 1` bucket melingkar (setiap bucket adalah linked list/vector) untuk bobot maksimal `C`, berjalan dalam `O(E + V·C)` waktu. Radix Heap memakai `O(log(V·C))` bucket yang hanya dipindahkan turun secara monotonik.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada jaringan jalan dengan bobot waktu tempuh integer `1..60` detik (`C = 60`), Dial's algorithm menghindari `log₂ V` perbandingan per sisi; setiap relaksasi cukup menaruh simpul ke `buckets[(dist[v]) % 61]` dalam O(1). Latihan: Mengapa Dial's algorithm tidak bisa dipakai sebagai Priority Queue umum apabila pengguna boleh menyisipkan kunci yang lebih kecil dari elemen terakhir yang baru diekstrak?</p>
<h4>Batas Cakupan</h4>
<p>Pengenalan ringkas alternatif non-comparison Heap untuk bobot integer pada Dijkstra.</p>
<h4>Keterkaitan</h4>
<p>Menutup Bab 12 dengan wawasan melampaui comparison heap; rujukan: Thomas H. Cormen dkk., Introduction to Algorithms, Ed. 4 (2022), §22.3; Robert Sedgewick &amp; Kevin Wayne, Algorithms, Ed. 4 (2011), §4.4.</p>
<h4>Kesalahan umum</h4>
<p>Menggunakan Dial's algorithm pada graf dengan bobot floating-point atau rentang integer `C = 10⁹`, yang memaksa pemindaian miliaran bucket kosong.</p>
</details>
</details>

<details>
<summary><h2>Bab 13: Aplikasi III — Discrete-Event Simulation (DES)</h2></summary>
<p><strong>Catatan:</strong> Discrete-Event Simulation menggerakkan waktu simulasi langsung dari satu peristiwa ke peristiwa berikutnya memakai Min-Heap berurut timestamp.</p>
<details>
<summary><h3>A. Event Queue Berurut Timestamp pada Simulasi Jaringan dan Antrean</h3></summary>
<p><strong>Catatan:</strong> Setiap peristiwa masa depan (kedatangan paket, selesainya layanan kasir, timeout) disimpan dalam Min-Heap berdasar timestamp eksekusinya.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu memodelkan event struktur `(timestamp, seq_id, type, payload)` ke dalam Min-Priority Queue.</p>
<h4>Poin bahasan</h4>
<ul><li>Objek Event: `timestamp`, `seq_id`, `event_type`, dan `entity_id`</li><li>Min-Heap menjaga event terdekat berada di puncak `A[0]`</li><li>Pencabangan logika: memproses event saat ini memicu `insert` 0 atau lebih event baru</li><li>Pencegahan event mundur ke masa lalu (`new_ts ≥ current_clock`)</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Dalam DES, keadaan sistem hanya berubah pada titik-titik waktu diskret ketika suatu event terjadi. Event Queue (sering disebut Future Event List) diimplementasikan sebagai Min-Heap yang diurutkan menurut `timestamp` terkecil.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Setiap event memerlukan tepat 1 `extract_min` dan memberi `k` kali `insert`, sehingga simulasi sebanyak M event berjalan dalam `O(M log Q)` dengan Q ukuran antrean aktif.</p>
<h4>Contoh &amp; latihan</h4>
<p>Simulasi antrean bank: `t=0` `Arrival(C1)` keluar, memproses `C1` (durasi 4 menit → jadwalkan `Departure(C1)` di `t=4`) dan menjadwalkan kedatangan berikutnya `Arrival(C2)` di `t=2`. Min-Heap kini berisi `[(2, Arrival C2), (4, Departure C1)]`. Event berikutnya yang keluar adalah `t=2`. Latihan: Lanjutkan simulasi di atas bila `C2` butuh layanan 3 menit dan `C3` datang pada `t=5`.</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada mekanisme Event Queue berbasis Min-Heap.</p>
<h4>Keterkaitan</h4>
<p>Menerapkan Min-Heap (Bab 3–4) pada simulasi; rujukan: Mark Allen Weiss, Data Structures and Algorithm Analysis in C++, Ed. 4 (2014), §6.4.2; Robert Sedgewick &amp; Kevin Wayne, Algorithms, Ed. 4 (2011), §2.4–§2.5.</p>
<h4>Kesalahan umum</h4>
<p>Membiarkan event menjadwalkan timestamp `&lt; current_clock`, yang merusak kausalitas simulasi.</p>
</details>
<details>
<summary><h3>B. Mengapa Priority Queue Unggul atas Fixed-Tick Polling Loop</h3></summary>
<p><strong>Catatan:</strong> Melompat langsung ke `next_event.timestamp` lewat Min-Heap menghindari jutaan iterasi kosong saat simulasi memiliki periode sepi yang panjang.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menghitung percepatan Event-Driven DES dibanding Time-Stepped Tick Loop.</p>
<h4>Poin bahasan</h4>
<ul><li>Time-Stepped Loop (`t += dt`): membuang CPU memeriksa sel kosong saat tidak ada kejadian</li><li>Event-Driven (Heap): jam simulasi melompat dari `t = 10` langsung ke `t = 84.320`</li><li>Presisi waktu kontinyu (floating-point / nanodetik) tanpa kesalahan kuantisasi `dt`</li><li>Kapan Fixed-Tick dipakai: simulasi fisika/game frame-rate tetap 60 FPS</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Pada simulasi ber-event jarang atau presisi mikrodetik, loop `dt = 1 µs` selama 1 jam simulasi memaksa `3,6 × 10⁹` iterasi meskipun hanya terjadi 10.000 event.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Event-Driven DES dengan Min-Heap hanya melakukan `10.000` iterasi (`O(M log Q)`) — percepatan ribuan hingga jutaan kali lipat tanpa mengorbankan resolusi waktu.</p>
<h4>Contoh &amp; latihan</h4>
<p>Simulasi jaringan satelit selama 600 detik dengan resolusi 1 ns dan total 500.000 paket: Fixed-Tick 1 ns butuh `6×10¹¹` langkah (~berjam-jam). Min-Heap DES menyelesaikan 500.000 event dalam `500.000 × 19 ≈ 9,5×10⁶` langkah (~20 milidetik). Latihan: Hitung jumlah iterasi yang dihemat DES berbasis Min-Heap dibanding Fixed-Tick `dt = 1 ms` untuk simulasi 24 jam yang hanya memiliki 20.000 transaksi.</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada perbandingan Event-Driven vs Time-Stepped.</p>
<h4>Keterkaitan</h4>
<p>Melanjutkan Subbab 13.A; rujukan: Mark Allen Weiss, Data Structures and Algorithm Analysis in C++, Ed. 4 (2014), §6.4.2; Michael T. Goodrich, Roberto Tamassia, &amp; Michael H. Goldwasser, Data Structures and Algorithms in Java, Ed. 6 (2014), §9.1.</p>
<h4>Kesalahan umum</h4>
<p>Memakai loop polling `while (t &lt; T_end) { t += 0.001; ... }` pada simulasi event diskret ber-event jarang.</p>
</details>
<details>
<summary><h3>C. Siklus Eksekusi DES: Pop, Advance Clock, Schedule, dan Pembatalan Event</h3></summary>
<p><strong>Catatan:</strong> Satu siklus DES mengambil puncak heap, memajukan jam global ke timestamp event itu, menjalankan handler, dan menangani event yang dibatalkan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menangani pembatalan event terjadwal (mis. timeout batal sebelum jatuh tempo) memakai Lazy Deletion.</p>
<h4>Poin bahasan</h4>
<ul><li>Langkah 1: `ev = pq.extract_min()`</li><li>Langkah 2: `clock = ev.timestamp`</li><li>Langkah 3: eksekusi handler dan jadwalkan event baru dengan `ts ≥ clock`</li><li>Pembatalan event (mis. paket tiba sebelum timer RTO habis) via flag `ev.cancelled = true`</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Dalam simulasi nyata, banyak event yang sudah dijadwalkan menjadi batal (misalnya timer timeout dibatalkan karena balasan ACK sudah tiba). Menandai `cancelled = true` (Lazy Deletion) jauh lebih mudah daripada menghapus dari tengah heap.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Setiap event menyimpan referensi atau ID status `valid`; saat `extract_min` mengeluarkan event dengan `cancelled == true`, simulator langsung melewatinya tanpa memajukan state.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pengirim mengirim paket di `t=0` dan menjadwalkan `Timeout(P1)` di `t=100`. Pada `t=25`, `ACK(P1)` tiba; handler menandai `Timeout(P1).cancelled = true`. Ketika `clock` mencapai `t=100`, `Timeout(P1)` keluar dari Min-Heap namun diabaikan dalam O(1). Latihan: Jika 80% event timeout dalam simulasi jaringan akhirnya dibatalkan, bagaimana Anda mencegah ukuran Min-Heap membengkak tak terkendali?</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada siklus dan pembatalan event DES.</p>
<h4>Keterkaitan</h4>
<p>Menggabungkan Lazy Deletion (Subbab 6.E) ke DES (Subbab 13.A); rujukan: Mark Allen Weiss, Data Structures and Algorithm Analysis in C++, Ed. 4 (2014), §6.4.2; Robert Sedgewick &amp; Kevin Wayne, Algorithms, Ed. 4 (2011), §2.4.</p>
<h4>Kesalahan umum</h4>
<p>Memajukan `clock` ke `ev.timestamp` untuk event yang berstatus `cancelled`, atau membiarkan handler berjalan sebelum mengecek flag batal.</p>
</details>
<details>
<summary><h3>D. Tie-Breaking Deterministik pada Timestamp yang Sama dengan Sequence ID</h3></summary>
<p><strong>Catatan:</strong> Karena Binary Heap tidak stabil (non-stable), dua event dengan timestamp identik bisa keluar dalam urutan acak kecuali diberi kunci sekunder `seq_id` monotonik.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menjamin reproduktibilitas penuh DES melalui kunci pembanding `(timestamp, seq_id)`.</p>
<h4>Poin bahasan</h4>
<ul><li>Masalah non-determinisme saat dua event memiliki `timestamp` persis sama</li><li>Counter global `next_seq_id++` yang naik monotonik setiap `schedule()`</li><li>Comparator: `(ev.ts, ev.seq_id)` menjamin urutan FIFO bila `ts` seri</li><li>Penting untuk debugging dan replay simulasi identik</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Dua simulasi dengan seed acak yang sama harus memberi keluaran bit-demi-bit identik. Menjadikan `(timestamp, seq_id)` sebagai kunci perbandingan membuat setiap event memiliki prioritas unik total.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Biaya tambahan hanyalah 1 integer `uint64_t` (8 bita) per event dan perbandingan tie-breaker hanya dieksekusi bila `ev1.ts == ev2.ts`.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada `t = 50`, `Event_A (ts=50, seq=14)` dan `Event_B (ts=50, seq=15)` dijadwalkan. Tanpa `seq_id`, rotasi heap bisa mengeluarkan `Event_B` sebelum `Event_A` bergantung pada isi heap lain. Dengan `(ts, seq_id)`, `Event_A` selalu dieksekusi lebih dulu. Latihan: Bagaimana jika dua event terjadi di `t = 50` dan secara semantik `Departure` harus selalu diproses sebelum `Arrival` pada `t` yang sama?</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada determinisme DES; teknik stabilitas umum dibahas lebih lanjut di Subbab 16.A.</p>
<h4>Keterkaitan</h4>
<p>Menghubungkan sifat ketidakstabilan Heap (Subbab 7.C) dengan kebutuhan DES; rujukan: Robert Sedgewick &amp; Kevin Wayne, Algorithms, Ed. 4 (2011), §2.4–§2.5; Michael T. Goodrich, Roberto Tamassia, &amp; Michael H. Goldwasser, Data Structures and Algorithms in Java, Ed. 6 (2014), §9.1.</p>
<h4>Kesalahan umum</h4>
<p>Membandingkan hanya `ev1.ts &lt; ev2.ts` pada simulator yang mengandalkan urutan eksekusi deterministik saat banyak event jatuh pada timestamp yang sama.</p>
</details>
<details>
<summary><h3>E. Skalabilitas Jutaan Event: Binary/4-ary Heap vs Calendar Queue</h3></summary>
<p><strong>Catatan:</strong> Ketika jutaan event tersebar cukup seragam pada jendela waktu, Calendar Queue menawarkan O(1) rata-rata, sementara 4-ary Heap tetap unggul untuk distribusi klaster tak seragam.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menguji Binary/4-ary Heap dan Calendar Queue untuk simulator berskala besar.</p>
<h4>Poin bahasan</h4>
<ul><li>Binary/4-ary Heap: O(log Q) pasti untuk segala distribusi timestamp</li><li>Calendar Queue (multi-bucket melingkar mirip meja kalender): O(1) rata-rata pada distribusi seragam</li><li>Kelemahan Calendar Queue: merosot ke O(Q) saat seluruh event menumpuk di satu bucket</li><li>Hybrid / 4-ary Heap sebagai pilihan paling tangguh dan bebas resize bucket</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Calendar Queue bekerja seperti kalender tahunan berisi M hari (bucket): event masuk ke bucket `(ts / width) % M`. Jika event tersebar merata, tiap bucket hanya berisi 1–2 item (O(1)).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Namun pada trafik bursty (misalnya 500.000 event jatuh pada rentang 1 ms yang sama), semua masuk ke satu bucket sehingga performa Calendar Queue anjlok kecuali sering di-resize, sedangkan 4-ary Heap tetap terkunci di O(log Q).</p>
<h4>Contoh &amp; latihan</h4>
<p>Simulator dengan 4.000.000 event aktif: 4-ary Heap melakukan `log₄(4×10⁶) = 11` langkah konstan terprediksi (~150 ns/op) dalam segala pola trafik, baik seragam maupun bursty. Latihan: Mengapa Calendar Queue memerlukan operasi resize jumlah bucket yang jauh lebih rumit daripada `reserve()` pada 4-ary Heap?</p>
<h4>Batas Cakupan</h4>
<p>Menutup Bab 13 dengan perbandingan skalabilitas simulator.</p>
<h4>Keterkaitan</h4>
<p>Menghubungkan bucket non-comparison (Subbab 12.E) dan 4-ary Heap (Bab 8) ke DES; rujukan: Mark Allen Weiss, Data Structures and Algorithm Analysis in C++, Ed. 4 (2014), §6.4.2–§6.5; Thomas H. Cormen dkk., Introduction to Algorithms, Ed. 4 (2022), §6.5.</p>
<h4>Kesalahan umum</h4>
<p>Mengganti Binary/4-ary Heap dengan Calendar Queue tanpa mekanisme resize dinamis pada simulator dengan lonjakan event mendadak.</p>
</details>
</details>
<details>
<summary><h2>Bab 14: Aplikasi IV — CPU Task Scheduling, Timer Wheel, dan Rate Limiting</h2></summary>
<p><strong>Catatan:</strong> Sistem operasi, runtime asinkron, dan router jaringan mengandalkan Priority Queue untuk menjadwalkan tugas berprioritas, timer timeout, dan pembagian bandwidth adil.</p>
<details>
<summary><h3>A. Priority Scheduling di Sistem Operasi dan Antrean Tugas Asinkron</h3></summary>
<p><strong>Catatan:</strong> Scheduler mengorganisasi proses atau coroutine siap-jalan dalam Priority Queue agar tugas berprioritas tertinggi atau deadline terdekat selalu dieksekusi pertama.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu memodelkan penjadwalan preemptive dan non-preemptive berbasis Priority Queue.</p>
<h4>Poin bahasan</h4>
<ul><li>Ready Queue berbasis Min/Max-Heap menurut tingkat prioritas atau Earliest Deadline First (EDF)</li><li>Preemption: jika tugas baru yang datang punya prioritas &gt; tugas berjalan, lakukan context switch</li><li>Runtime asinkron (Tokio/Go/Node): antrean timer dan tugas siap</li><li>Kompleksitas dispatch O(log n) untuk n tugas siap</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Dalam penjadwalan Earliest Deadline First (EDF), Min-Heap mengurutkan tugas berdasar `deadline` paling dekat. Scheduler cukup memeriksa `ready_heap.peek()` dalam O(1) setiap kali tugas baru tiba untuk memutuskan apakah perlu preemption.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Dengan n tugas siap-jalan, penambahan tugas baru dan pemilihan tugas berikutnya memakan O(log n) waktu; bila batas prioritas hanya berupa bilangan bulat kecil `0..39` (seperti nice value Linux), array bitmask + 40 antrean FIFO dapat mencapai O(1).</p>
<h4>Contoh &amp; latihan</h4>
<p>Tiga tugas masuk: `T1(arrival=0, dur=5, prio=2)`, `T2(arrival=1, dur=2, prio=1)`, `T3(arrival=2, dur=3, prio=3)` (angka kecil = lebih penting). Pada `t=1`, `T2` (prio 1) masuk dan langsung menginterupsi `T1` (prio 2); `T1` dikembalikan ke Min-Heap dengan sisa durasi 4. `T2` selesai di `t=3`, lalu `T1` (prio 2) keluar dari Heap mengalahkan `T3` (prio 3). Latihan: Telusuri urutan eksekusi dan waktu selesai tiap tugas pada contoh EDF: `A(arrival=0, dur=4, deadline=10)`, `B(arrival=1, dur=2, deadline=4)`, `C(arrival=2, dur=3, deadline=7)`.</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada struktur Priority Queue scheduler; detail context switch kernel OS di luar cakupan.</p>
<h4>Keterkaitan</h4>
<p>Menerapkan Min-Heap (Bab 3–4) pada sistem operasi; rujukan: Thomas H. Cormen dkk., Introduction to Algorithms, Ed. 4 (2022), §6.5; Robert Sedgewick &amp; Kevin Wayne, Algorithms, Ed. 4 (2011), §2.4–§2.5.</p>
<h4>Kesalahan umum</h4>
<p>Memakai satu Min-Heap tanpa strategi aging pada sistem interaktif sehingga tugas berprioritas rendah tidak pernah mendapat CPU.</p>
</details>
<details>
<summary><h3>B. Masalah Starvation dan Solusi Aging (Dynamic Priority Boost)</h3></summary>
<p><strong>Catatan:</strong> Tugas berprioritas rendah dapat mengalami kelaparan (starvation) selamanya jika tugas berprioritas tinggi terus datang; teknik aging menaikkan prioritasnya seiring waktu tunggu.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu merancang skema aging tanpa harus memindai dan meng-update seluruh Heap setiap detik.</p>
<h4>Poin bahasan</h4>
<ul><li>Definisi Starvation pada Strict Priority Queue</li><li>Pendekatan naif: memanggil `decrease_key` pada semua tugas di heap setiap tick → O(n log n)</li><li>Trik cerdas `key = base_prio + (enqueue_time / W) (pada Min-Heap, kunci statis saat `insert`)` (kunci tetap statis saat insert!)</li><li>Menjamin batas waktu tunggu maksimum (bounded waiting)</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Jika kita mengimplementasikan aging dengan menambah skor semua item di heap secara periodik, seluruh heap harus diperbarui (O(n)). Trik yang jauh lebih bersih ialah menyimpan kunci gabungan `key = base_prio + (enqueue_time / K) (untuk Min-Heap, makin awal waktu datang makin kecil kuncinya)` sehingga prioritas relatif tugas lama lebih kuat tanpa menyentuh entri yang sudah ada di heap!</p>
<h4>Rumus &amp; prosedur</h4>
<p>Dengan `key` tetap saat penyisipan, biaya per operasi tetap O(log n) murni dan tidak ada pembaruan massal O(n) yang memblokir scheduler.</p>
<h4>Contoh &amp; latihan</h4>
<p>Misalkan `base_prio` bernilai `10..100` (kecil = penting) dan penalti waktu datang = `enqueue_time / 10` detik. Dengan rumus kompensasi umur `key = base_prio + (enqueue_time / 10)` (makin awal masuk, nilai kunci makin kecil): Di `t=0`, `Low` punya kunci `50 + 0 = 50`; di `t=400`, `High` baru punya kunci `15 + 40 = 55 &gt; 50`, sehingga `Low` menang! Latihan: Verifikasi rumus `key = base_prio + (enqueue_time / W)` di atas: tunjukkan setelah berapa detik tugas `base_prio = 80` yang masuk di `t = 0` akan mengalahkan aliran terus-menerus tugas `base_prio = 20` untuk `W = 5` detik.</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada trik kunci statis untuk aging pada Heap.</p>
<h4>Keterkaitan</h4>
<p>Mengatasi starvation Subbab 14.A tanpa beban `increase/decrease-key` massal (Bab 6); rujukan: Thomas H. Cormen dkk., Introduction to Algorithms, Ed. 4 (2022), §6.5; Mark Allen Weiss, Data Structures and Algorithm Analysis in C++, Ed. 4 (2014), §6.4.</p>
<h4>Kesalahan umum</h4>
<p>Salah tanda (`-` alih-alih `+`) pada rumus `enqueue_time`, yang justru membuat tugas yang baru datang mendapat prioritas semakin tinggi daripada tugas yang sudah lama menunggu.</p>
</details>
<details>
<summary><h3>C. Timer Queue Berbasis Min-Heap vs Hierarchical Timing Wheel O(1)</h3></summary>
<p><strong>Catatan:</strong> Runtime jaringan mengelola jutaan timeout koneksi memakai Min-Heap (O(log n), fleksibel untuk durasi sembarang) atau Hierarchical Timing Wheel (O(1) per tick).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menguji Timer Heap dan Timing Wheel untuk manajemen jutaan timer.</p>
<h4>Poin bahasan</h4>
<ul><li>Timer Heap (Go runtime, libev): `peek()` mengecek `now &gt;= heap[0].deadline` dalam O(1)</li><li>4-ary Timer Heap: tinggi dangkal, cocok untuk deadline acak berentang milidetik hingga hari</li><li>Timing Wheel (Linux kernel, Kafka): array melingkar O(1) insert/cancel, terbatas resolusi tick</li><li>Kompromi: gunakan Timer Heap hingga ~100k–1M timer, Timing Wheel untuk jutaan timer beresolusi seragam</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Pada server jaringan, setiap koneksi HTTP/TCP memiliki timeout. Timer Heap menyimpan `(deadline_ns, conn_id)` dan hanya membangunkan event loop pada `heap.peek().deadline - now` sehingga tidak ada polling sia-sia.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Timer Heap mendukung presisi nanodetik hingga bertahun-tahun dalam satu struktur (`O(log n)` per pasang/batal). Timing Wheel mencapai `O(1)` amortisasi namun butuh beberapa roda bertingkat (hierarchical wheels) untuk rentang waktu panjang.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada 1.000.000 koneksi aktif dengan timeout 30 detik yang hampir semua di-reset tiap 1 detik (heartbeat): 4-ary Timer Heap melakukan ~10 langkah per reset (`~10⁷` ops/detik, ~15% 1 core CPU), sedangkan Hierarchical Timing Wheel cukup memindahkan pointer doubly-linked list dalam O(1). Latihan: Mengapa Timer Heap tetap populer di runtime bahasa (seperti Go `time` package yang memakai 4-ary Heap) dibandingkan Timing Wheel?</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada perbandingan struktur data pengelola timer.</p>
<h4>Keterkaitan</h4>
<p>Menghubungkan 4-ary Heap (Bab 8) dengan DES/Timer; rujukan: Robert Sedgewick &amp; Kevin Wayne, Algorithms, Ed. 4 (2011), §2.4; Mark Allen Weiss, Data Structures and Algorithm Analysis in C++, Ed. 4 (2014), §6.5.</p>
<h4>Kesalahan umum</h4>
<p>Memeriksa seluruh daftar koneksi secara linear setiap detik untuk mencari timeout yang kedaluwarsa (`O(n)` per detik).</p>
</details>
<details>
<summary><h3>D. Weighted Fair Queueing (WFQ) dan Virtual Finish Time</h3></summary>
<p><strong>Catatan:</strong> Weighted Fair Queueing menjamin setiap aliran trafik mendapat porsi bandwidth sesuai bobotnya dengan menjadwalkan paket berdasar Virtual Finish Time di dalam Min-Heap.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menghitung Virtual Finish Time dan menelusuri urutan keluar paket pada scheduler WFQ berbasis Min-Heap.</p>
<h4>Poin bahasan</h4>
<ul><li>Masalah Strict Priority: aliran bobot besar bisa memonopoli link</li><li>Virtual Time `V(t)` melacak progres layanan adil</li><li>Virtual Finish Time paket ke-k di aliran i: `F_i^k = max(F_i^{k-1}, V(t)) + L_i^k / weight_i`</li><li>Min-Heap mengeluarkan paket dengan `F_i^k` terkecil dalam O(log K) untuk K aliran aktif</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Dalam WFQ, setiap paket yang tiba di aliran ke-i berpanjang `L` dan berbobot `w_i` diberi cap waktu selesai virtual `F`. Aliran dengan bobot 2× lebih besar memiliki kenaikan `F` setengahnya sehingga paketnya keluar 2× lebih sering.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Min-Heap berukuran K (jumlah aliran yang memiliki paket di antrean) memilih paket berikutnya untuk dikirim ke kabel dalam waktu `O(log K)`.</p>
<h4>Contoh &amp; latihan</h4>
<p>Dua aliran di `V(0)=0`: Aliran A (`w=2`, paket panjang `L=100` → `F_A1 = 0 + 100/2 = 50`) dan Aliran B (`w=1`, paket `L=100` → `F_B1 = 0 + 100/1 = 100`). Min-Heap mengeluarkan A1 (`F=50`) lebih dulu, disusul A2 (`F=100`) dan B1 (`F=100`), sehingga A mendapat rasio 2:1 atas B. Latihan: Hitung Virtual Finish Time dua paket pertama Aliran C (`w=4`, `L=200`) yang tiba pada `V(0)=0` dan tentukan urutannya terhadap A1 (`F=50`).</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada peran Min-Heap dalam WFQ; teori fluida GPS penuh di luar cakupan.</p>
<h4>Keterkaitan</h4>
<p>Aplikasi lanjutan Priority Queue pada jaringan; rujukan: Thomas H. Cormen dkk., Introduction to Algorithms, Ed. 4 (2022), §6.5; Robert Sedgewick &amp; Kevin Wayne, Algorithms, Ed. 4 (2011), §2.4.</p>
<h4>Kesalahan umum</h4>
<p>Mengurutkan paket hanya berdasar bobot `w_i` statis alih-alih `Virtual Finish Time`, yang kembali memicu starvation pada aliran berbobot kecil.</p>
</details>
<details>
<summary><h3>E. Load Balancer dan Least-Connections Routing dengan Min-Heap</h3></summary>
<p><strong>Catatan:</strong> Load balancer L4/L7 dapat memakai Min-Heap atau Indexed Min-PQ untuk selalu mengarahkan permintaan baru ke server backend dengan koneksi aktif atau latensi terendah.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menguji Least-Connections berbasis Indexed Min-Heap vs Power-of-Two-Choices O(1).</p>
<h4>Poin bahasan</h4>
<ul><li>Indexed Min-Heap: kunci = `(active_connections, server_id)`</li><li>Saat request masuk: `peek()` server puncak, naikkan `active_connections` → `sift_down(0)`</li><li>Saat request selesai di server `id`: `decrease_key(id, active - 1)` → `sift_up(qp[id])`</li><li>Perbandingan dengan Power-of-Two-Choices (acak 2 server, pilih yang lebih sepi, O(1))</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Untuk klaster backend berukuran K (misalnya K = 50 hingga 5.000 server), Indexed Min-Heap menjaga server paling longgar tetap di `A[0]`. Setiap request masuk cukup melakukan 1 `increase_key` pada akar (`sift_down(0)`), dan setiap selesai melakukan 1 `decrease_key`.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Biaya per permintaan hanya `O(log K)` (untuk K = 1.000, maks 10 langkah), namun bila load balancer terdistribusi di banyak node tanpa state bersama, `Power-of-Two-Choices` lebih tahan herd-behavior.</p>
<h4>Contoh &amp; latihan</h4>
<p>3 server: `S0(10 conn), S1(4 conn), S2(7 conn)`. Min-Heap: `[S1(4), S0(10), S2(7)]`. 2 request baru masuk: Request 1 ke `S1` (`4→5`, tetap puncak), Request 2 ke `S1` (`5→6`, tetap puncak). Lalu 3 koneksi di `S2` selesai (`7→4`) → `decrease_key(S2, 4)` menaikkan `S2` ke puncak `[S2(4), S0(10), S1(6)]`. Latihan: Mengapa `Power-of-Two-Choices` sering dipilih alih-alih satu Min-Heap global apabila terdapat 16 instance load balancer independen?</p>
<h4>Batas Cakupan</h4>
<p>Menutup Bab 14 dengan aplikasi routing beban server.</p>
<h4>Keterkaitan</h4>
<p>Penerapan langsung Indexed PQ (Bab 6.A–6.C); rujukan: Robert Sedgewick &amp; Kevin Wayne, Algorithms, Ed. 4 (2011), §2.4; Michael T. Goodrich, Roberto Tamassia, &amp; Michael H. Goldwasser, Data Structures and Algorithms in Java, Ed. 6 (2014), §9.5.</p>
<h4>Kesalahan umum</h4>
<p>Memakai Min-Heap terpusat untuk ratusan ribu server pada banyak thread tanpa sharding atau memperhatikan efek thundering herd pada server yang baru pulih (0 koneksi).</p>
</details>
</details>
<details>
<summary><h2>Bab 15: Aplikasi di Industri — Search Engine, Data Engineering, dan Game/AI</h2></summary>
<p><strong>Catatan:</strong> Di luar buku ajar, Heap dan Priority Queue menjadi komponen berkinerja tinggi di mesin pencari, storage engine LSM-Tree, pathfinding game, dan sistem antrean terdistribusi.</p>
<details>
<summary><h3>A. Top-K Document Scoring pada Mesin Pencari (WAND / Block-Max Heap)</h3></summary>
<p><strong>Catatan:</strong> Mesin pencari menampung K dokumen berskor relevansi tertinggi dalam Min-Heap ukuran K dan memakai skor puncak `heap[0]` sebagai ambang pangkas (pruning threshold) daftar posting.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menjelaskan bagaimana ambang `theta = heap[0]` mempercepat evaluasi kueri pencarian Top-K.</p>
<h4>Poin bahasan</h4>
<ul><li>Evaluasi jutaan dokumen kandidat menjadi K hasil halaman pertama (mis. K = 10 atau 100)</li><li>Min-Heap ukuran K menyimpan `(score, doc_id)` terbaik sejauh ini</li><li>Ambang batas `θ = heap[0].score`: dokumen dengan batas atas skor &lt; `θ` langsung dilewati!</li><li>Sinergi dengan Block-Max WAND untuk melompati blok posting list secara aman</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Setelah K dokumen pertama dievaluasi dan masuk ke Min-Heap, nilai `θ = heap[0].score` menjadi batas bawah skor yang dibutuhkan untuk masuk Top-K. Algoritma WAND (Weak AND) menjumlahkan batas atas skor istilah kueri: jika jumlahnya ≤ `θ`, dokumen dilewati tanpa membaca seluruh term-frequency-nya.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Semakin cepat `θ` naik mendekati skor Top-K sejati, semakin banyak blok posting list yang dilewati, memangkas latensi kueri hingga 5–20× dibanding evaluasi penuh diikuti sorting.</p>
<h4>Contoh &amp; latihan</h4>
<p>Kueri 3 kata mencari Top-10 dokumen. Setelah 10 dokumen awal, `θ = heap[0] = 4,8`. Blok berikutnya berisi 128 dokumen dengan batas atas gabungan maksimum `3,2 &lt; 4,8`. Seluruh 128 dokumen langsung dilompati tanpa menyentuh skor per-dokumen maupun Min-Heap! Latihan: Mengapa pada tahap awal pencarian (ketika `len(heap) &lt; K`), nilai ambang pangkas `θ` wajib dianggap `0` (tidak boleh memangkas)?</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada peran Min-Heap Top-K sebagai penyedia ambang `θ`; detail struktur inverted index di luar cakupan.</p>
<h4>Keterkaitan</h4>
<p>Mengembangkan Top-K Streaming (Subbab 11.A) ke arsitektur search engine; rujukan: Mark Allen Weiss, Data Structures and Algorithm Analysis in C++, Ed. 4 (2014), §6.4.1; Robert Sedgewick &amp; Kevin Wayne, Algorithms, Ed. 4 (2011), §2.5.</p>
<h4>Kesalahan umum</h4>
<p>Menggunakan Max-Heap atau mengurutkan seluruh 500.000 dokumen hasil pencocokan sebelum mengambil 10 teratas.</p>
</details>
<details>
<summary><h3>B. K-Way Merge pada Compaction SSTable Storage Engine LSM-Tree</h3></summary>
<p><strong>Catatan:</strong> Storage engine modern (RocksDB, LevelDB, Cassandra) menjalankan K-Way Merge berbasis Min-Heap saat menggabungkan banyak berkas SSTable terurut di latar belakang.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menjelaskan cara Min-Heap menggabungkan SSTable serta menangani kunci duplikat berversi (terbaru menang).</p>
<h4>Poin bahasan</h4>
<ul><li>Setiap SSTable di disk sudah terurut berdasar `(user_key, sequence_number DESC)`</li><li>Compaction menggabungkan K SSTable tumpang-tindih menjadi SSTable baru dalam 1 lintasan</li><li>Min-Heap menyimpan iterator aktif ke K SSTable (`O(log K)` per kunci)</li><li>Deduplikasi kunci sama: keluarkan entri dengan `sequence_number` terbesar, buang versi lama/tombstone</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Selama proses compaction pada LSM-Tree (yang telah disinggung sekilas di Buku 04 Bab 12.E), Min-Heap berukuran K memegang entri saat ini dari masing-masing SSTable. Karena semua SSTable terurut, kunci yang sama pasti muncul berdekatan dari puncak Heap.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Jika kunci sama muncul dari 3 SSTable berbeda, entri pertama yang keluar (dengan `sequence_number` tertinggi dalam aturan urutan kunci) dipertahankan, dan duplikat usang berikutnya dibuang sebelum ditulis ke SSTable output.</p>
<h4>Contoh &amp; latihan</h4>
<p>Compaction menggabungkan 8 SSTable (total 20 juta entri, ukuran Heap = 8). Setiap iterasi hanya melakukan ~3 perbandingan (`log₂ 8 = 3`) di L1 cache untuk menguji kepala iterator, menyelesaikan penggabungan 2 GB data dalam kecepatan penuh I/O SSD. Latihan: Jika kunci `user:42` muncul di SSTable L0 (`seq=500, val=DELETE_TOMBSTONE`) dan SSTable L1 (`seq=120, val='Budi'`), entri mana yang harus keluar lebih dulu dari Min-Heap saat compaction?</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada peran K-Way Merge Heap dalam compaction; kebijakan leveled vs size-tiered di luar cakupan.</p>
<h4>Keterkaitan</h4>
<p>Menghubungkan K-Way Merge (Subbab 11.C) dengan LSM-Tree (Buku 04, Bab 12.E); rujukan: Robert Sedgewick &amp; Kevin Wayne, Algorithms, Ed. 4 (2011), §2.4; Thomas H. Cormen dkk., Introduction to Algorithms, Ed. 4 (2022), §6.5.</p>
<h4>Kesalahan umum</h4>
<p>Mengurutkan kunci di SSTable hanya berdasar `user_key` tanpa `sequence_number` menurun, yang membuat Min-Heap tidak tahu versi mana yang paling baru.</p>
</details>
<details>
<summary><h3>C. Open Set Priority Queue pada A* dan Best-First Search di Game/AI</h3></summary>
<p><strong>Catatan:</strong> Pencarian jalur (pathfinding) A* pada game memakai Min-Heap (Open Set) berurut `f(n) = g(n) + h(n)` untuk mengekspansi sel paling menjanjikan terlebih dahulu.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu mengoptimalkan Open Set Heap pada A* dengan tie-breaking `h(n)` terkecil dan array datar.</p>
<h4>Poin bahasan</h4>
<ul><li>Open Set = Min-Heap berisi `(f_score, h_score, node_id)`</li><li>Tie-breaking `h_score` kecil saat `f_score` seri mengarahkan pencarian langsung ke target</li><li>Implementasi Open Set cepat: Lazy Deletion + array `g_score[]` &amp; `closed[]` datar</li><li>Pengaruh ukuran Open Set pada ratusan agen NPC bersamaan per frame</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Dalam game real-time (60 FPS = anggaran 16,6 ms per frame), puluhan NPC mencari jalur di grid ribuan sel. Menggunakan Binary/4-ary Min-Heap dengan `f = g + h` memungkinkan agen menemukan jalur optimal hanya dengan memeriksa sebagian kecil peta.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Menambahkan tie-breaker `h_score` (atau `f * (1 + ε)` kecil) membuat Open Set memprioritaskan node yang lebih dekat ke tujuan ketika banyak jalur simetris memiliki nilai `f` sama, memangkas jumlah `pop` hingga 50–80% di ruang terbuka.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada grid 512×512 tanpa halangan dari `(0,0)` ke `(200,200)`: tanpa tie-breaker `h`, A* mengekspansi hampir 40.000 sel berbentuk wajik karena semua sel di dalam persegi panjang punya `f` sama. Dengan tie-breaker `(f, h)`, Min-Heap langsung menusuk diagonal hanya mengekspansi ~400 sel! Latihan: Mengapa di game engine C++/Rust, Open Set A* hampir selalu memakai Min-Heap ber-Lazy Deletion (atau IndexMinPQ pre-allocated) alih-alih `std::set` (Red-Black Tree)?</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada struktur Priority Queue Open Set; teori heuristik admissibilitas A* dibahas di Buku 11/AI.</p>
<h4>Keterkaitan</h4>
<p>Menerapkan Lazy Deletion Dijkstra (Subbab 12.B) ke pathfinding game; rujukan: Robert Sedgewick &amp; Kevin Wayne, Algorithms, Ed. 4 (2011), §4.4; Michael T. Goodrich, Roberto Tamassia, &amp; Michael H. Goldwasser, Data Structures and Algorithms in Java, Ed. 6 (2014), §9.3.</p>
<h4>Kesalahan umum</h4>
<p>Memakai `std::set` (Red-Black Tree) untuk Open Set A*, yang memicu ratusan ribu alokasi heap kecil per detik dan menguras frame budget game.</p>
</details>
<details>
<summary><h3>D. Traffic Shaping, Bandwidth QoS, dan Packet Scheduling di Router</h3></summary>
<p><strong>Catatan:</strong> Router jaringan memakai Priority Queue bertingkat dan Weighted Fair Queueing berbasis Heap untuk menjaga paket suara/video VoIP tetap berlatensi rendah saat link padat.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu memetakan kelas QoS dan antrean pembentuk trafik (Token Bucket / Leaky Bucket) ke struktur Priority Queue.</p>
<h4>Poin bahasan</h4>
<ul><li>Strict Priority Queue untuk trafik VoIP/kontrol jaringan di atas bulk download</li><li>Pacer pengiriman paket: Min-Heap berurut `target_send_time_ns`</li><li>Kombinasi Token Bucket dengan WFQ Heap untuk mencegah starvation trafik normal</li><li>Batas ukuran queue (tail drop / RED) agar memori router tidak habis saat kongesti</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Pada pacer jaringan modern (misalnya BBR pacing di kernel/QUIC), paket yang siap dikirim tidak langsung dibuang ke kabel sekaligus (burst); masing-masing diberi jadwal kirim `target_ns` dan dimasukkan ke Min-Heap pacer.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Setiap kali timer pacing berbunyi, pacer mengekstrak semua paket dengan `target_ns ≤ now` dalam O(log Q) per paket, meratakan trafik dan menghindari packet loss di switch hilir.</p>
<h4>Contoh &amp; latihan</h4>
<p>Koneksi QUIC mengirim 100 paket (masing-masing 1.200 B) pada kecepatan target 100 Mbps (~96 µs per paket). Alih-alih mengirim 120 KB burst di `t=0`, pacer memasukkan 100 paket ke Min-Heap dengan jadwal `0, 96 µs, 192 µs, ...` dan mengirimkannya mulus. Latihan: Apa risiko bila pacer Min-Heap tidak membatasi jumlah maksimum paket tertunda (`max_queue_size`) saat link hilir terputus?</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada mekanisme Priority Queue di pacer/QoS jaringan.</p>
<h4>Keterkaitan</h4>
<p>Memperluas WFQ dan Timer Heap (Bab 14.C–14.D) ke sistem jaringan produksi; rujukan: Thomas H. Cormen dkk., Introduction to Algorithms, Ed. 4 (2022), §6.5; Robert Sedgewick &amp; Kevin Wayne, Algorithms, Ed. 4 (2011), §2.4.</p>
<h4>Kesalahan umum</h4>
<p>Menjalankan Strict Priority tanpa batas rate pada kelas tertinggi, yang memungkinkan trafik prioritas tinggi menghabiskan 100% bandwidth dan memutus trafik kontrol.</p>
</details>
<details>
<summary><h3>E. Job Queue Terdistribusi dengan Delayed Retry Heap</h3></summary>
<p><strong>Catatan:</strong> Pekerja latar belakang (background worker) menjadwalkan percobaan ulang (exponential backoff) memakai Min-Heap berurut `next_retry_at`.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu merancang mekanisme delayed job queue di memori/Redis memakai Min-Heap (atau ZSET) dan jitter.</p>
<h4>Poin bahasan</h4>
<ul><li>Kegagalan sementara memicu `next_retry = now + base * 2^attempt + jitter`</li><li>Min-Heap lokal atau Sorted Set terdistribusi menjaga tugas tertunda urut `next_retry`</li><li>Poller cukup memeriksa `peek()` apakah `next_retry ≤ now`</li><li>Mengapa `jitter` acak wajib ditambahkan agar tidak terjadi retry storm serentak</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Saat webhook atau pembayaran gagal karena gangguan sementara, job tidak boleh langsung diulang. Worker menghitung waktu tunda eksponensial dan memasukkannya ke Min-Heap penjadwal tunda (`Delayed Queue`).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Ketika `heap.peek().next_retry ≤ now`, job diekstrak dan dipindahkan kembali ke antrean siap-eksekusi. Menambahkan jitter acak `[0, base]` menyebar beban lonjakan ketika layanan pulih.</p>
<h4>Contoh &amp; latihan</h4>
<p>Jika 10.000 job gagal bersamaan di `t=0` dengan backoff `10 detik`: tanpa jitter, seluruh 10.000 job keluar dari Min-Heap persis di `t=10` dan menjatuhkan server lagi. Dengan jitter `+ random(0..5s)`, beban keluar merata ~2.000 job/detik antara `t=10..15`. Latihan: Hitung waktu `next_retry` untuk percobaan ke-3 jika `base = 2` detik, pengali `2^attempt`, dan batas maksimum `cap = 60` detik (sebelum jitter).</p>
<h4>Batas Cakupan</h4>
<p>Menutup Bab 15 aplikasi industri sebelum masuk ke detail implementasi praktis di Bab 16.</p>
<h4>Keterkaitan</h4>
<p>Menggabungkan Timer Queue (Subbab 14.C) ke arsitektur job queue; rujukan: Robert Sedgewick &amp; Kevin Wayne, Algorithms, Ed. 4 (2011), §2.4; Mark Allen Weiss, Data Structures and Algorithm Analysis in C++, Ed. 4 (2014), §6.4.</p>
<h4>Kesalahan umum</h4>
<p>Menaruh job tunda di antrean FIFO biasa lalu berulang kali men-pop, mengecek waktu, dan mem-push kembali ke belakang (`busy spinning`), yang memboroskan CPU.</p>
</details>
</details>

<details>
<summary><h2>Bab 16: Implementasi Praktis, Stabilitas Tie-Breaking, dan Pustaka Standar</h2></summary>
<p><strong>Catatan:</strong> Kualitas implementasi Priority Queue di produksi bergantung pada penanganan tie-breaking stabil, pemahaman konvensi pustaka standar, dan penghindaran bug komparator.</p>
<details>
<summary><h3>A. Membuat Priority Queue Stabil (FIFO pada Prioritas Sama) dengan Counter Monotonik</h3></summary>
<p><strong>Catatan:</strong> Binary Heap tidak mempertahankan urutan masuk item berprioritas sama; menyisipkan counter `seq++` sebagai pemecah seri menjadikannya FIFO stabil.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu mengimplementasikan Priority Queue stabil dalam O(log n) dengan overhead satu integer.</p>
<h4>Poin bahasan</h4>
<ul><li>Masalah non-stabilitas Heap bawaan</li><li>Tuple kunci `(prioritas, seq_counter++)` untuk Min-Heap (atau `(-seq_counter)` untuk Max-Heap)</li><li>Penghindaran overflow 64-bit (`uint64_t` bertahan &gt; 500 tahun pada 1 miliar ops/detik)</li><li>Peringatan pada `heapq` Python: mencegah perbandingan payload dict saat tuple seri</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Dengan menambahkan `seq` monotonik naik di setiap `insert`, tidak pernah ada dua entri dengan kunci pembanding yang persis sama. Bila prioritas utama seri, item dengan `seq` lebih kecil (masuk lebih awal) selalu menang di Min-Heap.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Di Python, `heapq.heappush(h, (prio, task_obj))` akan melempar `TypeError: '&lt;' not supported between instances of 'dict' and 'dict'` saat `prio` seri! Menyisipkan `seq` (`(prio, seq, task_obj)`) menjamin perbandingan berhenti di `seq` sebelum menyentuh `task_obj`.</p>
<h4>Contoh &amp; latihan</h4>
<p>Masukkan tugas A, B, C berprioritas sama `1` ke `heapq`: `[(1, 0, A), (1, 1, B), (1, 2, C)]`. Urutan keluar dijamin `A, B, C` (FIFO) dan objek `dict` tugas tidak pernah dibandingkan. Latihan: Bagaimana menulis tuple kunci untuk Max-Heap stabil di Python memakai `heapq` bila prioritas bertipe integer positif?</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada stabilitas tie-breaking; ketidakstabilan Heapsort dibahas di Bab 7.C.</p>
<h4>Keterkaitan</h4>
<p>Melengkapi sifat Heapsort (Subbab 7.C) dan DES (Subbab 13.D); rujukan: Robert Sedgewick &amp; Kevin Wayne, Algorithms, Ed. 4 (2011), §2.4–§2.5; Michael T. Goodrich, Roberto Tamassia, &amp; Michael H. Goldwasser, Data Structures and Algorithms in Java, Ed. 6 (2014), §9.1.</p>
<h4>Kesalahan umum</h4>
<p>Memasukkan `(prioritas, objek)` langsung ke `heapq` Python tanpa `seq`, yang berjalan normal di uji coba hingga suatu hari dua item memiliki prioritas sama dan memicu `TypeError` di produksi.</p>
</details>
<details>
<summary><h3>B. Perilaku Pustaka Standar: heapq Python, std::priority_queue C++, PriorityQueue Java, BinaryHeap Rust</h3></summary>
<p><strong>Catatan:</strong> Setiap bahasa memakai default arah Heap (Min vs Max) dan antarmuka konstruksi O(n) yang berbeda.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu memakai Priority Queue bawaan Python, C++, Java, dan Rust secara idiomatik tanpa terjebak perbedaan arah atau kompleksitas.</p>
<h4>Poin bahasan</h4>
<ul><li>Python `heapq`: Min-Heap in-place di `list`; `heapify` O(n), `heappushpop`, `heapreplace`</li><li>C++ `std::priority_queue`: Max-Heap default (`std::less`), konstruktor range O(n) via `make_heap`</li><li>Java `java.util.PriorityQueue`: Min-Heap default, konstruktor dari `Collection` O(n)</li><li>Rust `std::collections::BinaryHeap`: Max-Heap default, `BinaryHeap::from(vec)` O(n), `peek_mut`</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Python dan Java memilih Min-Heap sebagai default (prioritas angka kecil keluar dulu), sedangkan C++ (`std::priority_queue`) dan Rust (`BinaryHeap`) memilih Max-Heap (elemen terbesar keluar dulu, konsisten dengan Heapsort menaik).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Keempat pustaka mendukung pembangunan awal O(n) (Floyd `buildHeap`): `heapq.heapify(arr)`, `std::priority_queue(begin, end)`, `new PriorityQueue&lt;&gt;(list)`, dan `BinaryHeap::from(vec)`.</p>
<h4>Contoh &amp; latihan</h4>
<p>Di Rust, bila butuh Min-Heap tanpa membungkus tipe baru secara manual, gunakan `BinaryHeap&lt;Reverse&lt;T&gt;&gt;`. Di C++, ubah menjadi `std::priority_queue&lt;T, std::vector&lt;T&gt;, std::greater&lt;T&gt;&gt;`. Di C++, menyisipkan 1 juta elemen lewat loop `push()` memakan ~3× lebih lama daripada mengoper `vector` langsung ke konstruktor `std::priority_queue`. Latihan: Tulis deklarasi Min-Heap bertipe `int` di C++ `std::priority_queue` dan Rust `BinaryHeap`, serta jelaskan bagaimana Python `heapq` melakukan `buildHeap` O(n).</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada empat pustaka standar utama; tidak membahas pustaka pihak ketiga.</p>
<h4>Keterkaitan</h4>
<p>Menghubungkan teori `buildHeap` (Bab 5) dan `pushpop` (Bab 4.E) ke ekosistem bahasa; rujukan: Mark Allen Weiss, Data Structures and Algorithm Analysis in C++, Ed. 4 (2014), §6.9; Michael T. Goodrich, Roberto Tamassia, &amp; Michael H. Goldwasser, Data Structures and Algorithms in Java, Ed. 6 (2014), §9.1–§9.3.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap `std::priority_queue&lt;int&gt;` di C++ atau `BinaryHeap&lt;i32&gt;` di Rust adalah Min-Heap seperti `heapq` Python.</p>
</details>
<details>
<summary><h3>C. Menghindari Alokasi Berlebih: Pre-reserve, make_heap, dan Pemindahan Move Semantics</h3></summary>
<p><strong>Catatan:</strong> Menyimpan objek besar langsung di array Heap menyebabkan penyalinan mahal di tiap pertukaran; memakai `reserve`, indeks/handle, atau move semantics memangkas biaya CPU.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu mengoptimalkan alokasi dan penyalinan elemen saat memakai Heap dengan struct berukuran besar.</p>
<h4>Poin bahasan</h4>
<ul><li>Simpan `(key, index_or_handle)` kecil (8–16 B) di array Heap bila payload besar (1 KB)</li><li>Panggil `reserve(N)` pada `std::vector` / `Vec::with_capacity(N)` sebelum mengisi</li><li>Gunakan `std::move` (C++) atau swap pointer indeks alih-alih deep copy struct</li><li>Gunakan `peek_mut` (Rust) untuk memodifikasi puncak dan `sift_down` otomatis</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Setiap `sift_down` memindahkan elemen melintasi beberapa level. Bila elemen di array Heap berukuran 512 bita, setiap pergeseran menyalin 512 bita dan merusak kepadatan cache line (hanya muat 0,125 elemen per cache line!).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Dengan memuat pasangan ringkas `(prioritas, id_payload)` (8–16 bita) di array Heap dan memuat payload besar di tabel terpisah, 4–8 entri Heap muat dalam satu cache line 64 bita.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada antrean 100.000 dokumen (masing-masing struct 256 B): memuat struct penuh di Heap memakan 25,6 MB dan tiap `extract` menyalin 256 B × 17 ≈ 4,3 KB. Menyimpan `(score, doc_id)` (8 B) hanya memakan 800 KB dan menyalin 136 B per `extract` — ~10× lebih cepat. Latihan: Jika payload objek berukuran 1 KB dan tidak bisa dipindah, desain array Heap apa yang paling ramah cache CPU?</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada optimasi representasi elemen Heap di memori.</p>
<h4>Keterkaitan</h4>
<p>Menghubungkan cache locality (Subbab 2.D &amp; 8.C) dengan praktik implementasi; rujukan: Mark Allen Weiss, Data Structures and Algorithm Analysis in C++, Ed. 4 (2014), §6.3 &amp; §6.9; Robert Sedgewick &amp; Kevin Wayne, Algorithms, Ed. 4 (2011), §2.4.</p>
<h4>Kesalahan umum</h4>
<p>Menaruh `std::string` panjang atau array besar langsung di dalam array `BinaryHeap` tanpa move semantics atau indirection handle.</p>
</details>
<details>
<summary><h3>D. Jebakan Custom Comparator: Strict Weak Ordering dan Integer Overflow</h3></summary>
<p><strong>Catatan:</strong> Comparator yang melanggar Strict Weak Ordering (mis. `a &lt;= b`) atau memakai pengurangan `a - b` yang overflow menyebabkan crash, infinite loop, atau heap korup.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu memvalidasi empat aksioma Strict Weak Ordering dan menghindari overflow pada comparator.</p>
<h4>Poin bahasan</h4>
<ul><li>Aksioma Strict Weak Ordering: irreflexive (`cmp(x, x) == false`), antisimetris, transitif</li><li>Bahaya `&lt;=` pada `std::priority_queue` C++: memicu out-of-bounds crash!</li><li>Bahaya `a - b` pada integer bertanda 32-bit (`INT_MIN` hingga `INT_MAX`)</li><li>Bahaya `NaN` pada floating-point yang merusak transitivitas</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Comparator `less(a, b)` wajib memenuhi Strict Weak Ordering: `less(x, x)` harus selalu `false`, dan jika `less(a, b)` benar maka `less(b, a)` harus salah. Pada C++/Rust, pelanggaran aturan ini saat `sift_down` dapat membuat indeks melampaui batas array.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk menguji dua integer bertanda, selalu gunakan operator relasional `(a &gt; b) - (a &lt; b)` atau `Integer.compare(a, b)` / `a &lt; b`, jangan pernah `a - b`.</p>
<h4>Contoh &amp; latihan</h4>
<p>Di Java: `a = -2_000_000_000`, `b = 1_000_000_000`. Secara matematis `a &lt; b`, namun `a - b = -3_000_000_000` mengalami underflow 32-bit menjadi `+1_294_967_296 &gt; 0`, sehingga comparator `return a - b;` salah menyimpulkan `a &gt; b`! Latihan: Jelaskan apa yang terjadi pada loop `sift_up` jika comparator mengembalikan `true` saat `a == b` (memakai `&lt;=` alih-alih `&lt;`).</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada kebenaran logika comparator Heap.</p>
<h4>Keterkaitan</h4>
<p>Melengkapi Subbab 1.D dengan audit keamanan produksi; rujukan: Robert Sedgewick &amp; Kevin Wayne, Algorithms, Ed. 4 (2011), §2.4; Mark Allen Weiss, Data Structures and Algorithm Analysis in C++, Ed. 4 (2014), §6.9.</p>
<h4>Kesalahan umum</h4>
<p>Memasukkan nilai `float('nan')` ke dalam Priority Queue tanpa sanitasi di awal; karena `NaN &lt; x` dan `x &lt; NaN` sama-sama `false`, struktur heap langsung rusak.</p>
</details>
<details>
<summary><h3>E. Manajemen Handle dan Validasi Keamanan pada Indexed Priority Queue</h3></summary>
<p><strong>Catatan:</strong> Indexed Priority Queue butuh pengecekan batas ID, deteksi ID duplikat yang sudah aktif, dan pembersihan status saat `extract` agar tidak terjadi korupsi memori.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menambahkan pengaman defensif (`contains`, bounds check, free-list handle) pada Indexed PQ.</p>
<h4>Poin bahasan</h4>
<ul><li>Inisialisasi `qp[id] = -1` untuk seluruh ID sebelum digunakan</li><li>Cek `contains(id)` (`qp[id] != -1`) sebelum `insert`, `decrease_key`, atau `delete`</li><li>Saat `extract_min` melepas `id`, wajib reset `qp[id] = -1`</li><li>Daur ulang ID dinamis (handle pool / generational index) bila ID terus diciptakan</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Jika ID tugas atau timer dibuat dan dihancurkan terus-menerus tanpa batas N tetap, array `qp[]` tidak bisa berukuran tetap kecuali memakai *slot recycling* (free-list) atau `HashMap&lt;ID, size_t&gt;`.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Menggabungkan slot index + generasi (`(slot_idx, gen)`) mencegah bug *ABA / use-after-free* ketika pemanggil lama mencoba membatalkan timer yang slot-nya sudah dipakai ulang oleh timer baru.</p>
<h4>Contoh &amp; latihan</h4>
<p>Timer `id=(slot=5, gen=1)` selesai diekstrak (`qp[5]` di-reset ke `-1`, `slot 5` didaur ulang untuk timer baru dengan `gen=2`). Saat kode lama mencoba `cancel((5, 1))`, pengecekan `slot_gen[5] != 1` langsung menolaknya dengan aman tanpa salah membatalkan timer `gen=2`! Latihan: Apa yang terjadi jika `extract_min()` pada `IndexMinPQ` lupa mengatur `qp[min_id] = -1` setelah melepas `min_id`?</p>
<h4>Batas Cakupan</h4>
<p>Menutup Bab 16 implementasi praktis sebelum masuk ke pengujian dan konkurensi di Bab 17.</p>
<h4>Keterkaitan</h4>
<p>Melengkapi Indexed PQ (Bab 6.A–6.D); rujukan: Robert Sedgewick &amp; Kevin Wayne, Algorithms, Ed. 4 (2011), §2.4; Michael T. Goodrich, Roberto Tamassia, &amp; Michael H. Goldwasser, Data Structures and Algorithms in Java, Ed. 6 (2014), §9.5.</p>
<h4>Kesalahan umum</h4>
<p>Mengizinkan `insert(id, key)` dipanggil dua kali untuk `id` yang sudah berada di dalam Indexed PQ, yang menimpa `qp[id]` dan meninggalkan entri yatim permanen di heap.</p>
</details>
</details>
<details>
<summary><h2>Bab 17: Pengujian, Verifikasi Invarian, dan Konkurensi Priority Queue</h2></summary>
<p><strong>Catatan:</strong> Memastikan Priority Queue bebas bug dan mampu melayani banyak thread menuntut kombinasi differential fuzzing, deteksi bug indeks klasik, serta strategi sharding.</p>
<details>
<summary><h3>A. Pengujian Otomatis: is_heap() dan Differential Fuzzing Melawan Oracle</h3></summary>
<p><strong>Catatan:</strong> Menjalankan ribuan urutan `insert`, `extract`, `decrease_key`, `delete`, dan `heapify` secara acak terhadap `sorted list` oracle membongkar bug tersembunyi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu merancang fuzzer deterministik untuk memverifikasi implementasi Heap dan Indexed PQ.</p>
<h4>Poin bahasan</h4>
<ul><li>Oracle: daftar terurut atau `heapq` standar</li><li>Cek invarian setelah tiap operasi: `is_heap()` dan untuk Indexed PQ cek `pq[qp[id]] == id`</li><li>Skenario uji wajib: data identik, data terbalik, ukuran 0 dan 1, `decrease_key` ke nilai sama</li><li>Seed PRNG tetap agar kegagalan dapat direproduksi</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Pada setiap iterasi fuzzing, fuzzer memilih operasi acak (`insert`, `extract`, `change_key`, `delete`), menerapkannya ke Heap target dan oracle, lalu memverifikasi hasil `peek()`/`extract()` identik serta `is_heap() == true`.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk Indexed PQ, validator juga memeriksa bijeksi penuh: jumlah entri `qp[id] != -1` harus persis sama dengan ukuran heap `n`, dan setiap elemen di `pq[0..n-1]` memetakan balik ke dirinya sendiri.</p>
<h4>Contoh &amp; latihan</h4>
<p>Fuzzer 100.000 operasi acak menemukan bug di langkah ke-1.422: `delete(id)` pada elemen terakhir `pq[n-1]` melakukan `sift_up(n-1)` padahal elemen di `n-1` sudah dihapus! Penambahan syarat `if k &lt; n` langsung memperbaiki bug tersebut. Latihan: Sebutkan tiga invarian berbeda yang harus diperiksa oleh validator Indexed Priority Queue selain urutan nilai `keys[parent] ≤ keys[child]`.</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada pengujian otomatis Heap; mengadaptasi pola pengujian Buku 04 Bab 16.</p>
<h4>Keterkaitan</h4>
<p>Mengembangkan `is_heap()` (Subbab 2.E); rujukan: Robert Sedgewick &amp; Kevin Wayne, Algorithms, Ed. 4 (2011), §2.4; Michael T. Goodrich, Roberto Tamassia, &amp; Michael H. Goldwasser, Data Structures and Algorithms in Java, Ed. 6 (2014), §9.3 &amp; §9.5.</p>
<h4>Kesalahan umum</h4>
<p>Hanya menguji `insert` lalu `extract` berurutan tanpa pernah menguji operasi campuran (`insert-extract-change_key-delete`) dan edge case heap ukuran 0 atau 1.</p>
</details>
<details>
<summary><h3>B. Bug Klasik Heap: 0-based vs 1-based, Off-by-One Daun, dan Stale Index</h3></summary>
<p><strong>Catatan:</strong> Sebagian besar bug implementasi Heap berasal dari kesalahan batas indeks anak kanan, lupa batas atas `n`, atau nilai `qp[]` yang usang.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu mengaudit kode Heap untuk menemukan empat bug klasik paling umum.</p>
<h4>Poin bahasan</h4>
<ul><li>Bug 1: rumus `2*i` pada array 0-based (loop tak berujung di indeks 0)</li><li>Bug 2: lupa memeriksa `right &lt; n` saat hanya ada anak kiri</li><li>Bug 3: `buildHeap` memulai dari `n // 2` alih-alih `n // 2 - 1` (0-based, tidak fatal tapi sia-sia) atau `n // 2 - 2` (FATAL, melewatkan 1 node internal!)</li><li>Bug 4: `extract` pada ukuran 1 tetap memanggil `sift_down(0)` tanpa cek `n &gt; 0`</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Kesalahan off-by-one pada Heap sangat licik karena untuk beberapa ukuran n (misalnya n ganjil, setiap node internal punya 2 anak) kode yang lupa mengecek `right &lt; n` bisa lolos uji hingga menemui n genap.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Selalu uji implementasi Heap pada ukuran `n = 0, 1, 2, 3, 4, 7, 8` agar baik kasus n genap (1 anak di node internal terakhir) maupun ganjil (2 anak) teruji.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada 0-based `n = 8`, node internal terakhir adalah indeks `(8 // 2) - 1 = 3`, yang hanya memiliki anak kiri `2*3 + 1 = 7` (tidak punya anak kanan karena `2*3 + 2 = 8 ≥ 8`). Jika loop `buildHeap` salah dimulai dari `n // 2 - 2 = 2`, elemen di indeks `3` dan `7` tidak pernah dibandingkan! Latihan: Temukan bug pada potongan `sift_down` 0-based berikut: `left = 2*i + 1; right = 2*i + 2; best = (A[right] &lt; A[left]) ? right : left;` ketika `n = 4` dan `i = 1`.</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada audit bug kode Binary/d-ary Heap.</p>
<h4>Keterkaitan</h4>
<p>Menjadi daftar periksa audit kode untuk Bab 2–6; rujukan: Thomas H. Cormen dkk., Introduction to Algorithms, Ed. 4 (2022), §6.1–§6.3; Robert Sedgewick &amp; Kevin Wayne, Algorithms, Ed. 4 (2011), §2.4.</p>
<h4>Kesalahan umum</h4>
<p>Menguji kode Heap hanya pada array berukuran `n = 7` atau `n = 15` (pohon sempurna), sehingga bug batas `right &lt; n` pada n genap lolos ke produksi.</p>
</details>
<details>
<summary><h3>C. Global Mutex vs Sharded Priority Queue (Multi-Queue) untuk Multi-Thread</h3></summary>
<p><strong>Catatan:</strong> Satu Binary Heap yang dilindungi Mutex global mengalami kemacetan berat di banyak core; Sharded Priority Queue memecah beban ke K antrean independen.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu merancang Multi-Queue (Sharded Heap) dan menghitung kompromi akurasi prioritasnya terhadap throughput.</p>
<h4>Poin bahasan</h4>
<ul><li>Global Mutex pada Heap: setiap `insert` dan `extract` mengunci seluruh array → 1 thread aktif</li><li>Sharded / Multi-Queue (`K = 4 × jumlah_core` heap terpisah dengan mutex masing-masing)</li><li>Push ke shard acak; Pop memilih 2 shard acak dan mengambil puncak lebih ekstrem (Relaxed PQ)</li><li>Lonjakan skalabilitas 10–30× di 32 core dengan sedikit relaksasi urutan global</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Dalam sistem banyak core (16–64 thread) seperti task scheduler atau Dijkstra paralel, mengunci satu Heap global menjadi bottleneck fatal. Multi-Queue (Rihlmann dkk.) membagi antrean menjadi `c · P` Binary Heap terpisah yang masing-masing punya lock sendiri.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Saat `insert`, thread memilih 1 shard acak yang bebas lock; saat `extract_min`, thread mengintip puncak 2 shard acak (Power-of-Two-Choices) dan mengekstrak yang lebih kecil. Probabilitas kontensi mendekati 0 dan throughput berskala hampir linear terhadap jumlah core.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada server 32-core dengan jutaan tugas/detik: 1 Global Mutex Heap mentok di ~1,5 juta ops/detik akibat contention. Multi-Queue dengan `K = 128` shard mencapai &gt; 35 juta ops/detik, dengan deviasi peringkat rata-rata hanya beberapa posisi dari urutan global ketat. Latihan: Kapan Multi-Queue (Relaxed Priority Queue) TIDAK boleh dipakai dan Global Mutex (atau pendekatan terurut ketat) tetap wajib?</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada arsitektur konkurensi praktis berbasis sharding.</p>
<h4>Keterkaitan</h4>
<p>Menjembatani strategi konkurensi pohon (Buku 04, Bab 17.E) ke Priority Queue; rujukan: Maurice Herlihy &amp; Nir Shavit, The Art of Multiprocessor Programming, Ed. 2 (2020), Bab 15; Robert Sedgewick &amp; Kevin Wayne, Algorithms, Ed. 4 (2011), §2.4.</p>
<h4>Kesalahan umum</h4>
<p>Menggunakan Multi-Queue pada Discrete-Event Simulation deterministik yang mewajibkan `timestamp` paling awal secara mutlak keluar lebih dulu.</p>
</details>
<details>
<summary><h3>D. Concurrent Priority Queue Berbasis Skip List Sekilas (Mengapa Heap Sulit Lock-Free)</h3></summary>
<p><strong>Catatan:</strong> Binary Heap berbasis array sulit dibuat lock-free karena setiap `extract` memodifikasi indeks 0 dan `n - 1` sekaligus serta melakukan `sift_down` panjang; Concurrent Skip List menjadi alternatif utama.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menjelaskan mengapa Binary Heap tidak ramah lock-free dan bagaimana Skip List menggantikannya pada antrean konkuren.</p>
<h4>Poin bahasan</h4>
<ul><li>Masalah Heap lock-free: `A[0]` adalah bottleneck tunggal + `size` berubah bersamaan</li><li>Concurrent Skip List (mis. `ConcurrentSkipListMap` Java): node berpointer bertingkat dengan CAS</li><li>Penghapusan elemen minimum di Skip List cukup CAS pada pointer `head.next[0]` (berhasil dalam O(1) logis)</li><li>Keterbatasan: memori lebih boros daripada array Heap</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Operasi `extract_min` pada Binary Heap menyentuh akar `A[0]`, ujung belakang `A[n - 1]`, ukuran `n`, dan jalur turun. Membuat seluruh rangkaian itu atomik tanpa lock butuh protokol rumit yang tetap bersaing di `A[0]`.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Sebaliknya, Skip List menjaga elemen terurut di linked list bertingkat: `insert` dapat berjalan paralel di berbagai bagian daftar memakai Compare-And-Swap (CAS), dan `delete_min` hanya menandai simpul terdepan secara logis lewat CAS.</p>
<h4>Contoh &amp; latihan</h4>
<p>Di Java, `PriorityBlockingQueue` memakai satu `ReentrantLock` global (berbasis array Binary Heap), sedangkan `ConcurrentSkipListSet` / `ConcurrentSkipListMap` memakai Skip List lock-free yang unggul saat belasan thread melakukan `put`/`pollFirstEntry` bersamaan tanpa mengunci seluruh struktur. Latihan: Mengapa `PriorityBlockingQueue` di Java masih memakai satu lock tunggal alih-alih Binary Heap lock-free?</p>
<h4>Batas Cakupan</h4>
<p>Pengenalan sekilas struktur konkuren non-Heap sebagai pembanding batas arsitektural.</p>
<h4>Keterkaitan</h4>
<p>Menjelaskan batas konkurensi array Heap terhadap struktur berbasis Skip List/Tree (Buku 04 Bab 17); rujukan: Michael T. Goodrich, Roberto Tamassia, &amp; Michael H. Goldwasser, Data Structures and Algorithms in Java, Ed. 6 (2014), §9.1 &amp; §10.4; Maurice Herlihy &amp; Nir Shavit, The Art of Multiprocessor Programming, Ed. 2 (2020), Bab 15.</p>
<h4>Kesalahan umum</h4>
<p>Mencoba menulis `BinaryHeap` lock-free sendiri hanya dengan `std::atomic` pada tiap elemen array tanpa sinkronisasi ukuran `n` dan urutan swap.</p>
</details>
<details>
<summary><h3>E. Benchmarking Throughput &amp; Latensi p99 pada Skala Jutaan Item</h3></summary>
<p><strong>Catatan:</strong> Mengukur performa Priority Queue secara objektif menuntut pemisahan fase `buildHeap` vs steady-state, pengukuran latensi ekor (p99), dan dataset di atas ukuran L3 cache.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu merancang benchmark Priority Queue yang bebas bias cache hangat dan dead-code elimination.</p>
<h4>Poin bahasan</h4>
<ul><li>Pisahkan pengukuran `heapify` batch, `insert` murni, `extract` murni, dan campuran steady-state</li><li>Ukur latensi p50, p99, dan p99,9 (untuk menangkap lonjakan resize array)</li><li>Gunakan dataset &gt; ukuran L3 cache (mis. 8–16 juta elemen)</li><li>Bandingkan Binary Heap, 4-ary Heap, dan `std::set` (RB Tree) sebagai baseline</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Benchmark pada 1.000 item tidak mencerminkan perilaku produksi karena seluruh heap muat di L1 cache. Pengukuran nyata harus menguji jutaan elemen dan memasukkan distribusi kunci acak, menaik, dan menurun.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Selalu konsumsi hasil `extract_min` (misalnya jumlahkan dengan `XOR` / `black_box`) agar compiler tidak menghapus loop pengujian.</p>
<h4>Contoh &amp; latihan</h4>
<p>Benchmark 5.000.000 operasi steady-state (alternating `push`/`pop` pada heap berukuran 2.000.000 `int64_t`): Binary Heap ~140 ns/op, 4-ary Heap ~95 ns/op, sedangkan `std::set` (RB Tree) ~420 ns/op (~4,4× lebih lambat dari 4-ary Heap dan ~6× lebih boros RAM). Latihan: Mengapa mengukur `1.000.000 × push` saja tanpa `reserve()` memperlihatkan p99,9 yang tinggi meskipun rata-rata throughput cepat?</p>
<h4>Batas Cakupan</h4>
<p>Menutup Bab 17 sebelum bab sintesis dan keputusan akhir di Bab 18.</p>
<h4>Keterkaitan</h4>
<p>Menyatukan seluruh faktor performa dari Bab 2, 3, 8, dan 16; rujukan: Mark Allen Weiss, Data Structures and Algorithm Analysis in C++, Ed. 4 (2014), §6.3–§6.5; Robert Sedgewick &amp; Kevin Wayne, Algorithms, Ed. 4 (2011), §2.4.</p>
<h4>Kesalahan umum</h4>
<p>Melakukan benchmark `std::priority_queue` dalam mode debug tanpa optimasi `-O2`/`-O3`, yang membuat abstraksi iterator/bound check mendominasi waktu nyata.</p>
</details>
</details>
<details>
<summary><h2>Bab 18: Matriks Keputusan, Sintesis Buku 05, dan Jembatan ke Buku 06</h2></summary>
<p><strong>Catatan:</strong> Bab penutup merangkum seluruh varian Heap dan Priority Queue ke matriks keputusan praktis serta menjembatani ke bahasan struktur data lanjutan berikutnya.</p>
<details>
<summary><h3>A. Matriks Keputusan Varian Heap: Binary, 4-ary, Min-Max, Dual-Heap, Indexed PQ, dan Binomial</h3></summary>
<p><strong>Catatan:</strong> Pemilihan varian Heap ditentukan oleh apakah sistem butuh 1 ekstremum, 2 ekstremum, median, update kunci by-ID, atau operasi `merge` cepat.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu memilih varian Heap paling tepat dari enam kandidat utama.</p>
<h4>Poin bahasan</h4>
<ul><li>Binary Heap: default serbaguna, array kontigu, `buildHeap` O(n)</li><li>4-ary / 8-ary Heap: unggul pada cache line &amp; banyak `decrease-key`/event skala jutaan</li><li>Min-Max Heap: butuh `find-min` dan `find-max` O(1)</li><li>Dual-Heap vs Indexed PQ vs Binomial/Leftist Heap</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Matriks pemilihan: (1) Antrean prioritas umum → Binary Heap; (2) Kinerja cache maksimal / Timer / Dijkstra → 4-ary Heap; (3) Double-ended PQ → Min-Max Heap; (4) Streaming median → Dual-Heap; (5) Update/hapus by-ID deterministik → Indexed PQ; (6) Sering `merge(H₁, H₂)` → Leftist/Skew/Binomial Heap.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Seluruh varian array kontigu (Binary, 4-ary, Min-Max, Dual-Heap) memiliki overhead pointer 0 bita per elemen dan sangat ramah cache CPU.</p>
<h4>Contoh &amp; latihan</h4>
<p>Untuk 2.000.000 elemen 8-bita: Binary/4-ary/Min-Max Heap hanya butuh ~16 MB; Indexed PQ butuh ~24 MB (tambah `qp[]`); Leftist/Binomial Heap berpointer butuh ~64–80 MB. Latihan: Dari keenam varian di atas, mana yang paling tepat untuk: (a) double-ended cache eviction (buang terkecil atau terbesar dalam O(log n)), dan (b) menggabungkan antrean tugas dari 100 worker yang mati?</p>
<h4>Batas Cakupan</h4>
<p>Merangkum seluruh varian Heap di Buku 05.</p>
<h4>Keterkaitan</h4>
<p>Menyintesis Bab 1–10; rujukan: Mark Allen Weiss, Data Structures and Algorithm Analysis in C++, Ed. 4 (2014), §6.1–§6.8 &amp; §11.4; Thomas H. Cormen dkk., Introduction to Algorithms, Ed. 3 (2009), §19; Thomas H. Cormen dkk., Introduction to Algorithms, Ed. 4 (2022), §6.</p>
<h4>Kesalahan umum</h4>
<p>Memakai Dual-Heap untuk operasi `delete_max` dan `delete_min` sekaligus (yang tidak didukung Dual-Heap tanpa Lazy Deletion antar-heap), padahal Min-Max Heap menyelesaikannya.</p>
</details>
<details>
<summary><h3>B. Perbandingan Lintas Buku: Stack/Queue (Buku 01–02), Hash (Buku 03), BST (Buku 04), dan Heap (Buku 05)</h3></summary>
<p><strong>Catatan:</strong> Menempatkan Heap di antara Stack/Queue, Hash Table, dan Balanced Search Tree memperjelas batas peran tiap struktur data fundamental.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu memetakan pola kueri sistem nyata ke salah satu dari empat keluarga struktur data utama.</p>
<h4>Poin bahasan</h4>
<ul><li>Stack/Queue (Buku 01–02): urutan posisi/kedatangan O(1)</li><li>Hash Table (Buku 03): kesetaraan kunci sembarang O(1) rata-rata, tanpa urutan</li><li>Balanced Search Tree (Buku 04): urutan total penuh O(log n) (range, predecessor, rank)</li><li>Heap / Priority Queue (Buku 05): ekstremum saja O(1) peek, O(log n) pop, O(n) build, 0 pointer</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Bila sistem hanya butuh ekstremum (minimum atau maksimum), Heap mengalahkan BST karena bebas pointer (hemat memori 4–6×), `buildHeap` O(n), dan `peek` O(1). Bila butuh kueri rentang atau predecessor, BST (Buku 04) wajib dipakai.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Sering kali aplikasi menggabungkan dua keluarga: misalnya Hash Map + Indexed Heap (untuk lookup ID O(1) dan update prioritas O(log n)), atau Hash Map + Dual-Heap (Lazy Deletion).</p>
<h4>Contoh &amp; latihan</h4>
<p>Sistem order-book bursa saham butuh menemukan harga bid tertinggi, ask terendah, DAN menjumlahkan seluruh order pada rentang harga `[1000, 1050]`: Heap gagal di kueri rentang sehingga B-Tree/RB-Tree (Buku 04) lebih cocok; namun untuk sekadar memicu `stop-loss` pada harga terendah saja, Min-Heap lebih cepat. Latihan: Mengapa sistem antrean pesan FIFO murni cukup memakai Circular Buffer Queue (Buku 02) tanpa Heap, meskipun Queue juga bisa disimulasikan dengan Heap ber-counter?</p>
<h4>Batas Cakupan</h4>
<p>Menghubungkan Buku 01–05 dalam satu peta arsitektur struktur data.</p>
<h4>Keterkaitan</h4>
<p>Menyintesis rumpun Struktur Data sejauh ini (Buku 01–05); rujukan: Robert Sedgewick &amp; Kevin Wayne, Algorithms, Ed. 4 (2011), §2.4 &amp; §3.2–§3.4; Thomas H. Cormen dkk., Introduction to Algorithms, Ed. 4 (2022), §6, §12–§13.</p>
<h4>Kesalahan umum</h4>
<p>Memakai Heap untuk lookup kunci berdasar ID tanpa indeks pembantu, atau memakai Red-Black Tree hanya untuk `push` dan `pop_min`.</p>
</details>
<details>
<summary><h3>C. Tiga Skenario Industri Terpadu: Top-K Log, Timer Jutaan Koneksi, dan External Merge Sort</h3></summary>
<p><strong>Catatan:</strong> Tiga skenario ringkas ini memadukan pemilihan varian Heap, ukuran memori, dan strategi pustaka/kustom pada masalah produksi nyata.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu merancang solusi Priority Queue end-to-end beserta estimasi memori dan kompleksitasnya.</p>
<h4>Poin bahasan</h4>
<ul><li>Skenario 1: Top-100 IP penyerang dari stream 50 juta log/menit</li><li>Skenario 2: Penjadwal timeout 2 juta koneksi WebSocket bersamaan</li><li>Skenario 3: Mengurutkan file transaksi 80 GB di mesin dengan RAM 4 GB</li><li>Verifikasi batas memori, latensi, dan tie-breaking tiap skenario</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Skenario 1 memakai Hash Table (hitung frekuensi per IP, Buku 03) + Min-Heap ukuran 100 (`O(N + M log 100)`). Skenario 2 memakai 4-ary Timer Heap ber-Lazy Deletion atau generational handle (`O(log 2M)`). Skenario 3 memakai chunk sorting 2 GB + K-Way Merge Min-Heap ukuran 40.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Estimasi sumber daya: Skenario 1 Heap hanya 100 entri (&lt; 2 KB!); Skenario 2 4-ary Heap 2M entri (~32 MB, tinggi 11); Skenario 3 K-Way Merge Heap ukuran 40 (&lt; 1 KB + buffer I/O).</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada Skenario 3 (80 GB data, 4 GB RAM): pecah menjadi 40 chunk @ 2 GB, urutkan tiap chunk di RAM (Introsort), tulis ke disk, lalu jalankan 40-Way Merge memakai Min-Heap berukuran 40. Setiap elemen hanya melalui `log₂ 40 ≈ 5,3` perbandingan di RAM dalam 1 lintasan tulis akhir. Latihan: Pada Skenario 2, mengapa memakai `4-ary Heap` dengan Lazy Deletion saat koneksi menutup lebih disukai daripada memindai `qp[]` atau memakai `std::set`?</p>
<h4>Batas Cakupan</h4>
<p>Sintesis aplikasi dari Bab 8, 11, 14, 15, dan 16.</p>
<h4>Keterkaitan</h4>
<p>Mengintegrasikan seluruh aplikasi Buku 05; rujukan: Robert Sedgewick &amp; Kevin Wayne, Algorithms, Ed. 4 (2011), §2.4–§2.5; Mark Allen Weiss, Data Structures and Algorithm Analysis in C++, Ed. 4 (2014), §6.4–§6.5.</p>
<h4>Kesalahan umum</h4>
<p>Mencoba mengurutkan file 80 GB di Skenario 3 dengan memuat semua 80 GB ke swap memory atau melakukan 39 kali 2-way merge berulang.</p>
</details>
<details>
<summary><h3>D. Checklist Rekayasa Produksi Sebelum Membangun Priority Queue Kustom</h3></summary>
<p><strong>Catatan:</strong> Pustaka standar (`heapq`, `std::priority_queue`, `BinaryHeap`) hampir selalu cukup; implementasi kustom baru dibenarkan untuk 4-ary Heap, Indexed PQ, atau Min-Max Heap.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu mengevaluasi keputusan pakai pustaka standar vs membangun Heap kustom memakai checklist teknis.</p>
<h4>Poin bahasan</h4>
<ul><li>Gunakan pustaka standar dulu; profil bottleneck sebelum beralih ke 4-ary Heap kustom</li><li>Gunakan `heapify`/`make_heap` O(n) saat data awal sudah lengkap</li><li>Bila menulis kustom: wajib uji `is_heap()` + fuzzer pada `n = 0, 1, 2, genap, ganjil`</li><li>Pastikan tie-breaker deterministik (`seq_id`) dan batas ukuran memori pada Lazy Deletion</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Sebelum menulis implementasi Heap sendiri, pastikan memang ada kebutuhan yang tidak dipenuhi pustaka standar: misalnya butuh `decrease_key` tanpa bloat duplikat (Indexed PQ), butuh `pop_min` &amp; `pop_max` (Min-Max Heap), atau butuh efisiensi cache 4-ary Heap.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Setiap implementasi kustom wajib lolos 4 gerbang: (1) `is_heap()` pada fuzzer 100k op, (2) uji comparator tanpa overflow, (3) `reserve()` awal bila ukuran terprediksi, (4) benchmark di atas ukuran L3 cache.</p>
<h4>Contoh &amp; latihan</h4>
<p>Tim backend menemukan CPU profiler menghabiskan 38% waktu di `std::priority_queue` pada scheduler 1,5 juta timer. Mereka menggantinya dengan 4-ary Heap ber-hole-assignment dan `reserve(2_000_000)`, memverifikasi dengan fuzzer 500k op, dan memangkas pemakaian CPU bagian timer menjadi 19%. Latihan: Sebutkan tiga kondisi di mana membangun Indexed Min-Heap kustom lebih baik daripada memakai `std::priority_queue` dengan Lazy Deletion.</p>
<h4>Batas Cakupan</h4>
<p>Merangkum praktik rekayasa Bab 16–17.</p>
<h4>Keterkaitan</h4>
<p>Menyatukan panduan implementasi (Bab 16) dan pengujian (Bab 17); rujukan: Mark Allen Weiss, Data Structures and Algorithm Analysis in C++, Ed. 4 (2014), §6.3–§6.9; Robert Sedgewick &amp; Kevin Wayne, Algorithms, Ed. 4 (2011), §2.4.</p>
<h4>Kesalahan umum</h4>
<p>Menulis Heap kustom tanpa uji kasus ukuran n genap/ganjil dan tanpa validator invarian otomatis.</p>
</details>
<details>
<summary><h3>E. Rangkuman Buku 05 dan Jembatan Menuju Bahasan Lanjutan</h3></summary>
<p><strong>Catatan:</strong> Buku 05 menuntaskan penguasaan Heap, Priority Queue, Heapsort, serta aplikasinya; fondasi Struktur Data dari Buku 01–05 siap digunakan pada algoritma kompresi, graf, dan sistem kompleks.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu merangkum kontribusi utama Buku 05 dan menghubungkannya dengan algoritma berbasis Priority Queue pada buku-buku berikutnya.</p>
<h4>Poin bahasan</h4>
<ul><li>Rekap Buku 05: Array Heap, `buildHeap` Θ(n), Heapsort Θ(n log n), d-ary, Min-Max, Dual-Heap, Mergeable</li><li>Peran sentral Priority Queue dalam algoritma greedy (Huffman Coding, Dijkstra, Prim MST)</li><li>Keterkaitan langsung ke cabang Teori Informasi &amp; Kompresi (Huffman Tree memakai Min-Heap!)</li><li>Kesiapan menuju algoritma graf di Buku 11 berbekal pemahaman penuh PQ</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Dalam rumpun Struktur Data (Buku 01–05), kita kini menguasai Array/List, Stack/Queue, Hash Table, Balanced Search Tree, dan Heap/Priority Queue. Kelima struktur ini membentuk perangkat dasar bagi hampir seluruh algoritma tingkat lanjut.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Secara khusus, Min-Heap menjadi mesin inti pembangunan pohon kode optimal (Huffman Coding) pada Teori Informasi dan Kompresi Data (menggabungkan dua frekuensi terkecil berulang dalam O(n log n)) serta algoritma graf greedy (Dijkstra &amp; Prim) di Buku 11.</p>
<h4>Contoh &amp; latihan</h4>
<p>Untuk membangun kode Huffman dari 256 simbol alfabet dengan frekuensi masing-masing: Min-Heap melakukan `buildHeap` O(256), lalu 255 iterasi `2 × extract_min + 1 × insert` dalam `O(256 log 256) ≈ 2.000` langkah — selesai dalam hitungan mikrodetik! Latihan: Jelaskan bagaimana operasi `buildHeap` dan `extract_min` pada Min-Heap bekerja saat menggabungkan dua node berfrekuensi terkecil di algoritma pengkodean optimal.</p>
<h4>Batas Cakupan</h4>
<p>Menutup Buku 05 secara tuntas sesuai Batas Cakupan (tidak membahas teori pohon seimbang Buku 04 maupun teori graf penuh Buku 11).</p>
<h4>Keterkaitan</h4>
<p>Menutup Buku 05 dan menghubungkan ke kompresi data serta algoritma graf; rujukan: Thomas H. Cormen dkk., Introduction to Algorithms, Ed. 4 (2022), §6, §15.3, &amp; §22.3; Robert Sedgewick &amp; Kevin Wayne, Algorithms, Ed. 4 (2011), §2.4 &amp; §5.5.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap Priority Queue hanya berguna untuk antrean tugas OS, padahal ia juga mesin inti algoritma kompresi data, simulasi, dan jalur terpendek.</p>
</details>
</details>
