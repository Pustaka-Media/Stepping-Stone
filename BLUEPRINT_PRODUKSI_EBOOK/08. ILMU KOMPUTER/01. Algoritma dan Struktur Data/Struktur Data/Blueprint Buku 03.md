<h1>Hash Table: Fungsi Hash dan Collision</h1>

<h2>Daftar Bab Buku 03</h2>

<p><strong>Batas Cakupan:</strong> Hash table (fungsi hash, collision: chaining, open addressing; load factor, rehash); aplikasi (dictionary, cache, database index); aplikasi di industri (Redis, Memcached). TIDAK membahas tree (dibahas di Buku 04)</p>

<details>
<summary><h2>Bab 1: Peta Konsep Hash Table, Direct-Address Table, dan Masalah Pencarian O(1)</h2></summary>
<p><strong>Catatan:</strong> Bab 1 meletakkan landasan teoretis Hash Table dari masalah pencarian lambat pada array, keterbatasan Direct-Address Table, pemetaan fungsi hash h(k), asumsi Simple Uniform Hashing, hingga batas cakupan terhadap Buku 01–02 dan Buku 04.</p>
<details>
<summary><h3>A. Batasan Pencarian Linear dan Biner vs. Kebutuhan Akses O(1)</h3></summary>
<p><strong>Catatan:</strong> Membandingkan biaya pencarian O(n) dan O(log n) dengan target akses rata-rata O(1) berbasis kunci.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Memotivasi struktur data asosiatif yang mengakses nilai langsung dari kunci tanpa memindai atau mengurutkan ulang seluruh elemen.</p>
<h4>Poin bahasan</h4>
<ul><li>Pencarian linear Θ(n) pada array tak terurut dari Buku 01.</li><li>Pencarian biner O(log n) yang menuntut array tetap terurut sehingga penyisipan tetap Θ(n).</li><li>Gagasan kunci-ke-alamat untuk mencapai rata-rata O(1) pada insert, search, dan delete.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Kamus dinamis menyimpan himpunan pasangan (k, v) dari semesta kunci U yang mendukung operasi lookup(k), insert(k, v), dan delete(k).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Perbandingan langkah terburuk: Linear = n, Binary Search = ⌈log₂(n + 1)⌉, Target Hash Table = O(1) rata-rata.</p>
<h4>Contoh &amp; latihan</h4>
<p>Untuk n = 1.000.000 entri, pencarian linear memeriksa rata-rata 500.000 elemen, binary search membutuhkan ≈ 20 perbandingan (ditambah pergeseran hingga 10⁶ elemen saat insert di array statis), sedangkan Hash Table cukup ~1–2 akses memori rata-rata. Latihan: Hitung rasio jumlah perbandingan antara binary search dan Hash Table (asumsi 1,5 akses) saat n = 2²⁴.</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada pencarian kunci tunggal (point lookup); pengurutan dan pencarian rentang berada di luar cakupan.</p>
<h4>Keterkaitan</h4>
<p>Melanjutkan analisis array dasar Buku 01 dan menjadi pemicu konstruksi Direct-Address Table di Subbab 1.B. Sumber: Thomas H. Cormen dkk., Introduction to Algorithms, 4th Ed. (2022), §11.1; Robert Sedgewick &amp; Kevin Wayne, Algorithms, 4th Ed. (2011), §3.4.</p>
<h4>Kesalahan umum</h4>
<p>Memakai array terurut dan binary search untuk data yang sering mengalami penyisipan acak sehingga kompleksitas tulis jatuh ke Θ(n²).</p>
</details>
<details>
<summary><h3>B. Direct-Address Table: Konsep, Kompleksitas O(1), dan Pemborosan Ruang</h3></summary>
<p><strong>Catatan:</strong> Menggunakan kunci bilangan bulat langsung sebagai indeks array sebelum memperkenalkan kompresi hash.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Memahami kondisi ideal saat Direct-Address Table bekerja dalam O(1) terburuk dan kapan ukurannya meledak.</p>
<h4>Poin bahasan</h4>
<ul><li>Pemetaan langsung T[k] untuk semesta kunci kecil U = {0, 1, ..., |U| − 1}.</li><li>Operasi search, insert, dan delete berjalan O(1) deterministik tanpa collision.</li><li>Pemborosan ruang Θ(|U|) ketika jumlah kunci aktif n ≪ |U|.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Direct-Address Table T[0..|U|−1] menyimpan elemen berkunci k tepat di slot T[k] (atau NIL jika kosong).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Waktu terburuk semua operasi = Θ(1); penggunaan ruang = Θ(|U|), efisiensi isi = n / |U|.</p>
<h4>Contoh &amp; latihan</h4>
<p>Misalkan U adalah nomor induk 9 digit (|U| = 10⁹), tetapi mahasiswa aktif hanya n = 5.000. Direct-Address Table membutuhkan 10⁹ × 8 byte = 8 GB RAM untuk menyimpan 5.000 pointer (40 KB data aktual)—utilisasi hanya 0,0005%. Latihan: Hitung ukuran memori array 8-byte pointer jika semesta kunci adalah port TCP (0..65.535) dan tentukan apakah Direct-Address Table layak.</p>
<h4>Batas Cakupan</h4>
<p>Terbatas pada semesta kunci integer non-negatif berukuran kecil.</p>
<h4>Keterkaitan</h4>
<p>Menjawab kebutuhan O(1) Subbab 1.A sekaligus memotivasi fungsi kompresi hash di Subbab 1.C. Sumber: Thomas H. Cormen dkk., Introduction to Algorithms, 4th Ed. (2022), §11.1; Michael T. Goodrich dkk., Data Structures and Algorithms in Java, 6th Ed. (2014), §10.2.</p>
<h4>Kesalahan umum</h4>
<p>Mengalokasikan array langsung sebesar nilai kunci maksimum (misal ID transaksi 64-bit) hingga memicu Out-Of-Memory seketika.</p>
</details>
<details>
<summary><h3>C. Pemetaan Kunci Semesta ke Indeks Tabel via Fungsi Hash h(k)</h3></summary>
<p><strong>Catatan:</strong> Menyusutkan semesta kunci raksasa U ke tabel T berukuran m yang sebanding dengan jumlah kunci aktif n.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mendefinisikan fungsi hash h : U → {0, 1, ..., m − 1} dan menjelaskan mengapa collision tak terhindarkan.</p>
<h4>Poin bahasan</h4>
<ul><li>Kompresi ruang dari |U| ke ukuran tabel m = Θ(n).</li><li>Prinsip Sarang Merpati: karena |U| &gt; m, pasti ada k₁ ≠ k₂ dengan h(k₁) = h(k₂).</li><li>Pemisahan dua tahap hashing: hash code (konversi ke integer) dan compression function (mod m).</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Fungsi hash h memetakan kunci k ∈ U ke slot indeks h(k) ∈ {0, 1, ..., m − 1}; kejadian h(k₁) = h(k₂) untuk k₁ ≠ k₂ disebut collision.</p>
<h4>Rumus &amp; prosedur</h4>
<p>h(k) = compress(hash_code(k), m), dengan ukuran memori tabel Θ(m) alih-alih Θ(|U|).</p>
<h4>Contoh &amp; latihan</h4>
<p>Untuk n = 5.000 mahasiswa (|U| = 10⁹), kita pilih m = 10.007 slot (80 KB untuk pointer 8 byte), menghemat memori 100.000× dibanding 8 GB pada Direct-Address Table. Namun, rata-rata hampir 100.000 kunci teoretis berbagi setiap slot. Latihan: Jelaskan mengapa fungsi hash tidak dapat dibuat tanpa collision sama sekali jika |U| = 2³² dan m = 1.000.</p>
<h4>Batas Cakupan</h4>
<p>Membahas konsep pemetaan hash secara umum; algoritma fungsi hash spesifik dibahas di Bab 2.</p>
<h4>Keterkaitan</h4>
<p>Menyelesaikan masalah ruang Subbab 1.B dan mengantar ke analisis probabilistik collision di Subbab 1.D. Sumber: Thomas H. Cormen dkk., Introduction to Algorithms, 4th Ed. (2022), §11.2; Michael T. Goodrich dkk., Data Structures and Algorithms in Java, 6th Ed. (2014), §10.2.1.</p>
<h4>Kesalahan umum</h4>
<p>Mengira fungsi hash yang bagus bisa menghilangkan collision 100% pada kunci dinamis yang tak diketahui sebelumnya.</p>
</details>
<details>
<summary><h3>D. Asumsi Simple Uniform Hashing (SUHA) dan Paradoks Ulang Tahun</h3></summary>
<p><strong>Catatan:</strong> Mengukur probabilitas terjadinya collision pertama menggunakan model probabilitas seragam.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Memahami asumsi Simple Uniform Hashing (SUHA) dan menghitung ambang paradoks ulang tahun pada ukuran tabel m.</p>
<h4>Poin bahasan</h4>
<ul><li>Definisi SUHA: setiap kunci berpeluang sama 1/m jatuh ke slot mana pun secara independen.</li><li>Mengapa collision muncul jauh lebih cepat daripada intuisi manusia (Birthday Paradox).</li><li>Hubungan √m sebagai skala kemunculan tabrakan pertama.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Di bawah SUHA, untuk setiap kunci k dan slot j ∈ {0..m−1}, peluang P(h(k) = j) = 1/m secara independen.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Peluang tidak ada collision untuk n kunci berbeda: P_no_coll ≈ exp(−n(n − 1) / (2m)). Peluang collision &gt;= 50% tercapai saat n ≈ 1,177√m.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada tabel berukuran m = 365 slot, untuk mencapai peluang collision &gt;= 50% hanya dibutuhkan n = 23 kunci (bukan 183!), karena 23 × 22 / (2 × 365) = 0,693 ≈ ln 2. Jika m = 10.000 slot, collision pertama berpeluang &gt; 50% sudah muncul saat baru ada n ≈ 118 kunci. Latihan: Hitung perkiraan jumlah kunci n hingga peluang collision mencapai 50% pada tabel hash berkapasitas m = 1.000.000.</p>
<h4>Batas Cakupan</h4>
<p>Model probabilistik SUHA untuk analisis teoretis; fungsi hash kriptografis dibahas di konteks keamanan terpisah.</p>
<h4>Keterkaitan</h4>
<p>Menjelaskan perilaku statistik fungsi hash dari Subbab 1.C dan mempertegas peta seri di Subbab 1.E. Sumber: Thomas H. Cormen dkk., Introduction to Algorithms, 4th Ed. (2022), §11.2; Donald E. Knuth, TAOCP Vol. 3, 2nd Ed. (1998), §6.4.</p>
<h4>Kesalahan umum</h4>
<p>Merancang struktur tabel tanpa mekanisme resolusi collision karena mengira tabel 10.000 slot aman untuk 100 item.</p>
</details>
<details>
<summary><h3>E. Peta Cakupan Buku 03: Batas terhadap Buku 01–02 dan Buku 04 (Tree)</h3></summary>
<p><strong>Catatan:</strong> Menetapkan garis batas kurikulum Buku 03 terhadap struktur dasar sebelumnya dan struktur pohon berikutnya.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menjelaskan materi apa saja yang dibahas tuntas di Buku 03 dan materi apa yang ditunda ke Buku 04.</p>
<h4>Poin bahasan</h4>
<ul><li>Prasyarat dari Buku 01–02: array dinamis, linked list, dan konsep caching/queue.</li><li>Inti Buku 03: fungsi hash, collision (chaining &amp; open addressing), load factor, rehash, aplikasi DB/cache, Redis &amp; Memcached.</li><li>Batas tegas: TIDAK membahas struktur Tree (BST, AVL, Red-Black, B-Tree), termasuk treeification bucket yang menjadi materi Buku 04.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Buku 03 memfokuskan seluruh 18 bab pada pemetaan kunci tak terurut berbasis hash; operasi rentang berbasis pohon berada di Buku 04.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Kompleksitas target Buku 03: O(1) rata-rata untuk pencarian titik (exact match), bukan O(log n) pencarian rentang [L, R].</p>
<h4>Contoh &amp; latihan</h4>
<p>Mencari key = 'user_42' lebih cepat di Hash Table (O(1) rata-rata, ~1–2 probe) daripada B-Tree/BST (O(log n), ~20 langkah untuk 10⁶ data). Namun, mencari semua kunci antara 'user_40' sampai 'user_90' memakan Θ(m + n) di Hash Table, sementara BST/B-Tree (Buku 04) melakukannya dalam O(log n + k). Latihan: Sebutkan dua kasus kueri yang wajib diserahkan ke Buku 04 (Tree) dan dua kasus yang ideal di Buku 03 (Hash Table).</p>
<h4>Batas Cakupan</h4>
<p>Penegasan batas seri: Buku 03 tidak membahas algoritma Tree apa pun.</p>
<h4>Keterkaitan</h4>
<p>Menutup Bab 1 dengan menegaskan posisi Buku 03 sebelum mendalami anatomi fungsi hash klasik di Bab 2. Sumber: Thomas H. Cormen dkk., Introduction to Algorithms, 4th Ed. (2022), §11.1–§11.5; Martin Kleppmann, Designing Data-Intensive Applications (2017), Bab 3.</p>
<h4>Kesalahan umum</h4>
<p>Memaksakan Hash Table untuk kueri rentang tanggal/harga (BETWEEN L AND R) atau menjejalkan algoritma Red-Black Tree ke dalam pembahasan dasar Hash Table.</p>
</details>
</details>

<details>
<summary><h2>Bab 2: Anatomi Fungsi Hash Klasik: Division, Multiplication, dan Rolling Hash</h2></summary>
<p><strong>Catatan:</strong> Bab 2 membedah teknik matematis pembuatan fungsi hash yang cepat dan merata: syarat dasar fungsi hash, metode pembagian modulo, metode perkalian Knuth, bit-mixing, serta polynomial rolling hash untuk string.</p>
<details>
<summary><h3>A. Syarat Fungsi Hash yang Baik: Determinisme, Seragam, dan Cepat</h3></summary>
<p><strong>Catatan:</strong> Menetapkan tiga pilar desain fungsi hash agar kinerja tabel tidak jatuh ke O(n).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Merumuskan sifat wajib fungsi hash non-kriptografis dan membedakannya dari fungsi hash kriptografis.</p>
<h4>Poin bahasan</h4>
<ul><li>Determinisme mutlak: jika k₁ == k₂ maka wajib h(k₁) == h(k₂) sepanjang masa hidup tabel.</li><li>Distribusi seragam (uniformity): perubahan 1 bit input mengubah banyak bit keluaran.</li><li>Efisiensi O(1) per kata memori: tidak memakai operasi berat seperti SHA-256 untuk Hash Map internal.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Fungsi hash yang baik meminimalkan varian beban bucket E[n_j²] sambil mempertahankan waktu komputasi T_hash dalam hitungan nanodetik.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Total waktu akses T_lookup ≈ T_hash + α · T_compare; jika T_hash terlalu lambat (~200 ns), ia mengalahkan manfaat lookup O(1) (~10 ns).</p>
<h4>Contoh &amp; latihan</h4>
<p>Memproses 1 juta lookup string 32 byte memakai FNV/xxHash (~5 ns/key) hanya memakan 5 ms untuk hashing, sedangkan SHA-256 (~250 ns/key) memakan 250 ms—50× lebih lambat hanya di tahap komputasi hash. Latihan: Jelaskan mengapa fungsi hash tidak boleh bergantung pada alamat memori objek jika objek bisa dipindahkan oleh Garbage Collector.</p>
<h4>Batas Cakupan</h4>
<p>Kriteria fungsi hash non-kriptografis untuk struktur data memori.</p>
<h4>Keterkaitan</h4>
<p>Menjadi kriteria desain sebelum mempelajari implementasi Division Method di Subbab 2.B. Sumber: Robert Sedgewick &amp; Kevin Wayne, Algorithms, 4th Ed. (2011), §3.4; Michael T. Goodrich dkk., Data Structures and Algorithms in Java, 6th Ed. (2014), §10.2.1.</p>
<h4>Kesalahan umum</h4>
<p>Memakai fungsi rand() di dalam fungsi hash (melanggar determinisme) atau memakai SHA-256 untuk Hash Map RAM berkecepatan tinggi.</p>
</details>
<details>
<summary><h3>B. Metode Pembagian (Division Method): h(k) = k mod m dan Pemilihan m Prima</h3></summary>
<p><strong>Catatan:</strong> Mengompresi kunci integer memakai operasi sisa bagi dan menghindari jebakan basis kelipatan pangkat dua.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menjelaskan rumus division method serta syarat matematis pemilihan ukuran tabel m agar distribusi tidak timpang.</p>
<h4>Poin bahasan</h4>
<ul><li>Rumus dasar h(k) = k mod m yang cepat dan mudah diimplementasikan.</li><li>Bahaya memilih m = 2^p: hanya p bit terendah kunci yang menentukan indeks sehingga pola bit atas terabaikan.</li><li>Aturan praktis: pilih m bilangan prima yang tidak dekat dengan pangkat dua atau pangkat sepuluh.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Metode pembagian memetakan bilangan bulat tak negatif k ke slot {0..m−1} lewat h(k) = k mod m.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Jika m = 2^p, maka k mod 2^p identik dengan k &amp; (2^p − 1); seluruh bit di atas posisi p diabaikan.</p>
<h4>Contoh &amp; latihan</h4>
<p>Misalkan himpunan kunci adalah alamat memori kelipatan 8 byte: k ∈ {1000, 1008, 1016, 1024, 1032}. Jika m = 16 (pangkat dua), seluruh kunci hanya jatuh ke indeks 0 dan 8—14 slot kosong dan 50% tabrakan! Jika m = 13 (prima), hasilnya adalah 12, 7, 2, 10, 5—tersebar merata ke 5 slot berbeda. Latihan: Hitung indeks untuk kunci {16, 32, 48, 64, 80} jika m = 16 vs m = 17.</p>
<h4>Batas Cakupan</h4>
<p>Kompresi modulo untuk kunci bilangan bulat tak negatif.</p>
<h4>Keterkaitan</h4>
<p>Mewujudkan fungsi kompresi pertama dari Subbab 2.A dan dibandingkan dengan metode perkalian di Subbab 2.C. Sumber: Thomas H. Cormen dkk., Introduction to Algorithms, 4th Ed. (2022), §11.3; Donald E. Knuth, TAOCP Vol. 3, 2nd Ed. (1998), §6.4.</p>
<h4>Kesalahan umum</h4>
<p>Memilih m = 2^p tanpa pengacakan bit sebelumnya ketika kunci berasal dari pointer yang ter-align 8 atau 16 byte.</p>
</details>
<details>
<summary><h3>C. Metode Perkalian Knuth: h(k) = ⌊m(kA mod 1)⌋ dan Rasio Emas</h3></summary>
<p><strong>Catatan:</strong> Menghilangkan ketergantungan pada ukuran tabel prima m dengan memanfaatkan konstanta irasional A.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menurunkan rumus multiplication method Knuth beserta varian integer bit-shift cepat untuk m = 2^p.</p>
<h4>Poin bahasan</h4>
<ul><li>Dua langkah perkalian: ambil bagian pecahan (kA mod 1), lalu kalikan dengan m dan ambil floor.</li><li>Rekomendasi Knuth untuk A ≈ (√5 − 1) / 2 ≈ 0,6180339887 (konjugat rasio emas).</li><li>Versi integer cepat pada mesin w-bit (Fibonacci Hashing): (k × s) &gt;&gt; (w − p) untuk m = 2^p.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Metode perkalian mengalikan kunci k dengan konstanta A (0 &lt; A &lt; 1), mengekstrak pecahan kA − ⌊kA⌋, lalu memetakannya ke 0..m−1.</p>
<h4>Rumus &amp; prosedur</h4>
<p>h(k) = ⌊m · (kA mod 1)⌋. Dalam aritmetika integer 32-bit dengan m = 2^p: s = 2.654.435.769, h(k) = ((k · s) mod 2³²) &gt;&gt; (32 − p).</p>
<h4>Contoh &amp; latihan</h4>
<p>Untuk k = 123456, m = 16 (p = 4), dan A = 0,6180339887: kA = 76.299,99512...; bagian pecahan = 0,99512...; dikalikan m = 16 menjadi 15,9219 -&gt; floor = 15. Untuk k = 123457, bagian pecahannya bergeser menjadi (0,99512 + 0,61803) mod 1 = 0,61315 -&gt; ⌊16 × 0,61315⌋ = 9. Latihan: Hitung h(10) dan h(11) dengan m = 8 dan A = 0,618034.</p>
<h4>Batas Cakupan</h4>
<p>Metode perkalian untuk tabel berukuran bebas (khususnya m = 2^p).</p>
<h4>Keterkaitan</h4>
<p>Mengatasi kelemahan m = 2^p pada Subbab 2.B dan berlanjut ke teknik bit-mixing modern di Subbab 2.D. Sumber: Thomas H. Cormen dkk., Introduction to Algorithms, 4th Ed. (2022), §11.3; Donald E. Knuth, TAOCP Vol. 3, 2nd Ed. (1998), §6.4.</p>
<h4>Kesalahan umum</h4>
<p>Memakai konstanta A = 0,5 atau pecahan sederhana biner yang justru hanya menggeser bit tanpa mencampur pola.</p>
</details>
<details>
<summary><h3>D. Teknik Bitwise, Folding, dan Bit-Mixing (Shift-XOR-Multiply)</h3></summary>
<p><strong>Catatan:</strong> Menggabungkan seluruh bit kunci berukuran besar agar perubahan satu bit memengaruhi bit terendah hasil hash.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menerapkan teknik folding dan bit-mixing (seperti SplitMix/Murmur finalizer) sebelum operasi modulo atau bitmask.</p>
<h4>Poin bahasan</h4>
<ul><li>Teknik folding: memecah kunci panjang menjadi potongan dan menggabungkannya.</li><li>Kelemahan XOR murni: sifat komutatif (A ^ B == B ^ A) membuat urutan komponen hilang.</li><li>Bit-mixing (x ^= x &gt;&gt; r; x *= C): menyebarkan entropi bit atas ke bit bawah untuk tabel berukuran 2^p.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Bit-mixing adalah transformasi bijektif pada bilangan w-bit yang meningkatkan efek longsor (avalanche) sebelum kompresi.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Contoh Murmur finalizer 32-bit: x ^= x &gt;&gt; 16; x *= 0x85ebca6b; x ^= x &gt;&gt; 13; x *= 0xc2b2ae35; x ^= x &gt;&gt; 16 (semua mod 2³²).</p>
<h4>Contoh &amp; latihan</h4>
<p>Dua kunci hanya berbeda di bit paling tinggi: k₁ = 0x00000001 dan k₂ = 0x80000001. Tanpa mixing, k mod 16 keduanya menghasilkan 1 (tabrakan 100%). Dengan x ^= x &gt;&gt; 16, k₁ tetap 0x00000001 sedangkan k₂ menjadi 0x80008001; setelah dikalikan konstanta ganjil dan di-shift ulang, bit bawah keduanya berbeda drastis. Latihan: Tunjukkan dengan angka contoh mengapa menggabungkan dua integer (a, b) cukup dengan a ^ b menyebabkan tabrakan simetri untuk (3, 5) dan (5, 3).</p>
<h4>Batas Cakupan</h4>
<p>Pengacakan bit untuk kunci integer 32/64-bit; hash byte-stream dibahas di Bab 3.B.</p>
<h4>Keterkaitan</h4>
<p>Menyempurnakan pengacakan bit integer dari Subbab 2.C sebelum menangani kunci string pada Subbab 2.E. Sumber: Donald E. Knuth, TAOCP Vol. 3, 2nd Ed. (1998), §6.4; Robert Sedgewick &amp; Kevin Wayne, Algorithms, 4th Ed. (2011), §3.4.</p>
<h4>Kesalahan umum</h4>
<p>Menggabungkan koordinat (x, y) memakai x ^ y sehingga titik (10, 20) dan (20, 10) serta seluruh titik diagonal (x, x) menumpuk di slot 0.</p>
</details>
<details>
<summary><h3>E. Hash untuk Kunci String: Polynomial Rolling Hash dan Pemilihan Basis</h3></summary>
<p><strong>Catatan:</strong> Mengubah string panjang variabel menjadi integer dengan aturan Horner agar posisi karakter ikut diperhitungkan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Merumuskan Polynomial Rolling Hash, memilih basis B dan modulus M, serta mencegah overflow saat komputasi.</p>
<h4>Poin bahasan</h4>
<ul><li>Mengapa menjumlahkan kode ASCII karakter gagal membedakan anagram ('abc' vs 'cba').</li><li>Skema Horner: h(s) = (s[0]·B^(L−1) + s[1]·B^(L−2) + ... + s[L−1]) mod M.</li><li>Pemilihan basis B prima ganjil lebih besar dari ukuran alfabet (misal B = 31 atau B = 131).</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Polynomial Rolling Hash memandang string s[0..L−1] sebagai bilangan dalam basis B modulo M.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Iterasi Horner O(L): h = 0; untuk setiap karakter c di s: h = (h · B + ord(c)) mod M.</p>
<h4>Contoh &amp; latihan</h4>
<p>Untuk string 'abc' (ASCII 97, 98, 99) dengan B = 31 dan M = 1.000.000.007: langkah 1 -&gt; 97; langkah 2 -&gt; 97×31 + 98 = 3.105; langkah 3 -&gt; 3.105×31 + 99 = 96.354. Untuk anagram 'cba' (99, 98, 97): 99 -&gt; 3.167 -&gt; 98.274 ≠ 96.354. Latihan: Hitung nilai hash string 'AB' (ASCII 65, 66) dan 'BA' menggunakan B = 31 dan M = 101.</p>
<h4>Batas Cakupan</h4>
<p>Hashing string statis maupun jendela geser; algoritma Rabin–Karp penuh dibahas di Bab 10.F.</p>
<h4>Keterkaitan</h4>
<p>Menutup Bab 2 dengan memperluas kunci integer ke kunci string, lalu melangkah ke jaminan matematis dan keamanan di Bab 3. Sumber: Robert Sedgewick &amp; Kevin Wayne, Algorithms, 4th Ed. (2011), §3.4; Steven S. Skiena, The Algorithm Design Manual, 3rd Ed. (2020), §3.7.</p>
<h4>Kesalahan umum</h4>
<p>Memakai B = 1 atau penjumlahan ASCII polos sehingga ribuan kata anagram langsung jatuh ke satu bucket yang sama.</p>
</details>
</details>

