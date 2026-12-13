<h1>Array, Linked List, dan Deque</h1>

<h2>Daftar Bab Buku 01</h2>

<p><strong>Batas Cakupan:</strong> Array (statik, dinamis); singly/doubly/circular linked list; stack, queue, circular buffer, dan deque; manajemen memori serta aplikasi (buffer, antrean, rate limiter, persisten imutabel). TIDAK membahas tree dan graph (dibahas di Buku 04 dan Buku 11).</p>

<details>
<summary><h2>Bab 1: Peta Struktur Data Linear, Model Memori, &amp; Analisis Kompleksitas</h2></summary>
<p><strong>Catatan:</strong> Memahami landasan organisasi memori linear antara blok kontigu dan simpul tertaut sebelum membangun struktur data konkret.</p>
<details>
<summary><h3>A. Taksonomi Struktur Data Linear: Kontigu (Array) vs. Tertaut (Linked List)</h3></summary>
<p><strong>Catatan:</strong> Membandingkan dua paradigma dasar penyimpanan urutan elemen dalam memori komputer.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membedakan struktur data kontigu dan tertaut berdasarkan tata letak memori, kecepatan akses, dan biaya modifikasi.</p>
<h4>Poin bahasan</h4>
<ul><li>Struktur kontigu (Array): elemen tersimpan bersebelahan pada satu blok alamat memori tunggal</li><li>Struktur tertaut (Linked List): elemen tersebar di heap dan dihubungkan melalui pointer eksplisit</li><li>Trade-off utama: akses acak O(1) vs. sisip/hapus lokal O(1) tanpa menggeser elemen lain</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Struktur Data Linear ialah koleksi elemen terurut secara sekuensial di mana setiap elemen (selain ujung) memiliki tepat satu pendahulu dan satu penerus logis.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pilih struktur kontigu jika rasio baca acak tinggi dan ukuran stabil; pilih struktur tertaut jika penyisipan atau penghapusan di ujung/tengah berulang dengan referensi simpul tersedia.</p>
<h4>Contoh &amp; latihan</h4>
<p>Menyimpan 1.000.000 bilangan bulat 64-bit (8 byte) pada array kontigu memakan tepat 8.000.000 byte (~7,63 MB) dengan akses elemen ke-500.000 langsung dalam 1 langkah. Pada singly linked list dengan pointer 64-bit (8 byte), tiap simpul memakan 16 byte sehingga total ruang membengkak 2× menjadi 16.000.000 byte (~15,26 MB) dan akses indeks ke-500.000 memerlukan 500.000 lompatan pointer. Latihan: Sebutkan dua kasus di mana linked list tetap unggul meski konsumsi memorinya dua kali lipat array.</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada taksonomi linear dasar; struktur non-linear seperti pohon dan graf dibahas di Buku 04 dan Buku 11.</p>
<h4>Keterkaitan</h4>
<p>Menjadi kerangka perbandingan untuk seluruh Bab 2 hingga Bab 15. Sumber: Steven S. Skiena, The Algorithm Design Manual, 3rd Ed. (2020) §3.1; Thomas H. Cormen dkk., Introduction to Algorithms, 4th Ed. (2022) §10.1–§10.2.</p>
<h4>Kesalahan umum</h4>
<p>Mengira linked list selalu lebih hemat memori daripada array karena tidak mengalokasikan kapasitas cadangan.</p>
</details>
<details>
<summary><h3>B. Representasi Memori RAM, Alamat Fisik, &amp; Lokalitas Cache (Spatial vs. Temporal Locality)</h3></summary>
<p><strong>Catatan:</strong> Menjelaskan mengapa hierarki cache CPU modern sangat memengaruhi performa struktur data linear.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menganalisis dampak spatial locality dan cache line 64 byte terhadap kecepatan iterasi array dibanding linked list.</p>
<h4>Poin bahasan</h4>
<ul><li>Hierarki memori: Register (~0,3 ns), L1 Cache (~1 ns), L2/L3 Cache (~4–15 ns), dan RAM (~80–100 ns)</li><li>Cache Line (umumnya 64 byte): CPU menarik satu blok kontigu sekaligus saat terjadi cache miss</li><li>Spatial Locality tinggi pada array memicu hardware prefetcher, sedangkan pointer chasing pada linked list sering memicu cache miss</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Spatial Locality ialah kecenderungan program mengakses alamat memori yang berdekatan secara fisik dengan alamat yang baru saja diakses dalam rentang waktu singkat.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Jumlah cache line yang dimuat untuk memindai N elemen berukuran s byte berurutan di array ialah ⌈(N × s) / 64⌉.</p>
<h4>Contoh &amp; latihan</h4>
<p>Memindai larik 1.024 bilangan int32 (masing-masing 4 byte, total 4.096 byte) hanya memicu 4.096 / 64 = 64 kali muat cache line (~6,4 µs jika seluruhnya cold miss dari RAM, bahkan lebih cepat berkat prefetcher). Sebaliknya, menelusuri 1.024 simpul linked list yang tersebar acak di heap dapat memicu hingga 1.024 kali cache miss terpisah (~102,4 µs atau 16× lebih lambat). Latihan: Hitung berapa banyak elemen bertipe double (8 byte) yang otomatis termuat dalam satu cache line 64 byte.</p>
<h4>Batas Cakupan</h4>
<p>Membahas pengaruh cache CPU terhadap struktur data; arsitektur set instruksi CPU tingkat rendah di luar cakupan.</p>
<h4>Keterkaitan</h4>
<p>Diperdalam secara empiris pada Bab 15.A–15.B. Sumber: Steven S. Skiena, The Algorithm Design Manual, 3rd Ed. (2020) §3.1.3; Robert Sedgewick &amp; Kevin Wayne, Algorithms, 4th Ed. (2011) §1.4.</p>
<h4>Kesalahan umum</h4>
<p>Mengabaikan faktor cache miss ketika membandingkan traversal O(n) array dengan traversal O(n) linked list.</p>
</details>
<details>
<summary><h3>C. Abstraksi Tipe Data (ADT) vs. Implementasi Konkret (List, Stack, Queue, Deque)</h3></summary>
<p><strong>Catatan:</strong> Memisahkan kontrak perilaku antarmuka (ADT) dari detail mekanik penyimpanan di memori.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membedakan spesifikasi Abstract Data Type (ADT) dengan struktur data konkret yang mengimplementasikannya.</p>
<h4>Poin bahasan</h4>
<ul><li>ADT mendefinisikan operasi yang diizinkan dan semantik hasilnya tanpa mengikat tata letak memori</li><li>List ADT (akses/sisip per indeks), Stack ADT (LIFO), Queue ADT (FIFO), dan Deque ADT (dua ujung)</li><li>Satu ADT dapat diimplementasikan dengan beberapa struktur konkret berbeda sesuai profil beban</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Abstract Data Type (ADT) ialah model matematis tipe data yang ditentukan oleh himpunan nilai dan operasi yang berlaku padanya beserta kontrak perilaku, terpisah dari representasi fisik memorinya.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Evaluasi kecocokan implementasi konkret terhadap ADT melalui empat metrik: waktu terburuk, waktu teramortisasi, ruang tambahan, dan dukungan iterasi.</p>
<h4>Contoh &amp; latihan</h4>
<p>Stack ADT hanya mewajibkan operasi push, pop, dan top di O(1). Jika diimplementasikan memakai array dinamis dengan kapasitas awal 8, 100 operasi push memakan 100 waktu teramortisasi O(1) dan ~1 KB memori; jika memakai singly linked list, tiap simpul butuh pointer tambahan sehingga memakan ~1,6 KB (untuk int64 + pointer) tanpa pernah mengalami realokasi puncak. Latihan: Mengapa Queue ADT tidak disarankan diimplementasikan memakai array statik tanpa mekanisme wrap-around?</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada pemisahan ADT dan implementasi linear; pola desain OOP lanjutan dibahas di buku rekayasa perangkat lunak.</p>
<h4>Keterkaitan</h4>
<p>Menjadi landasan perancangan Stack (Bab 8), Queue (Bab 9), dan Deque (Bab 11). Sumber: Michael T. Goodrich, Roberto Tamassia, &amp; Michael H. Goldwasser, Data Structures and Algorithms in Java, 6th Ed. (2014) §6.1–§6.3; Robert Sedgewick &amp; Kevin Wayne, Algorithms, 4th Ed. (2011) §1.2–§1.3.</p>
<h4>Kesalahan umum</h4>
<p>Menyamakan istilah ADT Queue dengan struktur fisik Linked List padahal Queue juga dapat dibangun memakai Circular Array.</p>
</details>
<details>
<summary><h3>D. Pengantar Analisis Waktu &amp; Ruang Operasi Dasar (O(1), O(n), dan Overhead Pointer)</h3></summary>
<p><strong>Catatan:</strong> Mengukur efisiensi algoritma manipulasi linear baik dari sisi asimtotik waktu maupun beban ruang tambahan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menghitung kompleksitas waktu kasus terbaik/terburuk serta rasio overhead ruang pointer terhadap data.</p>
<h4>Poin bahasan</h4>
<ul><li>Notasi Big-O untuk membandingkan laju pertumbuhan waktu O(1), O(log n), dan O(n)</li><li>Perbedaan kompleksitas kasus terburuk (worst-case) dengan kompleksitas teramortisasi</li><li>Rasio Overhead Memori: perbandingan ukuran metadata pointer terhadap ukuran muatan data (payload)</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Overhead Memori Struktur Data ialah selisih antara total bita memori yang dialokasikan struktur dengan ukuran murni seluruh data muatan yang disimpannya.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Hitung rasio efisiensi memori: Efisiensi = Ukuran_Data / (Ukuran_Data + Ukuran_Pointer + Overhead_Allocator).</p>
<h4>Contoh &amp; latihan</h4>
<p>Untuk menyimpan 100.000 karakter ASCII (1 byte per karakter = 100 KB data murni) pada doubly linked list di sistem 64-bit, tiap simpul memerlukan 1 byte data + 7 byte padding + 8 byte prev + 8 byte next = 24 byte (belum termasuk header allocator ~8–16 byte). Total memori mencapai 2,4 MB, artinya efisiensi penyimpanan hanya 100 KB / 2.400 KB ≈ 4,17%! Latihan: Hitung rasio efisiensi memori singly linked list pada arsitektur 64-bit jika data tiap simpul bertipe int32 (4 byte) dengan padding 4 byte.</p>
<h4>Batas Cakupan</h4>
<p>Membahas analisis kompleksitas dasar untuk struktur linear; pembuktian rekurensi Master Theorem dibahas di buku algoritma.</p>
<h4>Keterkaitan</h4>
<p>Diterapkan pada analisis amortisasi Bab 3.C dan perbandingan empiris Bab 15.C. Sumber: Thomas H. Cormen dkk., Introduction to Algorithms, 4th Ed. (2022) §3.1, §16.1; Robert Sedgewick &amp; Kevin Wayne, Algorithms, 4th Ed. (2011) §1.4.</p>
<h4>Kesalahan umum</h4>
<p>Menilai efisiensi struktur data hanya dari notasi Big-O waktu tanpa menghitung pembengkakan memori akibat pointer pada elemen berukuran kecil.</p>
</details>
<details>
<summary><h3>E. Batas Cakupan Buku 01 &amp; Peta Hubungan dengan Buku 02–05 serta Buku 06–11</h3></summary>
<p><strong>Catatan:</strong> Menjaga fokus pembelajaran pada struktur linear agar tidak tumpang tindih dengan buku struktur data lanjutan dan algoritma.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Memetakan ruang lingkup Buku 01 terhadap seri struktur data lanjutan dan seri desain algoritma.</p>
<h4>Poin bahasan</h4>
<ul><li>Cakupan Buku 01: array statik/dinamis, variasi linked list, stack, queue, circular buffer, deque, memori aman, dan aplikasi buffer</li><li>Struktur Hash Table &amp; Skip List dibahas di Buku 02; Heap/Priority Queue di Buku 03; Tree &amp; Graph di Buku 04 dan Buku 11</li><li>Buku 01 berfokus pada mekanika representasi, invarians, serta implementasi bersih, bukan kompetisi pemrograman tingkat lanjut (Buku 25)</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Peta Cakupan Seri ialah pembagian batas materi antar-buku agar setiap konsep fondasi dikuasai mendalam tanpa pengulangan atau lompatan prematur.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Gunakan struktur linear Buku 01 sebagai blok pembangun sebelum melangkah ke struktur indeks bercabang atau algoritma graf.</p>
<h4>Contoh &amp; latihan</h4>
<p>Saat merancang penjadwal proses, array dinamis dan circular deque di Buku 01 menangani antrean FIFO/LIFO berkecepatan konstan O(1). Ketika kebutuhan berubah menjadi 'ambil tugas berprioritas tertinggi', sistem beralih ke Binary Heap di Buku 03. Ketika perlu pencarian kunci O(1) rata-rata, sistem memakai Hash Table di Buku 02. Latihan: Jelaskan mengapa materi Binary Search Tree tidak dimasukkan ke dalam Buku 01 meskipun memakai pointer antar-simpul seperti Linked List.</p>
<h4>Batas Cakupan</h4>
<p>Berperan sebagai peta navigasi kurikulum; tidak mengajarkan materi pohon, graf, atau tabel hash secara mendalam.</p>
<h4>Keterkaitan</h4>
<p>Menjadi acuan batas cakupan bagi Bab 2 hingga Bab 18. Sumber: Michael T. Goodrich dkk., Data Structures and Algorithms in Java, 6th Ed. (2014) §3, §6; Steven S. Skiena, The Algorithm Design Manual, 3rd Ed. (2020) §3.1–§3.2.</p>
<h4>Kesalahan umum</h4>
<p>Mencampuradukkan implementasi Binary Heap atau Graph Adjacency List secara penuh ke dalam pembahasan dasar Linked List dan Deque.</p>
</details>
</details>

<details>
<summary><h2>Bab 2: Array Statik &amp; Pengalamatan Memori Kontigu</h2></summary>
<p><strong>Catatan:</strong> Menguasai aritmetika pointer di balik akses acak O(1), pemetaan array multi-dimensi, dan teknik manipulasi array di tempat.</p>
<details>
<summary><h3>A. Deklarasi, Kapasitas Tetap, &amp; Rumus Alamat Elemen Base + i × sizeof(T)</h3></summary>
<p><strong>Catatan:</strong> Memahami bagaimana CPU menghitung lokasi memori elemen indeks ke-i dalam satu operasi aritmetika.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menghitung alamat fisik elemen array berindeks 0 serta memahami penyebab indeks luar batas (out-of-bounds).</p>
<h4>Poin bahasan</h4>
<ul><li>Alokasi satu blok kontigu berukuran N × sizeof(T) byte di stack atau ruang statik</li><li>Mengapa indeks array dimulai dari 0 (offset langsung i × ukuran elemen dari alamat dasar)</li><li>Risiko Out-of-Bounds Access dan Buffer Overflow pada bahasa tanpa pengecekan batas otomatis</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Array Statik ialah struktur data kontigu berkapasitas tetap N pada saat kompilasi atau inisialisasi yang menyimpan elemen bertipe homogen berukuran seragam s byte.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Alamat memori elemen ke-i (berindeks 0): Addr(A[i]) = Base + i × sizeof(T), dengan 0 ≤ i ≤ N - 1.</p>
<h4>Contoh &amp; latihan</h4>
<p>Misalkan larik A bertipe int64 (sizeof = 8 byte) berkapasitas 100 dialokasikan mulai alamat heksadesimal 0x1000 (4.096 desimal). Alamat A[0] = 4.096, dan alamat A[37] = 4.096 + 37 × 8 = 4.096 + 296 = 4.392 (0x1128). Penghitungan ini hanya butuh 1 instruksi perkalian-penambahan di CPU sehingga akses acak bersifat O(1). Latihan: Jika alamat awal larik float (4 byte) berada di 0x2000 (8.192 desimal), tentukan alamat elemen ke-15 dalam desimal dan heksadesimal.</p>
<h4>Batas Cakupan</h4>
<p>Membahas array statik berindeks 0; mekanisme keamanan proteksi stack canary OS di luar cakupan.</p>
<h4>Keterkaitan</h4>
<p>Menjadi dasar pemetaan matriks Bab 2.C dan perluasan kapasitas dinamis Bab 3. Sumber: Steven S. Skiena, The Algorithm Design Manual, 3rd Ed. (2020) §3.1.1; Michael T. Goodrich dkk., Data Structures and Algorithms in Java, 6th Ed. (2014) §3.1.</p>
<h4>Kesalahan umum</h4>
<p>Mengakses A[N] pada larik berukuran N karena terbiasa dengan indeks berbasis 1 sehingga membaca atau menimpa memori tetangga.</p>
</details>
<details>
<summary><h3>B. Operasi Dasar Array Statik: Akses Acak O(1), Sisip, &amp; Hapus dengan Pergeseran O(n)</h3></summary>
<p><strong>Catatan:</strong> Mengukur biaya pergeseran elemen saat menyisipkan atau menghapus data di awal maupun tengah array.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menganalisis kompleksitas operasi baca, perbarui, sisip, dan hapus pada array statik beserta trik penghapusan O(1) tak terurut.</p>
<h4>Poin bahasan</h4>
<ul><li>Baca dan ubah pada indeks i: O(1) lewat aritmetika alamat langsung</li><li>Sisip di awal (indeks 0) atau tengah (indeks k): wajib menggeser n - k elemen ke kanan → O(n)</li><li>Hapus di indeks k: wajib menggeser n - k - 1 elemen ke kiri → O(n); jika urutan tak penting, tukar dengan elemen terakhir (swap-with-last) dalam O(1)</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Pergeseran Elemen (Shifting) ialah penyalinan berurutan elemen-elemen sebelah kanan titik modifikasi ke kiri atau ke kanan sebesar satu posisi untuk menjaga sifat kontigu tanpa celah.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Jumlah penyalinan elemen untuk menyisip di indeks k pada larik berisi n elemen (&lt; N) ialah n - k; arah loop harus mundur dari n - 1 ke k agar tidak menimpa data.</p>
<h4>Contoh &amp; latihan</h4>
<p>Larik berisi 6 elemen [10, 20, 30, 40, 50, 60] dalam kapasitas 8. Untuk menyisipkan 25 di indeks k = 2, sistem menggeser 6 - 2 = 4 elemen dari belakang: A[6]=60, A[5]=50, A[4]=40, A[3]=30, baru menulis A[2]=25 sehingga menjadi [10, 20, 25, 30, 40, 50, 60]. Sebaliknya, jika urutan tak penting dan ingin menghapus 20 (indeks 1) dari larik 7 elemen, cukup salin elemen terakhir 60 ke indeks 1 lalu kurangi panjang menjadi 6 ([10, 60, 25, 30, 40, 50]) dalam O(1). Latihan: Mengapa loop penyisipan di indeks k akan merusak seluruh data di sebelah kanan jika dijalankan maju dari k ke n - 1?</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada operasi dasar array statik; mekanisme realokasi ketika n mencapai kapasitas N dibahas di Bab 3.</p>
<h4>Keterkaitan</h4>
<p>Menjadi pembanding langsung terhadap operasi sisip/hapus O(1) pada Linked List Bab 4 dan Bab 5. Sumber: Michael T. Goodrich dkk., Data Structures and Algorithms in Java, 6th Ed. (2014) §3.1; Steven S. Skiena, The Algorithm Design Manual, 3rd Ed. (2020) §3.1.1.</p>
<h4>Kesalahan umum</h4>
<p>Melakukan penghapusan berulang di indeks 0 dalam loop sehingga total waktu membengkak menjadi O(n^2) alih-alih memproses dari belakang atau memakai deque.</p>
</details>
<details>
<summary><h3>C. Array Multi-Dimensi: Row-Major Order vs. Column-Major Order &amp; Pemetaan Indeks</h3></summary>
<p><strong>Catatan:</strong> Memahami cara matriks 2D dan tensor 3D diratakan menjadi memori RAM 1D serta pengaruhnya pada urutan loop.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menghitung alamat linier matriks 2D pada skema Row-Major dan Column-Major serta mengoptimalkan urutan iterasi loop.</p>
<h4>Poin bahasan</h4>
<ul><li>Row-Major Order (C/C++, Python, Java): elemen satu baris disimpan bersebelahan</li><li>Column-Major Order (Fortran, MATLAB, R): elemen satu kolom disimpan bersebelahan</li><li>Pemetaan Array 2D ke 1D: lebih cepat dan hemat dibanding array-of-pointers (int**)</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Row-Major Order ialah tata letak memori matriks berdimensi R × C di mana elemen-elemen dalam satu baris ditempatkan bersebelahan sebelum berpindah ke baris berikutnya.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk matriks R × C berindeks 0: indeks_1D_RowMajor(r, c) = r × C + c; indeks_1D_ColumnMajor(r, c) = c × R + r.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada matriks 1.000 × 1.000 bertipe int32 (4 MB) berformat Row-Major, elemen M[4][7] berada di indeks 1D = 4 × 1.000 + 7 = 4.007 (offset 16.028 byte). Saat menjumlahkan seluruh elemen dengan loop luar r dan loop dalam c, setiap iterasi melangkah 4 byte (selalu mengenai cache line yang sama, 15/16 hit). Jika loop dibalik (luar c, dalam r), tiap langkah melompat 4.000 byte sehingga selalu terjadi cache miss (kecepatan turun drastis). Latihan: Hitung indeks linier 1D untuk elemen M[3][5] pada matriks berukuran 10 × 8 dengan tata letak Row-Major dan Column-Major.</p>
<h4>Batas Cakupan</h4>
<p>Membahas pemetaan array multi-dimensi pada memori 1D; perkalian matriks blok (tiling) lanjutan dibahas di komputasi numerik.</p>
<h4>Keterkaitan</h4>
<p>Menjelaskan secara konkret prinsip Spatial Locality dari Bab 1.B pada data 2D. Sumber: Thomas H. Cormen dkk., Introduction to Algorithms, 4th Ed. (2022) §10.3; Michael T. Goodrich dkk., Data Structures and Algorithms in Java, 6th Ed. (2014) §3.1.</p>
<h4>Kesalahan umum</h4>
<p>Mengiterasi matriks Row-Major secara kolom-demi-kolom sehingga memicu lonjakan cache miss di setiap langkah.</p>
</details>
<details>
<summary><h3>D. Pola Dua Penunjuk (Two Pointers) Dasar &amp; In-Place Array Manipulation</h3></summary>
<p><strong>Catatan:</strong> Memecahkan masalah pembalikan, penyaringan, dan penghapusan duplikat array tanpa mengalokasikan larik tambahan O(n).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menerapkan pola Two Pointers berlawanan arah dan searah (read/write pointer) untuk modifikasi in-place O(n) waktu, O(1) ruang.</p>
<h4>Poin bahasan</h4>
<ul><li>Pola berlawanan arah (left = 0, right = n - 1): membalik array atau mencari pasangan jumlah pada array terurut</li><li>Pola searah cepat-lambat (read dan write pointer): menghapus duplikat atau memindahkan nilai nol ke belakang tanpa array baru</li><li>Menjaga invarian bagian array yang sudah bersih di sebelah kiri write pointer</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Manipulasi In-Place ialah teknik memodifikasi isi struktur data langsung di dalam blok memorinya sendiri dengan penggunaan memori tambahan maksimal O(1).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pada pola read-write: inisialisasi write = 0; untuk setiap read dari 0 hingga n - 1, jika A[read] memenuhi syarat simpan, tulis A[write] = A[read] lalu naikkan write.</p>
<h4>Contoh &amp; latihan</h4>
<p>Diberikan larik terurut [1, 1, 2, 2, 2, 3, 4, 4] (n = 8) untuk dihapus duplikatnya in-place. Mulai dengan write = 1. Read = 1 (1 == A[0], lewati); Read = 2 (2 != A[0], A[1]=2, write=2); Read = 3,4 (2 == A[1], lewati); Read = 5 (3 != A[1], A[2]=3, write=3); Read = 6 (4 != A[2], A[3]=4, write=4); Read = 7 (lewati). Hasil akhir panjang unik = 4 dengan awalan [1, 2, 3, 4] dalam 8 langkah dan 0 memori tambahan. Latihan: Terapkan pola read-write pointer untuk memindahkan seluruh angka 0 ke akhir larik [0, 3, 0, 1, 5] sambil menjaga urutan elemen bukan nol.</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada pola Two Pointers mekanik dasar di array; variasi soal kompetisi kompleks dibahas di Buku 22–25.</p>
<h4>Keterkaitan</h4>
<p>Menjadi teknik dasar yang juga diadaptasi pada linked list di Bab 4.E. Sumber: Steven S. Skiena, The Algorithm Design Manual, 3rd Ed. (2020) §3.1; Robert Sedgewick &amp; Kevin Wayne, Algorithms, 4th Ed. (2011) §1.1.</p>
<h4>Kesalahan umum</h4>
<p>Memakai remove() berulang di tengah array saat iterasi maju yang menurunkan performa menjadi O(n^2) dan berisiko melewatkan elemen tergeser.</p>
</details>
<details>
<summary><h3>E. Prefix Sum Array &amp; Difference Array untuk Kueri Rentang dan Pembaruan Konstan</h3></summary>
<p><strong>Catatan:</strong> Mengubah kueri jumlah rentang O(n) dan pembaruan rentang O(n) menjadi operasi waktu konstan O(1) di atas array statik.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membangun Prefix Sum Array dan Difference Array untuk menjawab ribuan kueri rentang secara efisien.</p>
<h4>Poin bahasan</h4>
<ul><li>Prefix Sum P[i] = ∑_{k=0}^{i-1} A[k] (berukuran n + 1 dengan P[0] = 0 agar bebas cabang batas)</li><li>Kueri jumlah rentang [L, R] dihitung dalam O(1): P[R + 1] - P[L]</li><li>Difference Array D[i] = A[i] - A[i - 1]: menambah seluruh elemen [L, R] sebesar +v cukup dengan D[L] += v dan D[R + 1] -= v</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Prefix Sum Array ialah larik pembantu yang menyimpan jumlah kumulatif elemen dari awal hingga setiap indeks sehingga jumlah sembarang sub-larik kontigu dapat dihitung melalui satu pengurangan.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Bangun P dalam O(n): P[0] = 0, P[i + 1] = P[i] + A[i]. Kueri jumlah [L, R] = P[R + 1] - P[L]. Untuk Difference Array D, pembaruan [L, R] += v hanya mengubah 2 sel lalu rekonstruksi akhir dengan prefix sum dari D.</p>
<h4>Contoh &amp; latihan</h4>
<p>Diberikan A = [4, 2, 7, 1, 5] (n = 5). Prefix Sum P = [0, 4, 6, 13, 14, 19]. Jumlah rentang [L=1, R=3] (elemen 2 + 7 + 1) = P[4] - P[1] = 14 - 4 = 10 dalam 1 pengurangan! Jika dilakukan 100.000 kueri pada n = 100.000, waktu turun dari 10^10 operasi menjadi 100.000 pra-komputasi + 100.000 kueri (~200.000 operasi). Latihan: Diberikan larik nol sepanjang 6, lakukan dua pembaruan rentang: tambah +3 di [1, 4] dan tambah -1 di [2, 5] memakai Difference Array, lalu tentukan larik akhirnya.</p>
<h4>Batas Cakupan</h4>
<p>Membahas Prefix Sum dan Difference Array 1D di atas array statik; struktur dinamis Fenwick/Segment Tree untuk pembaruan dan kueri campur berada di Buku 05.</p>
<h4>Keterkaitan</h4>
<p>Melengkapi teknik manipulasi array Bab 2 sebelum masuk ke alokasi dinamis pada Bab 3. Sumber: Thomas H. Cormen dkk., Introduction to Algorithms, 4th Ed. (2022) §10; Steven S. Skiena, The Algorithm Design Manual, 3rd Ed. (2020) §3.1.</p>
<h4>Kesalahan umum</h4>
<p>Lupa memakai P berukuran n + 1 dengan P[0] = 0 sehingga harus menulis kondisi khusus if (L == 0) di setiap kueri dan rawan off-by-one.</p>
</details>
</details>

