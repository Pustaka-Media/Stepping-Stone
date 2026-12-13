<h1>Stack dan Queue: Aplikasi dan Implementasi</h1>

<h2>Daftar Bab Buku 02</h2>

<p><strong>Batas Cakupan:</strong> Stack (LIFO: call stack, ekspresi, undo); queue (FIFO: BFS, scheduling); priority queue sekilas; aplikasi (compiler, BFS). TIDAK membahas heap (dibahas di Buku 05)</p>

<details>
<summary><h2>Bab 1: Peta Kedudukan Stack &amp; Queue dalam Komputasi Modern</h2></summary>
<p><strong>Catatan:</strong> Memahami mengapa pembatasan akses hanya di ujung urutan justru melahirkan struktur terpenting dalam sistem komputer.</p>
<details>
<summary><h3>A. Kontrak Perilaku LIFO vs. FIFO sebagai Prinsip Pengurutan Aliran Data</h3></summary>
<p><strong>Catatan:</strong> Membandingkan dua disiplin pemrosesan urutan data yang berlawanan arah.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu membedakan semantik LIFO (Stack) dan FIFO (Queue) serta memilih disiplin yang sesuai untuk suatu aliran tugas.</p>
<h4>Poin bahasan</h4>
<ul><li>Stack (LIFO: Last-In, First-Out): elemen terakhir masuk selalu menjadi yang pertama keluar dari puncak (top)</li><li>Queue (FIFO: First-In, First-Out): elemen paling awal masuk selalu keluar pertama dari depan (front), masuk di belakang (rear)</li><li>Pembatasan akses menghilangkan kebutuhan pencarian tengah dan menjamin operasi ujung O(1)</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Disiplin LIFO memproses tugas berdasarkan kedekatan waktu terbaru (recency), sedangkan disiplin FIFO memproses tugas berdasarkan keadilan urutan kedatangan (fairness).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Stack: push(x) menambah top; pop() melepas top. Queue: enqueue(x) menambah rear; dequeue() melepas front. Kedua ADT memiliki syarat pre-kondisi !is_empty() sebelum pop/dequeue.</p>
<h4>Contoh &amp; latihan</h4>
<p>Jika 4 paket data [P1, P2, P3, P4] tiba berurutan pada t = 1..4 ms dan ditampung seluruhnya terlebih dahulu sebelum diambil satu per satu: Stack mengeluarkan [P4, P3, P2, P1] (P1 menunggu hingga akhir), sedangkan Queue mengeluarkan [P1, P2, P3, P4] dengan waktu tunggu proporsional urutan datang. Latihan: Dari urutan masukan [1, 2, 3, 4], tuliskan urutan keluaran jika seluruh elemen dimasukkan ke Stack terlebih dahulu baru dikeluarkan semua, dibanding ke Queue!</p>
<h4>Batas Cakupan</h4>
<p>Membahas kontrak logis LIFO dan FIFO; representasi memori internal Array/Linked List telah dibahas di Buku 01.</p>
<h4>Keterkaitan</h4>
<p>Menjadi landasan seluruh Bab 2–18 Buku 02 dan melanjutkan taksonomi ADT dari Buku 01. Sumber: Thomas H. Cormen dkk., Introduction to Algorithms, 4th Ed. (2022) §10.1; Robert Sedgewick &amp; Kevin Wayne, Algorithms, 4th Ed. (2011) §1.3.</p>
<h4>Kesalahan umum</h4>
<p>Memilih Stack untuk antrean permintaan layanan pengguna sehingga permintaan pertama berisiko tertahan tanpa batas waktu (starvation).</p>
</details>
<details>
<summary><h3>B. Desain Antarmuka (API) Stack &amp; Queue yang Aman: Sentinel, Optional, vs. Exception Underflow</h3></summary>
<p><strong>Catatan:</strong> Merancang kontrak API yang tahan terhadap kesalahan pemanggilan pada kondisi kosong maupun penuh.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu memilih pola penanganan error API (Exception, Optional/Result, atau Try-Pop) untuk Stack dan Queue.</p>
<h4>Poin bahasan</h4>
<ul><li>Kondisi Underflow terjadi saat pop(), peek(), atau dequeue() dipanggil ketika size == 0</li><li>Tiga gaya API: melempar Exception (Java), mengembalikan tipe Optional/Result (Rust/Go), atau bool try_pop(&amp;out) (C++)</li><li>Hindari mengembalikan nilai sentinel seperti -1 atau NULL jika nilai tersebut bisa menjadi data valid</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>API Contract Safety adalah jaminan antarmuka bahwa kondisi batas (kosong/penuh) dikomunikasikan secara eksplisit tanpa menimbulkan perilaku tak terdefinisi.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pola Result/Try-Pop: bool try_pop(T&amp; out) { if (size == 0) return false; out = top_val; pop_internal(); return true; }. Pola ini menghindari race condition antara is_empty() dan pop() pada kode konkuren.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada aplikasi penghitung suhu yang menyimpan bilangan -100..100, memakai nilai sentinel -1 sebagai tanda Stack kosong menyebabkan pemanggil keliru mengira suhu -1 derajat sebagai Stack kosong. Mengembalikan std::optional&lt;int&gt; (berisi std::nullopt saat kosong) menghilangkan ambiguitas 100%. Latihan: Mengapa pola if (!q.empty()) { x = q.pop(); } di lingkungan multi-utas tetap bisa memicu bug underflow?</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada perancangan kontrak API aplikasi; implementasi tipe monad bahasa fungsional di luar cakupan.</p>
<h4>Keterkaitan</h4>
<p>Menghubungkan kontrak ADT Bab 1.A dengan pengujian kasus tepi Bab 17. Sumber: Michael T. Goodrich dkk., Data Structures and Algorithms in Java, 6th Ed. (2014) §6.1–§6.2; Bjarne Stroustrup, The C++ Programming Language, 4th Ed. (2013) §13.1.</p>
<h4>Kesalahan umum</h4>
<p>Memanggil pop() tanpa memeriksa keadaan kosong atau mengembalikan 0/-1 sebagai penanda kosong ketika angka tersebut adalah data sah.</p>
</details>
<details>
<summary><h3>C. Perbandingan Kinerja Implementasi Array Dinamis, Linked List, dan Circular Buffer untuk Stack/Queue</h3></summary>
<p><strong>Catatan:</strong> Memilih struktur penyimpanan fisik terbaik di balik antarmuka Stack dan Queue sesuai profil latensi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu membandingkan biaya waktu, memori, dan cache locality ketiga backend penyimpanan untuk Stack dan Queue.</p>
<h4>Poin bahasan</h4>
<ul><li>Stack terbaik memakai Dynamic Array: push/pop di ujung belakang O(1) amortisasi dengan lokalitas cache L1 optimal</li><li>Queue dilarang memakai Dynamic Array linear biasa (dequeue O(n)), wajib memakai Circular Buffer atau Chunked Array</li><li>Linked List memberi waktu terburuk O(1) murni tanpa lonjakan resize, tetapi memakan RAM 2×–4× lebih besar</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Backend Selection Trade-Off adalah evaluasi antara kecepatan akses berurutan (array), kepastian waktu terburuk (linked list), dan efisiensi kapasitas tetap (circular buffer).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Perbandingan untuk N = 1.000.000 integer 64-bit: Array Stack = ~8 MB (rata-rata 10 MB dengan cadangan), 0 pointer; Linked Stack = 16 MB + 16 MB header malloc = 32 MB.</p>
<h4>Contoh &amp; latihan</h4>
<p>Dalam pengujian 10 juta operasi push-pop berurutan, Dynamic Array Stack selesai dalam ~18 ms karena seluruh puncak tumpukan berada di cache L1/L2 CPU, sedangkan Linked List Stack memakan ~210 ms (&gt;11× lebih lambat) akibat alokasi/dealokasi heap 10 juta simpul. Latihan: Kapan Linked List Queue tetap layak dipilih dibandingkan Circular Buffer meskipun 4× lebih boros memori?</p>
<h4>Batas Cakupan</h4>
<p>Merangkum implikasi pemilihan backend untuk Stack/Queue; rincian mekanika array/list sudah tuntas di Buku 01.</p>
<h4>Keterkaitan</h4>
<p>Menerapkan temuan empiris Buku 01 ke pemilihan backend Stack dan Queue Bab 1.A. Sumber: Steven S. Skiena, The Algorithm Design Manual, 3rd Ed. (2020) §3.1.3 &amp; §3.2; Michael T. Goodrich dkk., Data Structures and Algorithms in Java, 6th Ed. (2014) §6.1–§6.2.</p>
<h4>Kesalahan umum</h4>
<p>Menggunakan std::vector atau ArrayList untuk Queue dengan memanggil erase(begin()) atau remove(0) yang menurunkan performa dari O(1) ke O(n).</p>
</details>
<details>
<summary><h3>D. Analisis Amortisasi Operasi Stack &amp; Queue (Metode Agregat &amp; Potensial pada Multipop)</h3></summary>
<p><strong>Catatan:</strong> Membuktikan mengapa operasi gabungan seperti Multipop tetap berbiaya rata-rata O(1) per elemen.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menghitung biaya amortisasi deretan operasi push, pop, dan multipop(k) memakai metode agregat dan potensial.</p>
<h4>Poin bahasan</h4>
<ul><li>Operasi multipop(S, k) mengeluarkan min(k, S.size()) elemen sekaligus dalam satu panggilan O(k)</li><li>Meskipun satu panggilan multipop(S, n) memakan waktu O(n), total elemen yang di-pop sepanjang n operasi tidak bisa melebihi total push</li><li>Metode Potensial mendefinisikan Phi(S) = S.size() &gt;= 0 sehingga biaya teramortisasi tiap operasi &lt;= 2</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Amortized Multipop Analysis membuktikan batas atas biaya rata-rata per operasi pada urutan operasi campuran yang mencakup pengosongan massal.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Metode Potensial: Phi(D_i) = jumlah elemen di Stack. Push: c_i = 1, delta_Phi = +1 -&gt; c_hat = 2. Multipop(k') dengan k' = min(k, s): c_i = k', delta_Phi = -k' -&gt; c_hat = k' - k' = 0. Total biaya n operasi &lt;= 2n = O(n).</p>
<h4>Contoh &amp; latihan</h4>
<p>Diberikan 1.000 operasi: 600 kali push, 399 kali pop biasa, dan 1 kali multipop(200). Meskipun multipop(200) memakan 200 langkah sekaligus pada satu titik, total seluruh langkah kerja = 600 + 399 + 200 = 1.199 langkah, atau rata-rata hanya ≈ 1,2 langkah per operasi. Latihan: Tunjukkan bagaimana metode potensial juga membuktikan bahwa Queue berbasis dua Stack (Bab 14.C) memiliki biaya amortisasi O(1)!</p>
<h4>Batas Cakupan</h4>
<p>Membahas analisis agregat dan potensial pada Multipop dan Stack dinamis; teorema amortisasi umum dirujuk dari Cormen.</p>
<h4>Keterkaitan</h4>
<p>Menjadi dasar pembuktian efisiensi Monotonic Stack Bab 6 dan Two-Stack Queue Bab 14.C. Sumber: Thomas H. Cormen dkk., Introduction to Algorithms, 4th Ed. (2022) §16.1–§16.2; Robert Sedgewick &amp; Kevin Wayne, Algorithms, 4th Ed. (2011) §1.4.</p>
<h4>Kesalahan umum</h4>
<p>Mengalikan N jumlah operasi dengan biaya terburuk O(N) dari satu kali multipop lalu menyimpulkan kompleksitas total O(N^2).</p>
</details>
<details>
<summary><h3>E. Batas Cakupan Buku 02 vs. Buku 01 (Array/Deque) dan Buku 05 (Heap/Priority Queue)</h3></summary>
<p><strong>Catatan:</strong> Menjaga fokus Buku 02 pada aplikasi nyata, eksekusi sistem, algoritma graf/parser, dan arsitektur antrean.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu membedakan topik inti Buku 02 terhadap fondasi struktur linear Buku 01 serta implementasi Heap di Buku 05.</p>
<h4>Poin bahasan</h4>
<ul><li>Buku 01 membahas mekanika dasar Array, Linked List, Circular Buffer, dan Deque</li><li>Buku 02 mendalami aplikasi &amp; implementasi sistem Stack dan Queue: Call Stack, Compiler/Parser, Monotonic Stack, BFS/DFS, OS Scheduling, Event Loop, &amp; Concurrency</li><li>Priority Queue hanya dibahas sekilas pada level ADT (Bab 15); implementasi Binary Heap dan Binomial/Fibonacci Heap berada di Buku 05</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Curricular Scope Boundary adalah pemisahan tegas antara mekanika penyimpanan dasar (Buku 01), aplikasi algoritmik dan sistemik Stack/Queue (Buku 02), dan struktur prioritas berbasis pohon (Buku 05).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Peta transisi: butuh akses indeks -&gt; Buku 01; butuh LIFO/FIFO untuk parser, rekursi, BFS, atau pipa pesan -&gt; Buku 02; butuh antrean berprioritas dinamis O(log n) -&gt; Buku 05.</p>
<h4>Contoh &amp; latihan</h4>
<p>Untuk menyelesaikan pencarian jalur terpendek pada graf tanpa bobot dengan 100.000 simpul, BFS Queue (Bab 8 Buku 02) selesai dalam O(V + E). Namun begitu tiap jalan diberi bobot jarak berbeda (misal 1..500 km), antrean FIFO tidak lagi sah dan pengguna wajib memakai Priority Queue berbasis Heap (Buku 05). Latihan: Sebutkan mengapa topik '0-1 BFS menggunakan Deque' tetap dibahas singkat di Bab 9.D Buku 02 sedangkan algoritma Dijkstra penuh dengan Binary Heap dirujuk ke Buku 05!</p>
<h4>Batas Cakupan</h4>
<p>Berperan sebagai peta navigasi kurikulum Buku 02; tidak membahas detail implementasi Binary Heap, Red-Black Tree, atau Hash Table.</p>
<h4>Keterkaitan</h4>
<p>Menghubungkan Buku 01 dengan seluruh bab Buku 02 serta mengantar transisi ke Buku 03 dan Buku 05. Sumber: Michael T. Goodrich dkk., Data Structures and Algorithms in Java, 6th Ed. (2014) §6.1–§6.2, §9.1; Steven S. Skiena, The Algorithm Design Manual, 3rd Ed. (2020) §3.2.</p>
<h4>Kesalahan umum</h4>
<p>Memasukkan pembahasan Heapify atau sift-up/sift-down Binary Heap secara penuh ke dalam buku Stack dan Queue.</p>
</details>
</details>

<details>
<summary><h2>Bab 2: Arsitektur Runtime Call Stack &amp; Eksekusi Prosedur</h2></summary>
<p><strong>Catatan:</strong> Membongkar bagaimana prosesor dan kompiler menggunakan Stack perangkat keras untuk menjalankan pemanggilan fungsi dan rekursi.</p>
<details>
<summary><h3>A. Anatomi Stack Frame (Activation Record): Return Address, Saved Registers, dan Variabel Lokal</h3></summary>
<p><strong>Catatan:</strong> Memahami tata letak data di memori setiap kali sebuah fungsi dipanggil saat program berjalan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu mengidentifikasi komponen utama sebuah Stack Frame (Activation Record) pada arsitektur x86-64/ARM64.</p>
<h4>Poin bahasan</h4>
<ul><li>Setiap pemanggilan fungsi aktif menciptakan satu Stack Frame baru di puncak Call Stack</li><li>Komponen utama: Return Address (alamat instruksi pemanggil), Saved Registers (callee-saved), dan Variabel Lokal fungsi</li><li>Pada x86-64, Call Stack tumbuh ke bawah (dari alamat memori tinggi menuju alamat rendah)</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Stack Frame (Activation Record) adalah blok memori berurutan pada Call Stack yang menyimpan seluruh konteks eksekusi satu pemanggilan prosedur yang sedang aktif.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Jika Stack Pointer %rsp berada di alamat A dan fungsi mengalokasikan L byte variabel lokal plus 8 byte return address: puncak frame baru berada di alamat A - (8 + L).</p>
<h4>Contoh &amp; latihan</h4>
<p>Fungsi main() memanggil hitung(5). CPU mendorong Return Address 0x401120 (8 byte) ke stack; hitung() lalu menggeser %rsp turun 32 byte untuk menyimpan 1 saved register (8 byte) dan 3 variabel int64 lokal (24 byte). Total ukuran frame = 40 byte. Latihan: Jika sebuah fungsi rekursif memiliki frame berukuran 64 byte dan ukuran Call Stack sistem adalah 8 MB (8.388.608 byte), berapa kedalaman rekursi maksimum sebelum terjadi Stack Overflow?</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada model konseptual Stack Frame x86-64; detail ABI spesifik Windows vs. System V tidak dirinci.</p>
<h4>Keterkaitan</h4>
<p>Menjelaskan mekanika fisik di balik Bab 2.B–C dan Bab 3. Sumber: Randal E. Bryant &amp; David R. O'Hallaron, Computer Systems: A Programmer's Perspective, 3rd Ed. (2016) §3.7.1, §3.7.4; Alfred V. Aho dkk., Compilers: Principles, Techniques, and Tools, 2nd Ed. (2006) §7.2.</p>
<h4>Kesalahan umum</h4>
<p>Mengira variabel lokal yang dideklarasikan di dalam fungsi masih aman diakses lewat pointer setelah fungsi tersebut kembali dan frame-nya dilepas.</p>
</details>
<details>
<summary><h3>B. Mekanisme Pemanggilan Fungsi (CALL &amp; RET) serta Pergeseran Stack Pointer</h3></summary>
<p><strong>Catatan:</strong> Melacak langkah demi langkah instruksi mesin saat kontrol program berpindah ke subrutin dan kembali.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menjelaskan urutan perubahan register %rsp dan Instruction Pointer (%rip) saat instruksi CALL dan RET dieksekusi.</p>
<h4>Poin bahasan</h4>
<ul><li>Instruksi CALL target melakukan dua hal atomik: push alamat instruksi berikutnya (%rip) ke stack, lalu lompat ke alamat target</li><li>Di awal fungsi (prolog), %rsp dikurangi untuk menyediakan ruang variabel lokal; di akhir (epilog), %rsp ditambah kembali</li><li>Instruksi RET melakukan pop alamat kembali dari puncak stack langsung ke %rip untuk melanjutkan eksekusi pemanggil</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Control Transfer via Stack adalah mekanisme penyinkronan aliran eksekusi prosedur menggunakan pasangan instruksi CALL (push return address) dan RET (pop return address).</p>
<h4>Rumus &amp; prosedur</h4>
<p>CALL f: %rsp -= 8; Mem[%rsp] = next_ip; %rip = addr(f). RET: %rip = Mem[%rsp]; %rsp += 8.</p>
<h4>Contoh &amp; latihan</h4>
<p>Misal %rsp = 0x7FFF1000 dan instruksi `call foo` berada di 0x400500 (panjang 5 byte, instruksi berikutnya 0x400505). Saat CALL dijalankan, %rsp menjadi 0x7FFF0FF8 dan Mem[0x7FFF0FF8] = 0x400505. Ketika `foo` selesai dan menjalankan RET, %rip kembali ke 0x400505 dan %rsp pulih ke 0x7FFF1000. Latihan: Apa yang terjadi jika sebuah bug buffer overflow pada array lokal menimpa 8 byte Return Address di Stack Frame dengan alamat 0x00000000?</p>
<h4>Batas Cakupan</h4>
<p>Membahas siklus CALL/RET dasar; teknik mitigasi keamanan seperti ASLR atau Stack Canary di luar cakupan.</p>
<h4>Keterkaitan</h4>
<p>Melengkapi anatomi frame Bab 2.A dan mendasari pelacakan crash Bab 2.E. Sumber: Randal E. Bryant &amp; David R. O'Hallaron, Computer Systems: A Programmer's Perspective, 3rd Ed. (2016) §3.7.2; Alfred V. Aho dkk., Compilers: Principles, Techniques, and Tools, 2nd Ed. (2006) §7.2.</p>
<h4>Kesalahan umum</h4>
<p>Mengubah %rsp di dalam kode assembly/unsafe tanpa menyeimbangkan jumlah push dan pop sebelum RET, sehingga CPU melompat ke alamat acak.</p>
</details>
<details>
<summary><h3>C. Pemetaan Memori Rekursi: Kedalaman Tumpukan vs. Risiko Stack Overflow</h3></summary>
<p><strong>Catatan:</strong> Menghubungkan pohon pemanggilan rekursif dengan jejak ruang Call Stack yang sesungguhnya di RAM.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menghitung konsumsi ruang Call Stack maksimum dari fungsi rekursif tunggal maupun bercabang.</p>
<h4>Poin bahasan</h4>
<ul><li>Ruang Call Stack ditentukan oleh kedalaman maksimum (depth) rantai pemanggilan aktif sekaligus, bukan total jumlah panggilan</li><li>Pada rekursi bercabang seperti Fibonacci atau Merge Sort, frame cabang kiri dibebaskan lebih dulu sebelum cabang kanan berjalan</li><li>Batas default stack OS umumnya kecil (1 MB di Windows, 8 MB di Linux, 1.000 frame di Python)</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Recursion Stack Depth ialah jumlah maksimum Stack Frame yang aktif bersamaan pada satu titik waktu selama eksekusi algoritma rekursif.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Memori puncak = max_depth * sizeof(StackFrame). Untuk Merge Sort pada n elemen: total panggilan O(n), tetapi max_depth = ceil(log2 n) + 1 sehingga ruang stack hanya O(log n).</p>
<h4>Contoh &amp; latihan</h4>
<p>Fungsi faktorial(n) rekursif dengan frame 48 byte dipanggil untuk n = 200.000 pada Linux (batas stack 8 MB): total kebutuhan = 200.000 × 48 = 9,6 MB &gt; 8 MB, langsung memicu Segmentation Fault (Stack Overflow). Sebaliknya, Merge Sort pada 1.000.000 elemen hanya mencapai kedalaman 20 frame (20 × 64 = 1.280 byte). Latihan: Mengapa algoritma Quicksort rekursif tanpa optimasi pada input yang sudah terurut dapat memicu Stack Overflow meskipun memiliki kompleksitas ruang rata-rata O(log n)?</p>
<h4>Batas Cakupan</h4>
<p>Membahas analisis kedalaman stack; cara mengubah rekursi menjadi iteratif dibahas tuntas di Bab 3.</p>
<h4>Keterkaitan</h4>
<p>Menghubungkan Bab 2.A–B dengan teknik Tail-Call Optimization Bab 2.D dan konversi iteratif Bab 3. Sumber: Randal E. Bryant &amp; David R. O'Hallaron, Computer Systems: A Programmer's Perspective, 3rd Ed. (2016) §3.7.6; Michael T. Goodrich dkk., Data Structures and Algorithms in Java, 6th Ed. (2014) §5.1–§5.3.</p>
<h4>Kesalahan umum</h4>
<p>Menyamakan total jumlah panggilan rekursif (misal 2^n pada Fibonacci) dengan jumlah Stack Frame yang berada di memori secara bersamaan.</p>
</details>
<details>
<summary><h3>D. Tail-Call Optimization (TCO) dan Cara Kompiler Mengubah Rekursi Ekor Menjadi Loop</h3></summary>
<p><strong>Catatan:</strong> Memahami kapan kompiler dapat menggunakan ulang Stack Frame saat ini sehingga rekursi berjalan dengan ruang O(1).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu membedakan tail recursion sejati dari rekursi non-ekor serta menjelaskan transformasi TCO menjadi instruksi JMP.</p>
<h4>Poin bahasan</h4>
<ul><li>Tail Call terjadi jika pemanggilan fungsi adalah operasi terakhir yang dilakukan sebelum return tanpa komputasi tambahan setelahnya</li><li>Pada `return n * faktorial(n - 1)`, perkalian `* n` masih menunggu setelah panggilan kembali, sehingga BUKAN tail recursion</li><li>Dengan parameter akumulator `faktorial(n - 1, acc * n)`, kompiler menimpa argumen di frame saat ini lalu melompat (JMP) ke awal fungsi: ruang stack O(1)</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Tail-Call Optimization (TCO) ialah optimasi kompiler yang mengganti instruksi CALL diikuti RET dengan satu instruksi JMP menggunakan ulang Stack Frame aktif.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pola Tail-Recursive: f(state) { if (base) return acc; return f(next_state); } -&gt; ditransformasi menjadi while (!base) { state = next_state; } return acc.</p>
<h4>Contoh &amp; latihan</h4>
<p>Menghitung sum(1..500.000) secara rekursif biasa memerlukan 500.000 frame (~24 MB -&gt; Stack Overflow). Dengan mengubah ke bentuk ekor `sum_tail(n, acc)` dan mengaktifkan optimasi `-O2` di C/C++/Scheme, jumlah Stack Frame tetap tepat 1 buah (48 byte) sepanjang 500.000 iterasi! Latihan: Mengapa bahasa seperti Python dan Java secara sengaja tidak mengaktifkan Tail-Call Optimization otomatis pada bytecode standarnya?</p>
<h4>Batas Cakupan</h4>
<p>Membahas konsep TCO dan transformasi akumulator; rincian pass optimasi LLVM/GCC di luar cakupan.</p>
<h4>Keterkaitan</h4>
<p>Menjembatani batas memori Bab 2.C dengan teknik penghilangan rekursi manual pada Bab 3.A. Sumber: Alfred V. Aho dkk., Compilers: Principles, Techniques, and Tools, 2nd Ed. (2006) §7.2; Michael T. Goodrich dkk., Data Structures and Algorithms in Java, 6th Ed. (2014) §5.3.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap fungsi sudah tail-recursive hanya karena panggilan rekursif tertulis di baris terakhir, padahal masih ada operasi `+ 1` atau `* n` di baris `return`.</p>
</details>
<details>
<summary><h3>E. Simulasi Call Stack untuk Profiling dan Stack Trace (Backtrace) Saat Crash</h3></summary>
<p><strong>Catatan:</strong> Memanfaatkan rantai Stack Frame untuk melacak asal panggilan error dan menganalisis bottleneck performa.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu membaca jejak backtrace dari puncak ke dasar stack serta menjelaskan cara kerja sampling profiler.</p>
<h4>Poin bahasan</h4>
<ul><li>Stack Trace (Backtrace) berjalan mundur dari frame puncak (fungsi yang crash) menelusuri Saved Frame Pointer / tabel DWARF hingga main()</li><li>Sampling Profiler menginterupsi program secara periodik (misal tiap 1 ms) dan mencatat seluruh isi Call Stack saat itu</li><li>Fungsi yang paling sering muncul di puncak sampel menandakan hot spot penggunaan CPU</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Stack Unwinding / Backtracing adalah proses penelusuran berurutan seluruh Stack Frame aktif dari posisi kegagalan kembali ke titik masuk program.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Dengan Frame Pointer (%rbp): rbp_prev = Mem[rbp]; ret_addr = Mem[rbp + 8]. Ulangi hingga rbp == 0 untuk memperoleh daftar alamat fungsi pemanggil.</p>
<h4>Contoh &amp; latihan</h4>
<p>Saat program crash dengan stack trace: `#0 parse_int (line 42) -&gt; #1 load_config (line 108) -&gt; #2 main (line 15)`, frame `#0` berada di puncak stack (alamat memori terendah), sedangkan `#2` berada di dasar. Jika sampling profiler mengambil 1.000 sampel dan `hitung_hash` muncul di puncak pada 680 sampel, maka ~68% waktu CPU habis di fungsi tersebut. Latihan: Mengapa mengaktifkan flag kompiler `-fomit-frame-pointer` membuat proses backtracing membutuhkan metadata debug tambahan (.eh_frame/DWARF)?</p>
<h4>Batas Cakupan</h4>
<p>Membahas prinsip pembacaan Call Stack pada debugging dan profiling; format biner DWARF tidak dibahas rinci.</p>
<h4>Keterkaitan</h4>
<p>Menutup Bab 2 dengan pemanfaatan nyata struktur Call Stack Bab 2.A–B. Sumber: Randal E. Bryant &amp; David R. O'Hallaron, Computer Systems: A Programmer's Perspective, 3rd Ed. (2016) §3.7.1; Brendan Gregg, Systems Performance, 2nd Ed. (2020) Bab 5.</p>
<h4>Kesalahan umum</h4>
<p>Membaca urutan stack trace secara terbalik (mengira frame terbawah `main()` adalah lokasi bug crash yang sebenarnya).</p>
</details>
</details>

<details>
<summary><h2>Bab 3: Transformasi Rekursi ke Iterasi Menggunakan Stack Eksplisit</h2></summary>
<p><strong>Catatan:</strong> Menggantikan Call Stack sistem yang terbatas dengan Stack eksplisit di heap agar algoritma dalam tetap aman dan terkendali.</p>
<details>
<summary><h3>A. Pola Umum Konversi Rekursi Tunggal dan Rekursi Ekor ke Loop Berbasis Stack</h3></summary>
<p><strong>Catatan:</strong> Mengubah fungsi rekursif linear menjadi loop while yang efisien dan bebas Stack Overflow.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu mengonversi fungsi rekursi tunggal (sebelum dan sesudah panggilan rekursif) ke bentuk iteratif memakai while atau Stack eksplisit.</p>
<h4>Poin bahasan</h4>
<ul><li>Rekursi ekor murni tidak butuh Stack sama sekali: cukup ganti panggilan rekursif dengan pembaruan variabel dan loop while</li><li>Rekursi tunggal non-ekor (memiliki kerja setelah panggilan rekursif selesai) cukup mendorong konteks lokal ke Stack eksplisit saat turun</li><li>Setelah kondisi dasar tercapai, pop konteks dari Stack satu per satu untuk mengeksekusi fase pasca-panggilan</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Explicit-Stack De-recursion adalah teknik memindahkan penyimpanan variabel lokal dan titik kelanjutan dari Call Stack OS ke dalam struktur Stack buatan di heap.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pola 2-fase: while (cond) { stack.push(state); state = next(state); } while (!stack.empty()) { state = stack.pop(); post_work(state); }.</p>
<h4>Contoh &amp; latihan</h4>
<p>Untuk mencetak biner dari N = 13 secara terbalik tanpa rekursi: fase turun mendorong sisa bagi (13%2=1, 6%2=0, 3%2=1, 1%2=1) ke Stack -&gt; [1, 0, 1, 1]. Fase naik melakukan pop berurutan menghasilkan keluaran '1101' dalam 4 iterasi dengan ruang heap hanya 4 elemen. Latihan: Jika fungsi rekursif hanya menghitung faktorial(n) = n * faktorial(n - 1), mengapa ia bisa diubah menjadi loop O(1) ruang tanpa perlu Stack eksplisit?</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada rekursi linier/tunggal; rekursi bercabang banyak dibahas pada Bab 3.B.</p>
<h4>Keterkaitan</h4>
<p>Menerapkan pemahaman Stack Frame Bab 2.A dan TCO Bab 2.D secara langsung. Sumber: Alfred V. Aho dkk., Compilers: Principles, Techniques, and Tools, 2nd Ed. (2006) §7.2; Robert Sedgewick &amp; Kevin Wayne, Algorithms, 4th Ed. (2011) §1.3.</p>
<h4>Kesalahan umum</h4>
<p>Tetap mengalokasikan Stack eksplisit berukuran O(n) untuk fungsi tail-recursive yang sebenarnya cukup diselesaikan dengan satu loop while beruang O(1).</p>
</details>
<details>
<summary><h3>B. Konversi Rekursi Bercabang (Post-Order &amp; State Machine) dengan Menandai Fase Eksekusi</h3></summary>
<p><strong>Catatan:</strong> Menangani fungsi rekursif yang memanggil dirinya sendiri dua kali atau lebih dengan instruksi sebelum, di tengah, dan sesudah panggilan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menulis mesin status (State Machine) eksplisit dengan tag fase (ENTER / MID / EXIT) di dalam Stack.</p>
<h4>Poin bahasan</h4>
<ul><li>Rekursi bercabang tidak cukup menyimpan argumen saja karena tiap frame harus tahu titik mana yang harus dilanjutkan saat kembali</li><li>Sertakan field `phase` (atau `pc` / program counter) pada setiap struct Frame yang didorong ke Stack eksplisit</li><li>Urutan push terbalik: karena Stack bersifat LIFO, dorong anak/fase yang ingin dieksekusi belakangan lebih dulu</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Program-Counter Stack Simulation adalah metode umum mengonversi sembarang fungsi rekursif menjadi iteratif dengan menyimpan pasangan (argumen, fase_eksekusi) pada setiap entri Stack.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Struct Frame { State arg; int phase; }. Saat pop(): jika phase == 0, dorong ulang (arg, phase=1) lalu dorong anak pertama (child1, phase=0); jika phase == 1, kerjakan aksi tengah, dorong (arg, phase=2) lalu dorong anak kedua; jika phase == 2, kerjakan aksi akhir.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada menara Hanoi(n=2, A-&gt;C via B): dorong (2, A, C, B, phase=0). Saat pop phase=0, dorong (2, phase=1) dan (1, A, B, C, phase=0). Langkah berikutnya mencetak pindah cakram 1 (A-&gt;B), kembali ke (2, phase=1) mencetak pindah cakram 2 (A-&gt;C), lalu menjalankan (1, B-&gt;C). Total 3 langkah perpindahan identik dengan versi rekursif. Latihan: Mengapa dalam simulasi Stack untuk dua panggilan rekursif berurutan (call1 lalu call2), frame call2 harus di-push sebelum frame call1 jika memakai pola tanpa phase?</p>
<h4>Batas Cakupan</h4>
<p>Membahas mekanisme umum konversi rekursi bercabang; traversal pohon biner spesifik (In-Order/Post-Order) dirujuk ke buku struktur pohon.</p>
<h4>Keterkaitan</h4>
<p>Menggeneralisasi Bab 3.A dan menjadi fondasi perilaku DFS iteratif pada Bab 10.C. Sumber: Michael T. Goodrich dkk., Data Structures and Algorithms in Java, 6th Ed. (2014) §5.2–§5.3; Steven S. Skiena, The Algorithm Design Manual, 3rd Ed. (2020) §3.2.</p>
<h4>Kesalahan umum</h4>
<p>Menulis push(call1) lalu push(call2) sehingga call2 justru dieksekusi lebih dulu akibat sifat LIFO Stack.</p>
</details>
<details>
<summary><h3>C. Simulasi Quicksort Iteratif dan Pemilihan Sub-Rentang Lebih Kecil Terlebih Dahulu</h3></summary>
<p><strong>Catatan:</strong> Menjamin pemakaian ruang Stack Quicksort selalu terikat O(log n) bahkan pada kasus terburuk partisi timpang.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu mengimplementasikan Quicksort iteratif dengan aturan mendorong partisi lebih besar ke Stack dan memproses partisi lebih kecil segera.</p>
<h4>Poin bahasan</h4>
<ul><li>Quicksort iteratif menyimpan pasangan batas indeks (low, high) pada Stack eksplisit</li><li>Setelah partisi di indeks pivot p, selalu proses sub-array yang lebih pendek lebih dulu (atau dorong yang lebih panjang ke Stack, yang lebih pendek di loop berikutnya)</li><li>Karena ukuran sub-array yang didorong selalu &gt;= setengah atau sisi pendek &lt;= n/2, kedalaman Stack dijamin &lt;= floor(log2 n)</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Bounded-Stack Iterative Quicksort adalah varian Quicksort tanpa rekursi yang membatasi tinggi Stack maksimum sebesar O(log n) pada semua kemungkinan masukan.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Setelah p = partition(A, lo, hi): jika (p - lo &lt; hi - p) { stack.push(p + 1, hi); hi = p - 1; } else { stack.push(lo, p - 1); lo = p + 1; }.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada array 1.000.000 elemen yang sudah terurut dengan pivot buruk (selalu di indeks 0): tanpa trik ini, Stack tumbuh hingga 1.000.000 entri (~16 MB). Dengan aturan mendorong sisi besar (1..999.999) dan memproses sisi kecil (panjang 0) langsung di iterasi berikutnya, tinggi Stack tidak pernah melebihi 1 entri! Latihan: Buktikan secara singkat mengapa tinggi Stack pada Quicksort iteratif dengan aturan sisi-kecil-dulu tidak pernah melebihi log2(n)!</p>
<h4>Batas Cakupan</h4>
<p>Membahas manajemen Stack pada Quicksort; analisis pemilihan pivot acak atau median-of-three dibahas di buku pengurutan.</p>
<h4>Keterkaitan</h4>
<p>Menerapkan teknik penghematan ruang Stack Bab 2.C dan Bab 3.A pada algoritma bagi-dan-kuasai. Sumber: Robert Sedgewick &amp; Kevin Wayne, Algorithms, 4th Ed. (2011) §2.3 &amp; §1.3; Thomas H. Cormen dkk., Introduction to Algorithms, 4th Ed. (2022) §7.1.</p>
<h4>Kesalahan umum</h4>
<p>Mendorong kedua rentang (lo, p-1) dan (p+1, hi) ke Stack dalam urutan tetap tanpa membandingkan panjangnya, sehingga tetap berisiko ruang O(n) pada input terurut.</p>
</details>
<details>
<summary><h3>D. Mengapa Heap-Allocated Stack Lebih Aman daripada Call Stack OS untuk Kedalaman &gt; 10^5</h3></summary>
<p><strong>Catatan:</strong> Membandingkan keandalan aplikasi saat memproses data masukan berskala jutaan elemen yang berantai dalam.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menghitung selisih ketahanan memori antara Call Stack sistem dan std::vector/ArrayList Stack di heap.</p>
<h4>Poin bahasan</h4>
<ul><li>Call Stack OS ukurannya statis dan keras (biasanya 1–8 MB); melebihinya langsung mematikan seluruh proses tanpa ampun</li><li>Stack eksplisit di heap (misal std::vector&lt;State&gt;) dapat tumbuh dinamis hingga gigabyte sesuai RAM yang tersedia</li><li>Ukuran tiap elemen Frame eksplisit jauh lebih kecil (misal 8–16 byte) dibanding Stack Frame CPU (48–128 byte) karena tidak menyimpan register/return address</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Heap-Backed Explicit Stack ialah penumpukan konteks eksekusi di wilayah heap untuk menembus batas keras ukuran Call Stack sistem operasi.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Kapasitas kedalaman maks = Ukuran_Memori / Ukuran_Frame. Pada Linux (8 MB stack) dengan frame CPU 64 byte: maks ~131.072 kedalaman. Di heap 1 GB dengan frame eksplisit 16 byte: maks ~67.108.864 kedalaman (&gt;500× lebih dalam).</p>
<h4>Contoh &amp; latihan</h4>
<p>Saat memproses graf rantai lurus sepanjang 500.000 simpul: DFS rekursif membutuhkan 500.000 × 64 byte = 32 MB di Call Stack dan langsung crash di Linux (8 MB) maupun Python (batas 1.000). DFS iteratif memakai Stack array int32 di heap hanya memakan 500.000 × 4 byte = 2 MB dan selesai mulus dalam 4 ms. Latihan: Selain bebas Stack Overflow, sebutkan satu keuntungan lain dari pemakaian Stack eksplisit berbasis Array di heap saat menyimpan hanya indeks integer!</p>
<h4>Batas Cakupan</h4>
<p>Membahas batas keamanan memori aplikasi; konfigurasi ulimit sistem operasi hanya disinggung sebagai pembanding.</p>
<h4>Keterkaitan</h4>
<p>Melanjutkan Bab 2.C dan menjelaskan mengapa sistem produksi wajib memakai Stack eksplisit untuk DFS Bab 10. Sumber: Randal E. Bryant &amp; David R. O'Hallaron, Computer Systems: A Programmer's Perspective, 3rd Ed. (2016) §3.7.6; Steven S. Skiena, The Algorithm Design Manual, 3rd Ed. (2020) §3.2.</p>
<h4>Kesalahan umum</h4>
<p>Mengandalkan rekursi bawaan pada input graf/pohon dari pengguna (untrusted input) yang bisa berbentuk rantai panjang pemicu crash DoS.</p>
</details>
<details>
<summary><h3>E. Pola Backtracking Iteratif (N-Queens / Kombinasi) Menggunakan State Stack</h3></summary>
<p><strong>Catatan:</strong> Mengimplementasikan penjelajahan ruang solusi bercabang dengan mekanisme mundur (backtrack) tanpa fungsi rekursif.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu merancang Stack posisi pilihan untuk menjalankan backtracking iteratif pada masalah kombinasi atau N-Queens.</p>
<h4>Poin bahasan</h4>
<ul><li>Setiap level keputusan diwakili oleh satu entri di Stack yang mencatat pilihan saat ini pada level tersebut</li><li>Maju ke level berikutnya = push pilihan awal (indeks 0); gagal / buntu = pop level puncak dan naikkan pilihan pada level sebelumnya</li><li>Pola ini memudahkan jeda (pause/resume) pencarian atau pembatasan jumlah langkah di mesin game</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Iterative Backtracking Stack adalah representasi eksplisit pohon keputusan di mana indeks puncak Stack selalu menunjukkan kedalaman langkah saat ini dan nilainya menunjukkan cabang yang sedang dicoba.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Inisialisasi stack = [0]. Selama !stack.empty(): jika pilihan di puncak valid dan lengkap -&gt; catat solusi lalu maju/mundur; jika pilihan &gt;= batas -&gt; pop() (mundur) dan naikkan pilihan puncak baru += 1; jika valid -&gt; dorong level baru stack.push(0).</p>
<h4>Contoh &amp; latihan</h4>
<p>Membangkitkan seluruh kombinasi 2 elemen dari himpunan {A, B, C} (indeks 0, 1, 2): stack mulai [0] -&gt; dorong [0, 1] -&gt; solusi (A,B)! Naikkan puncak -&gt; [0, 2] -&gt; solusi (A,C)! Naikkan puncak -&gt; 3 (habis) -&gt; pop() ke [0], naikkan menjadi [1] -&gt; dorong [1, 2] -&gt; solusi (B,C)! Total 3 solusi ditemukan secara iteratif. Latihan: Apa keunggulan Backtracking Iteratif dengan Stack eksplisit jika sebuah game catur atau teka-teki hanya boleh berpikir maksimal 16 milidetik per frame?</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada pola dasar backtracking iteratif; optimasi pemangkasan simetri atau bitmasking lanjutan dibahas di buku strategi algoritma.</p>
<h4>Keterkaitan</h4>
<p>Menutup Bab 3 dengan aplikasi State Stack tingkat lanjut dan berhubungan dengan DFS Iteratif Bab 10. Sumber: Steven S. Skiena, The Algorithm Design Manual, 3rd Ed. (2020) §9.1; Robert Sedgewick &amp; Kevin Wayne, Algorithms, 4th Ed. (2011) §1.3.</p>
<h4>Kesalahan umum</h4>
<p>Lupa membersihkan efek samping (unmark array visited/kolom terpakai) ketika melakukan pop() mundur pada Stack backtracking.</p>
</details>
</details>

<details>
<summary><h2>Bab 4: Evaluasi Ekspresi Aritmetika: Notasi Infiks, Prefiks, &amp; Postfiks</h2></summary>
<p><strong>Catatan:</strong> Menggunakan Stack untuk mengurai dan menghitung ekspresi matematika bertingkat tanpa ambiguitas.</p>
<details>
<summary><h3>A. Ambiguitas Notasi Infiks (Presedensi &amp; Asosiatif) vs. Bebas Kurung pada Prefiks &amp; Postfiks</h3></summary>
<p><strong>Catatan:</strong> Memahami alasan mengapa komputer lebih menyukai notasi Postfiks (RPN) dibandingkan notasi Infiks manusia.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu mengonversi ekspresi Infiks sederhana ke bentuk Prefiks dan Postfiks serta menjelaskan sifat bebas kurung.</p>
<h4>Poin bahasan</h4>
<ul><li>Infiks (A + B * C) menuntut aturan presedensi (* lebih tinggi dari +), asosiatif (kiri-ke-kanan vs kanan-ke-kiri), dan tanda kurung</li><li>Postfiks / Reverse Polish Notation (A B C * +) menaruh operator tepat setelah kedua operannya tanpa butuh kurung sama sekali</li><li>Prefiks / Polish Notation (+ A * B C) menaruh operator sebelum operan; keduanya dievaluasi dalam satu kali sapuan O(n)</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Notasi Postfiks (RPN) adalah cara penulisan ekspresi matematika di mana setiap operator mengikuti operan-operannya secara langsung sehingga urutan evaluasi bersifat tunggal dan bebas kurung.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Transformasi dasar: (A op B) -&gt; Postfiks: A B op; Prefiks: op A B. Untuk (A + B) * C -&gt; Postfiks: A B + C *; Prefiks: * + A B C.</p>
<h4>Contoh &amp; latihan</h4>
<p>Ekspresi Infiks `(3 + 4) * (5 - 2)` membutuhkan dua pasang kurung untuk memaksa penjumlahan dan pengurangan dikerjakan sebelum perkalian. Dalam Postfiks, penulisannya cukup `3 4 + 5 2 - *` (7 token, 0 kurung) dan tetap menghasilkan `(7) * (3) = 21` secara unik. Latihan: Ubahlah ekspresi Infiks `A + B * C - D / E` ke dalam notasi Postfiks dan Prefiks!</p>
<h4>Batas Cakupan</h4>
<p>Membahas perbandingan ketiga notasi untuk ekspresi aritmetika/logika dasar; pembuktian tata bahasa bebas konteks dibahas di teori otomata.</p>
<h4>Keterkaitan</h4>
<p>Menjadi pengantar langsung bagi evaluator Postfiks Bab 4.B dan algoritma Shunting-Yard Bab 4.C. Sumber: Michael T. Goodrich dkk., Data Structures and Algorithms in Java, 6th Ed. (2014) §6.1; Robert Sedgewick &amp; Kevin Wayne, Algorithms, 4th Ed. (2011) §1.3.</p>
<h4>Kesalahan umum</h4>
<p>Mengevaluasi `A + B * C` dari kiri ke kanan tanpa memperhatikan presedensi sehingga menghasilkan `(A + B) * C`.</p>
</details>
<details>
<summary><h3>B. Algoritma Evaluasi Ekspresi Postfiks (Reverse Polish Notation) dalam O(n) dengan Satu Stack</h3></summary>
<p><strong>Catatan:</strong> Menghitung nilai ekspresi Postfiks secara linear hanya dengan satu tumpukan operan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu mengimplementasikan evaluator RPN dan melacak isi Stack untuk ekspresi multi-operator.</p>
<h4>Poin bahasan</h4>
<ul><li>Baca token dari kiri ke kanan: jika operan (angka), push ke Stack</li><li>Jika operator biner `op`: pop `rhs` (operan kanan) terlebih dahulu, lalu pop `lhs` (operan kiri), hitung `lhs op rhs`, lalu push hasil</li><li>Di akhir pemindaian, tepat 1 nilai tersisa di Stack sebagai hasil akhir; kompleksitas O(n) waktu dan O(n) ruang</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>RPN Stack Evaluation adalah evaluasi satu-lintasan dari kiri ke kanan yang menggunakan satu Stack nilai untuk menyimpan hasil sementara sub-ekspresi.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk setiap token t: jika angka -&gt; S.push(val(t)); jika operator op -&gt; b = S.pop(); a = S.pop(); S.push(apply(op, a, b)). Urutan `a` (pop kedua) dan `b` (pop pertama) krusial untuk `-` dan `/`.</p>
<h4>Contoh &amp; latihan</h4>
<p>Evaluasi `8 2 / 3 - 4 2 * +`: baca 8, 2 -&gt; Stack [8, 2]; ketemu `/` -&gt; b=2, a=8, 8/2=4 -&gt; [4]; baca 3 -&gt; [4, 3]; ketemu `-` -&gt; 4-3=1 -&gt; [1]; baca 4, 2 -&gt; [1, 4, 2]; ketemu `*` -&gt; 4*2=8 -&gt; [1, 8]; ketemu `+` -&gt; 1+8=9 -&gt; [9]. Hasil = 9. Latihan: Lacak isi Stack langkah demi langkah untuk ekspresi Postfiks `5 1 2 + 4 * + 3 -`!</p>
<h4>Batas Cakupan</h4>
<p>Membahas evaluasi operator biner; penanganan operator uner dan error sintaks dibahas pada Bab 4.E.</p>
<h4>Keterkaitan</h4>
<p>Menerapkan notasi Bab 4.A dan mendasari cara kerja Virtual Machine Bab 5.C. Sumber: Robert Sedgewick &amp; Kevin Wayne, Algorithms, 4th Ed. (2011) §1.3; Thomas H. Cormen dkk., Introduction to Algorithms, 4th Ed. (2022) §10.1.</p>
<h4>Kesalahan umum</h4>
<p>Menukar urutan operan saat pop untuk pengurangan dan pembagian (`b - a` alih-alih `a - b`), sehingga `8 2 /` keliru dihitung menjadi `2 / 8 = 0,25`.</p>
</details>
<details>
<summary><h3>C. Algoritma Shunting-Yard (Edsger Dijkstra) untuk Mengubah Infiks ke Postfiks</h3></summary>
<p><strong>Catatan:</strong> Mengonversi ekspresi matematika bertanda kurung menjadi antrean Postfiks dalam satu kali pemindaian.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menjalankan algoritma Shunting-Yard dengan Stack operator dan Queue keluaran.</p>
<h4>Poin bahasan</h4>
<ul><li>Operan langsung masuk ke Output Queue; operator sementara ditahan di Operator Stack</li><li>Sebelum mendorong operator `op1`, pop semua operator `op2` di puncak Stack yang memiliki presedensi lebih tinggi (atau sama jika `op1` asosiatif kiri) ke Output</li><li>Kurung buka `(` didorong ke Stack; kurung tutup `)` mem-pop operator ke Output hingga bertemu `(` lalu membuang keduanya</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Shunting-Yard Algorithm (Dijkstra, 1961) ialah algoritma berbasis satu Operator Stack dan satu Output Queue untuk mengubah ekspresi Infiks menjadi Postfiks dalam O(n).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Jika token adalah op1: while !S.empty() &amp;&amp; S.top() != '(' &amp;&amp; (prec(S.top()) &gt; prec(op1) || (prec(S.top()) == prec(op1) &amp;&amp; is_left_assoc(op1))): out.enqueue(S.pop()); S.push(op1).</p>
<h4>Contoh &amp; latihan</h4>
<p>Konversi `3 + 4 * 2 / (1 - 5)`: `3`-&gt;out; `+`-&gt;S:[+]; `4`-&gt;out; `*` (prec 2 &gt; + prec 1)-&gt;S:[+,*]; `2`-&gt;out; `/` (prec 2 == * kiri)-&gt;pop `*` ke out, S:[+,/]; `(`-&gt;S:[+,/,(]; `1`-&gt;out; `-`-&gt;S:[+,/,(,-]; `5`-&gt;out; `)`-&gt;pop `-`, buang `(`; akhir-&gt;pop `/`, `+`. Hasil: `3 4 2 * 1 5 - / +`. Latihan: Mengapa tanda kurung buka `(` diperlakukan memiliki presedensi terendah saat sudah berada di dalam Operator Stack, namun langsung di-push tanpa mem-pop apa pun saat dibaca?</p>
<h4>Batas Cakupan</h4>
<p>Membahas konversi Infiks ke Postfiks; konversi langsung ke AST dibahas pada Bab 5.D.</p>
<h4>Keterkaitan</h4>
<p>Menghubungkan Bab 4.A dan 4.B menjadi pipa lengkap konversi-lalu-evaluasi. Sumber: Robert Sedgewick &amp; Kevin Wayne, Algorithms, 4th Ed. (2011) §1.3; Alfred V. Aho dkk., Compilers: Principles, Techniques, and Tools, 2nd Ed. (2006) §2.5.</p>
<h4>Kesalahan umum</h4>
<p>Menyetel asosiatif kiri pada operator pangkat `^` atau lupa mengecek `S.top() != '('` saat mem-pop operator.</p>
</details>
<details>
<summary><h3>D. Algoritma Dua Stack Dijkstra untuk Evaluasi Langsung Ekspresi Infiks Berkurung Penuh</h3></summary>
<p><strong>Catatan:</strong> Mengevaluasi ekspresi Infiks secara langsung tanpa tahap perantara Postfiks memakai sepasang Stack.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu mensimulasikan Dijkstra's Two-Stack Algorithm (Operator Stack + Value Stack) pada ekspresi berkurung.</p>
<h4>Poin bahasan</h4>
<ul><li>Gunakan dua Stack terpisah: Value Stack untuk menyimpan angka, dan Operator Stack untuk menyimpan operator</li><li>Abaikan kurung buka `(` (atau jadikan penanda batas), dorong angka ke Value Stack, dan dorong operator ke Operator Stack</li><li>Setiap bertemu kurung tutup `)`, pop 1 operator dan 2 angka dari kedua Stack, hitung, lalu dorong hasil kembali ke Value Stack</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Dijkstra's Two-Stack Algorithm mengevaluasi ekspresi Infiks berkurung penuh (fully parenthesized) dalam satu lintasan O(n) dengan menunda operasi di Operator Stack hingga kurung penutupnya tiba.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk ekspresi umum tanpa kurung penuh, perluasan aturan dilakukan dengan mengeksekusi pop-dan-hitung setiap kali operator baru berpresedensi &lt;= puncak Operator Stack (sama seperti inti Shunting-Yard).</p>
<h4>Contoh &amp; latihan</h4>
<p>Evaluasi `( 1 + ( ( 2 + 3 ) * ( 4 * 5 ) ) )`: hingga `3 )` pertama, Val=[1, 2, 3], Op=[+, *, +]. Ketemu `)` -&gt; pop `+`, 3, 2 -&gt; 2+3=5 -&gt; Val=[1, 5]. Lanjut hingga `)` setelah 5 -&gt; Val=[1, 5, 4, 5], Op=[+, *, *] -&gt; pop `*`, 5, 4 -&gt; 20 -&gt; Val=[1, 5, 20]. Ketemu `)` -&gt; 5*20=100 -&gt; Val=[1, 100]. Ketemu `)` akhir -&gt; 1+100=101. Latihan: Bagaimana cara memodifikasi Algoritma Dua Stack Dijkstra agar bisa mengevaluasi `1 + 2 * 3` meskipun tidak memakai tanda kurung penuh?</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada evaluasi ekspresi aritmetika dasar; fungsi multi-argumen `max(a, b)` memerlukan pelacakan koma dan argumen di Stack.</p>
<h4>Keterkaitan</h4>
<p>Menjadi padanan langsung Bab 4.C dengan menggabungkan Queue output dan evaluator Bab 4.B sekaligus. Sumber: Robert Sedgewick &amp; Kevin Wayne, Algorithms, 4th Ed. (2011) §1.3; Michael T. Goodrich dkk., Data Structures and Algorithms in Java, 6th Ed. (2014) §6.1.</p>
<h4>Kesalahan umum</h4>
<p>Mengabaikan `(` pada ekspresi yang tidak berkurung penuh tanpa menambahkan pemeriksaan presedensi, sehingga hasil perkalian dan penjumlahan tertukar.</p>
</details>
<details>
<summary><h3>E. Penanganan Operator Uner (Negasi -x), Asosiatif Kanan (^), dan Validasi Kesalahan Sintaks</h3></summary>
<p><strong>Catatan:</strong> Memperkuat evaluator ekspresi agar tahan terhadap input nyata seperti `-3 + 2^-1` dan ekspresi cacat.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu membedakan minus uner dari minus biner pada tahap tokenisasi/parsing dan mendeteksi ekspresi tidak valid.</p>
<h4>Poin bahasan</h4>
<ul><li>Tanda `-` bersifat Uner jika muncul di awal ekspresi, setelah `(`, atau tepat setelah operator lain (misal `5 * -2`)</li><li>Operator pangkat `^` bersifat asosiatif kanan: `2 ^ 3 ^ 2` berarti `2 ^ (3 ^ 2) = 512`, bukan `(2 ^ 3) ^ 2 = 64`</li><li>Validasi sintaks: deteksi kurung tak seimbang, operator berurutan ilegal (`3 + * 4`), atau Stack kosong saat pop</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Context-Aware Operator Disambiguation adalah pembedaan peran token bermakna ganda (seperti `-` uner vs biner) berdasarkan token tepat sebelumnya (state prev_token).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Token `-` adalah UNARY_MINUS jika `prev_token` adalah NONE, LPAREN, atau OPERATOR. Untuk asosiatif kanan pada Shunting-Yard: pop `op2` hanya jika `prec(op2) &gt; prec(op1)` (ketat, bukan &gt;=).</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada `2 ^ 3 ^ 2`: karena `^` asosiatif kanan, saat membaca `^` kedua, puncak Stack berisi `^` pertama dengan presedensi sama. Aturan ketat `&gt;` tidak mem-pop `^` pertama, sehingga keduanya masuk Stack dan `3 ^ 2 = 9` dievaluasi lebih dulu, lalu `2 ^ 9 = 512`. Latihan: Tentukan mana tanda `-` yang merupakan operator uner dan mana yang biner pada ekspresi `-5 - (-3 * -2)`!</p>
<h4>Batas Cakupan</h4>
<p>Membahas tokenisasi konteks sederhana untuk kalkulator; parser ekspresi reguler penuh dibahas di teori kompilator.</p>
<h4>Keterkaitan</h4>
<p>Menutup Bab 4 dan menjadi bekal utama Studi Kasus Kalkulator Ilmiah pada Bab 18.A. Sumber: Alfred V. Aho dkk., Compilers: Principles, Techniques, and Tools, 2nd Ed. (2006) §2.5; Robert Sedgewick &amp; Kevin Wayne, Algorithms, 4th Ed. (2011) §1.3.</p>
<h4>Kesalahan umum</h4>
<p>Memperlakukan semua tanda `-` sebagai operator biner sehingga ekspresi `-5 + 3` langsung gagal dengan error Stack Underflow.</p>
</details>
</details>

<details>
<summary><h2>Bab 5: Aplikasi Stack pada Kompiler, Parser, &amp; Mesin Virtual</h2></summary>
<p><strong>Catatan:</strong> Melihat bagaimana Stack menjadi mesin penggerak utama dalam analisis sintaks bahasa pemrograman dan eksekusi bytecode.</p>
<details>
<summary><h3>A. Validasi Kurung Bertingkat (Balanced Delimiters) dan Pencocokan Tag HTML/XML</h3></summary>
<p><strong>Catatan:</strong> Memverifikasi struktur bersarang yang sah pada kode sumber dan dokumen markup dalam satu lintasan O(n).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu mengimplementasikan validator pembatas bersarang multi-jenis dan melaporkan posisi baris/kolom kesalahan.</p>
<h4>Poin bahasan</h4>
<ul><li>Setiap pembuka `(`, `[`, `{`, atau `&lt;tag&gt;` didorong ke Stack; setiap penutup harus cocok tepat dengan puncak Stack</li><li>Jika Stack kosong saat bertemu penutup, atau jenis penutup tak cocok dengan puncak, struktur langsung ditolak</li><li>Setelah seluruh teks terbaca, struktur sah hanya jika Stack benar-benar kosong</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Balanced Delimiter Matching adalah pengecekan bahasa bebas konteks sederhana untuk memastikan setiap pembuka berpasangan secara bersarang sempurna (LIFO) dengan penutupnya.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Simpan pasangan `(simbol_buka, nomor_baris)` di Stack. Saat bertemu penutup `c`: if S.empty() || !match(S.pop().sym, c) -&gt; laporkan mismatch pada posisi saat ini. Di akhir: if !S.empty() -&gt; laporkan unclosed delimiter dari S.top().</p>
<h4>Contoh &amp; latihan</h4>
<p>Memeriksa `&lt;div&gt;&lt;p&gt;&lt;b&gt;Teks&lt;/p&gt;&lt;/b&gt;&lt;/div&gt;`: Stack menjadi `[div, p, b]`. Saat bertemu `&lt;/p&gt;`, puncak Stack adalah `b` (tidak cocok dengan `p`!), sehingga parser segera melaporkan error: 'Mengharapkan `&lt;/b&gt;` sebelum `&lt;/p&gt;`'. Latihan: Mengapa ekspresi `([)]` tetap memiliki jumlah kurung buka dan tutup yang sama (masing-masing 1), namun gagal pada validasi Stack?</p>
<h4>Batas Cakupan</h4>
<p>Membahas pencocokan pembatas dan tag berpasangan; komentar string literal atau tag self-closing (`&lt;br/&gt;`) perlu status lexer dasar.</p>
<h4>Keterkaitan</h4>
<p>Mengembangkan konsep Stack Bab 1.A menuju Shift-Reduce Parsing pada Bab 5.B. Sumber: Michael T. Goodrich dkk., Data Structures and Algorithms in Java, 6th Ed. (2014) §6.1; Alfred V. Aho dkk., Compilers: Principles, Techniques, and Tools, 2nd Ed. (2006) §4.1.</p>
<h4>Kesalahan umum</h4>
<p>Hanya memakai satu variabel penghitung `count++` dan `count--` tanpa Stack, yang gagal membedakan jenis kurung seperti `([)]`.</p>
</details>
<details>
<summary><h3>B. Shift-Reduce Parsing (Bottom-Up Parser) Menggunakan Stack Simbol dan Tabel Aksi</h3></summary>
<p><strong>Catatan:</strong> Memahami cara kerja parser LR di balik kompiler modern dalam mereduksi aliran token menjadi simbol akar tata bahasa.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu melacak empat aksi dasar Shift-Reduce Parser (Shift, Reduce, Accept, Error) pada sebuah Parse Stack.</p>
<h4>Poin bahasan</h4>
<ul><li>Shift: memindahkan 1 token berikutnya dari input buffer ke puncak Parse Stack</li><li>Reduce: mengganti deretan simbol di puncak Stack yang cocok dengan sisi kanan aturan produksi (`A -&gt; beta`) menjadi simbol non-terminal `A`</li><li>Accept: input habis dan Stack hanya berisi simbol awal `S`; Error: tidak ada aksi sah pada tabel</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Shift-Reduce Parsing adalah teknik penguraian sintaks dari bawah ke atas (bottom-up) menggunakan satu Stack untuk menemukan handle (pola produksi) dan mereduksinya menjadi pohon sintaks.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Konfigurasi parser: `(Stack | Sisa Input)`. Aksi ditentukan oleh pasangan `(State_Puncak_Stack, Token_Lookahead)`. Kompleksitas waktu = O(n) untuk tata bahasa deterministik LR.</p>
<h4>Contoh &amp; latihan</h4>
<p>Dengan tata bahasa `E -&gt; E + T | T`, `T -&gt; id`: input `id + id`. Langkah: `($ | id + id $)` -&gt; Shift `id` -&gt; `($ id | + id $)` -&gt; Reduce `T -&gt; id` -&gt; `($ T | + id $)` -&gt; Reduce `E -&gt; T` -&gt; `($ E | + id $)` -&gt; Shift `+` -&gt; Shift `id` -&gt; Reduce `T -&gt; id` -&gt; `($ E + T | $)` -&gt; Reduce `E -&gt; E + T` -&gt; `($ E | $)` -&gt; Accept! Latihan: Apa yang dimaksud dengan 'Shift-Reduce Conflict' pada Parse Stack dan bagaimana biasanya ia muncul pada pernyataan `if-else` bersarang?</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada mekanisme kerja Stack Shift-Reduce; algoritma konstruksi tabel LR(1)/LALR secara lengkap dibahas di buku kompilator.</p>
<h4>Keterkaitan</h4>
<p>Memperluas validasi bersarang Bab 5.A menjadi pengurai tata bahasa lengkap dan terkait pembentukan AST Bab 5.D. Sumber: Alfred V. Aho dkk., Compilers: Principles, Techniques, and Tools, 2nd Ed. (2006) §4.5; Steven S. Skiena, The Algorithm Design Manual, 3rd Ed. (2020) §3.2.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap urutan reduksi selalu terjadi begitu satu token masuk tanpa melihat token berikutnya (lookahead) sehingga terjebak reduksi prematur.</p>
</details>
<details>
<summary><h3>C. Arsitektur Stack-Based Virtual Machine (JVM Bytecode / WebAssembly): Operand Stack &amp; Frame</h3></summary>
<p><strong>Catatan:</strong> Mengenal mesin virtual berbasis tumpukan yang mengeksekusi instruksi padat tanpa menyebutkan nomor register.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu melacak perubahan Operand Stack dan Local Variable Array saat mengeksekusi instruksi bytecode seperti `ILOAD`, `IADD`, dan `ISTORE`.</p>
<h4>Poin bahasan</h4>
<ul><li>Mesin berbasis Stack (JVM, Python VM, WebAssembly) memakai Operand Stack sebagai tempat seluruh perhitungan aritmetika dan argumen</li><li>Instruksi sangat ringkas (1 byte opcode) karena operan implisit diambil dari puncak Operand Stack</li><li>Setiap pemanggilan method menciptakan Frame baru berisi Local Variables + Operand Stack miliknya sendiri</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Stack-Based Virtual Machine ialah arsitektur mesin abstrak yang menggantikan register umum dengan Operand Stack LIFO untuk menerima masukan dan menyimpan keluaran instruksi.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Ekspresi `c = a + b * 2`: bytecode = `ILOAD a; ILOAD b; ICONST_2; IMUL; IADD; ISTORE c`. Kedalaman maksimum Operand Stack dihitung statis saat kompilasi.</p>
<h4>Contoh &amp; latihan</h4>
<p>Untuk `a = 5, b = 3`: `ILOAD a` -&gt; [5]; `ILOAD b` -&gt; [5, 3]; `ICONST_2` -&gt; [5, 3, 2]; `IMUL` (pop 2, 3 -&gt; push 6) -&gt; [5, 6]; `IADD` (pop 6, 5 -&gt; push 11) -&gt; [11]; `ISTORE c` (pop 11 ke slot `c`) -&gt; []. Total hanya 6 instruksi pendek. Latihan: Mengapa arsitektur Stack-Based VM seperti WebAssembly dan JVM menghasilkan ukuran file bytecode lebih kecil daripada arsitektur Register-Based VM?</p>
<h4>Batas Cakupan</h4>
<p>Membahas eksekusi Operand Stack tingkat konseptual; optimasi kompilasi JIT ke register mesin fisik di luar cakupan.</p>
<h4>Keterkaitan</h4>
<p>Menggabungkan konsep Call Stack Bab 2.A dan evaluator RPN Bab 4.B dalam satu arsitektur mesin virtual. Sumber: Alfred V. Aho dkk., Compilers: Principles, Techniques, and Tools, 2nd Ed. (2006) §7.2 &amp; §8.1; Randal E. Bryant &amp; David R. O'Hallaron, Computer Systems: A Programmer's Perspective, 3rd Ed. (2016) §3.7.</p>
<h4>Kesalahan umum</h4>
<p>Membiarkan isi Operand Stack tidak seimbang antar-cabang `if/else`, yang langsung ditolak oleh Bytecode Verifier sebelum program dijalankan.</p>
</details>
<details>
<summary><h3>D. Membangun Abstract Syntax Tree (AST) dari Aliran Token Menggunakan Operator Precedence Stack</h3></summary>
<p><strong>Catatan:</strong> Mengubah ekspresi datar menjadi struktur pohon sintaks abstrak untuk tahap optimasi dan pembangkitan kode.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu memodifikasi algoritma Shunting-Yard agar langsung menghasilkan simpul pohon ekspresi (AST) alih-alih string Postfiks.</p>
<h4>Poin bahasan</h4>
<ul><li>Alih-alih mengirim operator ke Queue teks, setiap pop operator langsung merangkai 2 simpul teratas dari Node Stack menjadi sub-pohon baru</li><li>Operan langsung dibungkus menjadi simpul daun (Leaf Node) dan didorong ke Node Stack</li><li>Di akhir pemindaian, tepat 1 simpul akar AST tersisa di puncak Node Stack</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Stack-Driven AST Construction adalah varian Shunting-Yard yang mengganti Output Queue dengan Tree-Node Stack untuk membangun representasi hierarkis ekspresi dalam O(n).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Saat melakukan `pop(op)` dari Operator Stack: `right = nodes.pop(); left = nodes.pop(); nodes.push(new BinaryNode(op, left, right))`.</p>
<h4>Contoh &amp; latihan</h4>
<p>Untuk `2 + 3 * 4`: `2` -&gt; nodes:[N(2)]; `+` -&gt; ops:[+]; `3` -&gt; nodes:[N(2), N(3)]; `*` -&gt; ops:[+, *]; `4` -&gt; nodes:[N(2), N(3), N(4)]. Akhir input: pop `*` -&gt; bentuk sub-pohon `*(3, 4)` -&gt; nodes:[N(2), *(3,4)]; pop `+` -&gt; bentuk akar `+(2, *(3, 4))`. Latihan: Jika ekspresi memiliki operator uner `-x` seperti `-(2 + 3)`, berapa banyak simpul yang harus di-pop dari Node Stack ketika operator uner tersebut diproses?</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada konstruksi simpul ekspresi menggunakan dua Stack; penjelajahan dan optimasi pohon AST penuh dibahas di buku struktur pohon.</p>
<h4>Keterkaitan</h4>
<p>Mengembangkan Shunting-Yard Bab 4.C menjadi pembangun AST kompiler untuk Bab 18.A. Sumber: Alfred V. Aho dkk., Compilers: Principles, Techniques, and Tools, 2nd Ed. (2006) §2.5 &amp; §5.3; Robert Sedgewick &amp; Kevin Wayne, Algorithms, 4th Ed. (2011) §1.3.</p>
<h4>Kesalahan umum</h4>
<p>Tertukar antara anak kiri (`left`) dan anak kanan (`right`) saat merangkai simpul pembagian atau pengurangan dari Node Stack.</p>
</details>
<details>
<summary><h3>E. Manajemen Scope Leksikal dan Tabel Simbol Bertingkat Memakai Stack Cakupan</h3></summary>
<p><strong>Catatan:</strong> Melacak variabel lokal yang saling menimpa nama (shadowing) antar-blok kode `{ ... }` saat analisis semantik.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu merancang Scope Stack untuk mendukung `enter_scope()`, `exit_scope()`, `declare()`, dan `lookup()` variabel.</p>
<h4>Poin bahasan</h4>
<ul><li>Setiap memasuki blok `{` atau fungsi baru, dorong satu kamus/tabel simbol lokal baru ke puncak Scope Stack</li><li>Deklarasi variabel `let x` selalu ditulis ke kamus di puncak Stack (cakupan terdalam)</li><li>Pencarian nama `lookup(x)` memindai dari puncak Stack turun ke dasar hingga ketemu (mendukung variable shadowing otomatis)</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Lexical Scope Stack adalah tumpukan tabel simbol yang mencerminkan bersarangnya blok leksikal kode sumber sehingga pembersihan variabel lokal saat keluar blok cukup dengan satu operasi pop().</p>
<h4>Rumus &amp; prosedur</h4>
<p>enter_scope(): S.push(new Map()). exit_scope(): S.pop(). lookup(name): for i = S.top down to 0: if name in S[i]: return S[i][name]; return NOT_FOUND.</p>
<h4>Contoh &amp; latihan</h4>
<p>Kode: `int x = 10; { int x = 25; print(x); } print(x);`. Awalnya Scope 0: `{x: 10}`. Masuk `{`, dorong Scope 1: `{x: 25}`. `lookup('x')` menemukan `25` di Scope 1 (shadowing). Keluar `}`, pop Scope 1 dalam O(1), sehingga `print(x)` berikutnya kembali menemukan `10` di Scope 0. Latihan: Berapakah kompleksitas waktu `exit_scope()` dan `lookup(x)` jika kedalaman blok bersarang maksimum adalah D?</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada mekanisme Stack cakupan leksikal; struktur internal Hash Map di tiap level dibahas pada Buku 03.</p>
<h4>Keterkaitan</h4>
<p>Menghubungkan sifat LIFO blok program dengan manajemen Call Stack Bab 2. Sumber: Alfred V. Aho dkk., Compilers: Principles, Techniques, and Tools, 2nd Ed. (2006) §2.7 &amp; §7.2; Michael T. Goodrich dkk., Data Structures and Algorithms in Java, 6th Ed. (2014) §6.1.</p>
<h4>Kesalahan umum</h4>
<p>Menaruh seluruh variabel di satu peta global datar tanpa Scope Stack sehingga variabel lokal di dalam blok menimpa variabel luar secara permanen.</p>
</details>
</details>

<details>
<summary><h2>Bab 6: Pola Algoritmik Klasik Berbasis Stack: Monotonic Stack &amp; Histogram</h2></summary>
<p><strong>Catatan:</strong> Menguasai keluarga algoritma O(n) berbasis Monotonic Stack untuk menyelesaikan masalah rentang dominasi dan geometri batang.</p>
<details>
<summary><h3>A. Pola Next Greater Element (NGE) dan Next Smaller Element (NSE) dalam O(n)</h3></summary>
<p><strong>Catatan:</strong> Menemukan elemen pertama yang lebih besar atau lebih kecil di sebelah kanan setiap posisi array dalam waktu linear.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menerapkan Monotonic Decreasing/Increasing Stack untuk menghitung NGE/NSE seluruh elemen array.</p>
<h4>Poin bahasan</h4>
<ul><li>Simpan indeks elemen yang belum menemukan jawabannya di dalam Stack dengan nilai terurut monoton</li><li>Untuk NGE: jaga nilai di Stack menurun; saat `A[i] &gt; A[S.top()]`, pop berulang sambil mencatat `nge[idx] = A[i]`</li><li>Setiap indeks masuk Stack tepat 1 kali dan keluar maksimal 1 kali, sehingga total waktu = O(n)</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Next Greater Element Stack ialah penggunaan Monotonic Decreasing Stack untuk mencocokkan setiap elemen tertunda dengan elemen pertama di sebelah kanannya yang lebih besar.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Inisialisasi `nge = [-1]*n`, `S = []`. Untuk `i = 0..n-1`: while `!S.empty() &amp;&amp; A[i] &gt; A[S.top()]`: `nge[S.pop()] = A[i]`; `S.push(i)`.</p>
<h4>Contoh &amp; latihan</h4>
<p>Untuk `A = [2, 1, 5, 3, 6]`: i=0(2)-&gt;S:[0]; i=1(1)-&gt;1&lt;=2, S:[0,1]; i=2(5)-&gt;5&gt;1 pop(1)-&gt;nge[1]=5, 5&gt;2 pop(0)-&gt;nge[0]=5, S:[2]; i=3(3)-&gt;S:[2,3]; i=4(6)-&gt;pop(3)-&gt;nge[3]=6, pop(2)-&gt;nge[2]=6, S:[4]. Hasil `nge = [5, 5, 6, 6, -1]`. Latihan: Bagaimana cara memodifikasi algoritma NGE di atas untuk mencari Previous Smaller Element (elemen lebih kecil terdekat di sebelah KIRI)?</p>
<h4>Batas Cakupan</h4>
<p>Membahas NGE/NSE pada array 1D; variasi array sirkular cukup menggandakan rentang loop hingga 2n dengan indeks `i % n`.</p>
<h4>Keterkaitan</h4>
<p>Memanfaatkan sifat amortisasi O(1) Bab 1.D dan menjadi inti Stock Span Bab 6.B serta Histogram Bab 6.C. Sumber: Thomas H. Cormen dkk., Introduction to Algorithms, 4th Ed. (2022) §10.1 &amp; §16.1; Steven S. Skiena, The Algorithm Design Manual, 3rd Ed. (2020) §3.2.</p>
<h4>Kesalahan umum</h4>
<p>Memakai dua loop bersarang untuk memeriksa elemen kanan tiap indeks sehingga waktu melonjak menjadi O(n^2).</p>
</details>
<details>
<summary><h3>B. Stock Span Problem &amp; Perhitungan Jarak Dominasi Harian</h3></summary>
<p><strong>Catatan:</strong> Menghitung jumlah hari berurutan ke belakang di mana harga saham selalu kurang dari atau sama dengan hari ini.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menghitung Stock Span dalam O(n) menggunakan Previous Greater Element berbasis Monotonic Stack.</p>
<h4>Poin bahasan</h4>
<ul><li>Span hari ke-i = jumlah hari berurutan mundur dari i (inklusif) dengan `harga &lt;= harga[i]`</li><li>Setara dengan mencari indeks `pge` (Previous Greater Element) terdekat di sebelah kiri yang bernilai `&gt; harga[i]`</li><li>Jika `pge` ada, `span[i] = i - pge`; jika Stack kosong (semua hari sebelumnya &lt;= hari ini), `span[i] = i + 1`</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Stock Span Calculation adalah aplikasi langsung Previous Greater Element Stack untuk mengukur panjang rentang dominasi historis setiap titik data.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk `i = 0..n-1`: while `!S.empty() &amp;&amp; price[S.top()] &lt;= price[i]`: `S.pop()`; `span[i] = S.empty() ? (i + 1) : (i - S.top())`; `S.push(i)`.</p>
<h4>Contoh &amp; latihan</h4>
<p>Untuk harga `[100, 80, 60, 70, 60, 75, 85]`: i=0(100)-&gt;span=1, S:[0]; i=1(80)-&gt;span=1-0=1, S:[0,1]; i=2(60)-&gt;span=2-1=1, S:[0,1,2]; i=3(70)-&gt;pop(2)-&gt;span=3-1=2, S:[0,1,3]; i=4(60)-&gt;span=4-3=1, S:[0,1,3,4]; i=5(75)-&gt;pop(4,3)-&gt;span=5-1=4, S:[0,1,5]; i=6(85)-&gt;pop(5,1)-&gt;span=6-0=6. Latihan: Lacak array `span[]` untuk deretan harga `[10, 20, 30, 25, 35]`!</p>
<h4>Batas Cakupan</h4>
<p>Membahas Stock Span luring maupun aliran (streaming); varian dengan harga maksimum tidak masuk akal di luar konteks.</p>
<h4>Keterkaitan</h4>
<p>Merupakan penerapan langsung pola Bab 6.A ke domain deret waktu. Sumber: Michael T. Goodrich dkk., Data Structures and Algorithms in Java, 6th Ed. (2014) §6.1; Steven S. Skiena, The Algorithm Design Manual, 3rd Ed. (2020) §3.2.</p>
<h4>Kesalahan umum</h4>
<p>Menggunakan `&lt;` ketat alih-alih `&lt;=` saat mem-pop Stack, sehingga hari sebelumnya yang harganya persis sama keliru menghentikan rentang span.</p>
</details>
<details>
<summary><h3>C. Largest Rectangle in Histogram (Mencari Batas Kiri-Kanan O(n) dengan Stack Indeks)</h3></summary>
<p><strong>Catatan:</strong> Menemukan luas persegi panjang terbesar di bawah grafik batang menggunakan satu kali sapuan Monotonic Increasing Stack.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menghitung batas perluasan kiri dan kanan setiap batang secara bersamaan saat batang di-pop dari Stack.</p>
<h4>Poin bahasan</h4>
<ul><li>Setiap persegi panjang maksimal pasti memiliki tinggi sama dengan salah satu batang `H[k]`</li><li>Batang `k` hanya bisa melebar sampai batang pertama di kiri (`L`) dan kanan (`R`) yang lebih pendek dari `H[k]`</li><li>Pada Monotonic Increasing Stack: ketika `H[i] &lt; H[S.top()]`, batang yang di-pop `k = S.pop()` langsung tahu batas kanannya `i` dan batas kirinya `S.top()` baru!</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Histogram Monotonic Stack adalah algoritma satu-lintasan O(n) yang menghitung luas `H[k] * (R - L - 1)` tepat pada saat batang `k` dikeluarkan oleh batang kanan yang lebih pendek.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Tambahkan batang sentinel tinggi 0 di akhir (`i = n`). Untuk `i = 0..n`: while `!S.empty() &amp;&amp; H[i] &lt; H[S.top()]`: `h = H[S.pop()]`; `w = S.empty() ? i : (i - S.top() - 1)`; `max_area = max(max_area, h * w)`; `S.push(i)`.</p>
<h4>Contoh &amp; latihan</h4>
<p>Untuk `H = [2, 1, 5, 6, 2, 3]` + sentinel `[0]`: i=0(2)-&gt;S:[0]; i=1(1)-&gt;pop 0(h=2, w=1)-&gt;area=2, S:[1]; i=2(5)-&gt;S:[1,2]; i=3(6)-&gt;S:[1,2,3]; i=4(2)-&gt;pop 3(h=6, w=4-2-1=1)-&gt;area=6; pop 2(h=5, w=4-1-1=2)-&gt;area=10! Lanjut hingga sentinel: maksimal = 10. Latihan: Mengapa menambahkan satu batang sentinel bernilai 0 di indeks `n` menyederhanakan kode sehingga tidak perlu loop pembersihan Stack terpisah di akhir?</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada histogram 1D; perluasan ke Maximal Rectangle pada matriks biner 2D dilakukan dengan membangun tinggi histogram per baris.</p>
<h4>Keterkaitan</h4>
<p>Menggabungkan NSE kiri dan NSE kanan Bab 6.A ke dalam satu pass efisien dan menjadi dasar Trapping Rain Water Bab 6.D. Sumber: Michael T. Goodrich dkk., Data Structures and Algorithms in Java, 6th Ed. (2014) §6.1; Thomas H. Cormen dkk., Introduction to Algorithms, 4th Ed. (2022) §16.1.</p>
<h4>Kesalahan umum</h4>
<p>Lupa memproses sisa batang di dalam Stack setelah loop berakhir (tidak memakai sentinel 0), sehingga batang tertinggi di akhir array tak pernah dihitung.</p>
</details>
<details>
<summary><h3>D. Trapping Rain Water Menggunakan Pendekatan Stack Horizontal vs. Two Pointers</h3></summary>
<p><strong>Catatan:</strong> Menghitung volume air hujan yang terperangkap di antara palung ketinggian menggunakan penjumlahan lapisan horizontal.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menghitung volume air tertampung lapis demi lapis secara horizontal memakai Monotonic Decreasing Stack.</p>
<h4>Poin bahasan</h4>
<ul><li>Air terperangkap membentuk cekungan ketika terdapat dinding tinggi di kiri, dasar rendah di tengah, dan dinding tinggi di kanan</li><li>Jaga Monotonic Decreasing Stack: saat `H[i] &gt; H[S.top()]`, elemen yang di-pop adalah `dasar` cekungan</li><li>Jika Stack masih punya elemen setelah pop, puncak barunya adalah `dinding_kiri`, tinggi air = `min(H[kiri], H[i]) - H[dasar]`, lebar = `i - kiri - 1`</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Horizontal Layer Water Trapping adalah metode berbasis Stack yang menjumlahkan volume air per baris horizontal di atas dasar cekungan segera setelah dinding kanannya ditemukan.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk `i = 0..n-1`: while `!S.empty() &amp;&amp; H[i] &gt; H[S.top()]`: `mid = S.pop()`; if `S.empty()` break; `left = S.top()`; `h = min(H[left], H[i]) - H[mid]`; `w = i - left - 1`; `water += h * w`; `S.push(i)`.</p>
<h4>Contoh &amp; latihan</h4>
<p>Untuk `H = [3, 0, 2, 0, 4]`: i=0(3)-&gt;S:[0]; i=1(0)-&gt;S:[0,1]; i=2(2)-&gt;pop mid=1(0), left=0(3), h=min(3,2)-0=2, w=2-0-1=1 -&gt; +2! S:[0,2]; i=3(0)-&gt;S:[0,2,3]; i=4(4)-&gt;pop mid=3(0), left=2(2) -&gt; h=2, w=1 -&gt; +2; pop mid=2(2), left=0(3) -&gt; h=min(3,4)-2=1, w=4-0-1=3 -&gt; +3! Total air = 2 + 2 + 3 = 7 satuan. Latihan: Bandingkan kompleksitas ruang pendekatan Monotonic Stack O(n) dengan pendekatan Two Pointers O(1) pada masalah Trapping Rain Water!</p>
<h4>Batas Cakupan</h4>
<p>Membahas pendekatan Stack 1D; masalah Trapping Rain Water 2D di atas matriks memerlukan Priority Queue (Buku 05).</p>
<h4>Keterkaitan</h4>
<p>Menjadi pasangan kontras bagi Histogram Bab 6.C (menurun vs meningkat). Sumber: Thomas H. Cormen dkk., Introduction to Algorithms, 4th Ed. (2022) §10.1; Steven S. Skiena, The Algorithm Design Manual, 3rd Ed. (2020) §3.2.</p>
<h4>Kesalahan umum</h4>
<p>Lupa memeriksa `if (S.empty()) break;` setelah mem-pop dasar cekungan, sehingga tidak ada dinding kiri penahan air dan program crash.</p>
</details>
<details>
<summary><h3>E. Penghapusan Duplikat Leksikografis Terkecil (Remove K Digits / Monotonic String Stack)</h3></summary>
<p><strong>Catatan:</strong> Memanfaatkan algoritma serakah (greedy) berbasis Stack untuk membentuk bilangan atau string leksikografis terkecil.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menerapkan Monotonic Increasing Character Stack dengan kuota penghapusan `k` untuk meminimalkan nilai string.</p>
<h4>Poin bahasan</h4>
<ul><li>Untuk membentuk bilangan terkecil setelah menghapus `k` digit, digit kecil harus berada sedekat mungkin ke kiri (bobot posisi tertinggi)</li><li>Selama `k &gt; 0` dan puncak Stack `&gt; digit_saat_ini`, pop puncak Stack dan kurangi `k--`</li><li>Setelah loop selesai, jika kuota `k &gt; 0` masih tersisa (digit sudah menaik), potong `k` karakter dari ujung belakang Stack</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Lexicographical Greedy Stack adalah teknik menyusun awalan paling kecil secara leksikografis dalam O(n) dengan membuang karakter lebih besar sebelumnya selama kuota penghapusan masih ada.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk tiap char `c`: while `k &gt; 0 &amp;&amp; !S.empty() &amp;&amp; S.top() &gt; c`: `S.pop(); k--`; `S.push(c)`. Akhir: potong sisa `k` dari puncak, lalu bersihkan angka nol di depan ('00200' -&gt; '200'; jika kosong -&gt; '0').</p>
<h4>Contoh &amp; latihan</h4>
<p>Hapus `k = 3` digit dari `'1432219'`: '1'-&gt;[1]; '4'-&gt;[1,4]; '3'&lt;4(k=2)-&gt;[1,3]; '2'&lt;3(k=1)-&gt;[1,2]; '2'==2-&gt;[1,2,2]; '1'&lt;2(k=0)-&gt;[1,2,1]; '9'-&gt;[1,2,1,9]. Hasil terkecil = `'1219'` dalam tepat O(n). Latihan: Jalankan algoritma Remove K Digits pada input `'10200'` dengan `k = 1` dan jelaskan penanganan angka nol di awal!</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada variasi Remove K Digits dan string monoton; varian dengan batasan frekuensi unik membutuhkan array `count[]` + `visited[]`.</p>
<h4>Keterkaitan</h4>
<p>Menutup Bab 6 pola Monotonic Stack dengan aplikasi pengurutan leksikografis O(n). Sumber: Robert Sedgewick &amp; Kevin Wayne, Algorithms, 4th Ed. (2011) §1.3; Steven S. Skiena, The Algorithm Design Manual, 3rd Ed. (2020) §3.2.</p>
<h4>Kesalahan umum</h4>
<p>Lupa membuang sisa `k` karakter dari belakang pada input yang sudah terurut naik seperti `'12345'` (`k = 2`), serta lupa menghapus leading zeros.</p>
</details>
</details>

<details>
<summary><h2>Bab 7: Pola Aplikasi Stack Interaktif: Undo/Redo, Riwayat Browser, &amp; Editor</h2></summary>
<p><strong>Catatan:</strong> Merancang manajemen riwayat aksi dan navigasi pengguna yang deterministik menggunakan pasangan Stack LIFO.</p>
<details>
<summary><h3>A. Mesin Undo/Redo Dual-Stack: Invarian Pembersihan Redo Stack pada Aksi Baru</h3></summary>
<p><strong>Catatan:</strong> Memastikan garis waktu pembatalan dan pengulangan tetap konsisten saat pengguna menyunting dokumen.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu mengimplementasikan mesin Undo/Redo Dual-Stack dengan invarian pembersihan cabang masa depan.</p>
<h4>Poin bahasan</h4>
<ul><li>Dua Stack terpisah: `undo_stack` menyimpan aksi yang sudah dijalankan, `redo_stack` menyimpan aksi yang baru dibatalkan</li><li>Undo memindahkan puncak `undo_stack` ke `redo_stack` sambil membalikkan efek aksi; Redo melakukan kebalikannya</li><li>Invarian kritis: setiap aksi baru dari pengguna wajib mengosongkan `redo_stack` agar cabang sejarah lama tidak bercampur</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Dual-Stack Undo/Redo Engine adalah pengelola riwayat linier berbasis dua tumpukan LIFO yang menjaga konsistensi kronologis antara masa lalu dan masa depan pembatalan.</p>
<h4>Rumus &amp; prosedur</h4>
<p>execute(cmd): cmd.apply(); undo.push(cmd); redo.clear(). undo(): if !undo.empty(): c = undo.pop(); c.revert(); redo.push(c). redo(): if !redo.empty(): c = redo.pop(); c.apply(); undo.push(c).</p>
<h4>Contoh &amp; latihan</h4>
<p>Pengguna melakukan 3 suntingan: ketik 'A', ketik 'B', ketik 'C' -&gt; undo=[A, B, C], redo=[]. Tekan Undo 2× -&gt; undo=[A], redo=[C, B] (C dibatalkan pertama, B kedua, sehingga B di puncak redo). Tekan Redo 1× -&gt; B diterapkan ulang -&gt; undo=[A, B], redo=[C]. Jika pengguna kini mengetik 'D', redo=[C] wajib dihapus dan undo=[A, B, D]. Latihan: Mengapa perintah `C` berada di bawah `B` di dalam `redo_stack` setelah dua kali Undo berurutan?</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada riwayat linier Dual-Stack; struktur bercabang (Undo Tree seperti pada Vim/Emacs) berada di luar cakupan.</p>
<h4>Keterkaitan</h4>
<p>Menerapkan sifat LIFO Bab 1.A bersama pola Command pada Bab 7.E. Sumber: Erich Gamma dkk., Design Patterns: Elements of Reusable Object-Oriented Software (1994) Bab 5; Michael T. Goodrich dkk., Data Structures and Algorithms in Java, 6th Ed. (2014) §6.1.</p>
<h4>Kesalahan umum</h4>
<p>Lupa memanggil `redo.clear()` saat aksi baru dijalankan setelah Undo, menyebabkan tombol Redo memunculkan aksi dari cabang waktu yang sudah ditinggalkan.</p>
</details>
<details>
<summary><h3>B. Model Navigasi Forward/Back pada Browser Web dan Perbedaannya dengan Undo/Redo</h3></summary>
<p><strong>Catatan:</strong> Memahami bagaimana browser melacak halaman aktif dan riwayat kunjungan menggunakan dua Stack.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu merancang state machine navigasi browser (`visit`, `back`, `forward`) dan membedakannya dengan Undo/Redo.</p>
<h4>Poin bahasan</h4>
<ul><li>Browser menyimpan variabel `current_page` secara terpisah di luar `back_stack` dan `forward_stack`</li><li>Saat `visit(url)`: dorong `current_page` ke `back_stack`, perbarui `current_page = url`, lalu kosongkan `forward_stack`</li><li>Berbeda dengan Undo (yang membatalkan mutasi data), Back/Forward hanya memindahkan penunjuk URL tanpa mengubah isi halaman</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Browser Navigation Stack adalah sistem tiga bagian `(back_stack, current_page, forward_stack)` untuk berpindah antar-status kunjungan secara O(1).</p>
<h4>Rumus &amp; prosedur</h4>
<p>back(steps): ulangi min(steps, back.size()): forward.push(current); current = back.pop(). forward(steps): simetris menukar peran forward dan back.</p>
<h4>Contoh &amp; latihan</h4>
<p>Mulai di `home.com`: visit `news.com` -&gt; back=[home], curr=news, fwd=[]. Visit `docs.com` -&gt; back=[home, news], curr=docs, fwd=[]. Klik Back 1× -&gt; back=[home], curr=news, fwd=[docs]. Klik URL baru `shop.com` -&gt; back=[home, news], curr=shop, fwd=[] (halaman `docs.com` hilang dari forward). Latihan: Apa yang terjadi pada `back_stack` dan `forward_stack` jika pengguna menekan tombol Back ketika `back_stack` kosong?</p>
<h4>Batas Cakupan</h4>
<p>Membahas logika navigasi tab tunggal; manajemen riwayat lintas-tab dan sinkronisasi disk di luar cakupan.</p>
<h4>Keterkaitan</h4>
<p>Membandingkan variasi Dual-Stack Bab 7.A untuk navigasi statis tanpa pembalikan aksi. Sumber: Michael T. Goodrich dkk., Data Structures and Algorithms in Java, 6th Ed. (2014) §6.1; Robert Sedgewick &amp; Kevin Wayne, Algorithms, 4th Ed. (2011) §1.3.</p>
<h4>Kesalahan umum</h4>
<p>Menaruh `current_page` di puncak `back_stack` alih-alih di variabel terpisah, yang membuat `back()` pertama kali justru memuat ulang halaman yang sedang dibuka.</p>
</details>
<details>
<summary><h3>C. Penggabungan Aksi Berurutan (Command Coalescing) pada Undo Stack Editor Teks</h3></summary>
<p><strong>Catatan:</strong> Mencegah Undo Stack penuh oleh ribuan aksi ketik satu karakter dengan menggabungkan suntingan berdekatan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menerapkan aturan penggabungan (coalescing) berdasarkan jenis aksi, posisi kursor, dan selisih waktu.</p>
<h4>Poin bahasan</h4>
<ul><li>Jika setiap ketikan huruf membuat 1 entri Undo, menekan Ctrl+Z pada kalimat 50 huruf harus dilakukan 50 kali</li><li>Command Coalescing menggabungkan perintah `InsertText` baru ke puncak `undo_stack` jika berurutan, bertipe sama, dan jeda &lt; 500 ms</li><li>Pemisah kata (spasi/Enter) atau lompatan kursor memutus penggabungan dan mendorong entri baru</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Command Coalescing adalah teknik kompresi ergonomis pada `undo_stack` yang melebur beberapa perintah mikro berturutan menjadi satu unit pembatalan logis.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pada `execute(new_cmd)`: jika `!undo.empty() &amp;&amp; undo.top().can_merge(new_cmd)` -&gt; `undo.top().merge(new_cmd)`; jika tidak -&gt; `undo.push(new_cmd)`. Tetap lakukan `redo.clear()` pada kedua kasus.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pengguna mengetik `'halo'` dalam 400 ms (4 ketikan di indeks 0, 1, 2, 3), jeda 1 detik, lalu mengetik `' dunia'`. Tanpa coalescing, `undo_stack` berisi 10 entri. Dengan coalescing, `'halo'` menjadi 1 entri, spasi+`'dunia'` menjadi 1 entri -&gt; hanya 2 entri sehingga 1× Ctrl+Z membatalkan satu kata utuh. Latihan: Sebutkan 3 syarat yang harus diperiksa oleh fungsi `can_merge(prev, next)` sebelum menggabungkan dua perintah penghapusan karakter (Backspace)!</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada logika penggabungan di Undo Stack; integrasi spesifik dengan Gap Buffer dibahas di Buku 01.</p>
<h4>Keterkaitan</h4>
<p>Menyempurnakan Dual-Stack Bab 7.A dan mengurangi tekanan memori untuk Bab 7.D. Sumber: Erich Gamma dkk., Design Patterns: Elements of Reusable Object-Oriented Software (1994) Bab 5; Steven S. Skiena, The Algorithm Design Manual, 3rd Ed. (2020) §3.2.</p>
<h4>Kesalahan umum</h4>
<p>Menggabungkan ketikan di dua lokasi dokumen yang berbeda jauh atau tetap menggabungkan aksi setelah pengguna menekan Undo lalu mengetik lagi.</p>
</details>
<details>
<summary><h3>D. Pembatasan Memori Riwayat (Bounded Undo) dan Snapshot Kompresi Delta</h3></summary>
<p><strong>Catatan:</strong> Menjaga aplikasi penyuntingan tetap stabil selama berjam-jam tanpa kehabisan RAM akibat riwayat tak terbatas.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menghitung penghematan memori antara Full Snapshot vs. Delta Command serta menerapkan batas kapasitas riwayat.</p>
<h4>Poin bahasan</h4>
<ul><li>Menyimpan salinan utuh objek (Full Snapshot / Memento) setiap aksi boros RAM: 1.000 edit pada gambar 10 MB memakan 10 GB</li><li>Kompresi Delta hanya menyimpan perubahan diferensial (misal piksel wilayah berubah atau rentang teks tersisip)</li><li>Untuk membatasi panjang riwayat ke M langkah terakhir (misal M = 100), ganti dasar `undo_stack` menjadi Bounded Deque (buang entri tertua di dasar)</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Delta-Compressed Bounded History adalah penyimpanan riwayat Undo menggunakan penyangga terbatas kapasitas M di mana setiap entri hanya merekam selisih state.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Total RAM Full Snapshot = M * sizeof(Document). Total RAM Delta = sum_{i=1}^M sizeof(Delta_i). Saat `size == M`, `pop_front()` membuang entri terlama dalam O(1) sebelum `push_back()`.</p>
<h4>Contoh &amp; latihan</h4>
<p>Sebuah editor teks membuka berkas log 20 MB dan pengguna melakukan 500 suntingan masing-masing menyisipkan 1 baris (80 byte). Full Snapshot menghabiskan 500 × 20 MB = 10.000 MB (10 GB!). Delta Command hanya menghabiskan 500 × (~120 byte) = 60 KB—hemat &gt;160.000× RAM. Latihan: Mengapa struktur Stack standar tidak bisa langsung melakukan `pop_bottom()` dalam O(1) untuk membuang riwayat terlama saat kapasitas penuh?</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada batas kapasitas riwayat dan konsep delta; algoritma diff teks (Myers diff) di luar cakupan.</p>
<h4>Keterkaitan</h4>
<p>Menghubungkan Dual-Stack Bab 7.A dengan Deque berkapasitas tetap dari Buku 01 Bab 10–11. Sumber: Erich Gamma dkk., Design Patterns: Elements of Reusable Object-Oriented Software (1994) Bab 5 (Memento &amp; Command); Steven S. Skiena, The Algorithm Design Manual, 3rd Ed. (2020) §3.2.</p>
<h4>Kesalahan umum</h4>
<p>Memakai `std::stack` tanpa batas maksimum pada aplikasi desktop berumur panjang, atau menyimpan salinan utuh struktur besar untuk perubahan kecil.</p>
</details>
<details>
<summary><h3>E. Desain Stack Berbasis Command Pattern untuk Transaksi Dapat Dibatalkan (Rollback)</h3></summary>
<p><strong>Catatan:</strong> Menerapkan Undo Stack untuk membatalkan sebagian transaksi bisnis atau skrip migrasi ketika langkah tengah gagal.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu merancang mekanisme rollback otomatis menggunakan Stack perintah yang telah berhasil dieksekusi.</p>
<h4>Poin bahasan</h4>
<ul><li>Dalam rangkaian N langkah mutasi (misal transfer saldo + update stok + kirim email), kegagalan di langkah ke-k menuntut pembatalan langkah 1..k-1</li><li>Setiap langkah membungkus logika maju (`execute`) dan logika kompensasi (`rollback/undo`)</li><li>Urutan pembatalan wajib LIFO (dari langkah k-1 mundur ke 1) agar dependensi antar-langkah tidak dilanggar</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Transactional Rollback Stack adalah tumpukan perintah kompensasi yang mencatat setiap operasi sukses dan memanggil `undo()` secara berurutan terbalik jika terjadi kegagalan.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk langkah `cmd` di `pipeline`: jika `cmd.execute()` sukses -&gt; `done_stack.push(cmd)`. Jika gagal -&gt; while `!done_stack.empty()`: `done_stack.pop().undo()`.</p>
<h4>Contoh &amp; latihan</h4>
<p>Proses checkout menjalankan 3 langkah: (1) Kunci stok gudang, (2) Potong saldo dompet Rp150.000, (3) Buat resi pengiriman. Langkah 1 &amp; 2 sukses (`done_stack = [L1, L2]`), lalu langkah 3 gagal karena server kurir timeout. Sistem melakukan pop L2 (kembalikan Rp150.000) lalu pop L1 (buka kunci stok), memulihkan sistem ke kondisi awal secara bersih. Latihan: Mengapa operasi `rollback()` pada `done_stack` harus selalu dijalankan dalam urutan LIFO (terbalik) dan bukan FIFO?</p>
<h4>Batas Cakupan</h4>
<p>Membahas pola transaksi lokal/kompensasi berbasis Stack; protokol Two-Phase Commit terdistribusi di luar cakupan.</p>
<h4>Keterkaitan</h4>
<p>Menutup Bab 7 dengan generalisasi pola Command dari UI ke keandalan sistem backend. Sumber: Erich Gamma dkk., Design Patterns: Elements of Reusable Object-Oriented Software (1994) Bab 5; Michael T. Goodrich dkk., Data Structures and Algorithms in Java, 6th Ed. (2014) §6.1.</p>
<h4>Kesalahan umum</h4>
<p>Menjalankan fungsi kompensasi tanpa membungkusnya dalam blok try-catch sehingga kegagalan saat rollback menghentikan pembatalan langkah-langkah sebelumnya.</p>
</details>
</details>

<details>
<summary><h2>Bab 8: Breadth-First Search (BFS) Dasar dengan Queue FIFO</h2></summary>
<p><strong>Catatan:</strong> Menggunakan antrean FIFO untuk menjelajahi graf secara melebar lapis demi lapis guna menemukan jalur terpendek tanpa bobot.</p>
<details>
<summary><h3>A. Mekanisme Penjelajahan Melebar (Level-by-Level) dan Invarian Warna (White/Gray/Black)</h3></summary>
<p><strong>Catatan:</strong> Memahami bagaimana Queue FIFO mengatur batas gelombang pencarian (frontier) dari simpul awal.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu melacak perubahan status warna White/Gray/Black dan isi Queue selama eksekusi BFS pada graf berarah maupun tak berarah.</p>
<h4>Poin bahasan</h4>
<ul><li>White: belum ditemukan; Gray: sudah ditemukan &amp; sedang antre di Queue; Black: seluruh tetangganya selesai diperiksa</li><li>Simpul ditandai Gray (visited = true) TEPAT saat dimasukkan ke Queue (`enqueue`), bukan saat dikeluarkan (`dequeue`)</li><li>Queue FIFO memastikan semua simpul pada jarak d selesai diproses sebelum simpul pada jarak d + 1</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Breadth-First Search (BFS) adalah algoritma penjelajahan graf yang memperluas gelombang pencarian secara seragam dari simpul sumber `s` ke seluruh tetangga berjarak `k` sebelum menyentuh jarak `k + 1`.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Init: color[s]=GRAY, Q.enqueue(s). While !Q.empty(): u = Q.dequeue(); untuk tiap v di Adj[u]: if color[v]==WHITE: color[v]=GRAY; Q.enqueue(v); color[u]=BLACK.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada graf garis bercabang `0 - 1`, `0 - 2`, `1 - 3`, `2 - 3` mulai dari `0`: Q=[0] (0=GRAY). Dequeue 0 -&gt; temukan 1, 2 (keduanya GRAY), Q=[1, 2], 0=BLACK. Dequeue 1 -&gt; tetangga 3 (GRAY), Q=[2, 3], 1=BLACK. Dequeue 2 -&gt; tetangga 3 sudah GRAY (tidak dimasukkan ulang!), Q=[3], 2=BLACK. Dequeue 3 -&gt; selesai. Latihan: Apa yang terjadi pada isi Queue jika kita keliru menunda penandaan `visited` (GRAY) hingga saat simpul di-dequeue pada graf padat `K_5`?</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada mekanisme inti BFS dengan Queue; representasi graf Adjacency List vs Matrix dibahas singkat sesuai kebutuhan traversal.</p>
<h4>Keterkaitan</h4>
<p>Menerapkan sifat FIFO Bab 1.A dan menjadi fondasi bukti jalur terpendek Bab 8.B serta aplikasi grid Bab 9. Sumber: Thomas H. Cormen dkk., Introduction to Algorithms, 4th Ed. (2022) §20.2; Robert Sedgewick &amp; Kevin Wayne, Algorithms, 4th Ed. (2011) §4.1.</p>
<h4>Kesalahan umum</h4>
<p>Menandai simpul sebagai `visited` setelah di-dequeue, menyebabkan simpul yang sama masuk ke Queue berkali-kali dari tetangga berbeda dan meledakkan memori/waktu.</p>
</details>
<details>
<summary><h3>B. Pembuktian Mengapa Queue FIFO Menjamin Jalur Terpendek pada Graf Tak Berbobot</h3></summary>
<p><strong>Catatan:</strong> Memahami secara matematis mengapa simpul pertama kali disentuh di BFS pasti melalui lintasan dengan jumlah sisi paling sedikit.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu membuktikan sifat monotonik jarak di dalam Queue FIFO selama BFS berjalan.</p>
<h4>Poin bahasan</h4>
<ul><li>Invarian Queue BFS: setiap saat, isi Queue hanya terdiri atas maksimal dua nilai jarak berurutan: `d` diikuti `d + 1`</li><li>Karena elemen baru selalu masuk di belakang (`enqueue`) dengan jarak `d + 1` dan elemen terlama keluar di depan (`dequeue`) dengan jarak `d`, urutan jarak di Queue tidak pernah menurun</li><li>Akibatnya, saat simpul `v` pertama kali ditemukan dari `u`, `dist[u]` sudah minimal sehingga `dist[v] = dist[u] + 1` dijamin optimal</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>FIFO Monotonicity Property ialah invarian bahwa jarak `dist[]` elemen-elemen di dalam Queue BFS selalu terurut menaik tak-ketat dan selisih antara ujung depan dan ujung belakang maksimal 1.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Invarian: jika `Q = [v_1, v_2, ..., v_r]`, maka `dist[v_r] &lt;= dist[v_1] + 1` dan `dist[v_i] &lt;= dist[v_{i+1}]` untuk semua `1 &lt;= i &lt; r`.</p>
<h4>Contoh &amp; latihan</h4>
<p>Misalkan dari simpul 0, gelombang jarak 1 adalah [1, 2]. Saat memproses 1 (jarak 1), tetangganya 4 diberi jarak 2 dan masuk ke belakang: Q = [2 (dist 1), 4 (dist 2)]. Berikutnya 2 (dist 1) diproses lebih dulu sebelum 4 (dist 2), sehingga setiap simpul jarak 2 pasti ditemukan setelah semua peluang jarak 1 habis. Latihan: Berikan contoh graf kecil berarah dengan bobot sisi (misal 1 dan 5) yang menunjukkan mengapa BFS dengan Queue FIFO gagal menemukan jalur terpendek berbobot!</p>
<h4>Batas Cakupan</h4>
<p>Membahas pembuktian kebenaran jarak terpendek tak berbobot; graf berbobot positif dibahas sekilas pada 0-1 BFS (Bab 9.D) dan Dijkstra (Buku 05).</p>
<h4>Keterkaitan</h4>
<p>Menjawab mengapa Stack LIFO (Bab 10) tidak menjamin jalur terpendek sementara Queue FIFO Bab 8.A menjaminnya. Sumber: Thomas H. Cormen dkk., Introduction to Algorithms, 4th Ed. (2022) §20.2; Robert Sedgewick &amp; Kevin Wayne, Algorithms, 4th Ed. (2011) §4.1.</p>
<h4>Kesalahan umum</h4>
<p>Menggunakan BFS Queue biasa untuk mencari rute termurah pada graf jalan raya yang memiliki bobot jarak kilometer berbeda-beda.</p>
</details>
<details>
<summary><h3>C. Pelacakan Jarak (dist[]) dan Rekonstruksi Jalur (parent[]) dari Sumber ke Target</h3></summary>
<p><strong>Catatan:</strong> Menyimpan jejak langkah mundur agar BFS tidak hanya melaporkan panjang jarak, tetapi juga urutan simpul jalurnya.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu mengimplementasikan `dist[]` dan `parent[]` serta merekonstruksi jalur memakai Stack atau pembalikan array.</p>
<h4>Poin bahasan</h4>
<ul><li>Inisialisasi `dist[v] = -1` (atau INF) dan `parent[v] = -1` untuk semua simpul; atur `dist[s] = 0`</li><li>Saat menemukan tetangga `v` dari `u`: `dist[v] = dist[u] + 1; parent[v] = u; Q.enqueue(v)`</li><li>Rekonstruksi jalur ke target `t`: telusuri `cur = t; cur = parent[cur]` hingga `-1` sambil push ke Stack, lalu pop untuk urutan `s -&gt; ... -&gt; t`</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Shortest-Path Tree Reconstruction ialah pembentukan kembali lintasan terpendek dari sumber ke tujuan menggunakan larik penunjuk induk `parent[]` yang diisi saat ekspansi BFS.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Jika `dist[t] == -1`, target tak terjangkau. Jika terjangkau: `path = []; for (v = t; v != -1; v = parent[v]) path.push(v); reverse(path)`. Panjang sisi = `path.size() - 1 = dist[t]`.</p>
<h4>Contoh &amp; latihan</h4>
<p>Dari graf `0-1, 0-2, 1-3, 2-4, 3-5, 4-5` mulai `s = 0` ke `t = 5`: `parent = [-1, 0, 0, 1, 2, 3]`, `dist[5] = 3`. Telusuri mundur dari 5: `5 -&gt; parent[5]=3 -&gt; parent[3]=1 -&gt; parent[1]=0 -&gt; -1`. Dibalik (atau pop dari Stack) menghasilkan jalur terpendek `[0, 1, 3, 5]` sepanjang 3 sisi. Latihan: Bagaimana cara memproses Queue BFS lapis demi lapis (level-order) dengan menghitung `level_size = Q.size()` di awal tiap putaran tanpa perlu array `dist[]`?</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada pelacakan jalur tunggal di graf statis; pencarian semua jalur terpendek alternatif membutuhkan `parents[v]` berupa list.</p>
<h4>Keterkaitan</h4>
<p>Memanfaatkan Stack untuk membalikkan jejak `parent[]` dari Queue BFS Bab 8.A–B. Sumber: Thomas H. Cormen dkk., Introduction to Algorithms, 4th Ed. (2022) §20.2; Steven S. Skiena, The Algorithm Design Manual, 3rd Ed. (2020) §7.6.</p>
<h4>Kesalahan umum</h4>
<p>Lupa memeriksa `dist[t] == -1` sebelum menjalankan loop `parent[v]` sehingga program terjebak di `parent[-1]` atau mengakses indeks negatif.</p>
</details>
<details>
<summary><h3>D. Multi-Source BFS: Memasukkan Banyak Titik Awal ke Queue Secara Serentak</h3></summary>
<p><strong>Catatan:</strong> Menghitung jarak terdekat dari himpunan banyak sumber sekaligus dalam satu kali jalan O(V + E).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menyelesaikan masalah jarak terdekat ke sembarang titik awal (seperti api menyebar atau gerbang terdekat) dengan Multi-Source BFS.</p>
<h4>Poin bahasan</h4>
<ul><li>Daripada menjalankan BFS K kali dari K titik awal (O(K*(V+E))), masukkan seluruh K titik awal ke Queue di awal dengan `dist = 0`</li><li>Secara konseptual setara dengan menambahkan satu super-source virtual yang terhubung ke seluruh K titik awal dengan jarak 0</li><li>Gelombang dari seluruh titik awal melaju serempak lapis demi lapis dengan total biaya tetap O(V + E)</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Multi-Source BFS adalah inisialisasi Queue BFS dengan banyak simpul sumber berjarak 0 secara bersamaan untuk menemukan jarak minimum setiap simpul ke sumber terdekat mana pun.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Inisialisasi: untuk setiap `s` di `Sources`: `dist[s] = 0; Q.enqueue(s)`. Lalu jalankan loop BFS standar tanpa mengubah logika ekspansi.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada grid 1.000 × 1.000 berisi 500 gedung pemadam kebakaran, menjalankan 500× BFS terpisah memakan ~500 juta langkah. Dengan Multi-Source BFS (memasukkan 500 koordinat awal ke Queue pada t = 0), seluruh jarak terpendek ke pemadam terdekat selesai dihitung dalam satu sapuan ~4 juta langkah (&gt;100× lebih cepat). Latihan: Mengapa kita wajib mengatur `dist[s] = 0` untuk SEMUA simpul sumber sebelum melakukan `dequeue()` pertama kali pada Multi-Source BFS?</p>
<h4>Batas Cakupan</h4>
<p>Membahas Multi-Source BFS tak berbobot; perluasan berbobot multi-sumber memakai Multi-Source Dijkstra (Buku 05).</p>
<h4>Keterkaitan</h4>
<p>Menggeneralisasi inisialisasi sumber tunggal Bab 8.A–C dan diterapkan langsung pada Studi Kasus Labirin Bab 18.B. Sumber: Steven S. Skiena, The Algorithm Design Manual, 3rd Ed. (2020) §7.6; Robert Sedgewick &amp; Kevin Wayne, Algorithms, 4th Ed. (2011) §4.1.</p>
<h4>Kesalahan umum</h4>
<p>Menjalankan loop BFS terpisah untuk setiap sumber di dalam `Sources`, membuat kompleksitas waktu membengkak dari O(V + E) menjadi O(K * (V + E)).</p>
</details>
<details>
<summary><h3>E. Analisis Kompleksitas Waktu O(V + E) dan Ruang O(V) serta Batas Memori pada Graf Padat</h3></summary>
<p><strong>Catatan:</strong> Memahami batas efisiensi BFS serta mengapa konsumsi RAM Queue BFS bisa membengkak pada graf bercabang lebar.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menghitung kebutuhan waktu dan ruang puncak Queue BFS pada Adjacency List versus Adjacency Matrix.</p>
<h4>Poin bahasan</h4>
<ul><li>Dengan Adjacency List: setiap simpul di-enqueue/dequeue maksimal 1× dan setiap sisi diperiksa maksimal 2× (tak berarah) -&gt; waktu O(V + E)</li><li>Dengan Adjacency Matrix: memeriksa tetangga tiap simpul memindai seluruh baris V kolom -&gt; waktu membengkak menjadi O(V^2)</li><li>Ruang Queue puncak O(W) di mana W adalah lebar lapisan terluas; pada pohon berfaktor cabang b dan kedalaman d, W mencapai O(b^d)</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>BFS Complexity Profile ialah ketergantungan waktu eksekusi pada representasi daftar ketetanggaan (V + E) dan ketergantungan ruang puncak pada lebar frontier maksimum graf.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Adjacency List: Waktu = O(V + E), Ruang = O(V) untuk `dist/visited` + O(max_frontier) untuk Queue. Adjacency Matrix: Waktu = O(V^2).</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada graf jejaring sosial beranggotakan V = 1.000.000 pengguna dengan rata-rata 50 teman (E = 25.000.000 sisi): memakai Adjacency List, BFS menyentuh ~51 juta operasi (~0,3 detik) dan RAM ~100 MB. Memakai Adjacency Matrix butuh 10^12 bit (~125 GB RAM!) dan O(V^2) waktu yang mustahil dijalankan. Latihan: Pada struktur graf seperti apakah Queue BFS mencapai ukuran puncak mendekati V - 1 elemen secara bersamaan?</p>
<h4>Batas Cakupan</h4>
<p>Membahas analisis kompleksitas BFS standar; pembandingan langsung memori DFS vs BFS dibahas pada Bab 10.E.</p>
<h4>Keterkaitan</h4>
<p>Menutup Bab 8 dengan analisis sumber daya formal bagi Bab 8.A–D. Sumber: Thomas H. Cormen dkk., Introduction to Algorithms, 4th Ed. (2022) §20.2; Robert Sedgewick &amp; Kevin Wayne, Algorithms, 4th Ed. (2011) §4.1.</p>
<h4>Kesalahan umum</h4>
<p>Memakai Adjacency Matrix untuk graf jarang (sparse graph) berukuran besar atau meremehkan ukuran Queue pada pencabangan eksponensial.</p>
</details>
</details>

<details>
<summary><h2>Bab 9: Aplikasi Lanjutan BFS &amp; Antrean pada Grid, Matriks, dan Status</h2></summary>
<p><strong>Catatan:</strong> Menerapkan BFS pada koordinat 2D, ruang status implisit, pencarian dua arah, dan graf berbobot biner.</p>
<details>
<summary><h3>A. BFS pada Grid 2D (Labirin, Flood Fill, dan Jarak Terpendek dengan 4/8 Arah)</h3></summary>
<p><strong>Catatan:</strong> Menjelajahi peta matriks tanpa membangun daftar ketetanggaan eksplisit menggunakan array arah `dr[]/dc[]`.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu mengimplementasikan BFS 4-arah dan 8-arah pada grid 2D dengan pemeriksaan batas dan rintangan.</p>
<h4>Poin bahasan</h4>
<ul><li>Grid R × C adalah graf implisit: setiap sel `(r, c)` terhubung ke 4 tetangga ortogonal `(dr, dc)` atau 8 tetangga diagonal</li><li>Gunakan array konstanta `dr = [-1, 1, 0, 0]`, `dc = [0, 0, -1, 1]` agar kode bersih tanpa 4 blok `if` berulang</li><li>Kompleksitas waktu dan ruang = O(R * C) karena tiap sel masuk Queue maksimal 1 kali</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Implicit Grid BFS adalah penerapan BFS pada matriks 2D di mana sisi-sisi graf dihitung langsung dari offset koordinat tetangga yang valid dan bukan dinding.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk `dir = 0..3`: `nr = r + dr[dir]; nc = c + dc[dir]`; jika `0 &lt;= nr &lt; R &amp;&amp; 0 &lt;= nc &lt; C &amp;&amp; grid[nr][nc] != '#' &amp;&amp; dist[nr][nc] == -1`: `dist[nr][nc] = dist[r][c] + 1; Q.enqueue((nr, nc))`.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada labirin 4 × 4 dengan start `(0,0)` dan target `(3,3)`, bila baris 1 penuh dinding kecuali `(1,3)`, BFS menyebar: jarak 1 ke `(0,1),(1,0)` (terhalang), jarak 2 ke `(0,2)`, jarak 3 ke `(0,3)`, jarak 4 melewati celah `(1,3)`, hingga mencapai `(3,3)` di jarak tepat 6 langkah. Latihan: Berapa ukuran Queue maksimum yang mungkin terjadi pada grid kosong berukuran R × C jika BFS dimulai dari pojok `(0, 0)`?</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada grid 2D statis; jika ada kunci/pintu atau status tambahan, koordinat diperluas menjadi tuple `(r, c, mask)` seperti di Bab 9.B.</p>
<h4>Keterkaitan</h4>
<p>Menerapkan BFS Bab 8 pada struktur matriks 2D dan menjadi bahan Studi Kasus Bab 18.B. Sumber: Steven S. Skiena, The Algorithm Design Manual, 3rd Ed. (2020) §7.6; Robert Sedgewick &amp; Kevin Wayne, Algorithms, 4th Ed. (2011) §4.1.</p>
<h4>Kesalahan umum</h4>
<p>Memeriksa `dist[nr][nc] == -1` sebelum mengecek batas `0 &lt;= nr &lt; R &amp;&amp; 0 &lt;= nc &lt; C`, sehingga memicu IndexOutOfBounds.</p>
</details>
<details>
<summary><h3>B. State-Space BFS (Word Ladder, Sliding Puzzle, dan Pencarian Kondisi Terpendek)</h3></summary>
<p><strong>Catatan:</strong> Memodelkan teka-teki dan transformasi status diskrit sebagai graf implisit berjarak langkah minimum.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu merumuskan 'simpul = state' dan 'sisi = transisi legal' untuk menyelesaikan masalah pencarian kondisi terpendek dengan BFS.</p>
<h4>Poin bahasan</h4>
<ul><li>Simpul tidak harus berupa titik geografis; ia dapat berupa string kata, konfigurasi papan 3×3, atau kombinasi `(posisi, kunci_dimiliki)`</li><li>Sisi ada dari state S1 ke S2 jika 1 langkah aksi legal mengubah S1 menjadi S2</li><li>Gunakan Hash Set `visited_states` agar konfigurasi yang pernah dicapai tidak pernah dievaluasi ulang</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>State-Space BFS adalah pencarian jalur terpendek di atas graf konfigurasi abstrak di mana Queue menyimpan snapshot state dan Hash Set mencegah pengulangan siklus status.</p>
<h4>Rumus &amp; prosedur</h4>
<p>BFS(start_state): Q.enqueue((start_state, 0)); visited.add(start_state). Saat dequeue(s, d): jika `s == goal` return d; untuk tiap `next_s` dari `transitions(s)`: jika `next_s` belum di `visited`, tandai dan enqueue `(next_s, d + 1)`.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada Word Ladder dari `'HIT'` ke `'COG'` dengan kamus `[HOT, DOT, DOG, LOT, LOG, COG]`: jarak 0=`HIT`; jarak 1=`HOT`; jarak 2=`DOT, LOT`; jarak 3=`DOG, LOG`; jarak 4=`COG`. BFS menemukan panjang rantai terpendek = 5 kata (4 transformasi huruf) tanpa terjebak siklus `HOT &lt;-&gt; DOT`. Latihan: Pada masalah Sliding Puzzle 3×3 (8-Puzzle), berapakah ukuran total ruang status `9!` dan mengapa kita harus menyimpannya dalam bentuk kompak (string/int) di `visited_states`?</p>
<h4>Batas Cakupan</h4>
<p>Membahas State-Space BFS tanpa heuristik; pencarian berheuristik seperti A* dibahas di buku kecerdasan buatan/pencarian lanjutan.</p>
<h4>Keterkaitan</h4>
<p>Mengangkat konsep grid Bab 9.A ke ruang status umum dan menjadi dasar Bidirectional BFS Bab 9.C. Sumber: Steven S. Skiena, The Algorithm Design Manual, 3rd Ed. (2020) §7.6 &amp; §7.8; Thomas H. Cormen dkk., Introduction to Algorithms, 4th Ed. (2022) §20.2.</p>
<h4>Kesalahan umum</h4>
<p>Lupa memasukkan atribut status tambahan (misal status kunci atau arah hadap) ke dalam kunci `visited`, sehingga state yang sebenarnya berbeda keliru dianggap sudah dikunjungi.</p>
</details>
<details>
<summary><h3>C. Bidirectional BFS: Memangkas Ruang Pencarian dari O(b^d) Menjadi O(b^(d/2))</h3></summary>
<p><strong>Catatan:</strong> Menjalankan dua Queue BFS secara bersamaan dari titik awal dan titik target hingga kedua gelombang bertemu di tengah.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu mengimplementasikan Bidirectional BFS dan menghitung penghematan jumlah simpul yang diperluas.</p>
<h4>Poin bahasan</h4>
<ul><li>Pada graf berfaktor cabang `b` dan jarak `d`, BFS satu arah memeriksa ~`b^d` simpul</li><li>Bidirectional BFS menjalankan `Q_front` dari sumber `s` dan `Q_back` dari target `t`, selalu memperluas Queue yang ukurannya lebih kecil</li><li>Saat satu simpul disentuh oleh kedua sisi, total jarak = `dist_front[u] + dist_back[u]` dengan total simpul ~`2 * b^(d/2)`</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Bidirectional BFS adalah teknik pencarian dua arah simultan yang memotong kedalaman pencarian menjadi separuhnya dengan menemukan titik temu di tengah lintasan.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Perluasan satu lapisan penuh pada sisi dengan `Q.size()` lebih kecil: jika tetangga `v` sudah ada di peta `dist_other`, segera kembalikan `dist_cur[u] + 1 + dist_other[v]`.</p>
<h4>Contoh &amp; latihan</h4>
<p>Misal graf memiliki faktor cabang `b = 10` dan jarak terpendek `d = 6`. BFS satu arah harus mengunjungi sekitar `10^6 = 1.000.000` simpul. Bidirectional BFS hanya mengunjungi sekitar `2 × 10^3 = 2.000` simpul—penghematan ruang dan waktu sebesar 500×! Latihan: Mengapa pada Bidirectional BFS kita wajib memperluas SATU LAPISAN penuh (seluruh elemen `Q.size()` saat ini) sebelum memeriksa atau berpindah sisi, bukan hanya satu simpul?</p>
<h4>Batas Cakupan</h4>
<p>Syarat mutlak: target `t` harus diketahui eksplisit di awal dan seluruh transisi sisi dapat dibalik arahnya.</p>
<h4>Keterkaitan</h4>
<p>Mengoptimalkan State-Space BFS Bab 9.B untuk ruang pencarian berfaktor cabang besar. Sumber: Steven S. Skiena, The Algorithm Design Manual, 3rd Ed. (2020) §7.6; Robert Sedgewick &amp; Kevin Wayne, Algorithms, 4th Ed. (2011) §4.1.</p>
<h4>Kesalahan umum</h4>
<p>Menghentikan pencarian segera saat melihat pertemuan di tengah tanpa memastikan sisa simpul pada lapisan aktif selesai diperiksa, atau tidak mensyaratkan invers sisi pada graf berarah.</p>
</details>
<details>
<summary><h3>D. 0-1 BFS Menggunakan Deque (Menangani Bobot Sisi 0 dan 1 Tanpa Priority Queue)</h3></summary>
<p><strong>Catatan:</strong> Menemukan jalur terpendek pada graf berbobot biner {0, 1} dalam waktu linear O(V + E) menggunakan Deque.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menerapkan 0-1 BFS dengan aturan `push_front` untuk sisi bobot 0 dan `push_back` untuk sisi bobot 1.</p>
<h4>Poin bahasan</h4>
<ul><li>Jika bobot sisi hanya 0 dan 1, algoritma Dijkstra (Buku 05) memakan O((V+E) log V), padahal Deque cukup O(V + E)</li><li>Untuk menjaga sifat monotonik jarak di antrean: sisi bobot 0 menghasilkan jarak sama (`d + 0`), sehingga didorong ke DEPAN (`push_front`)</li><li>Sisi bobot 1 menambah jarak (`d + 1`), sehingga didorong ke BELAKANG (`push_back`)</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>0-1 BFS ialah perluasan BFS yang mengganti Queue FIFO dengan Deque untuk mempertahankan urutan jarak non-menurun ketika sisi graf hanya berbobot 0 atau 1.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Inisialisasi `dist[] = INF`, `dist[s] = 0`, `dq.push_front(s)`. Saat pop `u = dq.pop_front()`: untuk tiap `(v, w)` dengan `w in {0, 1}`: jika `dist[u] + w &lt; dist[v]`: `dist[v] = dist[u] + w`; jika `w == 0`: `dq.push_front(v)` else `dq.push_back(v)`.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada graf `0 -(1)-&gt; 1`, `0 -(1)-&gt; 2`, `2 -(0)-&gt; 3`, `1 -(1)-&gt; 3`: dari `0`, `1` dan `2` masuk belakang `dq=[1(1), 2(1)]`. Jika `2` diproses dan punya sisi bobot 0 ke `3`, `3` mendapat jarak 1 dan masuk ke DEPAN (`push_front`) sehingga `3(1)` diproses sebelum simpul jarak 2 mana pun! Latihan: Mengapa pada 0-1 BFS sebuah simpul dapat masuk ke dalam Deque lebih dari satu kali (saat jaraknya diperbaiki dari `d + 1` menjadi `d`), berbeda dengan BFS biasa?</p>
<h4>Batas Cakupan</h4>
<p>Terbatas pada bobot sisi `{0, 1}` (atau `{0, c}`); bobot positif sembarang memerlukan Priority Queue / Binary Heap di Buku 05.</p>
<h4>Keterkaitan</h4>
<p>Menghubungkan sifat monotonik Bab 8.B dengan struktur Deque Buku 01 dan menjadi batas tegas terhadap Buku 05. Sumber: Robert Sedgewick &amp; Kevin Wayne, Algorithms, 4th Ed. (2011) §4.1 &amp; §4.4; Thomas H. Cormen dkk., Introduction to Algorithms, 4th Ed. (2022) §20.2.</p>
<h4>Kesalahan umum</h4>
<p>Menandai `visited[v] = true` saat pertama kali ditemukan seperti BFS biasa alih-alih mengecek relaksasi `dist[u] + w &lt; dist[v]`, yang bisa mengunci jarak suboptimal.</p>
</details>
<details>
<summary><h3>E. Deteksi Siklus dan Pengujian Graf Bipartit (2-Coloring) Berbasis BFS Queue</h3></summary>
<p><strong>Catatan:</strong> Memanfaatkan pelapisan jarak BFS untuk mendeteksi konflik paritas ganjil-genap dan siklus pada graf.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menguji apakah suatu graf bersifat Bipartit (dapat diwarnai 2 warna) dalam O(V + E) dengan Queue BFS.</p>
<h4>Poin bahasan</h4>
<ul><li>Graf Bipartit: seluruh simpul dapat dibagi menjadi 2 kelompok warna (0 dan 1) tanpa ada sisi yang menghubungkan dua simpul sewarna</li><li>Saat BFS melangkah dari `u` ke tetangga `v`: jika `v` belum berwarna, beri warna `1 - color[u]`; jika sudah berwarna dan `color[v] == color[u]`, graf BUKAN bipartit</li><li>Untuk graf tidak terhubung, jalankan loop BFS pada setiap komponen terhubung yang masih belum diwarnai</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>BFS 2-Coloring adalah algoritma pengujian graf bipartit yang memetakan lapisan genap-ganjil BFS menjadi dua warna berselang-seling dan mendeteksi siklus berpanjang ganjil.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Inisialisasi `color = [-1]*V`. Untuk tiap `i = 0..V-1` jika `color[i] == -1`: `color[i] = 0; Q.enqueue(i)`. Saat `v` di `Adj[u]`: jika `color[v] == -1`: `color[v] = 1 - color[u]; Q.enqueue(v)`; else if `color[v] == color[u]`: return FALSE.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada segitiga `0 - 1 - 2 - 0`: mulai dari `0` (`color[0]=0`). Tetangga `1` dan `2` keduanya diberi `color=1` dan masuk Queue. Saat memproses `1`, tetangganya `2` ternyata sudah memiliki `color[2] == color[1] == 1`! Konflik langsung terdeteksi -&gt; bukan bipartit (terdapat siklus ganjil panjang 3). Latihan: Pada graf tak berarah biasa (bukan uji bipartit), bagaimana cara mendeteksi keberadaan siklus menggunakan BFS dengan melacak `parent` di Queue?</p>
<h4>Batas Cakupan</h4>
<p>Membahas pengujian bipartit dan deteksi siklus pada graf tak berarah via BFS; deteksi siklus graf berarah menggunakan warna 3-status DFS (Bab 10).</p>
<h4>Keterkaitan</h4>
<p>Menutup Bab 9 aplikasi BFS dengan memanfaatkan properti lapisan Bab 8.A–B. Sumber: Robert Sedgewick &amp; Kevin Wayne, Algorithms, 4th Ed. (2011) §4.1; Thomas H. Cormen dkk., Introduction to Algorithms, 4th Ed. (2022) §20.2.</p>
<h4>Kesalahan umum</h4>
<p>Hanya menjalankan BFS satu kali dari simpul 0, sehingga siklus ganjil pada komponen terhubung kedua yang terpisah dari simpul 0 terlewatkan.</p>
</details>
</details>

<details>
<summary><h2>Bab 10: Depth-First Search (DFS) Iteratif dengan Stack vs. BFS dengan Queue</h2></summary>
<p><strong>Catatan:</strong> Membandingkan penjelajahan mendalam berbasis Stack LIFO melawan penjelajahan melebar berbasis Queue FIFO.</p>
<details>
<summary><h3>A. Perbedaan Urutan Kunjungan DFS (Stack LIFO) vs. BFS (Queue FIFO) pada Struktur yang Sama</h3></summary>
<p><strong>Catatan:</strong> Mengamati bagaimana mengganti satu baris struktur antrean (Stack vs. Queue) mengubah perilaku penjelajahan graf secara total.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu melacak urutan kunjungan simpul DFS Iteratif versus BFS pada graf yang identik.</p>
<h4>Poin bahasan</h4>
<ul><li>Kerangka kode DFS Iteratif dan BFS hampir kembar: cukup tukar `Queue.enqueue/dequeue` menjadi `Stack.push/pop`</li><li>Queue (BFS) menjelajah melebar ke semua tetangga dekat terlebih dulu (lapisan per lapisan)</li><li>Stack (DFS) menyelam sedalam mungkin mengikuti satu cabang sampai buntu baru mundur (backtrack)</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Traversal Discipline Swap ialah fenomena di mana pergantian struktur penampung frontier dari FIFO ke LIFO mengubah strategi penelusuran graf dari pencarian jarak terpendek menjadi penelusuran kedalaman cabang.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Dari simpul 0 dengan Adj[0]=[1,2], Adj[1]=[3,4], Adj[2]=[5]: BFS Queue menghasilkan [0, 1, 2, 3, 4, 5], sedangkan DFS Stack (push berurutan) menghasilkan [0, 2, 5, 1, 4, 3].</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada graf pohon biner penuh 7 simpul (akar 1 -&gt; anak 2, 3; 2 -&gt; 4, 5; 3 -&gt; 6, 7): BFS mengunjungi [1, 2, 3, 4, 5, 6, 7] (urutan tingkat), sedangkan DFS Stack (push kiri lalu kanan) mengunjungi cabang kanan lebih dulu: [1, 3, 7, 6, 2, 5, 4]. Latihan: Mengapa DFS Stack tidak dapat dipakai untuk menjamin penemuan jalur terpendek pada graf tak berbobot?</p>
<h4>Batas Cakupan</h4>
<p>Membahas perbandingan urutan kunjungan dasar; penyamaan urutan dengan DFS rekursif dibahas pada Bab 10.C.</p>
<h4>Keterkaitan</h4>
<p>Mengontraskan Bab 8–9 (BFS) dengan peran Stack eksplisit Bab 3. Sumber: Robert Sedgewick &amp; Kevin Wayne, Algorithms, 4th Ed. (2011) §4.1; Thomas H. Cormen dkk., Introduction to Algorithms, 4th Ed. (2022) §20.2–§20.3.</p>
<h4>Kesalahan umum</h4>
<p>Mengira mengganti Queue dengan Stack pada kode BFS cukup untuk menghasilkan urutan DFS rekursif yang identik tanpa menyesuaikan penandaan `visited`.</p>
</details>
<details>
<summary><h3>B. Jebakan Klasik DFS Iteratif: Menandai Visited saat Push vs. saat Pop</h3></summary>
<p><strong>Catatan:</strong> Memahami bug duplikasi simpul dan kesalahan penelusuran cabang pada implementasi DFS berbasis Stack.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu membedakan efek penandaan `visited` saat `push` versus saat `pop` pada DFS Iteratif.</p>
<h4>Poin bahasan</h4>
<ul><li>Jika `visited[v] = true` ditandai saat `push` (seperti BFS), simpul yang sama tidak masuk ganda, tetapi cabang terakhir bisa terpotong sebelum sempat dieksplorasi dari jalur yang benar</li><li>Jika `visited[u] = true` ditandai saat `pop`, tetangga `v` dapat ter-push berkali-kali dari simpul berbeda sebelum `v` di-pop</li><li>Solusi bersih: tandai `visited` saat `pop` dan langsung lewati `if (visited[u]) continue;`, dengan ukuran Stack terikat O(E)</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Lazy Pop-Time Visitation adalah pola DFS Iteratif di mana pemeriksaan dan penandaan `visited[u]` dilakukan setelah `u = stack.pop()`, sehingga urutan penelusuran setia pada jalur terdalam.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Loop aman DFS Iteratif: S.push(start); while !S.empty(): u = S.pop(); if visited[u]: continue; visited[u] = true; proses(u); untuk v di Adj[u]: if !visited[v]: S.push(v).</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada graf berlian `0 -&gt; 1`, `0 -&gt; 2`, `1 -&gt; 3`, `2 -&gt; 3` dengan `0` start: jika kita menandai `visited` saat `push` dari `0`, `1` dan `2` ditandai; saat `2` di-pop duluan, `3` masuk. Namun jika ada sisi `1 -&gt; 2`, menandai `2` saat `push(0)` membuat `1` gagal menyambung ke `2` secara mendalam. Menandai saat `pop` membuat `0 -&gt; 1 -&gt; 2 -&gt; 3` berjalan benar, lalu duplikat `2` di Stack dilewati lewat `continue`. Latihan: Berapakah batas atas ukuran Stack pada pola `visited saat pop` jika sebuah graf memiliki V simpul dan E sisi?</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada DFS graf tak berarah dan keterjangkauan; untuk deteksi siklus graf berarah iteratif, gunakan flag fase ENTRY/EXIT seperti Bab 3.B.</p>
<h4>Keterkaitan</h4>
<p>Menjawab perbedaan halus implementasi Stack Bab 10.A vs aturan BFS Bab 8.A. Sumber: Robert Sedgewick &amp; Kevin Wayne, Algorithms, 4th Ed. (2011) §4.1; Steven S. Skiena, The Algorithm Design Manual, 3rd Ed. (2020) §7.8.</p>
<h4>Kesalahan umum</h4>
<p>Menandai `visited[u] = true` saat `pop` tanpa baris `if (visited[u]) continue;` sehingga simpul yang masuk ganda di Stack diproses berulang kali.</p>
</details>
<details>
<summary><h3>C. Meniru Urutan Kunjungan DFS Rekursif secara Persis Memakai Stack</h3></summary>
<p><strong>Catatan:</strong> Memastikan hasil DFS Iteratif identik 100% dengan DFS Rekursif untuk kebutuhan urutan pre-order dan post-order.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menerapkan teknik push tetangga dalam urutan terbalik untuk menyamai urutan DFS rekursif.</p>
<h4>Poin bahasan</h4>
<ul><li>DFS rekursif mengunjungi tetangga pertama `Adj[u][0]` lebih dulu; Stack LIFO memproses elemen yang paling akhir di-push</li><li>Agar `Adj[u][0]` berada di puncak Stack, iterasi dan push daftar tetangga `Adj[u]` dari belakang ke depan (`len-1` turun ke `0`)</li><li>Untuk mendapatkan waktu selesai (post-order / finishing time), simpan pasangan `(u, state)` seperti Bab 3.B</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Reverse-Neighbor Stack Push ialah trik menyelaraskan urutan ekspansi Stack LIFO dengan urutan iterasi maju dari fungsi rekursif.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Saat memproses `u`: for `idx = Adj[u].size() - 1` down to `0`: `v = Adj[u][idx]`; if `!visited[v]`: `S.push(v)`.</p>
<h4>Contoh &amp; latihan</h4>
<p>Misal `Adj[0] = [1, 2, 3]`, `Adj[1] = [4, 5]`. DFS rekursif mengunjungi `[0, 1, 4, 5, 2, 3]`. Jika Stack mem-push `[1, 2, 3]` maju, urutan menjadi `[0, 3, 2, 1, 5, 4]` (terbalik!). Dengan mem-push terbalik `3`, `2`, `1` (dan pada `1`: push `5`, `4`), puncak Stack adalah `1`, lalu `4`, menghasilkan `[0, 1, 4, 5, 2, 3]` persis sama. Latihan: Bagaimana cara menyimpan indeks tetangga saat ini `(u, next_edge_idx)` di Stack agar DFS Iteratif hanya memakan ruang O(V), bukan O(E)?</p>
<h4>Batas Cakupan</h4>
<p>Membahas penyamaan urutan pre-order dan post-order pada DFS; penggunaan DFS untuk SCC (Tarjan/Kosaraju) dibahas di buku algoritma graf.</p>
<h4>Keterkaitan</h4>
<p>Menggabungkan State Machine Bab 3.B dengan DFS Iteratif Bab 10.B. Sumber: Michael T. Goodrich dkk., Data Structures and Algorithms in Java, 6th Ed. (2014) §5.3 &amp; §6.1; Thomas H. Cormen dkk., Introduction to Algorithms, 4th Ed. (2022) §20.3.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap urutan DFS iteratif dengan push maju sudah sama dengan DFS rekursif ketika menguji kesamaan output traversal.</p>
</details>
<details>
<summary><h3>D. Pengurutan Topologis (Topological Sort) Algoritma Kahn Memakai Queue Derajat Masuk</h3></summary>
<p><strong>Catatan:</strong> Mengurutkan tugas-tugas berketergantungan (DAG) menggunakan antrean FIFO dan penghitung prasyarat.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu mengimplementasikan Algoritma Kahn memakai Queue dan mendeteksi keberadaan siklus ketergantungan.</p>
<h4>Poin bahasan</h4>
<ul><li>Hitung derajat masuk (`in_degree[v]`) setiap simpul: jumlah prasyarat yang harus selesai sebelum `v` boleh jalan</li><li>Masukkan semua simpul dengan `in_degree == 0` ke dalam Queue FIFO</li><li>Setiap `u` keluar Queue, tambahkan ke hasil, lalu kurangi `in_degree[v]--` tetangganya; jika menjadi `0`, masukkan `v` ke Queue</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Kahn's Topological Sort adalah algoritma berbasis Queue FIFO yang memproses graf berarah asiklik (DAG) secara bertahap dengan selalu melepaskan simpul tanpa prasyarat tersisa.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Kompleksitas: O(V + E). Jika jumlah simpul di daftar hasil `&lt; V` saat Queue kosong, berarti terdapat siklus ketergantungan (deadlock) dan pengurutan topologis mustahil dilakukan.</p>
<h4>Contoh &amp; latihan</h4>
<p>Diberikan 4 mata kuliah: `A -&gt; B`, `A -&gt; C`, `B -&gt; D`, `C -&gt; D`. Awal: `in_deg = {A:0, B:1, C:1, D:2}`, `Q = [A]`. Pop `A` -&gt; hasil `[A]`, `B:0`, `C:0` -&gt; `Q = [B, C]`. Pop `B` -&gt; `D:1`, `Q = [C]`. Pop `C` -&gt; `D:0` -&gt; `Q = [D]`. Pop `D` -&gt; hasil `[A, B, C, D]` (total 4 == V, sah!). Latihan: Apa yang harus diubah pada Algoritma Kahn jika kita ingin selalu memilih simpul ber-ID paling kecil secara leksikografis ketika ada beberapa tugas dengan `in_degree == 0`?</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada Algoritma Kahn berbasis Queue FIFO; varian berbasis DFS post-order atau Priority Queue (Buku 05) hanya disinggung sebagai pembanding.</p>
<h4>Keterkaitan</h4>
<p>Menunjukkan aplikasi Queue FIFO melampaui pencarian jarak terpendek Bab 8. Sumber: Thomas H. Cormen dkk., Introduction to Algorithms, 4th Ed. (2022) §20.4; Robert Sedgewick &amp; Kevin Wayne, Algorithms, 4th Ed. (2011) §4.2.</p>
<h4>Kesalahan umum</h4>
<p>Mengira graf bebas siklus tanpa memeriksa apakah `result.size() == V` setelah Queue kosong, sehingga mengembalikan urutan parsial yang cacat saat ada siklus.</p>
</details>
<details>
<summary><h3>E. Perbandingan Jejak Memori DFS (O(h) Kedalaman) vs. BFS (O(w) Lebar Lapisan)</h3></summary>
<p><strong>Catatan:</strong> Menganalisis konsumsi RAM puncak Stack DFS versus Queue BFS pada berbagai topologi graf.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menghitung ukuran memori puncak Stack vs. Queue pada graf berbentuk rantai dalam vs. pohon lebar.</p>
<h4>Poin bahasan</h4>
<ul><li>DFS Stack hanya menyimpan jalur aktif dari akar hingga simpul saat ini: ruang puncak O(h), dengan `h` = kedalaman maksimum</li><li>BFS Queue menyimpan seluruh simpul pada lapisan terluas: ruang puncak O(w), dengan `w` = lebar maksimum</li><li>Pada pohon biner penuh dengan N = 1.000.000 simpul: DFS butuh hanya ~20 elemen di Stack, sedangkan BFS butuh ~500.000 elemen di Queue!</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Space-Profile Duality ialah kontras penggunaan memori di mana DFS sensitif terhadap kedalaman (`h`) sedangkan BFS sensitif terhadap lebar percabangan (`w`).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pohon berfaktor cabang `b` dan tinggi `h`: total simpul `N ≈ b^h`. Memori DFS Stack = O(b * h) atau O(h). Memori BFS Queue = O(b^h) = O(N).</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada pohon permainan catur dengan faktor cabang `b = 30` dan kedalaman `h = 6`: BFS Queue harus menampung `30^6 = 729.000.000` status (~58 GB RAM jika 80 B/status -&gt; langsung OOM!). DFS Stack hanya menampung `6` level aktif (atau `6 × 30 = 180` kandidat = ~14 KB RAM). Latihan: Pada bentuk graf seperti apakah DFS justru memakan memori O(V) sedangkan BFS Queue hanya memakan O(1)?</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada jejak memori frontier (Stack vs Queue); tabel `visited` tetap berbiaya O(V) jika graf umum (bukan pohon).</p>
<h4>Keterkaitan</h4>
<p>Menyatukan analisis ruang Bab 3.D dan Bab 8.E untuk mendukung panduan keputusan Bab 10.F. Sumber: Steven S. Skiena, The Algorithm Design Manual, 3rd Ed. (2020) §7.6 &amp; §7.8; Robert Sedgewick &amp; Kevin Wayne, Algorithms, 4th Ed. (2011) §4.1.</p>
<h4>Kesalahan umum</h4>
<p>Memilih BFS pada ruang status bercabang lebar dengan kedalaman tinggi tanpa menghitung batas RAM Queue.</p>
</details>
<details>
<summary><h3>F. Panduan Memilih antara Stack (DFS) dan Queue (BFS) Berdasarkan Bentuk Masalah</h3></summary>
<p><strong>Catatan:</strong> Menyusun kriteria pemilihan yang tegas agar pengembang tidak salah memilih struktur penjelajahan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menentukan kapan wajib memakai Queue (BFS) dan kapan lebih tepat memakai Stack (DFS).</p>
<h4>Poin bahasan</h4>
<ul><li>Wajib Queue (BFS): mencari jarak terpendek (jumlah langkah minimum) pada graf tak berbobot atau menyebar dari banyak sumber serentak</li><li>Wajib/Lebih Baik Stack (DFS): mencari sembarang jalur, eksplorasi menyeluruh (backtracking), deteksi siklus graf berarah, atau memori sangat terbatas pada cabang lebar</li><li>Keduanya setara O(V + E) untuk sekadar mengecek keterhubungan (connected components) atau Flood Fill dasar</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Traversal Selection Matrix adalah panduan keputusan berbasis tujuan pencarian (optimalitas langkah vs eksplorasi mendalam) dan batas memori topologi.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Checklist cepat: butuh langkah minimum? -&gt; BFS. Pohon sangat lebar dan solusi jauh/dalam? -&gt; DFS / Iterative Deepening. Ada dependensi urutan (DAG)? -&gt; Kahn Queue.</p>
<h4>Contoh &amp; latihan</h4>
<p>Sebuah sistem navigasi gudang robot (grid 500×500) butuh rute dengan jumlah belokan/petak paling sedikit: pilih BFS Queue (menjamin optimal). Sebaliknya, modul pemecah teka-teki Sudoku yang hanya mencari 1 solusi sah di kedalaman 81 langkah: pilih DFS Stack (langsung menyelam ke kedalaman 81 tanpa menyimpan jutaan papan parsial). Latihan: Tentukan pilihan (BFS Queue atau DFS Stack) untuk masalah: 'Temukan apakah ada 1 jalan keluar dari labirin tanpa peduli panjang jalannya, dengan RAM mikrokontroler sangat kecil'!</p>
<h4>Batas Cakupan</h4>
<p>Merangkum perbandingan Stack vs Queue untuk traversal; teknik Iterative Deepening DFS (IDDFS) cukup disinggung sebagai jembatan konsep.</p>
<h4>Keterkaitan</h4>
<p>Menutup Bab 10 dan melengkapi seluruh pembahasan traversal graf Bab 8–10. Sumber: Steven S. Skiena, The Algorithm Design Manual, 3rd Ed. (2020) §7.6–§7.8; Thomas H. Cormen dkk., Introduction to Algorithms, 4th Ed. (2022) §20.2–§20.3.</p>
<h4>Kesalahan umum</h4>
<p>Memakai DFS untuk mencari rute terpendek di labirin hanya karena kodenya terasa lebih mudah ditulis secara rekursif.</p>
</details>
</details>

<details>
<summary><h2>Bab 11: Queue dalam Sistem Operasi, Penjadwalan CPU, &amp; Jaringan</h2></summary>
<p><strong>Catatan:</strong> Melihat bagaimana sistem operasi dan router jaringan mengandalkan antrean FIFO untuk mengatur ribuan proses dan paket per detik.</p>
<details>
<summary><h3>A. Antrean Siap (Ready Queue) dan Penjadwalan First-Come First-Served (FCFS) serta Efek Konvoi</h3></summary>
<p><strong>Catatan:</strong> Memahami penjadwalan CPU paling sederhana menggunakan antrean FIFO murni beserta kelemahan utamanya.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menghitung rata-rata waktu tunggu (Average Waiting Time) penjadwalan FCFS dan menjelaskan terjadinya Convoy Effect.</p>
<h4>Poin bahasan</h4>
<ul><li>Ready Queue menampung proses siap-eksekusi dalam antrean FIFO; proses paling depan mendapat CPU hingga selesai atau terblokir I/O</li><li>FCFS bersifat non-preemptif dan dijamin bebas starvation, namun sensitif terhadap urutan kedatangan</li><li>Convoy Effect terjadi ketika 1 proses CPU-bound berdurasi sangat lama menahan puluhan proses I/O-bound pendek di belakangnya</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Convoy Effect adalah penurunan utilisasi sistem secara drastis pada antrean FIFO murni akibat banyak proses singkat terpaksa mengantre di belakang satu proses berat.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Waiting Time proses ke-i = waktu_mulai_i - waktu_tiba_i. Turnaround Time = waktu_selesai_i - waktu_tiba_i.</p>
<h4>Contoh &amp; latihan</h4>
<p>Tiga proses tiba pada t = 0: P1 (burst 24 ms), P2 (3 ms), P3 (3 ms). Urutan FCFS [P1, P2, P3]: waktu tunggu P1=0, P2=24, P3=27 -&gt; rata-rata = (0+24+27)/3 = 17 ms. Jika urutan kedatangan [P2, P3, P1]: waktu tunggu = 0, 3, 6 -&gt; rata-rata hanya 3 ms (turun hampir 6×!). Latihan: Mengapa penjadwalan FCFS murni tidak cocok digunakan untuk sistem operasi interaktif seperti desktop atau ponsel?</p>
<h4>Batas Cakupan</h4>
<p>Membahas model antrean Ready Queue FCFS; teori penjadwalan real-time EDF/RMS di luar cakupan.</p>
<h4>Keterkaitan</h4>
<p>Menerapkan FIFO Bab 1.A ke domain sistem operasi dan menjadi motivasi Round-Robin Bab 11.B. Sumber: Abraham Silberschatz, Peter B. Galvin, &amp; Greg Gagne, Operating System Concepts, 10th Ed. (2018) Bab 5; Michael T. Goodrich dkk., Data Structures and Algorithms in Java, 6th Ed. (2014) §6.2.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap keadilan urutan kedatangan (FIFO) selalu menghasilkan keadilan waktu respons bagi tugas-tugas kecil.</p>
</details>
<details>
<summary><h3>B. Penjadwalan Round-Robin (Time Quantum q): Menyeimbangkan Throughput dan Waktu Respons</h3></summary>
<p><strong>Catatan:</strong> Mengatasi Convoy Effect dengan membatasi jatah waktu eksekusi per putaran pada Ready Queue melingkar.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menghitung waktu tunggu dan jumlah pergantian konteks (context switch) pada penjadwalan Round-Robin.</p>
<h4>Poin bahasan</h4>
<ul><li>Setiap proses di depan Ready Queue diberi jatah waktu maksimal `q` (Time Quantum, misal 10–100 ms)</li><li>Jika proses belum selesai saat `q` habis, timer OS menyela (preempt) proses dan memasukkannya kembali ke belakang Ready Queue (`enqueue`)</li><li>Jika `q` terlalu besar -&gt; mirip FCFS; jika `q` terlalu kecil -&gt; CPU habis untuk overhead context switch</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Round-Robin Scheduling adalah penjadwalan preemptif berbasis antrean melingkar (Circular FIFO) yang membagi waktu CPU dalam irisan kuanta `q` yang seragam.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk `n` proses dengan kuanta `q`: setiap proses dijamin mendapat giliran kembali dalam waktu tunggu maksimal `(n - 1) * q` (asumsi context switch kecil). Aturan praktis: `q` harus lebih besar daripada 80% durasi CPU burst tipikal.</p>
<h4>Contoh &amp; latihan</h4>
<p>Dengan proses sama P1(24), P2(3), P3(3) dan kuanta `q = 4 ms`: [0..4] P1(sisa 20, re-enqueue); [4..7] P2(selesai); [7..10] P3(selesai); lalu P1 lanjut hingga t=30. Waktu tunggu: P1=6, P2=4, P3=7 -&gt; rata-rata hanya 5,67 ms (turun dari 17 ms pada FCFS) dengan P2/P3 langsung responsif! Latihan: Hitung rata-rata waktu tunggu dan jumlah context switch jika `q = 2 ms` untuk P1(5 ms), P2(4 ms), P3(2 ms) yang semua tiba pada t = 0!</p>
<h4>Batas Cakupan</h4>
<p>Membahas Round-Robin satu inti CPU; penyeimbangan beban multi-core (work stealing) telah dibahas pada Deque Buku 01.</p>
<h4>Keterkaitan</h4>
<p>Menyempurnakan FCFS Bab 11.A dan menjadi komponen dasar MLFQ Bab 11.C. Sumber: Abraham Silberschatz, Peter B. Galvin, &amp; Greg Gagne, Operating System Concepts, 10th Ed. (2018) Bab 5; Robert Sedgewick &amp; Kevin Wayne, Algorithms, 4th Ed. (2011) §1.3.</p>
<h4>Kesalahan umum</h4>
<p>Memilih `q` terlalu kecil (misal `q = 0,05 ms` saat context switch memakan `0,05 ms`), sehingga 50% waktu CPU terbuang sia-sia.</p>
</details>
<details>
<summary><h3>C. Multi-Level Feedback Queue (MLFQ): Memisahkan Tugas Interaktif dari Tugas CPU-Bound</h3></summary>
<p><strong>Catatan:</strong> Menggabungkan beberapa tingkat antrean FIFO untuk memberikan respons instan pada aplikasi interaktif tanpa mengetahui durasi tugas di muka.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menjelaskan aturan promosi dan demosi proses antar-antrean dalam arsitektur MLFQ.</p>
<h4>Poin bahasan</h4>
<ul><li>MLFQ menyediakan K antrean prioritas terpisah (misal Q0 tertinggi s/d Q2 terendah), masing-masing dikelola dengan FIFO/Round-Robin</li><li>Aturan 1: tugas baru masuk ke antrean tertinggi Q0 (asumsi awal interaktif/singkat)</li><li>Aturan 2: jika tugas menghabiskan seluruh kuanta waktunya tanpa berhenti untuk I/O, ia diturunkan ke antrean lebih rendah (demosi); secara berkala semua dinaikkan ulang (priority boost) untuk cegah starvation</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Multi-Level Feedback Queue ialah sistem penjadwalan multi-antrean adaptif yang mempelajari perilaku proses (interaktif vs berat) dari riwayat pemakaian kuanta waktunya.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Kuanta sering membesar di level bawah: misal Q0 (`q = 8 ms`), Q1 (`q = 16 ms`), Q2 (`FCFS`). Eksekusi selalu memilih proses dari antrean non-kosong tertinggi.</p>
<h4>Contoh &amp; latihan</h4>
<p>Sebuah proses pengetikan editor hanya butuh 1 ms CPU sebelum menunggu ketikan berikutnya (I/O), sehingga ia selalu bertahan di Q0 dan langsung dilayani &lt; 1 ms. Sementara proses kompilasi video menghabiskan penuh 8 ms di Q0 lalu 16 ms di Q1, dan akhirnya bekerja di Q2 di latar belakang tanpa mengganggu editor. Latihan: Mengapa mekanisme 'Priority Boost' berkala wajib ada pada MLFQ?</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada arsitektur beberapa antrean FIFO bertingkat; detail CFS (Completely Fair Scheduler) Linux berbasis Red-Black Tree dibahas di buku sistem operasi / struktur pohon.</p>
<h4>Keterkaitan</h4>
<p>Mengembangkan Round-Robin Bab 11.B menuju manajemen antrean bertingkat tanpa perlu Heap penuh. Sumber: Abraham Silberschatz, Peter B. Galvin, &amp; Greg Gagne, Operating System Concepts, 10th Ed. (2018) Bab 5.</p>
<h4>Kesalahan umum</h4>
<p>Membiarkan tugas CPU-bound terkurung selamanya di antrean terbawah tanpa priority boost saat banyak tugas pendek terus berdatangan.</p>
</details>
<details>
<summary><h3>D. Antrean Paket Jaringan (Router Buffer), Tail Drop, dan Fenomena Bufferbloat</h3></summary>
<p><strong>Catatan:</strong> Memahami peran antrean FIFO pada router internet dan mengapa ukuran buffer yang terlalu besar justru merusak latensi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menghitung penundaan antrean (queuing delay) router dan menjelaskan mekanisme Tail Drop serta Bufferbloat.</p>
<h4>Poin bahasan</h4>
<ul><li>Router menyimpan paket masuk yang menunggu giliran transmisi pada antrean FIFO berkapasitas B paket</li><li>Tail Drop: ketika antrean penuh (`size == B`), paket baru yang tiba langsung dibuang (dropped), memberi sinyal ke TCP untuk melambat</li><li>Bufferbloat: jika buffer B dibuat terlalu besar, paket tidak dibuang tetapi terjebak mengantre ratusan milidetik, membuat latensi game/video call melonjak</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Bufferbloat adalah degradasi latensi jaringan akibat antrean FIFO pada router/modem berukuran berlebihan yang selalu penuh terisi paket aliran massal (bulk download).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Queuing Delay maksimum = `(B * L) / R`, dengan `B` = kapasitas buffer (paket), `L` = ukuran paket (bit), dan `R` = laju tautan keluar (bit/detik).</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada tautan 10 Mbps (`R = 10^7 bps`) dengan paket 1.500 byte (`L = 12.000 bit`): jika router memakai buffer wajar `B = 25` paket, delay maks = `(25 * 12.000) / 10^7 = 30 ms`. Jika router murah memasang buffer raksasa `B = 1.000` paket, delay melonjak menjadi `1.200 ms (1,2 detik)` saat ada unduhan aktif! Latihan: Mengapa dalam komunikasi TCP, membuang paket lebih awal (atau menandai ECN) lebih baik daripada menumpuknya di antrean FIFO raksasa?</p>
<h4>Batas Cakupan</h4>
<p>Membahas pemodelan antrean FIFO paket dan Tail Drop; algoritma Active Queue Management (CoDel/RED) di luar cakupan rinci.</p>
<h4>Keterkaitan</h4>
<p>Menghubungkan batas kapasitas Circular Buffer Buku 01 dengan perilaku jaringan nyata dan strategi Backpressure Bab 13.E. Sumber: James F. Kurose &amp; Keith W. Ross, Computer Networking: A Top-Down Approach, 8th Ed. (2020) §1.4 &amp; §3.5.</p>
<h4>Kesalahan umum</h4>
<p>Mengira memperbesar ukuran buffer router hingga ratusan megabyte selalu meningkatkan kualitas jaringan.</p>
</details>
<details>
<summary><h3>E. Manajemen I/O Disk dan Print Spooling: Memisahkan Produsen Cepat dari Perangkat Lambat</h3></summary>
<p><strong>Catatan:</strong> Menggunakan antrean FIFO sebagai penyangga asinkron antara aplikasi CPU berkecepatan tinggi dan perangkat keras lambat.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menjelaskan arsitektur Spooling dan Elevator/FIFO I/O Queue untuk meningkatkan throughput aplikasi.</p>
<h4>Poin bahasan</h4>
<ul><li>CPU menghasilkan halaman cetak atau permintaan tulis dalam hitungan milidetik, sedangkan printer/disk butuh detik hingga menit</li><li>Print Spooler menaruh seluruh berkas tugas ke dalam antrean FIFO di disk agar aplikasi pengirim langsung bebas bekerja lagi</li><li>Perangkat keras (atau daemon spooler) memproses tugas satu per satu secara berurutan tanpa konflik tumpang tindih antar-aplikasi</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>I/O Spooling Queue adalah antrean penyangga asinkron di penyimpanan persisten/memori yang memisahkan kecepatan produsen (aplikasi) dari kecepatan konsumen (perangkat lambat).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Waktu blokir aplikasi pengirim turun dari `T_cetak_fisik` menjadi `T_salin_ke_spool_queue` (umumnya &gt;1.000× lebih cepat).</p>
<h4>Contoh &amp; latihan</h4>
<p>Jika 3 pengguna mengirim dokumen 50 halaman ke printer berkecepatan 20 halaman/menit: tanpa Spooling Queue, tiap aplikasi membeku 2,5 menit menunggu kertas keluar dan teks antar-pengguna bisa tercetak campur. Dengan Spooler FIFO, ketiga dokumen masuk antrean dalam ~0,1 detik dan tercetak utuh berurutan. Latihan: Apa perbedaan antara penjadwalan I/O FIFO murni pada disk mekanis (HDD) dibanding penjadwalan berbasis posisi silinder (SCAN/Elevator)?</p>
<h4>Batas Cakupan</h4>
<p>Membahas pola Spooling FIFO dasar; algoritma disk scheduling lanjutan seperti C-SCAN di luar cakupan.</p>
<h4>Keterkaitan</h4>
<p>Menutup Bab 11 dan menjadi transisi alami ke Message Queue dan Producer-Consumer pada Bab 12.C. Sumber: Abraham Silberschatz, Peter B. Galvin, &amp; Greg Gagne, Operating System Concepts, 10th Ed. (2018) Bab 11; Michael T. Goodrich dkk., Data Structures and Algorithms in Java, 6th Ed. (2014) §6.2.</p>
<h4>Kesalahan umum</h4>
<p>Membiarkan utas antarmuka pengguna (UI thread) menulis langsung ke perangkat I/O lambat secara sinkron tanpa perantara antrean.</p>
</details>
</details>

<details>
<summary><h2>Bab 12: Arsitektur Event-Driven, Event Loop, &amp; Message Queue</h2></summary>
<p><strong>Catatan:</strong> Memahami bagaimana antrean peristiwa dan pesan menggerakkan runtime modern (JavaScript/Node.js) serta sistem terdistribusi.</p>
<details>
<summary><h3>A. Anatomi Event Loop (Call Stack + Task/Macrotask Queue + Microtask Queue)</h3></summary>
<p><strong>Catatan:</strong> Membongkar mekanisme konkurensi satu-utas (single-threaded non-blocking I/O) yang menjadi tulang punggung web modern.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu melacak urutan eksekusi kode sinkron, Promise (Microtask), dan setTimeout (Macrotask) melalui Event Loop.</p>
<h4>Poin bahasan</h4>
<ul><li>Tiga komponen utama: Call Stack (eksekusi sinkron), Microtask Queue (Promise.then, queueMicrotask), dan Macrotask/Task Queue (setTimeout, I/O, klik UI)</li><li>Event Loop bekerja berputar: jalankan seluruh Call Stack hingga kosong -&gt; kuras SELURUH Microtask Queue -&gt; ambil 1 tugas dari Macrotask Queue -&gt; ulangi</li><li>Tugas asinkron tidak memblokir Call Stack karena callback-nya ditampung oleh Queue hingga giliran tiba</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Event Loop adalah mekanisme penjadwalan siklus tunggal yang mengoordinasikan Call Stack LIFO dengan antrean tugas asinkron FIFO untuk mengeksekusi operasi non-blocking.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Siklus 1 putaran: (1) Jalankan Call Stack sampai kosong; (2) While `!MicrotaskQ.empty()`: jalankan `MicrotaskQ.dequeue()`; (3) Jika perlu, render UI; (4) Jika `!MacrotaskQ.empty()`: jalankan 1 `MacrotaskQ.dequeue()` di Call Stack.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada kode: `log('A'); setTimeout(()=&gt;log('B'), 0); Promise.resolve().then(()=&gt;log('C')); log('D');`. Call Stack mencetak `'A'` lalu `'D'`. `setTimeout` masuk MacrotaskQ `[B]`, `Promise` masuk MicrotaskQ `[C]`. Setelah Call Stack kosong, Event Loop menguras MicrotaskQ (`'C'`), baru mengambil 1 Macrotask (`'B'`). Keluaran pasti: `A, D, C, B`. Latihan: Tentukan urutan keluaran jika di dalam callback `Promise.then` pertama kita menjadwalkan `setTimeout(..., 0)` kedua dan `Promise.then` kedua!</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada model konseptual Event Loop browser/Node.js; fase internal libuv (timers/poll/check) tidak dibedah mendetail.</p>
<h4>Keterkaitan</h4>
<p>Memadukan Call Stack Bab 2 dengan dua jenis antrean FIFO Bab 1.A. Sumber: Martin Kleppmann, Designing Data-Intensive Applications (2017) Bab 11; Michael T. Goodrich dkk., Data Structures and Algorithms in Java, 6th Ed. (2014) §6.2.</p>
<h4>Kesalahan umum</h4>
<p>Mengira `setTimeout(fn, 0)` langsung berjalan segera setelah `0 ms`, padahal ia harus menunggu Call Stack kosong dan seluruh Microtask Queue habis.</p>
</details>
<details>
<summary><h3>B. Prioritas Microtask Queue vs. Macrotask Queue dan Risiko Starvation Render UI</h3></summary>
<p><strong>Catatan:</strong> Menjelaskan dampak pengurasan penuh Microtask Queue terhadap kelancaran antarmuka pengguna (frame rate 60 FPS).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu mengidentifikasi bug Microtask Starvation dan memperbaikinya dengan memecah pekerjaan ke Macrotask.</p>
<h4>Poin bahasan</h4>
<ul><li>Karena Event Loop wajib mengosongkan SELURUH Microtask Queue sebelum masuk ke tahap Render UI atau Macrotask berikutnya, microtask yang memicu microtask baru akan mengunci layar</li><li>Pada layar 60 Hz, satu frame hanya memiliki anggaran waktu `1000 / 60 = 16,67 ms`</li><li>Memecah pekerjaan berat ke potongan kecil lewat Macrotask (`setTimeout` / `requestAnimationFrame`) memberi kesempatan browser me-render UI di sela-selanya</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Microtask Starvation adalah pembekuan loop render UI dan antrean Macrotask akibat antrean Microtask terus diisi ulang secara rekursif sebelum sempat kosong.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Anggaran frame: `T_frame = 16,67 ms` (60 FPS). Jika `sum(durasi_microtasks) &gt; 16,67 ms` atau tak hingga, `dropped_frames` terjadi dan klik pengguna tidak pernah diproses.</p>
<h4>Contoh &amp; latihan</h4>
<p>Jika sebuah fungsi asinkron melakukan `function loop() { Promise.resolve().then(loop); }`, Microtask Queue tidak pernah kosong. Browser tidak pernah mencapai langkah Render maupun mengambil klik tombol 'Stop' dari Macrotask Queue—tab langsung membeku. Mengganti ke `setTimeout(loop, 0)` mengizinkan 1 render dan 1 event input di antara setiap iterasi. Latihan: Kapan pengembang sebaiknya memakai `queueMicrotask` dibanding `setTimeout(fn, 0)`?</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada penjadwalan antrean Event Loop; teknik Web Workers multi-utas di luar cakupan.</p>
<h4>Keterkaitan</h4>
<p>Melengkapi Bab 12.A dan mengontraskan starvation di Event Loop dengan starvation FCFS Bab 11.A. Sumber: Martin Kleppmann, Designing Data-Intensive Applications (2017) Bab 11; Abraham Silberschatz dkk., Operating System Concepts, 10th Ed. (2018) Bab 5.</p>
<h4>Kesalahan umum</h4>
<p>Memanggil `Promise.then` secara rekursif untuk polling status tanpa jeda sehingga memblokir seluruh event klik dan animasi.</p>
</details>
<details>
<summary><h3>C. Producer-Consumer Pattern dan Penyerapan Lonjakan Beban (Load Leveling) dengan Message Queue</h3></summary>
<p><strong>Catatan:</strong> Melindungi server pemrosesan dari trafik mendadak dengan menaruh tugas di antrean pesan perantara.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menghitung kapasitas antrean penyangga yang dibutuhkan untuk menyerap lonjakan trafik sesaat (burst).</p>
<h4>Poin bahasan</h4>
<ul><li>Tanpa Message Queue, lonjakan 10.000 permintaan/detik langsung menghantam database dan menyebabkan crash berantai</li><li>Producer (API server) cukup melakukan `enqueue(job)` dalam ~1 ms dan segera membalas klien '202 Accepted'</li><li>Consumer (Worker) menarik pekerjaan pada laju konstan yang aman bagi database, meratakan puncak beban (Load Leveling)</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Queue-Based Load Leveling adalah pola arsitektur yang menempatkan antrean FIFO asinkron antara produsen berkecepatan fluktuatif dan konsumen berkapasitas tetap.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Ukuran puncak antrean selama lonjakan durasi `T_burst` dengan laju masuk `R_in &gt; R_out`: `Q_peak = (R_in - R_out) * T_burst`. Waktu pengosongan kembali = `Q_peak / (R_out - R_normal)`.</p>
<h4>Contoh &amp; latihan</h4>
<p>Layanan pemrosesan PDF mampu memproses `R_out = 100` berkas/detik. Tiba-tiba terjadi lonjakan `R_in = 500` berkas/detik selama `T_burst = 10` detik. Message Queue menampung `(500 - 100) × 10 = 4.000` tugas di puncak. Setelah trafik kembali normal (20 berkas/detik), antrean terkuras habis dalam `4.000 / (100 - 20) = 50` detik tanpa 1 pun server tumbang! Latihan: Hitung ukuran antrean puncak dan waktu pemulihan jika `R_in = 300/s` selama 20 detik, `R_out = 120/s`, dan laju normal `R_normal = 40/s`!</p>
<h4>Batas Cakupan</h4>
<p>Membahas model matematis antrean produsen-konsumen; konfigurasi broker spesifik (RabbitMQ/SQS) di luar cakupan.</p>
<h4>Keterkaitan</h4>
<p>Mengembangkan pola Spooling Bab 11.E ke skala layanan backend dan berhubungan dengan Backpressure Bab 13.E. Sumber: Martin Kleppmann, Designing Data-Intensive Applications (2017) Bab 11; Michael T. Goodrich dkk., Data Structures and Algorithms in Java, 6th Ed. (2014) §6.2.</p>
<h4>Kesalahan umum</h4>
<p>Mengira Message Queue mempercepat waktu pemrosesan total per tugas; nyatanya ia hanya meratakan puncak beban dengan mengorbankan sedikit penundaan antre.</p>
</details>
<details>
<summary><h3>D. Dead-Letter Queue (DLQ) dan Pola Retry dengan Exponential Backoff untuk Pesan Gagal</h3></summary>
<p><strong>Catatan:</strong> Menangani pesan beracun (poison pill) yang selalu gagal diproses agar tidak menyumbat antrean utama selamanya.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu merancang alur pemindahan pesan gagal ke Dead-Letter Queue setelah batas percobaan ulang terlampaui.</p>
<h4>Poin bahasan</h4>
<ul><li>Jika 1 pesan rusak menyebabkan worker crash lalu pesan dikembalikan ke depan Queue, antrean akan macet total (Poison Pill)</li><li>Sertakan penghitung `retry_count`: jika gagal sementara, tunggu dengan jeda Exponential Backoff + Jitter sebelum dicoba ulang</li><li>Setelah `retry_count &gt;= max_retries` (misal 5×), pindahkan pesan ke Dead-Letter Queue (DLQ) agar antrean utama tetap lancar</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Dead-Letter Queue (DLQ) adalah antrean penampungan khusus bagi pesan-pesan yang gagal diproses berulang kali atau kedaluwarsa, sehingga tidak memblokir pemrosesan pesan sehat berikutnya.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Jeda retry ke-k: `delay_k = min(cap, base * 2^k) + random_jitter`. Jika `k &gt;= max_retries`: `DLQ.enqueue(msg)` dan hapus dari antrean utama.</p>
<h4>Contoh &amp; latihan</h4>
<p>Dengan `base = 1 detik`, `max_retries = 4`: pesan gagal dicoba ulang pada jeda 1s, 2s, 4s, 8s (total ~15 detik). Jika pada percobaan ke-5 tetap gagal (misal format JSON korup), pesan dipindahkan ke DLQ untuk diinspeksi insinyur, sementara 9.999 pesan lain di belakangnya langsung diproses normal. Latihan: Mengapa kita wajib menambahkan `random_jitter` pada rumus Exponential Backoff ketika ribuan pesan gagal bersamaan akibat database mati sesaat?</p>
<h4>Batas Cakupan</h4>
<p>Membahas pola keandalan antrean pesan; pengoperasian ulang pesan DLQ (replay) dilakukan oleh alat admin terpisah.</p>
<h4>Keterkaitan</h4>
<p>Melengkapi arsitektur Message Queue Bab 12.C dan mencegah stalling antrean pada Bab 17.C. Sumber: Martin Kleppmann, Designing Data-Intensive Applications (2017) Bab 11.</p>
<h4>Kesalahan umum</h4>
<p>Melakukan `requeue` langsung ke kepala antrean tanpa batas `max_retries`, yang mengubah 1 pesan rusak menjadi loop tak hingga pemakan 100% kapasitas worker.</p>
</details>
<details>
<summary><h3>E. Simulasi Kejadian Diskrit (Event-Driven Simulation) untuk Antrean Layanan Pelanggan (M/M/1)</h3></summary>
<p><strong>Catatan:</strong> Menggunakan simulasi antrean untuk memprediksi waktu tunggu dan kebutuhan jumlah pelayan sebelum sistem dibangun.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menyimulasikan antrean layanan M/M/1 dan menerapkan Hukum Little (`L = lambda * W`) untuk memvalidasi kapasitas sistem.</p>
<h4>Poin bahasan</h4>
<ul><li>Dalam antrean M/M/1 (1 loket, kedatangan laju `lambda`, layanan laju `mu`), antrean hanya stabil jika tingkat utilisasi `rho = lambda / mu &lt; 1`</li><li>Ketika `rho` mendekati 1 (misal 95% sibuk), rata-rata panjang antrean dan waktu tunggu melonjak secara non-linear (`rho / (1 - rho)`)</li><li>Hukum Little: rata-rata jumlah item dalam sistem `L = lambda * W` (berlaku untuk hampir semua sistem antrean stabil)</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Little's Law &amp; M/M/1 Queueing Model adalah alat analisis kuantitatif untuk menghubungkan laju kedatangan `lambda`, waktu tinggal rata-rata `W`, dan panjang antrean `L`.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk M/M/1 stabil (`rho = lambda / mu &lt; 1`): rata-rata pelanggan dalam sistem `L = rho / (1 - rho)`, waktu rata-rata di sistem `W = 1 / (mu - lambda)`, dan waktu tunggu di antrean `W_q = rho / (mu - lambda)`.</p>
<h4>Contoh &amp; latihan</h4>
<p>Sebuah loket kasir melayani `mu = 20` pelanggan/jam. Jika datang `lambda = 10` pelanggan/jam (`rho = 0,5`): `L = 0,5 / 0,5 = 1` pelanggan, waktu tunggu `W_q = 0,5 / 10 = 0,05` jam (3 menit). Jika kedatangan naik ke `lambda = 19` (`rho = 0,95`): `L = 0,95 / 0,05 = 19` pelanggan dan waktu tunggu meledak menjadi `0,95` jam (57 menit—19× lebih lama!). Latihan: Mengapa menargetkan utilisasi server/worker sebesar 99% justru berakibat fatal pada waktu tunggu antrean menurut rumus M/M/1?</p>
<h4>Batas Cakupan</h4>
<p>Membahas model M/M/1 dasar dan Hukum Little; simulasi multi-server kompleks berbasis Priority Queue dibahas sekilas di Bab 15 dan mendalam di Buku 05.</p>
<h4>Keterkaitan</h4>
<p>Menutup Bab 12 dengan landasan matematis untuk ukuran antrean Bab 12.C. Sumber: Robert Sedgewick &amp; Kevin Wayne, Algorithms, 4th Ed. (2011) §6.1; James F. Kurose &amp; Keith W. Ross, Computer Networking: A Top-Down Approach, 8th Ed. (2020) §1.4.</p>
<h4>Kesalahan umum</h4>
<p>Merencanakan kapasitas worker tepat sama dengan rata-rata laju kedatangan (`lambda == mu`), yang secara matematis menyebabkan panjang antrean tumbuh menuju tak hingga.</p>
</details>
</details>

<details>
<summary><h2>Bab 13: Stack dan Queue Konkuren: Sinkronisasi, Lock-Free, dan Backpressure</h2></summary>
<p><strong>Catatan:</strong> Bab 13 membahas sinkronisasi stack dan queue ketika diakses serentak oleh banyak thread, mulai dari two-lock queue, condition variable, operasi atomik CAS dan masalah ABA, false sharing cache line, hingga strategi backpressure.</p>
<details>
<summary><h3>A. Mutex Kasar vs Two-Lock Queue (Pengantar Michael–Scott)</h3></summary>
<p><strong>Catatan:</strong> Memisahkan kunci ujung kepala dan ujung ekor pada antrean FIFO agar produser dan konsumen dapat bekerja bersamaan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membandingkan bottleneck mutex tunggal (coarse-grained lock) dengan skema two-lock queue memakai simpul dummy.</p>
<h4>Poin bahasan</h4>
<ul><li>Kontensi pada mutex tunggal yang memaksa produser dan konsumen saling menunggu.</li><li>Peran simpul bayangan (dummy node) permanen untuk memisahkan pointer head dan tail.</li><li>Alur penguncian head_lock pada dequeue dan tail_lock pada enqueue secara independen.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Two-lock queue mempertahankan invarian head menunjuk simpul dummy dan tail menunjuk simpul terakhir dengan kunci terpisah L_head dan L_tail.</p>
<h4>Rumus &amp; prosedur</h4>
<p>enqueue(x): kunci L_tail -&gt; kaitkan simpul baru ke tail.next -&gt; geser tail -&gt; lepas L_tail. dequeue(): kunci L_head -&gt; baca node = head.next -&gt; geser head ke node -&gt; lepas L_head.</p>
<h4>Contoh &amp; latihan</h4>
<p>Dengan waktu critical section 50 ns untuk enqueue dan 50 ns untuk dequeue pada 1.000 pasangan operasi, mutex tunggal memakan 2.000 × 50 ns = 100.000 ns, sedangkan two-lock queue paralel hanya memakan 1.000 × 50 ns = 50.000 ns (speedup 2×). Latihan: Hitung total waktu eksekusi 500 operasi enqueue (80 ns) dan 500 dequeue (40 ns) secara serial vs paralel.</p>
<h4>Batas Cakupan</h4>
<p>Membahas two-lock queue dan pengantar struktur Michael–Scott; implementasi full wait-free reclamation ditunda ke topik sistem terdistribusi/OS lanjut.</p>
<h4>Keterkaitan</h4>
<p>Melanjutkan arsitektur antrean Event Loop dan worker pool dari Bab 12 serta menjadi dasar untuk mekanisme penungguan efisien di Subbab 13.B. Sumber: Maurice Herlihy &amp; Nir Shavit, The Art of Multiprocessor Programming (2012/2020), §10.3–§10.4; Anthony Williams, C++ Concurrency in Action, 2nd Ed. (2019), §6.2.</p>
<h4>Kesalahan umum</h4>
<p>Menghilangkan simpul dummy pada two-lock queue sehingga saat antrean berisi satu elemen, head dan tail mengalami race condition.</p>
</details>
<details>
<summary><h3>B. Condition Variable (not_empty/not_full) dan Pencegahan Deadlock</h3></summary>
<p><strong>Catatan:</strong> Menidurkan thread secara efisien saat bounded queue penuh atau kosong tanpa membuang siklus CPU.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mengganti busy-waiting dengan condition variable not_empty dan not_full serta mencegah spurious wakeup dan deadlock.</p>
<h4>Poin bahasan</h4>
<ul><li>Perbandingan busy-waiting (100% CPU) vs blocking pada antrean tunggu sistem operasi.</li><li>Mengapa predikat tunggu wajib memakai loop while, bukan percabangan if.</li><li>Urutan penguncian mutex dan pengiriman sinyal notify yang bebas lost wakeup.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Bounded blocking queue berkapasitas K memiliki predikat penuh (count == K) pada condition variable not_full dan predikat kosong (count == 0) pada not_empty.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Produser: lock(m); while (count == K) wait(not_full, m); push_back(x); count++; notify_one(not_empty); unlock(m). Konsumen melakukan simetri pada not_empty.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada antrean kapasitas K = 4 yang penuh, 2 produser tidur di not_full. Saat konsumen mengambil 1 item dan memanggil notify_all(not_full), produser pertama masuk ke slot ke-4 (count=4), sementara produser kedua mengecek ulang while (count == 4) dan kembali tidur aman tanpa overflow. Latihan: Telusuri skenario lost wakeup jika pengecekan count == 0 dilakukan sebelum mengunci mutex m.</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada pola monitor satu mutex dengan dua condition variable untuk bounded queue/stack.</p>
<h4>Keterkaitan</h4>
<p>Melengkapi pemisahan kunci head dan tail pada Subbab 13.A dan menjadi pembanding terhadap pendekatan non-blocking CAS pada Subbab 13.C. Sumber: Anthony Williams, C++ Concurrency in Action, 2nd Ed. (2019), §4.1; Abraham Silberschatz dkk., Operating System Concepts, 10th Ed. (2018), Bab 6.</p>
<h4>Kesalahan umum</h4>
<p>Memakai if (count == K) di wait(not_full) sehingga thread kedua yang bangun akibat spurious wakeup langsung menimpa slot penuh.</p>
</details>
<details>
<summary><h3>C. Operasi Atomik CAS (Compare-And-Swap) dan Masalah ABA</h3></summary>
<p><strong>Catatan:</strong> Memahami primitif lock-free Treiber Stack beserta anomali daur ulang alamat memori (ABA problem).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menjelaskan cara kerja instruksi Compare-And-Swap (CAS) dan melacak bagaimana masalah ABA merusak pointer bebas kunci.</p>
<h4>Poin bahasan</h4>
<ul><li>Semantik atomik CAS(addr, expected, new_val) dan loop retry tanpa mutex.</li><li>Treiber Stack lock-free untuk push dan pop bebas deadlock.</li><li>Anomali ABA akibat alamat memori node yang sudah dibebaskan dialokasikan kembali.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>CAS(ptr, A, B) membandingkan *ptr == A secara atomik; jika sama, *ptr diubah menjadi B dan mengembalikan true.</p>
<h4>Rumus &amp; prosedur</h4>
<p>pop(): ulangi { old = top; if (old == null) return null; next = old.next; } sampai CAS(&amp;top, old, next) bernilai true.</p>
<h4>Contoh &amp; latihan</h4>
<p>Stack berisi [A(0x100) -&gt; B(0x200) -&gt; C]. T1 membaca old=0x100, next=0x200 lalu dijeda. T2 mem-pop A, mem-pop B (free 0x200), lalu push node baru di 0x100 menunjuk C. Saat T1 bangun, CAS(&amp;top, 0x100, 0x200) sukses padahal 0x200 sudah dangling! Solusi: tagged pointer (alamat + versi 64-bit). Latihan: Hitung kemungkinan tabrakan tag jika counter versi hanya 4 bit dan ada 20 operasi pop-push di antara jeda T1.</p>
<h4>Batas Cakupan</h4>
<p>Membahas Treiber Stack dan konsep tagged pointer/hazard pointer; mekanisme RCU kernel dibahas pada topik sistem operasi.</p>
<h4>Keterkaitan</h4>
<p>Menjawab keterbatasan sinkronisasi berbasis kunci di Subbab 13.B dan berlanjut ke optimasi tata letak cache memori pada Subbab 13.D. Sumber: Maurice Herlihy &amp; Nir Shavit, The Art of Multiprocessor Programming (2012/2020), §10.6 &amp; §11.2; Anthony Williams, C++ Concurrency in Action, 2nd Ed. (2019), §7.2.</p>
<h4>Kesalahan umum</h4>
<p>Mengimplementasikan lock-free stack di C/C++ memakai CAS pointer mentah tanpa tag versi atau hazard pointer lalu menganggapnya aman.</p>
</details>
<details>
<summary><h3>D. False Sharing pada Cache Line antara Head dan Tail</h3></summary>
<p><strong>Catatan:</strong> Menghindari penurunan kinerja drastis pada ring buffer konkuren akibat head dan tail berbagi satu cache line 64 byte.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mengidentifikasi cache ping-pong antar-core CPU dan menghitung padding alignas(64) untuk mengisolasi variabel.</p>
<h4>Poin bahasan</h4>
<ul><li>Granularitas cache line prosesor modern (umumnya 64 byte).</li><li>Protokol koherensi cache (MESI) yang memicu invalidasi lintas core saat penulisan berdekatan.</li><li>Penyelarasan memori (padding / alignas(64)) pada ring buffer SPSC.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>False sharing terjadi ketika dua core memodifikasi dua variabel independen (misal head dan tail) yang kebetulan menempati blok cache line 64 byte yang sama.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Deklarasikan struct { alignas(64) atomic&lt;size_t&gt; head; alignas(64) atomic&lt;size_t&gt; tail; } sehingga jarak alamat |&amp;tail - &amp;head| &gt;= 64 byte.</p>
<h4>Contoh &amp; latihan</h4>
<p>Variabel uint64_t head (8B) di offset 0x00 dan tail (8B) di 0x08 berada di satu cache line 0x00–0x3F. Pada benchmark 10 juta pesan SPSC, false sharing memperlambat waktu dari ~45 ms (dengan padding 56 byte) menjadi ~320 ms (lebih lambat ~7×). Latihan: Tentukan ukuran padding minimum (dalam byte) di antara uint64_t head dan uint64_t tail agar terpisah pada cache line 64 byte.</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada tata letak memori cache line untuk ring buffer; NUMA-aware memory allocation berada di luar cakupan.</p>
<h4>Keterkaitan</h4>
<p>Memperdalam efisiensi perangkat keras ring buffer dari Buku 01 dan Bab 1.C serta melengkapi Subbab 13.C sebelum membahas manajemen beban lebih di Subbab 13.E. Sumber: Scott Oaks, Java Performance, 2nd Ed. (2020), Bab 9 (False Sharing); Randal E. Bryant &amp; David R. O'Hallaron, CS:APP, 3rd Ed. (2016), §6.4.</p>
<h4>Kesalahan umum</h4>
<p>Menyusun field head, tail, dan capacity berdempetan dalam satu struct karena mengira pemisahan logis variabel sudah bebas kontensi.</p>
</details>
<details>
<summary><h3>E. Strategi Backpressure: Block, Drop-Oldest, Drop-Newest, dan Reject</h3></summary>
<p><strong>Catatan:</strong> Menjaga stabilitas memori layanan saat laju kedatangan produser melampaui kapasitas pemrosesan konsumen.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Memilih dan menghitung dampak dari empat kebijakan backpressure standar pada bounded queue.</p>
<h4>Poin bahasan</h4>
<ul><li>Block (tahan produser) untuk keandalan pemrosesan batch internal.</li><li>Drop-Oldest vs Drop-Newest pada data telemetri atau streaming waktu-nyata.</li><li>Reject segera (fail-fast / HTTP 429) untuk melindungi batas RAM dan latensi API.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Laju surplus antrean Δλ = λ_in − μ_out (item/detik) menentukan kecepatan pengisian kapasitas K hingga titik saturasi t_sat = K / Δλ.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Jika Δλ &gt; 0, pemakaian memori unbounded queue tumbuh sebesar ΔM(t) = Δλ × t × ukuran_item hingga Out-Of-Memory (OOM).</p>
<h4>Contoh &amp; latihan</h4>
<p>Server menerima λ_in = 1.200 req/s, worker memproses μ_out = 800 req/s (Δλ = 400 req/s), payload 50 KB. Unbounded queue menumpuk 24.000 item = 1,2 GB dalam 60 detik hingga OOM. Dengan bounded queue K = 1.000 dan kebijakan Reject (429) setelah 2,5 detik penuh, RAM terkunci maksimal 50 MB. Latihan: Pilih kebijakan backpressure terbaik untuk (a) telemetri GPS kendaraan 10 Hz dan (b) antrean transaksi pembayaran.</p>
<h4>Batas Cakupan</h4>
<p>Membahas kebijakan backpressure pada antrean memori tunggal; protokol aliran terdistribusi seperti TCP/Kafka dibahas di bab/buku jaringan.</p>
<h4>Keterkaitan</h4>
<p>Menutup Bab 13 dengan menjembatani kapasitas antrean terbatas Subbab 13.B ke pola antrean khusus di Bab 16 dan studi kasus Worker Pool Bab 18.C. Sumber: Martin Kleppmann, Designing Data-Intensive Applications (2017), Bab 11; Brendan Gregg, Systems Performance, 2nd Ed. (2020), Bab 2.</p>
<h4>Kesalahan umum</h4>
<p>Menggunakan unbounded queue sebagai default layanan web karena mengira rata-rata trafik tidak akan pernah melampaui worker.</p>
</details>
</details>

<details>
<summary><h2>Bab 14: Simulasi Silang dan Multi-Struktur: Stack dari Queue, Queue dari Stack, serta K-Struktur</h2></summary>
<p><strong>Catatan:</strong> Bab 14 membahas kesetaraan ekspresif dan pemadatan memori: menyimulasikan stack memakai queue, menyimulasikan queue memakai stack, serta menampung dua hingga K struktur di dalam satu array tunggal.</p>
<details>
<summary><h3>A. Menyimulasikan Stack Menggunakan Dua Queue</h3></summary>
<p><strong>Catatan:</strong> Membangun perilaku LIFO di atas dua antrean FIFO dengan memilih biaya mahal di pop atau di push.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Merancang kedua skema simulasi stack dari dua queue dan menghitung jumlah perpindahan elemennya.</p>
<h4>Poin bahasan</h4>
<ul><li>Varian Push O(1), Pop O(n) dengan memindahkan n−1 elemen ke Q2 saat pop.</li><li>Varian Push O(n), Pop O(1) dengan menyisipkan elemen baru ke Q2 lalu memindahkan seluruh Q1.</li><li>Kriteria pemilihan varian berdasarkan rasio frekuensi push terhadap pop.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Dua antrean Q1 dan Q2 menyimpan n elemen sehingga elemen terakhir yang masuk selalu dapat diakses pada operasi pop berikutnya.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Varian Push O(n): enqueue(Q2, x); selama !empty(Q1) lakukan enqueue(Q2, dequeue(Q1)); tukar referensi Q1 &lt;-&gt; Q2. Pop cukup dequeue(Q1) dalam O(1).</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada varian Push O(n): push(10) -&gt; Q1=[10]; push(20) -&gt; masukkan ke Q2=[20], pindah 10 -&gt; Q1=[20,10]; push(30) -&gt; masukkan ke Q2=[30], pindah 20,10 -&gt; Q1=[30,20,10]. Total perpindahan untuk 3 push adalah 0+1+2 = 3, dan pop() langsung mengembalikan 30 dalam O(1). Latihan: Hitung total operasi dequeue+enqueue untuk 5 push berurutan diikuti 5 pop pada varian Push O(1) vs Push O(n).</p>
<h4>Batas Cakupan</h4>
<p>Simulasi konseptual antrean FIFO standar; optimasi ring buffer dibahas pada Buku 01 dan Bab 1.C.</p>
<h4>Keterkaitan</h4>
<p>Memanfaatkan primitif FIFO Bab 1 untuk membentuk semantik LIFO dan disederhanakan menjadi satu antrean pada Subbab 14.B. Sumber: Thomas H. Cormen dkk., Introduction to Algorithms, 4th Ed. (2022), §10.1 (Latihan 10.1-7); Michael T. Goodrich dkk., Data Structures and Algorithms in Java, 6th Ed. (2014), §6.1–§6.2.</p>
<h4>Kesalahan umum</h4>
<p>Lupa menukar referensi Q1 dan Q2 setelah pemindahan elemen sehingga operasi berikutnya membaca antrean kosong.</p>
</details>
<details>
<summary><h3>B. Menyimulasikan Stack Menggunakan Satu Queue (Rotasi N − 1)</h3></summary>
<p><strong>Catatan:</strong> Menghemat satu struktur antrean dengan memutar n−1 elemen lama ke belakang antrean setiap push.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mengimplementasikan stack di atas satu queue tunggal melalui rotasi siklik di tempat.</p>
<h4>Poin bahasan</h4>
<ul><li>Invarian elemen terbaru selalu berada di kepala antrean setelah rotasi.</li><li>Kompleksitas waktu Θ(n) per push dan O(1) per pop/peek.</li><li>Keunggulan efisiensi ruang O(1) memori tambahan di luar elemen.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Jika ukuran antrean sebelum push adalah k = size(Q), maka setelah enqueue(x) ukuran menjadi k + 1 dan dilakukan tepat k kali rotasi.</p>
<h4>Rumus &amp; prosedur</h4>
<p>push(x): k = size(Q); enqueue(Q, x); ulangi k kali { enqueue(Q, dequeue(Q)); }. pop(): kembalikan dequeue(Q).</p>
<h4>Contoh &amp; latihan</h4>
<p>Antrean awal Q = [20, 10] (k = 2). Saat push(30): enqueue(30) -&gt; [20, 10, 30]. Rotasi ke-1: [10, 30, 20]. Rotasi ke-2: [30, 20, 10]. Kini 30 berada di depan Q dan siap di-pop dalam O(1). Latihan: Telusuri isi antrean Q setelah urutan push(1), push(2), pop(), push(3), pop() beserta jumlah rotasi tiap langkah.</p>
<h4>Batas Cakupan</h4>
<p>Simulasi stack memakai satu antrean FIFO standar tanpa struktur bantu tambahan.</p>
<h4>Keterkaitan</h4>
<p>Meringkas penggunaan ruang dari skema dua queue di Subbab 14.A dan berpasangan dengan konstruksi kebalikannya pada Subbab 14.C. Sumber: Thomas H. Cormen dkk., Introduction to Algorithms, 4th Ed. (2022), §10.1; Robert Sedgewick &amp; Kevin Wayne, Algorithms, 4th Ed. (2011), §1.3.</p>
<h4>Kesalahan umum</h4>
<p>Memutar sebanyak n = k + 1 kali sehingga elemen baru yang baru masuk ikut tergeser kembali ke ekor antrean.</p>
</details>
<details>
<summary><h3>C. Menyimulasikan Queue Menggunakan Dua Stack (Transfer Malas O(1) Teramortisasi)</h3></summary>
<p><strong>Catatan:</strong> Membangun antrean FIFO dari stack inbox dan outbox dengan biaya rata-rata konstan per operasi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membuktikan kompleksitas O(1) teramortisasi pada simulasi queue menggunakan dua stack melalui transfer malas.</p>
<h4>Poin bahasan</h4>
<ul><li>Pemisahan peran: inbox menerima enqueue O(1), outbox melayani dequeue.</li><li>Pemindahan seluruh inbox ke outbox hanya ketika outbox kosong.</li><li>Analisis agregat dan potensial yang membuktikan batas maksimal 4 langkah per elemen.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Urutan FIFO dipulihkan oleh dua kali pembalikan LIFO: elemen di dasar inbox menjadi elemen teratas di outbox setelah ditransfer.</p>
<h4>Rumus &amp; prosedur</h4>
<p>enqueue(x): push(inbox, x). dequeue(): jika empty(outbox), selama !empty(inbox) lakukan push(outbox, pop(inbox)); kembalikan pop(outbox).</p>
<h4>Contoh &amp; latihan</h4>
<p>enqueue(1), enqueue(2), enqueue(3) -&gt; inbox=[1,2,3], outbox=[]. dequeue() pertama memindahkan 3 elemen -&gt; outbox=[3,2,1] lalu pop 1 (7 operasi). dequeue() kedua langsung pop 2 (1 operasi). Untuk m operasi campuran, setiap elemen paling banyak di-push(inbox), di-pop(inbox), di-push(outbox), di-pop(outbox) = 4 operasi, sehingga biaya teramortisasi O(1). Latihan: Tunjukkan urutan n enqueue lalu 1 dequeue terburuk Θ(n), lalu jelaskan mengapa n−1 dequeue berikutnya berjalan O(1).</p>
<h4>Batas Cakupan</h4>
<p>Analisis teramortisasi untuk dua stack; variasi persistent functional queue ditunda ke topik struktur data fungsional.</p>
<h4>Keterkaitan</h4>
<p>Menerapkan analisis teramortisasi Bab 1.D untuk membalik relasi Subbab 14.B dan mengantar ke optimasi memori array pada Subbab 14.D. Sumber: Thomas H. Cormen dkk., Introduction to Algorithms, 4th Ed. (2022), §10.1 (Latihan 10.1-6) &amp; §16.1; Robert Sedgewick &amp; Kevin Wayne, Algorithms, 4th Ed. (2011), §1.3.</p>
<h4>Kesalahan umum</h4>
<p>Memindahkan isi inbox ke outbox padahal outbox belum kosong sehingga urutan FIFO langsung teracak.</p>
</details>
<details>
<summary><h3>D. Dua Stack dalam Satu Array Statis (Tumbuh ke Dalam)</h3></summary>
<p><strong>Catatan:</strong> Memaksimalkan utilisasi memori array statis berukuran N untuk dua stack yang tumbuh saling berhadapan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Merancang tata letak two-stack in one array agar bebas fragmentasi internal hingga kapasitas penuh N.</p>
<h4>Poin bahasan</h4>
<ul><li>Stack 1 tumbuh ke kanan dari indeks −1; Stack 2 tumbuh ke kiri dari indeks N.</li><li>Syarat penuh tepat saat kedua puncak bertabrakan: top1 + 1 == top2.</li><li>Keunggulan dibanding pembagian tetap N/2 ketika beban kedua stack asimetris.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Pada array A[0..N−1], Stack 1 menempati A[0..top1] (awal top1 = −1) dan Stack 2 menempati A[top2..N−1] (awal top2 = N).</p>
<h4>Rumus &amp; prosedur</h4>
<p>push1(x): jika top1 + 1 == top2 error overflow; A[++top1] = x. push2(x): jika top1 + 1 == top2 error overflow; A[--top2] = x.</p>
<h4>Contoh &amp; latihan</h4>
<p>Untuk N = 8, top1 = −1, top2 = 8. Setelah 5 push ke Stack 1 (top1 = 4, indeks 0..4) dan 2 push ke Stack 2 (top2 = 6, indeks 6..7), tersisa 1 slot di indeks 5 (top1 + 1 = 5 &lt; 6). Satu push lagi membuat top1 + 1 == top2 sehingga seluruh 8 slot terpakai penuh 100%. Latihan: Hitung persentase memori terbuang pada pembagian kaku 50:50 dari N = 100 jika Stack 1 butuh 70 elemen dan Stack 2 hanya 10 elemen.</p>
<h4>Batas Cakupan</h4>
<p>Khusus alokasi statis dua stack dalam satu blok array kontigu.</p>
<h4>Keterkaitan</h4>
<p>Mengoptimalkan representasi array statis Buku 01 dan Bab 1.C, lalu digeneralisasi untuk banyak struktur di Subbab 14.E. Sumber: Thomas H. Cormen dkk., Introduction to Algorithms, 4th Ed. (2022), §10.1 (Latihan 10.1-2); Michael T. Goodrich dkk., Data Structures and Algorithms in Java, 6th Ed. (2014), §6.1.</p>
<h4>Kesalahan umum</h4>
<p>Menulis kondisi penuh top1 == top2 sehingga satu elemen menimpa puncak stack lain sebelum overflow dicegah.</p>
</details>
<details>
<summary><h3>E. K-Stack dan K-Queue dalam Satu Array (Array next[] dan Free-List)</h3></summary>
<p><strong>Catatan:</strong> Menampung banyak stack atau queue dalam satu kolam array tetap tanpa pemborosan ruang.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mengimplementasikan multi-struktur K-stack/K-queue dengan array data[N], next[N], top[K], dan pointer free.</p>
<h4>Poin bahasan</h4>
<ul><li>Inisialisasi free-list berantai next[i] = i + 1 dengan penutup next[N−1] = −1.</li><li>Pengalokasian indeks slot bebas saat push/enqueue dan pengembalian ke free saat pop/dequeue.</li><li>Kompleksitas waktu O(1) per operasi untuk berapapun nilai K &lt;= N.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Kolam memori terdiri atas data[N], next[N] (menyimpan tautan elemen berikutnya atau rantai slot bebas), top[K] (atau front[K]/rear[K]), dan indeks free.</p>
<h4>Rumus &amp; prosedur</h4>
<p>push(k, x): i = free; free = next[i]; data[i] = x; next[i] = top[k]; top[k] = i. pop(k): i = top[k]; top[k] = next[i]; next[i] = free; free = i.</p>
<h4>Contoh &amp; latihan</h4>
<p>Untuk N = 5, K = 3: awalnya next=[1,2,3,4,-1], free=0, top=[-1,-1,-1]. push(0, 10) memakai indeks 0 (free=1, top[0]=0); push(2, 99) memakai indeks 1 (free=2, top[2]=1); push(0, 20) memakai indeks 2 (free=3, next[2]=0, top[0]=2). Stack 0 menyimpan rantai 2 -&gt; 0 (20 -&gt; 10). Latihan: Telusuri nilai free, top[], dan next[] setelah menjalankan pop(0) lalu push(1, 55) pada contoh di atas.</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada pola free-list array tunggal untuk K-stack dan K-queue; alokator heap umum OS berada di luar cakupan.</p>
<h4>Keterkaitan</h4>
<p>Memperluas teknik pemadatan array Subbab 14.D untuk K buah struktur sekaligus serta mempersiapkan konsep pointer tautan menuju Buku 03. Sumber: Thomas H. Cormen dkk., Introduction to Algorithms, 3rd Ed. (2009), §10.3 &amp; 4th Ed. (2022), §10.1; Steven S. Skiena, The Algorithm Design Manual, 3rd Ed. (2020), §3.1.3.</p>
<h4>Kesalahan umum</h4>
<p>Lupa menautkan kembali indeks hasil pop ke kepala free-list (next[i] = free; free = i) sehingga slot memori bocor permanen.</p>
</details>
</details>

<details>
<summary><h2>Bab 15: Sekilas Priority Queue (Hanya ADT, Tanpa Detail Implementasi Heap)</h2></summary>
<p><strong>Catatan:</strong> Bab 15 memperkenalkan konsep Abstract Data Type (ADT) Priority Queue, kontrak operasinya, batas kinerja implementasi linear, serta menegaskan batas cakupan dengan Buku 05 (Heap).</p>
<details>
<summary><h3>A. Mengapa FIFO Gagal untuk Tugas Darurat dan Berbobot</h3></summary>
<p><strong>Catatan:</strong> Mengenali situasi ketika urutan kedatangan harus diganti dengan urutan urgensi atau bobot prioritas.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menjelaskan keterbatasan antrean FIFO pada beban kerja campuran dan mendefinisikan kebutuhan Priority Queue.</p>
<h4>Poin bahasan</h4>
<ul><li>Keterbatasan keadilan FIFO murni saat paket darurat tertahan di belakang tugas massal.</li><li>Dampak latensi ekor (tail latency) bagi tugas berprioritas tinggi.</li><li>Konsep pasangan (item, kunci_prioritas) sebagai dasar pengurutan.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Priority Queue adalah ADT yang mengekstrak elemen berdasarkan nilai kunci prioritas ekstrem (terkecil atau terbesar), bukan berdasarkan waktu kedatangan.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Jika antrean berisi himpunan S = {(x_i, k_i)}, maka ekstraksi memilih x_j dengan k_j = min_i(k_i) pada Min-PQ atau max_i(k_i) pada Max-PQ.</p>
<h4>Contoh &amp; latihan</h4>
<p>Di IGD: Pasien A (ringan, p=5) datang 08:00, B (demam, p=3) 08:02, C (jantung, p=1) 08:05. FIFO melayani A -&gt; B -&gt; C sehingga C tertunda 2 pasien (misal 40 menit). Min-PQ langsung melayani C (p=1) -&gt; B (p=3) -&gt; A (p=5). Latihan: Jelaskan mengapa antrean FIFO murni merusak kualitas panggilan suara VoIP ketika router juga mengirim unduhan berkas besar.</p>
<h4>Batas Cakupan</h4>
<p>Pengenalan motivasi ADT Priority Queue secara konseptual tanpa membahas implementasi struktur pohon.</p>
<h4>Keterkaitan</h4>
<p>Menjawab keterbatasan antrean FIFO dari Bab 1 dan Bab 11 pada tugas berbobot, lalu dirumuskan kontrak formalnya di Subbab 15.B. Sumber: Michael T. Goodrich dkk., Data Structures and Algorithms in Java, 6th Ed. (2014), §9.1; Robert Sedgewick &amp; Kevin Wayne, Algorithms, 4th Ed. (2011), §2.4.</p>
<h4>Kesalahan umum</h4>
<p>Memakai antrean FIFO untuk seluruh jenis tugas latar belakang dan interaktif tanpa membedakan tingkat urgensi.</p>
</details>
<details>
<summary><h3>B. Kontrak ADT Priority Queue: insert, peek, dan extract</h3></summary>
<p><strong>Catatan:</strong> Merumuskan antarmuka formal Priority Queue beserta strategi tie-breaking untuk prioritas yang sama.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mendefinisikan operasi insert, peek, extract, komparator Min-PQ/Max-PQ, dan stabilitas urutan.</p>
<h4>Poin bahasan</h4>
<ul><li>Semantik insert(item, key), peek(), dan extract() pada ADT Priority Queue.</li><li>Perbedaan konvensi Min-PQ (kunci kecil = lebih dulu) dan Max-PQ (kunci besar = lebih dulu).</li><li>Stabilitas FIFO untuk kunci seri menggunakan kunci sekunder sequence_id.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Sebuah entri ADT Priority Queue berbentuk tuple (k, seq, v) dengan komparator leksikografis pada (k, seq) agar deterministik.</p>
<h4>Rumus &amp; prosedur</h4>
<p>insert(v, k): tambah (k, ++seq_counter, v). peek(): baca elemen dengan (k, seq) terkecil. extract(): hapus dan kembalikan elemen hasil peek().</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada Min-PQ: insert('X', 2, seq=1), insert('Y', 1, seq=2), insert('Z', 2, seq=3). peek() mengembalikan 'Y' (1,2). Setelah extract() mengeluarkan 'Y', urutan berikutnya dijamin 'X' (2,1) baru 'Z' (2,3) berkat tie-breaker seq. Latihan: Tuliskan aturan komparator tuple untuk Max-PQ yang tetap mengeluarkan elemen lebih dulu masuk saat prioritasnya seri.</p>
<h4>Batas Cakupan</h4>
<p>Terbatas pada spesifikasi kontrak ADT dan komparator; struktur penyimpanan internal tidak dibahas di bab ini.</p>
<h4>Keterkaitan</h4>
<p>Merumuskan antarmuka abstrak atas motivasi Subbab 15.A dan menjadi dasar analisis kompleksitas struktur linear di Subbab 15.C. Sumber: Michael T. Goodrich dkk., Data Structures and Algorithms in Java, 6th Ed. (2014), §9.1; Thomas H. Cormen dkk., Introduction to Algorithms, 4th Ed. (2022), §6.5.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap Priority Queue otomatis stabil FIFO untuk kunci identik tanpa menambahkan nomor urut kedatangan.</p>
</details>
<details>
<summary><h3>C. Mengapa Implementasi Berbasis Array atau Linked List Gagal di O(n)</h3></summary>
<p><strong>Catatan:</strong> Membuktikan mengapa struktur linear tidak pernah bisa mencapai O(log n) pada insert sekaligus extract.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menganalisis kompleksitas implementasi linear tak terurut vs terurut sebagai alasan perlunya struktur non-linear.</p>
<h4>Poin bahasan</h4>
<ul><li>Array/list tak terurut: insert O(1), tetapi peek/extract butuh pemindaian Θ(n).</li><li>Array/list terurut: peek/extract O(1), tetapi insert butuh pencarian/geser Θ(n).</li><li>Perbandingan kuantitatif biaya komputasi pada skala n = 100.000 elemen.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Pada struktur linear, total biaya satu pasang operasi (insert + extract) selalu dibatasi bawah oleh Ω(n).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Total operasi untuk m pasangan insert-extract pada struktur linear adalah Θ(m · n), sedangkan pada struktur pohon seimbang/heap cukup Θ(m · log n).</p>
<h4>Contoh &amp; latihan</h4>
<p>Untuk n = 10⁵ elemen, implementasi linear melakukan ~10⁵ × 50.000 = 5 × 10⁹ langkah perbandingan/geser (puluhan detik), sedangkan struktur logaritmik hanya ~10⁵ × 2 × log₂(10⁵) ≈ 3,3 × 10⁶ langkah (~1.500× lebih cepat). Latihan: Hitung jumlah perbandingan terburuk untuk 1.000 insert diikuti 1.000 extract pada linked list terurut vs array tak terurut.</p>
<h4>Batas Cakupan</h4>
<p>Analisis batas kompleksitas implementasi berbasis list/array; implementasi heap dibahas di Buku 05.</p>
<h4>Keterkaitan</h4>
<p>Menguji batas kinerja implementasi linear dari kontrak Subbab 15.B dan memotivasi aplikasi konseptual di Subbab 15.D serta Heap di Buku 05. Sumber: Michael T. Goodrich dkk., Data Structures and Algorithms in Java, 6th Ed. (2014), §9.1–§9.2; Robert Sedgewick &amp; Kevin Wayne, Algorithms, 4th Ed. (2011), §2.4.</p>
<h4>Kesalahan umum</h4>
<p>Menggunakan array atau linked list terurut untuk Priority Queue berskala ribuan item aktif hingga CPU mengalami bottleneck.</p>
</details>
<details>
<summary><h3>D. Aplikasi Konseptual: Triage IGD, Penjadwalan Tugas OS, dan Pengantar Dijkstra</h3></summary>
<p><strong>Catatan:</strong> Memetakan masalah nyata berbasis bobot dan waktu ke abstraksi Min-PQ atau Max-PQ.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menunjukkan cara memakai ADT Priority Queue pada Discrete-Event Simulation, OS scheduler, dan pengantar rute terpendek.</p>
<h4>Poin bahasan</h4>
<ul><li>Discrete-Event Simulation (DES) berbasis timestamp kejadian terdekat.</li><li>Penjadwal OS berbasis prioritas dinamis atau virtual runtime terkecil.</li><li>Perbedaan BFS FIFO (graf tak berbobot) dengan Dijkstra Min-PQ (graf berbobot).</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Dalam DES, setiap kejadian direpresentasikan sebagai (t_eksekusi, handler) dalam Min-PQ sehingga waktu simulasi melompat langsung ke t_eksekusi berikutnya.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Selama !pq.empty(): (t, ev) = pq.extract(); clock = t; proses(ev) yang dapat memanggil pq.insert(t + delta, ev_baru).</p>
<h4>Contoh &amp; latihan</h4>
<p>Simulator menerima Event A (t=12 ms), Event B (t=5 ms), Event C (t=9 ms). Min-PQ mengekstrak B (t=5); B memicu Event D (t=7). Ekstraksi berikutnya berurutan D (7) -&gt; C (9) -&gt; A (12) tanpa iterasi kosong per 1 ms. Latihan: Telusuri urutan eksekusi 4 kejadian berikut pada simulator DES berbasis Min-PQ: (t=10 ms, A), (t=3 ms, B memicu E pada t=8 ms), (t=15 ms, C), dan (t=6 ms, D).</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada pola pemakaian konseptual ADT Priority Queue; bukti kebenaran penuh Dijkstra dibahas di buku teori graf.</p>
<h4>Keterkaitan</h4>
<p>Memetakan kontrak Subbab 15.B ke masalah dunia nyata setelah membuktikan batas linear Subbab 15.C, dan diakhiri penegasan batas cakupan di Subbab 15.E. Sumber: Robert Sedgewick &amp; Kevin Wayne, Algorithms, 4th Ed. (2011), §4.4 &amp; §6.1; Abraham Silberschatz dkk., Operating System Concepts, 10th Ed. (2018), Bab 5.</p>
<h4>Kesalahan umum</h4>
<p>Menggunakan FIFO queue untuk graf berbobot dengan anggapan simpul yang pertama dikunjungi pasti berbiaya minimum.</p>
</details>
<details>
<summary><h3>E. Batas Cakupan: Penyerahan Detail Binary Heap dan Fibonacci Heap ke Buku 05</h3></summary>
<p><strong>Catatan:</strong> Menegaskan garis pemisah kurikulum antara Buku 02 (ADT Priority Queue) dan Buku 05 (Implementasi Heap).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Merangkum batas materi agar pembaca mengetahui struktur lanjutan apa yang dipelajari di Buku 05.</p>
<h4>Poin bahasan</h4>
<ul><li>Cakupan Buku 02: kontrak ADT, tie-breaking, batas Ω(n) linear, dan pola aplikasi.</li><li>Cakupan Buku 05: representasi array pohon lengkap, sift-up/sift-down, heapify O(n), dan Fibonacci Heap.</li><li>Kesiapan memakai library standar (heapq / std::priority_queue) secara aman sebelum mendalami internalnya.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Buku 02 membatasi Priority Queue pada tingkat antarmuka abstrak; struktur pohon biner lengkap (2i+1, 2i+2) dan operasi decrease-key merupakan materi inti Buku 05.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Kompleksitas target Buku 05 (Binary Heap): insert O(log n), extract O(log n), build-heap O(n), peek O(1).</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada N = 10⁶ elemen, implementasi array/list linear butuh ~5 × 10⁵ langkah/operasi, sedangkan Binary Heap (Buku 05) hanya ~20 perbandingan per insert/extract dan Fibonacci Heap (Buku 05) menawarkan decrease-key O(1) teramortisasi. Latihan: Sebutkan dua operasi internal heap yang sengaja ditunda ke Buku 05 dan jelaskan fungsi singkatnya.</p>
<h4>Batas Cakupan</h4>
<p>Penegasan batas cakupan seri: TIDAK membahas detail implementasi Binary Heap, Indexed Heap, maupun Fibonacci Heap di Buku 02.</p>
<h4>Keterkaitan</h4>
<p>Menutup rangkaian Bab 15 dengan menyerahkan detail implementasi Binary Heap dan Fibonacci Heap ke Buku 05, lalu berlanjut ke varian queue khusus di Bab 16. Sumber: Thomas H. Cormen dkk., Introduction to Algorithms, 4th Ed. (2022), §6.1–§6.5; Robert Sedgewick &amp; Kevin Wayne, Algorithms, 4th Ed. (2011), §2.4.</p>
<h4>Kesalahan umum</h4>
<p>Mencoba menghafal atau mengimplementasikan kode sift-down/decrease-key sebelum memahami kontrak ADT dan sifat pohon lengkap.</p>
</details>
</details>

<details>
<summary><h2>Bab 16: Varian Queue Khusus: Delay Queue, Timing Wheel, Batching, Fair Queueing, dan Append-Log</h2></summary>
<p><strong>Catatan:</strong> Bab 16 mengulas lima pola antrean khusus yang banyak dipakai di sistem backend dan jaringan: delay queue, hashed timing wheel, batching/coalescing queue, fair queueing multi-penyewa, serta append-log queue persisten sederhana.</p>
<details>
<summary><h3>A. Delay Queue (Penundaan Waktu Eksekusi)</h3></summary>
<p><strong>Catatan:</strong> Menahan item di dalam antrean hingga waktu jatuh tempo (deliver_at) tercapai sebelum boleh diambil oleh konsumen.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Merancang antrean tunda untuk retry backoff, pembatalan pesanan otomatis, dan jadwal pengiriman pesan.</p>
<h4>Poin bahasan</h4>
<ul><li>Penyimpanan timestamp jatuh tempo deliver_at = now + delay pada setiap item.</li><li>Pemisahan antara antrean siap-proses (ready) dan mekanisme tunggu berbatas waktu.</li><li>Penanganan clock drift menggunakan monotonic clock, bukan wall-clock sistem.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Sebuah item (payload, deliver_at) hanya memenuhi syarat dequeue ketika monotonic_now() &gt;= deliver_at.</p>
<h4>Rumus &amp; prosedur</h4>
<p>sisa_tunda = max(0, head.deliver_at − monotonic_now()); jika sisa_tunda &gt; 0, konsumen tidur tepat selama sisa_tunda.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pesanan E-commerce #402 dibuat pada t = 100 s dengan batas bayar 900 s (deliver_at = 1.000 s). Worker yang memeriksa pada t = 250 s menghitung sisa_tunda = 750 s lalu tidur atau menunggu sinyal item baru yang lebih cepat jatuh tempo. Saat t = 1.000 s, item dikeluarkan untuk mengecek status pembayaran. Latihan: Jelaskan bahaya memakai waktu sistem (UTC wall clock) jika server mengalami lompatan waktu mundur 5 detik akibat sinkronisasi NTP.</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada pola antrean tunda di memori; implementasi berbasis heap skala besar dibahas di Buku 05.</p>
<h4>Keterkaitan</h4>
<p>Mengembangkan konsep penjadwalan waktu tunda dari DLQ/backoff Bab 12.D dan mendahului struktur timer O(1) pada Subbab 16.B. Sumber: Martin Kleppmann, Designing Data-Intensive Applications (2017), Bab 11; Abraham Silberschatz dkk., Operating System Concepts, 10th Ed. (2018), Bab 5.</p>
<h4>Kesalahan umum</h4>
<p>Melakukan polling loop setiap 1 ms pada antrean delay kosong atau memakai wall clock yang rentan melompat mundur saat NTP aktif.</p>
</details>
<details>
<summary><h3>B. Hashed Timing Wheel (Ember Melingkar O(1))</h3></summary>
<p><strong>Catatan:</strong> Mengelola ratusan ribu timer dan timeout koneksi dalam waktu O(1) menggunakan array ember melingkar.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Memahami cara kerja Hashed Timing Wheel sebagai alternatif ringan untuk timer skala masif di kernel dan server jaringan.</p>
<h4>Poin bahasan</h4>
<ul><li>Struktur array melingkar berisi M slot ember (bucket) dengan resolusi tick Δt.</li><li>Pemetaan waktu tunda d ke indeks slot = (current_tick + ⌊d / Δt⌋) mod M dan putaran (rounds).</li><li>Kompleksitas O(1) saat menambah timer, membatalkan timer, maupun memajukan jarum tick.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Hashed Timing Wheel adalah ring buffer berkapasitas M ember di mana setiap ember menyimpan daftar timer yang jatuh tempo pada sisa bagi slot yang sama.</p>
<h4>Rumus &amp; prosedur</h4>
<p>ticks_total = ⌊delay / Δt⌋; slot = (cursor + ticks_total) mod M; rounds = ⌊ticks_total / M⌋. Setiap tick, cursor = (cursor + 1) mod M.</p>
<h4>Contoh &amp; latihan</h4>
<p>Misalkan roda memiliki M = 8 slot, resolusi Δt = 10 ms, dan cursor saat ini di slot 2. Timer dengan delay = 130 ms membutuhkan ticks_total = 13 -&gt; slot = (2 + 13) mod 8 = 7, rounds = ⌊13 / 8⌋ = 1. Pada putaran pertama di slot 7, rounds diturunkan menjadi 0; pada putaran kedua di slot 7, timer dieksekusi. Latihan: Hitung nilai slot dan rounds untuk timer berdurasi 250 ms pada timing wheel M = 16, Δt = 5 ms, jika cursor berada di slot 10.</p>
<h4>Batas Cakupan</h4>
<p>Membahas Hashed Timing Wheel satu lapis (single-level); hierarchical timing wheel multi-lapis adalah perluasan lanjut.</p>
<h4>Keterkaitan</h4>
<p>Mengoptimalkan pengelolaan timer dari Delay Queue Subbab 16.A menggunakan prinsip ring buffer dari Buku 01 dan Bab 1.C, sebelum membahas agregasi throughput di Subbab 16.C. Sumber: Abraham Silberschatz dkk., Operating System Concepts, 10th Ed. (2018), Bab 5; James F. Kurose &amp; Keith W. Ross, Computer Networking, 8th Ed. (2020), §3.5 (Timer Management).</p>
<h4>Kesalahan umum</h4>
<p>Memilih resolusi Δt terlalu kecil (misal 1 µs) tanpa batas sehingga CPU habis hanya untuk memajukan jarum tick meskipun ember kosong.</p>
</details>
<details>
<summary><h3>C. Batching dan Coalescing Queue</h3></summary>
<p><strong>Catatan:</strong> Menggabungkan banyak item kecil menjadi satu paket besar (batch) atau melebur pembaruan berulang pada kunci yang sama.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mengurangi overhead I/O jaringan dan penulisan disk menggunakan strategi batching berbatas ukuran/waktu serta coalescing.</p>
<h4>Poin bahasan</h4>
<ul><li>Pemicu pengiriman batch: tercapainya ukuran maks B item ATAU batas waktu tunggu T_max.</li><li>Coalescing (deduplikasi): menimpa pembaruan lama untuk entity_id yang sama sebelum sempat terkirim.</li><li>Trade-off antara peningkatan throughput sistem dan tambahan latensi tunggu T_max.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Batching queue mengumpulkan hingga B item atau menunggu maksimal T_max ms sebelum menyerahkan slice [item_1..item_k] ke konsumen; coalescing queue menjaga peta posisi agar satu kunci hanya tampil satu kali di antrean.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Overhead per item turun dari C_io menjadi C_io / B. Jika laju tiba λ dan B = 100, jumlah syscall atau round-trip jaringan berkurang hingga 100×.</p>
<h4>Contoh &amp; latihan</h4>
<p>Sebuah layanan analitik menulis ke database dengan biaya 2 ms per kueri. Tanpa batching, 1.000 event membutuhkan 1.000 × 2 ms = 2.000 ms. Dengan batching B = 50 atau T_max = 20 ms, 1.000 event dikirim dalam 20 batch (20 × 2 ms = 40 ms), menghemat 98% waktu tunggu I/O. Latihan: Hitung pengurangan jumlah pembaruan jika sensor suhu mengirim 50 pembaruan untuk sensor_id=7 selama jeda 100 ms pada coalescing queue.</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada desain antrean batching/coalescing di sisi aplikasi.</p>
<h4>Keterkaitan</h4>
<p>Melengkapi strategi pengendalian beban Subbab 13.E dan berlanjut ke isolasi keadilan antrean multi-penyewa pada Subbab 16.D. Sumber: Martin Kleppmann, Designing Data-Intensive Applications (2017), Bab 11; Brendan Gregg, Systems Performance, 2nd Ed. (2020), Bab 2.</p>
<h4>Kesalahan umum</h4>
<p>Menggunakan batching tanpa batas waktu tunggu T_max sehingga saat trafik sepi, item terakhir terjebak selamanya menunggu kuota B penuh.</p>
</details>
<details>
<summary><h3>D. Fair Queueing (Antrean Adil per Penyewa dengan Round-Robin)</h3></summary>
<p><strong>Catatan:</strong> Mencegah satu penyewa (noisy neighbor) memonopoli seluruh kapasitas worker pada sistem multi-tenant.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Merancang scheduler multi-antrean per tenant yang melayani setiap antrean secara bergiliran (Round-Robin / DRR).</p>
<h4>Poin bahasan</h4>
<ul><li>Masalah noisy neighbor ketika semua penyewa digabung ke satu FIFO queue global.</li><li>Isolasi logis menggunakan satu sub-antrean FIFO per tenant_id.</li><li>Penjadwalan Round-Robin (1 item per tenant aktif) atau Deficit Round-Robin (berbasis bobot byte).</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Fair Queueing mempartisi trafik ke K antrean Q_1..Q_K berdasarkan kunci penyewa dan memutar penunjuk giliran di antara antrean yang tidak kosong.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pada Round-Robin sederhana, tiap siklus melayani maksimal 1 tugas dari setiap Q_i yang terisi; waktu tunggu tugas pertama penyewa baru dibatasi O(K_aktif × T_tugas).</p>
<h4>Contoh &amp; latihan</h4>
<p>Penyewa A mengirim 1.000 tugas berat, lalu Penyewa B mengirim 2 tugas ringan. Pada FIFO global, Penyewa B menunggu 1.000 tugas A selesai. Dengan Fair Queueing 2 antrean (Q_A dan Q_B), urutan eksekusi menjadi A1, B1, A2, B2, A3..A1000 sehingga kedua tugas B tuntas pada giliran ke-4. Latihan: Bandingkan waktu tunggu tugas pertama Penyewa B jika ada 10 penyewa aktif masing-masing mengirim 500 tugas (durasi 10 ms/tugas) pada FIFO global vs Fair Queueing.</p>
<h4>Batas Cakupan</h4>
<p>Membahas Fair Queueing dan pengantar Deficit Round-Robin; Weighted Fair Queueing berbasis heap berada di luar cakupan.</p>
<h4>Keterkaitan</h4>
<p>Menerapkan gagasan Round-Robin Bab 11.B ke banyak antrean penyewa setelah optimasi batching Subbab 16.C dan dipakai pada studi kasus Worker Pool Bab 18.C. Sumber: James F. Kurose &amp; Keith W. Ross, Computer Networking, 8th Ed. (2020), §4.2; Abraham Silberschatz dkk., Operating System Concepts, 10th Ed. (2018), Bab 5.</p>
<h4>Kesalahan umum</h4>
<p>Memakai satu antrean global untuk semua klien SaaS sehingga satu klien yang mengirim lonjakan skrip otomatis melumpuhkan semua klien lain.</p>
</details>
<details>
<summary><h3>E. Append-Log Queue Persisten Sederhana (Ringkas)</h3></summary>
<p><strong>Catatan:</strong> Menjaga data antrean agar tidak hilang saat proses mati dengan menulis urutan FIFO ke berkas append-only dan menyimpan offset baca.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Memahami prinsip dasar antrean berbasis disk (log + read_offset) sebelum melangkah ke sistem broker pesan penuh.</p>
<h4>Poin bahasan</h4>
<ul><li>Penulisan berurutan (sequential append) ke ujung berkas log agar jauh lebih cepat daripada random write.</li><li>Pelacakan posisi konsumen menggunakan pointer offset byte pada berkas.</li><li>Pemangkasan segmen lama (log compaction/rotation) setelah semua pesan ter-commit.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Append-log queue memetakan antrean FIFO ke berkas berurutan [record_0 | record_1 | ...] dengan header panjang 4 byte, menulis di tail_offset dan membaca di head_offset.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Kapasitas terpakai log = tail_offset − committed_head_offset. Operasi enqueue cukup 1× append(record) dan dequeue cukup baca di head_offset lalu majukan offset.</p>
<h4>Contoh &amp; latihan</h4>
<p>Sebuah log menyimpan pesan berukuran rata-rata 256 byte (+ 4 byte header = 260 byte). Setelah 10.000 pesan masuk, tail_offset = 2.600.000 byte (~2,6 MB). Jika konsumen sudah memproses 8.000 pesan (head_offset = 2.080.000), sisa antrean di disk adalah 2.000 pesan = 520.000 byte. Saat crash dan restart, konsumen cukup melanjutkan baca tepat dari offset 2.080.000. Latihan: Hitung nilai tail_offset baru setelah 3 pesan berukuran masing-masing 100, 150, dan 50 byte (plus header 4 byte tiap pesan) ditambahkan dari offset 0.</p>
<h4>Batas Cakupan</h4>
<p>Pengantar konseptual append-log file tunggal; replikasi partisi dan konsensus terdistribusi berada di luar cakupan.</p>
<h4>Keterkaitan</h4>
<p>Menutup Bab 16 dengan memperluas antrean RAM dari Bab 13–16 ke persistensi disk, lalu berlanjut ke aspek keamanan dan pengujian di Bab 17. Sumber: Martin Kleppmann, Designing Data-Intensive Applications (2017), Bab 11 (Partitioned Logs); Abraham Silberschatz dkk., Operating System Concepts, 10th Ed. (2018), Bab 13 (File-System Implementation).</p>
<h4>Kesalahan umum</h4>
<p>Menyimpan committed_head_offset hanya di RAM tanpa menulisnya ke disk sehingga saat restart seluruh antrean diproses ulang dari awal.</p>
</details>
</details>

<details>
<summary><h2>Bab 17: Keamanan, Pengujian, dan Debugging Stack serta Queue di Produksi</h2></summary>
<p><strong>Catatan:</strong> Bab 17 membekali insinyur dengan teknik pertahanan terhadap input berbahaya, pencegahan kebocoran memori tersembunyi, deteksi starvation, pengujian fuzzing, serta pemantauan latensi ekor p99.</p>
<details>
<summary><h3>A. Mencegah Stack Overflow pada Input Berbahaya (Batas Kedalaman)</h3></summary>
<p><strong>Catatan:</strong> Melindungi parser dan layanan dari serangan Denial-of-Service berbasis bersarang terlalu dalam.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menerapkan batas kedalaman eksplisit (max_depth) pada call stack rekursif maupun stack eksplisit.</p>
<h4>Poin bahasan</h4>
<ul><li>Kerentanan serangan input bersarang dalam (misal 100.000 kurung buka atau JSON bertingkat).</li><li>Perbedaan crash fatal OS (SIGSEGV) pada call stack vs penolakan terkendali pada explicit stack.</li><li>Penentuan ambang max_depth yang aman berdasarkan anggaran memori dan kebutuhan bisnis.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Kedalaman bersarang maksimum D_max adalah batas keras jumlah frame atau elemen aktif sebelum parser menolak input dengan kode galat terstruktur.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pada fungsi push_frame(): jika current_depth &gt;= D_max, hentikan eksekusi dan kembalikan error DepthLimitExceeded (misal HTTP 400/422).</p>
<h4>Contoh &amp; latihan</h4>
<p>Sebuah layanan API memakai parser rekursif dengan ukuran stack frame 256 byte pada thread berkapasitas 1 MB (1.048.576 byte). Batas crash fisik adalah ~4.096 tingkat. Penyerang mengirim JSON berisi 5.000 kurung '[' berturut-turut sehingga seluruh server crash. Dengan memasang batas D_max = 512 pada stack eksplisit, input ditolak bersih dalam &lt; 0,1 ms dengan pemakaian RAM maksimal 512 × 32 byte = 16 KB. Latihan: Hitung kedalaman bersarang maksimal sebelum SIGSEGV jika ukuran thread stack 2 MB dan tiap frame rekursif memakan 512 byte.</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada batas kedalaman parser dan rekursi; mitigasi eksploitasi buffer overflow biner dibahas di keamanan sistem.</p>
<h4>Keterkaitan</h4>
<p>Mengamankan mekanisme Call Stack dan parser Bab 2–5 dari input berbahaya, serta dilanjutkan dengan pencegahan kebocoran memori pada Subbab 17.B. Sumber: Randal E. Bryant &amp; David R. O'Hallaron, CS:APP, 3rd Ed. (2016), §3.7 &amp; §3.10; Alfred V. Aho dkk., Compilers, 2nd Ed. (2006), §2.4.</p>
<h4>Kesalahan umum</h4>
<p>Mempercayai input pengguna selalu wajar sehingga parser rekursif atau stack dibiarkan tumbuh tanpa batas max_depth.</p>
</details>
<details>
<summary><h3>B. Mencegah Memory Leak pada Array Stack dan Queue (Nulling Referensi)</h3></summary>
<p><strong>Catatan:</strong> Menghilangkan referensi objek usang (loitering) di slot array yang sudah di-pop atau di-dequeue agar Garbage Collector dapat membebaskan memori.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mengidentifikasi fenomena loitering pada array statis/dinamis di bahasa ber-GC dan memperbaikinya dengan pengosongan slot.</p>
<h4>Poin bahasan</h4>
<ul><li>Mengapa sekadar menggeser top-- atau head++ tidak menghapus pointer objek di dalam array.</li><li>Dampak loitering pada Java, Go, Python, atau C# ketika objek besar tetap terhubung dari root array.</li><li>Pola zeroing/nulling slot A[i] = null tepat setelah nilai diambil.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Loitering terjadi ketika sebuah struktur data menyimpan referensi ke objek yang secara logis sudah dikeluarkan sehingga GC menganggap objek tersebut masih hidup (reachable).</p>
<h4>Rumus &amp; prosedur</h4>
<p>pop(): val = A[--top]; A[top] = null; return val. dequeue(): val = A[head]; A[head] = null; head = (head + 1) mod cap; return val.</p>
<h4>Contoh &amp; latihan</h4>
<p>Sebuah array stack menampung 100.000 objek dokumen masing-masing 10 KB (total 1 GB). Setelah 99.900 kali pop(), top = 100, namun tanpa A[top] = null ke-99.900 objek di indeks 100..99.999 masih direferensikan oleh array sehingga 999 MB RAM tetap tersandera dan memicu OutOfMemoryError. Menambahkan 1 baris A[top] = null membebaskan 999 MB tersebut pada siklus GC berikutnya. Latihan: Jelaskan apakah loitering terjadi pada array bertipe primitif (misal int64[]) di Java/Go atau hanya pada array referensi/pointer.</p>
<h4>Batas Cakupan</h4>
<p>Berlaku pada bahasa dengan Garbage Collector maupun smart pointer (seperti std::shared_ptr di C++).</p>
<h4>Keterkaitan</h4>
<p>Melengkapi praktik aman implementasi array Bab 1.C dan Subbab 17.A sebelum membahas pemantauan antrean macet di Subbab 17.C. Sumber: Scott Oaks, Java Performance, 2nd Ed. (2020), Bab 7 (Heap Memory Best Practices); Robert Sedgewick &amp; Kevin Wayne, Algorithms, 4th Ed. (2011), §1.3 (Loitering).</p>
<h4>Kesalahan umum</h4>
<p>Hanya menurunkan indeks top-- pada stack berbasis array referensi lalu heran mengapa penggunaan heap RAM terus menanjak.</p>
</details>
<details>
<summary><h3>C. Mendeteksi Queue Stalling dan Starvation</h3></summary>
<p><strong>Catatan:</strong> Memantau kesehatan antrean secara proaktif melalui metrik kedalaman, usia item tertua, dan laju progres konsumen.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Merancang instrumen observabilitas untuk mendeteksi antrean macet (stalling) dan tugas yang terabaikan (starvation).</p>
<h4>Poin bahasan</h4>
<ul><li>Mengapa metrik panjang antrean saja sering menipu saat worker macet total.</li><li>Metrik Oldest-Item Age (usia item paling depan di head) sebagai indikator utama stall.</li><li>Deteksi starvation pada sistem berprioritas atau multi-tenant melalui batas waktu tunggu maksimum.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Queue stalling terjadi saat dequeue_rate == 0 sementara queue_depth &gt; 0 selama melebihi ambang waktu sehat T_stall.</p>
<h4>Rumus &amp; prosedur</h4>
<p>oldest_age = now − head.enqueued_at. Peringatan kritis dipicu bila (queue_depth &gt; 0 dan oldest_age &gt; SLA_max) atau laju konsumsi = 0.</p>
<h4>Contoh &amp; latihan</h4>
<p>Sebuah antrean memiliki kapasitas 10.000 dan saat ini hanya berisi 3 item (utilisasi 0,03%, tampak aman). Namun ketiga worker mengalami deadlock ke database sehingga oldest_age di posisi head terus naik: 10 s, 60 s, hingga 600 s. Alert berbasis queue_depth &gt; 80% gagal menyala, sedangkan alert berbasis oldest_age &gt; 30 s langsung mendeteksi kemacetan dalam 30 detik. Latihan: Rancang dua aturan alert Prometheus/metrik untuk membedakan antara lonjakan trafik normal dan consumer deadlock.</p>
<h4>Batas Cakupan</h4>
<p>Observabilitas tingkat antrean aplikasi dan worker pool.</p>
<h4>Keterkaitan</h4>
<p>Menghubungkan metrik antrean Subbab 12.E dengan pertahanan produksi Subbab 17.B serta menjadi dasar validasi otomatis di Subbab 17.D. Sumber: Brendan Gregg, Systems Performance, 2nd Ed. (2020), Bab 2 &amp; Bab 6; Martin Kleppmann, Designing Data-Intensive Applications (2017), Bab 11.</p>
<h4>Kesalahan umum</h4>
<p>Hanya memantau rata-rata panjang antrean (queue length) tanpa memantau usia item terlama di kepala antrean.</p>
</details>
<details>
<summary><h3>D. Unit Testing dan Fuzzing untuk Parser Ekspresi serta BFS/DFS</h3></summary>
<p><strong>Catatan:</strong> Memastikan kebenaran implementasi stack dan queue terhadap kasus tepi, siklus graf, dan input acak tak terduga.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menyusun suite pengujian terstruktur (boundary cases, invariant testing, dan property-based fuzzing).</p>
<h4>Poin bahasan</h4>
<ul><li>Kasus uji batas wajib: antrean kosong, 1 elemen, wrap-around penuh, dan resize berulang.</li><li>Pengujian properti (property-based testing): simulasikan urutan acak push/pop dan bandingkan dengan model referensi.</li><li>Fuzzing parser ekspresi dan penjelajah graf ber-siklus untuk menjamin tidak ada panic maupun loop tak berujung.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Property-based testing membangkitkan ratusan hingga ribuan urutan operasi acak O_1..O_m dan memverifikasi setiap keluaran serta invarian struktur terhadap model oracle sederhana.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk ring buffer kapasitas K: verifikasi invarian (tail − head + K) mod K == size dan tidak ada indeks di luar [0, K−1] pada setiap langkah fuzzing.</p>
<h4>Contoh &amp; latihan</h4>
<p>Saat menguji ring buffer kapasitas K = 4, urutan spesifik enqueue(1,2,3), dequeue(), dequeue(), enqueue(4,5) memaksa indeks tail berputar melewati batas array (wrap-around) ke indeks 0 lalu diikuti resize ke K = 8. Pengujian biasa sering melewatkan kasus saat head &gt; tail ketika resize berlangsung, sementara fuzzer 1.000 langkah menemukannya dalam &lt; 10 ms. Latihan: Sebutkan 4 kasus tepi spesifik yang wajib ada di unit test algoritma Shunting-Yard dan BFS graf.</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada pengujian fungsional dan properti untuk modul stack, queue, parser, dan penjelajahan graf.</p>
<h4>Keterkaitan</h4>
<p>Memvalidasi kebenaran parser Bab 4–5 dan BFS/DFS Bab 8–10 setelah aspek observabilitas Subbab 17.C, lalu diukur latensinya di Subbab 17.E. Sumber: Michael T. Goodrich dkk., Data Structures and Algorithms in Java, 6th Ed. (2014), §6.1–§6.2; Steven S. Skiena, The Algorithm Design Manual, 3rd Ed. (2020), §7.6.</p>
<h4>Kesalahan umum</h4>
<p>Hanya menguji skenario jalur mulus (happy path) seperti push 3 item lalu pop 3 item tanpa pernah menguji wrap-around saat penuh dan resize.</p>
</details>
<details>
<summary><h3>E. Profiling Alokasi Memori dan Tail Latency (p99) pada Queue Produksi</h3></summary>
<p><strong>Catatan:</strong> Mengukur dampak alokasi node per elemen dan penguncian antrean terhadap latensi persentil tinggi (p95/p99).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menggunakan metrik alokasi dan histogram latensi untuk mengoptimalkan antrean berkinerja tinggi.</p>
<h4>Poin bahasan</h4>
<ul><li>Mengapa metrik rata-rata (mean) menyembunyikan lonjakan latensi p99 akibat GC pause atau resize.</li><li>Perbandingan alokasi per-node (linked queue) vs alokasi pra-alokasi kontigu (ring buffer).</li><li>Strategi meminimalkan varians latensi: pre-sizing, arena/ring buffer, dan pengurangan kontensi kunci.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Latensi persentil ke-99 (p99) adalah ambang waktu di mana 99% permintaan selesai di bawah nilai tersebut dan 1% terburuk berada di atasnya.</p>
<h4>Rumus &amp; prosedur</h4>
<p>T_total = T_tunggu_antrean + T_layanan; ketika utilisasi ρ mendekati 1, lonjakan varians waktu layanan atau GC langsung melipatgandakan p99.</p>
<h4>Contoh &amp; latihan</h4>
<p>Sebuah linked queue memproses 50.000 pesan/detik dengan latensi rata-rata 0,2 ms. Namun setiap enqueue mengalokasikan node baru di heap, memicu Stop-The-World GC setiap 12 detik selama 45 ms—membuat p99 melonjak ke 48 ms. Beralih ke ring buffer pra-alokasi berkapasitas 65.536 slot menghilangkan alokasi node di hot path dan menurunkan p99 dari 48 ms menjadi 0,9 ms. Latihan: Hitung berapa banyak alokasi objek heap yang dihemat per menit pada throughput 20.000 msg/s jika beralih dari linked queue ke ring buffer statis.</p>
<h4>Batas Cakupan</h4>
<p>Profiling latensi dan alokasi memori pada implementasi stack/queue.</p>
<h4>Keterkaitan</h4>
<p>Menutup Bab 17 dengan menghubungkan alokasi memori Subbab 17.B dan pengujian Subbab 17.D ke dampak p99 produksi sebelum studi kasus terpadu di Bab 18. Sumber: Brendan Gregg, Systems Performance, 2nd Ed. (2020), Bab 12 (Benchmarking); Scott Oaks, Java Performance, 2nd Ed. (2020), Bab 2 &amp; Bab 7.</p>
<h4>Kesalahan umum</h4>
<p>Mengukur performa antrean hanya menggunakan rata-rata latensi pada beban rendah lalu terkejut saat p99 meledak di jam sibuk produksi.</p>
</details>
</details>

<details>
<summary><h2>Bab 18: Studi Kasus Terpadu, Matriks Keputusan, dan Jembatan ke Buku 03</h2></summary>
<p><strong>Catatan:</strong> Bab 18 menyatukan seluruh konsep Buku 02 melalui tiga studi kasus end-to-end, menyajikan matriks keputusan pemilihan struktur data, serta membuka transisi menuju Buku 03 (Linked List Lanjut dan Pohon Dasar).</p>
<details>
<summary><h3>A. Studi Kasus 1: Kalkulator Ilmiah Berbasis Shunting-Yard, AST, dan Penanganan Galat</h3></summary>
<p><strong>Catatan:</strong> Merangkai tokenisasi, konversi Shunting-Yard, pembangunan pohon sintaks (AST), dan pelaporan galat posisi dalam satu alur terpadu.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mengintegrasikan stack operator, stack operan/AST, dan validasi kurung dari Bab 4 dan Bab 5 menjadi mesin ekspresi lengkap.</p>
<h4>Poin bahasan</h4>
<ul><li>Pipeline 3 tahap: Lexer -&gt; Shunting-Yard (RPN/AST) -&gt; Evaluator dengan penangkapan galat.</li><li>Penanganan operator uner (minus depan), asosiatif kanan (^), dan fungsi multi-argumen.</li><li>Pelaporan galat yang akurat beserta indeks token saat kurung tak seimbang atau pembagian nol.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Alur kompilasi ekspresi memetakan string masukan ke deretan token T_1..T_m, menyusun simpul AST di stack nilai berdasarkan aturan presedensi di stack operator, lalu mengevaluasi AST secara deterministik.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Setiap operasi biner yang keluar dari stack operator mengambil dua sub-pohon (right = pop(val); left = pop(val)) lalu men-push simpul Node(op, left, right).</p>
<h4>Contoh &amp; latihan</h4>
<p>Masukan: '-(3 + 4 * 2) ^ 2'. Lexer mengenali '-' di awal sebagai uner u- dengan presedensi di bawah '^'. Shunting-Yard menghasilkan RPN: [3, 4, 2, *, +, 2, ^, u-]. Pembangunan AST menumpuk simpul hingga membentuk pohon berakar 'u-' dengan anak '^(+(3, *(4, 2)), 2)' = 11^2 = 121, lalu dinegasikan menjadi -121. Jika masukan '3 + * 2', stack nilai hanya punya 1 operan saat '*' diproses sehingga galat SyntaxError pada token ke-3 langsung dilaporkan. Latihan: Telusuri isi stack operator dan stack simpul AST saat memproses ekspresi '3 + 2 ^ 2 ^ 3 / -4'.</p>
<h4>Batas Cakupan</h4>
<p>Studi kasus integrasi compiler mini untuk ekspresi aritmetika; parsing bahasa pemrograman penuh menjadi cakupan buku teknik kompilasi.</p>
<h4>Keterkaitan</h4>
<p>Menyatukan materi RPN, Shunting-Yard, dan AST dari Bab 4 serta stack mesin Bab 5.C–D, dan berlanjut ke studi kasus graf pada Subbab 18.B. Sumber: Alfred V. Aho dkk., Compilers: Principles, Techniques, and Tools, 2nd Ed. (2006), §2.5; Robert Sedgewick &amp; Kevin Wayne, Algorithms, 4th Ed. (2011), §1.3.</p>
<h4>Kesalahan umum</h4>
<p>Tidak memvalidasi kecukupan operan di stack nilai saat membentuk simpul AST operator biner atau mengabaikan sisa token setelah evaluasi sehingga ekspresi cacat gagal tanpa lokasi galat.</p>
</details>
<details>
<summary><h3>B. Studi Kasus 2: Penyelesai Labirin Multi-Source BFS dan Rekonstruksi Jalur</h3></summary>
<p><strong>Catatan:</strong> Menggabungkan Multi-Source BFS pada grid 2D dengan rekonstruksi lintasan balik untuk menemukan rute tercepat keluar dari bahaya.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Memadukan teknik antrean BFS Bab 8–9 untuk menyelesaikan simulasi labirin dengan banyak titik awal sekaligus.</p>
<h4>Poin bahasan</h4>
<ul><li>Inisialisasi serentak seluruh sumber (pintu keluar atau titik api) pada dist = 0 di satu queue.</li><li>Ekspansi gelombang serempak lapis demi lapis pada grid 4-arah dengan array visited/dist.</li><li>Rekonstruksi lintasan terpendek dari simpul tujuan ke sumber melalui array parent[].</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Pada grid R × C, Multi-Source BFS memasukkan seluruh himpunan sumber S_0 dengan dist[s] = 0 ke dalam queue awal sebelum loop utama dimulai.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk setiap sel (r, c) yang keluar dari queue, tetangga (nr, nc) yang valid dan belum dikunjungi diisi dist[nr][nc] = dist[r][c] + 1 serta parent[nr][nc] = (r, c).</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada grid 3×4 dengan dua pintu keluar E1=(0,0) dan E2=(2,3), keduanya masuk ke queue dengan dist=0. Setelah gelombang menyebar, sel tengah (1,2) mendapat dist=2 dari E2 (parent (2,2) -&gt; (2,3)). Menelusuri parent[] dari (1,2) menghasilkan jalur terpendek (1,2) -&gt; (2,2) -&gt; (2,3) sepanjang 2 langkah. Total kompleksitas waktu tetap O(R × C) hanya sekali sapuan. Latihan: Telusuri matriks dist[][] pada grid 3×3 bebas halangan jika titik sumber S = {(0,0), (2,2)}.</p>
<h4>Batas Cakupan</h4>
<p>Studi kasus BFS grid tak berbobot; labirin berbobot biaya berbeda memerlukan 0-1 BFS (Deque) atau Dijkstra (Buku 05).</p>
<h4>Keterkaitan</h4>
<p>Mengintegrasikan Multi-Source BFS dan rekonstruksi jalur Bab 8–9 setelah studi kasus compiler Subbab 18.A, lalu beralih ke arsitektur worker pada Subbab 18.C. Sumber: Thomas H. Cormen dkk., Introduction to Algorithms, 4th Ed. (2022), §20.2 (Breadth-First Search); Steven S. Skiena, The Algorithm Design Manual, 3rd Ed. (2020), §7.6.</p>
<h4>Kesalahan umum</h4>
<p>Menjalankan BFS terpisah untuk setiap sumber hingga kompleksitas membengkak menjadi O(|S| × R × C), padahal cukup satu kali Multi-Source BFS.</p>
</details>
<details>
<summary><h3>C. Studi Kasus 3: Worker Pool dengan Fair Queueing, Bounded Backpressure, dan DLQ</h3></summary>
<p><strong>Catatan:</strong> Merancang arsitektur antrean tugas produksi yang tahan lonjakan trafik, adil antar-klien, dan aman dari pesan beracun.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menggabungkan bounded queue, fair queueing (Bab 16), retry backoff, dan Dead-Letter Queue (Bab 12) dalam satu worker pool.</p>
<h4>Poin bahasan</h4>
<ul><li>Penerimaan tugas ke sub-antrean per tenant dengan batas total kapasitas global K_max.</li><li>Penolakan fail-fast (HTTP 429) saat K_max penuh dan penjadwalan Round-Robin oleh worker pool.</li><li>Mekanisme retry berbatas N_max lalu pemindahan ke DLQ untuk pesan yang selalu gagal.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Arsitektur worker pool memisahkan antrean masuk per penyewa Q_tenant dengan batas global Σ|Q_i| &lt;= K_max, scheduler Fair Round-Robin, serta jalur DLQ bagi pesan dengan retry_count &gt; N_max.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Waktu tunggu maksimum penjadwalan adil ~ K_aktif × T_rata2, sedangkan batas RAM dijamin &lt;= K_max × ukuran_pesan.</p>
<h4>Contoh &amp; latihan</h4>
<p>Sistem menetapkan K_max = 1.000 tugas dan N_max = 3 retry. Saat Tenant A membanjiri 950 tugas dan Tenant B mengirim 10 tugas, total 960 &lt;= 1.000 diterima; worker melayani B secara bergiliran tanpa tertimbun A. Permintaan ke-1.001 ditolak dengan HTTP 429 (RAM aman), dan 1 tugas rusak yang gagal 3× otomatis dipindah ke DLQ agar tidak memblokir worker. Latihan: Identifikasi komponen mana yang gagal jika satu tugas dengan payload korup berhasil membuat seluruh worker pool terus me-restart tanpa henti.</p>
<h4>Batas Cakupan</h4>
<p>Studi kasus desain worker pool dalam satu proses; sistem antrean terdistribusi lintas mesin dibahas di buku arsitektur sistem.</p>
<h4>Keterkaitan</h4>
<p>Menyatukan DLQ Bab 12.D, backpressure Bab 13.E, dan Fair Queueing Bab 16.D sebelum merangkum seluruh struktur ke matriks keputusan Subbab 18.D. Sumber: Martin Kleppmann, Designing Data-Intensive Applications (2017), Bab 11; Anthony Williams, C++ Concurrency in Action, 2nd Ed. (2019), Bab 9 (Thread Pools).</p>
<h4>Kesalahan umum</h4>
<p>Membiarkan tugas gagal dikembalikan ke kepala antrean tanpa batas retry sehingga satu pesan rusak memblokir seluruh worker pool selamanya.</p>
</details>
<details>
<summary><h3>D. Matriks Keputusan: Stack vs FIFO Queue vs Deque vs Monotonic Stack vs Priority Queue</h3></summary>
<p><strong>Catatan:</strong> Menyediakan panduan ringkas untuk memilih struktur antrean atau tumpukan yang tepat berdasarkan pola akses dan kompleksitas.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membandingkan kelima struktur data utama Buku 02 beserta penanda kapan harus beralih ke Priority Queue (Buku 05).</p>
<h4>Poin bahasan</h4>
<ul><li>Stack (LIFO): untuk undo/redo, parsing, call stack, dan backtracking/DFS.</li><li>FIFO Queue: untuk antrean tugas adil, BFS jarak minimum tak berbobot, dan buffering aliran.</li><li>Deque vs Monotonic Stack vs Priority Queue: sliding window/0-1 BFS, NGE O(n), dan urutan berbobot.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Matriks keputusan memetakan pola masalah (urutan keluaran, operasi ujung yang diizinkan, dan kriteria pemilihan elemen) ke struktur data optimal.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Aturan cepat: (1) Elemen terbaru keluar dulu -&gt; Stack; (2) Terlama keluar dulu -&gt; FIFO Queue; (3) Dua ujung + sliding window -&gt; Deque; (4) Cari terdekat lebih besar/kecil O(n) -&gt; Monotonic Stack; (5) Berbobot/prioritas -&gt; Priority Queue (implementasi Heap di Buku 05).</p>
<h4>Contoh &amp; latihan</h4>
<p>Bandingkan empat masalah berikut pada N = 10⁵: (a) Evaluasi kurung -&gt; Stack O(N); (b) Rute grid tanpa bobot -&gt; FIFO Queue O(N); (c) Maksimum sliding window ukuran k -&gt; Deque Monoton O(N); (d) Rute terpendek berbobot -&gt; Priority Queue O((V+E) log V) via Buku 05. Memakai struktur yang salah pada (c) atau (d) menurunkan kinerja ke O(N·k) atau salah hasil. Latihan: Tentukan struktur paling tepat dari matriks untuk: (1) tombol Back/Forward peramban, (2) penjadwalan timer jaringan O(1), dan (3) menghitung luas persegi panjang terbesar di histogram.</p>
<h4>Batas Cakupan</h4>
<p>Sintesis seluruh struktur yang dibahas di Buku 02 beserta batasannya terhadap Buku 05.</p>
<h4>Keterkaitan</h4>
<p>Mensintesis kriteria pemilihan dari Bab 1–17 setelah studi kasus Bab 18.A–C dan menjadi pijakan sebelum transisi ke Buku 03 pada Subbab 18.E. Sumber: Thomas H. Cormen dkk., Introduction to Algorithms, 4th Ed. (2022), §10.1; Steven S. Skiena, The Algorithm Design Manual, 3rd Ed. (2020), §3.1–§3.2.</p>
<h4>Kesalahan umum</h4>
<p>Menggunakan satu struktur serbaguna (misal selalu memakai list/array dinamis dengan pop(0)) untuk semua kasus hingga muncul bottleneck O(n²).</p>
</details>
<details>
<summary><h3>E. Ringkasan Buku 02 dan Jembatan ke Buku 03 (Linked List Lanjut dan Pohon Dasar)</h3></summary>
<p><strong>Catatan:</strong> Merangkum benang merah efisiensi struktur linear terbatas dan mengantarkan pembaca ke struktur bercabang di Buku 03.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menutup Buku 02 dengan peta kompetensi yang telah dicapai serta prasyarat menuju Buku 03 dan Buku 05.</p>
<h4>Poin bahasan</h4>
<ul><li>Rekapitulasi pilar Buku 02: semantik LIFO/FIFO, call stack, ekspresi, BFS/DFS, sistem operasi, dan konkurensi.</li><li>Mengapa struktur linear ujung-terbatas (stack/queue) tidak cukup untuk pencarian cepat O(log n) di tengah data.</li><li>Peta kelanjutan seri: Buku 03 (Linked List Lanjut &amp; Pohon Dasar) dan Buku 05 (Heap &amp; Priority Queue).</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Stack dan Queue membatasi akses hanya pada satu atau dua ujung demi mencapai operasi O(1), sedangkan pencarian, penyisipan tengah, dan relasi hierarkis membutuhkan pointer bebas dan percabangan pohon.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Transisi kompleksitas: Akses ujung O(1) (Buku 02) -&gt; Navigasi pointer fleksibel &amp; struktur hierarkis O(h) (Buku 03) -&gt; Struktur prioritas array-tree O(log n) (Buku 05).</p>
<h4>Contoh &amp; latihan</h4>
<p>Dengan menyelesaikan 18 bab Buku 02, pembaca mampu merancang ring buffer O(1) berkapasitas aman, mengubah rekursi menjadi iterasi, membangun parser Shunting-Yard, menyelesaikan masalah graf via BFS/DFS, serta mengamankan antrean konkuren. Langkah selanjutnya di Buku 03 memindahkan fokus dari akses dua ujung ke struktur pointer bercabang dan pohon biner dasar. Latihan: Jelaskan mengapa pencarian nilai acak x di dalam Stack atau Queue selalu membutuhkan waktu O(n), dan struktur apa di buku berikutnya yang mengatasinya.</p>
<h4>Batas Cakupan</h4>
<p>Penutup kurikulum Buku 02 dan pengantar ke Buku 03 dalam rumpun Struktur Data.</p>
<h4>Keterkaitan</h4>
<p>Menutup keseluruhan Buku 02 dengan menghubungkan matriks keputusan Subbab 18.D ke Buku 03 (Linked List Lanjut dan Pohon Dasar) serta Buku 05 (Heap dan Priority Queue). Sumber: Thomas H. Cormen dkk., Introduction to Algorithms, 4th Ed. (2022), §10.1–§10.4; Michael T. Goodrich dkk., Data Structures and Algorithms in Java, 6th Ed. (2014), §6–§8.</p>
<h4>Kesalahan umum</h4>
<p>Melompat ke struktur pohon dan graf kompleks tanpa menguasai mekanisme eksplisit stack (DFS/backtracking) dan FIFO queue (BFS) terlebih dahulu.</p>
</details>
</details>