<details>
<summary><h2>Bab 3: Fungsi Hash Modern, Universal Hashing, dan Keamanan Hash</h2></summary>
<p><strong>Catatan:</strong> Bab 3 membahas jaminan teoretis bebas input terburuk lewat Universal Hashing, fungsi hash modern berperforma tinggi (FNV, Murmur, xxHash), pertahanan dari serangan Hash-Flooding (SipHash), serta kontrak mutlak kunci tipe komposit dan immutability.</p>
<details>
<summary><h3>A. Universal Hashing: Keluarga Fungsi Hash Acak (ax + b mod p) mod m</h3></summary>
<p><strong>Catatan:</strong> Menghilangkan kemungkinan musuh menyusun himpunan kunci terburuk deterministik dengan memilih fungsi hash secara acak saat inisialisasi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mendefinisikan sifat universalitas P(h(x) == h(y)) &lt;= 1/m dan konstruksi Carter–Wegman.</p>
<h4>Poin bahasan</h4>
<ul><li>Kelemahan fungsi hash statis: untuk sembarang h tetap, selalu ada himpunan n kunci yang semuanya jatuh ke 1 slot.</li><li>Definisi himpunan fungsi H yang universal: peluang tabrakan dua kunci berbeda x ≠ y paling banyak 1/m.</li><li>Konstruksi Carter–Wegman: pilih prima p &gt; max(U), acak a ∈ {1..p−1} dan b ∈ {0..p−1}.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Keluarga fungsi hash H bersifat universal jika untuk setiap pasangan kunci berbeda x, y ∈ U, jumlah fungsi h ∈ H dengan h(x) = h(y) paling banyak |H|/m.</p>
<h4>Rumus &amp; prosedur</h4>
<p>h_{a,b}(x) = ((a · x + b) mod p) mod m, dengan p prima &gt; |U|, a ∈ [1, p−1], b ∈ [0, p−1]. Ekspektasi panjang rantai E[n_h(x)] &lt;= 1 + α.</p>
<h4>Contoh &amp; latihan</h4>
<p>Misalkan p = 17, m = 5, dan tabel memilih acak a = 3, b = 4. Untuk kunci x = 6: ((3×6 + 4) mod 17) mod 5 = 5 mod 5 = 0. Untuk kunci y = 11: ((3×11 + 4) mod 17) mod 5 = 3 mod 5 = 3 ≠ 0. Latihan: Hitung h_{3,4}(x) untuk x = 2 dan x = 19 (dengan p = 23, m = 7).</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada 1-universal hashing; k-wise independent hashing merupakan perluasan lanjut.</p>
<h4>Keterkaitan</h4>
<p>Memberikan landasan teoretis acak atas fungsi hash klasik Bab 2 dan mengantar ke implementasi praktis di Subbab 3.B. Sumber: Thomas H. Cormen dkk., Introduction to Algorithms, 4th Ed. (2022), §11.3; Michael T. Goodrich dkk., Data Structures and Algorithms in Java, 6th Ed. (2014), §10.2.1.</p>
<h4>Kesalahan umum</h4>
<p>Memilih parameter a = 0 dalam keluarga (ax + b mod p) mod m sehingga seluruh kunci dipetakan ke konstanta b mod m.</p>
</details>
<details>
<summary><h3>B. Hash Non-Kriptografis Cepat: FNV-1a, MurmurHash3, dan xxHash (Prinsip Avalanche)</h3></summary>
<p><strong>Catatan:</strong> Memahami alasan industri memakai hash byte-block modern seperti MurmurHash3 dan xxHash dibanding fungsi modulo sederhana.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membandingkan mekanisme per-byte FNV-1a dengan per-blok 32/64-bit MurmurHash3/xxHash serta metrik avalanche.</p>
<h4>Poin bahasan</h4>
<ul><li>FNV-1a: sangat ringkas (XOR lalu kali bilangan prima FNV per byte), cocok untuk kunci pendek.</li><li>MurmurHash3 &amp; xxHash: memproses blok 4/8/32 byte paralel di register CPU untuk throughput multi-GB/s.</li><li>Kriteria avalanche ketat: membalik 1 bit input harus membalik ~50% bit keluaran hash.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Efek avalanche ideal terpenuhi bila setiap bit keluaran ke-j memiliki probabilitas ≈ 0,5 untuk berubah ketika sembarang bit masukan ke-i dibalik.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Skema inti FNV-1a 32-bit: hash = 2166136261; untuk tiap byte b: hash = ((hash ^ b) × 16777619) mod 2³².</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada FNV-1a 32-bit untuk 1 byte 'A' (0x41 = 65): hash awal = 0x811c9dc5; XOR 0x41 -&gt; 0x811c9d84; dikali 16777619 (0x01000193) mod 2³² -&gt; 0xC40BF6CC. Untuk 'B' (0x42): hasil menjadi 0xC70BFB85; selisih XOR keluaran (0x03000D49) mengubah 8 bit pada input 1 byte (avalanche penuh tercapai pada input multi-byte). Latihan: Jelaskan mengapa FNV-1a lebih baik daripada FNV-1 (kali dulu baru XOR) pada karakter terakhir string.</p>
<h4>Batas Cakupan</h4>
<p>Hash non-kriptografis cepat untuk tabel RAM; tidak cocok untuk verifikasi integritas keamanan.</p>
<h4>Keterkaitan</h4>
<p>Menerjemahkan prinsip pengacakan Subbab 2.D dan 3.A ke algoritma hash industri, sebelum membahas kerentanan keamanannya di Subbab 3.C. Sumber: Donald E. Knuth, TAOCP Vol. 3, 2nd Ed. (1998), §6.4; Steven S. Skiena, The Algorithm Design Manual, 3rd Ed. (2020), §3.7.</p>
<h4>Kesalahan umum</h4>
<p>Memakai FNV-1a untuk mem-hash blok data berukuran megabyte padahal blok-hash seperti xxHash 5–10× lebih cepat.</p>
</details>
<details>
<summary><h3>C. Serangan Hash-Flooding DoS dan Mitigasi dengan SipHash (Keyed Hash)</h3></summary>
<p><strong>Catatan:</strong> Melindungi server web dari serangan Complexity DoS yang sengaja mengirim ribuan parameter bertabrakan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menjelaskan mekanisme serangan Hash-Flooding dan mengapa keyed hash seperti SipHash menjadi standar bahasa modern.</p>
<h4>Poin bahasan</h4>
<ul><li>Anatomi serangan Hash-Flooding: ribuan kunci bertabrakan ke satu bucket mengubah O(n) menjadi Θ(n²).</li><li>Mengapa MurmurHash tanpa seed rahasia rentan direkayasa balik (multicollision).</li><li>Mitigasi: keyed PRF cepat seperti SipHash dengan kunci acak 128-bit per proses.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Hash-Flooding DoS mengeksploitasi fungsi hash deterministik tak ber-kunci rahasia untuk memicu kasus terburuk Θ(n²) dalam pemrosesan JSON atau form HTTP.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Tanpa mitigasi, n = 50.000 parameter bertabrakan memakan ~n²/2 = 1,25 × 10⁹ perbandingan per 1 request HTTP.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada Python/Rust/Redis modern, setiap proses membangkitkan seed rahasia 128-bit saat startup untuk SipHash. Jika 1 request HTTP mengirim 10.000 kunci yang sebelumnya bertabrakan di Murmur tanpa seed, pada SipHash 10.000 kunci tersebut tersebar merata sehingga waktu pemrosesan turun dari &gt; 2 detik menjadi &lt; 2 ms. Latihan: Hitung perbandingan jumlah langkah untuk menyisipkan 20.000 kunci bertabrakan penuh vs tersebar merata.</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada pertahanan HashDoS di Hash Table; kriptografi penuh berada di luar cakupan.</p>
<h4>Keterkaitan</h4>
<p>Menjawab keterbatasan keamanan fungsi hash cepat Subbab 3.B dan menyiapkan aturan integritas tipe kunci di Subbab 3.D. Sumber: Thomas H. Cormen dkk., Introduction to Algorithms, 4th Ed. (2022), §11.3; Martin Kleppmann, Designing Data-Intensive Applications (2017), Bab 3.</p>
<h4>Kesalahan umum</h4>
<p>Menggunakan fungsi hash klasik tanpa seed acak (seperti DJB2 atau MurmurHash ber-seed 0) untuk mem-parse input JSON/HTTP publik.</p>
</details>
<details>
<summary><h3>D. Hash untuk Tipe Komposit, Float (−0.0 vs +0.0, NaN), dan Kontrak hashCode–equals</h3></summary>
<p><strong>Catatan:</strong> Menghindari bug halus saat memetakan objek komposit, tuple, atau angka titik-mengambang sebagai kunci Hash Table.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menegakkan kontrak matematis antara kesamaan (equals) dan nilai hash (hashCode) pada tipe komposit dan IEEE-754 float.</p>
<h4>Poin bahasan</h4>
<ul><li>Kontrak emas: jika a == b (equals), maka WAJIB hash(a) == hash(b).</li><li>Anomali IEEE-754 float: secara matematis −0.0 == +0.0, padahal representasi bitnya berbeda.</li><li>Teknik hash_combine pada tipe komposit agar tidak simetris.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Kontrak ekuivalensi menuntut ∀a, b: (a.equals(b) ⇒ h(a) == h(b)). Pelanggaran kontrak menyebabkan entri yang sudah disimpan tidak pernah ditemukan.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Kombinasi hash gaya Boost: seed ^= hash(field) + 0x9e3779b9 + (seed &lt;&lt; 6) + (seed &gt;&gt; 2). Kanonisasi −0.0 menjadi +0.0 sebelum hashing bit.</p>
<h4>Contoh &amp; latihan</h4>
<p>Jika sebuah struct memakai bit mentah IEEE-754 sebagai hash, map.insert(-0.0, 'A') masuk ke bucket h(0x80000000), lalu map.get(+0.0) mencari di bucket h(0x00000000) yang berbeda dan mengembalikan None—padahal -0.0 == +0.0 bernilai True. Latihan: Tunjukkan apa yang terjadi jika class Titik meng-override equals() berdasarkan (x, y) tetapi lupa meng-override hashCode().</p>
<h4>Batas Cakupan</h4>
<p>Kontrak kesetaraan kunci pada bahasa berorientasi objek dan sistem tipe statis/dinamis.</p>
<h4>Keterkaitan</h4>
<p>Melengkapi penanganan tipe data setelah string Subbab 2.E dan mengantar ke aturan immutability di Subbab 3.E. Sumber: Michael T. Goodrich dkk., Data Structures and Algorithms in Java, 6th Ed. (2014), §10.2.1 &amp; §10.2.4; Robert Sedgewick &amp; Kevin Wayne, Algorithms, 4th Ed. (2011), §3.4.</p>
<h4>Kesalahan umum</h4>
<p>Meng-override fungsi kesamaan (equals) tanpa memperbarui fungsi hash (hashCode) sehingga dua objek setara tersimpan ganda di bucket berbeda.</p>
</details>
<details>
<summary><h3>E. Immutability Kunci: Mengapa Mengubah Kunci di Dalam Hash Table Merusak Pencarian</h3></summary>
<p><strong>Catatan:</strong> Mencegah hilangnya data (zombie entry) akibat mengubah field kunci setelah dimasukkan ke tabel.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menjelaskan secara struktural mengapa kunci Hash Table harus bersifat immutable dan apa yang terjadi jika kunci dimutasi.</p>
<h4>Poin bahasan</h4>
<ul><li>Posisi bucket ditentukan oleh nilai hash pada saat penyisipan.</li><li>Mutasi field kunci mengubah hasil hash(k) baru, sementara entri fisik tetap diam di bucket lama.</li><li>Dampak ganda: lookup(k) gagal menemukan entri, dan delete(k) gagal menghapusnya.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Jika objek kunci k dimutasi dari keadaan S₁ ke S₂ saat masih berada di dalam tabel, lokasi aktual entri berada di bucket h(S₁), sedangkan pencarian memakai bucket h(S₂).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Kondisi entri hilang (orphaned entry): h(k_sekarang) ≠ h(k_saat_insert), sehingga entri tak terjangkau tetapi tetap memakan RAM.</p>
<h4>Contoh &amp; latihan</h4>
<p>Objek list k = [1, 2] menghasilkan h₁ = 5 dan disimpan di bucket 5. Jika k dimutasi menjadi [1, 2, 3] dengan h₂ = 11, maka map.get(k) mencari di bucket 11 dan melaporkan 'Tidak Ditemukan', padahal entri masih nongkrong di bucket 5 dan tak bisa dihapus. Latihan: Jelaskan cara aman jika Anda tetap perlu memakai objek mutable sebagai identitas logis kunci di aplikasi.</p>
<h4>Batas Cakupan</h4>
<p>Prinsip immutability kunci pada Hash Map dan Hash Set.</p>
<h4>Keterkaitan</h4>
<p>Menutup Bab 3 dengan menjaga keabsahan lokasi bucket sebelum masuk ke teknik penanganan collision pertama (Separate Chaining) di Bab 4. Sumber: Robert Sedgewick &amp; Kevin Wayne, Algorithms, 4th Ed. (2011), §3.4; Michael T. Goodrich dkk., Data Structures and Algorithms in Java, 6th Ed. (2014), §10.2.1.</p>
<h4>Kesalahan umum</h4>
<p>Memakai objek mutable (seperti record yang field ID-nya masih bisa diubah) sebagai kunci HashMap tanpa membuat salinan immutable.</p>
</details>
</details>

<details>
<summary><h2>Bab 4: Penanganan Collision dengan Separate Chaining</h2></summary>
<p><strong>Catatan:</strong> Bab 4 mengupas teknik resolusi collision pertama, yaitu Separate Chaining: struktur bucket linked list, bukti kompleksitas Θ(1 + α), overhead pointer dan cache miss, optimasi tanpa treeify (batas Buku 04), serta mekanika insert/delete/duplikat.</p>
<details>
<summary><h3>A. Mekanisme Bucket dan Linked List pada Separate Chaining</h3></summary>
<p><strong>Catatan:</strong> Menampung seluruh kunci yang menabrak indeks yang sama di dalam daftar berantai per bucket.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Memahami arsitektur array pointer T[0..m−1] di mana setiap slot menunjuk ke kepala linked list entri.</p>
<h4>Poin bahasan</h4>
<ul><li>Setiap slot T[j] menyimpan pointer head ke linked list (atau NIL jika kosong).</li><li>Penyisipan di kepala list (head insertion) berjalan O(1) bila pengecekan duplikat dipisah atau dilakukan saat scan.</li><li>Sifat toleran terhadap load factor α &gt; 1 karena kapasitas tidak dibatasi oleh m.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Separate Chaining menyelesaikan collision dengan menempatkan seluruh pasangan (k, v) ber-hash j ke dalam rantai berantai T[j].</p>
<h4>Rumus &amp; prosedur</h4>
<p>Ukuran memori total = m · sizeof(ptr) + n · sizeof(Node), dengan operasi insert O(1) setelah cek duplikat.</p>
<h4>Contoh &amp; latihan</h4>
<p>Dengan m = 5 dan h(k) = k mod 5, sisipkan [12, 7, 22, 9, 14]: 12-&gt;slot 2, 7-&gt;slot 2 (rantai: 7-&gt;12), 22-&gt;slot 2 (rantai: 22-&gt;7-&gt;12), 9-&gt;slot 4, 14-&gt;slot 4 (rantai: 14-&gt;9). Slot 0, 1, 3 tetap NIL. Latihan: Gambarkan isi seluruh bucket T[0..6] setelah menyisipkan [15, 22, 8, 1, 29, 10] dengan h(k) = k mod 7.</p>
<h4>Batas Cakupan</h4>
<p>Separate Chaining berbasis linked list; struktur tree di dalam bucket menjadi cakupan Buku 04.</p>
<h4>Keterkaitan</h4>
<p>Menindaklanjuti Prinsip Sarang Merpati Bab 1.C–D dan menjadi dasar analisis Θ(1 + α) pada Subbab 4.B. Sumber: Thomas H. Cormen dkk., Introduction to Algorithms, 4th Ed. (2022), §11.2; Robert Sedgewick &amp; Kevin Wayne, Algorithms, 4th Ed. (2011), §3.4.</p>
<h4>Kesalahan umum</h4>
<p>Menyimpan elemen di dalam array utama sekaligus pointer rantai secara tidak konsisten sehingga ukuran slot tabel menjadi tidak seragam.</p>
</details>
<details>
<summary><h3>B. Analisis Kompleksitas Pencarian Gagal dan Berhasil: Θ(1 + α)</h3></summary>
<p><strong>Catatan:</strong> Menghitung ekspektasi jumlah perbandingan pada pencarian gagal maupun berhasil di bawah asumsi SUHA.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menurunkan rumus rata-rata panjang rantai α = n/m untuk unsuccessful dan successful search.</p>
<h4>Poin bahasan</h4>
<ul><li>Load factor α = n/m sebagai rata-rata panjang rantai per bucket.</li><li>Pencarian gagal (unsuccessful): harus menelusuri seluruh rantai bucket h(k), rata-rata Θ(1 + α).</li><li>Pencarian berhasil (successful): rata-rata memeriksa ~1 + α/2 elemen sebelum menemukan target.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Di bawah SUHA, panjang ekspektasi tiap rantai T[j] adalah E[n_j] = n / m = α.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Ekspektasi langkah pencarian gagal = Θ(1 + α); pencarian berhasil = 1 + α/2 − α/(2n) = Θ(1 + α).</p>
<h4>Contoh &amp; latihan</h4>
<p>Jika n = 10.000 entri disimpan pada tabel m = 2.000 bucket, maka α = 10.000 / 2.000 = 5,0. Pencarian kunci yang tidak ada memeriksa rata-rata 5 node (plus 1 komputasi hash); pencarian kunci yang ada memeriksa rata-rata 1 + 5/2 = 3,5 node. Latihan: Hitung ekspektasi perbandingan pencarian berhasil dan gagal jika n = 12.000 pada tabel Separate Chaining dengan m = 4.000.</p>
<h4>Batas Cakupan</h4>
<p>Analisis di bawah asumsi SUHA; kasus adversarial tanpa keyed hash sudah dibahas di Bab 3.C.</p>
<h4>Keterkaitan</h4>
<p>Mengukur secara kuantitatif desain Subbab 4.A dan memotivasi evaluasi overhead memori di Subbab 4.C. Sumber: Thomas H. Cormen dkk., Introduction to Algorithms, 4th Ed. (2022), §11.2; Donald E. Knuth, TAOCP Vol. 3, 2nd Ed. (1998), §6.4.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap Separate Chaining selalu O(1) mutlak tanpa pernah menjaga rasio α = n/m melalui resizing.</p>
</details>
<details>
<summary><h3>C. Overhead Memori Pointer per Node dan Dampak Cache Miss</h3></summary>
<p><strong>Catatan:</strong> Mengungkap biaya tersembunyi Separate Chaining berupa alokasi heap kecil per node dan pointer chasing.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menghitung pemborosan memori pointer `next` serta penalti cache miss L1/L2 saat menelusuri rantai.</p>
<h4>Poin bahasan</h4>
<ul><li>Setiap node linked list membawa pointer next (8 byte) plus metadata allocator heap (8–16 byte).</li><li>Alokasi node terpisah di heap menyebar alamat memori sehingga merusak spatial locality CPU.</li><li>Setiap lompatan pointer node -&gt; next berpotensi memicu L3/RAM cache miss (~60–100 ns).</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Overhead memori per entri pada chaining adalah selisih antara ukuran Node dialokasikan (key + val + next + header malloc) dan ukuran data murni (key + val).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Jika pasangan (int64, int64) = 16 byte, node chaining dengan next (8B) + malloc header (16B) memakan 40 byte (overhead 150% ekstra dibanding data murni).</p>
<h4>Contoh &amp; latihan</h4>
<p>Untuk n = 1.000.000 pasangan (int64, int64): data murni hanya 16 MB, tetapi chaining memakan 40 MB untuk node + 8 MB untuk array bucket (α=1) = 48 MB (3× lipat!). Menelusuri rantai sepanjang 4 node acak di heap dapat memakan 4 × 80 ns = 320 ns akibat cache miss. Latihan: Hitung total memori RAM untuk 500.000 entri (key 8B, val 8B) pada chaining (malloc overhead 16B, next 8B) dengan m = 500.000 bucket (8B/slot).</p>
<h4>Batas Cakupan</h4>
<p>Analisis arsitektur memori untuk Separate Chaining; perbandingan dengan Open Addressing dibahas di Bab 5–6.</p>
<h4>Keterkaitan</h4>
<p>Menghubungkan analisis waktu Subbab 4.B ke realitas perangkat keras CPU dan mengantar ke optimasi bucket pada Subbab 4.D. Sumber: Randal E. Bryant &amp; David R. O'Hallaron, CS:APP, 3rd Ed. (2016), §6.4; Scott Oaks, Java Performance, 2nd Ed. (2020), Bab 7.</p>
<h4>Kesalahan umum</h4>
<p>Memilih Separate Chaining untuk tabel jutaan integer kecil karena mengira biaya pointer 8 byte tidak signifikan.</p>
</details>
<details>
<summary><h3>D. Optimasi Chaining: Inline Bucket Array Kecil dan Batas Tanpa Treeify (Buku 04)</h3></summary>
<p><strong>Catatan:</strong> Memperbaiki lokalitas cache Separate Chaining tanpa keluar dari paradigma struktur linear.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menerapkan optimasi bucket datar (inline small bucket) dan menegaskan bahwa treeification bucket berada di Buku 04.</p>
<h4>Poin bahasan</h4>
<ul><li>Inline bucket pertama (embedded entry) di slot tabel untuk menghindari alokasi pointer pada 0-collision.</li><li>Bucket array kecil (small vector / cache-line bucket 64 byte) menampung 2–4 entri berdekatan.</li><li>Batas cakupan: konversi rantai panjang ke Balanced BST (seperti Java 8 HashMap treeify) dibahas di Buku 04.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Inline first-entry menyimpan pasangan (k, v) pertama langsung di slot T[j], dan hanya mengalokasikan node rantai luapan bila terjadi collision di slot j.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pada α = 0,75 di bawah SUHA, peluang slot berisi tepat 1 elemen adalah ~35% dan 0 elemen ~47%, sehingga mayoritas slot tidak butuh pointer chasing.</p>
<h4>Contoh &amp; latihan</h4>
<p>Misalkan satu cache line 64 byte dipakai sebagai bucket kecil yang memuat 3 pasangan (hash32, key_idx, val_idx) masing-masing 16 byte plus 1 pointer overflow (8 byte). Sekitar 98% lookup (saat α = 1) selesai dalam 1× baca cache line 64 byte tanpa menyentuh heap allocator sama sekali. Latihan: Hitung peluang sebuah bucket memiliki 0, 1, atau &gt;= 2 kunci pada tabel berkapasitas besar dengan α = 1,0 (distribusi Poisson e^-α · α^k / k!).</p>
<h4>Batas Cakupan</h4>
<p>Optimasi linear/array pada chaining; treeification bucket (Red-Black Tree) ditunda tegas ke Buku 04.</p>
<h4>Keterkaitan</h4>
<p>Mengurangi penalti cache Subbab 4.C dengan tetap menjaga batas Buku 03 sebelum membahas operasi mutasi di Subbab 4.E. Sumber: Michael T. Goodrich dkk., Data Structures and Algorithms in Java, 6th Ed. (2014), §10.2.2; Thomas H. Cormen dkk., Introduction to Algorithms, 4th Ed. (2022), §11.2.</p>
<h4>Kesalahan umum</h4>
<p>Mengimplementasikan pohon biner di dalam bucket secara prematur tanpa menguji apakah fungsi hash atau load factor α yang sebenarnya bermasalah.</p>
</details>
<details>
<summary><h3>E. Penghapusan, Penyisipan, dan Penanganan Kunci Duplikat pada Chaining</h3></summary>
<p><strong>Catatan:</strong> Menjaga keunikan kunci serta kebersihan pointer rantai saat menyisipkan dan menghapus entri.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Merumuskan prosedur insert-or-update (upsert) dan penghapusan node pada rantai tunggal maupun ganda.</p>
<h4>Poin bahasan</h4>
<ul><li>Upsert: pindai rantai T[h(k)] terlebih dahulu; jika kunci ada, timpa nilainya; jika tidak, sisipkan node baru.</li><li>Penghapusan pada singly linked list menggunakan pointer prev atau pointer-to-pointer (**curr).</li><li>Berbeda dari Open Addressing, penghapusan pada chaining membebaskan node secara bersih tanpa meninggalkan tombstone.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Setiap kunci unik di dalam Map hanya boleh muncul maksimal satu kali di rantai T[h(k)]; penghapusan menggeser tautan prev.next = curr.next.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Kompleksitas delete(k) pada chaining = Θ(1 + α) untuk menemukan node, lalu O(1) untuk melepas tautannya.</p>
<h4>Contoh &amp; latihan</h4>
<p>Rantai di T[3] adalah [k=10:v='A'] -&gt; [k=17:v='B'] -&gt; [k=24:v='C']. Untuk delete(17): scan berhenti di node 17 dengan prev = node 10, lalu ubah prev.next = node 24 dan bebaskan node 17. Jika insert(10, 'Z') dipanggil, scan menemukan node 10 dan memperbarui 'A' menjadi 'Z' tanpa menambah node baru. Latihan: Tuliskan langkah pointer prev dan curr saat menghapus node kepala [k=10] pada contoh rantai T[3] di atas.</p>
<h4>Batas Cakupan</h4>
<p>Operasi dasar Map/Set dengan kunci unik pada Separate Chaining.</p>
<h4>Keterkaitan</h4>
<p>Menutup Bab 4 tentang Separate Chaining dan menjadi kontras langsung bagi mekanisme tombstone Open Addressing di Bab 5. Sumber: Thomas H. Cormen dkk., Introduction to Algorithms, 4th Ed. (2022), §11.2; Michael T. Goodrich dkk., Data Structures and Algorithms in Java, 6th Ed. (2014), §10.2.2.</p>
<h4>Kesalahan umum</h4>
<p>Menambahkan node baru langsung di kepala rantai saat insert(k, v) tanpa mengecek apakah k sudah ada, sehingga tercipta kunci duplikat tersembunyi.</p>
</details>
</details>