<details>
<summary><h2>Bab 3: Array Dinamis (Dynamic Array / Vector) &amp; Analisis Amortisasi</h2></summary>
<p><strong>Catatan:</strong> Memahami bagaimana larik dapat tumbuh otomatis di runtime sambil tetap mempertahankan kompleksitas penyisipan akhir O(1) teramortisasi.</p>
<details>
<summary><h3>A. Keterbatasan Array Statik &amp; Konsep Size vs. Capacity</h3></summary>
<p><strong>Catatan:</strong> Memisahkan jumlah elemen aktif (size) dari ukuran blok memori yang sedang dialokasikan (capacity).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menjelaskan arsitektur internal Array Dinamis yang terdiri atas pointer data, size, dan capacity.</p>
<h4>Poin bahasan</h4>
<ul><li>Tiga bidang inti struct DynamicArray: pointer buffer *data, integer size (elemen terisi), dan integer capacity (slot tersedia)</li><li>Invarian mutlak: 0 ≤ size ≤ capacity setiap saat</li><li>Saat size &lt; capacity, append cukup menulis data[size++] = x dalam O(1); saat size == capacity, pemicu realokasi berjalan</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Array Dinamis ialah struktur data kontigu yang secara otomatis mengalokasikan blok memori baru lebih besar dan menyalin elemen lama ketika kapasitas terisi penuh.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pada kondisi normal (size &lt; capacity), biaya tambah di akhir ialah O(1). Saat penuh (size == capacity), alokasikan blok baru berkapasitas C_baru, salin seluruh size elemen O(size), lalu bebaskan blok lama.</p>
<h4>Contoh &amp; latihan</h4>
<p>Sebuah vector memiliki size = 4 dan capacity = 4 dengan isi [10, 20, 30, 40]. Ketika push_back(50) dipanggil, sistem mengalokasikan blok baru berkapasitas 8, menyalin 4 elemen lama (4 langkah salin), menempatkan 50 di indeks 4, membebaskan blok 4 slot lama, dan memperbarui size = 5, capacity = 8. Tiga panggilan push_back berikutnya (60, 70, 80) berlangsung langsung dalam O(1) tanpa alokasi. Latihan: Mengapa penting menyediakan method reserve(N) jika ukuran akhir larik sudah diketahui sebelum melakukan jutaan kali push_back?</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada konsep internal size vs. capacity; aturan perpindahan objek (move semantics C++) disinggung singkat di Bab 3.E.</p>
<h4>Keterkaitan</h4>
<p>Menjadi dasar analisis strategi pertumbuhan Bab 3.B–3.C. Sumber: Thomas H. Cormen dkk., Introduction to Algorithms, 4th Ed. (2022) §16.4; Robert Sedgewick &amp; Kevin Wayne, Algorithms, 4th Ed. (2011) §1.3.</p>
<h4>Kesalahan umum</h4>
<p>Mengira memanggil size() atau capacity() berjalan secara O(n) padahal kedua nilai tersebut disimpan langsung sebagai variabel integer O(1).</p>
</details>
<details>
<summary><h3>B. Strategi Pertumbuhan Kapasitas: Faktor 2× vs. Faktor 1,5× vs. Penambahan Konstan</h3></summary>
<p><strong>Catatan:</strong> Membuktikan mengapa menambah kapasitas dengan angka tetap (+10 slot) merusak performa menjadi kuadratik O(n^2).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membandingkan biaya total n kali penyisipan antara pertumbuhan aditif (+c) dan pertumbuhan geometrik (faktor 2× atau 1,5×).</p>
<h4>Poin bahasan</h4>
<ul><li>Pertumbuhan aditif (+c): tiap c elemen harus menyalin seluruh isi → total penyalinan ∑ (k·c) = O(n^2 / c)</li><li>Pertumbuhan geometrik faktor 2×: sangat cepat dan memakan rata-rata maksimal 2 salinan per elemen, namun rata-rata menyisakan 25–50% ruang tak terpakai</li><li>Pertumbuhan faktor 1,5× (rasio emas ~1,618 memungkinkan reuse blok memori lama pada beberapa allocator): kompromi ruang dan waktu</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Pertumbuhan Geometrik Kapasitas ialah kebijakan memperbesar ukuran larik dinamis dengan mengalikan kapasitas saat ini oleh faktor konstanta r &gt; 1 (umumnya r = 2 atau r = 1,5) setiap kali penuh.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Total penyalinan untuk n penyisipan dengan pertumbuhan aditif c ialah ≈ n^2 / (2c), sedangkan dengan penggandaan 2× total penyalinan selalu &lt; 2n.</p>
<h4>Contoh &amp; latihan</h4>
<p>Jika kita menyisipkan n = 100.000 elemen dengan pertumbuhan aditif +100 per realokasi, terjadi 1.000 kali realokasi dengan total penyalinan 100 + 200 + ... + 99.900 = 49.950.000 kali salin (~500 salinan per elemen!). Dengan penggandaan 2× dari kapasitas awal 1, realokasi hanya terjadi 17 kali (1, 2, 4, ..., 65.536) dengan total penyalinan tepat 1 + 2 + ... + 65.536 = 131.071 kali (&lt; 1,32 salinan per elemen). Latihan: Hitung total operasi penyalinan jika kita menyisipkan 1.000 elemen dimulai dari kapasitas 1 menggunakan strategi penggandaan 2×.</p>
<h4>Batas Cakupan</h4>
<p>Membahas strategi pertumbuhan kapasitas; pembuktian formal amortisasi disajikan pada Bab 3.C.</p>
<h4>Keterkaitan</h4>
<p>Melengkapi konsep capacity Bab 3.A dan analisis amortisasi Bab 3.C. Sumber: Thomas H. Cormen dkk., Introduction to Algorithms, 4th Ed. (2022) §16.4; Michael T. Goodrich dkk., Data Structures and Algorithms in Java, 6th Ed. (2014) §7.2.</p>
<h4>Kesalahan umum</h4>
<p>Memilih pertumbuhan tetap seperti +10 atau +1.000 dengan alasan 'menghemat RAM' padahal justru memicu ledakan waktu kuadratik pada data besar.</p>
</details>
<details>
<summary><h3>C. Analisis Amortisasi Penggandaan Kapasitas (Metode Agregat &amp; Metode Potensial)</h3></summary>
<p><strong>Catatan:</strong> Membuktikan secara matematis bahwa biaya rata-rata per operasi push_back adalah O(1) meskipun sesekali memicu penyalinan O(n).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menurunkan batas biaya teramortisasi O(1) pada array dinamis menggunakan metode agregat dan fungsi potensial Φ.</p>
<h4>Poin bahasan</h4>
<ul><li>Metode Agregat: jumlahkan total biaya n operasi (1 tulis biasa + biaya salin pada pangkat dua) lalu bagi n</li><li>Metode Potensial: definisikan fungsi potensial Φ(T) = 2 · size - capacity (selalu ≥ 0 jika size ≥ capacity/2)</li><li>Saat kapasitas penuh (size = capacity = m), nilai potensial Φ = m tepat cukup membayar biaya menyalin m elemen lama</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Analisis Amortisasi ialah metode menghitung rata-rata biaya terburuk per operasi sepanjang barisan n operasi berurutan tanpa asumsi probabilistik.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Biaya operasi ke-i ialah c_i = 1 + (i - 1 jika i - 1 = 2^k, else 0). Total biaya n operasi: ∑ c_i ≤ n + ∑_{j=0}^{⌊log2(n)⌋} 2^j &lt; n + 2n = 3n → biaya teramortisasi c_amort = 3n / n = 3 = O(1).</p>
<h4>Contoh &amp; latihan</h4>
<p>Untuk n = 16 operasi push_back dari kapasitas awal 1: biaya tulis 16 kali = 16; biaya salin pada i = 2 (+1), i = 3 (+2), i = 5 (+4), i = 9 (+8) berjumlah 1 + 2 + 4 + 8 = 15. Total biaya riil = 16 + 15 = 31 operasi, sehingga rata-rata per operasi = 31 / 16 = 1,9375 &lt; 3. Dengan fungsi potensial Φ = 2·size - capacity, tiap penyisipan biasa membayar 1 (riil) + 2 (tabungan potensial) = 3. Latihan: Verifikasi bahwa saat size = 8 dan capacity = 8, nilai Φ = 2(8) - 8 = 8, dan tepat setelah menyisipkan elemen ke-9 (realokasi ke 16), nilai Φ baru menjadi 2(9) - 16 = 2 sehingga c_amort = 9 + (2 - 8) = 3.</p>
<h4>Batas Cakupan</h4>
<p>Membahas analisis amortisasi pada tabel dinamis; aplikasi pada struktur lain seperti Queue dua stack dibahas di Bab 9.D.</p>
<h4>Keterkaitan</h4>
<p>Menjadi landasan teoretis Bab 3.B dan penyusutan Bab 3.D. Sumber: Thomas H. Cormen dkk., Introduction to Algorithms, 4th Ed. (2022) §16.1, §16.4; Robert Sedgewick &amp; Kevin Wayne, Algorithms, 4th Ed. (2011) §1.3.</p>
<h4>Kesalahan umum</h4>
<p>Menyimpulkan bahwa kompleksitas push_back adalah O(n) hanya karena sesekali terjadi realokasi, atau sebaliknya mengklaim kasus terburuk tunggalnya O(1).</p>
</details>
<details>
<summary><h3>D. Penyusutan Array Dinamis (Shrinking Threshold 1/4) untuk Menghindari Thrashing</h3></summary>
<p><strong>Catatan:</strong> Menjelaskan mengapa larik tidak boleh langsung dibelah dua saat isi turun menjadi setengah (1/2) kapasitas.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Merancang ambang penyusutan kapasitas di 1/4 untuk mencegah osilasi realokasi berulang (thrashing) di batas 1/2.</p>
<h4>Poin bahasan</h4>
<ul><li>Jebakan batas 1/2: jika tambah di 1/2 menggandakan ke 1 dan hapus di 1/2 membelah ke 1/2, pola push-pop bergantian selalu memicu O(n)!</li><li>Aturan aman Sedgewick/Cormen: susutkan kapasitas menjadi setengahnya hanya saat size ≤ capacity / 4</li><li>Setelah penyusutan dari C ke C/2, array berada tepat pada kondisi setengah penuh (size = C/4 di dalam kapasitas C/2)</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Thrashing Realokasi ialah kondisi degeneratif di mana urutan operasi push dan pop bergantian tepat di sekitar ambang batas ukuran memaksa penyalinan O(n) berulang di setiap operasi.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pertahankan aturan: perbesar 2× saat size == capacity; susutkan 1/2× hanya saat size &gt; 0 dan size == capacity / 4 (menjaga Φ ≥ 0).</p>
<h4>Contoh &amp; latihan</h4>
<p>Misalkan larik berkapasitas 1.024 berisi 512 elemen. Jika aturan penyusutan keliru diletakkan di 1/2 (512), maka: push ke 513 (aman) → pop ke 512 (menyusut ke 512, salin 512!) → push ke 513 (membesar ke 1.024, salin 512!) → ulangi 1.000 kali = 512.000 salinan. Dengan ambang 1/4 (256), setelah menyusut ke 512 saat isi 256, tersedia jarak aman 256 langkah sebelum bisa penuh atau menyusut lagi, menjaga biaya teramortisasi tetap O(1). Latihan: Jika suatu array dinamis berkapasitas 64 turun isinya menjadi 16 elemen, berapa kapasitas barunya dan berapa operasi push/pop minimal sebelum realokasi berikutnya?</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada kebijakan penyusutan kapasitas; perilaku spesifik allocator OS tidak dibahas.</p>
<h4>Keterkaitan</h4>
<p>Menyempurnakan analisis amortisasi Bab 3.C dengan operasi penghapusan. Sumber: Robert Sedgewick &amp; Kevin Wayne, Algorithms, 4th Ed. (2011) §1.3; Thomas H. Cormen dkk., Introduction to Algorithms, 4th Ed. (2022) §16.4.</p>
<h4>Kesalahan umum</h4>
<p>Menyusutkan kapasitas pada ambang 1/2 atau tidak pernah menyusutkan kapasitas sama sekali setelah jutaan elemen dihapus.</p>
</details>
<details>
<summary><h3>E. Implementasi &amp; Trade-Off std::vector (C++), ArrayList (Java), dan list (Python)</h3></summary>
<p><strong>Catatan:</strong> Mengenal perbedaan perilaku array dinamis di tiga bahasa pemrograman utama saat terjadi realokasi dan penyalinan elemen.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membandingkan strategi pertumbuhan, jenis penyimpanan nilai vs. referensi, serta invalidasi iterator pada C++, Java, dan Python.</p>
<h4>Poin bahasan</h4>
<ul><li>C++ std::vector: menyimpan objek langsung secara kontigu (tanpa boxing), umumnya tumbuh 2× (GCC) atau 1,5× (MSVC); realokasi menginvalidasi seluruh pointer/iterator!</li><li>Java ArrayList: menyimpan referensi objek (tiap elemen pointer ke heap), tumbuh 1,5× (old + (old &gt;&gt; 1)); elemen primitif butuh boxing (Integer)</li><li>Python list: larik pointer ke PyObject, tumbuh ~1,125× (9/8) + konstanta kecil agar hemat RAM untuk list besar</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Invalidasi Iterator/Pointer ialah kondisi di mana alamat memori elemen yang sebelumnya disimpan menjadi tidak sah akibat realokasi blok memori baru pada array dinamis.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pada C++ std::vector, hindari menyimpan referensi (&amp;vec[i]) melintasi pemanggilan push_back kecuali reserve(max_n) telah dipanggil lebih dulu.</p>
<h4>Contoh &amp; latihan</h4>
<p>Di C++, vector&lt;int64_t&gt; berisi 1 juta angka menempati tepat 8 MB kontigu di RAM. Di Python, list berisi 1 juta integer menempati ~8 MB untuk larik pointer ditambah ~28 MB untuk 1 juta objek PyLong terpisah di heap (~36 MB total, 4,5× lebih besar!). Sementara di Java, ArrayList&lt;Integer&gt; tumbuh dari kapasitas 10 ke 10 + 5 = 15 lalu 15 + 7 = 22 menggunakan pergeseran bit kanan (&gt;&gt; 1). Latihan: Mengapa menyimpan pointer ke elemen di dalam std::vector berisiko menimbulkan bug Segmentation Fault setelah push_back?</p>
<h4>Batas Cakupan</h4>
<p>Membahas implementasi array dinamis di C++, Java, dan Python; detail internal allocator JVM atau CPython pymalloc tidak dirinci.</p>
<h4>Keterkaitan</h4>
<p>Menutup pembahasan Array Bab 2–3 dan terhubung dengan keamanan pointer Bab 13.D. Sumber: Steven S. Skiena, The Algorithm Design Manual, 3rd Ed. (2020) §3.1.1; Michael T. Goodrich dkk., Data Structures and Algorithms in Java, 6th Ed. (2014) §7.2.</p>
<h4>Kesalahan umum</h4>
<p>Menyimpan pointer atau iterator ke elemen std::vector sebelum loop push_back tanpa reserve() lalu mendereferensikannya setelah kapasitas berlipat.</p>
</details>
</details>