<details>
<summary><h2>Bab 5: Open Addressing I: Linear Probing dan Primary Clustering</h2></summary>
<p><strong>Catatan:</strong> Bab 5 beralih ke paradigma Open Addressing: menyimpan seluruh entri langsung di satu array tunggal tanpa linked list, menelusuri Linear Probing dan keunggulan cache-nya, menganalisis Primary Clustering (Teorema Knuth), serta menangani penghapusan dengan Tombstone.</p>
<details>
<summary><h3>A. Prinsip Open Addressing: Seluruh Entri di Dalam Satu Array Tabel</h3></summary>
<p><strong>Catatan:</strong> Menghilangkan seluruh pointer linked list dan alokasi heap per-node dengan menaruh seluruh data langsung di slot array T.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mendefinisikan fungsi probe h(k, i) untuk urutan i = 0, 1, ..., m−1 dan syarat mutlak α &lt;= 1.</p>
<h4>Poin bahasan</h4>
<ul><li>Tidak ada bucket rantai: setiap slot T[0..m−1] menampung paling banyak satu entri.</li><li>Fungsi probe dua argumen h(k, i) harus menghasilkan permutasi seluruh {0, 1, ..., m−1}.</li><li>Batas keras kapasitas: jumlah elemen n tidak pernah boleh melebihi ukuran tabel m (α &lt;= 1).</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Open Addressing menggunakan urutan pemeriksaan (probe sequence) ⟨h(k, 0), h(k, 1), ..., h(k, m−1)⟩ untuk mencari slot kosong saat insert atau menemukan kunci k saat search.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Syarat mutlak: n &lt;= m (α = n/m &lt;= 1); jika slot h(k, i) terisi oleh kunci lain, algoritma mencoba i + 1.</p>
<h4>Contoh &amp; latihan</h4>
<p>Dengan ukuran array m = 8, seluruh tabel tersimpan dalam 1 blok memori kontigu (misal 8 × 16 byte = 128 byte = 2 cache line). Saat 6 kunci dimasukkan (α = 0,75), tidak ada satu pun pemanggilan malloc/new di luar array tabel utama. Latihan: Jelaskan mengapa Open Addressing wajib melakukan resizing sebelum n mencapai m, berbeda dengan Separate Chaining yang tetap berjalan pada α = 2.</p>
<h4>Batas Cakupan</h4>
<p>Kerangka umum Open Addressing; varian fungsi probe spesifik dibahas pada Bab 5.B dan Bab 6.</p>
<h4>Keterkaitan</h4>
<p>Membandingkan langsung paradigma satu-array dengan Separate Chaining Bab 4 dan membuka pembahasan Linear Probing di Subbab 5.B. Sumber: Thomas H. Cormen dkk., Introduction to Algorithms, 4th Ed. (2022), §11.4; Robert Sedgewick &amp; Kevin Wayne, Algorithms, 4th Ed. (2011), §3.4.</p>
<h4>Kesalahan umum</h4>
<p>Mengabaikan batas kapasitas α &lt; 1 pada Open Addressing hingga loop pencarian slot kosong berputar selamanya (infinite loop).</p>
</details>
<details>
<summary><h3>B. Linear Probing: h(k, i) = (h'(k) + i) mod m dan Keunggulan Cache Locality</h3></summary>
<p><strong>Catatan:</strong> Menelusuri slot bersebelahan secara berurutan saat terjadi collision agar selaras dengan prefetcher cache CPU.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mengimplementasikan Linear Probing dan menjelaskan mengapa akses berurutannya unggul di perangkat keras modern.</p>
<h4>Poin bahasan</h4>
<ul><li>Rumus sederhana h(k, i) = (h'(k) + i) mod m dengan langkah geser +1.</li><li>Satu cache line 64 byte memuat beberapa slot berurutan sehingga probe i = 1, 2, 3 sering gratis (L1 cache hit).</li><li>Pencarian berhenti seketika saat menemukan slot benar-benar kosong (EMPTY).</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Linear Probing memeriksa slot berurutan h'(k), (h'(k)+1) mod m, (h'(k)+2) mod m, ... hingga menemukan kunci k atau slot EMPTY.</p>
<h4>Rumus &amp; prosedur</h4>
<p>h(k, i) = (h'(k) + i) mod m untuk i = 0, 1, ..., m−1.</p>
<h4>Contoh &amp; latihan</h4>
<p>Misalkan m = 7, h'(k) = k mod 7, sisipkan [14, 21, 15, 28]: 14 -&gt; slot 0; 21 (mod 7 = 0, bentrok) -&gt; slot 1; 15 (mod 7 = 1, bentrok) -&gt; slot 2; 28 (mod 7 = 0, bentrok 0,1,2) -&gt; slot 3. Kini T = [14, 21, 15, 28, -, -, -]. Untuk mencari 28, CPU membaca slot 0..3 dalam satu cache line 64 byte (~1 ns per probe). Latihan: Telusuri isi tabel T[0..7] dengan h'(k) = k mod 8 setelah menyisipkan kunci [10, 18, 26, 11, 3] secara berurutan.</p>
<h4>Batas Cakupan</h4>
<p>Linear Probing standar; varian Robin Hood dibahas di Bab 6.D.</p>
<h4>Keterkaitan</h4>
<p>Menerapkan skema probe pertama pada Subbab 5.A dan memicu analisis klasterisasi pada Subbab 5.C. Sumber: Thomas H. Cormen dkk., Introduction to Algorithms, 4th Ed. (2022), §11.4; Randal E. Bryant &amp; David R. O'Hallaron, CS:APP, 3rd Ed. (2016), §6.4.</p>
<h4>Kesalahan umum</h4>
<p>Menghentikan pencarian Linear Probing di slot pertama yang tidak cocok tanpa terus melangkah hingga menemukan slot EMPTY.</p>
</details>
<details>
<summary><h3>C. Fenomena Primary Clustering dan Analisis Jumlah Probe Teorema Knuth</h3></summary>
<p><strong>Catatan:</strong> Mengukur bagaimana blok terisi yang berdempetan menarik lebih banyak tabrakan dan membesar secara non-linear saat α mendekati 1.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menjelaskan mekanisme Primary Clustering serta menghitung ekspektasi probe menggunakan Teorema Knuth.</p>
<h4>Poin bahasan</h4>
<ul><li>Primary Clustering: blok terisi sepanjang L memiliki peluang (L + 1)/m untuk bertambah panjang menjadi L + 1.</li><li>Dua klaster terpisah akan bergabung menjadi satu klaster raksasa ketika celah di antaranya terisi.</li><li>Ledakan jumlah probe pada Teorema Knuth ketika α melampaui 0,75.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Primary Clustering adalah kecenderungan terbentuknya deretan panjang slot terisi yang bersebelahan pada Linear Probing.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Teorema Knuth untuk Linear Probing: rata-rata probe pencarian berhasil ≈ ½(1 + 1/(1 − α)); pencarian gagal/insert ≈ ½(1 + 1/(1 − α)²).</p>
<h4>Contoh &amp; latihan</h4>
<p>Bandingkan dua nilai α: pada α = 0,5, rata-rata probe berhasil = ½(1 + 2) = 1,5 dan gagal = ½(1 + 4) = 2,5. Namun pada α = 0,9, probe berhasil naik ke ½(1 + 10) = 5,5, dan probe gagal/insert meledak menjadi ½(1 + 100) = 50,5 probe! Inilah alasan praktis α dijaga &lt;= 0,5–0,7. Latihan: Hitung ekspektasi probe pencarian berhasil dan gagal pada Linear Probing untuk α = 0,8 menggunakan rumus Knuth.</p>
<h4>Batas Cakupan</h4>
<p>Analisis rata-rata dengan asumsi fungsi hash seragam.</p>
<h4>Keterkaitan</h4>
<p>Mengungkap batas kinerja Subbab 5.B dan memotivasi Quadratic Probing/Double Hashing di Bab 6. Sumber: Donald E. Knuth, TAOCP Vol. 3, 2nd Ed. (1998), §6.4; Robert Sedgewick &amp; Kevin Wayne, Algorithms, 4th Ed. (2011), §3.4.</p>
<h4>Kesalahan umum</h4>
<p>Membiarkan load factor Linear Probing mencapai 0,95 dengan alasan memori masih cukup, padahal waktu insert membengkak lebih dari 200 probe rata-rata.</p>
</details>
<details>
<summary><h3>D. Masalah Penghapusan pada Open Addressing dan Mekanisme Tombstone</h3></summary>
<p><strong>Catatan:</strong> Mencegah putusnya rantai pencarian ketika sebuah kunci di tengah klaster dihapus.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menjelaskan mengapa mengosongkan slot secara langsung merusak lookup dan cara kerja penanda TOMBSTONE.</p>
<h4>Poin bahasan</h4>
<ul><li>Mengosongkan slot menjadi EMPTY memutus jejak probe kunci lain yang pernah melompatinya.</li><li>Tiga status slot: EMPTY (belum pernah terisi), OCCUPIED (isi aktif), dan DELETED/TOMBSTONE.</li><li>Aturan beda antara search (lewati TOMBSTONE) dan insert (boleh menimpa TOMBSTONE setelah memastikan kunci belum ada).</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Tombstone adalah penanda khusus DELETED di slot bekas entri yang dihapus agar pencarian kunci di belakangnya tetap berlanjut melewati slot tersebut.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Search: berhenti hanya pada kecocokan kunci atau slot EMPTY. Insert: catat indeks TOMBSTONE pertama, lanjutkan cek hingga EMPTY untuk cegah duplikat, baru tulis di TOMBSTONE.</p>
<h4>Contoh &amp; latihan</h4>
<p>Dari contoh T = [14, 21, 15, 28, -, -, -] (m=7): 28 berada di slot 3 karena slot 0, 1, 2 penuh. Jika kita delete(21) dengan mengubah slot 1 menjadi EMPTY, maka search(28) mulai di slot 0, melihat slot 1 EMPTY, dan keliru melapor 28 TIDAK ADA! Dengan menandai slot 1 sebagai TOMBSTONE, search(28) melewati slot 1, memeriksa slot 2, lalu menemukan 28 di slot 3. Latihan: Telusuri langkah insert(35) (mod 7 = 0) setelah slot 1 pada contoh di atas ditandai TOMBSTONE.</p>
<h4>Batas Cakupan</h4>
<p>Penghapusan berbasis Tombstone; alternatif Backward Shift Deletion dibahas di Bab 6.D.</p>
<h4>Keterkaitan</h4>
<p>Menangani mutasi penghapusan pada Linear Probing Subbab 5.B dan membuka analisis dampak jangka panjangnya di Subbab 5.E. Sumber: Thomas H. Cormen dkk., Introduction to Algorithms, 4th Ed. (2022), §11.4; Michael T. Goodrich dkk., Data Structures and Algorithms in Java, 6th Ed. (2014), §10.2.2.</p>
<h4>Kesalahan umum</h4>
<p>Langsung menuliskan kunci baru pada TOMBSTONE pertama yang ditemui saat insert tanpa melanjutkan scan hingga EMPTY, yang berisiko menyisipkan kunci duplikat.</p>
</details>
<details>
<summary><h3>E. Dampak Penumpukan Tombstone terhadap Kinerja dan Pembersihan saat Rehash</h3></summary>
<p><strong>Catatan:</strong> Menganalisis fenomena tabel penuh semu ketika terlalu banyak slot berstatus TOMBSTONE.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menghitung beban efektif tabel (n_aktif + n_tombstone) dan menetapkan pemicu pembersihan tombstone saat rehash.</p>
<h4>Poin bahasan</h4>
<ul><li>Pencarian gagal harus melewati baik OCCUPIED maupun TOMBSTONE hingga menyentuh EMPTY.</li><li>Jika jumlah elemen aktif n tetap kecil namun tombstone menumpuk, waktu lookup merosot ke Θ(m).</li><li>Strategi pembersihan: hitung load factor total (n + tombstones) / m; bersihkan seluruh tombstone saat rehash.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Beban efektif Open Addressing adalah α_efektif = (n_aktif + n_tombstone) / m.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pemicu rehash wajib mempertimbangkan α_efektif &gt;= α_max: jika n_aktif kecil tetapi n_tombstone besar, rehash ke ukuran tabel yang sama (m_baru = m) untuk membuang seluruh tombstone.</p>
<h4>Contoh &amp; latihan</h4>
<p>Tabel m = 1.000 pernah berisi 700 item, lalu 650 item dihapus dan 650 item lain disisipkan secara bergantian. Kini n_aktif = 50 (α_aktif = 0,05), namun ada 940 slot TOMBSTONE (α_efektif = 0,99)! Pencarian gagal terpaksa memindai hampir seluruh 1.000 slot. Rehash di ukuran m = 1.000 menyaring 940 tombstone sehingga lookup kembali O(1). Latihan: Hitung α_aktif dan α_efektif pada tabel m = 500 yang memiliki 120 kunci aktif dan 280 tombstone.</p>
<h4>Batas Cakupan</h4>
<p>Manajemen siklus hidup Tombstone pada tabel Open Addressing.</p>
<h4>Keterkaitan</h4>
<p>Menutup Bab 5 dengan melengkapi aspek operasional penghapusan sebelum mengeksplorasi skema probing lanjutan di Bab 6. Sumber: Robert Sedgewick &amp; Kevin Wayne, Algorithms, 4th Ed. (2011), §3.4; Donald E. Knuth, TAOCP Vol. 3, 2nd Ed. (1998), §6.4.</p>
<h4>Kesalahan umum</h4>
<p>Hanya memicu rehash berdasarkan jumlah kunci aktif n/m tanpa menghitung tombstone, sehingga tabel dengan siklus insert-delete tinggi melambat drastis.</p>
</details>
</details>

<details>
<summary><h2>Bab 6: Open Addressing II: Quadratic Probing, Double Hashing, dan Robin Hood</h2></summary>
<p><strong>Catatan:</strong> Bab 6 membahas solusi terhadap Primary Clustering: Quadratic Probing beserta syarat keterjangkauan slotnya, Double Hashing untuk mendekati SUHA, Robin Hood Hashing dengan Backward Shift Deletion, serta perbandingan kuantitatif terhadap Separate Chaining.</p>
<details>
<summary><h3>A. Quadratic Probing: h(k, i) = (h'(k) + c₁·i + c₂·i²) mod m dan Secondary Clustering</h3></summary>
<p><strong>Catatan:</strong> Mengganti langkah konstan +1 pada Linear Probing dengan lompatan kuadratik agar klaster yang berdekatan tidak langsung menyatu.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Memahami rumus Quadratic Probing, pengurangan Primary Clustering, dan munculnya Secondary Clustering.</p>
<h4>Poin bahasan</h4>
<ul><li>Lompatan i² (0, 1, 4, 9, 16, ...) menjauhkan kunci bertabrakan dari klaster padat di sekitar h'(k).</li><li>Secondary Clustering: dua kunci dengan h'(k₁) == h'(k₂) tetap menelusuri urutan slot yang persis sama.</li><li>Sedikit penurunan cache locality dibanding Linear Probing karena jarak lompatan cepat melampaui 64 byte.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Quadratic Probing memeriksa indeks h(k, i) = (h'(k) + c₁·i + c₂·i²) mod m (umumnya c₁ = 0, c₂ = 1 atau c₁ = c₂ = ½).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Urutan offset untuk c₁ = 0, c₂ = 1: h'(k) + 0, + 1, + 4, + 9, + 16 (semuanya mod m).</p>
<h4>Contoh &amp; latihan</h4>
<p>Dengan m = 11 dan c₁ = 0, c₂ = 1, jika h'(k₁) = 3 dan h'(k₂) = 4: kunci k₁ menelusuri [3, 4, 7, 1, 8], sedangkan k₂ menelusuri [4, 5, 8, 2, 9]. Keduanya tidak membentuk satu klaster berurutan yang sama seperti Linear Probing. Latihan: Tuliskan 5 indeks probe pertama untuk h'(k) = 5 pada tabel m = 13 menggunakan c₁ = 0, c₂ = 1.</p>
<h4>Batas Cakupan</h4>
<p>Quadratic Probing standar; syarat jaminan slot penuh dibahas pada Subbab 6.B.</p>
<h4>Keterkaitan</h4>
<p>Menjawab masalah Primary Clustering Bab 5.C dan dilanjutkan ke syarat matematis penjelajahan slot di Subbab 6.B. Sumber: Thomas H. Cormen dkk., Introduction to Algorithms, 4th Ed. (2022), §11.4; Michael T. Goodrich dkk., Data Structures and Algorithms in Java, 6th Ed. (2014), §10.2.2.</p>
<h4>Kesalahan umum</h4>
<p>Mengira Quadratic Probing bebas dari semua jenis klasterisasi, padahal kunci dengan hash awal identik tetap mengalami Secondary Clustering.</p>
</details>
<details>
<summary><h3>B. Syarat Menjamin Penjelajahan Seluruh Slot pada Quadratic Probing</h3></summary>
<p><strong>Catatan:</strong> Menghindari kegagalan insert meskipun tabel masih punya banyak slot kosong akibat siklus kuadratik modulo m.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menetapkan dua teorema desain standar agar Quadratic Probing pasti menemukan slot kosong selama α &lt; 0,5 (atau seluruh m slot).</p>
<h4>Poin bahasan</h4>
<ul><li>Bahaya siklus parsial: (h'(k) + i²) mod m hanya mengunjungi paling banyak ⌈m/2⌉ slot berbeda.</li><li>Aturan 1 (m prima &amp; α &lt; 0,5): jika m prima dan c₁=0, c₂=1, dijamin ⌈m/2⌉ probe pertama seluruhnya unik.</li><li>Aturan 2 (m = 2^p dengan c₁ = c₂ = ½): offset i(i+1)/2 mod 2^p menjamin seluruh m slot dikunjungi tepat satu kali.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Karena x² ≡ (m − x)² (mod m), fungsi i² mod m memiliki maksimal (m + 1)/2 residu kuadratik berbeda.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Triangular numbers: h(k, i) = (h'(k) + i(i + 1)/2) mod 2^p menghasilkan permutasi lengkap {0..2^p − 1} untuk i = 0..2^p−1.</p>
<h4>Contoh &amp; latihan</h4>
<p>Untuk m = 8 (2³) dengan c₁ = 0, c₂ = 1 dan h'(k) = 0: nilai i² mod 8 adalah [0, 1, 4, 1, 0, 1, 4, 1]—hanya 3 slot (0, 1, 4) yang pernah dikunjungi; 5 slot lain tak pernah tersentuh! Sebaliknya, dengan triangular probing i(i+1)/2 mod 8: [0, 1, 3, 6, 2, 7, 5, 4]—seluruh 8 slot dikunjungi! Latihan: Buktikan dengan menghitung i(i+1)/2 mod 4 untuk i = 0..3 bahwa keempat slot {0, 1, 2, 3} pasti dikunjungi.</p>
<h4>Batas Cakupan</h4>
<p>Syarat desain parameter m, c₁, c₂ untuk Quadratic Probing yang valid.</p>
<h4>Keterkaitan</h4>
<p>Menuntaskan keabsahan Subbab 6.A dan membuka alternatif bebas secondary clustering di Subbab 6.C. Sumber: Thomas H. Cormen dkk., Introduction to Algorithms, 4th Ed. (2022), §11.4 (Soal 11.4-3); Donald E. Knuth, TAOCP Vol. 3, 2nd Ed. (1998), §6.4.</p>
<h4>Kesalahan umum</h4>
<p>Memakai h'(k) + i² mod m pada tabel ukuran sembarang (seperti m = 10 atau m = 2^p) sehingga insert gagal saat tabel baru terisi 40%.</p>
</details>
<details>
<summary><h3>C. Double Hashing: h(k, i) = (h₁(k) + i · h₂(k)) mod m dan Syarat gcd(h₂(k), m) = 1</h3></summary>
<p><strong>Catatan:</strong> Menghilangkan Primary dan Secondary Clustering sekaligus dengan memakai ukuran langkah unik per kunci.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Merumuskan Double Hashing, memilih h₂(k) agar relatif prima terhadap m, dan membandingkan jumlah probe terhadap ideal.</p>
<h4>Poin bahasan</h4>
<ul><li>Dua fungsi hash independen: h₁(k) menentukan posisi awal, h₂(k) menentukan ukuran langkah.</li><li>Syarat wajib agar seluruh m slot dikunjungi: h₂(k) ≠ 0 dan gcd(h₂(k), m) = 1.</li><li>Cara mudah memenuhi gcd = 1: pilih m prima dengan h₂(k) = 1 + (k mod (m−1)), atau m = 2^p dengan h₂(k) selalu ganjil.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Double Hashing membentuk urutan probe h(k, i) = (h₁(k) + i · h₂(k)) mod m sehingga dua kunci dengan h₁ sama tetap memiliki langkah h₂ berbeda.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Ekspektasi probe Double Hashing mendekati uniform hashing acak: gagal ≈ 1 / (1 − α), berhasil ≈ (1/α) · ln(1 / (1 − α)).</p>
<h4>Contoh &amp; latihan</h4>
<p>Misalkan m = 11, h₁(k) = k mod 11, dan h₂(k) = 1 + (k mod 10). Untuk k₁ = 22: h₁=0, h₂=3 -&gt; probe [0, 3, 6, 9, 1, ...]. Untuk k₂ = 33: h₁=0, h₂=4 -&gt; probe [0, 4, 8, 1, 5, ...]. Meski h₁ sama-sama 0, langkahnya berbeda! Pada α = 0,9, gagal rata-rata hanya 1/(1−0,9) = 10 probe (jauh lebih kecil dari 50,5 pada Linear Probing). Latihan: Hitung 4 indeks probe pertama untuk k = 25 jika m = 13, h₁(k) = k mod 13, dan h₂(k) = 1 + (k mod 11).</p>
<h4>Batas Cakupan</h4>
<p>Double Hashing sebagai pendekatan terbaik menuju uniform probing klasik.</p>
<h4>Keterkaitan</h4>
<p>Mengatasi Secondary Clustering Subbab 6.A–B dan mengantar ke varian modern Robin Hood di Subbab 6.D. Sumber: Thomas H. Cormen dkk., Introduction to Algorithms, 4th Ed. (2022), §11.4; Donald E. Knuth, TAOCP Vol. 3, 2nd Ed. (1998), §6.4.</p>
<h4>Kesalahan umum</h4>
<p>Memilih h₂(k) = k mod m yang bisa bernilai 0 (menyebabkan loop di tempat) atau memiliki faktor persekutuan dengan m.</p>
</details>
<details>
<summary><h3>D. Robin Hood Hashing: Pemerataan Probe Sequence Length (PSL) dan Backward Shift</h3></summary>
<p><strong>Catatan:</strong> Memperkecil varians panjang probe pada Linear Probing dengan mencuri slot dari kunci 'kaya' untuk kunci 'miskin'.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Memahami algoritma pertukaran berbasis Probe Sequence Length (PSL) serta penghapusan bersih Backward Shift Deletion.</p>
<h4>Poin bahasan</h4>
<ul><li>Probe Sequence Length (PSL): jarak indeks aktual slot dari indeks ideal h'(k).</li><li>Aturan Robin Hood saat insert: jika PSL pendatang &gt; PSL penghuni slot, tukar keduanya dan lanjutkan penempatan penghuni lama.</li><li>Backward Shift Deletion: saat menghapus entri, geser mundur tetangga kanan yang PSL &gt; 0 sehingga tidak perlu Tombstone.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Robin Hood Hashing membatasi panjang probe maksimum (PSL_max = O(log log n) secara ekspektasi) dan memungkinkan early-exit saat pencarian.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Early-exit search: jika saat probing PSL_pencarian &gt; PSL_penghuni_slot_ini, kunci dipastikan TIDAK ADA dan pencarian berhenti seketika.</p>
<h4>Contoh &amp; latihan</h4>
<p>Misalkan m = 8, Linear Probing. Kunci A (ideal 0) ada di slot 0 (PSL=0); kunci B (ideal 0) ada di slot 1 (PSL=1); kunci C (ideal 1) tiba di slot 1 (PSL_C=0 &lt; PSL_B=1, lanjut ke slot 2 dengan PSL_C=1). Jika lalu datang D (ideal 0), di slot 1 PSL_D=1 == PSL_B=1 (lanjut); di slot 2 PSL_D=2 &gt; PSL_C=1, maka D mengambil slot 2 (PSL=2) dan C didorong ke slot 3 (PSL=2). Kini PSL rata-rata merata tanpa ekor panjang. Latihan: Jelaskan bagaimana Backward Shift Deletion menjaga keabsahan tabel tanpa tombstone saat elemen di slot 1 dihapus pada kasus C dan D di atas.</p>
<h4>Batas Cakupan</h4>
<p>Varian Linear Probing modern (dipakai di Rust HashMap/SwissTable awal konsep PSL).</p>
<h4>Keterkaitan</h4>
<p>Menyempurnakan Linear Probing Bab 5 (menghilangkan ekor PSL dan Tombstone) dan menjadi bahan perbandingan utama di Subbab 6.E. Sumber: Donald E. Knuth, TAOCP Vol. 3, 2nd Ed. (1998), §6.4; Robert Sedgewick &amp; Kevin Wayne, Algorithms, 4th Ed. (2011), §3.4.</p>
<h4>Kesalahan umum</h4>
<p>Mengimplementasikan Robin Hood Hashing tanpa menyimpan atau menghitung ulang PSL sehingga syarat early-exit tidak dapat dipakai.</p>
</details>
<details>
<summary><h3>E. Perbandingan Kuantitatif Open Addressing vs. Separate Chaining</h3></summary>
<p><strong>Catatan:</strong> Menyusun kriteria objektif kapan memilih Separate Chaining dan kapan memilih Open Addressing.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membandingkan kedua paradigma besar resolusi collision pada aspek cache, memori, penghapusan, dan load factor.</p>
<h4>Poin bahasan</h4>
<ul><li>Separate Chaining: tahan α &gt; 1, penghapusan O(1) bebas tombstone, stabilitas referensi pointer entri saat rehash, namun boros pointer &amp; cache miss.</li><li>Open Addressing: hemat memori tanpa pointer, sangat ramah L1 cache, namun sensitif terhadap α &gt; 0,75 dan referensi elemen bergeser saat rehash.</li><li>Ukuran nilai (value size): entri raksasa (&gt; 128 byte) lebih cocok di Chaining atau tabel pointer agar tidak menyalin objek besar saat probing/rehash.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Pilihan antara Chaining dan Open Addressing ditentukan oleh fungsi biaya (ukuran entri, rasio delete, sensitivitas α, dan kebutuhan pointer stability).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pada α = 0,75 untuk data 16-byte: Open Addressing memakan ~21 byte/entri (1 cache line), sedangkan Chaining dengan node 48 byte (termasuk alignment/header allocator) memakan ~58,7 byte/entri (2–3 cache miss).</p>
<h4>Contoh &amp; latihan</h4>
<p>Dua kasus kontras: (1) Kamus koordinat 2D (int32, int32) berjumlah 1 juta tanpa banyak delete -&gt; Open Addressing (Linear/Robin Hood) hanya memakan ~11 MB dan unggul 3× lebih cepat karena L1 cache. (2) Peta sesi pengguna berisi struct 512 byte dengan 50% operasi delete -&gt; Separate Chaining (atau Open Addressing menyimpan pointer) menghindari penyalinan 512 byte dan penumpukan tombstone. Latihan: Tentukan strategi collision paling tepat untuk (a) set integer 64-bit statis berkapasitas 5 juta elemen dan (b) cache objek profil 2 KB dengan mutasi delete tinggi.</p>
<h4>Batas Cakupan</h4>
<p>Sintesis perbandingan Bab 4, 5, dan 6 sebelum membahas dinamika Load Factor dan Rehashing di Bab 7.</p>
<h4>Keterkaitan</h4>
<p>Menutup rangkaian resolusi collision Bab 4–6 dan mengantarkan ke manajemen kapasitas dinamis pada Bab 7. Sumber: Thomas H. Cormen dkk., Introduction to Algorithms, 4th Ed. (2022), §11.2 &amp; §11.4; Robert Sedgewick &amp; Kevin Wayne, Algorithms, 4th Ed. (2011), §3.4.</p>
<h4>Kesalahan umum</h4>
<p>Menaruh struct besar (misal 1 KB) langsung inline di dalam array Open Addressing hingga seluruh tabel membengkak dan mengosongkan L1/L2 cache CPU.</p>
</details>
</details>

<details>
<summary><h2>Bab 7: Load Factor, Dynamic Resizing, dan Amortized Rehashing</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedah metrik kepadatan α, mekanisme rehash, pembuktian amortisasi O(1), histeresis penyusutan, dan transisi menuju incremental rehashing.</p>
<details>
<summary><h3>A. Load Factor α dan Ambang Batas Kinerja</h3></summary>
<p><strong>Catatan:</strong> Mengukur kepadatan tabel hash dan titik kritis degradasi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menghitung load factor α dan menentukan kapan tabel hash mulai kehilangan kinerja O(1) sehingga membutuhkan resize.</p>
<h4>Poin bahasan</h4>
<ul><li>Definisi load factor α = n / m pada separate chaining maupun open addressing.</li><li>Perbedaan rentang aman: α ≤ 1,0–2,0 pada chaining vs α ≤ 0,5–0,7 pada linear probing.</li><li>Dampak lonjakan α terhadap rata-rata panjang rantai dan probe sequence.</li><li>Pemilihan ambang batas default di pustaka produksi (misal 0,75 di Java HashMap, 0,875 di SwissTable).</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Load factor α didefinisikan sebagai rasio jumlah elemen tersimpan n terhadap kapasitas slot tabel m, yakni α = n / m. Nilai α_max menyatakan ambang batas maksimum sebelum alokasi ulang dipicu.</p>
<h4>Rumus &amp; prosedur</h4>
<p>α = n / m; ambang batas n_max = ⌊α_max · m⌋. Pada separate chaining dengan asumsi SUHA, rata-rata waktu pencarian gagal adalah Θ(1 + α). Pada open addressing dengan probing seragam, pencarian gagal membutuhkan rata-rata ≈ 1 / (1 − α) probe.</p>
<h4>Contoh &amp; latihan</h4>
<p>Misal tabel linear probing berkapasitas m = 16 dengan α_max = 0,75: n_max = ⌊0,75 · 16⌋ = 12 elemen. Pada n = 12 (α = 0,75), perkiraan probe gagal (1 + 1/(1 − 0,75)²)/2 = 8,5 probe; jika dibiarkan naik ke α = 0,9375 (n = 15), angka itu melonjak ke 128,5 probe. Latihan: Hitung n_max dan perkiraan rata-rata probe gagal untuk tabel open addressing seragam dengan m = 64 dan α_max = 0,625; bandingkan hasilnya jika α naik menjadi 0,90.</p>
<h4>Batas Cakupan</h4>
<p>Membahas formulasi α dan penentuan ambang batas untuk tabel in-memory; mekanisme pergerakan bucket saat rehash dibahas pada Subbab B.</p>
<h4>Keterkaitan</h4>
<p>Melanjutkan analisis metrik probe pada Bab 4–6 dan menjadi pemicu langsung mekanisme rehash pada Bab 7 Subbab B. Rujukan: Cormen dkk., Introduction to Algorithms, Edisi ke-4 (2022), §11.2 &amp; §11.4; Sedgewick &amp; Wayne, Algorithms, Edisi ke-4 (2011), §3.4.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap α selalu harus di bawah 1 pada separate chaining, padahal chaining masih berjalan baik pada α = 1,0 selama fungsi hash seragam; kesalahan lain adalah membiarkan open addressing mencapai α = 1,0 sehingga lookup gagal tak pernah berhenti.</p>
</details>
<details>
<summary><h3>B. Mekanisme Rehash dan Ekspansi Kapasitas 2×</h3></summary>
<p><strong>Catatan:</strong> Memindahkan seluruh entri ke tabel baru saat ambang batas terlampaui.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menjalankan prosedur rehash penuh dengan menggandakan kapasitas tabel dan menghitung ulang indeks setiap kunci.</p>
<h4>Poin bahasan</h4>
<ul><li>Alokasi larik bucket baru berkapasitas m' = 2m (atau bilangan prima terdekat).</li><li>Iterasi seluruh slot atau simpul lama untuk melakukan re-indexing terhadap m' baru.</li><li>Penghapusan tombstone otomatis saat proses rehash pada open addressing.</li><li>Risiko penggunaan indeks lama jika lupa memodifikasi mask atau pembagi m'.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Rehash adalah operasi alokasi tabel baru T' berkapasitas m' &gt; m diikuti pemindahan seluruh pasangan (k, v) dari tabel lama T ke T' menggunakan fungsi indeks h'(k) = g(k) mod m'.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah rehash: (1) Alokasi T'[0 .. m'−1]; (2) Untuk tiap entri aktif (k, v) di T (abaikan slot kosong dan tombstone): idx = h'(k), sisipkan (k, v) ke T'[idx]; (3) Ganti referensi T ← T', m ← m', sizemask ← m' − 1.</p>
<h4>Contoh &amp; latihan</h4>
<p>Tabel berkapasitas m = 4 (indeks = hash mod 4) berisi kunci ber-hash 5, 9, 14 (indeks awal: 1, 1, 2). Saat elemen ke-4 memicu ekspansi ke m' = 8 (indeks = hash mod 8), kunci dengan hash 5 tetap di slot 5, hash 9 pindah ke slot 1, dan hash 14 pindah ke slot 6. Tombstone dari penghapusan lama dibuang sehingga probe chain kembali bersih. Latihan: Simulasikan rehash dari m = 8 ke m' = 16 untuk himpunan hash {3, 11, 19, 27, 7, 15} menggunakan fungsi indeks hash mod m.</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada rehash penuh (stop-the-world) di memori tunggal; analisis biaya amortisasi dibahas pada Subbab C dan varian inkremental di Subbab E.</p>
<h4>Keterkaitan</h4>
<p>Menggunakan nilai ambang dari Subbab A dan mendasari pembuktian kompleksitas amortisasi pada Subbab C serta pembersihan tombstone Bab 5 Subbab D. Rujukan: Sedgewick &amp; Wayne, Algorithms, Edisi ke-4 (2011), §3.4; Goodrich dkk., Data Structures and Algorithms in Java, Edisi ke-6 (2014), §10.2.3.</p>
<h4>Kesalahan umum</h4>
<p>Menyalin blok memori slot lama langsung ke separuh awal tabel baru tanpa menghitung ulang hash mod m'; akibatnya kunci dengan bit ke-k bernilai 1 tidak akan pernah ditemukan pada pencarian berikutnya.</p>
</details>
<details>
<summary><h3>C. Analisis Kompleksitas Amortisasi O(1) dengan Metode Agregat dan Potensial</h3></summary>
<p><strong>Catatan:</strong> Membuktikan mengapa rehash O(n) tidak merusak rata-rata O(1) per insert.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membuktikan biaya amortisasi O(1) per penyisipan pada tabel hash dinamis menggunakan metode agregat dan fungsi potensial.</p>
<h4>Poin bahasan</h4>
<ul><li>Biaya kasus terburuk tunggal Θ(n) saat pemicuan ekspansi 2×.</li><li>Metode agregat: menjumlahkan total penyalinan deret geometrik 1 + 2 + 4 + ... + n.</li><li>Metode potensial: mendefinisikan Φ(T) = 2·n − m (atau 2·n − α_max·m) untuk mendanai rehash.</li><li>Mengapa ekspansi konstan (+C slot) justru menghasilkan biaya amortisasi Θ(n).</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Kompleksitas amortisasi adalah rata-rata biaya per operasi sepanjang sekuens n operasi terburuk. Fungsi potensial Φ(T_i) memetakan status tabel ke bilangan tak negatif yang menyimpan 'kredit' prabayar untuk membiayai rehash mendatang.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Metode agregat untuk n penyisipan berurutan (kapasitas awal m₀ = 1, α_max = 1): total biaya C_total = n + ∑_{j=0}^{⌊log₂ n⌋} 2^j ≤ n + 2n = 3n, sehingga biaya amortisasi c_avg = C_total / n ≤ 3 = O(1). Metode potensial: Φ(T) = 2n − m; saat non-rehash c_amort = 1 + (Φ_i − Φ_{i−1}) = 1 + 2 = 3; saat rehash pada n = m ke 2m, c_amort = (m + 1) + ((2(m+1) − 2m) − (2m − m)) = m + 1 + 2 − m = 3.</p>
<h4>Contoh &amp; latihan</h4>
<p>Untuk n = 16 penyisipan berturut-turut mulai m = 1: rehash terjadi pada penyisipan ke-2 (salin 1), ke-3 (salin 2), ke-5 (salin 4), ke-9 (salin 8). Total biaya = 16 + (1 + 2 + 4 + 8) = 31 unit, atau 31 / 16 = 1,94 unit per penyisipan. Bandingkan jika ditambah konstan +4 slot: 4 + 8 + 12 = 24 salinan hanya untuk 16 item, tumbuh kuadratik Θ(n²). Latihan: Hitung total biaya agregat dan biaya amortisasi per operasi untuk n = 64 penyisipan dengan α_max = 0,5 dan faktor ekspansi 2×.</p>
<h4>Batas Cakupan</h4>
<p>Terbatas pada pembuktian agregat dan potensial untuk ekspansi dan penyusutan tabel dinamis; pembuktian probabilistik hash function berada di Bab 2–3.</p>
<h4>Keterkaitan</h4>
<p>Menggunakan prosedur rehash pada Subbab B dan menjadi dasar pemilihan faktor pertumbuhan 2× vs 1,5× pada Subbab D. Rujukan: Cormen dkk., Introduction to Algorithms, Edisi ke-4 (2022), §17.4; Goodrich dkk., Data Structures and Algorithms in Java, Edisi ke-6 (2014), §10.2.3.</p>
<h4>Kesalahan umum</h4>
<p>Mengira bahwa setiap operasi insert kini selalu O(1) di kasus terburuk hanya karena amortisasinya O(1), padahal satu operasi pemicu rehash tetap memakan waktu Θ(n) dan dapat menyebabkan lonjakan latensi (p99 spike).</p>
</details>
<details>
<summary><h3>D. Faktor Pertumbuhan 2× vs 1,5× dan Ambang Penyusutan (Shrinking)</h3></summary>
<p><strong>Catatan:</strong> Menyeimbangkan efisiensi memori dengan stabilitas amortisasi saat tabel menyusut.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mengevaluasi trade-off faktor ekspansi 2× terhadap 1,5× serta merancang ambang penyusutan tanpa osilasi (thrashing).</p>
<h4>Poin bahasan</h4>
<ul><li>Perbandingan konsumsi memori puncak dan daur ulang blok alokator (2× vs 1,5×).</li><li>Keunggulan power-of-two (2×) untuk bitwise AND vs kebutuhan modulo pada 1,5×.</li><li>Bahaya thrashing jika penyusutan dipicu pada α = 0,5 dengan kapasitas m/2.</li><li>Solusi histeresis: menyusutkan tabel ke m/2 hanya ketika α &lt; 0,25.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Histeresis kapasitas adalah pemisahan ambang batas ekspansi (α_up) dan penyusutan (α_down) sedemikian rupa sehingga setelah resize, nilai α baru berada jauh dari kedua ambang tersebut guna mencegah osilasi berulang.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk penyusutan aman: ekspansi ke 2m saat n = m (atau n = α_max·m); susutkan ke m/2 hanya saat n &lt; m/4 (α &lt; 0,25). Setelah penyusutan, n/m' = (m/4)/(m/2) = 0,5, sehingga butuh minimal m/4 penghapusan atau m/4 penyisipan lagi untuk memicu resize berikutnya.</p>
<h4>Contoh &amp; latihan</h4>
<p>Misal tabel m = 64 menyusut ke m' = 32 saat n = 15 (α = 15/64 ≈ 0,234). Di tabel baru m' = 32, α menjadi 15/32 ≈ 0,469. Jika sebelumnya ambang susut dipasang di α &lt; 0,5 (n = 31 → m' = 32, α = 31/32 ≈ 0,97), satu penyisipan langsung memicu ekspansi balik ke 64 dan satu hapus memicu susut lagi (thrashing O(n) tiap operasi). Latihan: Rancang pasangan ambang ekspansi dan penyusutan yang bebas thrashing untuk tabel berkapasitas minimum m_min = 8 dengan α_max = 0,75.</p>
<h4>Batas Cakupan</h4>
<p>Membahas kebijakan ukuran kapasitas dan histeresis alokasi memori lokal; partisi data terdistribusi dibahas pada Bab 15.</p>
<h4>Keterkaitan</h4>
<p>Melanjutkan pembuktian amortisasi pada Subbab C dan menjadi prasyarat manajemen memori pada kasus nyata Redis Bab 13 serta Memcached Bab 14. Rujukan: Cormen dkk., Introduction to Algorithms, Edisi ke-4 (2022), §17.4; Knuth, The Art of Computer Programming Vol. 3, Edisi ke-2 (1998), §6.4.</p>
<h4>Kesalahan umum</h4>
<p>Memicu shrink tepat pada setengah kapasitas ekspansi (misalnya melakukan ekspansi ke 2m saat n = m, lalu langsung menyusutkan ke m/2 saat n = m/2), yang menciptakan siklus osilasi berbiaya Θ(n) per operasi pada pola insert-delete bergantian.</p>
</details>
<details>
<summary><h3>E. Stop-the-World Spike vs Pengantar Incremental Rehashing</h3></summary>
<p><strong>Catatan:</strong> Mengatasi jeda latensi ekor akibat rehash penuh pada sistem waktu nyata.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membandingkan dampak jeda stop-the-world rehash dengan strategi pemindahan bucket bertahap (incremental rehashing).</p>
<h4>Poin bahasan</h4>
<ul><li>Penyebab lonjakan latensi p99/p999 saat tabel berisi jutaan kunci direhash sekaligus.</li><li>Prinsip dua tabel aktif (ht[0] lama dan ht[1] baru) serta penunjuk rehashidx.</li><li>Migrasi k bucket per operasi baca/tulis hingga ht[0] kosong.</li><li>Trade-off biaya per operasi (sedikit lebih tinggi saat transisi) demi latensi terprediksi.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Incremental rehashing adalah teknik menyebar biaya pemindahan O(n) selama ekspansi ke dalam O(n) operasi berikutnya dengan mempertahankan dua tabel (T₀ lama dan T₁ baru) serta indeks progres rehashidx.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Selama rehashidx ≥ 0: setiap operasi insert/update/delete/lookup memindahkan b bucket tak-kosong dari T₀[rehashidx] ke T₁ dan menaikkan rehashidx. Pencarian memeriksa T₀ lalu T₁; penyisipan baru selalu masuk ke T₁ agar T₀ menyusut monoton menuju kosong.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada tabel dengan 1.048.576 entri (1 juta kunci) dan biaya pindah ~50 ns/entri, rehash stop-the-world memblokir thread tunggal selama ~52 ms (melampaui SLA 10 ms). Dengan incremental rehashing b = 1 bucket per operasi (~2–4 entri = ~200 ns), latensi terburuk tetap di bawah 1 mikrodetik meskipun transisi memakan beberapa ratus ribu operasi. Latihan: Hitung batas waktu pemblokiran maksimum per permintaan jika tabel berkapasitas 262.144 bucket berisi rata-rata 3 kunci/bucket dimigrasi dengan b = 2 bucket per operasi pada kecepatan 40 ns per entri.</p>
<h4>Batas Cakupan</h4>
<p>Menyajikan konsep dasar incremental rehashing; implementasi detail pada dict.c Redis dikupas tuntas pada Bab 13 dan profiling latensi p99 pada Bab 17.</p>
<h4>Keterkaitan</h4>
<p>Menutup rangkaian topik rehash Bab 7 dan menjadi jembatan konseptual langsung menuju studi kasus Redis pada Bab 13 Subbab B serta Memcached pada Bab 14 Subbab D. Rujukan: Cormen dkk., Introduction to Algorithms, Edisi ke-4 (2022), §17.4; Kleppmann, Designing Data-Intensive Applications (2017), Bab 3.</p>
<h4>Kesalahan umum</h4>
<p>Menyisipkan kunci baru ke T₀ selama masa transisi incremental rehashing, yang membuat tabel lama tidak pernah habis dan memperpanjang fase pencarian dua-tabel tanpa batas.</p>
</details>
</details>

<details>
<summary><h2>Bab 8: Hashing Lanjutan: Cuckoo, Hopscotch, dan Perfect Hashing</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengeksplorasi skema hashing spesialis untuk jaminan lookup O(1) deterministik, lokalitas cache ekstrem, dan pemadatan kamus statis.</p>
<details>
<summary><h3>A. Cuckoo Hashing: Dua Tabel dan Lookup Kasus Terburuk O(1)</h3></summary>
<p><strong>Catatan:</strong> Menjamin waktu pencarian konstan deterministik melalui dua lokasi kandidat.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Merancang struktur Cuckoo Hashing dua tabel untuk menjamin pencarian O(1) worst-case dengan maksimal dua akses memori.</p>
<h4>Poin bahasan</h4>
<ul><li>Keterbatasan chaining dan probing standar yang hanya memberi jaminan rata-rata O(1).</li><li>Penggunaan dua tabel terpisah T₁, T₂ (masing-masing berkapasitas m/2) dan dua fungsi hash independen h₁, h₂.</li><li>Pencarian deterministik: cek T₁[h₁(k)] dan T₂[h₂(k)], selalu ≤ 2 probe.</li><li>Aturan pengusiran (eviction/displacement) saat kedua slot sudah terisi.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Cuckoo Hashing adalah skema open addressing yang menempatkan setiap kunci k pada tepat satu dari dua posisi kandidat: T₁[h₁(k)] atau T₂[h₂(k)], dan memindahkan penghuni lama ke posisi alternatifnya saat terjadi tabrakan.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Lookup(k): periksa T₁[h₁(k)] == k atau T₂[h₂(k)] == k; biaya kasus terburuk = 2 pemeriksaan = O(1). Insert(k): jika T₁[h₁(k)] kosong, simpan di sana; jika tidak, tukar k dengan penghuni x di T₁[h₁(k)], lalu coba tempatkan x di T₂[h₂(x)], dan seterusnya bergantian.</p>
<h4>Contoh &amp; latihan</h4>
<p>Misal m/2 = 5, h₁(A)=1, h₂(A)=3; h₁(B)=1, h₂(B)=4; h₁(C)=1, h₂(C)=2. Sisip A → T₁[1]. Sisip B → tabrak A di T₁[1], B masuk T₁[1] dan A diusir ke T₂[h₂(A)]=T₂[3]. Sisip C → tabrak B di T₁[1], C masuk T₁[1], B diusir ke T₂[4]. Lookup A, B, atau C cukup cek maksimal 2 slot. Latihan: Telusuri langkah penyisipan berurutan X(h₁=0, h₂=2), Y(h₁=0, h₂=1), Z(h₁=2, h₂=1), W(h₁=0, h₂=1) pada dua tabel masing-masing berukuran 4.</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada model klasik dua tabel; analisis siklus pengusiran dan penggunaan stash dibahas pada Subbab B serta varian konkuren di Bab 16 Subbab D.</p>
<h4>Keterkaitan</h4>
<p>Mengatasi batas atas kasus terburuk probe yang ditemukan pada Bab 5–6 dan menjadi dasar varian konkuren Bab 16 Subbab D. Rujukan: Cormen dkk., Introduction to Algorithms, Edisi ke-4 (2022), §11.4; Goodrich dkk., Data Structures and Algorithms in Java, Edisi ke-6 (2014), §10.2.2.</p>
<h4>Kesalahan umum</h4>
<p>Memakai fungsi hash h₁ dan h₂ yang berkorelasi atau identik, yang langsung menciptakan siklus pengusiran berulang hanya dengan dua kunci pada slot yang sama.</p>
</details>
<details>
<summary><h3>B. Siklus Pengusiran, Ambang Load Factor ~50%, dan Stash</h3></summary>
<p><strong>Catatan:</strong> Mendeteksi loop tak berujung pada Cuckoo Hashing serta menstabilkannya.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menganalisis terbentuknya siklus pada graf cuckoo, batas load factor α &lt; 0,5, serta peran stash kecil dan rehash.</p>
<h4>Poin bahasan</h4>
<ul><li>Representasi graf bipartit cuckoo: simpul adalah slot, sisi (h₁(k), h₂(k)) adalah kunci.</li><li>Syarat kegagalan: komponen terhubung memiliki lebih dari satu siklus (lebih banyak sisi dari simpul).</li><li>Batas teoretis α &lt; 0,5 untuk dua tabel (1 pilihan/slot) vs kenaikan ke ~0,91 dengan 4-way bucketized cuckoo.</li><li>Penggunaan stash berkapasitas konstan (misal 2–4 slot) untuk menekan peluang rehash pemicu siklus.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Graf Cuckoo G = (V, E) adalah graf bipartit dengan V = T₁ ∪ T₂ dan setiap kunci k membentuk sisi e_k = (h₁(k), h₂(k)). Penyisipan berhasil jika setiap komponen terhubung dalam G berbentuk pohon atau unicyclic (maksimal 1 siklus).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Batas iterasi pengusiran MaxLoop ≈ ⌈6 · log₂ m⌉. Jika jumlah perpindahan melebihi MaxLoop, terdeteksi siklus ganda atau rantai buntu; kunci dimasukkan ke stash S (kapasitas s ≈ 4) atau memicu rehash dengan benih hash baru (h₁', h₂'). Untuk k = 2 tabel, syarat stabilitas adalah α &lt; 0,5.</p>
<h4>Contoh &amp; latihan</h4>
<p>Jika 3 kunci A, B, C hanya memetakan ke 2 simpul T₁[2] dan T₂[4] (atau 4 kunci memetakan ke 3 simpul membentuk 2 siklus), setiap pengusiran memutar kembali ke kunci awal. Menambahkan stash S berukuran 4 menurunkan probabilitas rehash dini dari O(1/m) menjadi O(1/m⁵). Latihan: Buktikan dengan prinsip lubang merpati mengapa 4 kunci yang seluruhnya hanya memiliki kandidat pada {T₁[0], T₁[1], T₂[0]} pasti gagal disisipkan tanpa stash.</p>
<h4>Batas Cakupan</h4>
<p>Membahas stabilitas struktural Cuckoo Hashing statis dan dinamis; penghindaran loop pada lingkungan multi-thread dibahas pada Bab 16 Subbab D.</p>
<h4>Keterkaitan</h4>
<p>Melanjutkan mekanisme dasar Cuckoo Hashing pada Subbab A dan melengkapi analisis siklus dibanding Robin Hood pada Bab 6. Rujukan: Cormen dkk., Introduction to Algorithms, Edisi ke-4 (2022), §11.4; Knuth, The Art of Computer Programming Vol. 3, Edisi ke-2 (1998), §6.4.</p>
<h4>Kesalahan umum</h4>
<p>Membiarkan loop pengusiran berjalan tanpa batas MaxLoop, yang menyebabkan program hang (infinite loop) saat tabel mendekati batas α = 0,5 atau saat muncul dua siklus dalam satu komponen.</p>
</details>
<details>
<summary><h3>C. Hopscotch Hashing dan Lokalitas Lingkungan H-Bit</h3></summary>
<p><strong>Catatan:</strong> Menggabungkan lookup dekat cache-line dengan load factor tinggi di atas 90%.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menjelaskan cara Hopscotch Hashing menjaga setiap kunci tetap berada dalam jarak H slot dari home bucket-nya.</p>
<h4>Poin bahasan</h4>
<ul><li>Invariansi neighborhood: kunci dengan home bucket i harus berada pada [i, i + H − 1] mod m.</li><li>Bitmap H-bit (misal H = 32) di setiap slot i untuk melacak penghuni milik bucket i.</li><li>Strategi geser mundur (backward swap) mencari slot kosong dari posisi jauh masuk ke dalam jendela H.</li><li>Keunggulan cache locality: seluruh kandidat berada dalam 1–2 cache line CPU.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Hopscotch Hashing adalah skema open addressing yang membatasi jarak perpindahan setiap kunci maksimal H − 1 slot dari home index-nya, menggunakan bitmap hop_info berlebar H bit pada setiap bucket.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Lookup(k): hitung i = h(k); baca bitmap hop_info[i]; hanya slot i + d di mana bit ke-d bernilai 1 yang diperiksa (maksimal H bit, umumnya H = 32 cocok dengan 1 cache line atau 2 cache line). Insert(k): cari slot kosong j ≥ i secara linear; jika j − i ≥ H, cari slot y dalam [j − H + 1, j − 1] yang home-nya i_y memenuhi j − i_y &lt; H, lalu tukar isi y ke j untuk mendekatkan slot kosong ke i.</p>
<h4>Contoh &amp; latihan</h4>
<p>Misal H = 4, home i = 2, namun slot 2, 3, 4, 5 penuh sehingga slot kosong terdekat adalah j = 6 (jarak 4 ≥ H). Jika penghuni di slot 4 memiliki home i_y = 3, jarak ke j = 6 adalah 6 − 3 = 3 &lt; 4; kita geser penghuni slot 4 ke slot 6 dan update hop_info[3], sehingga slot 4 kini kosong dan berada dalam jendela [2, 5] milik i = 2. Latihan: Dengan H = 4 dan isi slot [2: home 2, 3: home 2, 4: home 3, 5: home 4, 6: kosong], tunjukkan langkah pemindahan kunci saat menyisipkan kunci baru ber-home 2 dan perbarui bitmap hop_info.</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada prinsip Hopscotch sekuensial; versi konkuren dengan segmentasi kunci dibahas secara umum pada konsep lock striping Bab 16.</p>
<h4>Keterkaitan</h4>
<p>Menggabungkan kedekatan slot linear probing Bab 5 dengan batas jarak terjamin seperti Cuckoo pada Subbab A–B. Rujukan: Herlihy &amp; Shavit, The Art of Multiprocessor Programming (2012/2020), §13.4; Knuth, The Art of Computer Programming Vol. 3, Edisi ke-2 (1998), §6.4.</p>
<h4>Kesalahan umum</h4>
<p>Lupa memperbarui bitmap hop_info pada slot home asal saat memindahkan penghuni mundur ke slot kosong, yang membuat kunci tersebut tak terdeteksi oleh lookup meskipun masih ada di dalam larik.</p>
</details>
<details>
<summary><h3>D. Static Perfect Hashing (Skema FKS Dua Tingkat)</h3></summary>
<p><strong>Catatan:</strong> Menghapus collision secara mutlak pada himpunan kunci statis dalam memori O(n).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Merancang tabel hash sempurna dua tingkat FKS untuk menjamin lookup O(1) worst-case dengan ruang total O(n).</p>
<h4>Poin bahasan</h4>
<ul><li>Mengapa tabel tunggal bebas collision butuh ukuran Ω(n²) berdasarkan Paradoks Ulang Tahun.</li><li>Ide FKS (Fredman–Komlós–Szemerédi): tingkat pertama memakai m = n bucket dari keluarga universal.</li><li>Tingkat kedua di tiap bucket j memakai ukuran m_j = n_j² dan fungsi hash universal lokal h_j tanpa tabrakan.</li><li>Bukti ruang total E[∑ n_j²] &lt; 2n sehingga ruang total tetap O(n).</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Perfect Hashing adalah fungsi hash injektif pada himpunan statis S berukuran n sehingga setiap elemen menempati slot unik tanpa collision (0 probe tambahan). Skema FKS mencapai ini dengan dua lapis keluarga fungsi hash universal.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Tingkat 1: pilih h ∈ H memetakan S ke [0, n−1] sehingga ∑_{j=0}^{n−1} n_j² &lt; 2n (dijamin oleh Properti Universal dengan peluang ≥ 1/2). Tingkat 2: untuk tiap bucket j dengan n_j &gt; 0, alokasikan sub-tabel S_j berukuran m_j = n_j² dan pilih h_j ∈ H hingga h_j injektif pada S_j (peluang sukses tiap percobaan ≥ 1/2).</p>
<h4>Contoh &amp; latihan</h4>
<p>Diberikan himpunan statis n = 4 kunci dengan sebaran bucket tingkat-1: n₀ = 2, n₁ = 0, n₂ = 1, n₃ = 1. Jumlah kuadrat ∑ n_j² = 2² + 0² + 1² + 1² = 6 &lt; 2·4 = 8 (lolos syarat). Sub-tabel tingkat-2 dialokasikan berukuran m₀ = 4, m₁ = 0, m₂ = 1, m₃ = 1 (total 6 slot + 4 pointer tingkat-1). Lookup hanya butuh 2 evaluasi hash tanpa loop. Latihan: Untuk himpunan statis n = 6 kunci dengan sebaran bucket tingkat-1 (3, 1, 2, 0, 0, 0), periksa apakah ∑ n_j² &lt; 2n terpenuhi dan hitung total slot tingkat-2 yang dialokasikan.</p>
<h4>Batas Cakupan</h4>
<p>Terbatas pada himpunan kunci statis (read-only setelah dibangun); kasus penyisipan dinamis tidak didukung tanpa membangun ulang.</p>
<h4>Keterkaitan</h4>
<p>Mengaplikasikan keluarga fungsi hash universal dari Bab 3 Subbab A dan menjadi dasar kompresi kamus statis pada Subbab E. Rujukan: Cormen dkk., Introduction to Algorithms, Edisi ke-4 (2022), §11.5; Knuth, The Art of Computer Programming Vol. 3, Edisi ke-2 (1998), §6.4.</p>
<h4>Kesalahan umum</h4>
<p>Menerapkan FKS untuk data yang sering mengalami insert/delete; perubahan satu kunci dapat merusak injektivitas sub-tabel m_j = n_j² dan memaksa rekonstruksi.</p>
</details>
<details>
<summary><h3>E. Minimal Perfect Hash Function (MPHF) untuk Kamus Statis</h3></summary>
<p><strong>Catatan:</strong> Memetakan n kunci statis tepat ke indeks [0, n−1] tanpa slot kosong.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Memahami cara kerja dan pemanfaatan Minimal Perfect Hash Function untuk mengindeks kamus statis dengan overhead bit minimal.</p>
<h4>Poin bahasan</h4>
<ul><li>Definisi bijeksi: tepat n kunci dipetakan ke [0, n−1] (load factor α = 1,0).</li><li>Batas bawah informasi teoretis: minimal log₂(e) ≈ 1,44 bit per kunci untuk menyimpan deskripsi fungsi.</li><li>Prinsip konstruksi praktis (CHD / BBHash / RecSplit): pemecahan bucket atau bitmap berlapis.</li><li>Penerapan pada kamus kata kunci kompilator, tabel rute statis, dan indeks genomika.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Minimal Perfect Hash Function (MPHF) adalah fungsi bijektif h: S → {0, 1, ..., n−1} untuk himpunan statis S beranggotakan n kunci, sehingga tidak ada collision maupun slot kosong yang terbuang.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Overhead penyimpanan deskripsi MPHF praktis berkisar antara 1,5 hingga 3 bit per kunci (dibandingkan batas bawah teoretis log₂(e) ≈ 1,4427 bit/kunci). Pada metode bucket-displacement (CHD), himpunan S dipecah ke m' bucket kecil lalu setiap bucket diberi parameter penggeser d_j yang menghasilkan slot bebas tabrakan pada bitmap tujuan.</p>
<h4>Contoh &amp; latihan</h4>
<p>Misal kamus statis berisi 1.000.000 URL atau kata kunci yang masing-masing rata-rata 32 byte (32 MB). Menyimpan hash table standar pada α = 0,5 butuh slot pointer tambahan (~16 MB), sedangkan MPHF (~2,5 bit/kunci ≈ 312 KB) langsung memetakan setiap kunci ke indeks larik padat [0 .. 999.999] secara O(1). Latihan: Hitung selisih kebutuhan memori metadata antara tabel open addressing berkapasitas m = 2n (8 byte pointer/slot) dan struktur MPHF (2,5 bit/kunci) untuk 4.000.000 kunci statis.</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada konsep, batas informasi, dan kegunaan MPHF; tidak membahas detail bukti kombinatorial hipergraf acak.</p>
<h4>Keterkaitan</h4>
<p>Memperluas FKS dari Subbab D ke kasus α = 1,0 dan relevan dengan compiler symbol table statis pada Bab 12 Subbab A. Rujukan: Knuth, The Art of Computer Programming Vol. 3, Edisi ke-2 (1998), §6.4; Cormen dkk., Introduction to Algorithms, Edisi ke-4 (2022), §11.5.</p>
<h4>Kesalahan umum</h4>
<p>Menggunakan MPHF untuk mengecek keanggotaan (membership test) kunci asing di luar himpunan S; MPHF tetap akan mengembalikan indeks valid [0, n−1] untuk kunci asing sehingga tetap perlu memverifikasi kunci asli pada indeks tersebut.</p>
</details>
</details>

<details>
<summary><h2>Bab 9: Hash Index pada Penyimpanan Disk dan Basis Data</h2></summary>
<p><strong>Catatan:</strong> Bab ini menjembatani teori hash table ke sistem basis data berorientasi halaman disk, mulai dari hashing statis hingga Bitcask dan batasannya terhadap range query.</p>
<details>
<summary><h3>A. Static Disk Hashing dan Halaman Overflow</h3></summary>
<p><strong>Catatan:</strong> Mengadaptasi bucket hash ke blok penyimpanan disk berkapasitas halaman tetap.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Merancang tata letak hash berbasis halaman disk serta menghitung dampak I/O saat terjadi rantai halaman overflow.</p>
<h4>Poin bahasan</h4>
<ul><li>Perbedaan fundamental RAM (nanodetik, byte-addressable) vs SSD/HDD (mikro/milidetik, page-addressable 4 KB–16 KB).</li><li>Setiap bucket dipetakan ke satu halaman disk primer yang menampung b rekaman.</li><li>Rantai halaman overflow ketika satu bucket menerima lebih dari b rekaman.</li><li>Degradasi I/O saat pertumbuhan data memicu rehash seluruh file disk.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Static Disk Hashing mengalokasikan M buah halaman bucket tetap di disk, di mana setiap halaman berukuran P byte mampu menampung f_b = ⌊P / r⌋ rekaman (blocking factor). Rekaman berlebih dirantai ke overflow page terpisah.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Jumlah I/O pembacaan untuk mencari kunci di bucket dengan rantai k halaman overflow adalah 1 + k disk read. Kapasitas efektif tanpa overflow adalah M · f_b rekaman. Rehash penuh file disk memerlukan pembacaan seluruh M halaman dan penulisan ulang M' halaman baru.</p>
<h4>Contoh &amp; latihan</h4>
<p>Sebuah halaman disk 4.096 byte menyimpan rekaman 128 byte (header 64 byte): f_b = ⌊(4.096 − 64) / 128⌋ = 31 rekaman per bucket. Dengan M = 1.000 bucket, kapasitas ideal adalah 31.000 rekaman. Jika sebuah bucket menerima 70 rekaman, pencarian item di ujung rantai membutuhkan 1 + ⌈(70 − 31)/31⌉ = 3 kali pembacaan halaman disk. Latihan: Hitung blocking factor f_b dan jumlah disk read kasus terburuk untuk halaman 8.192 byte (header 128 byte), ukuran rekaman 256 byte, dan bucket terisi 80 rekaman.</p>
<h4>Batas Cakupan</h4>
<p>Terbatas pada struktur hash berbasis blok disk statis; pertumbuhan dinamis disk dibahas pada Extendible Hashing (Subbab B) dan Linear Hashing (Subbab C).</p>
<h4>Keterkaitan</h4>
<p>Mengadaptasi separate chaining Bab 4 ke media halaman disk serta menjadi motivasi langsung bagi skema dinamis pada Subbab B–C. Rujukan: Silberschatz dkk., Database System Concepts, Edisi ke-7 (2019), Bab 14; Kleppmann, Designing Data-Intensive Applications (2017), Bab 3.</p>
<h4>Kesalahan umum</h4>
<p>Memilih M terlalu kecil pada awal pembuatan tabel disk sehingga seluruh bucket cepat membentuk rantai overflow panjang dan memaksa downtime untuk reorganisasi file penuh.</p>
</details>
<details>
<summary><h3>B. Extendible Hashing: Direktori, Global Depth, dan Local Depth</h3></summary>
<p><strong>Catatan:</strong> Memecah satu bucket disk yang penuh tanpa memindahkan bucket lainnya.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mensimulasikan penyisipan dan pemecahan bucket pada Extendible Hashing menggunakan direktori biner, global depth, dan local depth.</p>
<h4>Poin bahasan</h4>
<ul><li>Direktori berukuran 2^d menunjuk ke halaman bucket disk; d adalah global depth.</li><li>Setiap bucket menyimpan local depth i ≤ d yang menandai jumlah bit hash yang dipakai bersama.</li><li>Bucket split (i &lt; d): alokasi 1 bucket baru, naikkan i ← i + 1, distribusikan ulang hanya 1 bucket tersebut.</li><li>Directory doubling (i == d): gandakan direktori menjadi 2^(d+1) pointer di RAM sebelum memecah bucket.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Extendible Hashing menggunakan direktori pointer di memori berindeks d bit prefiks (atau sufiks) nilai hash (global depth d), dengan setiap bucket memiliki local depth i (i ≤ d) yang menyatakan banyaknya pointer direktori 2^(d−i) yang menunjuk kepadanya.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Aturan split saat bucket B (local depth i) penuh: (1) Jika i &lt; d, buat bucket B', naikkan i menjadi i + 1 pada B dan B', pisahkan rekaman B berdasarkan bit ke-(i+1), lalu arahkan setengah pointer direktori dari B ke B'. (2) Jika i == d, gandakan direktori (d ← d + 1, ukuran 2^d menjadi 2^(d+1) dengan menyalin pointer), lalu lakukan split seperti langkah (1).</p>
<h4>Contoh &amp; latihan</h4>
<p>Misal kapasitas bucket = 2, d = 1 (direktori [0, 1]) memakai prefiks bit MSB 3-bit: B₀ (i=1) berisi {001, 011} dan B₁ (i=1) berisi {101}. Sisip 010 ke B₀ (penuh, i=1 == d=1): direktori digandakan ke d=2 ([00, 01, 10, 11]), B₀ dipecah menjadi B₀₀ (i=2: prefiks 00 → {001}) dan B₀₁ (i=2: prefiks 01 → {011, 010}), sementara pointer 10 dan 11 tetap menunjuk B₁ (i=1). Latihan: Lakukan simulasi Extendible Hashing (kapasitas bucket = 2, pakai 3 bit MSB) untuk urutan penyisipan hash biner: 000, 001, 100, 010, 110.</p>
<h4>Batas Cakupan</h4>
<p>Membahas direktori biner dinamis; penggabungan bucket (coalescing) saat penghapusan mengikuti aturan kebalikan dari split.</p>
<h4>Keterkaitan</h4>
<p>Mengatasi reorganisasi seluruh file pada Subbab A dan dibandingkan langsung dengan pendekatan tanpa direktori pada Subbab C. Rujukan: Silberschatz dkk., Database System Concepts, Edisi ke-7 (2019), Bab 14; Knuth, The Art of Computer Programming Vol. 3, Edisi ke-2 (1998), §6.4.</p>
<h4>Kesalahan umum</h4>
<p>Menggandakan seluruh halaman data di disk saat directory doubling; padahal hanya larik pointer direktori yang digandakan, sedangkan isi bucket selain yang penuh tidak disentuh.</p>
</details>
<details>
<summary><h3>C. Linear Hashing: Split Bertahap Tanpa Direktori</h3></summary>
<p><strong>Catatan:</strong> Mengembangkan file hash disk secara mulus satu bucket demi satu bucket.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menjelaskan mekanisme Linear Hashing dengan level i, pointer split s, dan fungsi hash berganda h_i serta h_{i+1}.</p>
<h4>Poin bahasan</h4>
<ul><li>Menghilangkan struktur direktori terpisah agar seluruh akses hanya butuh 1 I/O primer.</li><li>Penggunaan dua fungsi hash aktif: h_i(k) = g(k) mod (N·2^i) dan h_{i+1}(k) = g(k) mod (N·2^(i+1)).</li><li>Pointer split s bergerak urut dari 0 ke N·2^i − 1 setiap kali kondisi beban tercapai.</li><li>Rantai overflow diizinkan sementara pada bucket lain hingga giliran pointer s tiba.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Linear Hashing memperluas jumlah bucket secara berurutan dari indeks s = 0 hingga N·2^i − 1 pada level i. Pencarian memakai h_i(k); jika hasilnya b &lt; s, evaluasi ulang menggunakan h_{i+1}(k) karena bucket b telah dipecah pada putaran ini.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Algoritma Lookup(k): b = h_i(k); jika b &lt; s maka b = h_{i+1}(k); cari di bucket b. Saat split dipicu (misal α &gt; α_max atau muncul halaman overflow): pecah bucket di posisi s (bukan bucket yang memicu overflow!), alokasikan bucket s + N·2^i, distribusikan isi bucket s dengan h_{i+1}, lalu s ← s + 1. Jika s == N·2^i, reset s ← 0 dan naikkan i ← i + 1.</p>
<h4>Contoh &amp; latihan</h4>
<p>Misal N = 2, level i = 0, s = 0 (bucket 0 dan 1 aktif, h₀(k) = k mod 2, h₁(k) = k mod 4). Saat bucket 1 menerima rekaman berlebih hingga memicu split: yang dipecah adalah bucket s = 0 menjadi bucket 0 dan bucket 2 memakai k mod 4, lalu s menjadi 1 (bucket 1 masih sementara punya overflow hingga split berikutnya). Latihan: Lanjutkan contoh di atas: bila s = 1, bucket 0 berisi {4, 8} dan bucket 1 berisi {1, 3, 5}, tunjukkan hasil akhir isi bucket 0, 1, 2, 3 setelah split berikutnya terjadi pada bucket s = 1.</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada mekanisme split terurut dan fungsi hash dua level; tidak membahas penguncian halaman disk konkuren.</p>
<h4>Keterkaitan</h4>
<p>Menjadi alternatif langsung tanpa direktori terhadap Extendible Hashing pada Subbab B. Rujukan: Silberschatz dkk., Database System Concepts, Edisi ke-7 (2019), Bab 14; Kleppmann, Designing Data-Intensive Applications (2017), Bab 3.</p>
<h4>Kesalahan umum</h4>
<p>Memecah bucket yang mengalami overflow alih-alih bucket yang ditunjuk pointer s; hal ini merusak aturan pencarian b &lt; s sehingga rekaman menjadi hilang.</p>
</details>
<details>
<summary><h3>D. Log-Structured Hash Index (Model Bitcask)</h3></summary>
<p><strong>Catatan:</strong> Menggabungkan penulisan append-only berkecepatan tinggi dengan indeks hash di RAM.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menjelaskan arsitektur mesin penyimpanan key-value berbasis append-only log dan hash index in-memory seperti Bitcask.</p>
<h4>Poin bahasan</h4>
<ul><li>Semua operasi write dan update ditulis berurutan (append-only) ke segmen log aktif di disk.</li><li>Hash index di RAM memetakan tiap kunci ke (file_id, offset, value_size, timestamp).</li><li>Lookup hanya butuh tepat 1 kali disk seek/read karena offset byte di disk diketahui pasti.</li><li>Proses compaction di latar belakang untuk membuang entri lama yang tertimpa atau terhapus (tombstone).</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Log-Structured Hash Index (Bitcask) adalah struktur penyimpanan hibrida di mana nilai data berada di berkas log append-only di disk, sedangkan tabel hash di memori menyimpan penunjuk alamat fisik (file_id, value_pos, value_sz) untuk setiap kunci.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Write(k, v): tulis rekaman ke akhir segmen log aktif → peroleh offset pos → perbarui HashDir[k] = (seg_id, pos, len(v)). Read(k): baca (seg_id, pos, sz) dari HashDir[k] → lakukan 1 operasi pread(seg_id, pos, sz) di disk. Delete(k): tulis rekaman tombstone ke log dan hapus k dari HashDir.</p>
<h4>Contoh &amp; latihan</h4>
<p>Sebuah sistem menyimpan 10 juta kunci (rata-rata kunci 24 byte, metadata pointer 16 byte + overhead hash table ≈ 56 byte/entri = 560 MB di RAM) dan nilai berukuran rata-rata 2 KB (total data 20 GB di disk). Penulisan append-only mencapai throughput sekuensial SSD penuh (~500 MB/s), sementara pembacaan kunci mana pun selalu selesai dalam 1 kali random read disk. Latihan: Hitung kebutuhan RAM minimum untuk indeks Bitcask yang mengelola 50 juta kunci dengan rata-rata panjang kunci 32 byte, metadata pointer 16 byte, dan overhead tabel hash 24 byte per entri.</p>
<h4>Batas Cakupan</h4>
<p>Terbatas pada arsitektur single-node Bitcask; tidak membahas konsensus terdistribusi atau struktur LSM-Tree/SSTable.</p>
<h4>Keterkaitan</h4>
<p>Menghubungkan konsep hash table in-memory Bab 4–7 dengan penyimpanan disk tahan banting pada Subbab A–C dan dibandingkan batasannya pada Subbab E. Rujukan: Kleppmann, Designing Data-Intensive Applications (2017), Bab 3; Silberschatz dkk., Database System Concepts, Edisi ke-7 (2019), Bab 14.</p>
<h4>Kesalahan umum</h4>
<p>Menggunakan arsitektur Bitcask ketika total seluruh kunci (bukan nilainya) melebihi kapasitas RAM yang tersedia, atau ketika beban kerja membutuhkan range scan terurut.</p>
</details>
<details>
<summary><h3>E. Hash Index vs Struktur Indeks Terurut (Batas Cakupan ke Buku 04)</h3></summary>
<p><strong>Catatan:</strong> Mengidentifikasi kapan indeks hash unggul mutlak dan kapan harus berhenti di batas cakupan Buku 03.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membandingkan kapabilitas hash index dengan indeks terurut guna menentukan kecocokan pola kueri basis data.</p>
<h4>Poin bahasan</h4>
<ul><li>Keunggulan hash index: kesetaraan persis (WHERE id = 42) dalam O(1) tanpa penelusuran tingkat.</li><li>Keterbatasan mutlak hash index: tidak mendukung kueri rentang (BETWEEN, &lt;, &gt;), ORDER BY, atau pencocokan prefiks (LIKE 'abc%').</li><li>Batas cakupan: struktur indeks berbasis pohon (seperti B-Tree dan varian tree lainnya) merupakan bahasan Buku 04.</li><li>Kriteria keputusan: gunakan hash index untuk point-lookup padat dan memori cukup.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Point query adalah kueri pencocokan kesetaraan persis (k == target), sedangkan range query adalah kueri yang meminta seluruh rekaman dalam selang terurut [k_min, k_max] atau terurut berdasarkan kunci.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Kompleksitas Hash Index: point query O(1) rata-rata, range query O(n) karena seluruh tabel harus dipindai akibat sifat penyebaran acak fungsi hash (avalanche effect). Untuk indeks terurut yang menjaga urutan kunci, pencarian rentang dapat menghindari pemindaian penuh tabel.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada tabel transaksi 100 juta baris, kueri SELECT * FROM users WHERE user_id = 98124 memanfaatkan hash index dengan 1 akses bucket. Sebaliknya, kueri SELECT * FROM orders WHERE created_at &gt;= '2026-01-01' tidak dapat memakai hash index karena hash('2026-01-01') dan hash('2026-01-02') tersebar acak, sehingga database terpaksa melakukan full table scan 100 juta baris. Latihan: Klasifikasikan empat kueri berikut apakah cocok untuk Hash Index atau membutuhkan struktur terurut (Buku 04): (1) cek sesi token UUID, (2) cari produk harga Rp50.000–Rp100.000, (3) ambil 10 skor tertinggi, (4) lookup kode pos eksak.</p>
<h4>Batas Cakupan</h4>
<p>Menegaskan Batas Cakupan Buku 03: TIDAK membahas struktur, algoritma, atau penyeimbangan tree (B-Tree/BST dibahas di Buku 04).</p>
<h4>Keterkaitan</h4>
<p>Merangkum implikasi aplikasi basis data Bab 9 Subbab A–D dan menjadi pengantar batas ke matriks keputusan Bab 18 Subbab B serta Buku 04. Rujukan: Kleppmann, Designing Data-Intensive Applications (2017), Bab 3; Silberschatz dkk., Database System Concepts, Edisi ke-7 (2019), Bab 14.</p>
<h4>Kesalahan umum</h4>
<p>Menciptakan HASH INDEX di SQL untuk kolom tanggal atau harga dengan harapan mempercepat kueri BETWEEN, yang berujung pada kegagalan penggunaan indeks oleh query planner.</p>
</details>
</details>

<details>
<summary><h2>Bab 10: Aplikasi Algoritmik Hash Table dan Hash Set</h2></summary>
<p><strong>Catatan:</strong> Bab ini merangkum pola algoritmik klasik berbasis Hash Map dan Hash Set—dari operasi himpunan hingga Rabin–Karp rolling hash.</p>
<details>
<summary><h3>A. Operasi Dictionary (Map) dan Himpunan (Set) dalam O(n + m)</h3></summary>
<p><strong>Catatan:</strong> Mengubah operasi himpunan kuadratik menjadi pemrosesan linier lewat tabel hash.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mengimplementasikan operasi irisan (intersection), gabungan (union), dan selisih (difference) dua koleksi menggunakan Hash Set dalam O(n + m).</p>
<h4>Poin bahasan</h4>
<ul><li>Perbedaan Dictionary/Map (key → value) dan Set (hanya key unik tanpa payload).</li><li>Strategi membangun Set dari koleksi lebih kecil min(n, m) untuk menghemat RAM.</li><li>Penghapusan duplikat serta uji keanggotaan O(1) rata-rata pada dataset besar.</li><li>Kasus terburuk O(n·m) jika fungsi hash diserang collision, dan mitigasinya.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Hash Map memetakan kunci unik ke nilai terkait, sedangkan Hash Set merepresentasikan himpunan matematis S dengan operasi dasar add(x), remove(x), dan contains(x) berbiaya rata-rata O(1).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Intersection(A, B) untuk |A|=n, |B|=m: bangun S = HashSet(A_min) dengan biaya O(min(n, m)), lalu iterasi elemen x ∈ B_max dan cek x ∈ S. Total waktu rata-rata Θ(n + m) dan ruang tambahan Θ(min(n, m)) — jauh lebih cepat dari nested loop O(n·m).</p>
<h4>Contoh &amp; latihan</h4>
<p>Diberikan daftar ID pelanggan A (n = 1.000) dan B (m = 100.000). Jika Set dibangun dari A (1.000 entri, ~64 KB) lalu 100.000 elemen B dicek terhadap A, total operasi ≈ 101.000 langkah (~1 ms), dibanding nested loop 100.000.000 langkah (~300 ms). Latihan: Rancang algoritma selisih simetris (A Δ B) dua larik berukuran n dan m menggunakan Hash Set, serta hitung kompleksitas waktu dan ruangnya.</p>
<h4>Batas Cakupan</h4>
<p>Membahas operasi himpunan berbasis hash di memori utama; operasi join relasional skala disk dibahas pada Bab 12 Subbab D.</p>
<h4>Keterkaitan</h4>
<p>Mengaplikasikan struktur dictionary Bab 1 dan 4 pada algoritma himpunan dasar serta menjadi fondasi pola frekuensi pada Subbab B. Rujukan: Goodrich dkk., Data Structures and Algorithms in Java, Edisi ke-6 (2014), §10.1 &amp; §10.5; Sedgewick &amp; Wayne, Algorithms, Edisi ke-4 (2011), §3.4.</p>
<h4>Kesalahan umum</h4>
<p>Membangun Hash Set dari himpunan yang lebih besar (100.000 elemen alih-alih 1.000 elemen) saat menghitung irisan, yang memboroskan memori 100× lipat dan menurunkan lokalitas cache.</p>
</details>
<details>
<summary><h3>B. Penghitungan Frekuensi dan Pengelompokan Anagram (Canonical Key)</h3></summary>
<p><strong>Catatan:</strong> Menghitung histogram elemen dan menyatukan ekuivalensi lewat kunci kanonik.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menggunakan Hash Map sebagai tabel frekuensi O(n) dan merancang kunci kanonik untuk mengelompokkan anagram.</p>
<h4>Poin bahasan</h4>
<ul><li>Pola penghitung frekuensi: map[x] = map.get(x, 0) + 1 dalam satu lintasan O(n).</li><li>Konstruksi kunci kanonik untuk anagram: string terurut atau vektor hitung 26 huruf.</li><li>Perbandingan kompleksitas pengelompokan n kata berpanjang k: O(n·k log k) vs O(n·k).</li><li>Penerapan pada pencarian elemen mayoritas, modus, dan deteksi duplikat.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Tabel frekuensi adalah Hash Map yang memetakan setiap item x ke jumlah kemunculannya c(x) ∈ ℕ⁺. Kunci kanonik κ(x) adalah representasi tunggal yang bernilai identik bagi semua anggota dalam satu kelas ekuivalensi.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk n string berpanjang rata-rata k dengan alfabet Σ (|Σ| = 26): (1) Kunci urut-karakter memakan O(n · k log k); (2) Kunci vektor frekuensi 26-bilangan memakan O(n · (k + |Σ|)) = O(n · k) untuk k besar. Pengambilan nilai tertinggi (top-1) memakan O(u) dengan u ≤ n jumlah kunci unik.</p>
<h4>Contoh &amp; latihan</h4>
<p>Kelompok kata ["eat", "tea", "tan", "ate", "nat", "bat"]: dengan kunci kanonik vektor huruf, "eat", "tea", dan "ate" menghasilkan kunci sama "#1#0#0#0#1...#1" (a:1, e:1, t:1) sehingga masuk satu bucket, sementara "tan" &amp; "nat" berbagi kunci lain, dan "bat" berdiri sendiri — selesai dalam 1 lintasan. Latihan: Rancang kunci kanonik dan telusuri isi Hash Map untuk mengelompokkan anagram dari daftar ["kasur", "rusak", "suka", "kaus", "rakus"].</p>
<h4>Batas Cakupan</h4>
<p>Terbatas pada kunci kanonik string dan histogram di RAM; agregasi terdistribusi skala besar dibahas pada Bab 12 Subbab E.</p>
<h4>Keterkaitan</h4>
<p>Memperluas pola Hash Map dari Subbab A dan mendasari teknik prefix sum pada Subbab C. Rujukan: Cormen dkk., Introduction to Algorithms, Edisi ke-4 (2022), §11.2; Skiena, The Algorithm Design Manual, Edisi ke-3 (2020), §3.7.</p>
<h4>Kesalahan umum</h4>
<p>Memakai kunci hasil perkalian bilangan prima per huruf tanpa aritmetika modular yang hati-hati, yang cepat mengalami integer overflow 64-bit pada kata panjang dan memicu false positive anagram.</p>
</details>
<details>
<summary><h3>C. Pola Two-Sum dan Prefix Sum + Hash Map</h3></summary>
<p><strong>Catatan:</strong> Mengganti pencarian pasangan bersarang O(n²) dengan lookup komplemen O(1).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menyelesaikan masalah Two-Sum dan Subarray Sum Equals K dalam waktu linier O(n) menggunakan tabel hash.</p>
<h4>Poin bahasan</h4>
<ul><li>Transformasi syarat a + b = T menjadi pencarian komplemen T − a di Hash Map.</li><li>Pentingnya urutan cek-lalu-simpan untuk mencegah pemakaian indeks elemen yang sama dua kali.</li><li>Kombinasi Prefix Sum P[i] dan Hash Map frekuensi untuk mencari sub-larik berjumlah K.</li><li>Penanganan angka negatif yang tidak bisa diselesaikan dengan sliding window biasa.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Pada teknik komplemen hash, untuk setiap elemen ke-i bernilai x, kita mencari apakah komplemen target c = T − x sudah tersimpan dalam tabel hash. Pada Prefix Sum P[i] = ∑_{t=0}^i A[t], sub-larik (j, i] berjumlah K jika dan hanya jika P[j] = P[i] − K.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Algoritma Subarray Sum = K: inisialisasi freq = {0: 1}, pref = 0, count = 0. Untuk tiap x ∈ A: pref += x; count += freq.get(pref − K, 0); freq[pref] = freq.get(pref, 0) + 1. Kompleksitas waktu O(n), ruang O(n).</p>
<h4>Contoh &amp; latihan</h4>
<p>Larik A = [3, 4, −7, 1, 3, 3, 1, −4] dengan K = 7: nilai pref berturut-turut [3, 7, 0, 1, 4, 7, 8, 4]. Saat di indeks 1 (pref=7), pref−K = 0 ada di freq (freq[0]=1) → count=1 ([3,4]). Saat di indeks 5 (pref=7), freq[0]=2 → tambah 2 sub-larik ([3,4,−7,1,3,3] dan [1,3,3]). Total ditemukan 4 sub-larik dalam O(n). Latihan: Telusuri tabel freq dan total count untuk larik A = [1, 2, 1, −1, 2] dengan target K = 3 menggunakan algoritma Prefix Sum + Hash Map.</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada variasi 1D Two-Sum dan Prefix Sum; tidak membahas kasus multi-dimensi atau struktur segmentasi.</p>
<h4>Keterkaitan</h4>
<p>Menggunakan tabel frekuensi Subbab B untuk menyelesaikan masalah sub-larik O(n) dan terkait dengan memoization DP pada Subbab E. Rujukan: Skiena, The Algorithm Design Manual, Edisi ke-3 (2020), §3.7; Cormen dkk., Introduction to Algorithms, Edisi ke-4 (2022), §11.2.</p>
<h4>Kesalahan umum</h4>
<p>Lupa menginisialisasi freq[0] = 1 sebelum loop dimulai, yang mengakibatkan sub-larik yang dimulai tepat dari indeks 0 tidak pernah terhitung.</p>
</details>
<details>
<summary><h3>D. Deduplikasi Aliran Data dan Pelacakan Visited pada Graf/Grid</h3></summary>
<p><strong>Catatan:</strong> Mencegah pengulangan pemrosesan status atau simpul secara O(1).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menerapkan Hash Set untuk deduplikasi stream data dan pelacakan status visited pada penelusuran graf/grid implisit.</p>
<h4>Poin bahasan</h4>
<ul><li>Deduplikasi aliran event (log, ID transaksi) dengan kapasitas jendela atau Hash Set.</li><li>Perbedaan array boolean visited[0..V−1] vs Hash Set untuk ruang status besar atau tak terindeks.</li><li>Penandaan visited saat enqueue (bukan saat dequeue) pada BFS untuk mencegah duplikasi antrean.</li><li>Kapan memori Hash Set perlu dibatasi atau diganti struktur probabilistik saat kunci tak terbatas.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Dalam ruang status implisit (misal konfigurasi teka-teki, koordinat (r, c) tak terbatas, atau URL crawler), jumlah total simpul V tidak diketahui di muka atau terlalu renggang untuk array, sehingga Hash Set dipakai menyimpan status yang sudah dikunjungi.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pada BFS/DFS dengan Hash Set: cek state ∈ visited sebelum memasukkan ke antrean/tumpukan, lalu langsung lakukan visited.add(state). Dengan kunci pasangan (r, c) atau string status, kompleksitas per transisi adalah O(1) rata-rata, total O(|V_terjangkau| + |E_terjangkau|).</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada grid robot berukuran 10⁹ × 10⁹ dengan 50.000 rintangan dan 10.000 langkah jangkauan, alokasi array boolean butuh 10¹⁸ bit (mustahil). Memakai Hash Set berisi pasangan koordinat (r, c) yang dikunjungi hanya memakan ~10.000 × 32 byte ≈ 320 KB RAM dengan lookup O(1). Latihan: Jelaskan mengapa menandai visited saat dequeue (keluar antrean) pada grid 100 × 100 menyebabkan ledakan ukuran antrean eksponensial, dan tunjukkan perbaikannya.</p>
<h4>Batas Cakupan</h4>
<p>Membahas Hash Set untuk pelacakan status graf/aliran data deterministik; tidak membahas algoritma struktur pohon atau shortest path berbobot.</p>
<h4>Keterkaitan</h4>
<p>Menggunakan Hash Set dari Subbab A dan terkait dengan masalah memoization status pada Subbab E serta batas memori caching Bab 11 Subbab A. Rujukan: Goodrich dkk., Data Structures and Algorithms in Java, Edisi ke-6 (2014), §10.5; Skiena, The Algorithm Design Manual, Edisi ke-3 (2020), §3.7.</p>
<h4>Kesalahan umum</h4>
<p>Memasukkan objek mutable (misal list koordinat yang isinya diubah setelah dimasukkan) ke dalam Hash Set, yang merusak posisi hash dan membuat status yang sama dikunjungi berulang kali.</p>
</details>
<details>
<summary><h3>E. Memoization pada Dynamic Programming dengan Kunci Tuple/State</h3></summary>
<p><strong>Catatan:</strong> Menyimpan hasil sub-masalah berdimensi banyak atau jarang tanpa tabel raksasa.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menggunakan Hash Map untuk memoization pada masalah Dynamic Programming dengan ruang status jarang (sparse state space).</p>
<h4>Poin bahasan</h4>
<ul><li>Perbandingan tabel DP array padat (tabulation) vs Hash Map memoization (top-down).</li><li>Desain kunci tuple imutabel (i, s, flag) dan fungsi hash kombinasi (hash_combine).</li><li>Keunggulan Hash Map ketika hanya sebagian kecil status yang benar-benar terjangkau.</li><li>Batas overhead hash: kapan array datar tetap jauh lebih cepat daripada Hash Map.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Memoization berbasis Hash Map adalah teknik caching hasil fungsi rekursif murni f(state) ke dalam dictionary memo[state] sehingga setiap sub-masalah unik hanya dihitung satu kali.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk status S = (a, b, c): memo_f(S): jika S ∈ memo return memo[S]; hitung res dari transisi rekursif; simpan memo[S] = res; return res. Kompleksitas total = (jumlah status terjangkau |V_reach|) × (biaya transisi × biaya hash tuple konstan).</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada masalah Subset Sum dengan n = 50 item dan kapasitas target W = 10⁹, array DP 2D butuh 50 × 10⁹ sel (~400 GB). Jika setiap elemen adalah kelipatan 10⁶ atau hanya 12.000 nilai jumlah unik yang terjangkau, Hash Map memo[(i, sisa)] hanya menyimpan ≤ 600.000 entri (~30 MB) dan selesai dalam milidetik. Latihan: Bandingkan kebutuhan memori antara array DP 2D dan Hash Map memoization untuk n = 40 item dengan target W = 10⁸ apabila maksimal hanya 2.000 jumlah berbeda yang dapat terbentuk per indeks.</p>
<h4>Batas Cakupan</h4>
<p>Membahas desain kunci Hash Map untuk DP sparse; teknik pengurangan dimensi DP secara umum tidak dibahas di luar aspek struktur hash.</p>
<h4>Keterkaitan</h4>
<p>Memanfaatkan aturan kunci imutabel Bab 3 Subbab E serta pelacakan status Subbab D. Rujukan: Cormen dkk., Introduction to Algorithms, Edisi ke-4 (2022), §11.2 &amp; §15; Goodrich dkk., Data Structures and Algorithms in Java, Edisi ke-6 (2014), §10.1.</p>
<h4>Kesalahan umum</h4>
<p>Menggunakan string konkatenasi naif seperti f"{a}{b}" sebagai kunci tuple—pasangan (1, 23) dan (12, 3) sama-sama menghasilkan "123" dan memicu tabrakan hasil DP yang salah!</p>
</details>
<details>
<summary><h3>F. Rabin–Karp Rolling Hash untuk Pencocokan Pola String O(n + m)</h3></summary>
<p><strong>Catatan:</strong> Menggeser jendela pencocokan substring dalam O(1) tanpa menghitung ulang hash dari nol.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menerapkan algoritma Rabin–Karp berbasis polynomial rolling hash untuk mencocokkan pola dan mendeteksi duplikat substring.</p>
<h4>Poin bahasan</h4>
<ul><li>Kelemahan pencocokan brute-force O(n·m) dan pencocokan hash naif per jendela O(n·m).</li><li>Pembaruan rolling hash O(1) dengan membuang karakter kiri dan menambah karakter kanan.</li><li>Verifikasi kesamaan karakter eksak (Las Vegas check) saat hash cocok untuk menghindari spurious hit.</li><li>Kelebihan Rabin–Karp untuk pencocokan banyak pola sekaligus (multi-pattern) dengan Hash Set.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Rabin–Karp menghitung nilai hash polinomial dari jendela teks sepanjang m, memperbarui nilai hash saat jendela bergeser 1 karakter dalam O(1), dan hanya membandingkan karakter secara langsung ketika nilai hash jendela sama dengan hash pola.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Dengan basis B dan modulus prima P, serta faktor pangkat h_pow = B^{m−1} mod P: H_next = ((H_curr − T[i] · h_pow) · B + T[i + m]) mod P (tambahkan +P jika negatif). Waktu rata-rata O(n + m); kasus terburuk O(n·m) jika banyak spurious hit.</p>
<h4>Contoh &amp; latihan</h4>
<p>Cari pola "26" (m = 2) pada teks "314159265" memakai B = 10, P = 13: h_pow = 10¹ mod 13 = 10, H(pola) = 26 mod 13 = 0. Jendela "31" → 5; "14" → ((5 − 3·10)·10 + 4) mod 13 = (−246) mod 13 = 1; ... Jendela "26" → 0 (cocok hash → verifikasi "26" == "26" → temuan di indeks 6). Latihan: Hitung nilai rolling hash bertahap untuk teks "ABRACADABRA" dengan pola panjang m = 3 memakai B = 256, P = 101 dari indeks 0 ke 1.</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada aplikasi rolling hash pada pencocokan string dan multi-pattern; tidak membahas algoritma pencocokan berbasis automaton atau suffix structure.</p>
<h4>Keterkaitan</h4>
<p>Menerapkan langsung formula Polynomial Rolling Hash dari Bab 2 Subbab E ke dalam algoritma pencarian pola nyata. Rujukan: Cormen dkk., Introduction to Algorithms, Edisi ke-4 (2022), §32.2; Skiena, The Algorithm Design Manual, Edisi ke-3 (2020), §3.7.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap kecocokan hash sudah pasti berarti substring sama tanpa memverifikasi karakter (Monte Carlo error), yang pada P kecil menghasilkan banyak false positive.</p>
</details>
</details>

<details>
<summary><h2>Bab 11: Caching In-Memory: LRU, LFU, TTL, dan Proteksi Stampede</h2></summary>
<p><strong>Catatan:</strong> Bab ini memadukan hash table dengan struktur pendukung untuk membangun cache O(1) yang tahan pemindaian, kedaluwarsa terukur, dan bebas stampede.</p>
<details>
<summary><h3>A. Mengapa Hash Map Murni Tidak Cukup untuk Cache (Batas Kapasitas RAM)</h3></summary>
<p><strong>Catatan:</strong> Memahami perbedaan kamus tak terbatas dengan cache berkapasitas tetap.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menjelaskan kebutuhan kebijakan eviksi dan kedaluwarsa saat menjadikan hash table sebagai lapisan cache memori.</p>
<h4>Poin bahasan</h4>
<ul><li>Hash Map standar tumbuh tanpa batas hingga memicu Out-Of-Memory (OOM) jika item terus masuk.</li><li>Metrik utama cache: Hit Rate, Miss Penalty, dan Working Set Size.</li><li>Kebutuhan menggabungkan lookup O(1) dengan struktur pelacak urutan akses/frekuensi.</li><li>Prinsip lokalitas temporal dan frekuensi sebagai dasar pemilihan item yang dipertahankan.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Cache in-memory adalah penyimpanan sementara berkapasitas terbatas C yang menyimpan subset data panas (hot working set) untuk memangkas latensi akses ke sumber lambat (disk/DB). Kebijakan eviksi menentukan entri mana yang dibuang saat |Cache| == C.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Hit Ratio H = N_hit / (N_hit + N_miss). Rata-rata waktu akses efektif T_avg = H · T_cache + (1 − H) · (T_cache + T_backend). Jika C lebih kecil dari working set aktif, terjadi cache thrashing yang membuat H anjlok mendekati nol.</p>
<h4>Contoh &amp; latihan</h4>
<p>Misal T_cache = 0,1 ms dan T_backend = 20 ms. Pada H = 0,95 (95% hit), T_avg = 0,1 + 0,05·20 = 1,1 ms (percepatan 18×). Jika cache tidak memakai eviksi dan memori penuh memicu swap atau OOM restart (H = 0 saat cold start), T_avg langsung melonjak di atas 20 ms. Latihan: Hitung T_avg jika T_cache = 0,2 ms, T_backend = 30 ms, dan menaikkan kapasitas cache menggeser Hit Ratio dari 80% menjadi 96%.</p>
<h4>Batas Cakupan</h4>
<p>Membahas konsep dasar cache in-memory; implementasi struktur data eviksi O(1) dibahas pada Subbab B–C dan level hardware pada CPU cache di Bab 5.</p>
<h4>Keterkaitan</h4>
<p>Menghubungkan ukuran dinamis Bab 7 dengan batasan kapasitas tetap pada Subbab B (LRU) dan C (LFU) serta arsitektur Memcached Bab 14. Rujukan: Bryant &amp; O'Hallaron, CS:APP, Edisi ke-3 (2016), §6.4; Kleppmann, Designing Data-Intensive Applications (2017), Bab 3.</p>
<h4>Kesalahan umum</h4>
<p>Memakai Python dict atau Java HashMap polos sebagai cache global aplikasi tanpa batas ukuran maupun TTL, yang perlahan menjadi memory leak hingga server crash.</p>
</details>
<details>
<summary><h3>B. Desain LRU Cache O(1): Kombinasi Hash Table dan Doubly Linked List</h3></summary>
<p><strong>Catatan:</strong> Menggabungkan akses acak O(1) dan pemindahan posisi terbaru O(1).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Merancang struktur LRU (Least Recently Used) Cache lengkap dengan operasi get(k) dan put(k, v) berbiaya O(1) worst-case.</p>
<h4>Poin bahasan</h4>
<ul><li>Mengapa Hash Map saja tidak tahu urutan akses, dan Doubly Linked List saja butuh O(n) untuk mencari kunci.</li><li>Arsitektur gabungan: Hash Map memetakan key → pointer simpul Doubly Linked List.</li><li>Penggunaan sentinel node (dummy head &amp; tail) untuk menyederhanakan operasi hapus dan sisip tepi.</li><li>Alur lengkap get(k) (promote ke head) dan put(k, v) (insert/update + evict tail saat penuh).</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>LRU Cache adalah struktur gabungan Hash Table H dan Doubly Linked List L berkapasitas C. H[k] menyimpan referensi langsung ke simpul n_k ∈ L, sementara L menjaga urutan akses dari paling baru (head) ke paling lama (tail).</p>
<h4>Rumus &amp; prosedur</h4>
<p>get(k): jika k ∉ H return −1; ambil node = H[k], cabut node dari posisinya di L lalu pasang tepat setelah head (semua O(1)). put(k, v): jika k ∈ H, perbarui value dan geser ke head; jika k ∉ H, jika |H| == C, hapus tail.prev dari L dan hapus kuncinya dari H, lalu buat node baru di head dan catat di H.</p>
<h4>Contoh &amp; latihan</h4>
<p>Kapasitas C = 2. Urutan: put(1, A) → L:[1], put(2, B) → L:[2, 1], get(1) → promote 1 → L:[1, 2], put(3, C) → penuh, evict tail (2) dan hapus 2 dari H, pasang 3 di head → L:[3, 1]. Setiap operasi selesai dalam jumlah pointer-assignment konstan O(1). Latihan: Telusuri isi Hash Map dan urutan Doubly Linked List (dari head ke tail) untuk kapasitas C = 3 pada operasi: put(A,1), put(B,2), put(C,3), get(A), put(D,4), get(B).</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada LRU single-thread O(1); variasi aproksimasi LRU di Memcached (per-slab) dibahas pada Bab 14 Subbab C.</p>
<h4>Keterkaitan</h4>
<p>Memperlihatkan sinergi hash table dengan struktur linear non-tree untuk memenuhi kebutuhan Subbab A dan dibandingkan dengan LFU pada Subbab C. Rujukan: Goodrich dkk., Data Structures and Algorithms in Java, Edisi ke-6 (2014), §10.1; Cormen dkk., Introduction to Algorithms, Edisi ke-4 (2022), §11.2.</p>
<h4>Kesalahan umum</h4>
<p>Menyimpan hanya key (tanpa value atau tanpa back-pointer key di dalam simpul list); saat tail di-evict, program tidak tahu kunci mana yang harus dihapus dari Hash Map.</p>
</details>
<details>
<summary><h3>C. Desain LFU Cache O(1) untuk Pola Akses Berbasis Frekuensi</h3></summary>
<p><strong>Catatan:</strong> Mempertahankan item yang paling sering dipakai meski sempat tersela pemindaian sesaat.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Merancang LFU (Least Frequently Used) Cache berbiaya O(1) menggunakan dua Hash Map dan daftar berantai per tingkat frekuensi.</p>
<h4>Poin bahasan</h4>
<ul><li>Kelemahan LRU saat terjadi sequential scan besar yang menyapu bersih item panas.</li><li>Struktur O(1) LFU: key_map (key → (val, freq, node)), freq_map (freq → Doubly Linked List), dan pelacak min_freq.</li><li>Pembaruan tingkat frekuensi O(1): geser simpul dari list freq ke list freq + 1, naikkan min_freq bila list lama kosong.</li><li>Tie-breaking dengan aturan LRU di dalam bucket frekuensi yang sama.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>LFU Cache mengevict item dengan jumlah akses (frekuensi f) terkecil; bila terjadi seri frekuensi, item yang paling lama tidak diakses (LRU dalam kelas f tersebut) yang dibuang.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Setiap get(k) atau update put(k, v): lepas node dari freq_map[f]; jika f == min_freq dan freq_map[f] menjadi kosong, naikkan min_freq ← f + 1; masukkan node ke kepala freq_map[f + 1]. Saat kapasitas C penuh untuk kunci baru, buang simpul ekor dari freq_map[min_freq], lalu atur min_freq ← 1.</p>
<h4>Contoh &amp; latihan</h4>
<p>Kapasitas C = 2: put(1, A) [f=1, min=1], put(2, B) [f=1, min=1], get(1) → 1 pindah ke f=2 (freq_map[1] masih ada 2, jadi min tetap 1). Lalu put(3, C) → evict ekor freq_map[1] yakni 2 (bukan 1 yang berfrekuensi 2), sisip 3 di f=1, min_freq = 1. Semua langkah O(1). Latihan: Simulasikan kapasitas C = 2 untuk operasi: put(10, X), get(10), get(10), put(20, Y), put(30, Z), get(10), dan nyatakan nilai min_freq di tiap langkah.</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada LFU eksak O(1); skema aproksimasi frekuensi seperti TinyLFU/Count-Min Sketch berada di luar cakupan struktur eksak ini.</p>
<h4>Keterkaitan</h4>
<p>Melengkapi Subbab B sebagai alternatif eviksi ketika scan-resistance dibutuhkan, dengan tetap menjaga seluruh operasi O(1). Rujukan: Goodrich dkk., Data Structures and Algorithms in Java, Edisi ke-6 (2014), §10.1; Cormen dkk., Introduction to Algorithms, Edisi ke-4 (2022), §11.2.</p>
<h4>Kesalahan umum</h4>
<p>Lupa mereset min_freq = 1 saat menyisipkan kunci baru, atau lupa menaikkan min_freq ketika bucket lama kosong; keduanya menyebabkan operasi eviksi berikutnya mencari di bucket kosong (null pointer).</p>
</details>
<details>
<summary><h3>D. TTL (Time-to-Live): Lazy Expiration vs Active Sampling</h3></summary>
<p><strong>Catatan:</strong> Menjaga kesegaran data cache tanpa memindai jutaan kunci setiap detik.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membandingkan mekanisme kedaluwarsa pasif (lazy) dan aktif (probabilistic sampling) pada hash table cache.</p>
<h4>Poin bahasan</h4>
<ul><li>Penyimpanan timestamp kedaluwarsa (expire_at) di dalam entri atau tabel samping.</li><li>Lazy Expiration: cek waktu sekarang &gt; expire_at hanya saat kunci dibaca (biaya O(1), risiko kunci mati menumpuk).</li><li>Active Sampling (gaya Redis): ambil sampel acak k kunci secara periodik dan hapus yang kedaluwarsa.</li><li>Penyesuaian agresivitas sampling berdasarkan persentase kunci kedaluwarsa yang ditemukan.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>TTL (Time-to-Live) menetapkan batas umur maksimum entri cache. Lazy expiration menunda penghapusan hingga kunci diakses, sedangkan active sampling secara periodik menguji sampel acak bucket untuk membersihkan memori yang kedaluwarsa.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Algoritma Active Sampling (adaptif): setiap siklus T ms, pilih acak S = 20 kunci dari tabel TTL; hapus semua kunci dengan t_now &gt; expire_at; jika rasio kunci kedaluwarsa &gt; 25%, ulangi siklus segera (dibatasi kuota waktu CPU, misal ≤ 25% waktu loop event) agar latensi tetap terkendali.</p>
<h4>Contoh &amp; latihan</h4>
<p>Jika 1.000.000 kunci memiliki TTL 5 menit dan tidak pernah diakses lagi, lazy expiration membiarkan ~100 MB RAM tersandera selamanya. Dengan active sampling 20 kunci tiap 100 ms (200 kunci/detik), saat 40% kunci telah kedaluwarsa (&gt; 25%), loop segera berputar ulang hingga persentase sampah turun di bawah 25% dalam hitungan detik. Latihan: Jika sebuah cache berisi 50% kunci kedaluwarsa dan batas CPU mengizinkan maksimal 50 iterasi sampling per detik (20 kunci/iterasi), perkirakan berapa kunci kedaluwarsa yang tersapu dalam 1 detik.</p>
<h4>Batas Cakupan</h4>
<p>Membahas manajemen TTL pada lapisan hash table cache; detail implementasi event loop Redis dibahas lebih lanjut pada Bab 13.</p>
<h4>Keterkaitan</h4>
<p>Melengkapi kebijakan eviksi kapasitas Subbab B–C dengan kebijakan kesegaran berbasis waktu dan menjadi jembatan menuju studi kasus Redis Bab 13 dan Memcached Bab 14. Rujukan: Kleppmann, Designing Data-Intensive Applications (2017), Bab 3; Bryant &amp; O'Hallaron, CS:APP, Edisi ke-3 (2016), §6.4.</p>
<h4>Kesalahan umum</h4>
<p>Menjalankan pembersihan penuh O(n) setiap detik pada seluruh hash table untuk mengecek TTL, yang memblokir layanan dan menghancurkan jaminan latensi O(1).</p>
</details>
<details>
<summary><h3>E. Cache Stampede, Request Coalescing (Singleflight), dan TTL Jitter</h3></summary>
<p><strong>Catatan:</strong> Mencegah ribuan permintaan serentak menghantam basis data saat satu kunci populer kedaluwarsa.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mengatasi fenomena cache stampede menggunakan pola singleflight berbasis hash table dan pengacakan TTL (jitter).</p>
<h4>Poin bahasan</h4>
<ul><li>Anatomi Cache Stampede (Thundering Herd): 10.000 request miss bersamaan pada 1 kunci panas.</li><li>Request Coalescing (Singleflight): Hash Map in-flight memetakan kunci yang sedang dihitung ke 1 future/channel bersama.</li><li>TTL Jitter: menambahkan variasi acak ±δ pada masa berlaku agar ribuan kunci tidak kedaluwarsa serempak.</li><li>Probabilistic Early Expiration (XFetch) sebagai alternatif tanpa penguncian terpusat.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Cache Stampede terjadi ketika entri cache berfrekuensi tinggi kedaluwarsa dan seluruh permintaan konkuren mengalami cache miss secara simultan lalu mengeksekusi ulang kueri berat ke backend. Singleflight menyatukan permintaan identik yang sedang berjalan ke satu eksekusi backend melalui tabel hash in-flight.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Alur Singleflight(k): kunci tabel in_flight; jika k ∈ in_flight, lepas kunci dan tunggu hasil dari future = in_flight[k]; jika tidak, buat future baru, catat in_flight[k] = future, eksekusi backend sekali, broadcast hasil ke semua penunggu, lalu hapus k dari in_flight. Jitter: TTL_aktual = TTL_dasar + Uniform(−δ, +δ).</p>
<h4>Contoh &amp; latihan</h4>
<p>Sebuah halaman beranda menerima 5.000 req/detik dengan kueri DB memakan 200 ms. Tanpa singleflight, saat TTL habis, 1.000 permintaan pertama dalam jendela 200 ms semuanya menembak DB sekaligus. Dengan singleflight berbasis Hash Map in_flight, hanya 1 permintaan yang ke DB dan 999 sisanya menerima salinan hasil yang sama dalam 200 ms. Latihan: Rancang skema penyimpanan TTL untuk 50.000 kunci yang dimuat serentak saat startup (TTL dasar 3.600 detik) memakai jitter agar laju kedaluwarsa rata-rata tidak melebihi 100 kunci/detik.</p>
<h4>Batas Cakupan</h4>
<p>Membahas mitigasi stampede di lapisan aplikasi dan cache; detail mekanisme penguncian konkuren hash table dibahas pada Bab 16.</p>
<h4>Keterkaitan</h4>
<p>Menutup bahasan pola cache Bab 11 dan melengkapi perlindungan kunci panas yang akan muncul kembali di konteks terdistribusi pada Bab 15 Subbab D. Rujukan: Kleppmann, Designing Data-Intensive Applications (2017), Bab 3; Herlihy &amp; Shavit, The Art of Multiprocessor Programming (2012/2020), §13.2.</p>
<h4>Kesalahan umum</h4>
<p>Menetapkan TTL seragam persis 3600 detik saat bulk warm-up ribuan kunci; tepat satu jam kemudian seluruh kunci mati berbarengan dan menjatuhkan basis data.</p>
</details>
</details>

<details>
<summary><h2>Bab 12: Aplikasi Sistem: Kompilator, Jaringan, dan Mesin Basis Data</h2></summary>
<p><strong>Catatan:</strong> Bab ini menunjukkan peran krusial hash table di balik layar perangkat lunak sistem: kompilator, manajemen memori runtime, router jaringan, serta eksekusi kueri SQL.</p>
<details>
<summary><h3>A. Symbol Table pada Kompilator dan Manajemen Scope Leksikal</h3></summary>
<p><strong>Catatan:</strong> Melacak deklarasi variabel serta cakupan bertingkat secara O(1).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Merancang Symbol Table kompilator menggunakan tumpukan atau rantai tabel hash untuk mendukung lexical scoping.</p>
<h4>Poin bahasan</h4>
<ul><li>Peran Symbol Table di fase analisis leksikal, sintaksis, dan semantik (tipe, offset, lingkup).</li><li>Pendekatan 1: Stack of Hash Tables (satu hash table baru per blok/scope { ... }).</li><li>Pendekatan 2: Single Hash Table dengan rantai simpul per nama dan stack undo untuk keluar scope.</li><li>Penanganan shadowing variabel lokal terhadap variabel global dalam O(1).</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Symbol Table adalah struktur kamus yang memetakan setiap pengenal (identifier) ke atribut semantiknya (tipe data, kelas penyimpanan, alamat relatif, dan kedalaman scope). Lexical scoping mengharuskan pencarian selalu menemukan deklarasi terdalam yang masih aktif.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Model Stack-of-Hash-Tables: enter_scope() mendorong tabel hash kosong S_d ke tumpukan; insert(name, info) menulis ke puncak tumpukan S_top; lookup(name) memindai dari S_top turun ke S₀ (biaya O(kedalaman scope), konstan kecil); exit_scope() langsung membuang S_top dalam O(1).</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada kode: int x = 10; { float x = 3.5; print(x); } print(x); — scope luar (S₀) menyimpan (x: int, offset 0). Saat masuk blok (S₁), insert(x: float) ditaruh di S₁ tanpa menimpa S₀. Lookup pertama menemukan x: float di S₁; setelah keluar blok (pop S₁), lookup kedua kembali menemukan x: int di S₀. Latihan: Bandingkan jumlah operasi lookup dan cleanup saat keluar blok berisi 50 variabel lokal pada model Stack-of-Hash-Tables vs Single Hash Table dengan undo-list.</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada struktur data Symbol Table berbasis hash; teknik parsing dan konstruksi AST tidak dibahas di buku ini.</p>
<h4>Keterkaitan</h4>
<p>Mengaplikasikan kamus O(1) Bab 1 dan 4 ke bidang kompilator serta terkait erat dengan teknik string interning pada Subbab B. Rujukan: Aho dkk., Compilers: Principles, Techniques, and Tools, Edisi ke-2 (2006), §2.7; Cormen dkk., Introduction to Algorithms, Edisi ke-4 (2022), §11.2.</p>
<h4>Kesalahan umum</h4>
<p>Menyimpan seluruh variabel lintas scope ke satu Hash Map datar dengan menimpa kunci yang sama secara langsung; akibatnya deklarasi variabel lokal di dalam blok akan merusak nilai tipe variabel global setelah blok berakhir.</p>
</details>
<details>
<summary><h3>B. String Interning dan Deduplikasi Memori Runtime</h3></summary>
<p><strong>Catatan:</strong> Menyatukan salinan string identik menjadi satu referensi kanonik di memori.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mengimplementasikan String Intern Pool berbasis tabel hash untuk menghemat RAM dan mempercepat perbandingan kesamaan string menjadi O(1).</p>
<h4>Poin bahasan</h4>
<ul><li>Masalah pemborosan memori ketika jutaan objek mengulang string yang sama (misal nama kota, tag JSON).</li><li>Mekanisme intern(s): cek Hash Set pool; jika ada kembalikan pointer kanonik, jika belum simpan lalu kembalikan.</li><li>Perbandingan kesamaan dua interned string menjadi perbandingan pointer tunggal (ptr1 == ptr2) O(1).</li><li>Risiko kebocoran memori jika pool memakai referensi kuat (strong reference) pada input tak terbatas.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>String Interning adalah teknik menyimpan hanya satu salinan unik (canonical instance) dari setiap nilai string imutabel di dalam tabel hash global bernama intern pool.</p>
<h4>Rumus &amp; prosedur</h4>
<p>intern(s): idx = h(s); cari s di pool[idx]; jika ditemukan return ref_lama; jika tidak, alokasi s_canon, simpan di pool, return s_canon. Perbandingan s₁ == s₂ untuk dua string ter-intern cukup membandingkan alamat memori addr(s₁) == addr(s₂) dalam 1 instruksi CPU (O(1), bukan O(len)).</p>
<h4>Contoh &amp; latihan</h4>
<p>Sebuah layanan analitik memuat 2.000.000 log permintaan HTTP di mana masing-masing memuat metode ("GET", "POST") dan 1 dari 500 nama endpoint sepanjang ~40 byte. Tanpa interning, 2 juta × 40 byte = 80 MB terbuang hanya untuk duplikat endpoint. Dengan interning, pool hanya menyimpan 500 string (~20 KB) + pointer 8 byte/log (16 MB), menghemat &gt; 63 MB. Latihan: Hitung penghematan memori bersih jika 1.000.000 objek menyimpan string status rata-rata 24 byte yang hanya berasal dari 20 nilai unik, dengan asumsi pointer 8 byte dan overhead objek string 24 byte.</p>
<h4>Batas Cakupan</h4>
<p>Membahas struktur hash untuk intern pool; detail garbage collector untuk weak reference per bahasa dibahas singkat sebagai catatan risiko.</p>
<h4>Keterkaitan</h4>
<p>Melanjutkan aplikasi symbol table pada Subbab A (identifier interning di kompilator/JVM/Python) dan terkait profiling memori pada Bab 17 Subbab B. Rujukan: Oaks, Java Performance, Edisi ke-2 (2020), Bab 7; Aho dkk., Compilers: Principles, Techniques, and Tools, Edisi ke-2 (2006), §2.7.</p>
<h4>Kesalahan umum</h4>
<p>Melakukan intern() pada string input pengguna acak seperti UUID transaksi atau token sesi; intern pool akan membengkak tanpa batas dan memicu Out-Of-Memory.</p>
</details>
<details>
<summary><h3>C. Tabel Alamat Jaringan: NAT, ARP, dan 5-Tuple Flow Hashing di Router</h3></summary>
<p><strong>Catatan:</strong> Memetakan jutaan paket per detik dengan tabel hash perangkat keras dan kernel.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menjelaskan bagaimana router dan firewall memakai tabel hash berkinerja tinggi untuk tabel ARP, NAT, dan klasifikasi aliran 5-tuple.</p>
<h4>Poin bahasan</h4>
<ul><li>Kunci 5-tuple aliran jaringan: (Src IP, Dst IP, Src Port, Dst Port, Protocol).</li><li>Kebutuhan latensi deterministik (sub-mikrodetik) pada packet forwarding line-rate 10–100 Gbps.</li><li>Symmetric hashing agar paket arah maju (A → B) dan balik (B → A) jatuh ke core/antrean yang sama.</li><li>Penggunaan RSS (Receive Side Scaling) dan ECMP berbasis hash untuk load balancing tautan tanpa memecah urutan paket.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Flow Hash Table di jaringan memetakan kunci 5-tuple paket ke entri status koneksi (conntrack/NAT) atau antrean CPU tujuan. Symmetric flow hash menjamin h(src, dst, sport, dport, proto) == h(dst, src, dport, sport, proto).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Salah satu cara membuat hash simetris adalah menyatukan pasangan secara komutatif sebelum di-hash, misal XOR atau urutkan (ip_min, ip_max, port_min, port_max, proto) lalu terapkan Toeplitz/xxHash mod N_queues. Pada 10 Gbps dengan paket minimal 64 byte (14,88 Mpps), anggaran waktu per paket hanya 67,2 nanodetik.</p>
<h4>Contoh &amp; latihan</h4>
<p>Paket masuk dari 10.0.1.5:54321 ke 93.184.216.34:443 (TCP=6) diurutkan kanonik menjadi ((10.0.1.5, 93.184.216.34), (443, 54321), 6) sebelum masuk fungsi hash. Paket balasan dari 93.184.216.34:443 ke 10.0.1.5:54321 menghasilkan tuple kanonik persis sama sehingga ditangani oleh core CPU yang sama tanpa lock lintas-core. Latihan: Hitung anggaran waktu maksimum per paket (dalam nanodetik) pada tautan 40 Gbps dengan ukuran paket rata-rata 256 byte (1 byte = 8 bit).</p>
<h4>Batas Cakupan</h4>
<p>Terbatas pada peran tabel hash untuk lookup aliran dan distribusi antrean; protokol routing dan detail perangkat keras ASIC/TCAM berada di luar cakupan.</p>
<h4>Keterkaitan</h4>
<p>Menerapkan fungsi hash cepat Bab 3 Subbab C dan teknik kunci kanonik Bab 10 Subbab B pada sistem jaringan berkecepatan tinggi. Rujukan: Bryant &amp; O'Hallaron, CS:APP, Edisi ke-3 (2016), §6.4; Kleppmann, Designing Data-Intensive Applications (2017), Bab 6.</p>
<h4>Kesalahan umum</h4>
<p>Memakai fungsi hash non-simetris untuk Receive Side Scaling pada firewall stateful; paket permintaan dan balasan jatuh ke CPU berbeda dan memicu lock contention berat.</p>
</details>
<details>
<summary><h3>D. Algoritma Hash Join pada Mesin Basis Data (Build, Probe, Grace Hash Join)</h3></summary>
<p><strong>Catatan:</strong> Menggabungkan dua tabel jutaan baris tanpa pengurutan O(n log n).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menjelaskan mekanisme In-Memory Hash Join dan Grace Hash Join (partisi berbasis disk) untuk menggabungkan dua relasi R ⋈ S.</p>
<h4>Poin bahasan</h4>
<ul><li>Dua fase In-Memory Hash Join: Fase Build (tabel lebih kecil R ke hash table) dan Fase Probe (pindai S).</li><li>Mengapa relasi yang lebih kecil selalu dipilih sebagai Build Input untuk menekan jejak RAM.</li><li>Grace Hash Join saat R melebihi RAM: partisi R dan S dengan fungsi hash h₁ ke B partisi di disk.</li><li>Join per partisi i menggunakan fungsi hash kedua h₂ di RAM dalam biaya total 3·(|R| + |S|) halaman I/O.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Hash Join adalah algoritma penggabungan relasional R ⋈_{R.a = S.b} S yang membangun tabel hash in-memory atas atribut join dari relasi lebih kecil R (build phase), lalu memindai relasi S untuk mencocokkan setiap tupel terhadap tabel hash tersebut (probe phase).</p>
<h4>Rumus &amp; prosedur</h4>
<p>In-Memory Hash Join: waktu CPU O(|R| + |S|), memori O(|R|). Grace Hash Join (saat |R| &gt; RAM M halaman): bagi R dan S menjadi P partisi disk memakai h₁ sehingga tiap partisi R_i ≤ M halaman; lalu untuk i = 0..P−1, bangun hash table R_i memakai h₂ ≠ h₁ dan probe dengan S_i. Total disk I/O = 3 · (|R_pages| + |S_pages|).</p>
<h4>Contoh &amp; latihan</h4>
<p>Misal tabel Orders berukuran 100.000 halaman (10 GB) digabung dengan tabel Customers berukuran 1.000 halaman (100 MB) pada mesin ber-RAM 200 MB. Customers dipilih sebagai build table (muat di RAM!); Orders dipindai berurutan 1× saja. Total I/O hanya 1.000 + 100.000 = 101.000 halaman (1× baca masing-masing), jauh lebih cepat dari sort-merge. Latihan: Jika RAM kerja yang tersedia adalah 50 MB, |R| = 400 MB, dan |S| = 1.200 MB, tentukan jumlah partisi minimum P pada Grace Hash Join serta total volume I/O baca-tulis disknya.</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada mekanisme equi-join berbasis hash (Build/Probe dan Grace); non-equi join (&lt;, &gt;) dan struktur indeks terurut bukan bagian dari topik ini.</p>
<h4>Keterkaitan</h4>
<p>Memperluas aplikasi hash table basis data dari Bab 9 ke eksekusi kueri analitik serta menjadi fondasi agregasi pada Subbab E. Rujukan: Silberschatz dkk., Database System Concepts, Edisi ke-7 (2019), Bab 15; Kleppmann, Designing Data-Intensive Applications (2017), Bab 3.</p>
<h4>Kesalahan umum</h4>
<p>Memakai fungsi hash h₁ yang sama persis untuk partisi disk dan tabel hash in-memory pada Grace Hash Join; seluruh isi partisi R_i sudah memiliki nilai h₁ identik sehingga h₂ = h₁ akan menumpuk semua kunci ke 1 bucket!</p>
</details>
<details>
<summary><h3>E. Hash-Based Aggregation (GROUP BY dan DISTINCT)</h3></summary>
<p><strong>Catatan:</strong> Mengakumulasi metrik per grup dalam satu lintasan pemindaian data.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menerapkan Hash Aggregation in-memory dan strategi spill-to-disk untuk mengeksekusi klausa SQL GROUP BY serta DISTINCT.</p>
<h4>Poin bahasan</h4>
<ul><li>Akumulasi langsung (SUM, COUNT, MIN, MAX) di slot nilai Hash Map tanpa menyimpan seluruh baris mentah.</li><li>Keunggulan memori: ukuran hash table sebanding jumlah grup unik G, bukan jumlah baris input N.</li><li>Strategi overflow saat G melebihi RAM (partition-based hash aggregation mirip Grace Hash Join).</li><li>Kapan engine beralih dari Hash Aggregation ke strategi lain bila hasil harus terurut.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Hash-Based Aggregation memindai aliran rekaman input secara berurutan, memetakan kunci pengelompokan (group-by key) ke slot tabel hash yang menyimpan akumulator parsial (misal pasangan (sum, count)), dan memperbarui akumulator tersebut secara in-place dalam O(1).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Kompleksitas waktu untuk N baris dengan G grup unik: O(N) rata-rata, kebutuhan memori O(G) — sangat hemat ketika G ≪ N. Jika G melebihi kapasitas memori M, engine mempartisi aliran input ke P berkas sementara memakai h₁(key) lalu mengagregasi setiap partisi secara terpisah.</p>
<h4>Contoh &amp; latihan</h4>
<p>Kueri SELECT country, COUNT(*), SUM(amount) FROM sales GROUP BY country pada 50 juta baris penjualan (N = 50.000.000) hanya memiliki G = 195 negara unik. Hash Map agregasi hanya butuh 195 entri (&lt; 32 KB, muat seluruhnya di L1 cache CPU!) dan selesai dalam satu kali lintasan linier O(N). Latihan: Perkirakan ukuran RAM yang dibutuhkan tabel Hash Aggregation untuk kueri GROUP BY user_id pada 10 juta klik jika terdapat 200.000 pengguna unik dan setiap akumulator memakai 48 byte (termasuk kunci dan overhead slot).</p>
<h4>Batas Cakupan</h4>
<p>Membahas agregasi berbasis hash di RAM dan partisi spill; pengurutan keluaran ORDER BY bukan fungsi dari hash aggregation.</p>
<h4>Keterkaitan</h4>
<p>Melengkapi teknik eksekusi kueri basis data dari Subbab D dan mengaplikasikan kembali pola frekuensi Bab 10 Subbab B pada skala mesin SQL. Rujukan: Silberschatz dkk., Database System Concepts, Edisi ke-7 (2019), Bab 15; Cormen dkk., Introduction to Algorithms, Edisi ke-4 (2022), §11.2.</p>
<h4>Kesalahan umum</h4>
<p>Menyimpan seluruh daftar rekaman mentah di dalam bucket untuk menghitung AVG() saat akhir kueri, padahal cukup menyimpan pasangan akumulator (sum, count) berukuran 16 byte per grup.</p>
</details>
</details>

<details>
<summary><h2>Bab 13: Studi Kasus Industri I: Arsitektur dict.c di Redis</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedah implementasi hash table Redis di produksi: dua tabel, incremental rehashing, SCAN reverse-binary, dan efisiensi memori.</p>
<details>
<summary><h3>A. Arsitektur Internal dict.c di Redis: ht[0], ht[1], dan sizemask</h3></summary>
<p><strong>Catatan:</strong> Memahami struktur data inti penyimpanan kunci-nilai paling populer di industri.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menjelaskan tata letak struct dict dan dictht di Redis beserta peran ht_table[0], ht_table[1], sizemask, dan rehashidx.</p>
<h4>Poin bahasan</h4>
<ul><li>Dua tabel hash berdampingan: ht[0] (utama) dan ht[1] (tujuan rehash).</li><li>Kapasitas selalu pangkat dua (2^k) dengan indeks hash &amp; (2^k − 1).</li><li>Penanda rehashidx == −1 saat normal, dan ≥ 0 selama migrasi berlangsung.</li><li>Simpul dictEntry menyimpan key, union value, dan pointer next untuk chaining.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Pada dict.c Redis, setiap kamus menyimpan ht_table[0] dan ht_table[1], eksponen ukuran size_exp (kapasitas 1 &lt;&lt; size_exp), penghitung used[0..1], serta integer progres rehashidx.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Indeks bucket = dictHashKey(key) &amp; ((1 &lt;&lt; ht_size_exp) − 1), ukuran minimum 4 slot (exp = 2). Saat used[0] ≥ size[0] (atau rasio &gt; 5 ketika fork BGSAVE aktif), Redis mengalokasi ht[1] berukuran pangkat dua terkecil ≥ used[0] · 2 dan mengatur rehashidx = 0.</p>
<h4>Contoh &amp; latihan</h4>
<p>Dict berisi 1.024 kunci di ht[0] (size_exp = 10, mask = 1023). Penyisipan ke-1.025 memicu ht[1] dengan size_exp = 11 (2.048 slot, mask = 2047) dan rehashidx = 0; lookup memeriksa ht[0] lalu ht[1]. Latihan: Jika dict Redis memiliki used[0] = 65.536 dan BGSAVE sedang berjalan, berapa jumlah kunci minimum sebelum ekspansi ht[1] dipicu?</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada struktur dict Redis; mekanisme pemindahan bucket inkremental dibahas pada Subbab B.</p>
<h4>Keterkaitan</h4>
<p>Mengimplementasikan dua tabel Bab 7 Subbab E dan bitwise masking Bab 2 Subbab B. Rujukan: Kleppmann, Designing Data-Intensive Applications (2017), Bab 3; Cormen dkk., Introduction to Algorithms, Edisi ke-4 (2022), §11.2 &amp; §17.4.</p>
<h4>Kesalahan umum</h4>
<p>Mengira penundaan rehash saat BGSAVE hanya untuk menghemat CPU; alasan utamanya adalah mencegah Copy-on-Write menyalin halaman memori induk ke proses anak.</p>
</details>
<details>
<summary><h3>B. Incremental Rehashing per Operasi dan serverCron di Redis</h3></summary>
<p><strong>Catatan:</strong> Menjaga latensi single-thread Redis di bawah milidetik saat jutaan kunci bermigrasi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menelusuri cara dictRehash(d, n) memindahkan bucket bertahap pada tiap perintah klien dan timer latar belakang.</p>
<h4>Poin bahasan</h4>
<ul><li>_dictRehashStep(d) memindahkan 1 bucket tak-kosong di setiap lookup, insert, atau delete.</li><li>Batas maksimal n · 10 bucket kosong agar satu operasi tidak terjebak memindai tabel renggang.</li><li>Fungsi incrementallyRehash di serverCron (jendela 1 ms) untuk kamus menganggur.</li><li>Penyisipan baru selalu diarahkan langsung ke ht[1] selama rehashing aktif.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>dictRehash(d, n) adalah prosedur inkremental Redis yang memindahkan maksimal n bucket tak-kosong dari ht[0] ke ht[1] dimulai dari indeks rehashidx.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Selama n &gt; 0 dan used[0] &gt; 0: lewati slot ht[0][rehashidx] NULL (maks 10·n empty_visits); pindahkan seluruh rantai dictEntry ke ht[1][hash(k) &amp; mask1], kurangi used[0], tambah used[1], lalu rehashidx++. Saat used[0] == 0, bebaskan ht[0], geser ht[0] ← ht[1], set rehashidx = −1.</p>
<h4>Contoh &amp; latihan</h4>
<p>Dict 1.048.576 slot dengan 500.000 kunci: pada 50.000 perintah/detik, tiap perintah memanggil dictRehash(d, 1) (&lt; 200 ns). Seluruh 500.000 kunci bermigrasi mulus dalam ~10 detik tanpa lonjakan latensi. Latihan: Hitung batas slot kosong maksimum yang dilewati panggilan dictRehash(d, 100) di dalam serverCron sebelum berhenti sementara.</p>
<h4>Batas Cakupan</h4>
<p>Terbatas pada dictRehash di single-thread event loop Redis.</p>
<h4>Keterkaitan</h4>
<p>Merupakan realisasi produksi Bab 7 Subbab E dan mencegah tail latency spike Bab 17 Subbab E. Rujukan: Kleppmann, Designing Data-Intensive Applications (2017), Bab 3; Cormen dkk., Introduction to Algorithms, Edisi ke-4 (2022), §17.4.</p>
<h4>Kesalahan umum</h4>
<p>Membiarkan server idle setelah menyisipkan jutaan kunci sambil mengira rehash langsung tuntas; tanpa trafik, hanya serverCron 1 ms yang menggeser migrasi.</p>
</details>
<details>
<summary><h3>C. Mengapa Redis Memilih Separate Chaining + 64-Byte Bucket Dibanding Open Addressing</h3></summary>
<p><strong>Catatan:</strong> Menimbang nilai polimorfik, fork CoW, dan kemudahan mutasi penunjuk.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menganalisis alasan desain Redis memakai separate chaining (dictEntry) daripada open addressing datar.</p>
<h4>Poin bahasan</h4>
<ul><li>Dukungan nilai polimorfik (string, list, set, hash) melalui pointer dictEntry yang stabil.</li><li>Incremental rehashing mudah pada rantai pointer (tinggal relink node tanpa salin objek).</li><li>Stabilitas alamat dictEntry menjaga referensi internal seperti TTL/expire tetap valid.</li><li>Trade-off overhead pointer (24 byte per dictEntry di 64-bit) dibanding fleksibilitas memori.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Redis memilih separate chaining dengan simpul dictEntry terpisah (key, union v, next) berukuran 24 byte pada arsitektur 64-bit, bukan menanamkan nilai inline dalam larik.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Struct dictEntry (void *key 8 B + union v 8 B + *next 8 B = 24 byte) selaras dengan kelas ukuran jemalloc. Saat rehash inkremental, Redis cukup mengalihkan pointer next tanpa menyalin objek nilai besar.</p>
<h4>Contoh &amp; latihan</h4>
<p>Untuk kunci bernilai JSON 4 KB yang sedang di-rehash: chaining Redis cukup mengubah 1 pointer next (8 byte) di dictEntry, sedangkan open addressing berisiko menyalin blok besar atau memutus referensi internal. Latihan: Hitung overhead pointer murni (di luar kunci, nilai, dan jemalloc) untuk dict Redis berisi 1.000.000 entri dengan ht[0] = 1.048.576 slot (8 B/slot, 24 B/dictEntry).</p>
<h4>Batas Cakupan</h4>
<p>Membahas pilihan desain hash table tingkat-atas Redis; optimasi objek kecil dibahas pada Subbab E.</p>
<h4>Keterkaitan</h4>
<p>Mengkontraskan trade-off Bab 4 dan Bab 5 di produksi, serta dibandingkan dengan Memcached pada Bab 14 Subbab E. Rujukan: Oaks, Java Performance, Edisi ke-2 (2020), Bab 7; Sedgewick &amp; Wayne, Algorithms, Edisi ke-4 (2011), §3.4.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap separate chaining selalu lambat di semua sistem; dengan nilai besar dan jemalloc slab, chaining justru menekan fragmentasi dan biaya rehash.</p>
</details>
<details>
<summary><h3>D. Iterasi SCAN dengan Kursor Reverse-Binary Saat Rehashing Berlangsung</h3></summary>
<p><strong>Catatan:</strong> Memindai seluruh kunci tanpa duplikasi atau kehilangan elemen walau tabel berubah ukuran.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menjelaskan algoritma kursor reverse-binary pada SCAN Redis agar konsisten selama ekspansi atau penyusutan pangkat dua.</p>
<h4>Poin bahasan</h4>
<ul><li>Kursor linier biasa (0, 1, 2, ...) melewatkan atau menggandakan kunci saat tabel digandakan.</li><li>Reverse-binary: membalik urutan bit kursor (v ← rev(rev(v) + 1)) agar kunjungan berpasangan.</li><li>Invarian: setelah bucket b di ht[0] dipindai, anak b dan b + m di ht[1] berbagi prefiks bit rendah.</li><li>Saat rehashing aktif, SCAN memindai ht[0][cursor] dan bucket turunan di ht[1].</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Kursor Reverse-Binary mengunjungi indeks [0 .. 2^k − 1] dalam urutan bit terbalik, di mana bit terendah dinaikkan lebih dulu lalu carry merambat dari MSB ke LSB.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Rumus inkremen pada mask M = 2^k − 1: v |= ~M; v = rev(v); v++; v = rev(v). Saat 2^k → 2^(k+1), bucket i terpecah ke i dan i + 2^k yang muncul bersebelahan atau belum dikunjungi tepat setelah i.</p>
<h4>Contoh &amp; latihan</h4>
<p>Untuk m = 4 (2 bit): urutan SCAN adalah 00(0) → 10(2) → 01(1) → 11(3). Jika tabel membesar ke m = 8 setelah indeks 2 dipindai: cabang bit-rendah 0 (0, 4, 2, 6) sudah selesai, dan kursor lanjut ke 001(1) untuk mengunjungi 1, 5, 3, 7 tanpa kunci terlewat! Latihan: Tentukan urutan lengkap kunjungan indeks m = 8 (3 bit) memakai inkremen reverse-binary mulai dari cursor = 0.</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada kursor reverse-binary struktur pangkat dua; tidak membahas perintah KEYS yang memblokir.</p>
<h4>Keterkaitan</h4>
<p>Memanfaatkan properti pangkat-dua Subbab A–B dan identik dengan ide pengurutan split-ordered di Bab 16 Subbab C. Rujukan: Knuth, The Art of Computer Programming Vol. 3, Edisi ke-2 (1998), §6.4; Cormen dkk., Introduction to Algorithms, Edisi ke-4 (2022), §11.2.</p>
<h4>Kesalahan umum</h4>
<p>Memakai indeks bucket berurutan (0, 1, 2, ...) saat iterasi tabel yang di-rehash, yang membuat kunci berpindah terlewat atau terbaca dua kali.</p>
</details>
<details>
<summary><h3>E. Optimasi Memori Redis: Pointer Tagging dan Encoding Ringkas untuk Hash Kecil</h3></summary>
<p><strong>Catatan:</strong> Menghindari overhead dict penuh ketika jumlah field hanya puluhan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menjelaskan bagaimana Redis menghemat RAM untuk jutaan objek Hash kecil lewat listpack dan pointer encoding.</p>
<h4>Poin bahasan</h4>
<ul><li>Biaya dict penuh: header dict (56 B), tabel pointer, dan dictEntry (24 B/field).</li><li>Compact encoding (listpack): menyimpan field-value kecil dalam satu blok memori kontigu.</li><li>Ambang konversi otomatis (hash-max-listpack-entries = 512, value ≤ 64 byte).</li><li>Trade-off pemindaian O(k) kecil yang cache-friendly vs O(1) dict untuk objek besar.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Compact Hash Encoding (listpack) menyimpan Redis Hash kecil sebagai larik byte kontigu tanpa pointer next maupun bucket, dan baru mengonversinya ke dict penuh saat ambang terlampaui.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk ≤ 512 field dengan ukuran ≤ 64 byte, memori hanya sekitar ∑(len(k_i) + len(v_i) + 2–4 B header) di satu blok tunggal — menghemat 5–10× RAM dibanding dict penuh.</p>
<h4>Contoh &amp; latihan</h4>
<p>Menyimpan 10 juta profil pengguna masing-masing 8 field (total 80 juta field): sebagai dict penuh, overhead pointer saja memakan &gt; 3,2 GB. Dengan listpack, seluruh data terkemas dalam ~600 MB RAM dengan lookup linear &lt; 50 ns. Latihan: Hitung penghematan RAM untuk 2.000.000 profil (10 field, masing-masing 20 B) dengan listpack (overhead 4 B/field) dibanding dict (overhead 32 B/field + 64 B header).</p>
<h4>Batas Cakupan</h4>
<p>Membahas pemadatan struktur kecil untuk menghindari overhead hash table penuh.</p>
<h4>Keterkaitan</h4>
<p>Melengkapi analisis overhead pointer Subbab C dan profiling memori Bab 17 Subbab B. Rujukan: Oaks, Java Performance, Edisi ke-2 (2020), Bab 7; Bryant &amp; O'Hallaron, CS:APP, Edisi ke-3 (2016), §6.4.</p>
<h4>Kesalahan umum</h4>
<p>Memasukkan satu field berukuran 70 byte ke ribuan hash kecil saat batas 64 byte aktif; seluruh hash langsung terkonversi menjadi dict penuh dan melipatgandakan pemakaian RAM.</p>
</details>
</details>

<details>
<summary><h2>Bab 14: Studi Kasus Industri II: Hash Table dan Slab Allocator di Memcached</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedah hash table multi-thread Memcached, manajemen halaman Slab Allocator 1 MB, LRU per-kelas, dan perbandingannya dengan Redis.</p>
<details>
<summary><h3>A. Tabel Hash Separate Chaining Berkapasitas Pangkat Dua di Memcached</h3></summary>
<p><strong>Catatan:</strong> Mengintip mesin cache terdistribusi klasik berlatensi mikrodetik.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menjelaskan struktur primary_hashtable Memcached dengan separate chaining berkapasitas pangkat dua.</p>
<h4>Poin bahasan</h4>
<ul><li>Fungsi hash default (Jenkins / MurmurHash3) dan indeksasi bitwise hashpower.</li><li>Intrusive chaining: pointer h_next ditanam langsung di dalam struct item.</li><li>Nol alokasi node wrapper terpisah saat penyisipan item baru.</li><li>Ekspansi dipicu saat curr_items &gt; 1,5 × kapasitas tabel (α &gt; 1,5).</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Memcached menyimpan entri cache di primary_hashtable berkapasitas 2^{hashpower} dengan intrusive separate chaining melalui pointer item *h_next di dalam struct item.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Indeks bucket = hash(key) &amp; ((1 &lt;&lt; hashpower) − 1), hashpower awal = 16 (65.536 bucket). Ekspansi menggandakan kapasitas ke 2^{hashpower + 1} ketika curr_items &gt; (3/2) · 2^{hashpower}.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada hashpower = 16 (65.536 slot = 512 KB), Memcached menampung hingga 98.304 item sebelum memicu ekspansi ke hashpower = 17 (131.072 slot = 1 MB). Latihan: Berapa jumlah slot pointer dan batas item pemicu ekspansi pada Memcached saat hashpower = 20?</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada tabel hash primer Memcached; manajemen memori slab dibahas pada Subbab B.</p>
<h4>Keterkaitan</h4>
<p>Membandingkan intrusive chaining Memcached dengan dictEntry terpisah Redis di Bab 13 Subbab C. Rujukan: Cormen dkk., Introduction to Algorithms, Edisi ke-4 (2022), §11.2; Bryant &amp; O'Hallaron, CS:APP, Edisi ke-3 (2016), §6.4.</p>
<h4>Kesalahan umum</h4>
<p>Mengira jumlah item di Memcached tidak boleh melebihi kapasitas bucket (α &gt; 1); Memcached sengaja menunggu hingga α &gt; 1,5 sebelum ekspansi.</p>
</details>
<details>
<summary><h3>B. Slab Allocator: Halaman 1 MB dan Kelas Ukuran Chunk (Slab Classes)</h3></summary>
<p><strong>Catatan:</strong> Menghapus fragmentasi memori eksternal dengan membagi RAM menjadi kelas ukuran tetap.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menjelaskan cara Slab Allocator Memcached mengalokasikan struct item agar bebas fragmentasi heap.</p>
<h4>Poin bahasan</h4>
<ul><li>Fragmentasi eksternal jika memakai malloc/free standar untuk jutaan item acak.</li><li>RAM dibagi menjadi halaman (page) berukuran tetap 1 MB.</li><li>Setiap halaman dipecah menjadi chunk berukuran sama sesuai Slab Class (faktor 1,25).</li><li>Item berukuran s dipetakan ke slab class terkecil dengan chunk ≥ s.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Slab Allocator membagi memori menjadi halaman 1 MB dan mempartisi setiap halaman menjadi chunk tetap milik satu Slab Class berdasarkan deret geometrik berfaktor 1,25.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Ukuran chunk kelas berikutnya S_{c+1} ≈ align_8(S_c · 1,25). Jumlah chunk per halaman 1 MB = ⌊1.048.576 / S_c⌋. Penyisipan memilih kelas terkecil dengan S_c ≥ header + len(key) + len(val).</p>
<h4>Contoh &amp; latihan</h4>
<p>Class 1 (96 B) memuat 10.922 chunk/halaman, Class 2 (120 B), Class 3 (152 B). Item 110 B masuk ke chunk 120 B di Class 2 (sisa internal 10 B); saat dihapus, chunk kembali ke freelist Class 2 dalam O(1). Latihan: Hitung jumlah chunk dalam 1 halaman 1 MB untuk Slab Class 512 B dan persentase internal fragmentation jika menyimpan item 420 B.</p>
<h4>Batas Cakupan</h4>
<p>Membahas alokasi slab dan chunk Memcached; slab calcification ditinjau sebagai risiko praktis.</p>
<h4>Keterkaitan</h4>
<p>Menunjukkan penyelesaian alokasi fisik simpul hash di C, melengkapi Bab 4 dan Bab 13 Subbab E. Rujukan: Bryant &amp; O'Hallaron, CS:APP, Edisi ke-3 (2016), §6.4 &amp; §9.9; Kleppmann, Designing Data-Intensive Applications (2017), Bab 3.</p>
<h4>Kesalahan umum</h4>
<p>Mengalami slab calcification saat seluruh halaman 1 MB telanjur dikunci oleh ukuran kecil lalu pola trafik berubah ke ukuran besar (perlu slab automove).</p>
</details>
<details>
<summary><h3>C. Eviksi LRU Per-Slab-Class dan Posisi Pointer di Struct Item</h3></summary>
<p><strong>Catatan:</strong> Mengelola ratusan rantai LRU independen di atas satu tabel hash tunggal.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menjelaskan bagaimana setiap item berpartisipasi sekaligus di primary_hashtable (h_next) dan rantai LRU slab class-nya.</p>
<h4>Poin bahasan</h4>
<ul><li>Struct item membawa h_next (rantai bucket hash) dan next/prev (rantai LRU slab class).</li><li>LRU bersifat per-slab-class, bukan global seluruh server.</li><li>Segmented LRU (HOT/WARM/COLD) untuk ketahanan pemindaian.</li><li>Pengecekan kedaluwarsa di ekor LRU sebelum mengevict item valid.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Di Memcached, setiap Slab Class memiliki Doubly Linked List LRU terpisah, sehingga eviksi saat kelas c penuh hanya membuang item paling lama diakses di dalam kelas c tersebut.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Saat get(k): temukan item lewat h_next, geser item di rantai LRU slab class-nya. Saat kelas c penuh dan tak ada halaman bebas: periksa ekor LRU kelas c — buang yang kedaluwarsa atau evict item ekor.</p>
<h4>Contoh &amp; latihan</h4>
<p>Class 2 (120 B) penuh terisi 100.000 sesi pendek sementara Class 10 (1 KB) masih longgar. Item baru 110 B di Class 2 hanya mengevict ekor LRU Class 2 tanpa menyentuh Class 10. Latihan: Gambarkan perubahan pointer h_next dan (prev, next) saat item 200 B di Class 4 diakses via get(k) lalu di-evict oleh item 200 B baru.</p>
<h4>Batas Cakupan</h4>
<p>Membahas arsitektur LRU per-slab-class Memcached; perbandingan LRU/LFU umum ada di Bab 11 Subbab B–C.</p>
<h4>Keterkaitan</h4>
<p>Menghubungkan desain intrusive hash Subbab A dan slab allocator Subbab B dengan LRU Bab 11 Subbab B. Rujukan: Goodrich dkk., Data Structures and Algorithms in Java, Edisi ke-6 (2014), §10.1; Bryant &amp; O'Hallaron, CS:APP, Edisi ke-3 (2016), §6.4.</p>
<h4>Kesalahan umum</h4>
<p>Mengira batas memori 10 GB melindungi item kecil lebih lama dari item besar yang lebih tua; karena LRU terpisah per slab class, kelas yang lebih padat akan mengevict lebih cepat.</p>
</details>
<details>
<summary><h3>D. Ekspansi Hash Table di Background Maintenance Thread dan Bucket Locks</h3></summary>
<p><strong>Catatan:</strong> Melakukan rehash paralel di lingkungan multi-thread tanpa memblokir seluruh worker.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menjelaskan ekspansi tabel hash Memcached secara bertahap oleh background maintenance thread dengan bucket locks.</p>
<h4>Poin bahasan</h4>
<ul><li>Worker multi-thread Memcached menggunakan larik item_locks berbasis hash bucket.</li><li>Saat ekspansi, old_hashtable menyimpan tabel lama dan primary_hashtable menunjuk tabel 2× baru.</li><li>Background thread memindahkan batch bucket (default 1.000 bucket) bertahap.</li><li>Worker mengunci item_lock(hv) lalu memilih old atau primary berdasar posisi expand_bucket.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Ekspansi Memcached memindahkan bucket secara bertahap dari old_hashtable ke primary_hashtable (2×) oleh assoc_maintenance_thread dengan sinkronisasi kunci per-bucket.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk hash hv saat expanding == true: b_old = hv &amp; old_mask. Jika b_old ≥ expand_bucket, akses old_hashtable[b_old]; jika b_old &lt; expand_bucket, akses primary_hashtable[hv &amp; new_mask] di bawah item_lock(hv).</p>
<h4>Contoh &amp; latihan</h4>
<p>Jika old_hashtable punya 65.536 bucket dan expand_bucket = 12.000: kunci dengan 16-bit bawah 15.000 dicari di old_hashtable[15.000], sedangkan 4.200 dicari di primary_hashtable memakai 17 bit. Latihan: Jelaskan arah pencarian tabel saat worker memproses kunci ber-hash 0x10005 ketika expand_bucket = 10 dan old_mask = 0x7.</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada transisi dua-tabel multi-thread Memcached; concurrent hash table umum dibahas pada Bab 16.</p>
<h4>Keterkaitan</h4>
<p>Menunjukkan varian multi-thread dari incremental rehash Redis (Bab 13 Subbab B) dan pengantar lock striping Bab 16 Subbab A. Rujukan: Herlihy &amp; Shavit, The Art of Multiprocessor Programming (2012/2020), §13.2; Kleppmann, Designing Data-Intensive Applications (2017), Bab 3.</p>
<h4>Kesalahan umum</h4>
<p>Memakai satu global lock saat memindahkan jutaan bucket di background thread, yang membekukan seluruh worker thread.</p>
</details>
<details>
<summary><h3>E. Perbandingan Arsitektur Hash Table: Redis dict vs Memcached</h3></summary>
<p><strong>Catatan:</strong> Memilih mesin cache yang tepat berdasar model threading, memori, dan struktur data.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membandingkan arsitektur internal hash table Redis dan Memcached dari sisi konkurensi, alokator memori, rehash, dan beban kerja.</p>
<h4>Poin bahasan</h4>
<ul><li>Eksekusi: single-thread event loop (Redis) vs multi-thread worker + bucket locks (Memcached).</li><li>Memori: jemalloc + listpack (Redis) vs 1 MB Slab Allocator + intrusive item (Memcached).</li><li>Rehash: dictRehash per-perintah/cron vs background maintenance thread.</li><li>Pemilihan: struktur data kaya &amp; persistensi (Redis) vs cache string multi-core murni (Memcached).</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Perbandingan Redis dan Memcached menunjukkan bagaimana target fungsional (kaya tipe data &amp; persistensi vs cache murni multi-core) membentuk desain tabel hash dan alokator memorinya.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Ringkasan: Redis memakai dictEntry (24 B) + jemalloc, rehash di α ≥ 1, eviksi sampling global. Memcached memakai intrusive h_next + Slab 1 MB, rehash di α &gt; 1,5 oleh background thread, eviksi LRU per-slab-class.</p>
<h4>Contoh &amp; latihan</h4>
<p>Untuk cache objek sesi 512 B murni GET/SET di server 32-core, Memcached menskalakan throughput hampir linier lewat bucket locks. Untuk leaderboard, rate limiter hash/set, dan persistensi, arsitektur Redis lebih unggul. Latihan: Bandingkan pilihan Redis vs Memcached untuk: (a) cache halaman statis 400 B di 64-core CPU; (b) keranjang belanja dengan atomic increment per field.</p>
<h4>Batas Cakupan</h4>
<p>Membatasi perbandingan pada tabel hash, alokasi memori, dan eviksi internal keduanya.</p>
<h4>Keterkaitan</h4>
<p>Menyatukan temuan Bab 13 dan Bab 14 serta menjadi pengantar penskalaan lintas node pada Bab 15. Rujukan: Kleppmann, Designing Data-Intensive Applications (2017), Bab 3 &amp; Bab 6; Bryant &amp; O'Hallaron, CS:APP, Edisi ke-3 (2016), §6.4.</p>
<h4>Kesalahan umum</h4>
<p>Membandingkan keduanya hanya lewat microbenchmark 1-thread; keunggulan skalabilitas multi-core Memcached baru tampak pada beban konkuren tinggi.</p>
</details>
</details>

<details>
<summary><h2>Bab 15: Hashing Terdistribusi: Consistent Hashing dan Hot Keys</h2></summary>
<p><strong>Catatan:</strong> Bab ini membawa konsep hash table melampaui satu mesin menuju klaster server: kegagalan partisi modulo, Consistent Hashing, Virtual Nodes, Hot Keys, dan HRW.</p>
<details>
<summary><h3>A. Partisi Modulo hash(k) mod N dan Badai Resharding</h3></summary>
<p><strong>Catatan:</strong> Mengapa rumus indeks tabel tunggal gagal saat node server bertambah atau tumbang.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menghitung persentase perpindahan kunci akibat perubahan jumlah server N pada partisi modulo hash(k) mod N.</p>
<h4>Poin bahasan</h4>
<ul><li>Pemetaan naif: server_idx = hash(k) mod N.</li><li>Dampak penambahan 1 node (N → N + 1) atau kegagalan 1 node (N → N − 1).</li><li>Hampir seluruh kunci (≈ N / (N + 1)) berpindah lokasi sekaligus.</li><li>Badai cache miss (thundering herd) ke basis data saat topologi berubah.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Partisi modulo naif memetakan kunci k ke node = hash(k) mod N; perubahan N menggeser hasil sisa bagi hampir seluruh kunci di klaster.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Saat server berubah dari N ke N + 1, fraksi kunci yang tetap hanya ≈ 1 / (N + 1), sehingga fraksi yang berpindah mencapai N / (N + 1). Pada N = 10 → 11, sekitar 10/11 ≈ 90,9% kunci invalid!</p>
<h4>Contoh &amp; latihan</h4>
<p>Klaster 4 node (N = 4) menjadi 5 node (N = 5): untuk kunci ber-hash 4..9, pemetaan mod 4 (0, 1, 2, 3, 0, 1) berubah seluruhnya di mod 5 (4, 0, 1, 2, 3, 4) — ~80% cache langsung miss serentak. Latihan: Hitung persentase kunci yang berpindah ketika klaster 19 node kehilangan 1 node (N = 18) pada skema hash(k) mod N.</p>
<h4>Batas Cakupan</h4>
<p>Membahas partisi statis modulo sebagai motivasi bagi Consistent Hashing (Subbab B) dan HRW (Subbab E).</p>
<h4>Keterkaitan</h4>
<p>Mengangkat perubahan ukuran m Bab 7 ke skala terdistribusi dan memotivasi Subbab B. Rujukan: Kleppmann, Designing Data-Intensive Applications (2017), Bab 6; Cormen dkk., Introduction to Algorithms, Edisi ke-4 (2022), §11.3.</p>
<h4>Kesalahan umum</h4>
<p>Memakai hash(k) mod N pada klaster cache atau sharding dinamis yang memakai autoscaling atau failover otomatis.</p>
</details>
<details>
<summary><h3>B. Consistent Hashing: Cincin Hash [0, 2³² − 1] dan Pemindahan Minimal</h3></summary>
<p><strong>Catatan:</strong> Membatasi perpindahan kunci hanya pada O(K / N) saat node masuk atau keluar.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Merancang Consistent Hashing pada cincin 32-bit untuk memetakan kunci ke node dengan gangguan minimal.</p>
<h4>Poin bahasan</h4>
<ul><li>Ruang hash melingkar [0, 2³² − 1] di mana 2³² − 1 kembali ke 0.</li><li>Identitas node h(node_id) dan kunci h(key) dipetakan ke cincin yang sama.</li><li>Kunci k dimiliki node pertama searah jarum jam (posisi ≥ h(k)).</li><li>Menambah/menghapus 1 node dari N node hanya memindahkan ~1/N kunci.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Consistent Hashing memetakan node dan kunci ke hash ring M = 2³². Kunci k dimiliki node terdekat searah jarum jam dengan posisi ≥ h(k) (wrap-around ke node terkecil).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Dengan N node dan K kunci, tiap node rata-rata memegang K / N kunci. Penambahan 1 node hanya memindahkan ~K / (N + 1) kunci dari tepat satu tetangga searah jarum jam. Pencarian node pemilik memakan O(log N) via binary search.</p>
<h4>Contoh &amp; latihan</h4>
<p>Cincin [0, 99]: Node A(20), B(55), C(85). Kunci 10→A, 35→B, 70→C, 92→A. Saat Node D masuk di 40, hanya rentang (20, 40] (kunci 35) yang pindah dari B ke D; A dan C utuh. Latihan: Pada cincin [0, 359] dengan N1=30, N2=150, N3=270: tentukan pemilik kunci 10, 140, 200, 310, lalu kunci yang pindah jika N4 masuk di 210.</p>
<h4>Batas Cakupan</h4>
<p>Membahas cincin dasar; ketimpangan beban diselesaikan dengan Virtual Nodes pada Subbab C.</p>
<h4>Keterkaitan</h4>
<p>Menjawab masalah resharding Subbab A dan menjadi dasar Virtual Nodes Subbab C. Rujukan: Kleppmann, Designing Data-Intensive Applications (2017), Bab 6; Knuth, The Art of Computer Programming Vol. 3, Edisi ke-2 (1998), §6.4.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap satu titik per node sudah membagi beban merata; pada N kecil, jarak antar titik acak sering timpang 3–5× lipat.</p>
</details>
<details>
<summary><h3>C. Virtual Nodes (Vnodes) untuk Keseimbangan Beban dan Heterogenitas</h3></summary>
<p><strong>Catatan:</strong> Menyebar setiap server fisik ke ratusan titik di cincin agar partisi merata.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menerapkan Virtual Nodes (Vnodes) untuk meredam ketimpangan distribusi dan mendukung kapasitas server heterogen.</p>
<h4>Poin bahasan</h4>
<ul><li>Masalah non-uniformity saat N kecil: satu node bisa menguasai &gt; 50% busur cincin.</li><li>Setiap node fisik diberi V posisi virtual (V = 100–200).</li><li>Pemulihan paralel saat node mati: bebannya tersebar ke banyak node lain.</li><li>Pembobotan heterogen: server 64 GB mendapat 200 vnode, 32 GB mendapat 100 vnode.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Virtual Node (Vnode) menempatkan satu server fisik pada banyak titik tersebar di hash ring sehingga cincin terbagi menjadi N · V segmen kecil.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Standar deviasi beban turun sebanding 1 / √V; dengan V = 100–200, ketimpangan biasanya &lt; 5–10%. Untuk kapasitas heterogen C_i, atur V_i = V_base · (C_i / C_base).</p>
<h4>Contoh &amp; latihan</h4>
<p>Klaster 3 server (A: 32 GB, B: 32 GB, C: 64 GB) dengan V_base = 100: A=100, B=100, C=200 vnode (400 titik). Jika A mati, 100 segmennya terbagi rata ke B (~33%) dan C (~67%). Latihan: Hitung total titik cincin dan ekspektasi beban tiap node untuk 2 server kecil (V = 120) dan 2 server besar (V = 360).</p>
<h4>Batas Cakupan</h4>
<p>Terbatas pada strategi vnode di cincin hash; penyeimbangan ulang data fisik penuh tidak dibahas.</p>
<h4>Keterkaitan</h4>
<p>Menyempurnakan Consistent Hashing Subbab B dan berpasangan dengan penanganan hot key Subbab D. Rujukan: Kleppmann, Designing Data-Intensive Applications (2017), Bab 6; Cormen dkk., Introduction to Algorithms, Edisi ke-4 (2022), §11.3.</p>
<h4>Kesalahan umum</h4>
<p>Memilih V terlalu besar (misal V = 50.000 per node pada 100 node = 5 juta titik), yang memakan ratusan MB metadata di klien.</p>
</details>
<details>
<summary><h3>D. Penanganan Hot Keys dan Teknik Key Salting</h3></summary>
<p><strong>Catatan:</strong> Mencegah satu kunci viral melumpuhkan satu shard di tengah klaster besar.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mengidentifikasi masalah hot key dan menerapkan teknik key salting untuk menyebarkan beban baca.</p>
<h4>Poin bahasan</h4>
<ul><li>Fungsi hash sempurna pun tak bisa memecah satu kunci tunggal yang menerima 90% trafik.</li><li>Dampak skew: CPU 1 node 100% sementara N − 1 node lain menganggur.</li><li>Key Salting: tambah sufiks acak 0..S−1 pada kunci panas ("item:42#0" .. "#9").</li><li>Trade-off: baca tersebar ke S shard, namun tulis/invalidation harus menyentuh semua S salinan.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Hot Key adalah kunci tunggal berfrekuensi ekstrem yang menjenuhkan satu shard. Key Salting memecah satu kunci panas menjadi S replika logis dengan sufiks #0 .. #(S−1).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Write/Invalidate(K) menulis ke seluruh S kunci K#0..K#(S−1); Read(K) memilih r ∈ [0, S − 1] secara acak, menurunkan beban CPU shard asal sebesar faktor S.</p>
<h4>Contoh &amp; latihan</h4>
<p>Flash sale "item:999" menerima 200.000 req/s pada klaster 20-shard (batas 50.000 req/s per shard). Dengan salting S = 10, trafik baca terpecah menjadi ~20.000 req/s di 10 shard berbeda. Latihan: Jika hot key menerima 150.000 read/s dan batas aman tiap shard 25.000 read/s, tentukan S minimum serta biaya write jika ada 5 update/s.</p>
<h4>Batas Cakupan</h4>
<p>Membahas penanganan hot key lewat salting di level kunci; replikasi basis data penuh tidak dibahas.</p>
<h4>Keterkaitan</h4>
<p>Menunjukkan batas alami partisi hash Subbab B–C dan melengkapi perlindungan stampede Bab 11 Subbab E. Rujukan: Kleppmann, Designing Data-Intensive Applications (2017), Bab 6; Oaks, Java Performance, Edisi ke-2 (2020), Bab 7.</p>
<h4>Kesalahan umum</h4>
<p>Menerapkan key salting S = 10 ke jutaan kunci reguler, yang memboroskan RAM 10× lipat dan memperlambat seluruh penulisan.</p>
</details>
<details>
<summary><h3>E. Rendezvous Hashing (Highest Random Weight / HRW) sebagai Alternatif Cincin</h3></summary>
<p><strong>Catatan:</strong> Menghitung node pemilik langsung tanpa memelihara ring atau virtual nodes.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menerapkan Rendezvous Hashing (HRW) untuk memetakan kunci secara konsisten dan membandingkannya dengan Consistent Hashing.</p>
<h4>Poin bahasan</h4>
<ul><li>HRW menghitung skor w_i = hash(k, S_i) dan memilih argmax_i w_i.</li><li>Konsistensi mutlak: jika pemenang mati, kunci otomatis pindah ke pemenang kedua.</li><li>Tidak butuh struktur ring maupun vnode, distribusi merata secara alami.</li><li>Biaya pemilihan O(N) per lookup kunci (cocok untuk N kecil/menengah).</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Rendezvous Hashing (HRW) memilih pemilik kunci k dengan mengevaluasi hash gabungan tiap pasangan (k, node_i) dan memilih node ber-skor tertinggi.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pemilik(k) = argmax_{i ∈ {1..N}} H(k || node_i). Untuk R replika, ambil R node ber-skor tertinggi. Biaya komputasi adalah O(N) evaluasi hash tanpa metadata cincin.</p>
<h4>Contoh &amp; latihan</h4>
<p>Server [S1, S2, S3] dengan skor H("user:77", S_i) = [412, 890, 615]: pemilik primer S2 (890). Jika S2 mati, kunci pindah ke S3 (615) tanpa mengubah pemilik kunci S1. Latihan: Untuk [A, B, C, D] dengan skor H(k, node) = [120, 780, 540, 310], tentukan node primer, replika kedua, dan dampak jika A dihapus.</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada HRW standar dan perbandingannya dengan Consistent Hashing.</p>
<h4>Keterkaitan</h4>
<p>Menjadi penutup komparatif bagi Consistent Hashing + Vnodes Subbab B–C serta dirangkum di Bab 18. Rujukan: Kleppmann, Designing Data-Intensive Applications (2017), Bab 6; Knuth, The Art of Computer Programming Vol. 3, Edisi ke-2 (1998), §6.4.</p>
<h4>Kesalahan umum</h4>
<p>Memakai HRW polos pada daftar ribuan server di dalam tight loop tanpa caching; biaya O(N) evaluasi hash akan membebani CPU.</p>
</details>
</details>

<details>
<summary><h2>Bab 16: Concurrent Hash Tables dan Sinkronisasi Multi-Thread</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas strategi membuat hash table aman dan cepat di prosesor multi-core: lock striping, refinable locks, lock-free split-ordered lists, dan optimistic cuckoo.</p>
<details>
<summary><h3>A. Bottleneck Global Lock vs Lock Striping (Segment Locking)</h3></summary>
<p><strong>Catatan:</strong> Mengurai antrean thread pada tabel hash multi-core.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menerapkan lock striping berjumlah tetap L untuk meningkatkan paralelisme baca/tulis pada tabel hash.</p>
<h4>Poin bahasan</h4>
<ul><li>Global mutex membatasi throughput ke 1 core meski CPU punya 64 core.</li><li>Lock Striping: membagi kunci ke L lock independen berdasarkan hash(k) mod L.</li><li>Ukuran larik lock L dipisah dari jumlah bucket m agar L tetap konstan.</li><li>Resize mengunci seluruh L stripe secara berurutan (0 → L−1).</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Lock Striping mempartisi kepemilikan sinkronisasi hash table ke L mutex/RWLock independen: operasi kunci k cukup mengunci locks[hash(k) mod L].</p>
<h4>Rumus &amp; prosedur</h4>
<p>Dengan L stripe dan hash seragam, peluang tabrakan lock antar dua thread turun menjadi 1/L. Saat resize, thread mengakuisisi locks[0..L−1] secara berurutan agar bebas deadlock sebelum menggandakan larik bucket.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada server 16-core dengan 16 penulis serentak, 1 global lock hanya melayani 1 thread (6,25%). Dengan L = 64 stripe, throughput melonjak ~12–14× karena tiap thread mengunci stripe berbeda secara paralel. Latihan: Hitung probabilitas dua thread yang mengakses dua kunci acak bertabrakan pada lock yang sama bila L = 32.</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada lock striping statis; pengubahan jumlah lock saat resize dibahas pada Subbab B.</p>
<h4>Keterkaitan</h4>
<p>Memperluas bucket lock Memcached Bab 14 Subbab D ke pola Herlihy &amp; Shavit, serta mendasari Subbab B. Rujukan: Herlihy &amp; Shavit, The Art of Multiprocessor Programming (2012/2020), §13.2; Oaks, Java Performance, Edisi ke-2 (2020), Bab 7.</p>
<h4>Kesalahan umum</h4>
<p>Mengunci stripe dengan urutan acak saat resize tanpa aturan indeks menaik, yang memicu deadlock.</p>
</details>
<details>
<summary><h3>B. Refinable Hash Set dan Resize Konkuren Bebas Deadlock</h3></summary>
<p><strong>Catatan:</strong> Menambah jumlah lock saat kapasitas tumbuh tanpa race condition.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menjelaskan protokol Refinable Hash Set (mark bit + quiescence) untuk mengubah ukuran larik lock saat resize.</p>
<h4>Poin bahasan</h4>
<ul><li>Keterbatasan L tetap saat tabel tumbuh dari ratusan ke jutaan elemen.</li><li>AtomicMarkableReference atas penunjuk owner dan array locks dinamis.</li><li>Protokol acquire(x): kunci bucket, lalu verifikasi ulang tabel belum berubah.</li><li>Fase quiescence: penunggu resize memastikan tak ada thread aktif memakai locks lama.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Refinable Hash Set memperbolehkan larik lock membesar 2× bersama larik bucket memakai penanda atomik hak resize serta jaminan seluruh pemegang lock lama sudah selesai (quiescent).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Saat resize(): pemenang CAS mengatur owner = (true, tid); menunggu semua lock lama bebas; mengalokasi table 2m dan locks 2L; memindahkan entri; lalu mereset owner = (false, null).</p>
<h4>Contoh &amp; latihan</h4>
<p>Tabel tumbuh dari m = 64 (L = 64) ke m = 128 (L = 128). Thread A di resize() memblokir acquire baru sambil menunggu Thread B melepas locks[5], lalu mengganti 128 lock secara aman. Latihan: Jelaskan mengapa acquire(x) wajib mengecek ulang apakah kapasitas tabel berubah setelah mengunci locks[idx].</p>
<h4>Batas Cakupan</h4>
<p>Membahas sinkronisasi berbasis lock yang diskalakan; pendekatan bebas-lock dibahas pada Subbab C.</p>
<h4>Keterkaitan</h4>
<p>Menjawab batas L konstan dari Subbab A dan dibandingkan dengan non-blocking Subbab C. Rujukan: Herlihy &amp; Shavit, The Art of Multiprocessor Programming (2012/2020), §13.2; Cormen dkk., Introduction to Algorithms, Edisi ke-4 (2022), §11.2.</p>
<h4>Kesalahan umum</h4>
<p>Mengganti referensi larik locks sebelum memastikan thread yang memegang pointer locks lama melepas kuncinya.</p>
</details>
<details>
<summary><h3>C. Lock-Free Hash Table: Split-Ordered Lists</h3></summary>
<p><strong>Catatan:</strong> Resize bebas-lock dengan mengurutkan kunci bit-terbalik di satu linked list.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menjelaskan ide Split-Ordered Lists (Shalev–Shavit) untuk resize tabel hash secara lock-free.</p>
<h4>Poin bahasan</h4>
<ul><li>Memindahkan simpul antar dua tabel secara lock-free via CAS sangat sulit.</li><li>Seluruh elemen tetap berada di satu lock-free linked list tunggal selamanya.</li><li>Pengurutan memakai bit-reversed hash (so_key); bucket hanya sentinel node penunjuk.</li><li>Resize cukup menyisipkan sentinel node baru secara lazy via CAS.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Split-Ordered List memisahkan penyimpanan (satu lock-free linked list terurut reverse-binary hash) dari indeks bucket (larik pointer ke sentinel node dalam list tersebut).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Regular key memakai so_key = rev(h) | 1 (LSB=1); sentinel bucket b memakai so_key = rev(b) &amp; ~1 (LSB=0). Karena MSB tak berubah saat kapasitas 2^k → 2^{k+1}, pemecahan bucket b cukup menyisipkan sentinel b + 2^k di posisi tengah list.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada m = 4: sentinel rev(0)=0000 dan rev(2)=0100. Saat m naik ke 8, sentinel 6(110) ber-rev 0110 disisipkan antara grup 2 dan 1 tanpa memindahkan satu pun simpul data! Latihan: Tentukan nilai bit-reversed 4-bit untuk regular key h = 0b1011 dan sentinel bucket b = 0b0110.</p>
<h4>Batas Cakupan</h4>
<p>Membahas desain konseptual Split-Ordered Lists; bukti linearizability formal berada di luar cakupan.</p>
<h4>Keterkaitan</h4>
<p>Memakai konsep reverse-binary mirip SCAN Redis Bab 13 Subbab D untuk konkurensi lock-free. Rujukan: Herlihy &amp; Shavit, The Art of Multiprocessor Programming (2012/2020), §13.3; Knuth, The Art of Computer Programming Vol. 3, Edisi ke-2 (1998), §6.4.</p>
<h4>Kesalahan umum</h4>
<p>Membuat seluruh sentinel node baru serentak saat size digandakan; inisialisasi dilakukan lazy saat bucket diakses.</p>
</details>
<details>
<summary><h3>D. Concurrent Cuckoo Hashing dan Optimistic Read Validation</h3></summary>
<p><strong>Catatan:</strong> Pembacaan tanpa lock lewat version counter pada dua slot kandidat.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Merancang lookup optimistik tanpa lock pada Concurrent Cuckoo Hashing dengan version counter per slot.</p>
<h4>Poin bahasan</h4>
<ul><li>Masalah lookup Cuckoo jika penulis memindahkan kunci di antara cek T₁ dan T₂.</li><li>Version Counter: genap (stabil) vs ganjil (sedang dimodifikasi).</li><li>Protokol pembaca: baca T₁, baca T₂, validasi ulang versi kedua slot tetap sama dan genap.</li><li>Penulis memisahkan fase find-path dan eksekusi swap satu-per-satu dari ujung rantai.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Concurrent Cuckoo Hashing menghindari read lock via optimistic version validation: pembaca membaca nilai dan versi slot tanpa mengunci, lalu mengulang jika versi berubah.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Read(k): v1 = ver(T₁[h₁(k)]), cek T₁; v2 = ver(T₂[h₂(k)]), cek T₂; jika v1/v2 ganjil atau versi berubah saat cek ulang, retry. Penulis memakai fine-grained lock per langkah swap dan menaikkan versi (+1 sebelum, +1 sesudah).</p>
<h4>Contoh &amp; latihan</h4>
<p>Pembaca cek T₁[2] (v=4, miss), lalu penulis memindahkan X dari T₂[5] ke T₁[2] (v=6). Pembaca mendapati T₂[5] kosong, namun validasi ulang melihat v(T₁[2]) = 6 ≠ 4 sehingga otomatis retry dan menemukan X di T₁[2]. Latihan: Mengapa penulisan swap harus memindahkan kunci dari ujung rantai pengusiran ke belakang terlebih dahulu, bukan dari depan?</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada optimistic lookup dan fine-grained swap; varian tanpa stash penuh tidak dibahas.</p>
<h4>Keterkaitan</h4>
<p>Menggabungkan Cuckoo Hashing Bab 8 Subbab A–B dengan sinkronisasi tanpa read lock. Rujukan: Herlihy &amp; Shavit, The Art of Multiprocessor Programming (2012/2020), §13.4; Cormen dkk., Introduction to Algorithms, Edisi ke-4 (2022), §11.4.</p>
<h4>Kesalahan umum</h4>
<p>Mengembalikan 'not found' tanpa validasi ulang version counter setelah memeriksa dua slot; ini menimbulkan false negative saat perpindahan kunci konkuren.</p>
</details>
<details>
<summary><h3>E. Pemilihan Primitif Konkurensi: RWLock vs Sharded Map vs Lock-Free</h3></summary>
<p><strong>Catatan:</strong> Memilih strategi konkurensi sesuai rasio baca/tulis dan biaya pemeliharaan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mengevaluasi kapan memakai RWLock, Sharded Hash Map, atau Lock-Free berdasarkan profil beban kerja multi-core.</p>
<h4>Poin bahasan</h4>
<ul><li>RWLock tunggal: sederhana untuk 99% baca, namun cache-line bouncing pada counter pembaca.</li><li>Sharded Map (DashMap/ConcurrentHashMap): P shard independen, paling seimbang untuk beban campuran.</li><li>Lock-Free: latensi terburuk terjaga, namun kompleksitas memory reclamation tinggi.</li><li>Ukur contention dengan profiler sebelum beralih ke lock-free.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Sharded Hash Map membagi tabel menjadi P partisi independen (masing-masing punya tabel hash dan lock sendiri) sehingga operasi pada shard berbeda berjalan paralel.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pada RWLock tunggal, throughput tulis tersaturasi di 1 core dan counter pembaca memicu invalidasi cache O(N) per baca. Pada P = 64 shard, throughput baca dan tulis berskala linier hingga puluhan core tanpa kerumitan hazard pointer.</p>
<h4>Contoh &amp; latihan</h4>
<p>Beban 32 thread (80% tulis, 20% baca): RwLock&lt;HashMap&gt; mencapai ~1,2 juta ops/s akibat contention, sedangkan 64-shard HashMap menembus ~28 juta ops/s dengan kode jauh lebih sederhana. Latihan: Pilih primitif konkurensi terbaik untuk: (1) tabel konfigurasi 100.000 read/s &amp; 1 write/jam; (2) indeks sesi 50% insert/update di 32-core.</p>
<h4>Batas Cakupan</h4>
<p>Membatasi evaluasi pada tiga pola konkurensi utama in-memory; mekanisme RCU/epoch lanjut tidak dibahas rinci.</p>
<h4>Keterkaitan</h4>
<p>Merangkum Bab 16 Subbab A–D dan menjadi masukan bagi audit performa Bab 17 serta matriks Bab 18. Rujukan: Herlihy &amp; Shavit, The Art of Multiprocessor Programming (2012/2020), §13.2–13.3; Oaks, Java Performance, Edisi ke-2 (2020), Bab 7.</p>
<h4>Kesalahan umum</h4>
<p>Menulis struktur lock-free kustom tanpa hazard pointer/epoch reclamation, yang berakibat bug use-after-free di produksi.</p>
</details>
</details>

<details>
<summary><h2>Bab 17: Keamanan, Profiling Memori, dan Debugging Produksi</h2></summary>
<p><strong>Catatan:</strong> Bab ini membekali rekayasawan dengan diagnostik produksi: deteksi anomali collision, profiling memori flat vs node, bug klasik kunci, fuzzing, dan analisis tail latency.</p>
<details>
<summary><h3>A. Mendeteksi Degradasi Collision dan Anomali Panjang Rantai/Probe</h3></summary>
<p><strong>Catatan:</strong> Mengenali gejala tabel hash yang diam-diam melambat ke O(n).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mengukur distribusi bucket, panjang rantai maksimum, dan probe distance untuk mendeteksi degradasi hash atau HashDoS.</p>
<h4>Poin bahasan</h4>
<ul><li>Metrik rata-rata sering menyembunyikan anomali persentil p99.</li><li>Separate chaining sehat: distribusi Poisson (max chain ≤ 5–8 pada α = 1).</li><li>Open addressing bahaya: rata-rata probe &gt; 5 atau max PSL melonjak.</li><li>Uji chi-square (χ²) untuk memverifikasi keseragaman sebaran hash di staging.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Degradasi collision terjadi ketika sebaran hash menyimpang dari SUHA, memusatkan banyak kunci ke segelintir bucket akibat hash buruk atau HashDoS.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Uji χ² pada m bucket dan n kunci (ekspektasi E = n / m): χ² = ∑_{j=0}^{m−1} (O_j − E)² / E. Pada hash seragam, rasio χ² / (m − 1) ≈ 1,0; jika ≫ 1 (misal &gt; 2,0), distribusi bermasalah.</p>
<h4>Contoh &amp; latihan</h4>
<p>Tabel m = 1.000, n = 4.000 (E = 4): hash sehat memberi χ² ≈ 990 (rasio ~0,99). Jika 3.800 URL menumpuk di 1 bucket karena hanya meng-hash 4 karakter awal, χ² &gt; 3,6 juta (rasio &gt; 3.600). Latihan: Hitung nilai χ² untuk m = 4 bucket dan n = 20 kunci dengan isi [14, 2, 2, 2], lalu simpulkan keseragamannya.</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada diagnostik distribusi hash; perbaikan fungsi hash mengacu ke Bab 2–3.</p>
<h4>Keterkaitan</h4>
<p>Menghubungkan teori SUHA Bab 1 dan SipHash Bab 3 dengan observabilitas produksi. Rujukan: Knuth, The Art of Computer Programming Vol. 3, Edisi ke-2 (1998), §6.4; Cormen dkk., Introduction to Algorithms, Edisi ke-4 (2022), §11.2.</p>
<h4>Kesalahan umum</h4>
<p>Hanya memantau load factor α = n / m saat debugging kelambatan; α = 0,5 pun tetap O(n) jika kunci menumpuk di satu bucket.</p>
</details>
<details>
<summary><h3>B. Profiling Jejak Memori: Node-Based vs Flat Hash Table (SwissTable)</h3></summary>
<p><strong>Catatan:</strong> Memangkas overhead pointer dan tekanan Garbage Collector di RAM.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membandingkan overhead memori per entri antara node-based chaining dan flat open addressing modern (SwissTable).</p>
<h4>Poin bahasan</h4>
<ul><li>Biaya pointer, alignment, dan header GC pada node-based chaining (misal Java HashMap).</li><li>Flat Table (SwissTable): 1 byte control metadata (H2 + status) per slot tanpa pointer.</li><li>Dampak langsung jumlah objek kecil terhadap jeda Garbage Collector.</li><li>Rasio overhead metadata terhadap ukuran payload aktual.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Memory footprint hash table meliputi ukuran payload (K, V) ditambah overhead struktural (slot pointer, node wrapper, next pointer, padding, header GC).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk entri (K=8 B, V=8 B = 16 B) pada 64-bit: Node-based (~48 B node + slot pointer ≈ 52 B/entri pada α=0,75). Flat SwissTable (α=0,875): (1 B ctrl + 16 B) / 0,875 ≈ 19,4 B/entri (hemat &gt; 2,6×).</p>
<h4>Contoh &amp; latihan</h4>
<p>Menyimpan 10 juta pasangan (int64, int64) (data 160 MB): node-based chaining memakan ~520–640 MB dan membebani GC; flat hash table memakan ~195 MB dalam 2 larik kontigu tanpa tekanan GC per entri. Latihan: Hitung selisih RAM untuk 5.000.000 entri (payload 24 B) antara node-based (overhead 32 B/entri + 8 B/slot di α = 0,75) dan flat table (overhead 1 B/slot di α = 0,875).</p>
<h4>Batas Cakupan</h4>
<p>Membahas profil memori struktur hash table in-memory; tuning spesifik runtime hanya disinggung seperlunya.</p>
<h4>Keterkaitan</h4>
<p>Menyatukan Bab 5, Redis listpack Bab 13, dan Memcached slab Bab 14 dalam perspektif profiling. Rujukan: Oaks, Java Performance, Edisi ke-2 (2020), Bab 7; Bryant &amp; O'Hallaron, CS:APP, Edisi ke-3 (2016), §6.4.</p>
<h4>Kesalahan umum</h4>
<p>Memakai Map&lt;Integer, Integer&gt; berbasis objek boxed di bahasa ber-GC untuk jutaan integer; overhead wrapper bisa melebihi 4× ukuran datanya.</p>
</details>
<details>
<summary><h3>C. Bug Klasik: Mutasi Kunci, Ketidakcocokan equals/hashCode, dan Random Seed</h3></summary>
<p><strong>Catatan:</strong> Mencegah bug sunyi yang membuat entri tersimpan tak pernah ditemukan lagi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mendiagnosis tiga sumber bug paling sering pada pemakaian hash table di aplikasi nyata.</p>
<h4>Poin bahasan</h4>
<ul><li>Mutasi field kunci setelah insert: hash berubah, pencarian jatuh ke bucket salah.</li><li>Pelanggaran equals() == true ⇒ hashCode() sama: entri duplikat masuk atau hilang.</li><li>Random Hash Seed lintas proses (PYTHONHASHSEED): nilai hash tak boleh disimpan ke disk.</li><li>Kasus khusus floating-point NaN dan -0.0 vs +0.0 sebagai kunci.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Tiga invarian wajib pemakaian hash table: (1) kunci imutabel selama berada di tabel; (2) kesetaraan nilai menyiratkan kesetaraan hash; (3) hash acak per-proses tidak boleh dipersistensikan.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Jika objek k dimutasi dari h(k_lama) ke k_baru tanpa remove-insert, lookup(k_baru) memeriksa bucket h(k_baru) ≠ h(k_lama) dan mengembalikan miss, sementara iterasi tetap menemukan entri 'hantu' tersebut.</p>
<h4>Contoh &amp; latihan</h4>
<p>Proses A menyimpan hash("user_42") dari Python (PYTHONHASHSEED acak) ke PostgreSQL (−4819201), lalu proses B menghasilkan +910234 dan gagal cocok. Gunakan hash deterministik (xxHash/SHA-256) untuk penyimpanan persisten. Latihan: Temukan dua bug fatal jika kelas `Point(x, y)` mutable mendefinisikan `equals` pada `(x, y)` tetapi `hashCode` memakai alamat objek default.</p>
<h4>Batas Cakupan</h4>
<p>Membahas bug penggunaan tingkat aplikasi; kontrak formal hash telah dibahas pada Bab 3 Subbab E.</p>
<h4>Keterkaitan</h4>
<p>Mengaitkan kontrak equals/hashCode Bab 3 Subbab D dan imutabilitas Bab 3 Subbab E dengan kasus debugging nyata. Rujukan: Goodrich dkk., Data Structures and Algorithms in Java, Edisi ke-6 (2014), §10.2.1; Oaks, Java Performance, Edisi ke-2 (2020), Bab 7.</p>
<h4>Kesalahan umum</h4>
<p>Menggunakan std::hash atau Python hash() sebagai checksum permanen di database atau protokol jaringan.</p>
</details>
<details>
<summary><h3>D. Pengujian Unit dan Property-Based Fuzzing untuk Open Addressing + Tombstones</h3></summary>
<p><strong>Catatan:</strong> Membuktikan tabel hash kustom bebas bug sudut lewat ribuan operasi acak.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Merancang test suite berbasis differential fuzzing untuk memverifikasi implementasi hash table kustom.</p>
<h4>Poin bahasan</h4>
<ul><li>Unit test manual gagal menangkap bug rantai tombstone dan resize.</li><li>Differential Testing: bandingkan tabel kustom terhadap kamus referensi bahasa pada urutan acak.</li><li>Skenario wajib: churn insert-delete di α tinggi, hapus kunci tak ada, dan collision paksa.</li><li>Invarian per langkah: size(), contains(), dan bebas infinite loop.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Differential Fuzzing menguji struktur kustom dengan ribuan operasi acak (insert, delete, get, resize) secara paralel terhadap oracle sederhana dan memastikan kedua isi identik di tiap langkah.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Generator menguji: (1) kunci sempit ∈ [0, 31] untuk churn tombstone tinggi; (2) fungsi hash konstan h(k) = 0 untuk menguji rantai collision penuh dan terminasi loop saat tabel penuh tombstone.</p>
<h4>Contoh &amp; latihan</h4>
<p>Tabel linear probing kustom lolos 20 unit test, namun gagal di langkah ke-147 fuzzer: 16 slot terisi 4 entri aktif + 12 tombstone; pencarian kunci baru terjebak infinite loop karena lupa batas maksimal m langkah. Latihan: Rancang 4 skenario uji otomatis untuk tabel Linear Probing berkapasitas awal 8 dengan tombstone dan α_max = 0,75.</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada metodologi pengujian kebenaran struktur hash table sekuensial.</p>
<h4>Keterkaitan</h4>
<p>Menguji edge-case tombstone Bab 5 Subbab D dan resize Bab 7 Subbab B. Rujukan: Sedgewick &amp; Wayne, Algorithms, Edisi ke-4 (2011), §3.4; Knuth, The Art of Computer Programming Vol. 3, Edisi ke-2 (1998), §6.4.</p>
<h4>Kesalahan umum</h4>
<p>Hanya menguji insert berurutan lalu delete berurutan tanpa pola churn campuran; bug probe chain terputus hanya muncul pada pola campuran.</p>
</details>
<details>
<summary><h3>E. Analisis Tail Latency p99: Stop-the-World Rehash vs Incremental Rehash</h3></summary>
<p><strong>Catatan:</strong> Menjaga SLA latensi layanan saat trafik melonjak.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mengevaluasi profil latensi p50, p99, dan p99.9 antara rehash penuh dan incremental rehash di produksi.</p>
<h4>Poin bahasan</h4>
<ul><li>p50 tetap ~100 ns, sementara p99.9 melonjak ribuan kali saat rehash penuh.</li><li>Dampak cascading timeout: 1 jeda 100 ms mengantrekan ratusan permintaan.</li><li>Incremental rehash menyebar biaya ekspansi menjadi tambahan konstan kecil per operasi.</li><li>Strategi pre-sizing (with_capacity(n)) bila ukuran akhir diketahui di muka.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Tail Latency (p99/p99.9) mengukur batas latensi 1% atau 0,1% permintaan paling lambat; pada tabel hash dinamis, lonjakan umumnya berasal dari stop-the-world rehash.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Jika 100.000 operasi memakan 0,1 µs dan operasi ke-100.000 memicu rehash 20 ms: p50 = 0,1 µs, rata-rata = 0,3 µs, namun latensi maksimum (p99.999) melonjak ke 20.000 µs (200.000× lebih lambat dari p50).</p>
<h4>Contoh &amp; latihan</h4>
<p>Batch JSON 500.000 item: memakai HashMap::with_capacity(670_000) langsung mengalokasikan kapasitas final sekali di awal, meniadakan 19 rehash beruntun dan memangkas waktu muat hingga 45%. Latihan: Layanan memproses 20.000 req/s dan mengalami stop-the-world rehash 40 ms. Hitung jumlah request yang tertahan di antrean selama satu kejadian rehash tersebut.</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada profil latensi akibat rehash tabel hash; tuning jaringan dan penjadwal OS di luar cakupan.</p>
<h4>Keterkaitan</h4>
<p>Menutup Bab 17 dengan menghubungkan Bab 7 Subbab E dan Bab 13 Subbab B. Rujukan: Oaks, Java Performance, Edisi ke-2 (2020), Bab 7; Kleppmann, Designing Data-Intensive Applications (2017), Bab 3.</p>
<h4>Kesalahan umum</h4>
<p>Mengandalkan rata-rata (mean latency) saat mengevaluasi tabel hash produksi; lonjakan p99 akibat rehash tersamar oleh jutaan operasi cepat.</p>
</details>
</details>

<details>
<summary><h2>Bab 18: Matriks Keputusan, Sintesis Arsitektur, dan Jembatan ke Buku 04</h2></summary>
<p><strong>Catatan:</strong> Bab penutup ini merangkum matriks pemilihan strategi collision dan struktur data, checklist produksi, skenario desain, serta transisi menuju Buku 04.</p>
<details>
<summary><h3>A. Matriks Keputusan Strategi Collision: Chaining vs Linear Probing vs Robin Hood vs SwissTable</h3></summary>
<p><strong>Catatan:</strong> Memilih implementasi hash table internal sesuai profil perangkat keras dan data.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membandingkan empat strategi penyelesaian collision utama berdasarkan lokalitas cache, perilaku α tinggi, penghapusan, dan memori.</p>
<h4>Poin bahasan</h4>
<ul><li>Separate Chaining: tahan α &gt; 1, nilai besar, pointer stabil, namun cache miss pointer-chasing.</li><li>Linear Probing: cepat untuk kunci kecil di α ≤ 0,5, rentan clustering dan butuh tombstone.</li><li>Robin Hood: varian probe rendah, α aman hingga ~0,85, mendukung backward-shift deletion.</li><li>SwissTable (SIMD): 16 slot metadata dicek paralel via SIMD, standar modern.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Pemilihan strategi collision adalah kompromi antara rasio cache hit CPU, batas α_max, kompleksitas penghapusan, dan stabilitas alamat objek.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Batas α praktis: Linear Probing α ≤ 0,5–0,65; Robin Hood α ≤ 0,85; SwissTable α ≤ 0,875 (7/8); Separate Chaining α ≤ 1,0–1,5. Stabilitas referensi pointer ke nilai saat rehash hanya diberikan alami oleh Separate Chaining.</p>
<h4>Contoh &amp; latihan</h4>
<p>Untuk 50 juta kunci int64 statis: SwissTable memakai ~19 B/entri (~12 ns/lookup), sedangkan chaining node-based memakai ~52 B/entri (~1,6 GB lebih boros, ~35 ns). Untuk nilai besar yang direferensikan lintas modul seperti Redis, chaining unggul. Latihan: Pilih strategi collision terbaik untuk: (a) tabel simbol kecil super-cepat di parser C++; (b) kamus nilai besar dengan pointer objek stabil saat rehash.</p>
<h4>Batas Cakupan</h4>
<p>Terbatas pada perbandingan empat strategi hash table in-memory Buku 03.</p>
<h4>Keterkaitan</h4>
<p>Menyatukan evaluasi Bab 4, 5, 6, 13, dan 17 Subbab B ke dalam satu kerangka keputusan. Rujukan: Cormen dkk., Introduction to Algorithms, Edisi ke-4 (2022), §11.2–11.4; Knuth, The Art of Computer Programming Vol. 3, Edisi ke-2 (1998), §6.4.</p>
<h4>Kesalahan umum</h4>
<p>Memilih Linear Probing tanpa tombstone/backward-shift atau tanpa batas α ≤ 0,7 saat beban kerja banyak melakukan penghapusan.</p>
</details>
<details>
<summary><h3>B. Matriks Keputusan Struktur Data: Hash Table vs Larik Terurut vs Indeks Terurut (Buku 04)</h3></summary>
<p><strong>Catatan:</strong> Mengetahui batas kapan Hash Table bukan lagi alat yang tepat.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membandingkan Hash Table dengan larik terurut dan indeks terurut untuk mencocokkan kebutuhan kueri dan ukuran data.</p>
<h4>Poin bahasan</h4>
<ul><li>Hash Table: unggul pada point lookup/insert/delete O(1) rata-rata tanpa urutan.</li><li>Larik Terurut (Binary Search): nol overhead pointer, cocok untuk data statis dengan range query.</li><li>Struktur Indeks Terurut (Buku 04): wajib untuk ORDER BY, range scan [a, b], dan worst-case deterministik.</li><li>Pada n sangat kecil (n ≤ 16), pemindaian linear larik sering mengalahkan hash table.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Hash Table mencapai O(1) rata-rata dengan mengorbankan keterurutan kunci. Arsitek wajib memeriksa apakah aplikasi membutuhkan operasi berbasis urutan atau jaminan worst-case ketat.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Hash Table [Point: O(1) avg, Range: O(n), Min/Max: O(n), Memori: O(n/α)]; Larik Terurut Statis [Point: O(log n), Range: O(log n + k), Insert: O(n), Memori: O(n)]. Struktur pohon terurut beserta kompleksitasnya dibahas lengkap di Buku 04.</p>
<h4>Contoh &amp; latihan</h4>
<p>Untuk N = 8 bendera konfigurasi, scan linear larik 8 elemen butuh ~4 ns (1 cache line), lebih cepat dari SipHash + masking (~20 ns). Pada N = 1.000.000 sesi tanpa range query, Hash Table memangkas lookup dari ~20 langkah ke 1–2 akses. Latihan: Tentukan struktur terbaik untuk: (1) 12 kode mata uang tetap; (2) indeks 5 juta ID transaksi untuk cek duplikat; (3) kueri rentang tanggal log 5 juta baris.</p>
<h4>Batas Cakupan</h4>
<p>Menjaga Batas Cakupan Buku 03: TIDAK membahas algoritma atau rotasi struktur tree (dibahas di Buku 04).</p>
<h4>Keterkaitan</h4>
<p>Mengukuhkan batas cakupan Bab 1 Subbab B dan Bab 9 Subbab E sebelum melangkah ke Buku 04. Rujukan: Sedgewick &amp; Wayne, Algorithms, Edisi ke-4 (2011), §3.4; Kleppmann, Designing Data-Intensive Applications (2017), Bab 3.</p>
<h4>Kesalahan umum</h4>
<p>Memaksakan Hash Table untuk leaderboard waktu-nyata atau pencarian rentang tanggal lalu melakukan sorting O(n log n) di tiap permintaan.</p>
</details>
<details>
<summary><h3>C. Daftar Periksa (Checklist) Rekayasa Hash Table di Produksi</h3></summary>
<p><strong>Catatan:</strong> Panduan audit cepat sebelum menayangkan sistem berbasis hash table.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menyusun checklist teknis mulai dari fungsi hash, pre-sizing, keamanan, hingga observabilitas produksi.</p>
<h4>Poin bahasan</h4>
<ul><li>Kunci &amp; Kontrak: kunci imutabel, equals/hashCode konsisten, tahan HashDoS (SipHash/random seed).</li><li>Kapasitas &amp; Latensi: pre-sizing (with_capacity) bila ukuran diketahui; incremental rehash bila p99 ketat.</li><li>Kebijakan Memori: batas kapasitas + eviksi/TTL jika menjadi cache.</li><li>Observabilitas: pantau load factor, chain/probe p99, cache hit ratio, dan hot key skew.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Checklist Rekayasa Produksi memverifikasi keamanan, kebenaran, batas memori, latensi ekor, dan skalabilitas sebelum layanan berbasis hash table dirilis.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Lima gerbang audit: (1) Keamanan: SipHash/seed acak aktif? (2) Kebenaran: kunci imutabel &amp; bukan hash proses disimpan ke disk? (3) Memori: α terpantau &amp; cache punya TTL/eviksi? (4) Latensi: pre-sizing/incremental rehash aktif? (5) Skala: Consistent Hashing + Vnodes + proteksi hot key aktif?</p>
<h4>Contoh &amp; latihan</h4>
<p>Audit layanan sesi menemukan HashMap tanpa TTL (potensi OOM 14 hari) dan input header HTTP memakai hash non-acak. Menambah LRU + TTL 24 jam (Bab 11) dan mengaktifkan SipHash (Bab 3) menutup kedua risiko. Latihan: Audit rancangan pemendek URL yang menyimpan 100% tautan di HashMap tanpa TTL dan mempartisi 4 server memakai hash(code) mod 4 menggunakan 5 gerbang checklist di atas.</p>
<h4>Batas Cakupan</h4>
<p>Merupakan rangkuman praktis rekayasa Buku 03 tanpa membahas arsitektur aplikasi di luar struktur data.</p>
<h4>Keterkaitan</h4>
<p>Mengintegrasikan praktik terbaik dari Bab 3, 7, 11, 15, dan 17. Rujukan: Oaks, Java Performance, Edisi ke-2 (2020), Bab 7; Kleppmann, Designing Data-Intensive Applications (2017), Bab 3 &amp; Bab 6.</p>
<h4>Kesalahan umum</h4>
<p>Melewati audit karena pengujian lokal 100 baris berjalan mulus; kegagalan hash table baru muncul pada skala juta kunci atau input adversarial.</p>
</details>
<details>
<summary><h3>D. Tiga Skenario Pemilihan Arsitektur Hash Table (Studi Kasus Ringkas)</h3></summary>
<p><strong>Catatan:</strong> Menguji sintesis seluruh konsep buku pada tiga skenario rekayasa nyata.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Memilih arsitektur hash table paling tepat untuk tiga skenario sistem dengan batasan berbeda.</p>
<h4>Poin bahasan</h4>
<ul><li>Skenario 1: Analitik single-node 100 juta baris GROUP BY dengan 50.000 grup unik.</li><li>Skenario 2: Cache API 500 GB tersebar di 20 server dengan lonjakan trafik selebritas.</li><li>Skenario 3: Kamus routing statis 2 juta entri read-only di sistem embedded ber-RAM ketat.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Sintesis arsitektural memetakan beban kerja (baca/tulis, statis/dinamis, batas RAM, node, SLA) ke kombinasi fungsi hash, resolusi tabrakan, dan skema distribusi terbaik.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pemetaan: Skenario 1 → Flat Hash Aggregation (50.000 × 48 B ≈ 2,4 MB, muat di L3 cache, 1× lintasan O(N)); Skenario 2 → Memcached/Redis dengan Consistent Hashing + Vnodes (V=150) + Key Salting + TTL Jitter; Skenario 3 → MPHF (~2,5 bit/kunci ≈ 625 KB).</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada Skenario 1 (100 juta baris, 50.000 grup), flat hash map menjaga tabel agregasi 2,4 MB tetap hangat di CPU L3 cache dan memangkas waktu eksekusi dari 4,5 detik menjadi 0,4 detik. Latihan: Rancang arsitektur lengkap untuk Skenario 4: rate-limiter 100.000 req/s, 5 juta IP aktif, TTL 60 detik, dan p99 &lt; 2 ms.</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada sintesis komponen hash table Buku 03; orkestrasi kontainer berada di luar cakupan.</p>
<h4>Keterkaitan</h4>
<p>Menguji penerapan gabungan Bab 8, 11, 12, 13–15, dan 18 Subbab A. Rujukan: Kleppmann, Designing Data-Intensive Applications (2017), Bab 3 &amp; Bab 6; Silberschatz dkk., Database System Concepts, Edisi ke-7 (2019), Bab 15.</p>
<h4>Kesalahan umum</h4>
<p>Memakai solusi 'satu ukuran untuk semua' (misal klaster Redis untuk kamus statis embedded 2 juta kata, atau MPHF untuk data dinamis).</p>
</details>
<details>
<summary><h3>E. Ringkasan Buku 03 dan Jembatan Menuju Buku 04 (Struktur Data Pohon)</h3></summary>
<p><strong>Catatan:</strong> Menutup perjalanan O(1) dan membuka gerbang menuju struktur data berurutan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Merangkum fondasi Hash Table dari Buku 03 dan menjelaskan transisi menuju Struktur Data Pohon di Buku 04.</p>
<h4>Poin bahasan</h4>
<ul><li>Pencapaian Buku 03: akses O(1) rata-rata via fungsi hash seragam dan resolusi collision.</li><li>Pengorbanan fundamental: hilangnya relasi urutan antar kunci (tanpa range scan efisien).</li><li>Kapan aplikasi membutuhkan struktur hierarkis/terurut sebagai pelengkap hash table.</li><li>Peta transisi ke Buku 04: membawa fondasi kompleksitas menuju pembahasan lengkap struktur pohon.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Buku 03 menuntaskan spektrum Hash Table—dari fungsi hash klasik/kriptografis, chaining dan open addressing, dynamic rehashing, hingga Redis, Memcached, dan Consistent Hashing.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Inti Buku 03: operasi kesetaraan eksak mencapai O(1) rata-rata bila SUHA dan α terjaga; operasi berbasis urutan (&lt;, &gt;, BETWEEN, min/max) tetap O(n).</p>
<h4>Contoh &amp; latihan</h4>
<p>Di sistem nyata, Hash Table dan struktur terurut saling melengkapi: database memakai Hash Table untuk hash join (Bab 12D) dan lookup O(1), lalu menyerahkan indeks rentang terurut (Bab 9E) kepada struktur pohon di Buku 04. Latihan: Tuliskan satu paragraf refleksi teknis yang merangkum kapan mempertahankan Hash Table dan kapan beralih ke struktur terurut pada proyek Anda.</p>
<h4>Batas Cakupan</h4>
<p>Menegaskan penutupan Buku 03 sesuai Batas Cakupan: tidak membahas algoritma pohon apa pun karena materi pohon dimulai di Buku 04.</p>
<h4>Keterkaitan</h4>
<p>Menutup Bab 1–18 Buku 03 dan menjadi jembatan resmi menuju Buku 04 (Struktur Data Pohon). Rujukan: Cormen dkk., Introduction to Algorithms, Edisi ke-4 (2022), §11.1–11.5; Sedgewick &amp; Wayne, Algorithms, Edisi ke-4 (2011), §3.4.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap Hash Table menyelesaikan seluruh masalah pencarian sehingga mengabaikan kebutuhan indeks terurut untuk kueri rentang.</p>
</details>
</details>