<details>
<summary><h2>Bab 4: Singly Linked List (Senarai Berantai Tunggal)</h2></summary>
<p><strong>Catatan:</strong> Menguasai struktur simpul bertaut satu arah beserta teknik sentinel head, pembalikan pointer, dan deteksi siklus O(1) ruang.</p>
<details>
<summary><h3>A. Anatomi Simpul (Data + Next Pointer), Head, &amp; Tail Pointer</h3></summary>
<p><strong>Catatan:</strong> Memahami komponen penyusun senarai berantai tunggal serta pengaruh penyimpanan Tail Pointer terhadap sisip akhir.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Merancang struktur Node serta membedakan biaya append dengan dan tanpa Tail Pointer.</p>
<h4>Poin bahasan</h4>
<ul><li>Struktur Node: medan nilai (data) dan tepat satu penunjuk ke simpul berikutnya (next)</li><li>Head pointer menunjuk simpul pertama (atau NULL jika senarai kosong); simpul terakhir memiliki next == NULL</li><li>Menyimpan Tail pointer memangkas biaya sisip akhir dari O(n) menjadi O(1), namun hapus akhir tetap O(n)</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Singly Linked List ialah struktur data linear dinamis berisi rangkaian simpul yang saling terhubung satu arah dari simpul awal (Head) menuju simpul akhir (Tail) melalui pointer next.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Kompleksitas sisip kepala = O(1); sisip ekor = O(1) dengan Tail pointer atau O(n) tanpa Tail pointer; akses elemen ke-k = O(k).</p>
<h4>Contoh &amp; latihan</h4>
<p>Sebuah senarai menyimpan [10 → 20 → 30 → NULL] dengan Head menunjuk simpul 10 dan Tail menunjuk simpul 30. Untuk menambah 40 di akhir, tanpa Tail pointer program harus melompat 3 kali (10 → 20 → 30) baru menyambungkan 40. Dengan Tail pointer, cukup atur Tail.next = node(40) lalu Tail = node(40) dalam 2 langkah O(1). Latihan: Mengapa keberadaan Tail pointer saja tetap tidak membuat operasi penghapusan elemen terakhir menjadi O(1) pada Singly Linked List?</p>
<h4>Batas Cakupan</h4>
<p>Membahas struktur dasar Singly Linked List; varian dua arah dibahas di Bab 5.</p>
<h4>Keterkaitan</h4>
<p>Menjadi fondasi operasi dasar pada Bab 4.B–4.E. Sumber: Michael T. Goodrich dkk., Data Structures and Algorithms in Java, 6th Ed. (2014) §3.2; Thomas H. Cormen dkk., Introduction to Algorithms, 4th Ed. (2022) §10.2.</p>
<h4>Kesalahan umum</h4>
<p>Lupa memperbarui Tail pointer saat menyisipkan elemen pertama ke senarai kosong atau saat menghapus elemen terakhir.</p>
</details>
<details>
<summary><h3>B. Operasi Sisip di Awal, Akhir, dan Posisi Tengah beserta Penanganan Kasus Tepi</h3></summary>
<p><strong>Catatan:</strong> Menjaga keutuhan rantai pointer saat menyambungkan simpul baru agar tidak memutus akses ke sisa senarai.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menjalankan urutan penyambungan pointer yang benar untuk sisip kepala, ekor, dan tengah.</p>
<h4>Poin bahasan</h4>
<ul><li>Sisip awal: atur newNode.next = head terlebih dahulu, baru geser head = newNode</li><li>Sisip tengah setelah simpul prev: atur newNode.next = prev.next lebih dulu, baru prev.next = newNode</li><li>Penanganan kasus tepi: senarai kosong (head == NULL) dan posisi di luar panjang senarai</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Penyambungan Pointer Aman ialah urutan penugasan referensi di mana pointer milik simpul baru diarahkan ke penerus lebih dulu sebelum pointer simpul pendahulu dialihkan ke simpul baru.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Urutan wajib sisip setelah simpul P: (1) Q.next = P.next; (2) P.next = Q. Membalik dua baris ini menyebabkan Q.next menunjuk dirinya sendiri dan sisa senarai hilang.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada senarai [5 → 15 → 25], kita ingin menyisipkan Q(10) setelah P(5). Langkah 1: Q.next diarahkan ke P.next (yaitu 15), sehingga [10 → 15 → 25] sementara P masih ke 15. Langkah 2: P.next diubah ke Q(10), menghasilkan [5 → 10 → 15 → 25]. Jika langkah 2 dijalankan duluan, referensi ke 15 hilang selamanya (memory leak). Latihan: Telusuri perubahan Head dan Tail ketika menyisipkan simpul baru X ke dalam Singly Linked List yang awalnya kosong (Head = NULL, Tail = NULL).</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada mekanisme penyisipan Singly Linked List; penyederhanaan cabang lewat sentinel dibahas di Bab 4.C.</p>
<h4>Keterkaitan</h4>
<p>Melengkapi anatomi Bab 4.A sebelum masuk ke operasi hapus dan sentinel Bab 4.C. Sumber: Robert Sedgewick &amp; Kevin Wayne, Algorithms, 4th Ed. (2011) §1.3; Michael T. Goodrich dkk., Data Structures and Algorithms in Java, 6th Ed. (2014) §3.2.</p>
<h4>Kesalahan umum</h4>
<p>Menimpa prev.next = newNode sebelum menyimpan atau mengarahkan newNode.next ke prev.next sehingga ekor senarai terputus.</p>
</details>
<details>
<summary><h3>C. Operasi Hapus Simpul, Pencarian Linear, &amp; Penggunaan Dummy (Sentinel) Head</h3></summary>
<p><strong>Catatan:</strong> Menghilangkan percabangan khusus saat menghapus atau menyisipkan simpul pertama menggunakan simpul bayangan (Dummy Head).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mengimplementasikan penghapusan simpul, pencarian linear O(n), dan pola Dummy Head yang bersih.</p>
<h4>Poin bahasan</h4>
<ul><li>Hapus setelah simpul prev: simpan target = prev.next, ubah prev.next = target.next, lalu bebaskan memori target</li><li>Pencarian linear: telusuri curr = head selama curr != NULL hingga curr.val == kunci dalam O(n)</li><li>Dummy (Sentinel) Head: simpul fiktif sebelum head asli agar simpul pertama selalu punya pendahulu non-NULL</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Dummy Head (Sentinel Node) ialah simpul buatan tanpa nilai bisnis yang ditempatkan permanen di depan elemen pertama untuk menyatukan logika modifikasi simpul awal dan simpul tengah.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Dengan Dummy Head D di depan senarai, hasil akhir senarai selalu D.next, dan penghapusan simpul mana pun cukup mencari pendahulu prev lalu mengeksekusi prev.next = prev.next.next.</p>
<h4>Contoh &amp; latihan</h4>
<p>Diberikan senarai [7 → 3 → 7 → 9] untuk menghapus semua kemunculan nilai 7. Dengan Dummy Head D → 7 → 3 → 7 → 9, mulai dengan prev = D: saat prev.next == 7, sambungkan D.next = 3 (jangan geser prev dulu agar 3 dicek). Berikutnya 3 != 7 (prev geser ke 3), lalu 3.next == 7 (sambungkan 3.next = 9). Hasil D.next ialah [3 → 9] tanpa satupun kondisi khusus if (head == target). Latihan: Bagaimana Anda menghapus sebuah simpul X pada Singly Linked List jika hanya diberi pointer ke X itu sendiri (diketahui X bukan simpul terakhir) dan tanpa diberi Head?</p>
<h4>Batas Cakupan</h4>
<p>Membahas penghapusan dan pencarian dasar Singly Linked List; sentinel ganda (Head + Trailer) dibahas di Bab 5.B.</p>
<h4>Keterkaitan</h4>
<p>Memanfaatkan pola pointer aman Bab 4.B dan menjadi teknik standar pada Bab 18.C. Sumber: Thomas H. Cormen dkk., Introduction to Algorithms, 4th Ed. (2022) §10.2; Steven S. Skiena, The Algorithm Design Manual, 3rd Ed. (2020) §3.1.2.</p>
<h4>Kesalahan umum</h4>
<p>Menggeser pointer prev maju segera setelah menghapus simpul sehingga dua nilai target berurutan (misal 7 → 7) menyebabkan nilai kedua terlewat.</p>
</details>
<details>
<summary><h3>D. Pembalikan Singly Linked List (Iteratif Tiga Pointer &amp; Rekursif)</h3></summary>
<p><strong>Catatan:</strong> Membalik arah seluruh tautan senarai dalam satu kali lintasan O(n) waktu tanpa mengalokasikan simpul baru.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membandingkan pembalikan senarai secara iteratif (O(1) ruang) dan rekursif (O(n) stack ruang).</p>
<h4>Poin bahasan</h4>
<ul><li>Pendekatan Iteratif Tiga Pointer (prev, curr, next_temp): membalik tautan satu per satu dalam O(n) waktu dan O(1) ruang</li><li>Pendekatan Rekursif: membalik ekor mulai head.next lalu mengatur head.next.next = head dan head.next = NULL</li><li>Risiko Stack Overflow pada pembalikan rekursif untuk senarai panjang (misal &gt; 100.000 simpul)</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Pembalikan Senarai In-Place ialah proses mengubah arah setiap pointer next agar menunjuk simpul pendahulunya sehingga Tail lama menjadi Head baru tanpa menyalin data.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Loop iteratif: mulai prev = NULL, curr = head; selama curr != NULL: nxt = curr.next; curr.next = prev; prev = curr; curr = nxt; kembalikan prev.</p>
<h4>Contoh &amp; latihan</h4>
<p>Untuk membalik [1 → 2 → 3 → NULL]: Awal prev = NULL, curr = 1. Iterasi 1: nxt = 2, 1.next = NULL, prev = 1, curr = 2. Iterasi 2: nxt = 3, 2.next = 1, prev = 2, curr = 3. Iterasi 3: nxt = NULL, 3.next = 2, prev = 3, curr = NULL. Loop berhenti dan mengembalikan prev = 3 ([3 → 2 → 1 → NULL]) dalam 3 iterasi dan 3 variabel pointer. Latihan: Modifikasi algoritma iteratif tiga pointer untuk hanya membalik sebagian senarai dari posisi ke-L hingga ke-R saja.</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada pembalikan Singly Linked List; pembalikan rentang memakai Deque dibahas di Bab 12.D.</p>
<h4>Keterkaitan</h4>
<p>Menggunakan pola pointer aman Bab 4.B dan terhubung dengan Call Stack Bab 8.D. Sumber: Steven S. Skiena, The Algorithm Design Manual, 3rd Ed. (2020) §3.1.2; Robert Sedgewick &amp; Kevin Wayne, Algorithms, 4th Ed. (2011) §1.3.</p>
<h4>Kesalahan umum</h4>
<p>Lupa memutus head.next = NULL pada versi rekursif sehingga terbentuk siklus dua simpul antara elemen pertama dan kedua.</p>
</details>
<details>
<summary><h3>E. Masalah Klasik Singly Linked List: Deteksi Siklus (Floyd's Tortoise and Hare) &amp; Titik Tengah</h3></summary>
<p><strong>Catatan:</strong> Menemukan simpul tengah serta mendeteksi siklus dan titik masuk siklus hanya dengan dua pointer berkecepatan berbeda.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membuktikan algoritma Floyd's Tortoise and Hare untuk deteksi siklus dan penentuan awal siklus dalam O(1) ruang.</p>
<h4>Poin bahasan</h4>
<ul><li>Mencari titik tengah dalam 1 lintasan: pointer slow maju 1 langkah, fast maju 2 langkah; saat fast di ujung, slow tepat di tengah</li><li>Deteksi siklus (Floyd): jika ada siklus, fast dan slow pasti bertemu di dalam siklus dalam ≤ n langkah</li><li>Menemukan simpul awal siklus: setelah bertemu, kembalikan satu pointer ke Head lalu majukan keduanya 1 langkah hingga bertemu lagi</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Algoritma Floyd (Tortoise and Hare) ialah teknik dua penunjuk dengan kecepatan 1 langkah dan 2 langkah per iterasi untuk mendeteksi keberadaan dan pintu masuk siklus pada senarai dalam ruang O(1).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Misalkan jarak Head ke awal siklus = F, jarak awal siklus ke titik temu = a, dan panjang siklus = C. Karena jarak fast = 2 × jarak slow: F + a + kC = 2(F + a) → F = kC - a = (k - 1)C + (C - a).</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada senarai 1 → 2 → 3 → 4 → 5 → kembali ke 3 (F = 2 simpul sebelum siklus, C = 3 panjang siklus [3,4,5]): slow dan fast mulai di 1. Langkah 1: slow=2, fast=3. Langkah 2: slow=3, fast=5. Langkah 3: slow=4, fast=4 (bertemu di 4, sehingga a = 1). Kembalikan slow ke Head=1 sementara fast tetap di 4; majukan keduanya 1 langkah: (2, 5) lalu (3, 3) → bertemu tepat di simpul 3 (awal siklus)! Latihan: Jika senarai berjumlah genap [10 → 20 → 30 → 40], simpul mana yang ditunjuk slow saat loop while (fast != NULL &amp;&amp; fast.next != NULL) berhenti?</p>
<h4>Batas Cakupan</h4>
<p>Membahas teknik dua pointer pada Singly Linked List; struktur graf umum berderajat keluar &gt; 1 dibahas di Buku 11.</p>
<h4>Keterkaitan</h4>
<p>Menutup pembahasan Singly Linked List Bab 4 sebelum melangkah ke Doubly Linked List Bab 5. Sumber: Robert Sedgewick &amp; Kevin Wayne, Algorithms, 4th Ed. (2011) §1.3; Michael T. Goodrich dkk., Data Structures and Algorithms in Java, 6th Ed. (2014) §3.2.</p>
<h4>Kesalahan umum</h4>
<p>Menggunakan Hash Set O(n) ruang untuk mendeteksi siklus saat syarat batasan meminta ruang O(1) atau tidak memeriksa fast.next != NULL sebelum fast.next.next.</p>
</details>
</details>

<details>
<summary><h2>Bab 5: Doubly Linked List (Senarai Berantai Ganda)</h2></summary>
<p><strong>Catatan:</strong> Menambahkan navigasi dua arah dan penghapusan simpul O(1) dengan biaya satu pointer tambahan per simpul.</p>
<details>
<summary><h3>A. Anatomi Simpul Ganda (Prev + Data + Next) &amp; Biaya Memori Ekstra</h3></summary>
<p><strong>Catatan:</strong> Memahami struktur tiga bidang per simpul pada senarai berantai ganda serta konsekuensi ukuran memorinya.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Merancang simpul Doubly Linked List dan menghitung tambahan overhead pointer dibanding Singly Linked List.</p>
<h4>Poin bahasan</h4>
<ul><li>Setiap simpul menyimpan tiga komponen: prev (ke pendahulu), data, dan next (ke penerus)</li><li>Navigasi dua arah memungkinkan traversal maju dari Head maupun mundur dari Tail</li><li>Biaya memori pada sistem 64-bit: 16 byte pointer per simpul (prev + next), dua kali lebih besar dari Singly Linked List</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Doubly Linked List ialah senarai berantai di mana setiap simpul menyimpan dua referensi: next ke simpul sesudahnya dan prev ke simpul sebelumnya.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Total memori n simpul pada arsitektur 64-bit: M_DLL = n × (16 + ukuran_data_terjajar + overhead_allocator) byte.</p>
<h4>Contoh &amp; latihan</h4>
<p>Untuk 500.000 simpul bertipe int64 (8 byte data): Singly Linked List butuh 500.000 × (8 + 8) = 8 MB, sedangkan Doubly Linked List butuh 500.000 × (8 + 8 + 8) = 12 MB (kenaikan 50% pada ukuran simpul, atau 100% pada porsi pointer) demi mendapatkan kemampuan mundur dan hapus O(1). Latihan: Hitung total memori dalam megabita untuk 100.000 simpul Doubly Linked List dengan payload 16 byte pada sistem 64-bit (abaikan header allocator).</p>
<h4>Batas Cakupan</h4>
<p>Membahas anatomi dasar Doubly Linked List; teknik kompresi dua pointer menjadi satu dibahas pada XOR Linked List Bab 7.B.</p>
<h4>Keterkaitan</h4>
<p>Melanjutkan anatomi Singly Linked List Bab 4.A dan menjadi dasar struktur LRU Cache Bab 5.E. Sumber: Michael T. Goodrich dkk., Data Structures and Algorithms in Java, 6th Ed. (2014) §3.4; Thomas H. Cormen dkk., Introduction to Algorithms, 4th Ed. (2022) §10.2.</p>
<h4>Kesalahan umum</h4>
<p>Mengabaikan pembaruan pointer prev saat menyisipkan atau membalik simpul sehingga penelusuran maju benar namun penelusuran mundur rusak.</p>
</details>
<details>
<summary><h3>B. Sentinel Head dan Trailer Dummy untuk Menghilangkan Percabangan NULL</h3></summary>
<p><strong>Catatan:</strong> Menyederhanakan seluruh operasi sisip dan hapus menjadi kode tunggal bebas kasus tepi memakai dua simpul penjaga.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mengimplementasikan arsitektur Header dan Trailer Sentinel pada Doubly Linked List agar bebas pengecekan NULL.</p>
<h4>Poin bahasan</h4>
<ul><li>Keadaan senarai kosong: header.next == trailer dan trailer.prev == header</li><li>Setiap simpul data asli selalu terjepit di antara dua simpul valid (tidak pernah ada prev == NULL atau next == NULL)</li><li>Seluruh operasi sisip depan, sisip belakang, dan hapus tengah direduksi menjadi dua fungsi pembantu internal: addBetween dan removeNode</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Dual-Sentinel (Header &amp; Trailer) ialah pola desain Doubly Linked List yang menempatkan dua simpul penjaga tetap di kedua ujung sehingga setiap elemen data selalu memiliki pendahulu dan penerus non-NULL.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Fungsi sisip simpul baru X antara P dan S: X.prev = P; X.next = S; P.next = X; S.prev = X. Sisip depan cukup panggil addBetween(x, header, header.next).</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada Doubly Linked List dengan Header (H) dan Trailer (T): kondisi awal kosong ialah H ↔ T. Menambah A di depan memanggil addBetween(A, H, T) → H ↔ A ↔ T. Menambah B di belakang memanggil addBetween(B, T.prev, T) = addBetween(B, A, T) → H ↔ A ↔ B ↔ T. Menghapus A cukup memanggil remove(A): A.prev.next = A.next (H.next = B) dan A.next.prev = A.prev (B.prev = H), tanpa satu pun pernyataan if! Latihan: Bagaimana kondisi berhenti loop traversal maju pada Doubly Linked List yang memakai Header dan Trailer sentinel?</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada pola Dual-Sentinel; penggunaan satu sentinel melingkar dibahas di Bab 6.A.</p>
<h4>Keterkaitan</h4>
<p>Mengembangkan konsep Dummy Head Bab 4.C ke struktur dua arah. Sumber: Michael T. Goodrich dkk., Data Structures and Algorithms in Java, 6th Ed. (2014) §3.4; Thomas H. Cormen dkk., Introduction to Algorithms, 4th Ed. (2022) §10.2.</p>
<h4>Kesalahan umum</h4>
<p>Tetap menulis percabangan if (node == head) dan if (node == tail) secara berulang meski sudah memasang sentinel Header dan Trailer.</p>
</details>
<details>
<summary><h3>C. Sisip dan Hapus O(1) dengan Referensi Simpul Langsung</h3></summary>
<p><strong>Catatan:</strong> Membuktikan keunggulan utama Doubly Linked List dalam menghapus atau memindahkan simpul secara instan ketika alamat simpul diketahui.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menjalankan penghapusan dan pemindahan simpul ke posisi kepala dalam waktu terburuk O(1).</p>
<h4>Poin bahasan</h4>
<ul><li>Penghapusan simpul X secara langsung: tidak perlu mencari pendahulu dari Head karena X.prev sudah tersedia</li><li>Pemindahan simpul X ke depan (Move-to-Front): gabungkan unlink(X) dalam O(1) dan insertAfterHeader(X) dalam O(1)</li><li>Kombinasi dengan Hash Map (alamat kunci → pointer simpul) untuk mengakses lalu memindahkan simpul mana saja dalam O(1)</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Unlink O(1) ialah pelepasan sebuah simpul X dari Doubly Linked List hanya dengan menyambungkan kedua tetangganya (X.prev.next = X.next dan X.next.prev = X.prev) tanpa traversal.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Operasi moveToFront(X) dijalankan dalam 6 penugasan pointer konstan: (1) lepas X dari posisi lama (2 penugasan), (2) sisip X setelah header (4 penugasan).</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada daftar [H ↔ A ↔ B ↔ C ↔ D ↔ T], pengguna meminta memindahkan simpul C ke paling depan. Tanpa mencari dari H, langsung akses C.prev (B) dan C.next (D): atur B.next = D dan D.prev = B (tersisa A ↔ B ↔ D). Lalu sisipkan C antara H dan A: C.prev = H, C.next = A, H.next = C, A.prev = C. Hasil [H ↔ C ↔ A ↔ B ↔ D ↔ T] tuntas dalam tepat 6 operasi pointer O(1). Latihan: Apa yang terjadi jika kita memanggil unlink(X) tanpa menjaga agar panjang senarai dikurangi 1 atau lupa memeriksa apakah X sebenarnya sudah pernah dilepas?</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada mekanika unlink dan pemindahan O(1); integrasi penuh dengan Hash Map untuk LRU Cache dibahas di Bab 5.E.</p>
<h4>Keterkaitan</h4>
<p>Menjadi mekanisme inti bagi Move-to-Front Bab 7.C dan LRU Cache Bab 5.E. Sumber: Thomas H. Cormen dkk., Introduction to Algorithms, 4th Ed. (2022) §10.2; Steven S. Skiena, The Algorithm Design Manual, 3rd Ed. (2020) §3.1.2.</p>
<h4>Kesalahan umum</h4>
<p>Mencari simpul X dari Head dengan loop while (curr != X) padahal pointer X sudah diberikan sebagai argumen fungsi.</p>
</details>
<details>
<summary><h3>D. Perbandingan Menyeluruh Singly vs. Doubly Linked List</h3></summary>
<p><strong>Catatan:</strong> Menentukan pilihan paling hemat memori dan paling cepat antara senarai satu arah dan dua arah untuk skenario nyata.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membandingkan Singly dan Doubly Linked List berdasarkan memori, kompleksitas hapus ekor/simpul acak, dan kompleksitas kode.</p>
<h4>Poin bahasan</h4>
<ul><li>Singly lebih unggul pada memori (1 pointer/simpul) dan cukup untuk Stack, Queue FIFO, serta traversal satu arah</li><li>Doubly wajib dipakai jika butuh hapus ekor O(1), hapus simpul via referensi langsung O(1), atau iterasi mundur</li><li>Biaya pemeliharaan invarian: Doubly butuh 2× lebih banyak penulisan pointer saat mutasi</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Matriks Pemilihan Senarai ialah perbandingan terstruktur antara Singly dan Doubly Linked List diukur dari biaya ruang per simpul, dukungan arah iterasi, dan kompleksitas penghapusan.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Gunakan Singly jika hanya butuh sisip/hapus di depan (atau tambah di belakang); gunakan Doubly jika ada penghapusan acak berbasis referensi atau kebutuhan maju-mundur.</p>
<h4>Contoh &amp; latihan</h4>
<p>Misalkan aplikasi mengimplementasikan Stack berkapasitas 10 juta entri int64. Memakai Singly Linked List butuh 10^7 × 16 B = 160 MB, sedangkan Doubly Linked List butuh 10^7 × 24 B = 240 MB (pemborosan 80 MB RAM yang tidak pernah terpakai karena Stack tidak pernah menghapus dari ekor atau tengah). Latihan: Struktur mana yang lebih tepat untuk mengimplementasikan Queue FIFO murni (enqueue di belakang, dequeue di depan) dan mengapa?</p>
<h4>Batas Cakupan</h4>
<p>Membahas perbandingan Singly vs. Doubly Linked List; perbandingan melawan Array dan Deque dibahas di Bab 11 dan Bab 15.</p>
<h4>Keterkaitan</h4>
<p>Merangkum Bab 4 dan Bab 5 sebelum masuk ke aplikasi praktis Bab 5.E. Sumber: Steven S. Skiena, The Algorithm Design Manual, 3rd Ed. (2020) §3.1.3; Michael T. Goodrich dkk., Data Structures and Algorithms in Java, 6th Ed. (2014) §3.4.</p>
<h4>Kesalahan umum</h4>
<p>Memilih Doubly Linked List secara default untuk semua kebutuhan daftar tertaut termasuk Stack dan Queue sederhana.</p>
</details>
<details>
<summary><h3>E. Studi Kasus Terapan: Pemutar Musik, Riwayat Peramban, &amp; Fondasi LRU Cache</h3></summary>
<p><strong>Catatan:</strong> Menerapkan Doubly Linked List pada tiga aplikasi nyata yang mengandalkan perpindahan maju-mundur dan penyusunan ulang O(1).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Merancang model data untuk daftar putar musik, navigasi Back/Forward peramban, dan kerangka LRU Cache O(1).</p>
<h4>Poin bahasan</h4>
<ul><li>Pemutar Musik (Playlist): pointer current bergerak next/prev saat ganti lagu, dan sisip/hapus lagu dari antrean di O(1)</li><li>Riwayat Peramban (Back/Forward): saat mundur lalu membuka tautan baru, potong semua simpul di sebelah kanan current</li><li>Fondasi LRU Cache: Hash Map (key → pointer Node) + Doubly Linked List (Node terbaru di depan, Node terlama di ekor untuk eviksi O(1))</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>LRU (Least Recently Used) Cache ialah penyimpan berkapasitas tetap yang membuang entri paling lama tidak diakses saat penuh, dibangun dari gabungan Hash Map dan Doubly Linked List untuk mencapai get dan put O(1).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pada LRU Cache: get(k) mencari node via Hash Map O(1) lalu moveToFront(node) O(1); put(k, v) saat penuh menghapus trailer.prev (simpul paling lama) dan kunci di Hash Map dalam O(1).</p>
<h4>Contoh &amp; latihan</h4>
<p>Sebuah LRU Cache berkapasitas 3 menerima operasi: put(A,1), put(B,2), put(C,3), get(A), put(D,4). Urutan Doubly Linked List dari depan ke belakang: [A] → [B, A] → [C, B, A] → get(A) memindahkan A ke depan menjadi [A, C, B] dalam O(1) → put(D,4) mengusir ekor B (trailer.prev) menjadi [D, A, C] dan menghapus B dari Hash Map dalam O(1). Latihan: Mengapa Singly Linked List tidak dapat digunakan menggantikan Doubly Linked List untuk mencapai kompleksitas get dan put O(1) pada LRU Cache?</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada aplikasi Doubly Linked List; analisis sistem caching terdistribusi (Redis) berada di Buku 26.</p>
<h4>Keterkaitan</h4>
<p>Mengaplikasikan langsung operasi Bab 5.C dan terhubung dengan manajemen memori Bab 13. Sumber: Michael T. Goodrich dkk., Data Structures and Algorithms in Java, 6th Ed. (2014) §3.4; Steven S. Skiena, The Algorithm Design Manual, 3rd Ed. (2020) §3.1.</p>
<h4>Kesalahan umum</h4>
<p>Melupakan penghapusan kunci dari Hash Map saat simpul ekor diusir dari Doubly Linked List sehingga menimbulkan memory leak dan data yatim.</p>
</details>
</details>

<details>
<summary><h2>Bab 6: Circular Linked List (Senarai Berantai Melingkar)</h2></summary>
<p><strong>Catatan:</strong> Menghubungkan ujung akhir senarai kembali ke kepala untuk pemrosesan siklik, penjadwalan bergilir, dan akses dua ujung dengan satu pointer.</p>
<details>
<summary><h3>A. Struktur Melingkar Tunggal (Tail.next = Head) &amp; Melingkar Ganda</h3></summary>
<p><strong>Catatan:</strong> Memahami topologi cincin tertutup tanpa penanda NULL pada simpul terakhir.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membedakan Circular Singly Linked List dan Circular Doubly Linked List beserta kondisi kosong dan satu elemen.</p>
<h4>Poin bahasan</h4>
<ul><li>Circular Singly Linked List: tidak ada pointer NULL di ujung; simpul terakhir menunjuk kembali ke simpul pertama (tail.next == head)</li><li>Kasus khusus 1 elemen: node.next == node (menunjuk dirinya sendiri)</li><li>Circular Doubly Linked List: head.prev == tail dan tail.next == head, membentuk cincin dua arah penuh</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Circular Linked List ialah varian senarai berantai di mana simpul terakhir menunjuk kembali ke simpul pertama sehingga membentuk lintasan tertutup tanpa terminator NULL.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pada Circular Singly Linked List dengan 1 simpul S: S.next = S; pada Circular Doubly Linked List dengan 1 simpul S: S.next = S dan S.prev = S.</p>
<h4>Contoh &amp; latihan</h4>
<p>Dalam permainan papan beranggotakan 4 pemain [P1, P2, P3, P4] memakai Circular Singly Linked List, struktur tautannya ialah P1 → P2 → P3 → P4 → P1. Jika P2 keluar dari permainan, cukup arahkan P1.next = P3 sehingga tersisa cincin 3 pemain [P1 → P3 → P4 → P1] tanpa perlu memeriksa apakah ada simpul yang bernilai NULL di ujung. Latihan: Bagaimana membedakan senarai kosong dengan senarai berisi 1 elemen pada Circular Linked List yang hanya menyimpan pointer tail?</p>
<h4>Batas Cakupan</h4>
<p>Membahas struktur cincin tertaut berbasis pointer; implementasi cincin di atas array statik dibahas di Bab 10.</p>
<h4>Keterkaitan</h4>
<p>Menjadi dasar operasi cincin Bab 6.B–6.C serta simulasi Josephus Bab 6.D. Sumber: Michael T. Goodrich dkk., Data Structures and Algorithms in Java, 6th Ed. (2014) §3.3; Thomas H. Cormen dkk., Introduction to Algorithms, 4th Ed. (2022) §10.2.</p>
<h4>Kesalahan umum</h4>
<p>Menjalankan loop traversal standar while (curr != NULL) pada Circular Linked List yang menyebabkan infinite loop karena tidak ada simpul NULL.</p>
</details>
<details>
<summary><h3>B. Operasi Dasar pada Circular Linked List &amp; Kondisi Berhenti Traversal</h3></summary>
<p><strong>Catatan:</strong> Menguasai pola loop do-while yang aman agar penelusuran tepat berhenti setelah mengelilingi seluruh simpul satu kali.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mengimplementasikan traversal, sisip, hapus, dan operasi rotate() pada Circular Linked List tanpa terjebak infinite loop.</p>
<h4>Poin bahasan</h4>
<ul><li>Pola traversal aman: jika head != NULL, mulai curr = head lalu gunakan do { proses(curr); curr = curr.next; } while (curr != head)</li><li>Operasi rotate(): memindahkan elemen paling depan ke paling belakang cukup dengan satu langkah head = head.next (atau tail = tail.next) dalam O(1)!</li><li>Penghapusan simpul tunggal: jika hanya ada 1 simpul (curr.next == curr), atur head/tail menjadi NULL</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Rotasi Cincin (Rotate) ialah operasi menggeser titik awal senarai melingkar maju satu posisi ke penerusnya dalam waktu konstan O(1) tanpa memutus atau menyalin simpul.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk memindahkan kepala senarai melingkar ke belakang: cukup geser penunjuk tail = tail.next (karena tail.next adalah head lama, maka head lama otomatis menjadi tail baru!).</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada antrean tugas melingkar dengan tail menunjuk C pada cincin [A → B → C → A]: memanggil rotate() hanya mengubah tail = tail.next sehingga tail sekarang menunjuk A, dan head (tail.next) menjadi B → cincin terbaca [B → C → A → B]. Waktu eksekusinya O(1) konstan, baik untuk 3 elemen maupun 10 juta elemen. Latihan: Tuliskan kondisi loop do-while yang tepat untuk menghitung jumlah simpul pada Circular Linked List bila diberi pointer start (asumsi start != NULL).</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada operasi dasar dan traversal aman Circular Linked List; pola iterator fail-fast dibahas di Bab 14.B.</p>
<h4>Keterkaitan</h4>
<p>Memanfaatkan sifat cincin Bab 6.A dan menjadi kunci efisiensi Bab 6.C. Sumber: Michael T. Goodrich dkk., Data Structures and Algorithms in Java, 6th Ed. (2014) §3.3; Robert Sedgewick &amp; Kevin Wayne, Algorithms, 4th Ed. (2011) §1.3.</p>
<h4>Kesalahan umum</h4>
<p>Memakai loop while (curr != head) dengan inisialisasi curr = head sebelum loop sehingga badan loop tidak pernah dieksekusi sama sekali.</p>
</details>
<details>
<summary><h3>C. Penggunaan Tail Pointer Tunggal untuk Mendukung Akses Depan dan Belakang O(1)</h3></summary>
<p><strong>Catatan:</strong> Menghemat satu pointer referensi pada objek senarai dengan hanya menyimpan Tail, karena Head selalu tersedia di Tail.next.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mengimplementasikan addFirst, addLast, dan removeFirst dalam O(1) hanya menggunakan satu pointer Tail.</p>
<h4>Poin bahasan</h4>
<ul><li>Mengapa menyimpan Head saja memaksa addLast berjalan O(n), sedangkan menyimpan Tail saja membuat Head = Tail.next langsung tersedia di O(1)</li><li>addFirst(x): buat node X, set X.next = tail.next, lalu tail.next = X (Tail tetap sama)</li><li>addLast(x): jalankan addFirst(x) lalu cukup geser tail = tail.next (= X) dalam O(1)</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Representasi Tail-Only ialah desain Circular Singly Linked List yang hanya menyimpan satu referensi ke simpul terakhir (tail) karena simpul pertama selalu dapat diakses langsung lewat tail.next.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Jika tail == NULL (kosong): buat node X, set X.next = X, tail = X. Jika tidak kosong: addFirst menyisipkan setelah tail; addLast menyisipkan setelah tail lalu tail = tail.next.</p>
<h4>Contoh &amp; latihan</h4>
<p>Diberikan Circular Linked List berisi [10 → 20 → 10] dengan tail = 20. Operasi addFirst(5): buat 5, atur 5.next = tail.next (10), atur tail.next = 5 → cincin menjadi [5 → 10 → 20 → 5] dengan tail tetap 20 (head = 5). Operasi addLast(30): sisipkan 30 setelah tail (30.next = 5, 20.next = 30) lalu geser tail = 30 → cincin menjadi [5 → 10 → 20 → 30 → 5]. Latihan: Mengapa operasi removeLast (menghapus simpul terakhir) tetap membutuhkan waktu O(n) pada representasi Tail-Only Circular Singly Linked List?</p>
<h4>Batas Cakupan</h4>
<p>Membahas optimasi satu pointer Tail pada Circular Singly Linked List; aplikasi Queue penuh dibahas di Bab 9.</p>
<h4>Keterkaitan</h4>
<p>Menjadi cara paling ringkas membangun Queue melingkar (Bab 9.C). Sumber: Michael T. Goodrich dkk., Data Structures and Algorithms in Java, 6th Ed. (2014) §3.3; Thomas H. Cormen dkk., Introduction to Algorithms, 4th Ed. (2022) §10.2.</p>
<h4>Kesalahan umum</h4>
<p>Menyimpan Head saja pada Circular Singly Linked List sehingga harus berjalan mengelilingi seluruh n simpul setiap kali menambah di akhir.</p>
</details>
<details>
<summary><h3>D. Masalah Josephus (Josephus Problem) dengan Simulasi Circular Linked List</h3></summary>
<p><strong>Catatan:</strong> Memecahkan teka-teki eliminasi melingkar klasik melalui simulasi langsung penghapusan simpul setiap k langkah.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menjalankan simulasi Masalah Josephus memakai Circular Singly Linked List serta membandingkannya dengan rumus rekurensi O(n).</p>
<h4>Poin bahasan</h4>
<ul><li>Definisi masalah: n orang berdiri melingkar (1 s.d. n); setiap hitungan ke-k, satu orang dieliminasi hingga tersisa 1 pemenang</li><li>Simulasi langsung memakai Circular Linked List: maju k - 1 langkah, hapus simpul berikutnya dalam O(1), ulangi n - 1 kali → total O(n · k)</li><li>Pembanding analitis: rumus rekurensi Josephus J(n, k) = (J(n - 1, k) + k) mod n dengan J(1, k) = 0 dalam O(n) waktu dan O(1) ruang</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Masalah Josephus ialah persoalan eliminasi siklik di mana dari n elemen pada lingkaran, setiap elemen ke-k dihapus secara berulang hingga tersisa tepat satu elemen terakhir.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Simulasi Circular List memakan waktu O(n · k) untuk melacak urutan penuh yang tereliminasi; jika hanya butuh pemenang terakhir, gunakan J(n, k) = (J(n - 1, k) + k) mod n (indeks 0).</p>
<h4>Contoh &amp; latihan</h4>
<p>Misalkan n = 5 orang [1, 2, 3, 4, 5] dalam cincin dengan langkah k = 2 (eliminasi tiap orang ke-2). Mulai dari 1: hitung 1, eliminasi 2 → [1, 3, 4, 5]. Mulai dari 3: hitung 3, eliminasi 4 → [1, 3, 5]. Mulai dari 5: hitung 5, eliminasi 1 → [3, 5]. Mulai dari 3: hitung 3, eliminasi 5 → pemenang = 3. Verifikasi rumus: J(1,2)=0, J(2,2)=(0+2)%2=0, J(3,2)=(0+2)%3=2, J(4,2)=(2+2)%4=0, J(5,2)=(0+2)%5=2 (indeks 0) → indeks-1 = 2 + 1 = 3! Latihan: Telusuri urutan eliminasi untuk n = 6 orang dengan langkah k = 3 menggunakan Circular Linked List dan verifikasi pemenangnya dengan rumus rekurensi.</p>
<h4>Batas Cakupan</h4>
<p>Membahas simulasi Circular Linked List dan verifikasi rekurensi dasar; solusi berbasis Fenwick Tree untuk n besar dan k besar dibahas di Buku 05.</p>
<h4>Keterkaitan</h4>
<p>Menguji penerapan hapus simpul cincin Bab 6.B–6.C. Sumber: Robert Sedgewick &amp; Kevin Wayne, Algorithms, 4th Ed. (2011) §1.3; Michael T. Goodrich dkk., Data Structures and Algorithms in Java, 6th Ed. (2014) §3.3.</p>
<h4>Kesalahan umum</h4>
<p>Lupa bahwa langkah ke-k berarti maju k - 1 kali dari simpul awal penghitungan untuk mencapai pendahulu korban yang akan dihapus.</p>
</details>
<details>
<summary><h3>E. Aplikasi Penjadwalan Round-Robin pada Sistem Operasi &amp; Permainan Multi-Pemain</h3></summary>
<p><strong>Catatan:</strong> Menerapkan rotasi O(1) pada Circular Linked List untuk membagi jatah waktu CPU secara adil antar-proses.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Merancang penjadwal Round-Robin dengan kuanta waktu tetap serta manajemen giliran dinamis di mana proses bisa masuk dan keluar.</p>
<h4>Poin bahasan</h4>
<ul><li>Penjadwal CPU Round-Robin: tiap proses di antrean cincin mendapat jatah kuanta waktu q milidetik lalu diputar ke belakang via rotate()</li><li>Keunggulan dibanding array biasa: proses yang selesai dihapus di O(1) dan proses baru disisip sebelum posisi aktif tanpa menggeser elemen</li><li>Permainan multi-pemain bergilir (turn-based) dan rotasi daftar server sehat pada penyeimbang beban lokal</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Penjadwalan Round-Robin ialah algoritma pembagian sumber daya secara siklik yang memberikan irisan waktu tetap (time quantum q) kepada setiap proses aktif secara bergiliran tanpa prioritas.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Jika proses membutuhkan total waktu eksekusi T dan kuanta waktu = q, proses tersebut mengalami maksimal ⌈T / q⌉ kali giliran (rotasi) di dalam cincin.</p>
<h4>Contoh &amp; latihan</h4>
<p>Tiga proses P1 (butuh 10 ms), P2 (4 ms), P3 (7 ms) dijadwalkan dengan Round-Robin q = 4 ms pada cincin [P1, P2, P3]. Putaran 1: P1 jalan 4 ms (sisa 6 ms, rotate ke belakang); P2 jalan 4 ms (sisa 0 ms, hapus dari cincin dalam O(1)); P3 jalan 4 ms (sisa 3 ms, rotate). Tersisa [P1, P3]. Putaran 2: P1 jalan 4 ms (sisa 2 ms, rotate); P3 jalan 3 ms (sisa 0 ms, hapus). Putaran 3: P1 jalan 2 ms (selesai). Total pergantian konteks hanya 6 kali. Latihan: Apa yang terjadi jika nilai kuanta waktu q ditetapkan terlalu kecil (misal q = 0,1 ms padahal biaya context switch 0,05 ms) atau terlalu besar (q = 10 detik)?</p>
<h4>Batas Cakupan</h4>
<p>Menutup Bab 6 mengenai Circular Linked List; implementasi penjadwal proses OS lengkap di tingkat kernel di luar cakupan.</p>
<h4>Keterkaitan</h4>
<p>Mengaplikasikan operasi rotate() Bab 6.B dan terhubung dengan Ring Buffer Bab 10. Sumber: Michael T. Goodrich dkk., Data Structures and Algorithms in Java, 6th Ed. (2014) §3.3; Steven S. Skiena, The Algorithm Design Manual, 3rd Ed. (2020) §3.1–§3.2.</p>
<h4>Kesalahan umum</h4>
<p>Memakai array linier biasa dengan penghapusan di indeks 0 berulang untuk antrean Round-Robin sehingga tiap pergantian giliran memakan waktu O(n).</p>
</details>
</details>

<details>
<summary><h2>Bab 7: Varian Memori Lanjutan Struktur Tertaut</h2></summary>
<p><strong>Catatan:</strong> Mengoptimalkan lokalitas cache, jejak pointer, dan biaya alokasi pada senarai berantai untuk aplikasi sistem berkinerja tinggi.</p>
<details>
<summary><h3>A. Unrolled Linked List: Menggabungkan Array Mini per Simpul demi Lokalitas Cache</h3></summary>
<p><strong>Catatan:</strong> Menekan overhead pointer sekaligus memicu prefetching CPU dengan menyimpan array kecil di dalam setiap simpul linked list.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Merancang struktur Unrolled Linked List serta menghitung ukuran array per simpul agar pas dengan ukuran cache line.</p>
<h4>Poin bahasan</h4>
<ul><li>Setiap simpul menyimpan array berkapasitas K (misal K = 8 atau 16), penghitung num_elements, dan satu pointer next</li><li>Keunggulan: overhead pointer turun K× lipat dan traversal memanfaatkan cache line CPU secara optimal</li><li>Operasi sisip saat simpul penuh: belah simpul menjadi dua (masing-masing berisi ⌈K/2⌉ elemen) agar sisip lokal tetap cepat</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Unrolled Linked List ialah variasi senarai berantai di mana setiap simpul menyimpan sebuah larik kecil berisi beberapa elemen alih-alih satu elemen tunggal.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk tipe data berukuran s byte pada simpul berkapasitas K elemen dan pointer p byte, rasio overhead berkurang menjadi p / (K · s + p). Saat simpul penuh, pemecahan simpul (split) memindahkan K/2 elemen ke simpul baru.</p>
<h4>Contoh &amp; latihan</h4>
<p>Menyimpan 1.000.000 integer 32-bit (4 byte) dalam Singly Linked List biasa membutuhkan 1.000.000 × (4 + 4 padding + 8 pointer) = 16 MB. Dengan Unrolled Linked List berkapasitas K = 14 elemen per simpul (14 × 4 = 56 byte data + 4 byte count + 8 byte next ≈ 68 byte, atau K = 12 → 60 byte tepat muat 1 cache line 64 byte!), jumlah simpul turun menjadi 83.334 buah (~5,33 MB total, hemat 67% RAM!). Latihan: Jelaskan aturan penggabungan (merge) ketika jumlah elemen dalam satu simpul Unrolled Linked List turun di bawah K/2 akibat penghapusan.</p>
<h4>Batas Cakupan</h4>
<p>Membahas Unrolled Linked List; struktur pohon B-Tree untuk indeks cakram dibahas di buku basis data.</p>
<h4>Keterkaitan</h4>
<p>Menggabungkan keunggulan Array Bab 2 dan Linked List Bab 4, serta menjadi fondasi Gap/Rope di Bab 16.A. Sumber: Steven S. Skiena, The Algorithm Design Manual, 3rd Ed. (2020) §3.1; Thomas H. Cormen dkk., Introduction to Algorithms, 4th Ed. (2022) §10.2–§10.3.</p>
<h4>Kesalahan umum</h4>
<p>Memilih kapasitas blok K terlalu besar (misal K = 10.000) sehingga penyisipan lokal kehilangan keunggulannya karena menggeser ribuan elemen.</p>
</details>
<details>
<summary><h3>B. XOR Linked List: Kompresi Dua Pointer Menjadi Satu Bidang Alamat Bitwise</h3></summary>
<p><strong>Catatan:</strong> Memampatkan Doubly Linked List agar memakai memori pointer sehemat Singly Linked List memakai operasi XOR alamat.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menjelaskan mekanisme traversal dua arah pada XOR Linked List menggunakan alamat pendahulu atau penerus.</p>
<h4>Poin bahasan</h4>
<ul><li>Setiap simpul hanya menyimpan satu bidang link = addr(prev) XOR addr(next)</li><li>Traversal maju dari prev ke curr: next = prev XOR curr.link</li><li>Keterbatasan utama: tidak bisa mulai traversal dari tengah hanya dengan 1 pointer simpul dan tidak kompatibel dengan Garbage Collector standar</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>XOR Linked List ialah struktur senarai berantai ganda hemat-memori yang mengompresi dua penunjuk prev dan next ke dalam satu nilai integer melalui operasi bitwise Exclusive-OR: link = ptr(prev) ⊕ ptr(next).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Sifat identitas XOR: A ⊕ A = 0 dan A ⊕ 0 = A. Dari simpul prev dan curr, alamat penerus ialah next = prev ⊕ curr.link; arah sebaliknya ialah prev = next ⊕ curr.link.</p>
<h4>Contoh &amp; latihan</h4>
<p>Misalkan tiga simpul beralamat desimal A = 100, B = 200, C = 300 (NULL = 0). Nilai link tersimpan: A.link = 0 ⊕ 200 = 200; B.link = 100 ⊕ 300 = 392; C.link = 200 ⊕ 0 = 200. Saat berjalan maju dari A ke B (prev = 100, curr = 200), hitung penerus B: next = 100 ⊕ B.link = 100 ⊕ 392 = 300 (alamat C!). Total pointer per simpul berkurang dari 16 byte menjadi 8 byte (hemat 50% porsi pointer). Latihan: Mengapa pemakaian XOR Linked List dilarang pada bahasa ber-Garbage Collector seperti Java atau Go?</p>
<h4>Batas Cakupan</h4>
<p>Membahas teknik kompresi alamat XOR Linked List untuk sistem C/C++ tertanam; tidak dipakai di aplikasi umum.</p>
<h4>Keterkaitan</h4>
<p>Menjadi variasi lanjutan dari Doubly Linked List Bab 5.A dan terkait dengan manajemen memori Bab 13. Sumber: Thomas H. Cormen dkk., Introduction to Algorithms, 4th Ed. (2022) §10.2–§10.3; Steven S. Skiena, The Algorithm Design Manual, 3rd Ed. (2020) §3.1.2.</p>
<h4>Kesalahan umum</h4>
<p>Mencoba menghapus sebuah simpul pada XOR Linked List hanya dengan menerima satu pointer simpul tengah tanpa mengetahui alamat salah satu tetangganya.</p>
</details>
<details>
<summary><h3>C. Self-Organizing List (Move-to-Front, Transpose, Count Heuristic)</h3></summary>
<p><strong>Catatan:</strong> Mempercepat pencarian berulang pada senarai berantai tanpa pengurutan penuh dengan memajukan elemen yang sering diakses.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membandingkan tiga heuristik organisasi mandiri (Move-to-Front, Transpose, Count) terhadap pola akses miring.</p>
<h4>Poin bahasan</h4>
<ul><li>Move-to-Front (MTF): setiap kali elemen ditemukan, pindahkan langsung ke kepala senarai dalam O(1) (adaptif sangat cepat)</li><li>Transpose Heuristic: tukar elemen yang diakses satu langkah lebih dekat ke kepala (lebih stabil terhadap akses kebetulan satu kali)</li><li>Count Heuristic: simpan penghitung frekuensi tiap simpul dan jaga senarai tetap terurut berdasarkan frekuensi</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Self-Organizing List ialah senarai berantai yang secara dinamis menyusun ulang posisi simpulnya setiap kali terjadi pencarian agar elemen berprobabilitas akses tinggi berada dekat dengan Head.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Di bawah distribusi akses tak seragam (misal aturan 80-20), metode Move-to-Front memiliki rasio kompetitif paling buruk 2× terhadap urutan statis optimal secara teoretis.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada senarai [A, B, C, D] dengan urutan pencarian D, D, D, C: Pencarian biasa selalu memeriksa 4 langkah untuk D (total 3 × 4 + 3 = 15 perbandingan). Dengan Move-to-Front: D pertama butuh 4 langkah lalu pindah ke depan → [D, A, B, C]; D kedua dan ketiga masing-masing hanya 1 langkah; C butuh 4 langkah lalu pindah → [C, D, A, B]. Total hanya 4 + 1 + 1 + 4 = 10 perbandingan (hemat 33% bahkan pada urutan pendek!). Latihan: Bandingkan perilaku Transpose dan Move-to-Front apabila elemen terakhir pada senarai sepanjang 100 simpul diakses 5 kali berturut-turut.</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada heuristik linear Self-Organizing List; struktur Skip List probabilistik untuk pencarian O(log n) dibahas di Buku 02.</p>
<h4>Keterkaitan</h4>
<p>Menggunakan operasi pemindahan simpul Bab 5.C dan berkaitan dengan LRU Cache Bab 5.E. Sumber: Steven S. Skiena, The Algorithm Design Manual, 3rd Ed. (2020) §3.1; Michael T. Goodrich dkk., Data Structures and Algorithms in Java, 6th Ed. (2014) §3.2–§3.4.</p>
<h4>Kesalahan umum</h4>
<p>Menggunakan Count Heuristic tanpa memperhatikan overhead pembaruan posisi yang memicu pergeseran simpul saat akses tinggi.</p>
</details>
<details>
<summary><h3>D. Free List &amp; Simulasi Linked List di Atas Array Statik (Cursor-Based List)</h3></summary>
<p><strong>Catatan:</strong> Mengimplementasikan semantik linked list di lingkungan tanpa alokasi heap dinamis (seperti sistem tertanam atau kompetisi pemrograman).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membangun Cursor-Based Linked List memakai dua larik paralel (data[] dan next[]) serta tumpukan Free List untuk manajemen slot kosong.</p>
<h4>Poin bahasan</h4>
<ul><li>Representasi Multiple-Array (Cormen §10.3): indeks integer menggantikan pointer memori fisik (nilai -1 berarti NULL)</li><li>Free List: senarai tertaut khusus yang merangkai semua indeks slot kosong agar alokasi dan pembebasan berjalan O(1)</li><li>Keunggulan: nol fragmentasi heap, seluruh simpul berdampingan di blok array tunggal (ramah cache)</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Cursor-Based Linked List ialah simulasi senarai berantai di atas larik statik di mana tautan antar-simpul direpresentasikan oleh indeks integer larik dan slot kosong dikelola oleh Free List.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Alokasi simpul baru: ambil idx = free_head; free_head = next[free_head]. Pembebasan simpul idx: next[idx] = free_head; free_head = idx (keduanya tepat O(1)).</p>
<h4>Contoh &amp; latihan</h4>
<p>Sebuah sistem tertanam mengalokasikan larik data[5] dan next[5], dengan free_head = 0 dan next awal = [1, 2, 3, 4, -1] (semua slot bebas). Alokasi 2 simpul untuk nilai 50 dan 80 mengambil indeks 0 dan 1 (free_head menjadi 2) dengan head = 0, next[0] = 1, next[1] = -1. Saat simpul di indeks 0 dihapus, ia dikembalikan ke Free List: next[0] = 2 dan free_head = 0, sehingga bebas dipakai lagi tanpa memanggil malloc/free. Latihan: Hitung penghematan memori Cursor-Based List berkapasitas maksimal 50.000 simpul int32 apabila next[] cukup memakai tipe uint16_t (2 byte) alih-alih pointer 64-bit (8 byte).</p>
<h4>Batas Cakupan</h4>
<p>Membahas representasi array untuk objek tertaut (Cormen §10.3); Memory Pool/Slab Allocator umum dibahas di Bab 13.C.</p>
<h4>Keterkaitan</h4>
<p>Menjadi teknik dasar bagi Memory Pool Bab 13.C dan lingkungan sistem tanpa heap. Sumber: Thomas H. Cormen dkk., Introduction to Algorithms, 4th Ed. (2022) §10.3; Steven S. Skiena, The Algorithm Design Manual, 3rd Ed. (2020) §3.1.</p>
<h4>Kesalahan umum</h4>
<p>Menandai slot kosong dengan memindai seluruh larik secara linear O(n) setiap kali ingin mengalokasikan simpul baru alih-alih memakai Free List O(1).</p>
</details>
<details>
<summary><h3>E. Intrusive Linked List (Gaya Kernel Linux list_head) vs. Non-Intrusive</h3></summary>
<p><strong>Catatan:</strong> Memahami pola desain di mana tautan simpul ditanam langsung di dalam struct data untuk menghindari alokasi terpisah.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membedakan Intrusive dan Non-Intrusive Linked List serta menjelaskan cara memperoleh struct induk dari alamat pointer tautan.</p>
<h4>Poin bahasan</h4>
<ul><li>Non-Intrusive (std::list): wadah mengalokasikan pembungkus Node { T val; Node* next; } terpisah dari objek</li><li>Intrusive (struct list_head di Kernel Linux): bidang { prev, next } disematkan langsung sebagai anggota di dalam struct Task/Buffer</li><li>Keunggulan Intrusive: 0 alokasi memori ekstra saat memasukkan objek ke daftar, dan satu objek dapat berada di banyak daftar sekaligus</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Intrusive Linked List ialah desain senarai berantai yang menyematkan pointer tautan langsung ke dalam definisi tipe data objeknya sendiri, bukan membungkus objek di dalam simpul terpisah.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk mendapatkan alamat awal struct induk dari pointer tautan p di anggota m: container_of(p, Tipe, m) = (char*)p - offsetof(Tipe, m).</p>
<h4>Contoh &amp; latihan</h4>
<p>Misalkan struct Process berukuran 128 byte memiliki anggota list_head run_queue pada offset byte ke-64. Pada Non-Intrusive list, mendaftarkan 10.000 proses ke antrean memerlukan 10.000 alokasi Node pembungkus terpisah (10.000 × 24 byte = 240 KB ekstra + biaya malloc). Pada Intrusive list, 0 alokasi tambahan terjadi: jika pointer run_queue berada di alamat 0x4040, alamat struct Process induknya langsung didapat di 0x4040 - 64 = 0x4000 dalam O(1). Latihan: Sebutkan satu kelemahan utama Intrusive Linked List dalam hal enkapsulasi atau batas jumlah daftar yang dapat diikuti satu objek jika hanya memiliki satu bidang list_head.</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada perbandingan Intrusive vs. Non-Intrusive di tingkat struktur data; makro spesifik C preprocessor Kernel Linux tidak ditulis lengkap.</p>
<h4>Keterkaitan</h4>
<p>Menutup Bab 7 varian lanjutan dan melengkapi studi kasus penjadwal OS Bab 6.E. Sumber: Thomas H. Cormen dkk., Introduction to Algorithms, 4th Ed. (2022) §10.2–§10.3; Steven S. Skiena, The Algorithm Design Manual, 3rd Ed. (2020) §3.1.</p>
<h4>Kesalahan umum</h4>
<p>Mengira container_of memakan waktu pencarian linear padahal offsetof dihitung pada saat kompilasi (konstan 0 ns di runtime).</p>
</details>
</details>

<details>
<summary><h2>Bab 8: Struktur Data Stack (Tumpukan LIFO)</h2></summary>
<p><strong>Catatan:</strong> Menguasai prinsip Last-In, First-Out beserta aplikasinya pada evaluasi ekspresi, parsing sintaks, rekursi, dan kueri minimum O(1).</p>
<details>
<summary><h3>A. Prinsip LIFO (Last-In, First-Out) &amp; Antarmuka Push, Pop, Peek</h3></summary>
<p><strong>Catatan:</strong> Memahami kontrak dasar tumpukan di mana seluruh akses dan modifikasi hanya terjadi pada satu ujung teratas (Top).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mendefinisikan operasi dasar Stack ADT beserta kondisi kesalahan Stack Overflow dan Stack Underflow.</p>
<h4>Poin bahasan</h4>
<ul><li>Tiga operasi inti O(1): push(x) (menambah ke puncak), pop() (menghapus &amp; mengembalikan puncak), dan peek()/top() (melihat puncak)</li><li>Operasi pendukung: isEmpty() dan size() dalam O(1)</li><li>Kondisi batas: Stack Underflow (pop/peek saat kosong) dan Stack Overflow (push melampaui kapasitas statik)</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Stack ialah struktur data linear bertipe akses LIFO (Last-In, First-Out) di mana elemen yang terakhir dimasukkan ialah elemen pertama yang dikeluarkan.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Invarian indeks puncak pada array statik berindeks 0: inisialisasi top = -1 (kosong); push(x) menaikkan top lalu mengisi A[++top] = x; pop() mengembalikan A[top--].</p>
<h4>Contoh &amp; latihan</h4>
<p>Sebuah Stack awalnya kosong (top = -1). Urutan operasi: push(10) → [10] (top=0), push(25) → [10, 25] (top=1), peek() → 25, push(40) → [10, 25, 40] (top=2), pop() → 40 (sisa [10, 25]), pop() → 25 (sisa [10]). Puncak selalu mencerminkan elemen termuda yang belum diproses. Latihan: Jika urutan elemen [1, 2, 3, 4] dimasukkan satu per satu ke Stack dan boleh di-pop kapan saja di sela-selanya, mungkinkah menghasilkan urutan keluar [4, 1, 3, 2]? Jelaskan alasannya.</p>
<h4>Batas Cakupan</h4>
<p>Membahas spesifikasi dasar Stack ADT; implementasi dan aplikasinya dibahas di Bab 8.B–8.E.</p>
<h4>Keterkaitan</h4>
<p>Menjadi landasan langsung bagi Bab 8.B–8.E serta implementasi Queue dua stack di Bab 9.D. Sumber: Thomas H. Cormen dkk., Introduction to Algorithms, 4th Ed. (2022) §10.1; Michael T. Goodrich dkk., Data Structures and Algorithms in Java, 6th Ed. (2014) §6.1.</p>
<h4>Kesalahan umum</h4>
<p>Mengakses elemen di tengah Stack secara langsung lewat indeks sambil tetap menyebutnya operasi Stack murni.</p>
</details>
<details>
<summary><h3>B. Implementasi Stack Berbasis Array Dinamis vs. Singly Linked List</h3></summary>
<p><strong>Catatan:</strong> Memilih struktur fisik terbaik di balik Stack berdasarkan jaminan waktu terburuk, lokalitas cache, dan jejak memori.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membandingkan implementasi Stack menggunakan Dynamic Array (Vector) vs. Singly Linked List (Push/Pop di Head).</p>
<h4>Poin bahasan</h4>
<ul><li>Array Dinamis: push/pop di ujung belakang → O(1) teramortisasi, sangat ramah cache, dan tanpa overhead pointer</li><li>Singly Linked List: push/pop selalu di posisi Head (bukan Tail!) agar murni O(1) terburuk tanpa realokasi</li><li>Kapan memilih Linked List: sistem waktu nyata (real-time) yang melarang lonjakan jeda realokasi O(n)</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Stack Berbasis Singly Linked List ialah implementasi Stack yang memetakan puncak tumpukan ke pointer Head sehingga push dan pop selalu memodifikasi simpul pertama dalam O(1) terburuk.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pada implementasi Array Dinamis, pop() wajib menjaga agar tipe objek referensi tidak menimbulkan memory leak (mengatur slot lama menjadi null pada Java/Python) dan menyusutkan kapasitas hanya di ambang 1/4.</p>
<h4>Contoh &amp; latihan</h4>
<p>Untuk tumpukan berisi 1.000.000 int32 (4 byte): Stack berbasis std::vector memakan 4 MB (atau maksimal 8 MB saat tepat sesudah penggandaan) dengan latensi push rata-rata ~2 ns berkat cache CPU, meski sekali realokasi ke-524.289 menyalin ~2 MB (~0,2 ms). Stack berbasis Singly Linked List memakan 16 MB (4× lebih boros) dan butuh ~20–40 ns per push karena pemanggilan malloc, tetapi nol lonjakan realokasi. Latihan: Mengapa implementasi Stack berbasis Singly Linked List tidak boleh meletakkan puncak Stack pada posisi Tail (ujung akhir)?</p>
<h4>Batas Cakupan</h4>
<p>Membahas dua implementasi konkret Stack; implementasi Stack dengan Queue berada di luar fokus utama namun dapat dibangun dengan rotasi Queue.</p>
<h4>Keterkaitan</h4>
<p>Menerapkan langsung analisis Array Dinamis Bab 3 dan Singly Linked List Bab 4. Sumber: Robert Sedgewick &amp; Kevin Wayne, Algorithms, 4th Ed. (2011) §1.3; Michael T. Goodrich dkk., Data Structures and Algorithms in Java, 6th Ed. (2014) §6.1.</p>
<h4>Kesalahan umum</h4>
<p>Menyisipkan dan menghapus elemen puncak Stack di indeks 0 Array Dinamis atau di Tail Singly Linked List yang keduanya membengkak menjadi O(n).</p>
</details>
<details>
<summary><h3>C. Evaluasi Ekspresi Aritmetika: Infix ke Postfix (Shunting Yard) &amp; Algoritma Dua Stack Dijkstra</h3></summary>
<p><strong>Catatan:</strong> Mengurai dan menghitung ekspresi matematika bertanda kurung dan prioritas operator tanpa membangun pohon sintaks eksplisit.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menerapkan algoritma Dua Stack Dijkstra untuk evaluasi ekspresi bertanda kurung lengkap serta konversi Infix ke Postfix (RPN).</p>
<h4>Poin bahasan</h4>
<ul><li>Notasi Postfix (Reverse Polish Notation): bebas tanda kurung dan aturan prioritas, dievaluasi dalam satu sapuan kiri-ke-kanan memakai 1 Stack</li><li>Algoritma Shunting Yard (Dijkstra): memakai 1 Operator Stack untuk mengurutkan prioritas (*, / lebih tinggi dari +, -) dan kurung menjadi Postfix</li><li>Algoritma Dua Stack Dijkstra: 1 Operand Stack + 1 Operator Stack mengevaluasi langsung ekspresi Infix dalam O(n)</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Notasi Postfix (RPN) ialah cara penulisan ekspresi aritmetika di mana operator ditempatkan sesudah operannya sehingga urutan evaluasi bersifat tunggal tanpa memerlukan tanda kurung.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Evaluasi Postfix: baca token dari kiri; jika angka, push ke Stack; jika operator op, pop b lalu pop a (perhatikan urutan a op b!), hitung a op b, dan push hasilnya.</p>
<h4>Contoh &amp; latihan</h4>
<p>Konversi ekspresi Infix '3 + 4 * 2 / ( 1 - 5 )' ke Postfix dengan Shunting Yard menghasilkan '3 4 2 * 1 5 - / +'. Mari evaluasi Postfix tersebut: push 3, push 4, push 2; ketemu '*' → pop 2 dan 4 → push 4*2 = 8 (Stack: [3, 8]); push 1, push 5; ketemu '-' → pop 5 dan 1 → push 1-5 = -4 (Stack: [3, 8, -4]); ketemu '/' → pop -4 dan 8 → push 8 / -4 = -2 (Stack: [3, -2]); ketemu '+' → pop -2 dan 3 → hasil akhir = 1. Latihan: Gunakan Algoritma Dua Stack Dijkstra untuk mengevaluasi ekspresi '( ( 2 + 3 ) * ( 8 - 2 ) )' dengan mencatat isi kedua stack di setiap langkah.</p>
<h4>Batas Cakupan</h4>
<p>Membahas parsing dan evaluasi ekspresi aritmetika berbasis Stack; teori tata bahasa bebas konteks dan compiler parser lengkap dibahas di mata kuliah Kompilator.</p>
<h4>Keterkaitan</h4>
<p>Mengaplikasikan Stack ADT Bab 8.A untuk pemrosesan ekspresi. Sumber: Robert Sedgewick &amp; Kevin Wayne, Algorithms, 4th Ed. (2011) §1.3; Michael T. Goodrich dkk., Data Structures and Algorithms in Java, 6th Ed. (2014) §6.1.</p>
<h4>Kesalahan umum</h4>
<p>Tertukar urutan operan saat melakukan pop pada operator non-komutatif ('-' dan '/') sehingga menghitung b - a alih-alih a - b.</p>
</details>
<details>
<summary><h3>D. Pemadanan Tanda Kurung, Tag HTML, &amp; Simulasi Call Stack Rekursi</h3></summary>
<p><strong>Catatan:</strong> Memvalidasi keterbukaan struktur bersarang dan mengubah fungsi rekursif mendalam menjadi iteratif agar kebal Stack Overflow.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menerapkan Stack untuk validasi tanda kurung bersarang serta menerjemahkan rekursi menjadi loop iteratif dengan Stack eksplisit.</p>
<h4>Poin bahasan</h4>
<ul><li>Pemadanan kurung (), [], {} dan tag &lt;tag&gt;...&lt;/tag&gt;: push pembuka, saat bertemu penutup periksa apakah puncak Stack pasangan serasi</li><li>Call Stack Sistem: menyimpan alamat kembali (return address), parameter, dan variabel lokal tiap pemanggilan fungsi (stack frame)</li><li>Mengonversi rekursi menjadi iterasi menggunakan Stack eksplisit di Heap untuk menghindari batas ukuran Call Stack OS (umumnya 1–8 MB)</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Call Stack ialah tumpukan LIFO yang dikelola oleh runtime/OS untuk melacak urutan pemanggilan fungsi aktif beserta bingkai data lokalnya masing-masing.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Validasi tanda kurung dalam O(n): string valid jika dan hanya jika tidak pernah terjadi ketidakcocokan saat pop dan Stack tepat kosong di akhir string.</p>
<h4>Contoh &amp; latihan</h4>
<p>Memeriksa string '{ [ ( ) ] }': baca '{' → push('{'); '[' → push('['); '(' → push('('); ')' cocok dengan puncak '(' → pop; ']' cocok dengan '[' → pop; '}' cocok dengan '{' → pop. Akhir string: Stack kosong → VALID. Sebaliknya, pada '([)]', saat bertemu ')', puncak Stack adalah '[' ≠ '(' sehingga langsung ditolak INVALID pada indeks ke-2. Latihan: Jika setiap stack frame fungsi rekursif memakan 64 byte dan batas Call Stack OS adalah 1 MB (1.048.576 byte), berapa kedalaman rekursi maksimal sebelum terjadi Stack Overflow?</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada validasi sintaks bersarang dan mekanika Call Stack; traversal pohon/graf dengan Stack dibahas di Buku 04 dan Buku 11.</p>
<h4>Keterkaitan</h4>
<p>Menjelaskan secara konkret mengapa pembalikan rekursif pada Bab 4.D berisiko Stack Overflow. Sumber: Michael T. Goodrich dkk., Data Structures and Algorithms in Java, 6th Ed. (2014) §6.1.5; Thomas H. Cormen dkk., Introduction to Algorithms, 4th Ed. (2022) §10.1.</p>
<h4>Kesalahan umum</h4>
<p>Hanya memakai penghitung integer (+1 untuk buka, -1 untuk tutup) tanpa Stack untuk banyak jenis kurung sehingga menerima input tidak valid seperti '([)]'.</p>
</details>
<details>
<summary><h3>E. Monotonic Stack &amp; Min-Stack (O(1) untuk Operasi Minimum)</h3></summary>
<p><strong>Catatan:</strong> Menemukan elemen lebih besar/kecil berikutnya dalam O(n) dan mendukung kueri nilai minimum tumpukan dalam O(1).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membangun Min-Stack dua tumpukan dan menerapkan Monotonic Stack untuk masalah Next Greater Element dan Histogram.</p>
<h4>Poin bahasan</h4>
<ul><li>Min-Stack: pelihara Stack utama dan Stack pendukung berisi nilai minimum berjalan (atau pasangan (val, min_so_far)) → getMin() O(1)</li><li>Monotonic Increasing/Decreasing Stack: pop elemen puncak yang melanggar urutan monoton sebelum menumpuk elemen baru</li><li>Kompleksitas Monotonic Stack adalah O(n) karena tiap elemen masuk ke Stack tepat 1× dan keluar maksimal 1×</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Monotonic Stack ialah tumpukan yang menjaga elemen-elemen di dalamnya selalu terurut menaik atau menurun secara ketat dari dasar ke puncak dengan mengusir elemen pelanggar sebelum penyisipan baru.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk Next Greater Element: iterasi indeks i dari 0 ke n - 1; selama Stack tak kosong dan A[Stack.top()] &lt; A[i], keluarkan idx = Stack.pop() dan catat NGE[idx] = A[i], lalu push(i).</p>
<h4>Contoh &amp; latihan</h4>
<p>Mencari Next Greater Element pada larik [2, 1, 5, 3, 6]: i=0 → push idx 0 (val 2); i=1 (1 &lt; 2) → push idx 1; i=2 (5 &gt; 1 dan 5 &gt; 2) → pop idx 1 (NGE=5), pop idx 0 (NGE=5), push idx 2; i=3 (3 &lt; 5) → push idx 3; i=4 (6 &gt; 3 dan 6 &gt; 5) → pop idx 3 (NGE=6), pop idx 2 (NGE=6), push idx 4. Hasil akhir: [5, 5, 6, 6, -1] dalam total 5 push dan 4 pop = O(n). Latihan: Telusuri keadaan Stack utama dan Min-Stack setelah urutan operasi: push(5), push(3), push(7), push(3), pop(), pop(), getMin().</p>
<h4>Batas Cakupan</h4>
<p>Membahas pola Min-Stack dan Monotonic Stack dasar; aplikasi pada persoalan kompetisi kompleks dibahas di Buku 22–25.</p>
<h4>Keterkaitan</h4>
<p>Menjadi pendahulu konseptual bagi Monotonic Deque pada Bab 12.A. Sumber: Steven S. Skiena, The Algorithm Design Manual, 3rd Ed. (2020) §3.2; Robert Sedgewick &amp; Kevin Wayne, Algorithms, 4th Ed. (2011) §1.3.</p>
<h4>Kesalahan umum</h4>
<p>Lupa menyimpan duplikat nilai minimum pada Min-Stack (memakai syarat &lt; alih-alih ≤ saat push) sehingga pop() pertama menghapus minimum padahal kemunculan lain masih ada di Stack.</p>
</details>
</details>

<details>
<summary><h2>Bab 9: Struktur Data Queue (Antrean FIFO)</h2></summary>
<p><strong>Catatan:</strong> Mengelola antrean tugas secara adil dengan prinsip First-In, First-Out serta menghindari jebakan pergeseran O(n) dan False Overflow.</p>
<details>
<summary><h3>A. Prinsip FIFO (First-In, First-Out) &amp; Antarmuka Enqueue, Dequeue, Front</h3></summary>
<p><strong>Catatan:</strong> Memahami kontrak antrean di mana elemen masuk dari belakang (Rear) dan keluar dari depan (Front).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mendefinisikan operasi Queue ADT beserta invarians urutan kedatangan elemen.</p>
<h4>Poin bahasan</h4>
<ul><li>Tiga operasi utama O(1): enqueue(x) (tambah ke belakang/rear), dequeue() (keluarkan dari depan/front), dan front()/peek() (lihat elemen terdepan)</li><li>Perbedaan semantik dengan Stack: antrean menjaga keadilan urutan kedatangan (FIFO)</li><li>Kondisi batas: Queue Empty (Underflow) saat front == NULL atau size == 0</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Queue ialah struktur data linear bertipe akses FIFO (First-In, First-Out) di mana elemen yang pertama kali dimasukkan ialah elemen pertama yang dikeluarkan.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Invarians antrean berkapasitas tak terbatas: seluruh n elemen yang masuk melalui enqueue berurutan [e_1, e_2, ..., e_n] akan keluar dalam urutan persis sama melalui dequeue.</p>
<h4>Contoh &amp; latihan</h4>
<p>Antrean cetak dokumen menerima urutan enqueue('A.pdf'), enqueue('B.pdf'), enqueue('C.pdf'). Pemanggilan dequeue() pertama mengembalikan 'A.pdf' (tersisa ['B.pdf', 'C.pdf']), lalu enqueue('D.pdf') menghasilkan ['B.pdf', 'C.pdf', 'D.pdf'], dan dequeue() kedua mengembalikan 'B.pdf'. Latihan: Bagaimana cara membalik urutan seluruh elemen di dalam sebuah Queue hanya dengan memanfaatkan satu Stack pembantu?</p>
<h4>Batas Cakupan</h4>
<p>Membahas spesifikasi dasar Queue ADT; varian melingkar (Circular Buffer) dan dua ujung (Deque) dibahas di Bab 10 dan Bab 11.</p>
<h4>Keterkaitan</h4>
<p>Menjadi dasar desain Queue Bab 9.B–9.E dan Antrean Sistem Bab 16.C. Sumber: Thomas H. Cormen dkk., Introduction to Algorithms, 4th Ed. (2022) §10.1; Michael T. Goodrich dkk., Data Structures and Algorithms in Java, 6th Ed. (2014) §6.2.</p>
<h4>Kesalahan umum</h4>
<p>Mengimplementasikan dequeue() dengan menghapus indeks 0 array tanpa circular wrap-around sehingga biaya dequeue membengkak menjadi O(n).</p>
</details>
<details>
<summary><h3>B. Kelemahan Queue Berbasis Array Linear Naif (False Overflow) &amp; Solusi Pergeseran</h3></summary>
<p><strong>Catatan:</strong> Mengungkap mengapa antrean di atas array lurus biasa segera penuh meski puluhan slot di depan sebenarnya kosong.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mendiagnosis fenomena False Overflow pada array linear dan membandingkan biaya pergeseran terhadap pendekatan melingkar.</p>
<h4>Poin bahasan</h4>
<ul><li>Implementasi array linear naif: rear bertambah saat enqueue, front bertambah saat dequeue</li><li>False Overflow: ketika rear mencapai indeks N - 1, antrean tampak penuh meskipun slot 0 hingga front - 1 kosong akibat banyak dequeue</li><li>Solusi pergeseran ke indeks 0 saat penuh berbiaya O(n), sehingga solusi sejati adalah Circular Array (Bab 10)</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>False Overflow (Drifting Queue) ialah kegagalan semu kapasitas penuh pada Queue berbasis array linear ketika pointer rear menyentuh batas akhir larik padahal jumlah elemen aktif jauh lebih kecil dari kapasitas larik.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pada array linear berkapasitas N dengan k kali operasi bergantian enqueue dan dequeue, total elemen aktif bisa hanya 1 namun rear sudah mencapai N - 1 setelah tepat N kali enqueue.</p>
<h4>Contoh &amp; latihan</h4>
<p>Sebuah array linear berkapasitas N = 5 mengalami 5 kali enqueue dan 4 kali dequeue (tersisa hanya 1 elemen di indeks 4, sehingga front = 4 dan rear = 4, slot 0–3 kosong!). Ketika enqueue ke-6 dipanggil, rear + 1 = 5 == N sehingga sistem melaporkan 'Penuh!' padahal 80% larik kosong. Menggeser 1 elemen ke indeks 0 memakan O(1) kali ini, tetapi jika tersisa 4.000 elemen di array 5.000 slot, pergeseran memakan 4.000 langkah salin. Latihan: Jika sebuah array linear berkapasitas 1.000 mengalami 900 enqueue, 500 dequeue, lalu 100 enqueue lagi, apakah False Overflow sudah terjadi?</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada diagnosis kelemahan array linear naif; implementasi penuh Circular Buffer dibahas pada Bab 10.</p>
<h4>Keterkaitan</h4>
<p>Memotivasi secara langsung kebutuhan Circular Array pada Bab 10.A. Sumber: Michael T. Goodrich dkk., Data Structures and Algorithms in Java, 6th Ed. (2014) §6.2; Steven S. Skiena, The Algorithm Design Manual, 3rd Ed. (2020) §3.2.</p>
<h4>Kesalahan umum</h4>
<p>Meningkatkan ukuran array (resize) setiap kali rear mencapai N - 1 tanpa memeriksa apakah front &gt; 0 sehingga memori membengkak tak terkendali.</p>
</details>
<details>
<summary><h3>C. Implementasi Queue Berbasis Singly Linked List (Head + Tail) dalam O(1)</h3></summary>
<p><strong>Catatan:</strong> Mencapai enqueue dan dequeue murni O(1) kasus terburuk tanpa ukuran kapasitas tetap memakai dua pointer ujung.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mengimplementasikan Queue O(1) dengan Singly Linked List berpenunjuk Head dan Tail beserta kasus transisi kosong-ke-isi.</p>
<h4>Poin bahasan</h4>
<ul><li>Posisi tepat: dequeue() di Head (O(1) tanpa perlu prev) dan enqueue() di Tail (O(1) karena pointer Tail tersedia)</li><li>Kasus tepi enqueue saat kosong: Head dan Tail keduanya harus diarahkan ke simpul baru</li><li>Kasus tepi dequeue elemen terakhir: saat Head menjadi NULL, Tail WAJIB ikut diatur menjadi NULL agar tidak menjadi Dangling Pointer</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Linked Queue ialah implementasi Queue ADT memakai Singly Linked List dengan pointer Head untuk pengeluaran dan pointer Tail untuk pemasukan sehingga kedua operasi berjalan O(1) terburuk.</p>
<h4>Rumus &amp; prosedur</h4>
<p>enqueue(x): buat node N; jika tail == NULL, head = tail = N; else tail.next = N; tail = N. dequeue(): ambil v = head.val; head = head.next; jika head == NULL, tail = NULL.</p>
<h4>Contoh &amp; latihan</h4>
<p>Antrean berisi 1 elemen [42] dengan head = node(42) dan tail = node(42). Memanggil dequeue() mengambil 42, menggeser head = head.next = NULL, lalu membebaskan node(42). Jika kode lupa memeriksa if (head == NULL) tail = NULL, maka pointer tail tetap menunjuk alamat bekas node(42) yang sudah dibebaskan, sehingga enqueue(99) berikutnya menulis ke memori rusak (Segmentation Fault). Latihan: Apa akibatnya jika seseorang membalik posisi: enqueue di Head dan dequeue di Tail pada Singly Linked List?</p>
<h4>Batas Cakupan</h4>
<p>Membahas Linked Queue konvensional; opsi Tail-only Circular Linked List telah dibahas pada Bab 6.C.</p>
<h4>Keterkaitan</h4>
<p>Mengaplikasikan Bab 4.A dan Bab 5.D secara langsung. Sumber: Robert Sedgewick &amp; Kevin Wayne, Algorithms, 4th Ed. (2011) §1.3; Michael T. Goodrich dkk., Data Structures and Algorithms in Java, 6th Ed. (2014) §6.2.</p>
<h4>Kesalahan umum</h4>
<p>Lupa mereset tail = NULL saat elemen terakhir antrean di-dequeue sehingga memicu dangling pointer pada operasi berikutnya.</p>
</details>
<details>
<summary><h3>D. Implementasi Queue Menggunakan Dua Stack (Analisis Amortisasi O(1))</h3></summary>
<p><strong>Catatan:</strong> Membangun perilaku FIFO dari dua tumpukan LIFO dan membuktikan setiap elemen hanya dipindahkan maksimal satu kali.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Merancang Two-Stack Queue serta membuktikan kompleksitas teramortisasi O(1) dengan metode agregat atau akuntansi.</p>
<h4>Poin bahasan</h4>
<ul><li>Dua tumpukan: inStack (menerima semua enqueue via push) dan outStack (melayani dequeue via pop)</li><li>Saat outStack kosong dan dequeue/peek dipanggil: tuangkan seluruh isi inStack ke outStack (urutan otomatis terbalik menjadi FIFO!)</li><li>Analisis Akuntansi: setiap elemen membayar biaya 3 kredit saat masuk (1 push inStack, 1 pop inStack, 1 push outStack) sehingga dequeue tetap O(1) teramortisasi</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Two-Stack Queue ialah realisasi Queue ADT memakai dua Stack (inStack dan outStack) yang membalik urutan LIFO menjadi FIFO secara malas hanya ketika outStack kosong.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Jangan pernah menuangkan inStack ke outStack jika outStack masih berisi! Setiap elemen mengalami tepat 1× push ke inStack, maksimal 1× pindah ke outStack, dan 1× pop dari outStack → total ≤ 4 operasi per elemen = O(1) teramortisasi.</p>
<h4>Contoh &amp; latihan</h4>
<p>Lakukan enqueue(1), enqueue(2), enqueue(3) → inStack = [1, 2, 3], outStack = []. Panggil dequeue(): karena outStack kosong, tuangkan inStack → outStack = [3, 2, 1] (puncak 1), lalu pop → hasil 1! Sekarang enqueue(4) masuk ke inStack = [4] (JANGAN tuang dulu!). Panggil dequeue() kedua → outStack masih punya 2 di puncak → langsung pop hasil 2 dalam 1 langkah O(1)! Latihan: Mengapa menuangkan inStack ke outStack secara paksa pada SETIAP operasi enqueue atau ketika outStack belum kosong akan merusak urutan FIFO sekaligus membengkakkan kompleksitas menjadi O(n^2)?</p>
<h4>Batas Cakupan</h4>
<p>Membahas Two-Stack Queue standar; versi Persistent Functional Queue dibahas di Bab 17.C.</p>
<h4>Keterkaitan</h4>
<p>Menerapkan prinsip Stack Bab 8.A dan Analisis Amortisasi Bab 3.C. Sumber: Robert Sedgewick &amp; Kevin Wayne, Algorithms, 4th Ed. (2011) §1.3; Thomas H. Cormen dkk., Introduction to Algorithms, 4th Ed. (2022) §16.1.</p>
<h4>Kesalahan umum</h4>
<p>Menuangkan kembali seluruh isi outStack ke inStack setelah setiap kali dequeue sehingga seluruh elemen dipindah berulang kali di O(n) per operasi.</p>
</details>
<details>
<summary><h3>E. Aplikasi Queue: Penjadwalan Tugas, Breadth-First Traversal Dasar, &amp; Spooling</h3></summary>
<p><strong>Catatan:</strong> Mengenal peran antrean FIFO dalam memproses pekerjaan berurutan, penyangga I/O printer, dan penelusuran lapis demi lapis.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mengidentifikasi kapan suatu masalah membutuhkan urutan pemrosesan FIFO dibandingkan LIFO atau Priority Queue.</p>
<h4>Poin bahasan</h4>
<ul><li>Spooling I/O &amp; Antrean Cetak: pekerjaan masuk dari banyak pengirim lalu dicetak berurutan oleh satu perangkat lambat</li><li>Event Loop &amp; Task Queue pada runtime asinkron (JavaScript/GUI) untuk memproses klik dan callback sesuai urutan tiba</li><li>Level-Order / Breadth-First Traversal dasar (proses semua simpul berjarak d sebelum jarak d + 1)</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Spooling (Simultaneous Peripheral Operations On-Line) ialah teknik menyangga data keluaran ke dalam antrean FIFO sementara agar perangkat lambat dapat memprosesnya secara berurutan tanpa memblokir pengirim.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pada pemrosesan berlapis (level-order), simpan ukuran lapisan saat ini L = queue.size() di awal iterasi luar agar hanya tepat L elemen pada jarak yang sama yang diproses per putaran.</p>
<h4>Contoh &amp; latihan</h4>
<p>Sebuah server web menerima 3 tugas berurutan pada t = 0: Tugas A (butuh 20 ms), Tugas B (10 ms), Tugas C (30 ms). Dalam Queue FIFO, A selesai di t = 20 ms, B di t = 30 ms, dan C di t = 60 ms. Rata-rata waktu selesai = (20 + 30 + 60) / 3 = 36,7 ms dengan jaminan nol starvation (tidak ada tugas lama yang tersalip selamanya oleh tugas baru). Latihan: Kapan antrean FIFO murni tidak lagi memadai dan harus digantikan oleh Priority Queue (dibahas di Buku 03)?</p>
<h4>Batas Cakupan</h4>
<p>Menutup Bab 9 Queue dasar; implementasi Circular Buffer berkinerja tinggi dibahas di Bab 10 dan algoritma BFS graf penuh di Buku 11.</p>
<h4>Keterkaitan</h4>
<p>Menjadi pengantar praktis bagi Circular Buffer Bab 10 dan Bounded Blocking Queue Bab 16.C. Sumber: Michael T. Goodrich dkk., Data Structures and Algorithms in Java, 6th Ed. (2014) §6.2; Steven S. Skiena, The Algorithm Design Manual, 3rd Ed. (2020) §3.2.</p>
<h4>Kesalahan umum</h4>
<p>Memakai Stack untuk menangani antrean layanan pelanggan atau pencetakan dokumen sehingga pengirim paling awal justru tertahan di dasar tumpukan (starvation).</p>
</details>
</details>

<details>
<summary><h2>Bab 10: Circular Buffer (Ring Buffer): Antrean Berkapasitas Tetap Kinerja Tinggi</h2></summary>
<p><strong>Catatan:</strong> Mengubah array statik menjadi penyangga melingkar berkecepatan tinggi tanpa pergeseran memori maupun alokasi heap berulang.</p>
<details>
<summary><h3>A. Mekanisme Wrap-Around Menggunakan Operasi Modulo pada Indeks Array</h3></summary>
<p><strong>Catatan:</strong> Mengatasi pemborosan ruang di awal array pada antrean linear dengan memutar indeks kembali ke nol.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menghitung indeks fisik elemen berikutnya dan sebelumnya di dalam array berkapasitas N menggunakan aritmetika modulo.</p>
<h4>Poin bahasan</h4>
<ul><li>Indeks tulis (tail) dan indeks baca (head) bergerak maju lalu melingkar kembali ke indeks 0 setelah N - 1</li><li>Rumus maju satu langkah: next_idx = (idx + 1) % N; rumus mundur: prev_idx = (idx - 1 + N) % N</li><li>Semua operasi enqueue dan dequeue berjalan konstan O(1) tanpa menggeser elemen lain</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Circular Buffer (Ring Buffer) adalah struktur data berkapasitas tetap N di atas array kontigu yang memperlakukan ujung akhir array tersambung langsung ke indeks awal 0 secara logis.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Inisialisasi head = 0, tail = 0, kapasitas N. Saat enqueue(x): buf[tail] = x; tail = (tail + 1) % N. Saat dequeue(): x = buf[head]; head = (head + 1) % N.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada buffer kapasitas N = 5 dengan head = 3 dan tail = 4 (isi di indeks 3), enqueue(99) menaruh 99 di buf[4] dan menggeser tail = (4 + 1) % 5 = 0. Enqueue(77) berikutnya menaruh 77 di buf[0] dan tail = 1. Latihan: Jika N = 8, head = 6, dan terdapat 5 elemen di buffer, berada di indeks berapakah nilai tail saat ini?</p>
<h4>Batas Cakupan</h4>
<p>Membahas indeks melingkar satu produsen dan satu konsumen berurutan; sinkronisasi multi-utas dibahas pada subbab 10.E.</p>
<h4>Keterkaitan</h4>
<p>Menuntaskan masalah false overflow dari Bab 9.A dan menjadi dasar Deque sirkular pada Bab 11.B. Sumber: Michael T. Goodrich dkk., Data Structures and Algorithms in Java, 6th Ed. (2014) §6.2; Thomas H. Cormen dkk., Introduction to Algorithms, 4th Ed. (2022) §10.1.</p>
<h4>Kesalahan umum</h4>
<p>Menulis (idx - 1) % N saat bergerak mundur di bahasa C/C++ atau Java yang menghasilkan nilai negatif ketika idx = 0, memicu akses indeks di luar batas.</p>
</details>
<details>
<summary><h3>B. Membedakan Kondisi Penuh dan Kosong: Variabel Count vs. Satu Slot Kosong</h3></summary>
<p><strong>Catatan:</strong> Menyelesaikan ambiguitas ketika head == tail yang bisa berarti buffer kosong total atau penuh total.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu memilih dan mengimplementasikan strategi pembeda status penuh dan kosong pada ring buffer secara akurat.</p>
<h4>Poin bahasan</h4>
<ul><li>Strategi 1 (variabel count): menyimpan jumlah elemen aktif sehingga kosong jika count == 0 dan penuh jika count == N</li><li>Strategi 2 (korbankan satu slot): alokasi N + 1 sel; kosong jika head == tail dan penuh jika (tail + 1) % (N + 1) == head</li><li>Strategi 3 (flag boolean full): menyertai head dan tail tanpa mengorbankan satu sel memori</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Ambiguitas batas ring buffer muncul karena baik keadaan 0 elemen maupun N elemen sama-sama memenuhi persamaan head == tail.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Dengan satu slot kosong: kapasitas efektif N membutuhkan array ukuran M = N + 1. is_empty() := (head == tail); is_full() := ((tail + 1) % M == head); size() := (tail - head + M) % M.</p>
<h4>Contoh &amp; latihan</h4>
<p>Untuk kapasitas efektif N = 4 dengan teknik satu slot kosong, kita mengalokasikan M = 5 sel. Setelah 4 kali enqueue dari head = 0, tail berada di indeks 4. Cek penuh: (4 + 1) % 5 == 0 == head (benar, penuh), sedangkan isi terpakai 4 sel. Latihan: Hitung jumlah elemen aktif jika M = 10, head = 7, dan tail = 2 menggunakan rumus size() di atas!</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada disambiguasi di memori tunggal; varian atomic counter bebas kunci dijelaskan pada subbab 10.E.</p>
<h4>Keterkaitan</h4>
<p>Melanjutkan mekanisme wrap-around Bab 10.A dan diterapkan pada antrean terikat Bab 16.C. Sumber: Thomas H. Cormen dkk., Introduction to Algorithms, 4th Ed. (2022) §10.1; Michael T. Goodrich dkk., Data Structures and Algorithms in Java, 6th Ed. (2014) §6.2.</p>
<h4>Kesalahan umum</h4>
<p>Menggunakan array ukuran N dengan aturan (tail + 1) % N == head tanpa disadari hanya menyisakan N - 1 slot pakai sehingga elemen terakhir ditolak.</p>
</details>
<details>
<summary><h3>C. Optimasi Bitwise Masking untuk Kapasitas Pangkat Dua (N = 2^k)</h3></summary>
<p><strong>Catatan:</strong> Mengganti instruksi pembagian modulo yang mahal di CPU dengan operasi AND bitwise satu siklus.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menerapkan masking indeks (idx + 1) &amp; (N - 1) dan memverifikasi syarat pangkat dua pada ring buffer.</p>
<h4>Poin bahasan</h4>
<ul><li>Operasi pembagian/modulo (%) membutuhkan puluhan siklus CPU, sedangkan bitwise AND (&amp;) selesai dalam 1 siklus</li><li>Syarat mutlak: kapasitas N harus pangkat dua (N = 2^k) sehingga N - 1 berupa deretan bit 1 (mask)</li><li>Uji pangkat dua cepat: N &gt; 0 &amp;&amp; (N &amp; (N - 1)) == 0</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Bitwise Index Masking ialah teknik mengganti operasi x % N dengan x &amp; (N - 1) ketika N merupakan bilangan pangkat dua positif.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Tetapkan mask = N - 1. Setiap pembaruan indeks: tail = (tail + 1) &amp; mask; head = (head + 1) &amp; mask; jarak elemen = (tail - head) &amp; mask.</p>
<h4>Contoh &amp; latihan</h4>
<p>Jika N = 16 (biner 10000), maka mask = 15 (biner 01111). Ketika tail = 15 (01111), langkah berikutnya adalah (15 + 1) &amp; 15 = 16 &amp; 15 = 10000 &amp; 01111 = 00000 (indeks 0). Untuk jarak jika head = 12 dan tail = 3: (3 - 12) &amp; 15 = (-9) &amp; 15 = 7 elemen. Latihan: Berapakah hasil (-3) &amp; 31 dalam aritmetika komplemen dua 32-bit untuk ring buffer berukuran N = 32?</p>
<h4>Batas Cakupan</h4>
<p>Membahas optimasi indeks tingkat rendah; tidak membahas instruksi SIMD atau vektorisasi perangkat keras.</p>
<h4>Keterkaitan</h4>
<p>Mempercepat implementasi Bab 10.A–B dan menjadi standar pada SPSC lock-free ring buffer Bab 10.E. Sumber: Steven S. Skiena, The Algorithm Design Manual, 3rd Ed. (2020) §3.1.1; Robert Sedgewick &amp; Kevin Wayne, Algorithms, 4th Ed. (2011) §1.3.</p>
<h4>Kesalahan umum</h4>
<p>Menerapkan &amp; (N - 1) pada kapasitas bukan pangkat dua seperti N = 10 (mask 9 = 1001), yang melompati indeks-indeks tertentu dan merusak data.</p>
</details>
<details>
<summary><h3>D. Overwriting Ring Buffer untuk Pencatatan Log dan Telemetri Berkelanjutan</h3></summary>
<p><strong>Catatan:</strong> Merancang buffer melingkar yang otomatis menimpa data terlama ketika penuh agar sistem pemantauan tidak pernah macet.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu mengimplementasikan kebijakan penimpaan (overwrite-oldest) saat menulis ke ring buffer penuh.</p>
<h4>Poin bahasan</h4>
<ul><li>Cocok untuk log server, kotak hitam telemetri, atau riwayat N kejadian terakhir di mana data terbaru paling berharga</li><li>Saat buffer penuh dan data baru masuk, tulis ke tail lalu majukan head dan tail bersamaan satu langkah</li><li>Total alokasi memori konstan O(N) seumur hidup proses tanpa risiko Out-Of-Memory</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Overwriting Ring Buffer adalah varian penyangga melingkar dengan kebijakan drop-oldest: penulisan baru selalu berhasil dengan menggeser batas baca head melewati elemen paling usang.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pada buffer dengan count: jika count == N, lakukan head = (head + 1) % N dan pertahankan count = N; jika count &lt; N, naikkan count += 1. Lalu buf[tail] = x; tail = (tail + 1) % N.</p>
<h4>Contoh &amp; latihan</h4>
<p>Buffer log berkapasitas N = 3 menampung [L1, L2, L3] dengan head = 0, tail = 0, count = 3. Saat L4 masuk: karena penuh, head maju ke 1, buf[0] ditimpa L4, tail menjadi 1. Isi log berurutan dari head adalah [L2, L3, L4]. Latihan: Jika 1.000 pesan log dikirim ke overwriting ring buffer kapasitas N = 64, indeks mana saja yang berisi 3 pesan paling akhir?</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada kebijakan penulisan satu utas; pembacaan paralel tanpa kunci dibahas di subbab 10.E.</p>
<h4>Keterkaitan</h4>
<p>Memanfaatkan struktur Bab 10.A–B dan berkaitan dengan pembatas laju jendela geser pada Bab 16.D. Sumber: Michael T. Goodrich dkk., Data Structures and Algorithms in Java, 6th Ed. (2014) §6.2; Steven S. Skiena, The Algorithm Design Manual, 3rd Ed. (2020) §3.2.</p>
<h4>Kesalahan umum</h4>
<p>Lupa memajukan pointer head saat menimpa slot di tail, sehingga pembaca berikutnya membaca urutan kronologis yang terbalik atau loncat.</p>
</details>
<details>
<summary><h3>E. Lock-Free SPSC (Single-Producer Single-Consumer) Ring Buffer Dasar</h3></summary>
<p><strong>Catatan:</strong> Memahami bagaimana satu produsen dan satu konsumen bertukar data secara aman di memori bersama tanpa mutex.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menjelaskan pemisahan kepemilikan indeks tulis-baca serta peran memory barrier acquire-release pada SPSC ring buffer.</p>
<h4>Poin bahasan</h4>
<ul><li>Produsen hanya menulis ke tail dan membaca head; konsumen hanya menulis ke head dan membaca tail</li><li>Tidak ada dua utas yang menulis ke variabel indeks yang sama sehingga bebas race condition penulisan ganda</li><li>Gunakan urutan memori release saat mempublikasikan indeks baru dan acquire saat membacanya agar isi slot terlihat utuh</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>SPSC Lock-Free Ring Buffer adalah antrean berkapasitas tetap untuk tepat satu utas penulis dan satu utas pembaca yang berkoordinasi lewat variabel atomik head dan tail tanpa penguncian OS.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Produsen: h = head.load(acquire); if ((tail + 1) &amp; mask == h) return FULL; buf[tail] = item; tail.store((tail + 1) &amp; mask, release). Konsumen simetris membaca tail(acquire) lalu memperbarui head(release).</p>
<h4>Contoh &amp; latihan</h4>
<p>Misal N = 8, head = 2, tail = 5. Produsen menulis data ke buf[5], lalu mempublikasikan tail = 6 dengan store(release). Sebelum store itu terlihat oleh konsumen, konsumen masih melihat tail = 5 (3 item siap baca: indeks 2, 3, 4) dan tidak pernah membaca buf[5] yang setengah tertulis. Latihan: Mengapa variabel head dan tail sebaiknya dipisahkan padding 64 byte (ukuran cache line) pada arsitektur multi-core?</p>
<h4>Batas Cakupan</h4>
<p>Terbatas pada model tepat 1 produsen dan 1 konsumen; model MPMC dengan CAS ABA tidak dibahas di sini.</p>
<h4>Keterkaitan</h4>
<p>Menggabungkan masking Bab 10.C dengan kesadaran cache line Bab 15.B serta dibandingkan dengan antrean terblokir Bab 16.C. Sumber: Thomas H. Cormen dkk., Introduction to Algorithms, 4th Ed. (2022) §10.1; Steven S. Skiena, The Algorithm Design Manual, 3rd Ed. (2020) §3.1.1.</p>
<h4>Kesalahan umum</h4>
<p>Meletakkan head dan tail bersebelahan dalam struct yang sama sehingga memicu false sharing antar-inti CPU, atau memakai relaxed ordering yang menyebabkan konsumen membaca data mentah.</p>
</details>
<details>
<summary><h3>F. Aplikasi Nyata: Penyangga Audio, Paket NIC, dan Input Keyboard</h3></summary>
<p><strong>Catatan:</strong> Menghubungkan teori ring buffer ke skenario sistem nyata dengan laju kedatangan data yang tidak seragam.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menentukan ukuran ring buffer minimum berdasarkan laju produsen, jeda konsumen, dan toleransi latensi.</p>
<h4>Poin bahasan</h4>
<ul><li>Audio DSP: kartu suara membaca sampel konstan 48 kHz sementara mixer menulis per frame; buffer menyerap jitter CPU</li><li>NIC (Kartu Jaringan): DMA langsung menulis deskriptor paket ke RX ring buffer di RAM tanpa menyela CPU setiap byte</li><li>Keyboard/UART: interrupt handler menaruh kode tombol ke ring buffer kecil agar loop utama memprosesnya belakangan</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Jitter Absorption Buffer ialah pemakaian ring buffer sebagai peredam selisih waktu sementara antara produsen yang bekerja secara bursty dan konsumen yang bekerja periodik.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Kapasitas minimum N_min &gt;= ceil(rate_prod * max_stall_time), lalu bulatkan ke pangkat dua terdekat &gt;= N_min untuk efisiensi masking.</p>
<h4>Contoh &amp; latihan</h4>
<p>Audio stereo 48.000 Hz (2 kanal × 4 byte = 8 byte/sampel) membutuhkan laju 384.000 byte/detik. Jika penjadwalan OS bisa terhenti hingga 15 ms (0,015 s), kebutuhan minimum adalah 48.000 × 0,015 = 720 sampel. Dibulatkan ke pangkat dua terdekat menjadi N = 1.024 sampel (8.192 byte). Latihan: Jika sensor UART mengirim 11.520 byte/detik dan aplikasi utama hanya membaca setiap 20 ms, berapakah kapasitas pangkat dua minimum ring buffer yang aman?</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada perancangan kapasitas buffer di perangkat lunak; detail protokol driver PCIe atau ALSA di luar cakupan.</p>
<h4>Keterkaitan</h4>
<p>Merangkum seluruh Bab 10 dan bersambung dengan Double/Triple Buffering pada Bab 16.B. Sumber: Michael T. Goodrich dkk., Data Structures and Algorithms in Java, 6th Ed. (2014) §6.2; Robert Sedgewick &amp; Kevin Wayne, Algorithms, 4th Ed. (2011) §1.3.</p>
<h4>Kesalahan umum</h4>
<p>Membuat ukuran buffer audio terlalu besar (misal 65.536 sampel = 1,36 detik) yang memang mencegah suara putus, tetapi memicu latensi interaktif yang terasa lamban.</p>
</details>
</details>

<details>
<summary><h2>Bab 11: Deque (Double-Ended Queue): Arsitektur, Implementasi, &amp; Varian</h2></summary>
<p><strong>Catatan:</strong> Menggabungkan kemampuan penyisipan dan penghapusan O(1) di kedua ujung urutan data dalam satu struktur terpadu.</p>
<details>
<summary><h3>A. Tipe Data Abstrak (ADT) Deque: Operasi Dua Ujung dan Kompleksitas</h3></summary>
<p><strong>Catatan:</strong> Mendefinisikan kontrak lengkap Deque sebagai generalisasi dari Stack sekaligus Queue.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menuliskan seluruh antarmuka operasi Deque beserta prasyarat keadaan kosong dan kompleksitas waktunya.</p>
<h4>Poin bahasan</h4>
<ul><li>Empat operasi mutasi utama O(1): push_front(x), push_back(x), pop_front(), dan pop_back()</li><li>Operasi inspeksi O(1): peek_front(), peek_back(), is_empty(), dan size()</li><li>Deque dapat meniru Stack (push_back + pop_back) maupun Queue (push_back + pop_front) tanpa biaya tambahan</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Deque (Double-Ended Queue) ialah tipe data abstrak linear yang mengizinkan penambahan dan penghapusan elemen di kedua ujungnya (front dan back) dalam waktu konstan O(1).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Invarian ADT: setelah push_front(x), peek_front() == x dan size bertambah 1; setelah push_back(y), peek_back() == y dan size bertambah 1. Memanggil pop_* atau peek_* saat size == 0 harus mengembalikan error/underflow.</p>
<h4>Contoh &amp; latihan</h4>
<p>Dimulai dari deque kosong []: push_back(10) -&gt; [10]; push_front(20) -&gt; [20, 10]; push_back(30) -&gt; [20, 10, 30]; pop_front() menghasilkan 20 dan sisa [10, 30]; pop_back() menghasilkan 30 dan sisa [10]. Latihan: Urutan operasi: push_front(1), push_back(2), push_front(3), pop_back(), push_back(4). Apa isi akhir deque dari depan ke belakang?</p>
<h4>Batas Cakupan</h4>
<p>Membahas kontrak logis ADT Deque; detail representasi memori internal dibahas di subbab 11.B–D.</p>
<h4>Keterkaitan</h4>
<p>Menggeneralisasi Stack (Bab 8) dan Queue (Bab 9) serta menjadi fondasi Monotonic Deque Bab 12. Sumber: Michael T. Goodrich dkk., Data Structures and Algorithms in Java, 6th Ed. (2014) §6.3; Thomas H. Cormen dkk., Introduction to Algorithms, 4th Ed. (2022) §10.1.</p>
<h4>Kesalahan umum</h4>
<p>Mengasumsikan Deque mendukung akses indeks acak deque[i] dalam O(1) pada semua implementasi; pada implementasi Doubly Linked List akses indeks ke-i tetap O(n).</p>
</details>
<details>
<summary><h3>B. Implementasi Circular Array Deque dengan Indeks Wrap-Around Maju-Mundur</h3></summary>
<p><strong>Catatan:</strong> Mewujudkan Deque di atas satu array kontigu berkapasitas dinamis dengan pergerakan dua arah.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu mengimplementasikan push_front dan pop_front secara mundur-maju di atas circular array.</p>
<h4>Poin bahasan</h4>
<ul><li>push_front(x) memundurkan head terlebih dulu: head = (head - 1 + N) % N, lalu isi buf[head] = x</li><li>push_back(x) mengisi buf[tail] = x terlebih dulu, lalu memajukan tail = (tail + 1) % N</li><li>Saat penuh dan perlu resize ke 2N, salin elemen berurutan dari head ke indeks 0..size-1 lalu reset head = 0, tail = size</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Circular Array Deque ialah implementasi Deque menggunakan array melingkar di mana ujung depan bergerak berlawanan arah dengan ujung belakang.</p>
<h4>Rumus &amp; prosedur</h4>
<p>push_front(x): if size == N: resize(2*N); head = (head - 1 + N) % N; buf[head] = x; size += 1. pop_back(): tail = (tail - 1 + N) % N; val = buf[tail]; size -= 1; return val.</p>
<h4>Contoh &amp; latihan</h4>
<p>Misal N = 4, head = 0, tail = 2, isi [10, 20, _, _]. push_front(5) memundurkan head = (0 - 1 + 4) % 4 = 3 dan menaruh 5 di buf[3]. Jika dipanggil push_back(30) lalu push_back(40) (penuh, size=4), push_front(1) memicu resize ke N = 8 dengan urutan baru [5, 10, 20, 30, 40, _, _, _], head = 0, tail = 5. Latihan: Mengapa saat resize dari N ke 2N elemen tidak boleh disalin mentah indeks-per-indeks tanpa membuka putaran (unwrapping) dari head?</p>
<h4>Batas Cakupan</h4>
<p>Membahas array melingkar dinamis dengan amortisasi O(1); varian tanpa pembagian modulo memakai masking 2^k seperti Bab 10.C.</p>
<h4>Keterkaitan</h4>
<p>Memadukan Dynamic Array Bab 3 dan Ring Buffer Bab 10, serta setara dengan ArrayDeque di Java. Sumber: Michael T. Goodrich dkk., Data Structures and Algorithms in Java, 6th Ed. (2014) §6.3; Robert Sedgewick &amp; Kevin Wayne, Algorithms, 4th Ed. (2011) §1.3.</p>
<h4>Kesalahan umum</h4>
<p>Menulis buf[head] = x sebelum memundurkan head saat push_front, sehingga menimpa elemen depan yang sedang aktif.</p>
</details>
<details>
<summary><h3>C. Implementasi Doubly Linked List Deque dan Perbandingan Overhead</h3></summary>
<p><strong>Catatan:</strong> Menganalisis implementasi Deque berbasis simpul dua arah dengan jaminan waktu terburuk O(1).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu membandingkan biaya memori dan kestabilan referensi antara Deque berbasis Circular Array dan Doubly Linked List.</p>
<h4>Poin bahasan</h4>
<ul><li>Doubly Linked List dengan node sentinel head dan tail memberi waktu terburuk O(1) murni tanpa lonjakan resize</li><li>Setiap elemen butuh overhead 2 pointer (16 byte di sistem 64-bit) plus metadata alokator heap</li><li>Keunggulan unik: iterator atau pointer ke elemen internal tetap valid selama elemen tersebut tidak dihapus</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Linked Deque ialah implementasi Deque menggunakan Doubly Linked List sehingga push_front/back dan pop_front/back cukup menukar pointer ujung dalam O(1) worst-case.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Memori total untuk n elemen bertipe T berukuran S byte: Array Deque ~ (S * N) byte dengan N &lt;= 2n (puncak ~ 2Sn); Linked Deque = n * (S + 2 * P + H) byte dengan P = 8 byte (pointer) dan H ~ 16 byte (header malloc).</p>
<h4>Contoh &amp; latihan</h4>
<p>Untuk n = 100.000 integer 4 byte (S = 4): Circular Array Deque berkapasitas 131.072 memakai 131.072 × 4 = 524 KB (0,5 MB). Linked Deque memakai 100.000 × (4 + 4 padding + 16 pointer + 16 malloc) = 4.000.000 byte (4,0 MB, hampir 8× lebih boros) dan melakukan 100.000 kali alokasi heap. Latihan: Pada kondisi kapan Linked Deque tetap lebih unggul daripada Circular Array Deque meski lebih boros memori?</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada perbandingan struktur simpul vs array; analisis cache line mendalam dibahas di Bab 15.B–C.</p>
<h4>Keterkaitan</h4>
<p>Menerapkan Doubly Linked List Bab 5 secara langsung untuk ADT Deque Bab 11.A. Sumber: Michael T. Goodrich dkk., Data Structures and Algorithms in Java, 6th Ed. (2014) §3.4 &amp; §6.3; Steven S. Skiena, The Algorithm Design Manual, 3rd Ed. (2020) §3.1.3.</p>
<h4>Kesalahan umum</h4>
<p>Memilih Linked Deque secara default untuk data primitif kecil sehingga program terjebak cache miss dan fragmentasi heap.</p>
</details>
<details>
<summary><h3>D. Chunked Array Deque (Blok-Array seperti std::deque C++ dan collections.deque Python)</h3></summary>
<p><strong>Catatan:</strong> Mengenal desain hibrida blok-blok array kecil yang diindeks oleh larik pointer pusat (map array).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menjelaskan cara kerja Chunked Array Deque dan bagaimana ia mendukung akses acak O(1) serta kestabilan pointer.</p>
<h4>Poin bahasan</h4>
<ul><li>Data disimpan dalam blok-blok kontigu berukuran tetap B (misal 512 byte di libstdc++ atau 64 elemen di Python)</li><li>Sebuah array pointer pusat (map) mencatat alamat tiap blok; tumbuh di ujung hanya menambah blok baru tanpa menyalin data lama</li><li>Akses indeks ke-i cukup menghitung nomor blok dan offset: block = (start + i) / B, offset = (start + i) % B dalam O(1)</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Chunked Array Deque ialah struktur dua tingkat yang memadukan keunggulan lokalitas cache blok array dengan pertumbuhan ujung tanpa realokasi massal.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Jika indeks logis awal berada pada offset_0 di blok map[k_0]: indeks absolut abs = offset_0 + i; nomor_blok = k_0 + (abs // B); offset_dalam_blok = abs % B.</p>
<h4>Contoh &amp; latihan</h4>
<p>Misal ukuran blok B = 4, offset_0 = 2 pada blok k_0 = 1 (berisi 2 elemen di indeks 2 dan 3 blok 1). Untuk mengakses elemen ke-5 (i = 5): abs = 2 + 5 = 7. nomor_blok = 1 + (7 // 4) = 2; offset = 7 % 4 = 3. Jadi elemen ada di blok 2 indeks 3, hanya 2 dereferensi memori O(1). Latihan: Jika B = 64 elemen dan sebuah deque menampung 1.000 elemen yang dimulai tepat di indeks 0 blok pertama, berapa banyak blok yang dialokasikan dan di offset berapakah elemen ke-999?</p>
<h4>Batas Cakupan</h4>
<p>Membahas arsitektur tingkat blok konseptual; perbedaan implementasi spesifik antar kompiler C++ (libstdc++ vs libc++) tidak dirinci.</p>
<h4>Keterkaitan</h4>
<p>Menghubungkan blok kontigu Bab 2 dengan kesadaran cache Bab 15 dan menjadi dasar implementasi std::deque serta collections.deque. Sumber: Steven S. Skiena, The Algorithm Design Manual, 3rd Ed. (2020) §3.1.3; Michael T. Goodrich dkk., Data Structures and Algorithms in Java, 6th Ed. (2014) §6.3.</p>
<h4>Kesalahan umum</h4>
<p>Menyamakan std::deque dengan std::vector lalu mengambil alamat &amp;dq[0] dengan harapan semua elemen hingga dq[n-1] berurutan kontigu di RAM.</p>
</details>
<details>
<summary><h3>E. Input-Restricted Deque, Output-Restricted Deque, dan Simulasi Stack/Queue</h3></summary>
<p><strong>Catatan:</strong> Memahami pembatasan operasional Deque dan klasifikasi permutasi yang dapat dihasilkan oleh variannya.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu membedakan Input-Restricted dan Output-Restricted Deque serta membuktikan cara Deque mensimulasikan Stack dan Queue.</p>
<h4>Poin bahasan</h4>
<ul><li>Input-Restricted Deque: penyisipan hanya di satu ujung (back), penghapusan boleh di kedua ujung (front &amp; back)</li><li>Output-Restricted Deque: penyisipan boleh di kedua ujung (front &amp; back), penghapusan hanya di satu ujung (front)</li><li>Simulasi langsung: Stack memakai (push_back, pop_back); Queue memakai (push_back, pop_front)</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Restricted Deque ialah pembatasan simetri ADT Deque untuk membatasi perilaku aliran data pada penjadwalan tugas atau pemeriksaan permutasi.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk masukan berurutan 1, 2, ..., n, Queue menghasilkan tepat 1 permutasi (identitas), Stack menghasilkan bilangan Catalan C_n = (1/(n+1)) * C(2n, n), sedangkan Input/Output-Restricted Deque menghasilkan lebih banyak permutasi tetapi masih melarang pola tertentu.</p>
<h4>Contoh &amp; latihan</h4>
<p>Dengan masukan berurutan [1, 2, 3] ke Input-Restricted Deque (sisip hanya di belakang): kita bisa memperoleh keluaran [2, 3, 1] dengan langkah push_back(1), push_back(2), pop_front()-&gt;2? Tunggu: setelah push_back(1), push_back(2) isi=[1,2]; pop_back()-&gt;2; push_back(3) isi=[1,3]; pop_back()-&gt;3; pop_front()-&gt;1! Keluaran [2, 3, 1] berhasil, padahal Queue maupun Stack tak bisa menghasilkan [3, 1, 2] untuk Stack (bisa via Deque: push 1,2,3 -&gt; pop_back 3 -&gt; pop_front 1 -&gt; pop_front 2). Latihan: Mengapa urutan [3, 1, 2] dari masukan [1, 2, 3] tidak mungkin dihasilkan oleh Stack, tetapi mudah dihasilkan oleh Input-Restricted Deque?</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada semantik pembatasan ujung dan simulasi linear; teori enumerasi permutasi Schröder tingkat lanjut di luar cakupan.</p>
<h4>Keterkaitan</h4>
<p>Menyatukan konsep Stack Bab 8, Queue Bab 9, dan Deque Bab 11.A, serta mengantar pola Work-Stealing pada Bab 12.E. Sumber: Thomas H. Cormen dkk., Introduction to Algorithms, 4th Ed. (2022) §10.1; Michael T. Goodrich dkk., Data Structures and Algorithms in Java, 6th Ed. (2014) §6.3.</p>
<h4>Kesalahan umum</h4>
<p>Menggunakan antarmuka Deque penuh secara langsung tanpa membungkusnya dengan adaptor Stack/Queue ketika aturan bisnis sebenarnya hanya mengizinkan satu arah.</p>
</details>
</details>

<details>
<summary><h2>Bab 12: Aplikasi Lanjutan Deque: Monotonic Deque &amp; Sliding Window</h2></summary>
<p><strong>Catatan:</strong> Menggunakan Deque untuk mempertahankan kandidat ekstremum terurut secara monoton dalam pemrosesan aliran data jendela geser.</p>
<details>
<summary><h3>A. Sliding Window Maximum / Minimum Menggunakan Monotonic Deque</h3></summary>
<p><strong>Catatan:</strong> Menyelesaikan masalah maksimum atau minimum tiap sub-array berukuran K dalam waktu linear O(n).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu mengimplementasikan Monotonic Decreasing/Increasing Deque untuk menemukan ekstremum setiap jendela geser berukuran K.</p>
<h4>Poin bahasan</h4>
<ul><li>Simpan indeks elemen (bukan nilainya saja) di dalam Deque agar kedaluwarsa batas jendela (i - K) mudah dideteksi</li><li>Untuk Sliding Window Maximum, jaga nilai elemen di Deque terurut menurun ketat dari depan ke belakang</li><li>Elemen baru A[i] yang lebih besar atau sama dengan belakang Deque membuang kandidat lama yang tak akan pernah menang</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Monotonic Deque adalah Deque yang menjaga invarian urutan monoton (naik atau turun) terhadap nilai indeks yang dikandungnya dengan memangkas ujung belakang saat penyisipan.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pada setiap indeks i = 0..n-1: (1) jika !dq.empty() &amp;&amp; dq.front() &lt;= i - K, pop_front(); (2) selama !dq.empty() &amp;&amp; A[dq.back()] &lt;= A[i], pop_back(); (3) push_back(i); (4) jika i &gt;= K - 1, hasil jendela adalah A[dq.front()].</p>
<h4>Contoh &amp; latihan</h4>
<p>Misal A = [4, 2, 7, 5, 3] dan K = 3. i=0 (4): dq=[0]. i=1 (2): 4&gt;2, dq=[0,1]. i=2 (7): 2&lt;=7 pop, 4&lt;=7 pop, dq=[2]; hasil=A[2]=7. i=3 (5): 7&gt;5, dq=[2,3]; hasil=A[2]=7. i=4 (3): 5&gt;3, dq=[2,3,4]; cek kedaluwarsa: dq.front()=2 &gt; 4-3=1 (masih valid), hasil=A[2]=7. Keluaran lengkap: [7, 7, 7]. Latihan: Lacak isi indeks Deque langkah demi langkah untuk A = [9, 6, 4, 8, 2] dengan K = 3 untuk mencari Sliding Window Minimum!</p>
<h4>Batas Cakupan</h4>
<p>Membahas jendela tetap berukuran K pada array 1D; struktur pohon segmen atau sparse table 2D di luar cakupan buku ini.</p>
<h4>Keterkaitan</h4>
<p>Menggeneralisasi Monotonic Stack Bab 8.E dengan kemampuan membuang elemen kedaluwarsa dari depan seperti Queue Bab 9. Sumber: Thomas H. Cormen dkk., Introduction to Algorithms, 4th Ed. (2022) §10.1; Steven S. Skiena, The Algorithm Design Manual, 3rd Ed. (2020) §3.2.</p>
<h4>Kesalahan umum</h4>
<p>Menyimpan nilai A[i] alih-alih indeks i ke dalam Deque sehingga tidak tahu apakah elemen paling depan sudah keluar dari jendela K atau belum.</p>
</details>
<details>
<summary><h3>B. Pembuktian Kompleksitas Amortisasi O(n) pada Monotonic Deque</h3></summary>
<p><strong>Catatan:</strong> Membuktikan mengapa loop while di dalam loop for tetap menghasilkan total waktu linear O(n), bukan O(n * K).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu membuktikan batas atas jumlah operasi push dan pop menggunakan argumen akuntansi / agregat.</p>
<h4>Poin bahasan</h4>
<ul><li>Sekilas terdapat loop while di dalam loop for (0..n-1), tetapi setiap indeks hanya masuk Deque tepat satu kali</li><li>Setiap indeks hanya dapat keluar dari Deque maksimal satu kali (baik lewat pop_front karena kedaluwarsa maupun pop_back)</li><li>Total operasi push_back = n dan total operasi pop &lt;= n, sehingga total kerja &lt;= 2n = O(n)</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Analisis Agregat Monotonic Deque menghitung batas total seluruh operasi di sepanjang n iterasi, bukan mengalikan iterasi luar dengan skenario terburuk iterasi dalam.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Biaya total T(n) = sum_{i=0}^{n-1} (1 push_back + k_i pop_back + e_i pop_front). Karena setiap elemen masuk sekali dan keluar maksimal sekali, sum(k_i + e_i) &lt;= n, maka T(n) &lt;= 2n + O(n) = O(n) dan biaya amortisasi per elemen O(1).</p>
<h4>Contoh &amp; latihan</h4>
<p>Untuk n = 1.000.000 elemen dan K = 50.000: pendekatan naif melakukan 1.000.000 × 50.000 = 5 × 10^10 perbandingan (~50 detik). Monotonic Deque melakukan maksimal 1.000.000 push + 1.000.000 pop = 2 × 10^6 operasi (~3 milidetik), lebih cepat &gt;10.000×. Latihan: Berikan contoh array berukuran n = 6 di mana satu iterasi tunggal melakukan 5 kali pop_back, namun total pop di seluruh array tetap &lt;= 6!</p>
<h4>Batas Cakupan</h4>
<p>Membahas pembuktian agregat dan metode potensial sederhana untuk Monotonic Deque; teorema amortisasi umum dibahas di Bab 3.B.</p>
<h4>Keterkaitan</h4>
<p>Menerapkan metode analisis amortisasi Bab 3.B pada algoritma Bab 12.A. Sumber: Thomas H. Cormen dkk., Introduction to Algorithms, 4th Ed. (2022) §16.1; Robert Sedgewick &amp; Kevin Wayne, Algorithms, 4th Ed. (2011) §1.4.</p>
<h4>Kesalahan umum</h4>
<p>Mengira kompleksitas menjadi O(n * K) hanya karena melihat blok while bersarang di dalam loop for tanpa mengecek masa hidup setiap elemen.</p>
</details>
<details>
<summary><h3>C. Pola Shortest Subarray dengan Jumlah &gt;= K (Prefix Sum + Monotonic Deque)</h3></summary>
<p><strong>Catatan:</strong> Mengatasi keterbatasan teknik Two Pointers biasa ketika array mengandung bilangan negatif.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menggabungkan Prefix Sum dengan Monotonic Increasing Deque untuk mencari sub-array terpendek berjumlah minimal K.</p>
<h4>Poin bahasan</h4>
<ul><li>Jika ada angka negatif, fungsi jumlah jendela tidak lagi monoton sehingga teknik Two Pointers standar gagal</li><li>Bangun Prefix Sum P[0..n] di mana jumlah sub-array [i..j-1] adalah P[j] - P[i]</li><li>Jaga P[idx] di Deque meningkat ketat: jika P[j] - P[dq.front()] &gt;= K, perbarui jawaban lalu pop_front karena j berikutnya tak mungkin lebih pendek</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Prefix-Sum Monotonic Deque ialah kombinasi larik jumlah awal (Prefix Sum) dan Monotonic Increasing Deque untuk mengoptimalkan pencarian selisih P[j] - P[i] &gt;= K dengan jarak j - i minimum.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Hitung P[0]=0, P[t+1]=P[t]+A[t]. Untuk j = 0..n: (1) while !dq.empty() &amp;&amp; P[j] - P[dq.front()] &gt;= K: ans = min(ans, j - dq.front()); dq.pop_front(); (2) while !dq.empty() &amp;&amp; P[dq.back()] &gt;= P[j]: dq.pop_back(); (3) dq.push_back(j).</p>
<h4>Contoh &amp; latihan</h4>
<p>Misal A = [2, -1, 2] dan K = 3. Prefix Sum P = [0, 2, 1, 3]. j=0 (P=0): dq=[0]. j=1 (P=2): 2-0&lt;3, dq=[0,1]. j=2 (P=1): 1-0&lt;3; karena P[1]=2 &gt;= P[2]=1, pop_back(1), dq=[0,2]. j=3 (P=3): P[3]-P[0] = 3-0 &gt;= 3 -&gt; ans = min(inf, 3-0) = 3, pop_front(0); lanjut P[3]-P[2] = 3-1 = 2 &lt; 3. Hasil panjang terpendek = 3. Latihan: Mengapa kita aman membuang indeks i dari depan Deque (pop_front) segera setelah P[j] - P[i] &gt;= K terpenuhi?</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada panjang terpendek dengan jumlah &gt;= K pada bilangan bulat bertanda; masalah DP berjarak jendela dibahas di buku pemrograman dinamis.</p>
<h4>Keterkaitan</h4>
<p>Menggabungkan Prefix Sum Bab 2.D dengan Monotonic Deque Bab 12.A–B. Sumber: Thomas H. Cormen dkk., Introduction to Algorithms, 4th Ed. (2022) §10.1; Steven S. Skiena, The Algorithm Design Manual, 3rd Ed. (2020) §3.2.</p>
<h4>Kesalahan umum</h4>
<p>Memakai Two Pointers biasa [L, R] pada array yang berisi nilai negatif lalu menggeser L terlalu dini saat melihat jumlah turun sementara.</p>
</details>
<details>
<summary><h3>D. Pemeriksaan Palindrom dan Operasi Simetris Dua Ujung pada Deque</h3></summary>
<p><strong>Catatan:</strong> Memanfaatkan akses dua ujung Deque untuk validasi simetri string dan manipulasi batas rentang tanpa indeks manual.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menggunakan Deque untuk menguji palindrom dan melakukan pencocokan dua ujung secara bersih.</p>
<h4>Poin bahasan</h4>
<ul><li>Masukkan karakter ke Deque lalu bandingkan pop_front() dan pop_back() berulang selama size() &gt; 1</li><li>Cocok untuk aliran karakter yang masuk dari kedua arah atau saat string perlu dimodifikasi di ujung sebelum dicek</li><li>Kompleksitas waktu O(n) dengan ruang O(n) jika membuat salinan Deque, atau O(1) ruang jika memakai array asli dengan dua pointer</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Symmetric Two-Ended Matching ialah pemrosesan berpasangan dari ujung terluar ke arah tengah menggunakan operasi pop_front() dan pop_back() secara bersamaan.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Selama dq.size() &gt; 1: if dq.pop_front() != dq.pop_back() return false; return true. Untuk kasus toleransi 1 kesalahan (almost palindrome), cukup percabangan satu kali pada ketidakcocokan pertama.</p>
<h4>Contoh &amp; latihan</h4>
<p>Uji kata 'KATAK': dq = ['K','A','T','A','K']. Iterasi 1: pop_front()='K' == pop_back()='K' -&gt; sisa ['A','T','A']. Iterasi 2: pop_front()='A' == pop_back()='A' -&gt; sisa ['T']. Karena size() == 1 &lt;= 1, loop berhenti dan mengembalikan true. Latihan: Bandingkan penggunaan memori antara menyalin string 10 juta karakter ke Linked Deque versus memakai teknik Two Pointers langsung pada string asli!</p>
<h4>Batas Cakupan</h4>
<p>Membahas kecocokan simetri dua ujung; algoritma Manacher atau suffix array untuk palindrom terpanjang di luar cakupan.</p>
<h4>Keterkaitan</h4>
<p>Membandingkan pendekatan Deque Bab 11.A dengan Two Pointers pada array statik Bab 2.C. Sumber: Michael T. Goodrich dkk., Data Structures and Algorithms in Java, 6th Ed. (2014) §6.3; Robert Sedgewick &amp; Kevin Wayne, Algorithms, 4th Ed. (2011) §1.3.</p>
<h4>Kesalahan umum</h4>
<p>Lupa kondisi berhenti size() &gt; 1 (malah menulis !dq.is_empty()), sehingga ketika panjang string ganjil sisa 1 karakter tengah memanggil pop_front() dan pop_back() secara bersamaan memicu error.</p>
</details>
<details>
<summary><h3>E. Work-Stealing Deque (Algoritma Chase-Lev) dalam Penjadwalan Paralel</h3></summary>
<p><strong>Catatan:</strong> Mengenal bagaimana runtime paralel modern membagi beban kerja antar-inti CPU menggunakan Deque asimetris.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menjelaskan perbedaan peran pemilik utas (ujung bawah/LIFO) dan utas pencuri (ujung atas/FIFO) pada Work-Stealing Deque.</p>
<h4>Poin bahasan</h4>
<ul><li>Setiap utas pekerja memiliki satu Deque lokal: ia melakukan push dan pop di ujung bawahnya sendiri (pola LIFO untuk cache panas)</li><li>Utas lain yang menganggur mencuri tugas dari ujung atas Deque milik utas sibuk (pola FIFO untuk tugas besar terlama)</li><li>Meminimalkan kontensi karena pemilik dan pencuri bekerja di ujung berlawanan kecuali saat Deque hampir kosong</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Chase-Lev Work-Stealing Deque adalah Deque berbasis circular array berkapasitas dinamis di mana operasi pemilik (push/pop di bottom) bersifat LIFO dan operasi pencuri (steal di top) bersifat FIFO.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pemilik: push_bottom(task) dan pop_bottom() bekerja di indeks bottom. Pencuri: steal() membaca top, mengecek top &lt; bottom, lalu memakai Compare-And-Swap (CAS) untuk menaikkan top dari t ke t + 1.</p>
<h4>Contoh &amp; latihan</h4>
<p>Misal Worker-1 memiliki Deque tugas [T1 (besar), T2, T3, T4 (kecil)] dengan top = 0, bottom = 4. Worker-1 mengambil T4 dari bottom (cache L1 masih hangat). Secara bersamaan, Worker-2 yang menganggur mencuri T1 dari top = 0 menggunakan CAS(top, 0, 1). Keduanya tidak saling mengunci. Latihan: Mengapa pemilik tugas memakai ujung LIFO sedangkan pencuri memakai ujung FIFO pada penjadwalan paralel berbasis Work-Stealing?</p>
<h4>Batas Cakupan</h4>
<p>Membahas arsitektur konseptual Chase-Lev; pembuktian linearizability atomik tingkat instruksi CPU tidak dirinci.</p>
<h4>Keterkaitan</h4>
<p>Menutup Bab 12 dengan menggabungkan Circular Array Bab 10.C, Deque Bab 11.B, dan pembatasan asimetris Bab 11.E. Sumber: Thomas H. Cormen dkk., Introduction to Algorithms, 4th Ed. (2022) §10.1; Michael T. Goodrich dkk., Data Structures and Algorithms in Java, 6th Ed. (2014) §6.3.</p>
<h4>Kesalahan umum</h4>
<p>Membiarkan pencuri mengambil tugas dari ujung yang sama dengan pemilik (LIFO-LIFO), yang memicu tabrakan CAS terus-menerus dan merusak lokalitas cache pemilik.</p>
</details>
</details>

<details>
<summary><h2>Bab 13: Manajemen Memori, Alokasi, &amp; Keamanan Pointer untuk Struktur Linear</h2></summary>
<p><strong>Catatan:</strong> Memahami bagaimana stack, heap, alokator, dan kepemilikan memori menentukan keamanan serta kecepatan struktur data linear.</p>
<details>
<summary><h3>A. Stack vs. Heap Allocation: Umur Hidup, Ukuran, dan Biaya Alokasi</h3></summary>
<p><strong>Catatan:</strong> Membedakan dua wilayah memori utama tempat array statik dan simpul linked list dialokasikan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menentukan kapan data linear aman ditaruh di stack dan kapan harus dialokasikan di heap.</p>
<h4>Poin bahasan</h4>
<ul><li>Stack frame: alokasi O(1) dengan menggeser stack pointer, otomatis bebas saat fungsi kembali, ukuran terbatas (1–8 MB)</li><li>Heap: ukuran besar hingga kapasitas RAM, umur hidup fleksibel lintas fungsi, alokasi lebih lambat karena mencari blok bebas</li><li>Array statik berukuran kecil cocok di stack; array besar atau simpul Linked List dinamis harus berada di heap</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Stack Allocation adalah pemesanan blok memori lokal yang terikat pada cakupan fungsi (LIFO), sedangkan Heap Allocation adalah pemesanan blok memori dinamis yang bertahan hingga dibebaskan secara eksplisit atau oleh GC.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Alokasi stack: sp -= size_bytes (1 instruksi CPU). Alokasi heap: malloc(size) mencari free list + sinkronisasi utas (puluhan hingga ratusan siklus CPU).</p>
<h4>Contoh &amp; latihan</h4>
<p>Sebuah fungsi di C mendeklarasikan array sementara int buf[256] (1.024 byte) di stack yang aman dan instan. Namun jika mendeklarasikan int big[3000000] (12 MB) di stack berkapasitas 8 MB, program langsung crash dengan Stack Overflow. Memindahkannya ke heap (std::vector&lt;int&gt;(3000000)) membuat alokasi berhasil. Latihan: Mengapa mengembalikan pointer ke array lokal yang dialokasikan di stack dari sebuah fungsi menyebabkan perilaku tak terdefinisi?</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada model memori proses user-space; manajemen memori virtual kernel OS tidak dibahas rinci.</p>
<h4>Keterkaitan</h4>
<p>Melanjutkan model memori Bab 1.B dan mendasari analisis overhead alokator Bab 13.B. Sumber: Steven S. Skiena, The Algorithm Design Manual, 3rd Ed. (2020) §3.1.2; Thomas H. Cormen dkk., Introduction to Algorithms, 4th Ed. (2022) §10.3.</p>
<h4>Kesalahan umum</h4>
<p>Mengalokasikan array jutaan elemen di stack atau memanggil malloc berulang kali di dalam loop ketat padahal ukuran buffer sudah diketahui.</p>
</details>
<details>
<summary><h3>B. Fragmentasi Memori Eksternal dan Overhead Alokator pada Simpul Kecil</h3></summary>
<p><strong>Catatan:</strong> Mengungkap biaya tersembunyi ketika ribuan simpul Linked List kecil dialokasikan terpisah di heap.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menghitung total konsumsi memori nyata dan dampak fragmentasi eksternal pada struktur tertaut.</p>
<h4>Poin bahasan</h4>
<ul><li>Setiap blok heap membawa header metadata alokator (8–16 byte) dan dibulatkan ke kelipatan perataan (alignment 16 byte)</li><li>Alokasi dan pembebasan simpul berukuran variatif meninggalkan celah-celah kecil tak terpakai (fragmentasi eksternal)</li><li>Simpul kecil seperti 4 byte payload bisa membengkak menjadi 32 byte fisik di heap</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Fragmentasi Eksternal adalah kondisi ketika total memori bebas mencukupi, tetapi terpecah menjadi blok-blok kecil yang tidak bersebelahan sehingga alokasi blok besar gagal.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Ukuran blok fisik heap = align_up(header_size + payload_size + pointer_size, 16). Rasio efisiensi = payload_size / ukuran_blok_fisik.</p>
<h4>Contoh &amp; latihan</h4>
<p>Untuk Singly Linked List berisi 1 juta bilangan 4 byte di sistem 64-bit: tiap simpul punya 4 byte data + 4 byte padding + 8 byte pointer next = 16 byte struktur. Ditambah header malloc 16 byte menjadi 32 byte/simpul. Total RAM = 32 MB untuk menyimpan hanya 4 MB data (efisiensi hanya 12,5%). Latihan: Hitung rasio efisiensi memori untuk Doubly Linked List dengan payload 8 byte, dua pointer 8 byte, dan header malloc 16 byte!</p>
<h4>Batas Cakupan</h4>
<p>Membahas alokator heap umum; algoritma internal glibc ptmalloc atau jemalloc tidak dibedah.</p>
<h4>Keterkaitan</h4>
<p>Menjadi motivasi utama penggunaan Memory Pool Bab 13.C dan dasar perbandingan empiris Bab 15.C. Sumber: Thomas H. Cormen dkk., Introduction to Algorithms, 4th Ed. (2022) §10.3; Steven S. Skiena, The Algorithm Design Manual, 3rd Ed. (2020) §3.1.3.</p>
<h4>Kesalahan umum</h4>
<p>Menghitung kebutuhan memori Linked List hanya dari sizeof(data) + sizeof(pointer) tanpa memasukkan header alokator dan padding alignment.</p>
</details>
<details>
<summary><h3>C. Memory Pool, Arena Allocator, dan Slab untuk Node Linked List Berperforma Tinggi</h3></summary>
<p><strong>Catatan:</strong> Menggabungkan fleksibilitas pointer Linked List dengan kecepatan alokasi dan lokalitas memori Array.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu merancang Arena/Pool Allocator berukuran tetap untuk simpul Linked List.</p>
<h4>Poin bahasan</h4>
<ul><li>Arena/Pool Allocator memesan satu blok array besar di muka, lalu membaginya menjadi slot-slot simpul berukuran sama</li><li>Alokasi simpul baru cukup mengambil indeks teratas dari free-list internal dalam O(1) tanpa memanggil malloc sistem</li><li>Seluruh simpul berada dalam blok berdekatan sehingga cache hit meningkat dan bebas dibersihkan sekaligus saat arena dihancurkan</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Memory Pool (Object Pool / Slab) ialah pengelola memori khusus yang mengalokasikan satu blok kontigu besar untuk menampung banyak objek berukuran seragam dengan daur ulang O(1).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Inisialisasi pool[0..M-1] terangkai sebagai free-list. alloc(): ambil head free-list dalam O(1). free(node): kembalikan node ke head free-list dalam O(1). Reset seluruh arena: cukup set next_free = 0.</p>
<h4>Contoh &amp; latihan</h4>
<p>Sebuah mesin game perlu membuat dan menghapus 50.000 simpul partikel per detik. Memakai new/delete memicu 50.000 panggilan OS/alokator (~4 ms/frame). Memakai Pool Array berisi 50.000 slot berindeks integer menekan waktu alokasi menjadi ~0,15 ms/frame dan menghilangkan fragmentasi heap. Latihan: Apa keuntungan membebaskan seluruh Arena sekaligus dibandingkan memanggil free() untuk satu juta simpul Linked List satu per satu?</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada pool ukuran simpul tetap untuk struktur linear; alokator serbaguna multi-ukuran di luar cakupan.</p>
<h4>Keterkaitan</h4>
<p>Mengimplementasikan gagasan Cursor-Based List Bab 7.D untuk mengatasi masalah Bab 13.B. Sumber: Thomas H. Cormen dkk., Introduction to Algorithms, 4th Ed. (2022) §10.3; Steven S. Skiena, The Algorithm Design Manual, 3rd Ed. (2020) §3.1.2.</p>
<h4>Kesalahan umum</h4>
<p>Tetap menyimpan pointer mentah ke slot arena setelah arena di-reset, yang diam-diam menimpa data baru di lokasi yang sama.</p>
</details>
<details>
<summary><h3>D. Dangling Pointer, Memory Leak, Use-After-Free, dan Double Free pada Struktur Tertaut</h3></summary>
<p><strong>Catatan:</strong> Mengidentifikasi empat bug klasik manajemen memori manual saat memanipulasi pointer Linked List.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu mendeteksi dan mencegah kebocoran memori serta pointer menggantung pada operasi sisip dan hapus.</p>
<h4>Poin bahasan</h4>
<ul><li>Memory Leak: memutus tautan node dari daftar sebelum membebaskannya sehingga alamatnya hilang selamanya</li><li>Dangling Pointer &amp; Use-After-Free: membebaskan node tetapi masih ada pointer lain yang menunjuk dan membacanya</li><li>Double Free: memanggil free() dua kali pada alamat node yang sama karena duplikasi pointer tail/head</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Pointer Safety Bug adalah cacat eksekusi akibat ketidakcocokan antara umur hidup objek di memori dan validitas pointer yang merujuknya.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Aturan aman penghapusan simpul cur: (1) simpan tautan penerus next = cur-&gt;next; (2) putuskan semua referensi luar (head/tail/prev) ke cur; (3) baru panggil free(cur); (4) set cur = NULL.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada Singly Linked List [10 -&gt; 20 -&gt; 30], jika kita menulis free(head); head = head-&gt;next;, maka head-&gt;next dibaca setelah memori dibebaskan (Use-After-Free). Jika memori itu langsung dipakai ulang utas lain, head menjadi alamat acak dan program crash. Urutan benar: tmp = head; head = head-&gt;next; free(tmp). Latihan: Mengapa pada daftar berisi 1 elemen (head == tail), menghapus elemen tersebut tanpa mengatur ulang tail = NULL dapat memicu Double Free saat destruktor dipanggil?</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada kesalahan logika pointer pada bahasa manual seperti C/C++; teknik eksploitasi keamanan siber tidak dibahas.</p>
<h4>Keterkaitan</h4>
<p>Melengkapi operasi hapus Bab 4–5 dan mengantar solusi kepemilikan otomatis pada Bab 13.E. Sumber: Steven S. Skiena, The Algorithm Design Manual, 3rd Ed. (2020) §3.1.2; Michael T. Goodrich dkk., Data Structures and Algorithms in Java, 6th Ed. (2014) §3.2.</p>
<h4>Kesalahan umum</h4>
<p>Menulis free(node) terlebih dahulu baru membaca node-&gt;next di baris berikutnya.</p>
</details>
<details>
<summary><h3>E. Manajemen Memori Modern: RAII, Smart Pointers, dan Garbage Collection</h3></summary>
<p><strong>Catatan:</strong> Memahami cara bahasa modern menghilangkan bug pointer manual dan dampak strukturalnya pada Linked List.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu memilih mekanisme kepemilikan memori yang tepat (unique_ptr, shared_ptr/weak_ptr, atau GC) untuk struktur linear.</p>
<h4>Poin bahasan</h4>
<ul><li>RAII &amp; unique_ptr (C++/Rust): kepemilikan tunggal memastikan memori otomatis bebas saat keluar cakupan dengan nol overhead runtime</li><li>Reference Counting (shared_ptr/Rc) pada Doubly Linked List rentan siklus referensi; wajib pakai weak_ptr/Weak untuk pointer balik</li><li>Garbage Collection (Java/Python/Go) menangani siklus secara otomatis, namun jeda stop-the-world meningkat seiring jutaan simpul</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Ownership-Based Memory Management adalah paradigma pengikatan masa hidup objek ke kepemilikan leksikal (RAII) atau pelacakan graf referensi otomatis (GC).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Singly Linked List: pemilik maju menggunakan unique_ptr&lt;Node&gt; next. Doubly Linked List dengan RC: next memakai shared_ptr&lt;Node&gt;, sedangkan prev wajib memakai weak_ptr&lt;Node&gt; agar reference count tidak terkunci &gt;= 1.</p>
<h4>Contoh &amp; latihan</h4>
<p>Jika Doubly Linked List 100.000 simpul memakai shared_ptr untuk next dan prev tanpa weak_ptr, saat head dihapus dari luar, tiap pasangan simpul masih saling memegang refcount = 1. Seluruh 100.000 simpul tetap bocor di RAM. Mengubah prev menjadi weak_ptr langsung membuat refcount turun ke 0 berantai. Latihan: Mengapa destruktor rekursif bawaan pada unique_ptr untuk Singly Linked List sepanjang 1.000.000 simpul di C++ dapat memicu Stack Overflow?</p>
<h4>Batas Cakupan</h4>
<p>Membahas pola kepemilikan tingkat aplikasi; algoritma internal generational GC atau borrow checker lanjutan di luar cakupan.</p>
<h4>Keterkaitan</h4>
<p>Menjawab masalah keamanan pointer Bab 13.D dan terhubung dengan struktur persisten imutabel Bab 17. Sumber: Michael T. Goodrich dkk., Data Structures and Algorithms in Java, 6th Ed. (2014) §3.2; Thomas H. Cormen dkk., Introduction to Algorithms, 4th Ed. (2022) §10.3.</p>
<h4>Kesalahan umum</h4>
<p>Membuat Doubly Linked List dengan shared_ptr dua arah sehingga terbentuk siklus kepemilikan yang membocorkan seluruh daftar.</p>
</details>
</details>

<details>
<summary><h2>Bab 14: Iterator, Traversal, Penggandaan (Cloning), &amp; Serialisasi</h2></summary>
<p><strong>Catatan:</strong> Menyediakan antarmuka penjelajahan seragam, penanganan modifikasi aman, serta penggandaan dan penyimpanan struktur linear.</p>
<details>
<summary><h3>A. Pola Desain Iterator untuk Array vs. Linked List: Pemisahan Logika Penjelajahan</h3></summary>
<p><strong>Catatan:</strong> Menyembunyikan perbedaan representasi memori di balik satu antarmuka traversal standar.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu mengimplementasikan pola Iterator (has_next, next) untuk Array dan Linked List dalam waktu O(1) per langkah.</p>
<h4>Poin bahasan</h4>
<ul><li>Iterator membungkus posisi kursor internal: indeks integer pada Array, atau pointer Node* pada Linked List</li><li>Tanpa Iterator, loop for(i = 0..n-1) get(i) pada Linked List melambat menjadi O(n^2) karena menelusuri dari head tiap iterasi</li><li>Dengan Iterator, penjelajahan Array maupun Linked List sama-sama O(n) dengan biaya O(1) per elemen</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Iterator adalah objek perantara yang menyimpan status posisi penjelajahan pada suatu koleksi sehingga klien dapat membaca elemen berurutan tanpa mengetahui tata letak internalnya.</p>
<h4>Rumus &amp; prosedur</h4>
<p>ArrayIterator: simpan idx = 0; next() mengembalikan arr[idx++] dalam O(1). ListIterator: simpan cur = head; next() mengembalikan val = cur-&gt;val, cur = cur-&gt;next dalam O(1).</p>
<h4>Contoh &amp; latihan</h4>
<p>Menjumlahkan 50.000 elemen Linked List menggunakan loop indeks get(i) melakukan 50.000 × 50.001 / 2 = 1,25 miliar langkah (~1,5 detik). Menggunakan ListIterator hanya melakukan tepat 50.000 perpindahan pointer (&lt; 0,5 milidetik), lebih cepat 3.000×. Latihan: Apa perbedaan kategori Forward Iterator, Bidirectional Iterator, dan Random-Access Iterator pada Singly List, Doubly List, dan Array?</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada protokol traversal satu arah dan dua arah untuk struktur linear; coroutine generator asinkron tidak dibahas.</p>
<h4>Keterkaitan</h4>
<p>Menghubungkan traversal Bab 4–5 dengan aturan validitas iterator Bab 14.B. Sumber: Michael T. Goodrich dkk., Data Structures and Algorithms in Java, 6th Ed. (2014) §3.2 &amp; §7.2; Robert Sedgewick &amp; Kevin Wayne, Algorithms, 4th Ed. (2011) §1.3.</p>
<h4>Kesalahan umum</h4>
<p>Memanggil fungsi akses indeks list.get(i) di dalam loop for pada Linked List sehingga kompleksitas diam-diam membengkak dari O(n) menjadi O(n^2).</p>
</details>
<details>
<summary><h3>B. Fail-Fast Iterator &amp; Concurrent Modification Exception saat Modifikasi di Tengah Loop</h3></summary>
<p><strong>Catatan:</strong> Mendeteksi perubahan struktur koleksi selama iterasi berlangsung sebelum menyebabkan korupsi data diam-diam.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu mengimplementasikan mekanisme modCount untuk mendeteksi ConcurrentModificationException pada struktur linear.</p>
<h4>Poin bahasan</h4>
<ul><li>Mengubah ukuran Array (resize) atau menghapus simpul saat loop for-each aktif membuat posisi iterator menjadi tidak sah</li><li>Pola Fail-Fast: koleksi mencatat penghitung mutasi modCount; iterator menyalin expectedModCount saat dibuat</li><li>Setiap panggilan next() memeriksa modCount == expectedModCount dan langsung melempar exception jika berbeda</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Fail-Fast Iterator ialah iterator yang segera menggagalkan eksekusi saat mendeteksi mutasi struktural eksternal pada koleksi selama proses iterasi berlangsung.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Setiap push/insert/remove menaikkan container.modCount += 1. Pada iterator.next(): if (container.modCount != this.expectedModCount) throw ConcurrentModificationException. Jika menghapus lewat iterator.remove(), sinkronkan expectedModCount = container.modCount.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada ArrayList berisi [10, 20, 30, 40], jika kita menghapus elemen genap memakai loop for-each sambil memanggil list.remove(x), modCount berubah dari 4 menjadi 5 sementara expectedModCount = 4. Panggilan next() berikutnya langsung gagal (Fail-Fast) daripada melewatkan elemen 30 secara diam-diam. Latihan: Mengapa menghapus elemen secara aman saat iterasi wajib melalui method iterator.remove() (atau iterasi mundur pada array) alih-alih list.remove() langsung?</p>
<h4>Batas Cakupan</h4>
<p>Membahas deteksi fail-fast pada satu utas atau kesalahan logika iterasi; snapshot iterator konkuren dibahas singkat di Bab 17.</p>
<h4>Keterkaitan</h4>
<p>Melanjutkan Bab 14.A dan menjelaskan alasan dibalik aturan invalidasi iterator Dynamic Array Bab 3. Sumber: Michael T. Goodrich dkk., Data Structures and Algorithms in Java, 6th Ed. (2014) §7.2; Robert Sedgewick &amp; Kevin Wayne, Algorithms, 4th Ed. (2011) §1.3.</p>
<h4>Kesalahan umum</h4>
<p>Menghapus elemen dari ArrayList di dalam loop for(i = 0; i &lt; list.size(); i++) maju tanpa memundurkan i, sehingga elemen tepat setelahnya terlewat.</p>
</details>
<details>
<summary><h3>C. Kesetaraan Struktural (Structural Equality) vs. Kesetaraan Referensi</h3></summary>
<p><strong>Catatan:</strong> Membedakan apakah dua variabel menunjuk ke objek memori yang sama atau memiliki urutan nilai yang identik.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu mengimplementasikan fungsi equals() untuk membandingkan dua struktur linear secara akurat dan efisien.</p>
<h4>Poin bahasan</h4>
<ul><li>Kesetaraan Referensi (== pada objek/pointer): bernilai benar hanya jika kedua variabel menunjuk alamat memori yang persis sama</li><li>Kesetaraan Struktural: bernilai benar jika kedua koleksi punya jumlah elemen sama dan tiap elemen pada posisi ke-i bernilai sama</li><li>Optimasi cepat: cek referensi sama dulu (O(1)), lalu cek ukuran/panjang berbeda (O(1)) sebelum membandingkan elemen O(n)</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Structural Equality adalah relasi kesamaan dua struktur data berdasarkan kesamaan urutan dan nilai seluruh elemen penyusunnya, terlepas dari alamat fisik memori atau implementasi internal.</p>
<h4>Rumus &amp; prosedur</h4>
<p>equals(L1, L2): if L1 is L2 return true; if size(L1) != size(L2) return false; iterasi pasangan (a, b) dari kedua iterator: if a != b return false; return true.</p>
<h4>Contoh &amp; latihan</h4>
<p>Dua Linked List L1 = [10, 20, 30] dan L2 = [10, 20, 30] dialokasikan terpisah di alamat 0x1000 dan 0x2000. Perbandingan L1 == L2 (referensi) bernilai false, sedangkan equals(L1, L2) berjalan dalam 3 langkah perbandingan nilai dan mengembalikan true. Latihan: Mengapa dalam pembandingan kesetaraan Deque atau List berbasis Circular Array, kita harus membandingkan mulai dari indeks head masing-masing dan bukan indeks fisik 0?</p>
<h4>Batas Cakupan</h4>
<p>Terbatas pada kesetaraan urutan linear; kesetaraan himpunan tak berurutan (Set) atau isomorfisma graf tidak dibahas.</p>
<h4>Keterkaitan</h4>
<p>Memanfaatkan Iterator Bab 14.A dan menjadi syarat pengujian kebenaran struktur data pada Bab 18.B. Sumber: Michael T. Goodrich dkk., Data Structures and Algorithms in Java, 6th Ed. (2014) §3.2 &amp; §7.2; Thomas H. Cormen dkk., Introduction to Algorithms, 4th Ed. (2022) §10.2.</p>
<h4>Kesalahan umum</h4>
<p>Membandingkan dua array dinamis menggunakan kapasitas buffer internal atau membandingkan pointer head dua Linked List dengan operator ==.</p>
</details>
<details>
<summary><h3>D. Shallow Copy vs. Deep Copy, termasuk Menyalin Linked List dengan Random Pointer</h3></summary>
<p><strong>Catatan:</strong> Menghindari bug mutasi bersama akibat penyalinan dangkal dan menyelesaikan masalah kloning graf pointer acak.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu membedakan shallow copy dan deep copy serta mengimplementasikan kloning Linked List dengan random pointer dalam O(n) waktu dan O(1) ruang tambahan.</p>
<h4>Poin bahasan</h4>
<ul><li>Shallow Copy hanya menyalin pointer/referensi kepala atau elemen sehingga modifikasi isi berdampak ke salinan asli</li><li>Deep Copy mengalokasikan simpul dan objek baru yang sepenuhnya independen dari struktur asal</li><li>Linked List dengan pointer next dan random dapat di-deep-copy dalam O(n) waktu dan O(1) ruang via teknik penyisipan simpul (interleaving)</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Deep Copy ialah duplikasi rekursif seluruh simpul dan relasi internal ke lokasi memori baru sehingga tidak ada bagian yang berbagi referensi mutabel dengan sumbernya.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Algoritma Interleaving (O(n) waktu, O(1) ruang ekstra): (1) sisipkan klon cur' tepat setelah setiap simpul asli cur (cur-&gt;next = cur'); (2) atur cur'-&gt;random = cur-&gt;random-&gt;next; (3) pisahkan kembali daftar asli dan daftar klon.</p>
<h4>Contoh &amp; latihan</h4>
<p>Untuk daftar A(val=7, rand=null) -&gt; B(val=13, rand=A): Tahap 1 menjadi A -&gt; A' -&gt; B -&gt; B'. Tahap 2: B'-&gt;random = B-&gt;random-&gt;next = A-&gt;next = A'. Tahap 3 memisahkan A-&gt;B dan A'-&gt;B' dengan tepat 2 simpul baru independen tanpa Hash Table. Latihan: Jika daftar memiliki 1.000 simpul, berapa banyak simpul yang ada di memori sesaat setelah Tahap 1 algoritma Interleaving selesai?</p>
<h4>Batas Cakupan</h4>
<p>Membahas kloning struktur linear termasuk pointer acak satu-arah; kloning struktur siklik umum dibahas pada graf.</p>
<h4>Keterkaitan</h4>
<p>Menguji penguasaan manipulasi pointer Bab 4 dan menjadi dasar penyimpanan aman Bab 14.E. Sumber: Thomas H. Cormen dkk., Introduction to Algorithms, 4th Ed. (2022) §10.2; Steven S. Skiena, The Algorithm Design Manual, 3rd Ed. (2020) §3.1.2.</p>
<h4>Kesalahan umum</h4>
<p>Menulis daftar_baru = daftar_lama di Python/Java lalu mengira push/pop pada daftar_baru tidak mengubah daftar_lama, atau lupa memulihkan pointer next daftar asli pada tahap 3 Interleaving.</p>
</details>
<details>
<summary><h3>E. Serialisasi dan Deserialisasi Struktur Linear ke Format Biner / JSON Secara Aman</h3></summary>
<p><strong>Catatan:</strong> Mengubah struktur berbasis pointer di RAM menjadi aliran byte datar untuk disimpan ke disk atau dikirim lewat jaringan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu merancang format serialisasi length-prefixed untuk Array dan Linked List serta memvalidasi batas saat deserialisasi.</p>
<h4>Poin bahasan</h4>
<ul><li>Pointer alamat memori (0x7fff...) tidak boleh disimpan langsung karena berubah setiap program dijalankan ulang (ASLR)</li><li>Simpan elemen secara berurutan dengan panjang eksplisit di awal (Length-Prefixed): [jumlah_elemen N][e_0][e_1]...[e_{N-1}]</li><li>Saat deserialisasi, validasi nilai N terhadap sisa ukuran aliran data sebelum mengalokasikan array untuk mencegah serangan OOM</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Serialisasi Struktur Linear adalah proses pemetaan representasi memori (termasuk pointer simpul) menjadi urutan byte portabel yang dapat direkonstruksi kembali secara identik.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Format biner aman: tulis uint32 N (4 byte), diikuti N elemen berurutan. Deserialisasi: baca N; pastikan N * sizeof(T) &lt;= remaining_bytes; baru alokasikan buffer/simpul dan baca satu per satu.</p>
<h4>Contoh &amp; latihan</h4>
<p>Menyimpan Linked List [100 -&gt; 200 -&gt; 300] (int32) dalam format biner little-endian menghasilkan 4 + 3 × 4 = 16 byte: [03 00 00 00 | 64 00 00 00 | C8 00 00 00 | 2C 01 00 00]. Saat dimuat ulang di mesin mana pun, pembangun membaca N = 3 lalu merangkai 3 simpul baru. Latihan: Jika file biner rusak mengklaim N = 2.000.000.000 elemen int32 padahal ukuran file hanya 64 byte, apa yang terjadi jika deserialisasi langsung memanggil malloc(N * 4) tanpa validasi?</p>
<h4>Batas Cakupan</h4>
<p>Membahas prinsip serialisasi urutan linear; protokol spesifik seperti Protobuf atau FlatBuffers di luar cakupan.</p>
<h4>Keterkaitan</h4>
<p>Menghubungkan manipulasi memori Bab 13 dengan kesetaraan struktural Bab 14.C untuk memverifikasi hasil round-trip. Sumber: Steven S. Skiena, The Algorithm Design Manual, 3rd Ed. (2020) §3.1.2; Michael T. Goodrich dkk., Data Structures and Algorithms in Java, 6th Ed. (2014) §3.2.</p>
<h4>Kesalahan umum</h4>
<p>Melakukan fwrite(&amp;node, sizeof(Node), 1, file) secara mentah ke disk sehingga alamat pointer mentah ikut tertulis dan rusak total saat dibaca ulang.</p>
</details>
</details>

<details>
<summary><h2>Bab 15: Perbandingan Empiris Array vs. Linked List &amp; Kesadaran Cache</h2></summary>
<p><strong>Catatan:</strong> Menjelaskan mengapa struktur data berkinerja sama secara asimtotik bisa berbeda 10× hingga 50× lebih cepat di CPU nyata.</p>
<details>
<summary><h3>A. Kesenjangan Kompleksitas Teoretis O(1)/O(n) vs. Kinerja Nyata di Perangkat Keras Modern</h3></summary>
<p><strong>Catatan:</strong> Memahami batas asumsi model RAM seragam (unit-cost RAM) ketika berhadapan dengan hierarki memori CPU modern.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menjelaskan mengapa penyisipan O(n) di Array kecil sering mengalahkan penyisipan O(1) di Linked List.</p>
<h4>Poin bahasan</h4>
<ul><li>Model Big-O mengasumsikan setiap akses memori berbiaya sama, padahal cache L1 (~1 ns) 100× lebih cepat dari RAM (~100 ns)</li><li>Untuk menyisipkan di tengah daftar, kita tetap harus mencari posisinya lebih dulu; di Linked List pencarian itu O(n) pointer chasing</li><li>Pergeseran blok memori Array dengan memmove/SIMD sangat cepat karena bekerja di cache L1/L2 secara berurutan</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Cache-Oblivious Hardware Reality adalah fakta bahwa latensi akses memori pada CPU modern berjenjang secara eksponensial dari register, L1, L2, L3 hingga RAM utama.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Waktu nyata T_nyata ≈ N_op * t_cpu + N_cache_miss * t_ram. Jika t_ram ≈ 100 ns dan t_cpu ≈ 0,3 ns, maka 1 kali cache miss setara dengan mengeksekusi ~300 instruksi aritmetika.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pengujian empiris Bjarne Stroustrup pada penyisipan dan penghapusan acak terurut menunjukkan std::vector (Array dinamis) mengalahkan std::list (Doubly Linked List) hingga 10×–20× bahkan untuk N = 100.000 elemen integer, karena waktu pencarian posisi pointer chasing mendominasi biaya pergeseran kontigu. Latihan: Mengapa keunggulan O(1) penyisipan Linked List hampir tidak pernah terasa jika kita harus mencari indeks ke-i dari head terlebih dahulu?</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada dampak latensi hierarki cache pada struktur linear; arsitektur pipeline CPU mendalam di luar cakupan.</p>
<h4>Keterkaitan</h4>
<p>Mengoreksi pemahaman naif notasi Big-O dari Bab 1.C dan menjadi pengantar mekanisme cache line Bab 15.B. Sumber: Steven S. Skiena, The Algorithm Design Manual, 3rd Ed. (2020) §3.1.3; Thomas H. Cormen dkk., Introduction to Algorithms, 4th Ed. (2022) §3.1.</p>
<h4>Kesalahan umum</h4>
<p>Memilih Linked List secara otomatis hanya karena melihat tabel Big-O menuliskan O(1) untuk sisip tengah, tanpa menghitung biaya O(n) penelusuran mencari posisinya.</p>
</details>
<details>
<summary><h3>B. Cache Line (64 Byte), Spatial Locality, Hardware Prefetching vs. Pointer Chasing</h3></summary>
<p><strong>Catatan:</strong> Membedah mekanisme fisik bagaimana CPU memuat blok memori dan mengapa pointer acak melumpuhkan prefetcher.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menghitung jumlah cache miss pada penelusuran Array versus Linked List berukuran N.</p>
<h4>Poin bahasan</h4>
<ul><li>CPU tidak membaca 1 byte dari RAM, melainkan satu Cache Line utuh berukuran 64 byte sekaligus</li><li>Pada Array int32 (4 byte), 1 kali cache miss memuat 16 elemen bertetangga sekaligus (Spatial Locality) plus dibantu Hardware Prefetcher</li><li>Pada Linked List, tiap simpul berada di alamat acak sehingga memicu 1 cache miss terpisah hampir di setiap lompatan pointer (Pointer Chasing)</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Spatial Locality adalah kecenderungan program mengakses alamat memori yang berdekatan secara fisik dalam waktu berdekatan, yang dimanfaatkan CPU melalui Cache Line 64 byte.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Estimasi cache miss traversal N elemen int32: Array ≈ ceil(4N / 64) = N / 16 miss (dan berkurang lagi berkat prefetch). Linked List terfragmentasi ≈ N miss (16× lebih banyak cache miss).</p>
<h4>Contoh &amp; latihan</h4>
<p>Menelusuri N = 1.000.000 integer 4 byte: Array melakukan ~62.500 cache line fetch yang diprediksi hardware prefetcher (~0,8 ms). Linked List yang simpulnya tersebar di heap melakukan ~1.000.000 cache miss berantai karena alamat berikutnya baru diketahui setelah simpul saat ini selesai dimuat (~45 ms, &gt;50× lebih lambat). Latihan: Jika ukuran satu elemen struct diperbesar menjadi tepat 64 byte, apakah keunggulan cache traversal Array terhadap Linked List masih bertahan? Jelaskan peran Hardware Prefetcher!</p>
<h4>Batas Cakupan</h4>
<p>Membahas CPU x86-64/ARM64 umum dengan ukuran cache line 64 byte; cache koherensi multi-soket NUMA di luar cakupan.</p>
<h4>Keterkaitan</h4>
<p>Menjelaskan secara fisik mengapa Unrolled Linked List Bab 7.A dan Chunked Deque Bab 11.D jauh lebih cepat daripada Linked List biasa. Sumber: Steven S. Skiena, The Algorithm Design Manual, 3rd Ed. (2020) §3.1.3; Michael T. Goodrich dkk., Data Structures and Algorithms in Java, 6th Ed. (2014) §3.1.</p>
<h4>Kesalahan umum</h4>
<p>Mengabaikan tata letak memori dan menganggap dua loop while dengan jumlah iterasi N yang sama akan selesai dalam durasi waktu yang sama.</p>
</details>
<details>
<summary><h3>C. Perbandingan Overhead Memori Nyata: Payload, Padding Struktur, dan Metadata Alokator</h3></summary>
<p><strong>Catatan:</strong> Menghitung jejak memori total secara jujur agar arsitek sistem tidak terkecoh oleh estimasi teoretis.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menyusun tabel perbandingan jejak RAM aktual antara Static Array, Dynamic Array, Singly List, dan Doubly List.</p>
<h4>Poin bahasan</h4>
<ul><li>Dynamic Array: rata-rata 25%–50% ruang cadangan kosong saat tumbuh, tetapi 0 pointer per elemen</li><li>Singly/Doubly List: 8–16 byte pointer + padding alignment + 16 byte header malloc per simpul</li><li>Pada payload kecil (1–8 byte), Linked List memakan 4× hingga 12× lebih banyak RAM daripada Dynamic Array</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Memory Overhead Ratio adalah perbandingan antara total byte fisik yang dipesan di RAM (termasuk cadangan kapasitas, pointer, padding, dan header alokator) terhadap total byte data murni.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Overhead Array Dinamis (faktor 2) rata-rata ≈ 1,33 × N × S. Overhead Doubly Linked List ≈ N × (align_up(S + 16, 8) + 16). Titik impas baru terjadi jika S sangat besar sehingga cadangan array 50% lebih mahal daripada 32 byte/simpul.</p>
<h4>Contoh &amp; latihan</h4>
<p>Untuk N = 100.000 elemen: jika payload S = 8 byte (misal int64), Dynamic Array memakai ~1,07 MB rata-rata (puncak 1,6 MB), sedangkan Doubly Linked List memakai 100.000 × (8 + 16 + 16) = 4,0 MB. Namun jika tiap elemen adalah struct raksasa S = 4.096 byte (4 KB), cadangan kosong 50% pada Dynamic Array memboroskan ~200 MB, sedangkan overhead pointer Linked List hanya 3,2 MB! Latihan: Pada ukuran payload S berapakah cadangan kosong 50% pada Dynamic Array mulai lebih boros dibandingkan overhead 32 byte per simpul pada Linked List?</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada perhitungan memori struktur dasar di arsitektur 64-bit; teknik kompresi pointer (pointer compression) JVM tidak dibahas.</p>
<h4>Keterkaitan</h4>
<p>Melengkapi analisis fragmentasi Bab 13.B dan menyempurnakan pilihan struktur pada Bab 15.D. Sumber: Steven S. Skiena, The Algorithm Design Manual, 3rd Ed. (2020) §3.1.3; Thomas H. Cormen dkk., Introduction to Algorithms, 4th Ed. (2022) §10.2.</p>
<h4>Kesalahan umum</h4>
<p>Menyimpan struct berukuran beberapa kilobyte langsung di dalam std::vector lalu membiarkannya melakukan relokasi penyalinan besar-besaran alih-alih menyimpan array pointer atau Linked List.</p>
</details>
<details>
<summary><h3>D. Panduan Keputusan Pemilihan Struktur Linear Berdasarkan Pola Beban Kerja Produksi</h3></summary>
<p><strong>Catatan:</strong> Merumuskan matriks keputusan praktis untuk insinyur perangkat lunak saat memilih struktur data linear.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu memilih struktur linear optimal dari 6 kandidat utama berdasarkan rasio operasi baca, tulis ujung, tulis tengah, dan batas latensi.</p>
<h4>Poin bahasan</h4>
<ul><li>Default utama (90% kasus): Dynamic Array (std::vector/ArrayList/list) karena tercepat untuk iterasi dan akses indeks</li><li>Antrean dua ujung atau sliding window: Circular Array Deque / std::deque</li><li>Hapus/sisip di tengah dengan handle iterator sudah dipegang (misal LRU Cache): Doubly Linked List + Hash Map atau Intrusive List</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Workload-Driven Selection adalah pemilihan struktur data berdasarkan profil operasi dominan, kebutuhan kestabilan referensi, dan batas latensi ekor (tail latency).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Aturan cepat: (1) Akses acak + iterasi cepat -&gt; Dynamic Array; (2) Real-time tanpa lonjakan resize -&gt; Static/Ring Buffer; (3) Ujung depan &amp; belakang O(1) -&gt; Circular Deque; (4) Splicing/hapus O(1) berbekal pointer simpul -&gt; Doubly/Intrusive List.</p>
<h4>Contoh &amp; latihan</h4>
<p>Sistem perdagangan frekuensi tinggi (HFT) tidak boleh terkena jeda realokasi O(n) saat Dynamic Array penuh, sehingga memilih Ring Buffer berkapasitas tetap 65.536 slot. Sebaliknya, sistem antrean penjadwalan LRU dengan kapasitas 10.000 item yang sering memindahkan simpul dari tengah ke depan memilih Doubly Linked List. Latihan: Struktur linear mana yang paling tepat untuk menyimpan daftar 500 partikel visual yang terus bertambah/berkurang di setiap frame game tanpa urutan tetap?</p>
<h4>Batas Cakupan</h4>
<p>Merangkum seluruh struktur linear Buku 01; struktur non-linear seperti Hash Table, Heap, dan Tree dibahas di Buku 02–04.</p>
<h4>Keterkaitan</h4>
<p>Menyatukan perbandingan dari Bab 1–12 menjadi kerangka kerja praktis dan diringkas lebih lanjut pada Bab 18.E. Sumber: Steven S. Skiena, The Algorithm Design Manual, 3rd Ed. (2020) §3.1.3; Michael T. Goodrich dkk., Data Structures and Algorithms in Java, 6th Ed. (2014) §6.3.</p>
<h4>Kesalahan umum</h4>
<p>Menggunakan Linked List untuk mengimplementasikan Stack/Queue sederhana di Python/Java/C++ padahal Dynamic Array atau Circular Array Deque jauh lebih cepat dan hemat memori.</p>
</details>
<details>
<summary><h3>E. Cara Melakukan Microbenchmark yang Adil: Warm-up Cache, Dead-Code Elimination, &amp; GC Noise</h3></summary>
<p><strong>Catatan:</strong> Menghindari jebakan pengukuran performa yang sering menipu pengembang saat menguji Array vs. Linked List.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu merancang eksperimen microbenchmark yang valid dengan mencegah optimasi kompiler dan memperhitungkan efek pemanasan cache.</p>
<h4>Poin bahasan</h4>
<ul><li>Dead-Code Elimination: kompiler membuang seluruh loop penjumlahan jika hasilnya tidak pernah dipakai atau dicetak</li><li>Warm-up &amp; CPU Frequency Scaling: iterasi awal selalu lambat karena cache dingin, JIT belum mengkompilasi, dan CPU masih hemat daya</li><li>Linear-Allocated Linked List Trap: simpul yang dibuat berurutan dalam satu loop baru kebetulan bersebelahan di RAM, sehingga gagal menyimulasikan fragmentasi nyata</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Benchmark Hygiene adalah disiplin perancangan tolok ukur mikro untuk memastikan selisih waktu yang terukur berasal dari struktur data, bukan artefak kompiler atau tata letak memori artifisial.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Prosedur uji valid: (1) acak urutan simpul Linked List (shuffle) sebelum menguji traversal; (2) lakukan minimal M fase warm-up sebelum timer dimulai; (3) akumulasikan hasil ke variabel volatile / DoNotOptimize(); (4) ukur persentil p50 dan p99.</p>
<h4>Contoh &amp; latihan</h4>
<p>Dalam uji traversal 100.000 simpul Linked List, jika simpul dibuat dalam loop for berurutan, alokator menaruhnya bersebelahan setiap 32 byte sehingga cache miss rendah (~2 ms). Setelah simpul diacak urutannya (menyerupai kondisi server hidup berjam-jam), waktu traversal melonjak menjadi ~14 ms—terbukti 7× lebih lambat! Latihan: Mengapa menguji performa Dynamic Array hanya dengan mengukur waktu rata-rata tanpa melihat latensi maksimum (p99,9) dapat menyembunyikan masalah lonjakan realokasi?</p>
<h4>Batas Cakupan</h4>
<p>Membahas metodologi eksperimen perangkat lunak; penggunaan profiler hardware spesifik seperti perf atau VTune di luar cakupan.</p>
<h4>Keterkaitan</h4>
<p>Menutup Bab 15 dengan alat verifikasi empiris bagi semua klaim kinerja Bab 15.A–D. Sumber: Steven S. Skiena, The Algorithm Design Manual, 3rd Ed. (2020) §3.1.3; Robert Sedgewick &amp; Kevin Wayne, Algorithms, 4th Ed. (2011) §1.4.</p>
<h4>Kesalahan umum</h4>
<p>Membandingkan hasil benchmark mode Debug (-O0) tanpa optimasi kompiler atau lupa mengacak memori Linked List sebelum mengukur cache miss.</p>
</details>
</details>

<details>
<summary><h2>Bab 16: Aplikasi Sistem Nyata: Buffer Editor Teks, Antrean Terbatas, &amp; Pembatas Laju</h2></summary>
<p><strong>Catatan:</strong> Menerapkan struktur data linear pada arsitektur editor teks, pipa grafis, antrean konkuren, dan sistem kontrol lalu lintas.</p>
<details>
<summary><h3>A. Gap Buffer dan Rope Berbasis Array Blok Sederhana untuk Editor Teks</h3></summary>
<p><strong>Catatan:</strong> Menangani penyisipan dan penghapusan karakter ribuan kali per detik di posisi kursor tanpa menggeser seluruh teks.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menjelaskan mekanisme Gap Buffer dan membedakannya dengan Rope blok-array untuk file teks besar.</p>
<h4>Poin bahasan</h4>
<ul><li>Gap Buffer membagi satu array karakter menjadi tiga bagian: [teks kiri][celah kosong (gap)][teks kanan]</li><li>Mengetik di kursor cukup mengisi gap_start++ dalam O(1); menggeser kursor memindahkan karakter melintasi celah</li><li>Untuk file ratusan megabyte, Rope memakai daftar potongan blok array kecil agar penyisipan lokal tidak menyalin seluruh berkas</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Gap Buffer adalah struktur array dinamis dengan satu ruang kosong internal (gap) di lokasi kursor sehingga penyuntingan lokal berjalan dalam O(1).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Invarian: panjang teks = N - (gap_end - gap_start). Sisip karakter c: jika gap penuh, perbesar celah O(n); lalu buf[gap_start++] = c. Hapus mundur (Backspace): gap_start = max(0, gap_start - 1).</p>
<h4>Contoh &amp; latihan</h4>
<p>Buffer berkapasitas 10 menampung kata 'HALO' dengan kursor di indeks 2: ['H','A', _, _, _, _, 'L','O'] (gap_start=2, gap_end=6). Mengetik 'I' dan 'J' langsung mengisi indeks 2 dan 3 dalam O(1) -&gt; ['H','A','I','J', _, _, 'L','O'] tanpa menggeser 'L' dan 'O'. Latihan: Berapa banyak pergeseran karakter jika kursor berpindah dari indeks 1.000 ke indeks 950 pada Gap Buffer?</p>
<h4>Batas Cakupan</h4>
<p>Membahas Gap Buffer dan konsep Rope blok-array linear; Rope berbasis pohon seimbang penuh dibahas di buku struktur pohon.</p>
<h4>Keterkaitan</h4>
<p>Mengadaptasi Dynamic Array Bab 3 dan Chunked Array Bab 11.D untuk penyuntingan teks. Sumber: Steven S. Skiena, The Algorithm Design Manual, 3rd Ed. (2020) §3.1.1; Michael T. Goodrich dkk., Data Structures and Algorithms in Java, 6th Ed. (2014) §7.2.</p>
<h4>Kesalahan umum</h4>
<p>Menggunakan satu array string tanpa gap sehingga setiap ketikan di awal file 10 MB menggeser 10 juta byte.</p>
</details>
<details>
<summary><h3>B. Double Buffering dan Triple Buffering dalam Rendering Grafis dan I/O Disk</h3></summary>
<p><strong>Catatan:</strong> Mencegah tampilan robek (screen tearing) dan kemacetan baca-tulis melalui pertukaran pointer buffer.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menjelaskan siklus pertukaran front/back buffer pada Double dan Triple Buffering.</p>
<h4>Poin bahasan</h4>
<ul><li>Double Buffering memakai dua array frame: front buffer dibaca layar, back buffer digambar GPU, lalu pointer ditukar saat VSync</li><li>Jika GPU terlambat melewati batas VSync, Double Buffering memaksa GPU menunggu satu siklus penuh (penurunan FPS drastis)</li><li>Triple Buffering menambah satu back buffer cadangan sehingga GPU selalu punya buffer bebas untuk dirender</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Multi-Buffering adalah teknik pemisahan buffer baca (konsumen) dan buffer tulis (produsen) memakai N array statik berkapasitas sama yang ditukar kepemilikannya dalam O(1).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pertukaran Double Buffer: swap(front_ptr, back_ptr) hanya menukar dua alamat memori (O(1)), bukan menyalin piksel O(W * H).</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada resolusi 1920 × 1080 RGBA (4 byte/piksel), satu frame berukuran ~8,29 MB. Menyalinnya di CPU membutuhkan ~1 ms per frame. Menukar pointer front_ptr dan back_ptr pada Double Buffering hanya butuh 1 nanodetik. Latihan: Apa kerugian latensi input jika Triple Buffering membiarkan back buffer terisi penuh dua frame lebih awal sebelum VSync?</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada pola antrean 2–3 slot array statik; API driver grafis spesifik seperti Vulkan/DirectX di luar cakupan.</p>
<h4>Keterkaitan</h4>
<p>Merupakan kasus khusus Ring Buffer berkapasitas N = 2 dan N = 3 dari Bab 10. Sumber: Michael T. Goodrich dkk., Data Structures and Algorithms in Java, 6th Ed. (2014) §6.2; Steven S. Skiena, The Algorithm Design Manual, 3rd Ed. (2020) §3.1.1.</p>
<h4>Kesalahan umum</h4>
<p>Menggambar langsung ke front buffer yang sedang dipindai monitor, menyebabkan separuh atas menampilkan frame lama dan separuh bawah frame baru.</p>
</details>
<details>
<summary><h3>C. Bounded Blocking Queue Sederhana sebagai Penyangga Produsen–Konsumen</h3></summary>
<p><strong>Catatan:</strong> Menggabungkan Circular Buffer dengan mekanisme tunggu-bangun untuk menerapkan tekanan balik (backpressure).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu merancang logika Bounded Blocking Queue dengan kondisi not_full dan not_empty.</p>
<h4>Poin bahasan</h4>
<ul><li>Antrean tak terbatas (unbounded) berisiko menghabiskan RAM jika produsen lebih cepat dari konsumen</li><li>Bounded Blocking Queue membatasi kapasitas N di atas Ring Buffer: produsen tidur saat penuh, konsumen tidur saat kosong</li><li>Selalu gunakan loop while (bukan if) saat memeriksa kondisi tunggu untuk menghindari spurious wakeup</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Bounded Blocking Queue adalah antrean FIFO berkapasitas tetap yang memblokir utas pemanggil hingga ruang tersedia (saat enqueue) atau data tersedia (saat dequeue).</p>
<h4>Rumus &amp; prosedur</h4>
<p>put(x): lock(m); while (count == N) wait(not_full, m); buf[tail]=x; tail=(tail+1)%N; count++; signal(not_empty); unlock(m).</p>
<h4>Contoh &amp; latihan</h4>
<p>Jika 4 produsen menghasilkan total 1.000 tugas/detik ke antrean berkapasitas N = 50, sedangkan konsumen memproses 800 tugas/detik, antrean penuh dalam 50 / 200 = 0,25 detik. Setelah itu produsen otomatis melambat mengikuti kecepatan konsumen (backpressure), dan pemakaian RAM terkunci konstan. Latihan: Mengapa pemakaian pernyataan if (count == N) wait(...) alih-alih while (count == N) wait(...) berbahaya pada implementasi blocking queue?</p>
<h4>Batas Cakupan</h4>
<p>Membahas antrean terikat lokal satu proses; antrean terdistribusi lintas jaringan (Kafka/RabbitMQ) di luar cakupan.</p>
<h4>Keterkaitan</h4>
<p>Menambahkan sinkronisasi kondisi pada Circular Buffer Bab 10.A–B. Sumber: Michael T. Goodrich dkk., Data Structures and Algorithms in Java, 6th Ed. (2014) §6.2; Thomas H. Cormen dkk., Introduction to Algorithms, 4th Ed. (2022) §10.1.</p>
<h4>Kesalahan umum</h4>
<p>Menggunakan busy-waiting (while(full){}) yang membakar 100% CPU atau membiarkan antrean tumbuh tanpa batas hingga server kehabisan memori.</p>
</details>
<details>
<summary><h3>D. Sliding-Window Rate Limiter Menggunakan Queue / Deque Berbasis Timestamp</h3></summary>
<p><strong>Catatan:</strong> Membatasi jumlah permintaan API per pengguna dalam rentang waktu T detik terakhir secara akurat.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu mengimplementasikan Sliding Window Log Rate Limiter menggunakan Queue/Deque timestamp.</p>
<h4>Poin bahasan</h4>
<ul><li>Simpan timestamp setiap permintaan yang lolos ke dalam Queue/Deque terurut naik</li><li>Saat permintaan baru tiba pada waktu t_now, buang semua elemen depan dengan timestamp &lt;= t_now - W</li><li>Jika sisa ukuran Deque &lt; batas L, izinkan permintaan dan push_back(t_now); jika &gt;= L, tolak (HTTP 429)</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Sliding-Window Log Rate Limiter adalah pembatas laju tepat yang menggunakan Queue timestamp untuk menghitung jumlah permintaan aktif dalam jendela geser [t_now - W, t_now].</p>
<h4>Rumus &amp; prosedur</h4>
<p>allow(t_now): while !dq.empty() &amp;&amp; dq.front() &lt;= t_now - W: dq.pop_front(); if dq.size() &lt; L: dq.push_back(t_now); return true; return false.</p>
<h4>Contoh &amp; latihan</h4>
<p>Aturan batas L = 3 permintaan per W = 10 detik. Permintaan masuk pada t = 1, 4, 8 -&gt; dq = [1, 4, 8] (semua lolos). Pada t = 10: 1 &gt; 10 - 10 = 0, jadi dq.size() = 3 &gt;= 3 -&gt; ditolak. Pada t = 12: timestamp 1 &lt;= 2 dibuang -&gt; dq = [4, 8], size = 2 &lt; 3 -&gt; lolos dan menjadi [4, 8, 12]. Latihan: Berapakah kompleksitas ruang terburuk per pengguna untuk Sliding Window Log jika batasnya L = 10.000 permintaan per menit?</p>
<h4>Batas Cakupan</h4>
<p>Membahas pembatas laju log jendela geser satu simpul; token bucket terdistribusi berbasis Redis di luar cakupan.</p>
<h4>Keterkaitan</h4>
<p>Mengaplikasikan pola jendela geser Bab 12 dan Queue Bab 9 untuk keandalan layanan web. Sumber: Michael T. Goodrich dkk., Data Structures and Algorithms in Java, 6th Ed. (2014) §6.2; Steven S. Skiena, The Algorithm Design Manual, 3rd Ed. (2020) §3.2.</p>
<h4>Kesalahan umum</h4>
<p>Menggunakan penghitung jendela tetap (fixed window) per menit yang mengizinkan lonjakan 2×L permintaan di perbatasan detik 59 dan detik 01.</p>
</details>
<details>
<summary><h3>E. Manajemen State Undo/Redo Multi-Level Berbasis Dual-Stack atau Circular History</h3></summary>
<p><strong>Catatan:</strong> Merancang riwayat pembatalan dan pengulangan aksi yang konsisten dengan batas memori aman.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu mengimplementasikan mesin Undo/Redo memakai Dual-Stack maupun Bounded Deque.</p>
<h4>Poin bahasan</h4>
<ul><li>Dual-Stack: aksi baru masuk undo_stack dan wajib mengosongkan redo_stack agar cabang sejarah konsisten</li><li>Undo memindahkan puncak undo_stack ke redo_stack; Redo memindahkan sebaliknya dalam O(1)</li><li>Agar riwayat tidak tak terbatas, ganti dasar undo_stack dengan Bounded Deque berkapasitas M (drop-oldest)</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Dual-Stack History Engine adalah pola manajemen riwayat aksi menggunakan dua tumpukan terpisah untuk masa lalu (Undo) dan masa depan yang dibatalkan (Redo).</p>
<h4>Rumus &amp; prosedur</h4>
<p>do(action): undo.push(action); redo.clear(). undo(): if !undo.empty(): a = undo.pop(); redo.push(a); revert(a). redo(): if !redo.empty(): a = redo.pop(); undo.push(a); apply(a).</p>
<h4>Contoh &amp; latihan</h4>
<p>Pengguna mengetik A, B, C -&gt; undo=[A,B,C], redo=[]. Tekan Undo 2× -&gt; undo=[A], redo=[C,B]. Jika pengguna kini melakukan aksi baru D, redo dibersihkan dan undo=[A,D], redo=[] sehingga tidak ada konflik lini masa. Latihan: Mengapa kita harus memakai Deque (bukan Stack standar) jika ingin membatasi riwayat Undo maksimal hanya menyimpan 100 langkah terakhir?</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada pola Dual-Stack dan Bounded Deque untuk riwayat linear; riwayat bercabang (undo tree) di luar cakupan.</p>
<h4>Keterkaitan</h4>
<p>Menutup aplikasi sistem Bab 16 dengan memadukan Stack Bab 8 dan Overwriting/Bounded Deque Bab 10.D &amp; 11. Sumber: Robert Sedgewick &amp; Kevin Wayne, Algorithms, 4th Ed. (2011) §1.3; Michael T. Goodrich dkk., Data Structures and Algorithms in Java, 6th Ed. (2014) §6.1 &amp; §6.3.</p>
<h4>Kesalahan umum</h4>
<p>Lupa mengosongkan redo_stack saat pengguna melakukan aksi baru setelah undo, sehingga tombol Redo memunculkan kembali aksi dari cabang waktu lama.</p>
</details>
</details>

<details>
<summary><h2>Bab 17: Struktur Data Linear Persisten (Immutable) &amp; Berbagi Struktural</h2></summary>
<p><strong>Catatan:</strong> Mempelajari bagaimana struktur linear imutabel mempertahankan versi historisnya secara efisien tanpa menyalin seluruh data.</p>
<details>
<summary><h3>A. Konsep Imutabilitas &amp; Structural Sharing pada Cons-List (Singly Linked List Fungsional)</h3></summary>
<p><strong>Catatan:</strong> Menciptakan versi baru dari sebuah daftar berantai tanpa merusak referensi versi sebelumnya.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menggambarkan berbagi struktural pada Cons-List saat melakukan operasi prepend dan tail.</p>
<h4>Poin bahasan</h4>
<ul><li>Simpul bersifat imutabel (hanya-baca setelah dibuat), sehingga aman dibagikan ke banyak versi sekaligus</li><li>Operasi cons(x, L) membuat 1 simpul baru yang menunjuk ke L yang sudah ada dalam O(1) waktu dan O(1) ruang tambahan</li><li>Operasi tail(L) cukup mengembalikan pointer L.next dalam O(1) tanpa alokasi memori baru</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Structural Sharing adalah teknik di mana versi baru suatu struktur data imutabel merujuk langsung bagian yang tidak berubah dari versi sebelumnya alih-alih menyalinnya.</p>
<h4>Rumus &amp; prosedur</h4>
<p>List v1 = [2, 3]. List v2 = cons(1, v1) -&gt; simpul baru (1) menunjuk langsung ke simpul (2) milik v1. Memori tambahan = 1 simpul O(1); v1 tetap utuh sebagai [2, 3].</p>
<h4>Contoh &amp; latihan</h4>
<p>Misalkan v0 memiliki 1.000.000 simpul. Kita membuat v1 = cons(99, v0) dan v2 = cons(88, v0). Total simpul fisik yang berada di memori bukan 3.000.000, melainkan hanya 1.000.002 simpul—hemat hampir 3× RAM dan selesai dalam nanodetik. Latihan: Mengapa mengubah nilai elemen di ekor daftar pada bahasa fungsional murni tidak memengaruhi versi lama, sedangkan penyisipan di ujung belakang Cons-List tetap memakan O(n)?</p>
<h4>Batas Cakupan</h4>
<p>Membahas struktur persisten parsial dan penuh pada daftar linear; persistent segment tree atau RRB-tree di luar cakupan.</p>
<h4>Keterkaitan</h4>
<p>Mengadaptasi Singly Linked List Bab 4 dengan prinsip keamanan kepemilikan Bab 13.E. Sumber: Robert Sedgewick &amp; Kevin Wayne, Algorithms, 4th Ed. (2011) §1.3; Thomas H. Cormen dkk., Introduction to Algorithms, 4th Ed. (2022) §10.2.</p>
<h4>Kesalahan umum</h4>
<p>Mengira bahwa menyalin seluruh array setiap kali berubah adalah satu-satunya cara membuat struktur data bersifat imutabel.</p>
</details>
<details>
<summary><h3>B. Operasi Kepala O(1) vs. Ekor O(n) pada Persistent Linked List dan Peran Garbage Collector</h3></summary>
<p><strong>Catatan:</strong> Memahami asimetri biaya ujung depan dan belakang serta daur ulang simpul versi lama yang tak lagi dirujuk.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menghitung jumlah simpul baru yang dialokasikan saat memodifikasi elemen ke-k pada Persistent Linked List.</p>
<h4>Poin bahasan</h4>
<ul><li>Akses atau modifikasi di kepala (index 0) hanya menyalin 1 simpul: O(1)</li><li>Modifikasi elemen pada indeks ke-k memaksa penyalinan berantai (path copying) seluruh k + 1 simpul dari kepala hingga posisi k: O(k)</li><li>Simpul versi lama yang tidak lagi dirujuk oleh variabel mana pun otomatis dibersihkan oleh Garbage Collector atau Reference Counting</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Path Copying pada Daftar Linear adalah teknik pembaruan elemen di posisi tengah k pada struktur imutabel dengan menyalin ulang awalan [0..k] dan berbagi akhiran [k+1..n-1].</p>
<h4>Rumus &amp; prosedur</h4>
<p>Mengubah indeks k pada daftar panjang n: alokasi tepat k + 1 simpul baru, lalu arahkan simpul ke-k baru ke node[k+1] versi lama. Biaya waktu dan ruang = O(k).</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada daftar v1 = [10, 20, 30, 40, 50], mengubah indeks 2 (nilai 30 menjadi 99) hanya mengalokasikan 3 simpul baru [10', 20', 99'] yang lalu menunjuk langsung ke simpul [40, 50] milik v1. Dua simpul terakhir tetap dibagi bersama. Latihan: Jika kita melakukan N kali operasi append_back satu per satu pada Persistent Cons-List dari kosong, berapakah total waktu dan jumlah simpul yang terbuat?</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada Cons-List sederhana; teknik Chunked Persistent Vector (bit-partitioned trie) di luar cakupan buku ini.</p>
<h4>Keterkaitan</h4>
<p>Menjelaskan batas efisiensi Bab 17.A dan memotivasi desain Persistent Queue dua-daftar pada Bab 17.C. Sumber: Thomas H. Cormen dkk., Introduction to Algorithms, 4th Ed. (2022) §10.2; Michael T. Goodrich dkk., Data Structures and Algorithms in Java, 6th Ed. (2014) §3.2.</p>
<h4>Kesalahan umum</h4>
<p>Melakukan pembaruan di ujung belakang Cons-List imutabel di dalam loop N kali sehingga kompleksitas membengkak diam-diam menjadi O(n^2).</p>
</details>
<details>
<summary><h3>C. Persistent Stack dan Persistent Queue Menggunakan Dua Daftar (Front &amp; Rear)</h3></summary>
<p><strong>Catatan:</strong> Mewujudkan antrean FIFO imutabel berkinerja amortisasi O(1) dengan membalik daftar belakang secara berkala.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu mensimulasikan operasi enqueue dan dequeue pada Banker's Queue (Dua Daftar Imutabel).</p>
<h4>Poin bahasan</h4>
<ul><li>Persistent Stack identik dengan Cons-List: push = cons(x, S) dan pop = (S.head, S.tail), keduanya O(1) murni</li><li>Persistent Queue menyimpan dua Cons-List: front (untuk dequeue) dan rear (tempat enqueue dalam urutan terbalik)</li><li>Saat front kosong dan dequeue dipanggil, balik seluruh daftar rear menjadi front baru; biaya amortisasi O(1) jika dipakai linear</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Dual-List Persistent Queue (Banker's Queue) ialah antrean imutabel berbasis sepasang Cons-List (front, rear) yang menjaga efisiensi amortisasi dengan membalik rear menjadi front hanya saat front habis.</p>
<h4>Rumus &amp; prosedur</h4>
<p>enqueue(Q, x) := (Q.front, cons(x, Q.rear)). dequeue(Q): jika Q.front kosong, Q' = (reverse(Q.rear), []); lalu kembalikan (Q'.front.head, (Q'.front.tail, Q'.rear)).</p>
<h4>Contoh &amp; latihan</h4>
<p>Mulai dari Q0 = ([], []). Enqueue 1, 2, 3 -&gt; Q3 = ([], [3, 2, 1]). Panggil dequeue(Q3): karena front kosong, reverse([3, 2, 1]) menjadi front = [1, 2, 3], ambil kepala 1, sisa Q4 = ([2, 3], []). Dua dequeue berikutnya langsung O(1) mengambil 2 lalu 3 tanpa membalik apa pun. Latihan: Mengapa efisiensi amortisasi O(1) pada antrean dua-daftar standar dapat rusak menjadi O(n) per panggilan jika seseorang memanggil dequeue(Q3) berkali-kali pada versi Q3 yang sama?</p>
<h4>Batas Cakupan</h4>
<p>Membahas versi dasar amortisasi dua-daftar; Real-Time Queue dengan evaluasi malas (lazy suspension) tingkat lanjut diringkas di Bab 17.D.</p>
<h4>Keterkaitan</h4>
<p>Mengadaptasi Two-Stack Queue Bab 9.D ke paradigma imutabel Bab 17.A–B. Sumber: Robert Sedgewick &amp; Kevin Wayne, Algorithms, 4th Ed. (2011) §1.3; Michael T. Goodrich dkk., Data Structures and Algorithms in Java, 6th Ed. (2014) §6.2.</p>
<h4>Kesalahan umum</h4>
<p>Membalik daftar rear pada setiap panggilan enqueue sehingga biaya setiap sisipan melonjak menjadi O(n).</p>
</details>
<details>
<summary><h3>D. Persistent Deque dan Trade-Off Ruang-Waktu Dibandingkan Versi Mutabel</h3></summary>
<p><strong>Catatan:</strong> Memahami batas kinerja struktur persisten dan kapan kecepatan mutabel tetap tak tergantikan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu membandingkan biaya alokasi heap, lokalitas cache, dan keuntungan keamanan struktur persisten versus mutabel.</p>
<h4>Poin bahasan</h4>
<ul><li>Persistent Deque dapat dibangun dengan dua Cons-List (front, rear) yang menyeimbangkan ulang separuh elemen saat satu sisi kosong</li><li>Trade-off utama: struktur persisten melakukan lebih banyak alokasi simpul kecil dan kalah pada spatial locality dibanding array mutabel</li><li>Keuntungan besar: bebas bug race condition saat dibaca banyak utas bersamaan tanpa memerlukan lock/mutex</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Persistence Overhead adalah selisih biaya alokasi objek dan cache miss pada struktur data imutabel dibandingkan padanan mutabelnya demi mendapatkan keamanan konkurensi dan riwayat versi.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Penyeimbangan ulang Banker's Deque saat front kosong dan rear memiliki panjang m &gt;= 2: split rear menjadi dua bagian berukuran floor(m/2) dan ceil(m/2), balik salah satunya ke front. Biaya amortisasi O(1) untuk penggunaan linear.</p>
<h4>Contoh &amp; latihan</h4>
<p>Jika aplikasi memproses 10 juta operasi push/pop pada satu utas lokal, Circular Array Deque mutabel selesai dalam ~15 ms (hampir nol alokasi). Persistent Cons-Deque menghasilkan jutaan objek simpul sementara dan memicu beban Garbage Collector (~250 ms, &gt;15× lebih lambat), namun memungkinkan pencabangan versi instan O(1). Latihan: Kapan pengembang sebaiknya memilih Persistent Deque imutabel daripada Circular Array Deque mutabel yang jauh lebih cepat?</p>
<h4>Batas Cakupan</h4>
<p>Membahas prinsip keseimbangan dua daftar dan trade-off praktis; finger tree atau catenable deque tingkat lanjut di luar cakupan.</p>
<h4>Keterkaitan</h4>
<p>Membandingkan langsung efisiensi empiris Bab 15 dengan konsep persisten Bab 17.A–C. Sumber: Steven S. Skiena, The Algorithm Design Manual, 3rd Ed. (2020) §3.1.3; Michael T. Goodrich dkk., Data Structures and Algorithms in Java, 6th Ed. (2014) §6.3.</p>
<h4>Kesalahan umum</h4>
<p>Memakai struktur imutabel di dalam loop komputasi numerik ketat (inner loop) yang tidak pernah membutuhkan riwayat versi atau pembacaan paralel.</p>
</details>
<details>
<summary><h3>E. Aplikasi Modern: Manajemen State UI, Time-Travel Debugging, dan Undo Tanpa Salin Penuh</h3></summary>
<p><strong>Catatan:</strong> Melihat penerapan nyata struktur persisten imutabel pada kerangka kerja antarmuka pengguna modern.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menjelaskan bagaimana snapshot riwayat imutabel mempermudah perbandingan perubahan UI dan time-travel debugging.</p>
<h4>Poin bahasan</h4>
<ul><li>Dalam manajemen state modern (misal Redux/Elm), setiap aksi menghasilkan versi state baru dengan structural sharing</li><li>Menyimpan daftar snapshot state historis dalam Array/Stack memungkinkan fitur Time-Travel Debugging instan</li><li>Pengecekan apakah komponen UI perlu dirender ulang cukup membandingkan pointer referensi O(1) (prev === next), bukan deep equals O(n)</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Reference-Check Diffing adalah optimasi pembaruan UI yang mengandalkan fakta imutabilitas bahwa bagian data yang tidak berubah pasti memiliki alamat referensi identik dengan versi sebelumnya.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Deteksi perubahan: jika old_list === new_list (O(1)), lewati render ulang seluruh daftar. Simpan riwayat snapshot dalam array history[0..T] agar perpindahan ke versi ke-t berjalan dalam O(1).</p>
<h4>Contoh &amp; latihan</h4>
<p>Sebuah daftar berisi 5.000 baris tabel UI diubah hanya pada baris ke-1. Dengan struktur persisten dan perbandingan referensi O(1), framework hanya merender ulang 1 komponen baris yang referensinya berubah dan melewati 4.999 baris lainnya tanpa menjalankan loop deep comparison. Latihan: Bagaimana cara membatasi penggunaan memori jika fitur Time-Travel Debugging menyimpan riwayat snapshot state setiap pengguna menekan tombol?</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada pemanfaatan struktur linear imutabel di level aplikasi; detail rendering DOM spesifik framework di luar cakupan.</p>
<h4>Keterkaitan</h4>
<p>Menghubungkan structural equality/reference equality Bab 14.C dan Undo/Redo Bab 16.E ke paradigma imutabel Bab 17. Sumber: Michael T. Goodrich dkk., Data Structures and Algorithms in Java, 6th Ed. (2014) §3.2; Steven S. Skiena, The Algorithm Design Manual, 3rd Ed. (2020) §3.1.2.</p>
<h4>Kesalahan umum</h4>
<p>Memutasi array state secara langsung di tempat (in-place push/splice) pada aplikasi bergaya imutabel sehingga pengecekan old === new keliru menganggap data tidak berubah.</p>
</details>
</details>

<details>
<summary><h2>Bab 18: Pola Pengujian, Kasus Tepi, Pemecahan Masalah, &amp; Rangkuman Buku 01</h2></summary>
<p><strong>Catatan:</strong> Mengonsolidasikan seluruh materi ke dalam daftar uji kasus tepi, teknik invariant testing, pola algoritmik, dan peta keputusan final.</p>
<details>
<summary><h3>A. Daftar Periksa Kasus Tepi (Edge-Case Checklist) Wajib untuk Struktur Data Linear</h3></summary>
<p><strong>Catatan:</strong> Memastikan implementasi Array, Linked List, Stack, Queue, dan Deque kebal terhadap kondisi batas ekstrem.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu memverifikasi implementasi struktur linear terhadap 6 kategori kasus tepi standar sebelum masuk produksi.</p>
<h4>Poin bahasan</h4>
<ul><li>Struktur kosong (N = 0): memanggil pop, peek, delete, atau reverse pada kondisi head == null / size == 0</li><li>Elemen tunggal (N = 1): menghapus satu-satunya elemen wajib memperbarui head DAN tail menjadi null sekaligus</li><li>Dua elemen (N = 2), posisi ujung (indeks 0 dan N - 1), buffer tepat penuh (wrap-around), serta nilai duplikat atau null</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Boundary-Case Verification adalah pengujian sistematis terhadap nilai masukan ekstrem di batas domain (kosong, tunggal, penuh, ujung awal/akhir) tempat bug pointer paling sering bersembunyi.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Matriks uji minimum tiap method M: uji pada state N=0, N=1, N=2, state penuh (capacity == size), serta operasi pada posisi awal, tengah, dan akhir.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada Doubly Linked List, bug klasik sering lolos saat diuji dengan N = 5, tetapi langsung crash ketika N = 1: saat remove_last() dipanggil, kode menulis tail = tail-&gt;prev; tail-&gt;next = null; tanpa mengecek apakah tail baru bernilai null (NullPointerException). Latihan: Sebutkan 3 hal yang wajib dicek pada state internal Circular Array Deque tepat setelah elemen terakhir dihapus sehingga size menjadi 0!</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada kasus tepi struktur linear Buku 01; pengujian konkurensi formal model checking di luar cakupan.</p>
<h4>Keterkaitan</h4>
<p>Mengumpulkan seluruh peringatan kesalahan umum dari Bab 2–17 ke dalam satu prosedur verifikasi praktis. Sumber: Steven S. Skiena, The Algorithm Design Manual, 3rd Ed. (2020) §3.1.2; Michael T. Goodrich dkk., Data Structures and Algorithms in Java, 6th Ed. (2014) §3.2–3.4.</p>
<h4>Kesalahan umum</h4>
<p>Hanya menguji struktur data dengan contoh kasus normal berisi 4–5 elemen di tengah daftar dan melewatkan kasus N = 0 atau N = 1.</p>
</details>
<details>
<summary><h3>B. Pengujian Berbasis Invarian &amp; Property-Based Testing terhadap Model Referensi</h3></summary>
<p><strong>Catatan:</strong> Membuktikan kebenaran implementasi struktur data kompleks melalui ribuan operasi acak otomatis.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menulis fungsi check_invariants() dan oracle differential testing untuk memvalidasi struktur linear.</p>
<h4>Poin bahasan</h4>
<ul><li>check_invariants() memverifikasi integritas internal: tidak ada siklus tak terduga, jumlah node == size, dan relasi prev-&gt;next simetris</li><li>Differential (Oracle) Testing: jalankan urutan acak push/pop/insert/delete pada struktur baru dan bandingkan tiap output terhadap array sederhana (oracle)</li><li>Jika terjadi kegagalan pada 5.000 langkah acak, kecilkan (shrink) skenario hingga tersisa urutan minimal 3–5 operasi pemicu bug</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Invariant &amp; Differential Testing adalah metode verifikasi otomatis yang menyandingkan struktur data teroptimasi melawan model referensi sederhana di bawah ribuan urutan mutasi acak.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk setiap langkah i = 1..10.000: pilih operasi acak op; terapkan pada Sut (struktur uji) dan Ref (list bawaan); pastikan keluaran sama, check_invariants(Sut) == true, dan equals(Sut, Ref) == true.</p>
<h4>Contoh &amp; latihan</h4>
<p>Saat menguji Circular Array Deque dengan resize otomatis, sebuah bug off-by-one hanya muncul ketika 3× push_front diikuti 4× push_back lalu 1× resize. Differential testing 10.000 operasi acak menemukan perbedaan nilai peek_front() antara Deque uji dan Python list oracle dalam waktu kurang dari 0,2 detik. Latihan: Tuliskan 4 syarat invarian yang harus selalu bernilai benar pada fungsi check_invariants() milik Doubly Linked List dengan sentinel head dan tail!</p>
<h4>Batas Cakupan</h4>
<p>Membahas pengujian unit dan property-based tingkat pengembang; pembuktian formal menggunakan Coq/Isabelle di luar cakupan.</p>
<h4>Keterkaitan</h4>
<p>Memanfaatkan deteksi siklus Bab 4.E dan kesetaraan struktural Bab 14.C untuk memvalidasi seluruh implementasi Bab 3–12. Sumber: Robert Sedgewick &amp; Kevin Wayne, Algorithms, 4th Ed. (2011) §1.3; Michael T. Goodrich dkk., Data Structures and Algorithms in Java, 6th Ed. (2014) §6.3.</p>
<h4>Kesalahan umum</h4>
<p>Hanya menulis 3–4 unit test statis buatan tangan yang sering melewatkan interaksi halus antara operasi wrap-around dan resize.</p>
</details>
<details>
<summary><h3>C. Pola Gabung, Pisah, dan Partisi (Merge, Split, &amp; Partition) pada Linked List</h3></summary>
<p><strong>Catatan:</strong> Menguasai manipulasi pointer tingkat menengah untuk menyusun ulang daftar berantai dalam O(1) ruang tambahan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menggabungkan dua daftar terurut, membelah daftar menjadi dua di tengah, dan mempartisi daftar terhadap pivot.</p>
<h4>Poin bahasan</h4>
<ul><li>Merge dua daftar terurut: gunakan node dummy agar ujung kepala tidak perlu kasus khusus, sambungkan pointer terkecil dalam O(n + m)</li><li>Split di tengah: pakai teknik Fast-Slow pointer Bab 4.E (fast maju 2 langkah, slow maju 1 langkah), lalu putus tautan slow-&gt;next</li><li>Partition terhadap nilai pivot x: kumpulkan simpul &lt; x ke daftar kecil dan &gt;= x ke daftar besar, lalu sambungkan ekor kecil ke kepala besar</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Pointer-Rewiring Partition adalah teknik penataan ulang elemen Linked List di tempat tanpa mengalokasikan simpul baru maupun menyalin nilai payload.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Merge(L1, L2): tail = &amp;dummy; selama L1 &amp;&amp; L2: ambil nilai lebih kecil, sambung ke tail-&gt;next, majukan pointer terkait; sambungkan sisa daftar yang belum habis. Ruang ekstra = O(1).</p>
<h4>Contoh &amp; latihan</h4>
<p>Mempartisi daftar [3 -&gt; 5 -&gt; 8 -&gt; 5 -&gt; 10 -&gt; 2 -&gt; 1] terhadap pivot x = 5: daftar kecil merangkai [3 -&gt; 2 -&gt; 1], daftar besar merangkai [5 -&gt; 8 -&gt; 5 -&gt; 10]. Setelah ekor daftar kecil (1) disambung ke kepala daftar besar (5) dan ekor besar (10) di-null-kan, hasilnya [3 -&gt; 2 -&gt; 1 -&gt; 5 -&gt; 8 -&gt; 5 -&gt; 10] dengan nol alokasi simpul baru. Latihan: Mengapa saat mengimplementasikan Partition dengan dua daftar sementara (small dan large), kita wajib mengatur large_tail-&gt;next = NULL di akhir proses?</p>
<h4>Batas Cakupan</h4>
<p>Membahas operasi dasar gabung, pisah, dan partisi; algoritma Merge Sort penuh pada Linked List dibahas pada buku pengurutan.</p>
<h4>Keterkaitan</h4>
<p>Menggabungkan teknik Sentinel Bab 5.B dan Fast-Slow Pointer Bab 4.E. Sumber: Thomas H. Cormen dkk., Introduction to Algorithms, 4th Ed. (2022) §10.2; Steven S. Skiena, The Algorithm Design Manual, 3rd Ed. (2020) §3.1.2.</p>
<h4>Kesalahan umum</h4>
<p>Lupa memutus tautan next pada ujung akhir daftar hasil partisi sehingga simpul terakhir masih menunjuk kembali ke simpul sebelumnya dan membentuk siklus tak hingga.</p>
</details>
<details>
<summary><h3>D. Merancang Struktur Data Gabungan O(1): Min-Stack, Max-Queue, dan AllOne</h3></summary>
<p><strong>Catatan:</strong> Mengombinasikan beberapa struktur linear sederhana untuk memenuhi kendala kompleksitas O(1) multi-operasi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu merancang Max-Queue O(1) amortisasi menggunakan gabungan Queue dan Monotonic Decreasing Deque.</p>
<h4>Poin bahasan</h4>
<ul><li>Banyak masalah desain sistem menuntut lebih dari satu jaminan O(1) secara bersamaan (misal push, pop, dan get_max)</li><li>Max-Queue: simpan semua elemen di Queue utama, dan simpan kandidat maksimum di Monotonic Decreasing Deque pendukung</li><li>Saat dequeue(), jika elemen yang keluar sama dengan max_dq.front(), keluarkan juga dari max_dq</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Composite Linear Structure adalah penggabungan sinkron antara dua atau lebih struktur data linear dasar agar setiap operasi utama dan kueri agregat berjalan dalam O(1).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Max-Queue: push(x): q.push(x); while !mdq.empty() &amp;&amp; mdq.back() &lt; x: mdq.pop_back(); mdq.push_back(x). pop(): v = q.pop(); if v == mdq.front(): mdq.pop_front(); return v. max(): return mdq.front().</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada Max-Queue: push(5) -&gt; q=[5], mdq=[5]. push(1) -&gt; q=[5,1], mdq=[5,1]. push(3) -&gt; q=[5,1,3], mdq=[5,3] (1 dibuang). Nilai max() = 5. Saat pop() mengeluarkan 5, mdq.front()==5 ikut keluar sehingga max() langsung menjadi 3 dalam O(1). Latihan: Mengapa pada kondisi mdq.back() &lt; x di Max-Queue kita harus memakai tanda &lt; (ketat) dan bukan &lt;= jika ada elemen bernilai sama yang masuk berurutan?</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada komposisi struktur linear murni; struktur gabungan dengan Hash Table (seperti LRU Cache penuh atau AllOne lengkap) dijelaskan lebih lanjut di Buku 02.</p>
<h4>Keterkaitan</h4>
<p>Mengintegrasikan Min-Stack Bab 8.E, Queue Bab 9, dan Monotonic Deque Bab 12.A–B. Sumber: Michael T. Goodrich dkk., Data Structures and Algorithms in Java, 6th Ed. (2014) §6.1–6.3; Thomas H. Cormen dkk., Introduction to Algorithms, 4th Ed. (2022) §10.1.</p>
<h4>Kesalahan umum</h4>
<p>Membuang elemen bernilai sama dari Monotonic Deque saat push sehingga ketika salah satunya keluar lewat pop(), elemen duplikat sisanya tidak lagi tercatat sebagai maksimum.</p>
</details>
<details>
<summary><h3>E. Peta Keputusan Final &amp; Transisi Menuju Buku 02 (Hash Table, Set, &amp; Dictionary)</h3></summary>
<p><strong>Catatan:</strong> Merangkum seluruh kekuatan dan batas struktur data linear sekaligus membuka jalan menuju akses berbasis kunci.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu memilih struktur data linear yang tepat dari keseluruhan Buku 01 dan mengenali kapan pencarian O(n) menuntut Hash Table.</p>
<h4>Poin bahasan</h4>
<ul><li>Butuh akses indeks acak O(1) &amp; traversal tercepat -&gt; Dynamic Array (std::vector / ArrayList / list)</li><li>Butuh antrean ukuran tetap berlatensi rendah / lock-free -&gt; Circular Buffer (Ring Buffer) atau Deque sirkular</li><li>Butuh sisip/hapus O(1) berbekal pointer simpul stabil -&gt; Doubly Linked List; butuh pencarian nilai/kunci O(1) -&gt; lanjut ke Buku 02 (Hash Table)</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Linear-to-Associative Boundary adalah batas kemampuan struktur linear di mana pengindeksan hanya memakai posisi urutan (0..n-1) sehingga pencarian berdasarkan nilai tetap membutuhkan O(n).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Matriks ringkas Buku 01: Array (indeks O(1), sisip tengah O(n)); Linked List (sisip berbekal pointer O(1), indeks O(n)); Stack/Queue/Deque (ujung O(1), tanpa pencarian tengah).</p>
<h4>Contoh &amp; latihan</h4>
<p>Jika daftar pelanggan berisi 1.000.000 rekaman disimpan dalam Dynamic Array atau Linked List tak terurut, mencari ID 'USR-88412' membutuhkan rata-rata 500.000 perbandingan (~2–25 ms). Dengan memetakan kunci ID melalui Hash Table (Buku 02), pencarian turun menjadi ~1–2 akses memori (&lt; 100 nanodetik). Latihan: Untuk masing-masing skenario berikut, tentukan apakah cukup memakai struktur Buku 01 atau harus beralih ke Buku 02: (1) riwayat 50 halaman browser terakhir; (2) kamus 500.000 kata beserta definisinya!</p>
<h4>Batas Cakupan</h4>
<p>Menutup seluruh rangkaian 18 bab Buku 01 (Array, Linked List, dan Deque) dan mengarahkan ke Buku 02 dalam rumpun Struktur Data.</p>
<h4>Keterkaitan</h4>
<p>Merangkum Bab 1–18 Buku 01 dan menjadi jembatan langsung ke Buku 02 (Hash Table, Set, dan Dictionary) serta Buku 03 (Heap). Sumber: Steven S. Skiena, The Algorithm Design Manual, 3rd Ed. (2020) §3.1.3; Thomas H. Cormen dkk., Introduction to Algorithms, 4th Ed. (2022) §10.1–10.2.</p>
<h4>Kesalahan umum</h4>
<p>Memaksakan pencarian linear O(n) di dalam Array atau Linked List untuk operasi lookup ribuan kali per detik padahal masalah tersebut menuntut struktur asosiatif O(1).</p>
</details>
</details>
