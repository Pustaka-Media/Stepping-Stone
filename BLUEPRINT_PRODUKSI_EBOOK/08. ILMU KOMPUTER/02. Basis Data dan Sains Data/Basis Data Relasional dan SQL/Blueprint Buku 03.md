<h1>Index: B-Tree dan Query Optimization</h1>

<h2>Daftar Bab Buku 03</h2>

<p><strong>Batas Cakupan:</strong> Index (B-tree/B+tree, Hash, GIN, GiST, BRIN; clustered vs non-clustered; composite index dan aturan ESR; covering index dan INCLUDE; partial dan expression index; pemeliharaan CONCURRENTLY, bloat, REINDEX); query optimization (statistik optimizer, histogram, EXPLAIN, EXPLAIN ANALYZE BUFFERS, operator scan dan join, sargability, penyetelan memori Sort/Hash, paralelisme dan partition pruning); aplikasi (pemantauan kueri lambat dan tuning performa database). TIDAK membahas NoSQL (dibahas di Buku 07-12, rumpun Basis Data NoSQL), sintaks dasar SQL query (Buku 01), DDL/DML umum (Buku 02), transaksi ACID dan isolasi (Buku 04), normalisasi/ERD (Buku 05), serta view, trigger, dan stored procedure (Buku 06).</p>


<details>
<summary><h2>Bab 1: Dasar Akses Penyimpanan dan Biaya I/O Basis Data</h2></summary>
<p><strong>Catatan:</strong> Bab ini menjelaskan cara RDBMS membaca halaman data fisik dari disk atau memori sebagai fondasi indeks.</p>
  <details>
  <summary><h3>A. Halaman Penyimpanan (Page/Block) dan Buffer Pool</h3></summary>
  <p><strong>Catatan:</strong> Memahami satuan baca terkecil di disk dan peran cache memori.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung jumlah halaman yang perlu dibaca untuk memindai tabel berukuran tertentu.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Ukuran halaman standar: 8 KB (PostgreSQL) dan 16 KB (MySQL InnoDB).</li>
    <li>Perbedaan <code>shared hit</code> (memori buffer pool) dibanding <code>read</code> (I/O sistem operasi/disk).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Halaman (page/block): unit I/O fisik terkecil RDBMS. Buffer pool: area RAM penyimpan salinan halaman yang sering diakses.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Hitung jumlah halaman tabel: <code>N_page = ceil(ukuran_tabel / ukuran_page)</code>. 2) Bandingkan rasio <code>hit / (hit + read)</code> untuk menilai efektivitas cache.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Tabel PostgreSQL sebesar 80 MB (81.920 KB) dengan ukuran halaman 8 KB menempati <code>81.920 / 8 = 10.240</code> halaman. Jika 9.728 halaman berasal dari buffer pool, rasio cache hit = <code>9.728 / 10.240 = 95,0%</code>. Latihan: Berapa halaman yang menempati tabel InnoDB 160 MB (163.840 KB) pada ukuran halaman 16 KB? Jawaban: <code>163.840 / 16 = 10.240</code> halaman.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas konfigurasi fisik RAID/NVMe atau arsitektur NoSQL (Buku 07-12).</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi landasan perhitungan biaya I/O pada pemindaian tabel (Bab 12) dan <code>EXPLAIN BUFFERS</code> (Bab 11).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira membaca 1 baris kecil hanya membaca beberapa bita dari disk, padahal seluruh halaman 8-16 KB tetap dibaca.</p>
  <p><strong>Sumber:</strong> Silberschatz, Korth, dan Sudarshan (2020), Database System Concepts, edisi ke-7, Bab 14 (Indexing).</p>
  </details>
  <details>
  <summary><h3>B. Sequential I/O vs Random I/O pada Pemindaian Data</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan alasan pemindaian penuh tabel kadang lebih cepat daripada memakai indeks.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan pola baca berurutan dan acak beserta titik impas pemilihannya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Sequential I/O membaca halaman berdekatan secara kontinu; Random I/O melompat antar lokasi halaman berdasarkan pointer indeks.</li>
    <li>Dampak nilai parameter <code>random_page_cost</code> (default 4,0) dibanding <code>seq_page_cost</code> (1,0) di PostgreSQL.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Rasio biaya halaman acak: perbandingan biaya satu pembacaan halaman acak terhadap satu pembacaan berurutan oleh optimizer.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Estimasi fraksi baris terpilih (selektivitas <code>s</code>). 2) Jika terlalu banyak halaman harus dilompati acak, planner lebih memilih <code>Seq Scan</code>. 3) Sesuaikan <code>random_page_cost</code> (misal 1,1-1,5) untuk SSD modern.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Tabel memiliki 1.000 halaman. Jika indeks memicu 400 lompatan acak dengan <code>random_page_cost = 4,0</code>, estimasi biaya I/O adalah <code>400 × 4,0 = 1.600</code>, lebih mahal daripada membaca semua 1.000 halaman berurutan (<code>1.000 × 1,0 = 1.000</code>). Latihan: Pada SSD dengan <code>random_page_cost = 1,2</code>, berapa biaya 400 lompatan acak? Jawaban: <code>400 × 1,2 = 480</code> (lebih murah dari 1.000).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas penyetelan sistem operasi atau parameter kernel filesystem.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan model biaya disk dengan pemilihan <code>Seq Scan</code> vs <code>Index Scan</code> pada Bab 12.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira <code>Seq Scan</code> selalu buruk dan memaksa pemakaian indeks untuk mengambil 40% isi tabel.</p>
  <p><strong>Sumber:</strong> PostgreSQL 19 Documentation, Bab 14 (Performance Tips: 14.1 Using EXPLAIN & 14.2 Statistics).</p>
  </details>
  <details>
  <summary><h3>C. Trade-off Baca vs Tulis akibat Penambahan Indeks</h3></summary>
  <p><strong>Catatan:</strong> Menimbang percepatan kueri baca terhadap biaya ekstra saat menulis baris.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung amplifikasi tulis ketika sebuah tabel memiliki banyak indeks sekunder.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Setiap <code>INSERT</code>, <code>DELETE</code>, dan <code>UPDATE</code> (non-HOT) harus memperbarui setiap indeks yang terkait.</li>
    <li>Risiko beban CPU, ruang disk, dan I/O akibat indeks berlebihan (over-indexing).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Write amplification: rasio jumlah struktur fisik yang harus diperbarui untuk satu perubahan logis pada baris tabel.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Daftar jumlah indeks aktif pada tabel <code>k</code>. 2) Untuk tiap <code>INSERT</code>, minimal <code>1 + k</code> struktur diperbarui (heap + semua indeks). 3) Hapus indeks yang tidak terpakai berdasarkan statistik penggunaan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Tabel <code>transaksi</code> memiliki 1 indeks PK dan 7 indeks sekunder (<code>k = 8</code>). Satu <code>INSERT</code> menyentuh <code>1 + 8 = 9</code> struktur fisik. Jika tabel menerima 2.000 <code>INSERT/detik</code>, terjadi sekitar <code>18.000</code> operasi tulis struktur/detik. Latihan: Berapa persen pengurangan operasi tulis struktur jika 3 indeks mubazir dihapus (dari 8 menjadi 5 indeks)? Jawaban: Dari 9 menjadi 6 operasi/baris, turun <code>(9 - 6) / 9 = 33,3%</code>.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas sintaks dasar perintah <code>INSERT/UPDATE/DELETE</code> (Buku 02).</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi pertimbangan desain pada indeks komposit (Bab 5) dan pemeliharaan indeks (Bab 9).</p>
  <h4>Kesalahan umum</h4>
  <p>Membuat indeks tunggal pada setiap kolom tabel tanpa memeriksa pola kueri aktual.</p>
  <p><strong>Sumber:</strong> Markus Winand (2012), SQL Performance Explained (Use The Index, Luke), Bab 1-6.</p>
  </details>
  <details>
  <summary><h3>D. Indeks Logis vs Struktur Fisik Heap dan Clustered</h3></summary>
  <p><strong>Catatan:</strong> Membedakan organisasi tabel tumpukan (heap) dari tabel terindeks klaster.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan arsitektur penyimpanan heap (PostgreSQL) dari clustered index (MySQL InnoDB dan SQL Server).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>PostgreSQL menyimpan baris di tabel heap tanpa urutan kunci tetap; indeks menyimpan pointer fisik <code>ctid</code>.</li>
    <li>MySQL InnoDB menyimpan seluruh baris data langsung di simpul daun clustered index berdasarkan <code>PRIMARY KEY</code>.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Heap table: struktur tabel tanpa pengurutan bawaan di mana baris ditempatkan pada ruang kosong tersedia. Clustered index: struktur B-tree yang daunnya memuat data baris utuh.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Kenali arsitektur RDBMS target. 2) Di InnoDB, rancang <code>PRIMARY KEY</code> ringkas dan monoton karena disalin ke setiap indeks sekunder. 3) Di PostgreSQL, perhatikan dampak ukuran baris dan lokasi heap.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada PostgreSQL, <code>SELECT</code> baris melalui indeks melakukan pencarian B-tree lalu satu lompatan ke heap menggunakan <code>ctid</code> (nomor halaman + offset). Di InnoDB, pencarian lewat <code>PRIMARY KEY</code> langsung menemukan baris utuh di simpul daun tanpa lompatan tambahan. Latihan: Apa isi pointer di simpul daun indeks sekunder MySQL InnoDB? Jawaban: Nilai <code>PRIMARY KEY</code> baris tersebut.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas struktur file internal SSTable atau LSM-tree pada NoSQL (Buku 09).</p>
  <h4>Keterkaitan</h4>
  <p>Diperdalam secara rinci pada Bab 4 (Clustered vs Non-Clustered Index).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengasumsikan perintah <code>CREATE TABLE</code> di PostgreSQL secara otomatis mengurutkan baris di disk berdasarkan <code>PRIMARY KEY</code>.</p>
  <p><strong>Sumber:</strong> MySQL 8.4 Reference Manual, Bab 10.3 (Optimization and Indexes) & Bab 17.6.2 (InnoDB Indexes). Silberschatz, Korth, dan Sudarshan (2020), Database System Concepts, edisi ke-7, Bab 14 (Indexing).</p>
  </details>
  <details>
  <summary><h3>E. Peta Siklus Kerja Optimizer dan Target Performa</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan lima tahap dari teks SQL hingga eksekusi rencana fisik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menelusuri jalur parsing, rewrite, optimasi berbasis biaya (CBO), dan eksekusi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Peran statistik tabel dalam memperkirakan jumlah baris (cardinality estimation).</li>
    <li>Target optimasi terukur: latensi p95/p99, jumlah buffer dibaca, dan throughput kueri.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Cost-Based Optimizer (CBO): komponen RDBMS yang membangkitkan beberapa alternatif rencana eksekusi lalu memilih rencana dengan estimasi biaya terendah.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Kumpulkan baseline latensi dan buffer hit/read. 2) Inspeksi rencana eksekusi via <code>EXPLAIN</code>. 3) Terapkan satu perubahan (indeks/penulisan ulang/statistik), lalu ukur ulang selisih metrik.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Optimasi memangkas buffer yang dibaca dari 50.000 halaman menjadi 120 halaman dan latensi dari 420 ms menjadi 3,5 ms (percepatan <code>420 / 3,5 = 120×</code>). Latihan: Mengapa estimasi biaya pada <code>EXPLAIN</code> tidak sama dengan satuan milidetik? Jawaban: Karena <code>cost</code> adalah satuan relatif internal planner berdasarkan bobot CPU dan I/O, bukan waktu nyata.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas sintaks dasar kueri <code>SELECT</code> (Buku 01).</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi peta jalan menuju Bab 10 (Statistik), Bab 11 (<code>EXPLAIN</code>), dan Bab 15-19 (Tuning).</p>
  <h4>Kesalahan umum</h4>
  <p>Menilai optimasi berhasil hanya dari satu kali pengukuran waktu eksekusi tanpa memeriksa jumlah blok/buffer.</p>
  <p><strong>Sumber:</strong> PostgreSQL 19 Documentation, Bab 14 (Performance Tips: 14.1 Using EXPLAIN & 14.2 Statistics).</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Struktur Data B-Tree dan B+Tree pada Indeks Relasional</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan anatomi pohon seimbang B-tree/B+tree, perhitungan tinggi pohon, serta mekanisme pencarian.</p>
  <details>
  <summary><h3>A. Anatomi Node Root, Branch, dan Leaf pada B+Tree</h3></summary>
  <p><strong>Catatan:</strong> Membedakan peran simpul internal dan simpul daun berantai.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan cara B+tree menjaga waktu pencarian tetap logaritmik dan mendukung pemindaian rentang.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Simpul root dan internal hanya menyimpan kunci pemisah dan pointer ke node anak.</li>
    <li>Simpul daun (leaf) tersusun berurutan dan saling terhubung via doubly linked list untuk mempercepat <code>BETWEEN</code> dan <code>ORDER BY</code>.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>B+tree: pohon pencarian seimbang berfaktor percabangan (fanout) tinggi di mana semua pasangan kunci-pointer baris berada di tingkat daun yang sama kedalaman.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Mulai dari root node. 2) Lakukan pencarian biner di dalam halaman node untuk memilih cabang anak. 3) Turun hingga leaf node; ikuti tautan daun samping bila kueri meminta rentang nilai.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Satu leaf page memuat rata-rata 200 entri terurut. Untuk mencari rentang 500 baris berurutan, mesin menuruni pohon satu kali lalu menyusuri sekitar <code>ceil(500 / 200) = 3</code> leaf page bersebelahan lewat tautan daun. Latihan: Mengapa semua daun pada B+tree berada pada kedalaman yang sama? Jawaban: Karena pohon diseimbangkan otomatis lewat pemisahan simpul (node split) ke atas saat penuh.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas implementasi B-tree di memori aplikasi non-database.</p>
  <h4>Keterkaitan</h4>
  <p>Dasar seluruh analisis kinerja indeks B-tree pada Bab 3 sampai Bab 8.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira B-tree di basis data adalah pohon biner (binary search tree) dengan hanya 2 anak per simpul.</p>
  <p><strong>Sumber:</strong> Markus Winand (2012), SQL Performance Explained (Use The Index, Luke), Bab 1-6. Silberschatz, Korth, dan Sudarshan (2020), Database System Concepts, edisi ke-7, Bab 14 (Indexing).</p>
  </details>
  <details>
  <summary><h3>B. Menghitung Tinggi Pohon (Tree Height) dan Fanout</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan mengapa tabel jutaan baris tetap dicari dalam 3 hingga 4 langkah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung tinggi B+tree berdasarkan jumlah baris <code>N</code> dan faktor percabangan <code>f</code>.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Rumus tinggi pohon <code>h ≈ ceil(log_f(N))</code> dengan fanout tipikal 200-500 pada kunci bilangan bulat.</li>
    <li>Dampak ukuran kunci indeks terhadap penurunan fanout dan kenaikan tinggi pohon.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Fanout (<code>f</code>): jumlah rata-rata cabang anak yang dapat ditampung oleh satu halaman simpul internal.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Estimasi ukuran 1 entri kunci + pointer anak (bita). 2) Hitung <code>f = floor(ukuran_page_efektif / ukuran_entri)</code>. 3) Hitung tinggi <code>h = ceil(log_f(N))</code>.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Halaman 8 KB memiliki ruang efektif 7.600 bita. Jika 1 entri <code>BIGINT</code> + pointer memakan 19 bita, maka <code>f = floor(7.600 / 19) = 400</code>. Untuk <code>N = 64.000.000</code> baris, <code>400^3 = 64.000.000</code> sehingga tinggi pohon hanya <code>h = 3</code> tingkat (+1 bila dihitung root). Latihan: Berapa tinggi pohon jika <code>f = 200</code> dan <code>N = 8.000.000</code>? Jawaban: Karena <code>200^3 = 8.000.000</code>, tepat 3 tingkat percabangan.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas kompresi prefiks atau deduplikasi tuple PostgreSQL 13+ secara fisik.</p>
  <h4>Keterkaitan</h4>
  <p>Menjelaskan dampak tipe data kunci terhadap ruang indeks pada Bab 3 dan 4.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira pertumbuhan tabel dari 1 juta ke 100 juta baris membuat pencarian indeks 100 kali lebih lambat.</p>
  <p><strong>Sumber:</strong> Silberschatz, Korth, dan Sudarshan (2020), Database System Concepts, edisi ke-7, Bab 14 (Indexing).</p>
  </details>
  <details>
  <summary><h3>C. Operasi Pencarian Kesetaraan, Rentang, dan Prefix LIKE</h3></summary>
  <p><strong>Catatan:</strong> Memetakan predikat SQL mana saja yang dapat dilayani indeks B-tree.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan apakah operator <code>=</code>, <code>&lt;</code>, <code>&gt;=</code>, <code>BETWEEN</code>, <code>IN</code>, dan <code>LIKE 'abc%'</code> memanfaatkan B-tree.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Dukungan penuh untuk perbandingan terurut serta <code>IS NULL</code> / <code>IS NOT NULL</code> di PostgreSQL.</li>
    <li>Alasan <code>LIKE 'abc%'</code> dapat memakai B-tree (anchored prefix) sedangkan <code>LIKE '%abc'</code> tidak.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Anchored prefix: pola string yang diawali karakter literal tetap sehingga rentang alfabetisnya kontinu di dalam daun B-tree.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Periksa operator predikat pada kolom terindeks. 2) Pada <code>LIKE</code> di PostgreSQL non-C locale, gunakan operator class <code>text_pattern_ops</code> bila perlu. 3) Hindari wildcard di depan (<code>'%kata'</code>) untuk pencarian B-tree.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Predikat <code>nama LIKE 'Bud%'</code> ekuivalen dengan rentang kontinu <code>nama &gt;= 'Bud' AND nama &lt; 'Bue'</code> sehingga B-tree langsung melompat ke daun huruf <code>Bud</code>. Sebaliknya, <code>nama LIKE '%udi'</code> dapat berada di huruf awal mana pun (A sampai Z) sehingga B-tree tidak berguna untuk penyempitan rentang. Latihan: Apakah predikat <code>harga BETWEEN 10000 AND 50000</code> dapat memakai B-tree? Jawaban: Ya, karena B-tree menyimpan kunci secara terurut.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pencarian teks penuh dengan GIN/tsvector (dibahas di Bab 3C) maupun Elasticsearch (Buku 11).</p>
  <h4>Keterkaitan</h4>
  <p>Berkaitan dengan konsep sargability pada Bab 15.</p>
  <h4>Kesalahan umum</h4>
  <p>Membuat indeks B-tree pada kolom deskripsi lalu mengeluh kueri <code>LIKE '%laptop%'</code> tetap melakukan <code>Seq Scan</code>.</p>
  <p><strong>Sumber:</strong> PostgreSQL 19 Documentation, Bab 11 (Indexes: 11.1-11.12).</p>
  </details>
  <details>
  <summary><h3>D. Node Split, Fragmentasi Halaman, dan Fillfactor</h3></summary>
  <p><strong>Catatan:</strong> Memahami efek penyisipan acak terhadap kepadatan halaman indeks.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan nilai <code>fillfactor</code> yang sesuai untuk indeks yang sering menerima penyisipan di tengah atau pembaruan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perilaku page split ketika halaman penuh 100% menerima kunci baru (terbelah menjadi dua halaman ~50% penuh).</li>
    <li>Perbedaan sisipan monoton (ujung kanan, default <code>fillfactor = 90</code> PostgreSQL) vs sisipan acak (UUIDv4).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Fillfactor: persentase kepenuhan maksimum suatu halaman indeks saat dibuat/di-reindex agar menyisakan ruang kosong untuk sisipan mendatang.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Untuk tabel append-only dengan ID naik monoton, biarkan <code>fillfactor = 90</code> (atau naikkan ke 100). 2) Untuk kolom acak padat pembaruan, pertimbangkan <code>fillfactor = 70-80</code>. 3) Pantau pembengkakan indeks secara berkala.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada indeks berisi 100.000 halaman dengan fillfactor 90%, jika terjadi sisipan acak masif sehingga rata-rata kepadatan turun ke 60%, ukuran indeks membengkak dari 100.000 menjadi sekitar <code>100.000 × (90 / 60) = 150.000</code> halaman (+50% ruang). Latihan: Berapa sisa ruang bebas per halaman InnoDB 16 KB (16.384 bita) jika fillfactor efektifnya 75%? Jawaban: <code>16.384 × 0,25 = 4.096</code> bita (4 KB).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas manajemen ruang bebas <code>VACUUM</code> secara penuh (dibahas di Bab 9).</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan sifat UUIDv4 vs UUIDv7 dari Buku 02 dengan efisiensi ruang B-tree.</p>
  <h4>Kesalahan umum</h4>
  <p>Memasang <code>fillfactor = 100</code> pada indeks berkolom acak yang padat sisipan sehingga memicu badai page split.</p>
  <p><strong>Sumber:</strong> PostgreSQL 19 Documentation, Bab 11 (Indexes: 11.1-11.12).</p>
  </details>
  <details>
  <summary><h3>E. Index Deduplication dan Kompresi Kunci Modern</h3></summary>
  <p><strong>Catatan:</strong> Mengenal optimalisasi penyimpanan B-tree pada kolom berkardinalitas rendah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan manfaat deduplikasi PostgreSQL 13+ ketika banyak baris berbagi nilai kunci yang sama.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penyimpanan satu salinan kunci disertai daftar pointer <code>ctid</code> (posting list) saat banyak baris duplikat muncul.</li>
    <li>Pengurangan drastis ukuran indeks pada kolom status atau kode negara.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>B-tree deduplication: fitur penggabungan entri indeks berkey identik menjadi satu kunci dengan array pointer baris yang terkompresi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Identifikasi kolom berkardinalitas rendah yang tetap sering difilter bersamaan kolom lain. 2) Pada PostgreSQL 13+, deduplikasi aktif otomatis untuk tipe yang mendukung (bukan kolom <code>INCLUDE</code> atau <code>UNIQUE</code>).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada 1.000.000 baris dengan hanya 4 nilai status, tanpa deduplikasi kunci status disimpan 1.000.000 kali. Dengan deduplikasi PostgreSQL, kunci disimpan dalam posting list padat sehingga memangkas ukuran indeks secara signifikan (sering kali 2× hingga 3× lebih kecil). Latihan: Apakah indeks <code>UNIQUE</code> tanpa <code>NULL</code> banyak mendapat manfaat dari deduplikasi? Jawaban: Tidak, karena setiap nilai kunci memang berbeda.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas algoritma kompresi LZ4/zstd tingkat OS.</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan perbandingan B-tree terhadap indeks Bitmap/GIN pada Bab 3.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghindari B-tree pada kolom ber-kardinalitas sedang tanpa menguji ukuran aktualnya di versi PostgreSQL modern.</p>
  <p><strong>Sumber:</strong> PostgreSQL 19 Documentation, Bab 11 (Indexes: 11.1-11.12).</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Jenis Indeks Alternatif: Hash, GIN, GiST, dan BRIN</h2></summary>
<p><strong>Catatan:</strong> Bab ini memetakan kapan indeks non-B-tree unggul dibandingkan B-tree bawaan.</p>
  <details>
  <summary><h3>A. Hash Index: Pencarian Kesetaraan O(1) dan Keterbatasannya</h3></summary>
  <p><strong>Catatan:</strong> Mengetahui ruang lingkup sempit Hash index untuk operator sama dengan (=).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan apakah suatu predikat layak memakai <code>USING HASH</code> alih-alih B-tree.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Hash index hanya mendukung operator <code>=</code> (tidak mendukung rentang, <code>ORDER BY</code>, <code>LIKE</code>, atau <code>UNIQUE</code>).</li>
    <li>Di PostgreSQL 10+, Hash index sudah aman terhadap crash (WAL-logged).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Hash index: struktur pemetaan nilai kunci melalui fungsi hash ke nomor ember (bucket) untuk pencarian kesetaraan langsung.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Cek apakah kueri hanya memakai <code>=</code> dan tidak butuh pengurutan. 2) Bandingkan ukuran serta latensi terhadap B-tree (terutama untuk string sangat panjang). 3) Jika ragu, pilih B-tree.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Kolom URL sepanjang 200 bita diindeks dengan Hash menghasilkan entri hash 4 bita (32-bit integer) di ember indeks, menghemat ruang dibanding menyimpan teks 200 bita penuh di B-tree. Namun begitu aplikasi butuh <code>ORDER BY url</code>, Hash index tidak bisa dipakai sama sekali. Latihan: Operator mana yang didukung Hash index antara <code>=</code>, <code>&gt;</code>, <code>BETWEEN</code>, dan <code>LIKE 'a%'</code>? Jawaban: Hanya <code>=</code>.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas Hash table pada key-value NoSQL seperti Redis (Buku 08).</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi pembanding B-tree dari Bab 2 untuk kebutuhan kesetaraan murni.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai Hash index untuk kolom stempel waktu yang sering difilter memakai rentang <code>&gt;=</code> dan <code>&lt;</code>.</p>
  <p><strong>Sumber:</strong> PostgreSQL 19 Documentation, Bab 11 (Indexes: 11.1-11.12).</p>
  </details>
  <details>
  <summary><h3>B. GIN (Generalized Inverted Index) untuk JSONB, Array, dan Teks</h3></summary>
  <p><strong>Catatan:</strong> Mengindeks data majemuk yang memiliki banyak nilai elemen dalam satu baris.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih <code>USING GIN</code> untuk operator keanggotaan (<code>@&gt;</code>, <code>&amp;&amp;</code>, <code>@@</code>).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Struktur terbalik (inverted index) yang memetakan tiap token/elemen ke daftar ID baris.</li>
    <li>Trade-off kecepatan baca tinggi dengan biaya pembaruan tulis yang lebih mahal dibanding B-tree.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>GIN: indeks terbalik di PostgreSQL yang memecah nilai komposit (array, JSONB, dokumen teks) menjadi kunci elemen individual.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Identifikasi kolom bertipe <code>JSONB</code>, array, atau <code>tsvector</code>. 2) Pilih operator class tepat (misal <code>jsonb_path_ops</code> untuk pencarian <code>@&gt;</code> yang lebih ringkas). 3) Pertimbangkan opsi <code>fastupdate</code> untuk menahan lonjakan tulis.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Tabel berisi 100.000 artikel dengan rata-rata 5 tag per artikel menghasilkan <code>100.000 × 5 = 500.000</code> pasangan tag-baris di dalam posting list GIN. Kueri pencarian <code>tags @&gt; ARRAY['sql']</code> langsung melompat ke daftar artikel bertag <code>'sql'</code> tanpa memindai 100.000 baris. Latihan: Apakah GIN cocok untuk kolom <code>harga NUMERIC</code> yang difilter memakai <code>&gt;</code>? Jawaban: Tidak, gunakan B-tree.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas indeks terbalik terdistribusi Elasticsearch/Lucene (Buku 11).</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan tipe <code>JSONB</code> pada Buku 02 dengan strategi akses cepat.</p>
  <h4>Kesalahan umum</h4>
  <p>Membuat indeks GIN pada tabel tulis-berat tanpa mengukur perlambatan <code>INSERT/UPDATE</code>.</p>
  <p><strong>Sumber:</strong> PostgreSQL 19 Documentation, Bab 11 (Indexes: 11.1-11.12).</p>
  </details>
  <details>
  <summary><h3>C. GiST (Generalized Search Tree) untuk Spasial dan Rentang</h3></summary>
  <p><strong>Catatan:</strong> Menangani data geometris, jarak terdekat, dan pencegahan tumpang tindih waktu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menggunakan <code>USING GiST</code> untuk tipe rentang (<code>daterange</code>/<code>tstzrange</code>) dan geospasial.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Dukungan operator tumpang tindih (<code>&amp;&amp;</code>), penahanan (<code>@&gt;</code>), dan pencarian tetangga terdekat (KNN <code>&lt;-&gt;</code>).</li>
    <li>Penerapan GiST pada batasan eksklusi (<code>EXCLUDE USING gist</code>) untuk mencegah pemesanan ruangan bentrok.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>GiST: kerangka pohon indeks umum untuk struktur data non-linear seperti kotak pembatas spasial (bounding box) dan interval rentang.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Pastikan data bertipe rentang atau spasial. 2) Buat indeks <code>CREATE INDEX ... USING gist (kolom);</code>. 3) Gunakan operator spasial/rentang yang didukung operator class-nya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pencarian 10 lokasi terdekat memakai <code>ORDER BY lokasi &lt;-&gt; point(106.8, -6.2) LIMIT 10</code> memanfaatkan pengurutan jarak native di dalam GiST tanpa mengurutkan seluruh tabel. Latihan: Tipe indeks apa yang tepat untuk mencegah dua reservasi kamar hotel saling tumpang tindih tanggalnya? Jawaban: GiST dengan batasan eksklusi pada tipe <code>daterange</code>.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas ekstensi GIS lanjutan seperti PostGIS secara menyeluruh.</p>
  <h4>Keterkaitan</h4>
  <p>Menyandingkan fleksibilitas operator khusus terhadap B-tree.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan dua indeks B-tree terpisah pada <code>tgl_mulai</code> dan <code>tgl_selesai</code> lalu berharap seefisien satu indeks GiST untuk kueri tumpang tindih rentang.</p>
  <p><strong>Sumber:</strong> PostgreSQL 19 Documentation, Bab 11 (Indexes: 11.1-11.12).</p>
  </details>
  <details>
  <summary><h3>D. BRIN (Block Range Index) untuk Tabel Raksasa Berurutan</h3></summary>
  <p><strong>Catatan:</strong> Menghemat 99% ruang indeks pada tabel log miliaran baris yang berkorelasi fisik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menilai apakah korelasi fisik tabel cukup tinggi untuk memakai <code>USING BRIN</code>.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>BRIN hanya menyimpan nilai minimum dan maksimum per kelompok blok fisik (default <code>pages_per_range = 128</code> halaman = 1 MB).</li>
    <li>Syarat mutlak: korelasi nilai kolom dengan urutan baris fisik di disk harus tinggi (misal <code>created_at</code> pada tabel append-only).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>BRIN: indeks ringkas bersifat lossy yang merangkum rentang nilai (min/max) tiap blok fisik sehingga membuang blok yang pasti tidak cocok.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Periksa korelasi fisik kolom (<code>pg_stats.correlation</code> mendekati +1 atau -1). 2) Buat <code>CREATE INDEX ... USING brin (created_at);</code>. 3) Verifikasi recheck bitmap heap scan tidak terlalu besar.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Tabel log 100 GB memiliki <code>100 × 1024 × 1024 / 8 = 13.107.200</code> halaman 8 KB. Dengan <code>pages_per_range = 128</code>, BRIN hanya menyimpan <code>13.107.200 / 128 = 102.400</code> ringkasan rentang (ukuran indeks hanya beberapa MB, dibanding B-tree yang bisa puluhan GB). Latihan: Mengapa BRIN tidak efektif pada kolom <code>UUIDv4</code> acak? Jawaban: Karena nilai min/max pada setiap rentang 128 halaman mencakup hampir seluruh ruang UUID sehingga tidak ada blok yang bisa disaring.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas strategi partisi waktu pada DDL (dibahas di Buku 02 Bab 4E).</p>
  <h4>Keterkaitan</h4>
  <p>Alternatif hemat ruang saat B-tree menjadi terlalu besar di tabel deret waktu.</p>
  <h4>Kesalahan umum</h4>
  <p>Memasang BRIN pada kolom acak yang sering diperbarui sehingga korelasi fisiknya hancur dan kueri memindai seluruh tabel.</p>
  <p><strong>Sumber:</strong> PostgreSQL 19 Documentation, Bab 11 (Indexes: 11.1-11.12).</p>
  </details>
  <details>
  <summary><h3>E. Matriks Pemilihan Jenis Indeks Berdasarkan Pola Kueri</h3></summary>
  <p><strong>Catatan:</strong> Menyusun panduan keputusan cepat dalam memilih algoritma indeks.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih jenis indeks paling tepat berdasarkan tipe data, operator, dan rasio baca/tulis.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Prinsip: mulai dari pola kueri yang harus dijawab, bukan sekadar tipe kolom.</li>
    <li>Perbandingan ringkas kemampuan B-tree, Hash, GIN, GiST, dan BRIN.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Matriks indeks: tabel keputusan pemetaan bentuk predikat SQL ke tipe struktur indeks optimal.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Kesetaraan/rentang/urut umum -> B-tree. 2) Kesetaraan murni string panjang -> uji Hash. 3) Array/JSONB/full-text -> GIN. 4) Rentang tumpang tindih/geometri -> GiST. 5) Log append-only masif berurut -> BRIN.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada aplikasi e-commerce, terdapat 4 kebutuhan: cari pesanan by ID (B-tree), filter tag produk array (GIN), cek tumpang tindih promo tanggal (GiST), dan filter rentang waktu log klik 500 GB (BRIN). Total tepat 4 jenis indeks sesuai masing-masing beban. Latihan: Indeks apa yang paling aman sebagai pilihan pertama bila tidak yakin? Jawaban: B-tree.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas indeks vektor HNSW/IVFFlat untuk AI/RAG (dibahas di Buku 12).</p>
  <h4>Keterkaitan</h4>
  <p>Merangkum Bab 2 dan Bab 3 sebelum memasuki desain indeks komposit pada Bab 4-7.</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih tipe indeks eksotis karena terlihat canggih padahal B-tree standar sudah lebih cepat dan lebih sederhana dirawat.</p>
  <p><strong>Sumber:</strong> PostgreSQL 19 Documentation, Bab 11 (Indexes: 11.1-11.12).</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Clustered Index vs Non-Clustered Index</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas organisasi penyimpanan data utama dan biaya lookup sekunder antar mesin basis data.</p>
  <details>
  <summary><h3>A. Anatomi Clustered Index pada MySQL InnoDB dan SQL Server</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan penyimpanan baris fisik langsung di simpul daun PK.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memprediksi jumlah lookup saat membaca data memakai PK dibanding indeks sekunder pada tabel clustered.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Satu tabel hanya dapat memiliki tepat satu clustered index karena menentukan urutan fisik baris.</li>
    <li>Jika tabel InnoDB tidak memiliki PK, mesin memakai UNIQUE NOT NULL pertama atau hidden 6-byte <code>GEN_CLUST_INDEX</code>.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Clustered index: indeks B+tree tempat seluruh kolom baris disimpan langsung di simpul daun, mengurutkan data berdasarkan kunci indeks.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Pastikan setiap tabel InnoDB dan SQL Server memiliki <code>PRIMARY KEY</code> eksplisit. 2) Jaga ukuran kunci PK tetap kecil (misal <code>BIGINT</code> 8 bita). 3) Hindari kunci acak besar bila ingin menghindari fragmentasi fisik.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Membaca 1 baris melalui PK pada InnoDB 10.000.000 baris hanya menuruni 1 pohon B+tree (3-4 halaman) dan langsung memperoleh seluruh kolom baris (0 lompatan tambahan). Latihan: Berapa banyak clustered index yang boleh dimiliki oleh satu tabel? Jawaban: Tepat 1.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas sintaks dasar deklarasi <code>PRIMARY KEY</code> (Buku 02).</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi pengantar Bab 1D dengan detail arsitektur mesin InnoDB dan SQL Server.</p>
  <h4>Kesalahan umum</h4>
  <p>Membuat tabel InnoDB tanpa <code>PRIMARY KEY</code> sehingga bergantung pada hidden row ID 6 bita yang tidak dapat dirujuk kueri.</p>
  <p><strong>Sumber:</strong> MySQL 8.4 Reference Manual, Bab 17.6.2.1 (Clustered and Secondary Indexes) & Bab 10.3.6 (Multiple-Column Indexes). Microsoft Learn, SQL Server Architecture Guide (Clustered and Nonclustered Indexes).</p>
  </details>
  <details>
  <summary><h3>B. Double Lookup pada Non-Clustered Index InnoDB</h3></summary>
  <p><strong>Catatan:</strong> Menghitung biaya tambahan ketika indeks sekunder harus kembali ke clustered index.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan mengapa indeks sekunder yang panjang memperlambat dan memperbesar penyimpanan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Simpul daun indeks sekunder InnoDB menyimpan nilai kunci sekunder plus nilai <code>PRIMARY KEY</code> baris.</li>
    <li>Ketika kolom yang diminta tidak ada di indeks sekunder, mesin melakukan lookup kedua ke pohon clustered index.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Double lookup (bookmark lookup / key lookup): dua kali penelusuran pohon B+tree berturut-turut untuk mengambil satu baris utuh.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Hitung biaya pencarian = tinggi indeks sekunder + tinggi clustered index. 2) Evaluasi covering index bila kueri hanya membaca sedikit kolom.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Tabel memiliki 1 indeks sekunder di <code>email</code> (tinggi 3) dan PK clustered (tinggi 3). Membaca seluruh kolom lewat <code>email</code> membutuhkan <code>3 + 3 = 6</code> langkah penelusuran halaman pohon (vs 3 langkah bila lewat PK atau covering index). Latihan: Jika tabel 5.000.000 baris memiliki 4 indeks sekunder dan PK diganti dari <code>BIGINT</code> (8 bita) ke <code>CHAR(36)</code> UUID, berapa tambahan ruang mentah PK di dalam 4 indeks sekunder tersebut? Jawaban: <code>4 × 5.000.000 × (36 - 8) = 560.000.000</code> bita (560 MB desimal).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas penyetelan InnoDB buffer pool size tingkat server.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi alasan kuat untuk merancang covering index pada Bab 6.</p>
  <h4>Kesalahan umum</h4>
  <p>Menjadikan kolom string panjang sebagai <code>PRIMARY KEY</code> pada tabel InnoDB yang punya banyak indeks sekunder.</p>
  <p><strong>Sumber:</strong> MySQL 8.4 Reference Manual, Bab 17.6.2.1 (Clustered and Secondary Indexes) & Bab 10.3.6 (Multiple-Column Indexes).</p>
  </details>
  <details>
  <summary><h3>C. Arsitektur Heap dan ctid pada PostgreSQL</h3></summary>
  <p><strong>Catatan:</strong> Memahami perbedaan pointer fisik PostgreSQL dibanding clustered InnoDB.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan peran <code>ctid</code> dan implikasi pembaruan baris (MVCC) terhadap indeks di PostgreSQL.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Semua indeks PostgreSQL (termasuk PK) adalah indeks sekunder yang menunjuk langsung ke lokasi fisik <code>(block, offset)</code> di heap.</li>
    <li>Keunggulan: perubahan PK tidak mengubah pointer indeks lain; konsekuensi: <code>UPDATE</code> non-HOT menambah entri baru di semua indeks.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p><code>ctid</code> (tuple identifier): alamat fisik pasangan (nomor halaman 32-bit, nomor slot 16-bit) yang menunjuk lokasi versi baris di tabel heap PostgreSQL.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Perhatikan bahwa indeks PK di PostgreSQL tidak mengurutkan heap. 2) Gunakan perintah <code>CLUSTER</code> hanya jika benar-benar butuh pengurutan satu kali (tidak dipertahankan otomatis saat ada <code>INSERT/UPDATE</code>).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Tabel <code>pengguna</code> PostgreSQL memiliki 1 PK dan 3 indeks sekunder. Jika <code>UPDATE</code> mengubah salah satu kolom terindeks, versi baris baru memiliki <code>ctid</code> baru sehingga keempat indeks harus mencatat entri baru menuju <code>ctid</code> tersebut. Latihan: Apakah <code>UPDATE</code> kolom yang tidak terindeks di PostgreSQL selalu memperbarui indeks jika halaman heap masih cukup? Jawaban: Tidak, bila syarat HOT (Heap-Only Tuple) terpenuhi, indeks tetap menunjuk rantai versi lama di halaman yang sama.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas detail level isolasi transaksi MVCC (Buku 04).</p>
  <h4>Keterkaitan</h4>
  <p>Dasar pemahaman Visibility Map dan Index-Only Scan pada Bab 6B.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira perintah <code>CLUSTER</code> di PostgreSQL akan otomatis menjaga baris baru tetap terurut selamanya seperti InnoDB.</p>
  <p><strong>Sumber:</strong> PostgreSQL 19 Documentation, Bab 11.3 (Multicolumn), 11.8 (Partial), 11.9 (Index-Only Scans).</p>
  </details>
  <details>
  <summary><h3>D. Efek Ukuran PRIMARY KEY terhadap Indeks Sekunder</h3></summary>
  <p><strong>Catatan:</strong> Mengukur amplifikasi ruang disk dan memori akibat kunci utama lebar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membandingkan footprint memori indeks antara PK <code>BIGINT</code> dan <code>VARCHAR(36)</code>.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Setiap baris di setiap indeks sekunder InnoDB menyertakan salinan penuh PK.</li>
    <li>Dampak tidak langsung terhadap kapasitas buffer pool RAM: makin besar indeks, makin sedikit halaman data muat di RAM.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Index bloat faktor kunci: pembesaran proporsional seluruh indeks sekunder seiring lebar kolom PK pada mesin clustered.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Estimasi jumlah indeks sekunder <code>m</code> dan jumlah baris <code>N</code>. 2) Hitung selisih <code>m × N × (lebar_A - lebar_B)</code>.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada 10.000.000 baris dengan 5 indeks sekunder, memakai <code>INT</code> (4 bita) membutuhkan <code>5 × 10M × 4 = 200 MB</code> payload PK, <code>BIGINT</code> (8 bita) = <code>400 MB</code>, sedangkan <code>VARCHAR(36)</code> = <code>1.800 MB</code> (4,5× lebih besar dari <code>BIGINT</code>). Latihan: Berapa penghematan ruang mentah bila 3 indeks sekunder pada 2.000.000 baris memakai <code>BIGINT</code> (8 bita) dibanding <code>CHAR(32)</code>? Jawaban: <code>3 × 2.000.000 × (32 - 8) = 144.000.000</code> bita (144 MB desimal).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pemilihan kunci alami vs surrogate dari sisi domain bisnis (Buku 02 Bab 7B).</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan keputusan desain PK Buku 02 dengan efisiensi ruang indeks Buku 03.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan dampak ukuran PK terhadap RAM buffer pool saat mendesain tabel multi-indeks besar.</p>
  <p><strong>Sumber:</strong> MySQL 8.4 Reference Manual, Bab 17.6.2.1 (Clustered and Secondary Indexes) & Bab 10.3.6 (Multiple-Column Indexes).</p>
  </details>
  <details>
  <summary><h3>E. Kapan Memilih Kunci Clustered Berbasis Waktu vs Acak</h3></summary>
  <p><strong>Catatan:</strong> Mengevaluasi locality of reference pada rentang waktu dibanding sisipan acak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan keunggulan kunci monoton (<code>BIGINT IDENTITY</code> / UUIDv7) pada pembacaan rentang terbaru.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Data terbaru cenderung berada pada halaman daun yang sama sehingga meningkatkan cache hit buffer pool.</li>
    <li>Sisipan acak (UUIDv4) memaksa pemuatan halaman dari seluruh rentang pohon secara merata ke memori.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Locality of reference: kecenderungan akses berurutan atau terbaru untuk mengenai halaman memori yang berdekatan atau sama.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Jika beban utama adalah kueri rentang waktu terbaru, urutkan atau partisi berdasarkan waktu/ID monoton. 2) Gunakan UUIDv7 bila wajib pengenal global terdistribusi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Kueri 1.000 transaksi terakhir pada tabel ber-clustered PK monoton membaca hanya sekitar 10-20 halaman terakhir yang kemungkinan 100% berada di RAM. Pada PK UUIDv4 acak, 1.000 transaksi terakhir tersebar di hingga 1.000 halaman berbeda. Latihan: Mengapa UUIDv7 jauh lebih ramah buffer pool daripada UUIDv4 pada tabel 50 juta baris? Jawaban: Karena 48-bit awalnya berisi timestamp milidetik yang naik monoton sehingga halaman aktif terkumpul di ujung kanan pohon.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas spesifikasi bit RFC 9562 secara mendalam (Buku 02 Bab 7D).</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan analisis korelasi fisik pada Bab 10C dan BRIN pada Bab 3D.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan UUIDv4 sebagai clustered index di MySQL InnoDB pada tabel transaksi raksasa.</p>
  <p><strong>Sumber:</strong> Markus Winand (2012), SQL Performance Explained, Bab 2 (The Where Clause) & Bab 4 (Performance and Scalability). MySQL 8.4 Reference Manual, Bab 17.6.2.1 (Clustered and Secondary Indexes) & Bab 10.3.6 (Multiple-Column Indexes).</p>
  </details>
  <details>
  <summary><h3>F. Organisasi Fisik CLUSTER / Rebuild dan Dampak Kunci</h3></summary>
  <p><strong>Catatan:</strong> Mengetahui kapan penyusunan ulang fisik tabel heap memberikan keuntungan nyata.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menilai kapan menjalankan <code>CLUSTER</code> di PostgreSQL (atau mengurutkan ulang data arsip baca-saja).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Menjalankan <code>CLUSTER</code> menyusun ulang heap sesuai urutan indeks sehingga meningkatkan korelasi fisik.</li>
    <li>Di PostgreSQL, <code>CLUSTER</code> menahan kunci eksklusif <code>ACCESS EXCLUSIVE</code> penuh selama proses.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Clustered rewrite: penyalinan ulang fisik seluruh baris tabel heap mengikuti urutan daun indeks tertentu.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Cek nilai korelasi fisik kolom target. 2) Hanya jalankan <code>CLUSTER</code> pada tabel baca-saja atau jendela pemeliharaan offline. 3) Jalankan <code>ANALYZE</code> sesudahnya agar statistik korelasi terbarui.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Tabel arsip tahunan 2 GB berisi data pesanan yang awalnya tersebar acak (korelasi <code>0,08</code>). Setelah di-<code>CLUSTER</code> berdasarkan indeks <code>tanggal_pesanan</code>, korelasi melonjak ke <code>1,00</code> sehingga pembacaan rentang 1 bulan berubah dari ribuan lompatan acak menjadi pemindaian halaman berurutan. Latihan: Apa konsekuensi langsung menjalankan <code>CLUSTER</code> pada tabel transaksi aktif di jam sibuk? Jawaban: Seluruh operasi baca dan tulis ke tabel tersebut diblokir selama proses penyalinan berlangsung.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas alat eksternal seperti <code>pg_repack</code> secara operasional penuh.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan indeks fisik Bab 4 dengan pemeliharaan Bab 9.</p>
  <h4>Kesalahan umum</h4>
  <p>Menjadwalkan <code>CLUSTER</code> harian di jam operasional pada tabel produksi besar.</p>
  <p><strong>Sumber:</strong> PostgreSQL 19 Documentation, Bab 11.3 (Multicolumn), 11.8 (Partial), 11.9 (Index-Only Scans).</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Composite Index (Indeks Multi-Kolom) dan Aturan Prefix Kiri</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas urutan kolom optimal pada indeks gabungan berdasarkan pola kesetaraan dan rentang.</p>
  <details>
  <summary><h3>A. Aturan Leftmost Prefix pada Indeks (a, b, c)</h3></summary>
  <p><strong>Catatan:</strong> Memahami kombinasi kolom mana saja yang dapat mempersempit rentang pencarian.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan apakah suatu predikat memanfaatkan indeks komposit <code>(a, b, c)</code>.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pengurutan leksikografis: B-tree mengurutkan berdasarkan <code>a</code> dulu, lalu <code>b</code> untuk nilai <code>a</code> sama, lalu <code>c</code>.</li>
    <li>Predikat pada <code>(a)</code>, <code>(a, b)</code>, dan <code>(a, b, c)</code> memakai prefix penuh; predikat hanya pada <code>(b)</code> atau <code>(c)</code> umumnya tidak bisa melakukan index seek standar.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Leftmost prefix rule: prinsip bahwa pencarian indeks B-tree komposit harus dimulai dari kolom paling kiri tanpa melompati kolom sebelumnya untuk penyempitan rentang langsung.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Cocokkan kolom predikat kueri dengan urutan indeks dari kiri ke kanan. 2) Hentikan ekspansi rentang efektif pada kolom pertama yang tidak disebut atau memakai operator rentang.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Indeks <code>(tenant_id, status, created_at)</code> mendukung penuh: <code>WHERE tenant_id = 1</code>, <code>WHERE tenant_id = 1 AND status = 'paid'</code>, serta ketiga kolom sekaligus. Kueri yang hanya memfilter <code>WHERE status = 'paid'</code> tidak dapat langsung melompat ke nilai <code>'paid'</code> di dalam B-tree tersebut. Latihan: Pada indeks <code>(a, b, c)</code>, apakah kueri <code>WHERE a = 5 AND c = 10</code> dapat memakai kedua kolom untuk seek langsung? Jawaban: Hanya kolom <code>a</code> untuk menyempitkan rentang; <code>c</code> dievaluasi sebagai filter tambahan dalam rentang <code>a = 5</code>.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas fitur Index Skip Scan vendor khusus secara mendalam.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi aturan inti sebelum mengurutkan kolom Equality-Range-Sort di Bab 5B.</p>
  <h4>Kesalahan umum</h4>
  <p>Membuat indeks <code>(a, b, c)</code> ditambah indeks terpisah <code>(a)</code> dan <code>(a, b)</code> yang sepenuhnya mubazir.</p>
  <p><strong>Sumber:</strong> Markus Winand (2012), SQL Performance Explained, Bab 2 (The Where Clause) & Bab 4 (Performance and Scalability). MySQL 8.4 Reference Manual, Bab 17.6.2.1 (Clustered and Secondary Indexes) & Bab 10.3.6 (Multiple-Column Indexes).</p>
  </details>
  <details>
  <summary><h3>B. Aturan Emas Urutan Kolom: Equality, Sort, Range (ESR)</h3></summary>
  <p><strong>Catatan:</strong> Menyusun urutan kolom optimal untuk menggabungkan filter dan ORDER BY.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan urutan <code>Equality -&gt; Range -&gt; Sort</code> atau <code>Equality -&gt; Sort -&gt; Range</code> sesuai prioritas kueri.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kolom dengan operator kesetaraan (<code>=</code>) selalu ditempatkan paling kiri.</li>
    <li>Menempatkan kolom <code>ORDER BY</code> sebelum kolom rentang (<code>&gt;</code>, <code>&lt;</code>, <code>BETWEEN</code>) bila ingin menghindari tahap Sort terpisah.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pola ERS/ESR: metode perancangan urutan kolom indeks multi-kolom berdasarkan jenis operator (Equality, Range, Sort) guna meminimalkan halaman dibaca dan menghindari pengurutan tambahan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Pisahkan kolom filter menjadi kelompok Equality (<code>=</code>) dan Range (<code>&gt;, &lt;, BETWEEN</code>), plus kolom <code>ORDER BY</code>. 2) Taruh semua Equality di depan. 3) Pilih Sort di tengah jika ada <code>LIMIT</code> kecil dan butuh menghindari Sort besar; pilih Range di tengah jika rentang sangat selektif.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Kueri <code>WHERE status = 'aktif' AND dibuat_pada &gt;= '2026-01-01' ORDER BY dibuat_pada DESC LIMIT 20</code> memakai <code>status</code> (=) lalu <code>dibuat_pada</code> (range sekaligus sort). Indeks optimalnya adalah <code>(status, dibuat_pada DESC)</code>. Jika dibalik menjadi <code>(dibuat_pada, status)</code>, mesin harus menyaring baris non-aktif selama membaca rentang waktu. Latihan: Untuk kueri <code>WHERE tenant = 3 AND kategori = 'buku' AND harga &lt; 100000</code>, kolom mana yang wajib di depan? Jawaban: <code>tenant</code> dan <code>kategori</code> (keduanya kesetaraan), baru <code>harga</code> (rentang).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas optimasi kompleks <code>GROUP BY</code> analitik (Buku 01).</p>
  <h4>Keterkaitan</h4>
  <p>Diperluas ke kolom penutup (payload) pada Bab 6 (Covering Index).</p>
  <h4>Kesalahan umum</h4>
  <p>Menaruh kolom rentang tanggal di paling kiri pada indeks komposit lalu heran kolom kesetaraan di sebelah kanannya tidak menyempitkan pencarian.</p>
  <p><strong>Sumber:</strong> Markus Winand (2012), SQL Performance Explained, Bab 2 (The Where Clause) & Bab 4 (Performance and Scalability).</p>
  </details>
  <details>
  <summary><h3>C. Selektivitas Kolom Equality vs Kardinalitas</h3></summary>
  <p><strong>Catatan:</strong> Menilai kapan urutan antar dua kolom kesetaraan berpengaruh nyata.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih urutan optimal antara kolom berkardinalitas tinggi dan rendah pada dua predikat <code>=</code>.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Ketika kedua kolom selalu muncul bersama dengan <code>=</code>, selektivitas gabungannya identik.</li>
    <li>Urutan ditentukan oleh kueri lain yang mungkin hanya memfilter salah satu kolom (aturan prefix kiri) dan kompresi/deduplikasi.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Selektivitas gabungan: fraksi baris yang lolos ketika dua predikat digabungkan; untuk <code>a = x AND b = y</code>, jumlah daun akhir yang ditelusuri sama dengan <code>b = y AND a = x</code>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Jika kueri A memfilter <code>(a, b)</code> dan kueri B hanya memfilter <code>(b)</code>, letakkan <code>b</code> di kiri: indeks <code>(b, a)</code> melayani keduanya. 2) Jangan hanya berpatokan pada mitos kolom kardinalitas tertinggi harus selalu paling kiri.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Tabel memiliki <code>status</code> (3 nilai) dan <code>user_id</code> (100.000 nilai). Kueri 1 memfilter keduanya (<code>status='open' AND user_id=77</code>); Kueri 2 hanya memfilter <code>status='open'</code>. Dengan indeks <code>(status, user_id)</code>, kedua kueri terlayani oleh 1 indeks (vs 2 indeks jika <code>user_id</code> di depan). Latihan: Jika Kueri 2 hanya memfilter <code>user_id=77</code>, urutan mana yang lebih tepat? Jawaban: <code>(user_id, status)</code>.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas korelasi antar-kolom dalam statistik multi-variat (dibahas di Bab 10D).</p>
  <h4>Keterkaitan</h4>
  <p>Meluruskan salah tafsir umum dari teori indeks komposit Bab 5A.</p>
  <h4>Kesalahan umum</h4>
  <p>Membabi buta menaruh kolom paling unik di depan tanpa memeriksa pola filter kueri lainnya.</p>
  <p><strong>Sumber:</strong> Markus Winand (2012), SQL Performance Explained, Bab 2 (The Where Clause) & Bab 4 (Performance and Scalability).</p>
  </details>
  <details>
  <summary><h3>D. Indeks Komposit untuk Menghindari Sort dan Arah ASC/DESC</h3></summary>
  <p><strong>Catatan:</strong> Memanfaatkan urutan fisik daun B-tree untuk melompati langkah pengurutan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu merancang indeks multi-arah seperti <code>(user_id ASC, created_at DESC)</code> untuk ORDER BY campuran.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>B-tree dapat dibaca maju (ASC) atau mundur (DESC) seluruhnya, tetapi tidak dapat membalik sebagian kolom saja tanpa indeks yang cocok.</li>
    <li>Penempatan <code>NULLS FIRST</code> vs <code>NULLS LAST</code> di PostgreSQL harus selaras dengan definisi indeks.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Ordered index scan: pemindaian daun B-tree yang menghasilkan baris sudah terurut sesuai klausa <code>ORDER BY</code> sehingga menghilangkan simpul <code>Sort</code> di rencana eksekusi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Samakan arah (ASC/DESC dan NULLS FIRST/LAST) pada indeks dengan klausa <code>ORDER BY</code> kueri. 2) Periksa <code>EXPLAIN</code> untuk memastikan simpul <code>Sort</code> hilang.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Kueri meminta <code>ORDER BY prioritas ASC, dibuat_pada DESC LIMIT 10</code>. Indeks <code>(prioritas ASC, dibuat_pada ASC)</code> tidak dapat langsung dipakai maju maupun mundur (karena arahnya berlawanan), sehingga memaksa langkah <code>Sort</code>. Indeks <code>(prioritas ASC, dibuat_pada DESC)</code> langsung mengembalikan 10 baris pertama tanpa <code>Sort</code>. Latihan: Dapatkah indeks <code>(a ASC, b ASC)</code> dipakai mundur untuk <code>ORDER BY a DESC, b DESC</code>? Jawaban: Ya, karena arah kedua kolom sama-sama dibalik.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas sintaks <code>ORDER BY</code> umum dan paginasi kueri (Buku 01).</p>
  <h4>Keterkaitan</h4>
  <p>Berkaitan dengan penghapusan operasi <code>Sort</code> spill-to-disk pada Bab 16.</p>
  <h4>Kesalahan umum</h4>
  <p>Membuat indeks <code>(a ASC, b ASC)</code> tetapi kueri selalu meminta <code>ORDER BY a ASC, b DESC</code>.</p>
  <p><strong>Sumber:</strong> PostgreSQL 19 Documentation, Bab 11.3 (Multicolumn), 11.8 (Partial), 11.9 (Index-Only Scans).</p>
  </details>
  <details>
  <summary><h3>E. Menghindari Redundansi Indeks Prefix</h3></summary>
  <p><strong>Catatan:</strong> Mendeteksi dan memangkas indeks tunggal yang sudah tertutup indeks komposit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengaudit daftar indeks tabel untuk membuang indeks mubazir.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Indeks tunggal <code>(a)</code> umumnya redundan jika sudah ada indeks komposit <code>(a, b)</code> pada tabel yang sama.</li>
    <li>Pengecualian: indeks <code>(a)</code> bertipe <code>UNIQUE</code> tetap wajib ada meskipun <code>(a, b)</code> ada.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Redundant prefix index: indeks yang kolom-kolomnya persis sama dengan awalan indeks lain yang lebih lebar tanpa membawa aturan keunikan tambahan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Urutkan semua indeks tabel berdasarkan daftar kolomnya. 2) Tandai indeks non-unik yang menjadi prefix ketat indeks lain. 3) Hapus indeks redundan setelah memverifikasi tidak ada ketergantungan khusus.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Tabel memiliki <code>idx_a (a)</code>, <code>idx_ab (a, b)</code>, dan <code>idx_abc (a, b, c)</code> (semua non-unik). Menghapus <code>idx_a</code> dan <code>idx_ab</code> memangkas jumlah indeks dari 3 menjadi 1 (penghematan 66,7% biaya pemeliharaan tulis pada kelompok indeks tersebut). Latihan: Bolehkah menghapus <code>UNIQUE (email)</code> jika sudah ada indeks <code>(email, status)</code>? Jawaban: Tidak, karena <code>(email, status)</code> tidak menjamin keunikan <code>email</code> sendirian.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas analisis statistik <code>pg_stat_user_indexes</code> secara penuh (dibahas di Bab 9B).</p>
  <h4>Keterkaitan</h4>
  <p>Mengurangi write amplification yang telah dihitung di Bab 1C.</p>
  <h4>Kesalahan umum</h4>
  <p>Mempertahankan indeks tunggal lama setelah memperluasnya menjadi indeks komposit.</p>
  <p><strong>Sumber:</strong> Markus Winand (2012), SQL Performance Explained, Bab 2 (The Where Clause) & Bab 4 (Performance and Scalability).</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Covering Index, Klausa INCLUDE, dan Index-Only Scan</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas teknik menjawab kueri langsung dari indeks tanpa menyentuh tabel heap atau clustered.</p>
  <details>
  <summary><h3>A. Konsep Covering Index dan Klausa INCLUDE</h3></summary>
  <p><strong>Catatan:</strong> Menambahkan kolom non-kunci ke simpul daun untuk meniadakan lookup ke tabel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan kolom kunci (di internal node) dari kolom payload (di klausa <code>INCLUDE</code>).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kolom di dalam <code>INCLUDE (...)</code> hanya disimpan di tingkat daun sehingga tidak memperbesar simpul internal B-tree.</li>
    <li>Kombinasi <code>UNIQUE (a) INCLUDE (b)</code> menjaga keunikan hanya pada <code>a</code> sambil tetap menutupi kueri yang memilih <code>b</code>.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Covering index: indeks yang memuat seluruh kolom yang dibutuhkan suatu kueri (baik di klausa <code>WHERE</code>, <code>ORDER BY</code>, maupun <code>SELECT</code>).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Tempatkan kolom filter/urut di daftar kunci utama indeks. 2) Tempatkan kolom yang hanya ditampilkan di <code>INCLUDE (...)</code>. 3) Hindari memasukkan kolom teks sangat panjang ke <code>INCLUDE</code>.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Kueri <code>SELECT total FROM pesanan WHERE id_pelanggan = 42</code> menggunakan indeks <code>(id_pelanggan) INCLUDE (total)</code>. Ukuran simpul internal tetap ramping (hanya memuat <code>id_pelanggan</code> 8 bita), sementara nilai <code>total</code> langsung diambil di daun. Latihan: Dapatkah kolom di dalam <code>INCLUDE</code> digunakan untuk mencari rentang pada B-tree? Jawaban: Tidak, karena kolom <code>INCLUDE</code> tidak diurutkan di dalam simpul internal.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas dukungan kolom <code>INCLUDE</code> yang tidak ada pada MySQL 8.4 (hanya tersedia di PostgreSQL 11+ dan SQL Server).</p>
  <h4>Keterkaitan</h4>
  <p>Menghilangkan double lookup pada InnoDB (Bab 4B) dan heap fetch pada PostgreSQL.</p>
  <h4>Kesalahan umum</h4>
  <p>Memasukkan 10 kolom lebar ke dalam <code>INCLUDE</code> sehingga ukuran indeks membengkak menyamai ukuran tabel asli.</p>
  <p><strong>Sumber:</strong> PostgreSQL 19 Documentation, Bab 11.3 (Multicolumn), 11.8 (Partial), 11.9 (Index-Only Scans).</p>
  </details>
  <details>
  <summary><h3>B. Syarat Index-Only Scan dan Peran Visibility Map (PostgreSQL)</h3></summary>
  <p><strong>Catatan:</strong> Memahami mengapa PostgreSQL terkadang tetap membaca heap saat Index-Only Scan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membaca metrik <code>Heap Fetches</code> pada <code>EXPLAIN ANALYZE</code> untuk menilai kesehatan Index-Only Scan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Visibility Map (VM) melacak halaman heap mana yang seluruh barisnya sudah terlihat oleh semua transaksi aktif (all-visible).</li>
    <li>Jika halaman heap ditandai all-visible oleh <code>VACUUM</code>, mesin tidak perlu menyentuh heap sama sekali.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Visibility Map: struktur bitmap ringkas per tabel di PostgreSQL yang menandai apakah seluruh tuple di suatu halaman aman dibaca langsung dari indeks.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Pastikan indeks menutupi semua kolom kueri. 2) Jalankan <code>EXPLAIN ANALYZE</code> dan periksa baris <code>Heap Fetches</code>. 3) Bila <code>Heap Fetches</code> tinggi pada tabel besar, periksa jadwal <code>autovacuum</code>.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Kueri membaca 10.000 baris dengan <code>Index Only Scan</code>. Jika <code>Heap Fetches: 0</code>, berarti 0 halaman heap diakses (100% dari indeks + VM). Jika <code>Heap Fetches: 9.800</code>, berarti hampir seluruh baris masih harus diverifikasi ke heap akibat halaman belum di-vacuum. Latihan: Operasi latar belakang apa di PostgreSQL yang memperbarui status all-visible pada Visibility Map? Jawaban: <code>VACUUM</code> (atau <code>autovacuum</code>).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas parameter rinci tuning <code>autovacuum</code> tingkat cluster.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan arsitektur heap Bab 4C dengan pembacaan <code>EXPLAIN</code> Bab 11.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengharapkan <code>Heap Fetches: 0</code> tepat setelah <code>UPDATE</code> massal sebelum <code>VACUUM</code> berjalan.</p>
  <p><strong>Sumber:</strong> PostgreSQL 19 Documentation, Bab 11.3 (Multicolumn), 11.8 (Partial), 11.9 (Index-Only Scans).</p>
  </details>
  <details>
  <summary><h3>C. Trade-off Ukuran Indeks dan HOT Update pada Covering Index</h3></summary>
  <p><strong>Catatan:</strong> Menghitung biaya tersembunyi ketika menambahkan kolom yang sering berubah ke indeks.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghindari penghancuran optimasi HOT update di PostgreSQL akibat <code>INCLUDE</code> yang keliru.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>HOT (Heap-Only Tuple) update di PostgreSQL hanya bekerja jika tidak ada satu pun kolom terindeks (termasuk <code>INCLUDE</code>) yang diubah.</li>
    <li>Menaruh kolom status atau <code>updated_at</code> ke dalam indeks mematikan HOT pada setiap pembaruan baris.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>HOT update: optimalisasi PostgreSQL yang memperbarui versi baris di halaman heap yang sama tanpa menambahkan entri baru ke seluruh indeks tabel.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Sebelum menambahkan kolom ke <code>INCLUDE</code>, cek frekuensi <code>UPDATE</code> kolom tersebut. 2) Hindari memasukkan kolom volatil (misal <code>last_seen_at</code>) ke indeks. 3) Gunakan covering index terutama pada tabel baca-berat atau kolom stabil.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Tabel memiliki 5 indeks dan menerima 1.000 <code>UPDATE/detik</code> pada kolom <code>last_seen_at</code>. Jika kolom itu tidak diindeks, HOT berlaku (0 pembaruan indeks). Begitu dimasukkan ke <code>INCLUDE</code> pada 1 indeks, HOT mati dan seluruh 5 indeks harus ditulis ulang (5.000 operasi indeks/detik). Latihan: Mengapa menaruh kolom <code>counter</code> di dalam <code>INCLUDE</code> merugikan performa tulis? Jawaban: Karena setiap kenaikan <code>counter</code> menggagalkan HOT dan memicu pembaruan di semua indeks tabel.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas arsitektur MVCC di dalam halaman heap secara rinci (Buku 04).</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi analisis write amplification Bab 1C.</p>
  <h4>Kesalahan umum</h4>
  <p>Memasukkan kolom yang sering di-update ke dalam covering index demi mempercepat satu kueri kecil.</p>
  <p><strong>Sumber:</strong> PostgreSQL 19 Documentation, Bab 11.3 (Multicolumn), 11.8 (Partial), 11.9 (Index-Only Scans).</p>
  </details>
  <details>
  <summary><h3>D. Perhitungan Penghematan I/O pada Index-Only Scan</h3></summary>
  <p><strong>Catatan:</strong> Mengukur penghematan halaman buffer antara Index Scan biasa dan Index-Only Scan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengestimasi selisih buffer baca saat menghilangkan lompatan ke heap.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pada <code>Index Scan</code>, setiap baris terpilih berpotensi memicu 1 baca halaman heap terpisah jika tersebar acak.</li>
    <li>Pada <code>Index-Only Scan</code>, ratusan kunci dan nilai payload dibaca dari halaman daun indeks yang sama.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>I/O amplification lookup: rasio jumlah halaman heap acak tambahan yang harus diakses dibanding halaman daun indeks yang dibaca.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Hitung halaman daun indeks yang dibaca. 2) Pada <code>Index Scan</code>, tambahkan estimasi halaman heap unik yang terakses. 3) Bandingkan dengan <code>EXPLAIN (ANALYZE, BUFFERS)</code> aktual.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Kueri menjumlahkan 2.000 baris tersebar acak. <code>Index Scan</code> membaca 12 halaman indeks + 1.400 halaman heap acak = <code>1.412</code> buffer hit/read. Dengan <code>Index Only Scan</code> (<code>Heap Fetches = 0</code>), hanya 15 halaman indeks dibaca (hemat <code>(1.412 - 15) / 1.412 = 98,9%</code> akses buffer). Latihan: Berapa faktor percepatan akses buffer pada contoh tersebut? Jawaban: <code>1.412 / 15 ≈ 94,1×</code> lebih sedikit akses buffer.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas teknik agregasi SQL <code>SUM/COUNT</code> secara umum (Buku 01).</p>
  <h4>Keterkaitan</h4>
  <p>Memperlihatkan bukti kuantitatif untuk <code>EXPLAIN BUFFERS</code> pada Bab 11.</p>
  <h4>Kesalahan umum</h4>
  <p>Menilai <code>Index Only Scan</code> tanpa mengecek apakah tabel cukup kecil untuk di-cache sepenuhnya di RAM.</p>
  <p><strong>Sumber:</strong> Markus Winand (2012), SQL Performance Explained, Bab 2 (The Where Clause) & Bab 4 (Performance and Scalability). PostgreSQL 19 Documentation, Bab 11.3 (Multicolumn), 11.8 (Partial), 11.9 (Index-Only Scans).</p>
  </details>
  <details>
  <summary><h3>E. Covering Index untuk Kueri Agregasi dan Paginasi</h3></summary>
  <p><strong>Catatan:</strong> Penerapan praktis covering index pada dasbor dan daftar ringkas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan covering index pada kueri penghitungan dan pembacaan ID halaman.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Mempercepat <code>COUNT(*)</code> berfilter status/tenant tanpa menyentuh tabel besar.</li>
    <li>Menerapkan teknik deferred join (ambil ID dari covering index dulu, baru ambil baris utuh untuk 20 hasil akhir).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Deferred join (late row lookup): pola mengambil hanya <code>PRIMARY KEY</code> halaman target via covering index sebelum melakukan lookup kolom lebar untuk jumlah baris akhir yang kecil.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Bangun indeks penutup untuk predikat filter dan pengurutan. 2) Ambil hanya kunci utama untuk baris halaman target (misal 20 baris). 3) Ambil kolom lebar hanya bagi 20 baris tersebut.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Paginasi dalam (halaman ke-500, ukuran 20) dengan <code>Index Scan</code> biasa melompat ke heap untuk 10.000 baris. Dengan deferred join via covering index, 10.000 entri dilewati di dalam indeks ramping, lalu hanya 20 lookup heap dilakukan (mengurangi akses heap sebanyak <code>(10.000 - 20) / 10.000 = 99,8%</code>). Latihan: Kapan deferred join tidak banyak membantu? Jawaban: Saat seluruh baris yang diminta memang kecil (misal halaman 1 dengan 20 baris).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas sintaks dasar keyset pagination yang sudah dijelaskan di Buku 01.</p>
  <h4>Keterkaitan</h4>
  <p>Mengaitkan materi optimasi paginasi dengan covering index.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan <code>OFFSET</code> besar dengan <code>SELECT *</code> pada tabel lebar tanpa covering index atau keyset pagination.</p>
  <p><strong>Sumber:</strong> Markus Winand (2012), SQL Performance Explained, Bab 2 (The Where Clause) & Bab 4 (Performance and Scalability).</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Partial Index (Indeks Parsial) dan Expression Index</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas indeks bersyarat untuk subset baris aktif dan indeks pada hasil fungsi deterministik.</p>
  <details>
  <summary><h3>A. Partial Index dengan Klausa WHERE untuk Data Condong (Skewed)</h3></summary>
  <p><strong>Catatan:</strong> Memangkas ukuran indeks dengan hanya mengindeks baris minoritas yang sering dicari.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu merancang <code>CREATE INDEX ... WHERE predikat</code> untuk antrean kerja, status aktif, atau data non-null.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Sangat efektif saat 95-99% baris berstatus <code>'selesai'</code> tetapi kueri hanya mencari 1-5% baris berstatus <code>'menunggu'</code>.</li>
    <li>Keuntungan ganda: ukuran indeks sangat kecil (selalu muat di RAM) dan 0 biaya tulis indeks untuk baris yang tidak lolos kondisi <code>WHERE</code>.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Partial index: indeks yang hanya mencakup subset baris tabel yang memenuhi ekspresi boolean pada klausa <code>WHERE</code> saat definisi indeks.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Ukur proporsi baris yang dicari kueri. 2) Jika kurang dari ~10-20% tabel, buat <code>CREATE INDEX idx_antre ON tugas (dibuat_pada) WHERE status = 'menunggu';</code>. 3) Pastikan predikat <code>WHERE</code> kueri menyertakan atau mengimplikasikan kondisi indeks tersebut.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Tabel <code>pesanan</code> memiliki 10.000.000 baris; 9.900.000 sudah <code>'selesai'</code> dan hanya 100.000 berstatus <code>'diproses'</code> (1%). Indeks parsial <code>WHERE status = 'diproses'</code> hanya menyimpan 100.000 entri (99% lebih kecil dari indeks penuh) dan tidak perlu diperbarui saat baris baru langsung ditutup. Latihan: Mengapa kueri <code>SELECT * FROM pesanan WHERE id_pelanggan = 5;</code> tidak akan memakai indeks parsial <code>WHERE status = 'diproses'</code>? Jawaban: Karena kueri tersebut tidak menyertakan syarat <code>status = 'diproses'</code> sehingga planner tidak dapat menjamin semua baris yang dicari ada di dalam indeks.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas indeks parsial di MySQL 8.4 (belum didukung secara native; gunakan alternatif kolom fungsional).</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi strategi penghematan ruang dan HOT update dari Bab 6C.</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis predikat <code>WHERE</code> kueri yang berbeda bentuk logikanya dengan definisi partial index sehingga planner gagal mencocokkannya.</p>
  <p><strong>Sumber:</strong> PostgreSQL 19 Documentation, Bab 11.7 (Indexes on Expressions), 11.8 (Partial Indexes), dan CREATE INDEX CONCURRENTLY.</p>
  </details>
  <details>
  <summary><h3>B. Partial Unique Index untuk Soft Delete dan Aturan Bersyarat</h3></summary>
  <p><strong>Catatan:</strong> Menegakkan keunikan hanya pada baris aktif tanpa memblokir riwayat lama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memakai <code>CREATE UNIQUE INDEX ... WHERE deleted_at IS NULL</code> untuk menyelesaikan konflik soft delete.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Mengizinkan pendaftaran ulang email bagi pengguna yang akun lamanya telah ditandai terhapus.</li>
    <li>Menegakkan maksimal satu alamat utama per pelanggan via <code>UNIQUE (id_pelanggan) WHERE is_utama = true</code>.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Partial unique index: batasan keunikan tingkat indeks yang hanya memeriksa benturan di antara baris-baris yang memenuhi predikat <code>WHERE</code>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Ganti <code>UNIQUE (email)</code> biasa dengan <code>CREATE UNIQUE INDEX uq_email_aktif ON pengguna (email) WHERE deleted_at IS NULL;</code>. 2) Uji penyisipan dua baris aktif (harus ditolak) dan satu aktif + satu terhapus (harus diterima).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pelanggan memiliki 1 alamat <code>is_utama = true</code> dan 3 alamat <code>is_utama = false</code> (total 4 baris). Indeks unik parsial hanya mencakup 1 baris <code>true</code>. Menambah alamat <code>false</code> ke-4 diizinkan, sedangkan menambah alamat <code>true</code> ke-2 ditolak. Latihan: Dapatkah sebuah tabel memiliki 5 baris dengan email sama jika 4 baris memiliki <code>deleted_at IS NOT NULL</code> dan 1 baris <code>IS NULL</code>? Jawaban: Ya, karena hanya 1 baris aktif yang masuk indeks unik.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas perancangan tabel audit atau penghapusan fisik (Buku 02 Bab 13C).</p>
  <h4>Keterkaitan</h4>
  <p>Menyelesaikan batasan soft delete yang sebelumnya disinggung di Buku 02.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan <code>UNIQUE (email, deleted_at)</code> yang justru membolehkan duplikasi akun aktif jika perilaku default <code>NULLS DISTINCT</code> aktif.</p>
  <p><strong>Sumber:</strong> PostgreSQL 19 Documentation, Bab 11.7 (Indexes on Expressions), 11.8 (Partial Indexes), dan CREATE INDEX CONCURRENTLY.</p>
  </details>
  <details>
  <summary><h3>C. Expression Index (Functional Index) dan Imutabilitas Fungsi</h3></summary>
  <p><strong>Catatan:</strong> Mengindeks hasil ekspresi seperti <code>LOWER(email)</code> tanpa mengubah data asli.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membuat indeks fungsional yang valid dan memastikan kueri mencocokkan ekspresinya persis.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Mengapa kueri <code>WHERE LOWER(email) = 'a@b.id'</code> tidak memakai indeks biasa pada kolom <code>email</code>.</li>
    <li>Syarat mutlak bahwa fungsi di dalam indeks harus bersifat <code>IMMUTABLE</code> (deterministik penuh).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Expression index: indeks yang menyimpan hasil komputasi ekspresi deterministik alih-alih nilai mentah kolom.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Buat <code>CREATE INDEX idx_email_lower ON pengguna (LOWER(email));</code> (PostgreSQL) atau <code>CREATE INDEX idx_email_lower ON pengguna ((LOWER(email)));</code> (MySQL 8.4). 2) Pastikan kueri menulis ekspresi <code>LOWER(email)</code> yang identik.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada 500.000 baris pengguna, <code>WHERE LOWER(email) = 'budi@mail.id'</code> memindai 500.000 baris pada indeks biasa. Setelah menambah indeks fungsional <code>(LOWER(email))</code>, pencarian langsung turun ke 3-4 halaman B-tree. Latihan: Mengapa ekspresi <code>AGE(tanggal_lahir)</code> ditolak saat membuat expression index? Jawaban: Karena hasilnya bergantung pada tanggal hari ini (tidak <code>IMMUTABLE</code>).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas generated columns pada DDL tabel (Buku 02 Bab 4C).</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan aturan sargability Bab 15 dengan solusi pengindeksan.</p>
  <h4>Kesalahan umum</h4>
  <p>Membuat indeks <code>(LOWER(email))</code> tetapi aplikasi menjalankan kueri <code>WHERE email ILIKE 'budi@mail.id'</code> sehingga indeks diabaikan.</p>
  <p><strong>Sumber:</strong> PostgreSQL 19 Documentation, Bab 11.7 (Indexes on Expressions), 11.8 (Partial Indexes), dan CREATE INDEX CONCURRENTLY. MySQL 8.4 Reference Manual, Bab 15.1.15 (CREATE INDEX & Functional Key Parts).</p>
  </details>
  <details>
  <summary><h3>D. Indeks pada Ekspresi JSONB dan Kolom Terstruktur</h3></summary>
  <p><strong>Catatan:</strong> Menggabungkan keringanan B-tree dengan fleksibilitas payload JSONB.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membuat expression index B-tree pada kunci JSON tertentu yang sering dicari dengan operator kesetaraan atau rentang.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbandingan indeks B-tree pada <code>(payload-&gt;&gt;'kode')</code> dibanding indeks GIN penuh pada seluruh dokumen JSONB.</li>
    <li>Penulisan cast eksplisit <code>((payload-&gt;&gt;'harga')::numeric)</code> agar perbandingan numerik benar.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Targeted JSONB index: indeks B-tree berukuran ringkas yang hanya mengekstrak satu atribut spesifik dari dokumen semi-terstruktur.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Bila hanya 1-2 field JSON yang difilter dengan <code>=</code> atau <code>&gt;</code>, gunakan B-tree ekspresi. 2) Bila kueri mencari berbagai kunci dinamis sekaligus, gunakan GIN.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dokumen JSONB rata-rata berukuran 2 KB di 1.000.000 baris (2 GB). Aplikasi hanya memfilter <code>payload-&gt;&gt;'status'</code>. Indeks B-tree ekspresi pada kunci itu hanya berukuran beberapa belas MB, jauh lebih hemat dibanding mengindeks seluruh struktur 2 GB dengan GIN. Latihan: Mengapa <code>(payload-&gt;&gt;'angka')::int</code> penting dibanding membandingkan sebagai teks? Jawaban: Karena perbandingan teks menganggap <code>'10' &lt; '2'</code> (urutan alfabet), sedangkan numerik menganggap <code>2 &lt; 10</code>.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas desain dokumen murni MongoDB (Buku 08).</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi opsi GIN JSONB pada Bab 3B.</p>
  <h4>Kesalahan umum</h4>
  <p>Memasang indeks GIN pada kolom JSONB besar padahal aplikasi hanya memfilter satu field tetap.</p>
  <p><strong>Sumber:</strong> PostgreSQL 19 Documentation, Bab 11.7 (Indexes on Expressions), 11.8 (Partial Indexes), dan CREATE INDEX CONCURRENTLY.</p>
  </details>
  <details>
  <summary><h3>E. Dampak Pemeliharaan Statistik pada Indeks Ekspresi</h3></summary>
  <p><strong>Catatan:</strong> Memahami bahwa optimizer membutuhkan statistik khusus untuk hasil ekspresi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan pentingnya menjalankan <code>ANALYZE</code> setelah membuat expression index.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Tidak seperti kolom biasa, statistik nilai ekspresi baru dikumpulkan PostgreSQL ketika ekspresi tersebut memiliki indeks.</li>
    <li>Tanpa <code>ANALYZE</code> pasca-pembuatan, estimasi baris planner untuk ekspresi dapat meleset jauh.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Statistik ekspresi: histogram dan daftar nilai paling umum (MCV) yang dihitung planner khusus untuk fungsi yang diindeks.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Setelah <code>CREATE INDEX ... (ekspresi)</code>, segera jalankan <code>ANALYZE nama_tabel;</code>. 2) Periksa <code>EXPLAIN ANALYZE</code> untuk memverifikasi selisih <code>rows</code> estimasi vs aktual.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Indeks pada <code>(LOWER(kota))</code> dibuat pada tabel 2.000.000 baris. Sebelum <code>ANALYZE</code>, planner memakai estimasi default meleset (misal 10.000 baris); setelah <code>ANALYZE</code>, planner tahu kota <code>'jakarta'</code> memiliki 450.000 baris dan memilih rencana akses yang tepat. Latihan: Kapan statistik ekspresi perlu diperbarui? Jawaban: Setiap kali distribusi data berubah signifikan (atau ditangani otomatis oleh <code>autovacuum</code>).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan mendalam statistik histogram dan korelasi ada pada Bab 10.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan Bab 7C dengan optimasi kardinalitas Bab 10.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa menjalankan <code>ANALYZE</code> setelah membuat indeks fungsional baru pada tabel besar.</p>
  <p><strong>Sumber:</strong> PostgreSQL 19 Documentation, Bab 11.7 (Indexes on Expressions), 11.8 (Partial Indexes), dan CREATE INDEX CONCURRENTLY.</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Indeks untuk Foreign Key, UNIQUE, dan Operasi JOIN</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyoroti indeks yang tidak selalu dibuat otomatis oleh RDBMS serta peran indeks pada relasi antar tabel.</p>
  <details>
  <summary><h3>A. Indeks pada Kolom Foreign Key (Tidak Otomatis di PostgreSQL)</h3></summary>
  <p><strong>Catatan:</strong> Mencegah pemindaian penuh tabel anak saat menghapus baris induk atau melakukan JOIN.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengidentifikasi seluruh kolom FK tanpa indeks dan memahami alasannya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>PostgreSQL otomatis membuat indeks untuk <code>PRIMARY KEY</code> dan <code>UNIQUE</code>, tetapi <strong>tidak</strong> untuk <code>FOREIGN KEY</code>.</li>
    <li>InnoDB otomatis membuat indeks untuk FK bila belum ada indeks ber-prefix yang cocok.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Unindexed FK: kolom kunci asing di tabel anak yang tidak memiliki indeks B-tree ber-prefix kolom tersebut.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Daftar seluruh batasan <code>FOREIGN KEY</code> dari katalog sistem. 2) Pastikan setiap FK memiliki indeks dengan kolom FK di posisi paling kiri. 3) Prioritaskan tabel anak berukuran besar.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Tabel induk <code>pengguna</code> (10.000 baris) dirujuk tabel anak <code>log_aksi</code> (5.000.000 baris) dengan <code>ON DELETE CASCADE</code>. Tanpa indeks di <code>log_aksi(id_pengguna)</code>, menghapus 1 pengguna memicu <code>Seq Scan</code> penuh 5.000.000 baris di <code>log_aksi</code> sambil menahan kunci baris. Latihan: Apakah <code>PRIMARY KEY</code> di tabel induk otomatis mempercepat penghapusan anak tanpa indeks FK? Jawaban: Tidak, pencarian baris anak yang merujuk induk tetap memerlukan indeks pada kolom FK di tabel anak.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas deklarasi sintaks <code>FOREIGN KEY</code> DDL (Buku 02 Bab 8).</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan struktur integritas Buku 02 dengan performa <code>JOIN</code> di Bab 13.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira setiap <code>FOREIGN KEY</code> di PostgreSQL sudah otomatis diberi indeks seperti halnya <code>PRIMARY KEY</code>.</p>
  <p><strong>Sumber:</strong> PostgreSQL 19 Documentation, Bab 11.7 (Indexes on Expressions), 11.8 (Partial Indexes), dan CREATE INDEX CONCURRENTLY. Markus Winand (2012), SQL Performance Explained, Bab 3 & Bab 5.</p>
  </details>
  <details>
  <summary><h3>B. Menghindari Indeks Ganda dengan UNIQUE Constraint</h3></summary>
  <p><strong>Catatan:</strong> Memahami bahwa batasan UNIQUE sudah secara fisik membangun indeks B-tree unik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mencegah pembuatan indeks redundan di atas kolom yang sudah berbatasan <code>UNIQUE</code>.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Saat mendeklarasikan <code>UNIQUE (sku)</code>, PostgreSQL/MySQL langsung membuat indeks unik pendukung.</li>
    <li>Membuat <code>CREATE INDEX idx_sku ON produk (sku)</code> secara terpisah menggandakan beban ruang dan tulis.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Backing index: indeks unik yang dibuat dan dimiliki secara internal oleh batasan <code>PRIMARY KEY</code> atau <code>UNIQUE</code>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Periksa daftar indeks eksisting sebelum menambah indeks baru. 2) Gunakan indeks yang sudah dibuat oleh <code>UNIQUE</code> untuk melayani kueri kesetaraan/rentang pada kolom itu.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Tabel memiliki <code>UNIQUE (kode_transaksi)</code> ditambah indeks manual <code>idx_kode (kode_transaksi)</code> pada 4.000.000 baris. Menghapus indeks manual redundan langsung memotong biaya pembaruan indeks kolom tersebut sebesar 50% (dari 2 indeks menjadi 1 indeks). Latihan: Kapan indeks non-unik tambahan diperlukan bersama <code>UNIQUE (a)</code>? Jawaban: Hanya jika membutuhkan kolom tambahan, misalnya covering index <code>(a) INCLUDE (b)</code> atau indeks komposit <code>(a, b)</code>.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas aturan <code>NULLS NOT DISTINCT</code> dari sisi integritas (Buku 02 Bab 6D).</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi audit redundansi indeks dari Bab 5E.</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis <code>UNIQUE (email)</code> sekaligus <code>CREATE INDEX (email)</code> pada skema tabel yang sama.</p>
  <p><strong>Sumber:</strong> PostgreSQL 19 Documentation, Bab 11.7 (Indexes on Expressions), 11.8 (Partial Indexes), dan CREATE INDEX CONCURRENTLY.</p>
  </details>
  <details>
  <summary><h3>C. Desain Indeks untuk Mendukung Strategi JOIN</h3></summary>
  <p><strong>Catatan:</strong> Menentukan indeks terbaik pada sisi dalam (inner) Nested Loop dan Merge Join.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih kolom yang harus diindeks agar operasi penggabungan dua tabel berjalan efisien.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Nested Loop Join membutuhkan indeks pada kolom kunci join di tabel dalam (inner table).</li>
    <li>Merge Join diuntungkan jika kedua tabel sudah terurut via indeks pada kolom kunci join.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Join key index: indeks yang kolom pertamanya adalah kolom kondisi <code>ON</code> antar tabel.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Identifikasi tabel luar (hasil filter terkecil) dan tabel dalam. 2) Pastikan kolom kunci join di tabel dalam berindeks. 3) Tambahkan kolom filter lokal tabel dalam di depan (Equality) bila selalu dipakai.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Tabel <code>pesanan</code> (100 baris terpilih hari ini) di-join ke <code>pelanggan</code> (1.000.000 baris) pada <code>id_pelanggan</code>. Dengan indeks PK pada <code>pelanggan</code>, Nested Loop melakukan 100 pencarian cepat (~300-400 akses halaman pohon). Tanpa indeks, terjadi 100× pemindaian penuh. Latihan: Operator join apa yang paling banyak terbantu oleh indeks yang terurut pada kedua sisi tanpa langkah Sort tambahan? Jawaban: Merge Join.</p>
  <h4>Batas Cakupan</h4>
  <p>Analisis mendalam ketiga algoritma join dibahas khusus pada Bab 13.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi jembatan dari desain indeks menuju operator rencana eksekusi Bab 12-13.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengindeks hanya sisi tabel besar di klausa <code>WHERE</code> tetapi lupa mengindeks kolom penghubung <code>ON</code>.</p>
  <p><strong>Sumber:</strong> Markus Winand (2012), SQL Performance Explained, Bab 3 & Bab 5.</p>
  </details>
  <details>
  <summary><h3>D. Indeks Komposit untuk Kueri Join dengan Filter Tambahan</h3></summary>
  <p><strong>Catatan:</strong> Memadukan kondisi join dan filter lokal dalam satu indeks efektif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menempatkan kolom kesetaraan join dan filter tabel anak secara tepat.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Mengurangi jumlah lookup dari indeks sebelum baris diteruskan ke simpul join di atasnya.</li>
    <li>Menghindari bacaan baris yang tidak lolos filter lokal.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Filtered join index: indeks komposit yang menggabungkan kunci join dengan kolom filter tabel yang sama.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Kumpulkan semua predikat kesetaraan lokal + kunci join. 2) Gunakan urutan prefix kiri sesuai kueri terbanyak.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Kueri menggabungkan <code>item_pesanan</code> dengan <code>pesanan</code> lalu menyaring <code>item_pesanan.status = 'retur'</code>. Jika tiap pesanan rata-rata punya 10 item tetapi hanya 1 yang retur, indeks <code>(id_pesanan, status)</code> langsung mengambil 1 baris retur dibanding membaca 10 baris lalu membuang 9. Latihan: Berapa persen pengurangan baris dibaca pada contoh tersebut? Jawaban: <code>(10 - 1) / 10 = 90%</code>.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas penulisan kueri <code>JOIN</code> dasar (Buku 01).</p>
  <h4>Keterkaitan</h4>
  <p>Mengaplikasikan aturan komposit Bab 5 ke skenario multi-tabel.</p>
  <h4>Kesalahan umum</h4>
  <p>Membuat indeks terpisah satu kolom untuk <code>id_pesanan</code> dan satu untuk <code>status</code> saat keduanya selalu dipakai bersama.</p>
  <p><strong>Sumber:</strong> Markus Winand (2012), SQL Performance Explained, Bab 3 & Bab 5.</p>
  </details>
  <details>
  <summary><h3>E. Menghindari Perbedaan Tipe Data pada Indeks JOIN</h3></summary>
  <p><strong>Catatan:</strong> Mendeteksi konversi tipe implisit yang mematikan pemakaian indeks.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali ketidakcocokan tipe kolom (misal <code>INTEGER</code> vs <code>BIGINT</code> atau <code>TEXT</code> vs <code>VARCHAR</code>) atau collation.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Konversi tipe di sisi kolom terindeks memaksa evaluasi per baris dan menonaktifkan pencarian B-tree.</li>
    <li>Perbedaan collation antar dua tabel string menyebabkan indeks tidak dapat dipakai langsung pada join.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Implicit type coercion: pemaksaan perubahan tipe otomatis oleh planner saat membandingkan dua ekspresi bertipe berbeda.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Samakan tipe data antara kolom PK dan FK (misal sama-sama <code>BIGINT</code>). 2) Samakan collation string antar kolom yang di-join. 3) Verifikasi tidak ada fungsi <code>::text</code> atau cast tersirat pada kolom terindeks di keluaran <code>EXPLAIN</code>.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Tabel A memakai <code>kode VARCHAR(20)</code> dengan collation <code>utf8mb4_general_ci</code> dan Tabel B memakai <code>utf8mb4_unicode_ci</code>. Kueri join memaksa konversi per baris sehingga indeks tidak terpakai dan memindai penuh 200.000 baris. Latihan: Apakah membandingkan kolom <code>INT</code> terindeks dengan parameter string <code>'12345'</code> di MySQL aman bagi indeks? Jawaban: Tidak selalu aman; pada arah sebaliknya (kolom string dibanding angka <code>12345</code>), MySQL mengonversi seluruh kolom string ke angka sehingga mematikan indeks.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pemilihan tipe data saat pembuatan tabel (Buku 02 Bab 3).</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan kualitas skema Buku 02 dengan sargability Bab 15.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyisipkan cast tipe data pada kolom di sisi kiri perbandingan (misal <code>WHERE id::text = '5'</code>).</p>
  <p><strong>Sumber:</strong> Markus Winand (2012), SQL Performance Explained, Bab 3 & Bab 5. MySQL 8.4 Reference Manual, Bab 15.1.15 (CREATE INDEX & Functional Key Parts).</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Pemeliharaan Indeks: CREATE CONCURRENTLY, Bloat, dan REINDEX</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas siklus hidup operasional indeks di produksi agar tetap ramping dan dibuat tanpa downtime.</p>
  <details>
  <summary><h3>A. Membuat Indeks Tanpa Memblokir Tulis: CONCURRENTLY</h3></summary>
  <p><strong>Catatan:</strong> Menjalankan pembuatan indeks pada tabel hidup tanpa menghentikan transaksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menggunakan <code>CREATE INDEX CONCURRENTLY</code> di PostgreSQL beserta penanganan kegagalan <code>INVALID</code>.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbedaan <code>CREATE INDEX</code> biasa (memblokir tulis <code>INSERT/UPDATE/DELETE</code>) vs <code>CONCURRENTLY</code> (memindai tabel dua kali tanpa memblokir tulis).</li>
    <li>Aturan penting: <code>CONCURRENTLY</code> tidak dapat dijalankan di dalam blok transaksi eksplisit (<code>BEGIN...COMMIT</code>).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Invalid index: indeks setengah jadi yang gagal saat pembuatan konkuren; tidak dipakai planner untuk baca tetapi tetap membebani operasi tulis.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Jalankan <code>CREATE INDEX CONCURRENTLY ...</code> di luar transaksi. 2) Jika gagal (misal karena deadlock atau unique violation), cek katalog <code>pg_index.indisvalid = false</code>. 3) Jalankan <code>DROP INDEX CONCURRENTLY</code> sebelum mencoba ulang.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Membuat indeks biasa pada tabel 50 GB dapat memblokir seluruh penulisan aplikasi selama 10 menit. Dengan <code>CONCURRENTLY</code>, durasi pembuatan mungkin menjadi 15 menit (+50% waktu total), tetapi downtime penulisan menjadi 0 detik. Latihan: Apa bahaya membiarkan indeks berstatus <code>INVALID</code> tetap ada? Jawaban: Indeks tersebut tidak dipakai untuk mempercepat kueri baca namun tetap dipelihara pada setiap <code>INSERT/UPDATE</code>.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas penguncian tingkat baris transaksi (Buku 04).</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi praktik migrasi zero-downtime pada Buku 02 Bab 17.</p>
  <h4>Kesalahan umum</h4>
  <p>Menaruh <code>CREATE INDEX CONCURRENTLY</code> di dalam alat migrasi yang otomatis membungkus setiap file dalam transaksi <code>BEGIN...COMMIT</code>.</p>
  <p><strong>Sumber:</strong> PostgreSQL 19 Documentation, Bab 11.7 (Indexes on Expressions), 11.8 (Partial Indexes), dan CREATE INDEX CONCURRENTLY.</p>
  </details>
  <details>
  <summary><h3>B. Mengaudit Indeks Tidak Terpakai dengan Statistik Sistem</h3></summary>
  <p><strong>Catatan:</strong> Menemukan indeks yatim (unused) yang hanya membebani penulisan dan memori.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membaca <code>idx_scan</code> pada <code>pg_stat_user_indexes</code> untuk menilai kandidat penghapusan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Memantau metrik <code>idx_scan = 0</code> dalam rentang waktu penuh (minimal satu siklus pelaporan bulanan/triwulanan).</li>
    <li>Pengecualian wajib: jangan hapus indeks milik <code>PRIMARY KEY</code> atau <code>UNIQUE</code> meskipun <code>idx_scan = 0</code> karena tetap menjaga integritas data.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Unused index: indeks non-unik yang tidak pernah dipilih planner (<code>idx_scan = 0</code>) selama periode pengamatan yang cukup panjang.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Pastikan statistik belum baru saja di-reset (<code>stats_reset</code>). 2) Periksa baik node primary maupun read replica (kueri laporan mungkin memakai indeks di replika). 3) Hapus dengan <code>DROP INDEX CONCURRENTLY</code> bila terkonfirmasi mubazir.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dari 18 indeks di tabel <code>pesanan</code>, 4 indeks non-unik mencatat <code>idx_scan = 0</code> selama 60 hari dan memakan ruang total 1,2 GB. Menghapus keempatnya membebaskan 1,2 GB RAM/disk dan mengurangi beban tulis indeks sebesar <code>4 / 18 = 22,2%</code>. Latihan: Mengapa pemeriksaan hanya pada node primary berbahaya? Jawaban: Karena indeks tersebut mungkin sedang melayani kueri analitik berat pada read replica.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas konfigurasi replikasi streaming PostgreSQL.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan konsep write amplification Bab 1C dengan operasi nyata.</p>
  <h4>Kesalahan umum</h4>
  <p>Langsung menghapus indeks yang menunjukkan <code>idx_scan = 0</code> tepat sehari setelah server di-restart.</p>
  <p><strong>Sumber:</strong> PostgreSQL 19 Documentation, Bab 27.2 (Monitoring Stats: pg_stat_user_indexes).</p>
  </details>
  <details>
  <summary><h3>C. Mendeteksi dan Mengukur Pembengkakan Indeks (Index Bloat)</h3></summary>
  <p><strong>Catatan:</strong> Memahami penyebab ruang kosong terbuang di dalam halaman B-tree.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengidentifikasi indeks yang membengkak akibat penghapusan/pembaruan massal dan cara menindaklanjutinya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penurunan kepadatan halaman ketika banyak entri lama dihapus atau diganti versi MVCC baru.</li>
    <li>Bloat menurunkan jumlah kunci efektif per halaman sehingga memperbesar buffer baca dan RAM cache yang dibutuhkan.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Index bloat: rasio ruang kosong internal yang tidak terpakai dibandingkan ukuran ideal indeks untuk jumlah entri aktif saat ini.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Pantau pertumbuhan ukuran indeks relatif terhadap jumlah baris aktif. 2) Periksa indeks yang rasio bloat-nya melebihi 40-50% dan berukuran signifikan (misal >100 MB). 3) Jadwalkan <code>REINDEX CONCURRENTLY</code>.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Indeks awalnya berukuran 400 MB untuk 5.000.000 baris. Setelah 4.000.000 baris lama dihapus (tersisa 1.000.000 baris), ukuran indeks tetap mendekati 380 MB padahal ukuran idealnya hanya ~80 MB (bloat sekitar <code>(380 - 80) / 380 = 78,9%</code>). Latihan: Mengapa bloat 70% pada indeks kecil berukuran 2 MB tidak perlu segera di-reindex? Jawaban: Karena ruang yang dihemat terlalu kecil (~1,4 MB) dan tidak sepadan dengan biaya I/O rebuild.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas alat pihak ketiga seperti <code>pgstattuple</code> secara rinci di luar konsep ukurannya.</p>
  <h4>Keterkaitan</h4>
  <p>Menindaklanjuti dampak node split dan penghapusan dari Bab 2D.</p>
  <h4>Kesalahan umum</h4>
  <p>Melakukan <code>REINDEX</code> rutin setiap malam pada semua indeks meskipun tingkat bloat di bawah 10%.</p>
  <p><strong>Sumber:</strong> PostgreSQL 19 Documentation, Bab 11.7 (Indexes on Expressions), 11.8 (Partial Indexes), dan CREATE INDEX CONCURRENTLY.</p>
  </details>
  <details>
  <summary><h3>D. REINDEX CONCURRENTLY dan Pembangunan Ulang Indeks</h3></summary>
  <p><strong>Catatan:</strong> Memulihkan kepadatan indeks produksi tanpa memutus layanan baca-tulis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menggunakan <code>REINDEX INDEX CONCURRENTLY</code> (PostgreSQL 12+) untuk mengganti indeks bengkak atau rusak.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Cara kerja: membangun indeks bayangan baru yang padat, menukar metadata katalog secara atomik, lalu menghapus indeks lama.</li>
    <li>Catatan: membutuhkan ruang disk sementara sebesar ukuran indeks baru selama proses berlangsung.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p><code>REINDEX CONCURRENTLY</code>: operasi pemeliharaan yang membangun ulang indeks menjadi padat dan valid kembali tanpa menahan kunci eksklusif sepanjang proses.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Pastikan ruang disk kosong minimal 1,5× ukuran indeks target. 2) Jalankan di luar jam puncak beban I/O. 3) Pantau apakah indeks sementara <code>_ccnew</code> atau <code>_ccold</code> tertinggal jika gagal.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Indeks sebesar 2 GB mengalami bloat 60% (ukuran optimal 800 MB). Saat <code>REINDEX CONCURRENTLY</code> berjalan, penggunaan disk sementara naik menjadi <code>2 + 0,8 = 2,8 GB</code>, lalu turun menjadi 0,8 GB setelah indeks lama dihapus (hemat 1,2 GB permanen). Latihan: Mengapa kita tetap perlu memeriksa ruang disk bebas sebelum <code>REINDEX</code>? Jawaban: Karena indeks lama dan baru sama-sama ada di disk sebelum tahap penukaran akhir selesai.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas perintah <code>OPTIMIZE TABLE</code> khusus MySQL secara rinci.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi pemahaman <code>CREATE INDEX CONCURRENTLY</code> (Bab 9A).</p>
  <h4>Kesalahan umum</h4>
  <p>Menjalankan <code>REINDEX</code> pada disk dengan sisa ruang kurang dari ukuran indeks target sehingga server kehabisan penyimpanan.</p>
  <p><strong>Sumber:</strong> PostgreSQL 19 Documentation, Bab 11.7 (Indexes on Expressions), 11.8 (Partial Indexes), dan CREATE INDEX CONCURRENTLY.</p>
  </details>
  <details>
  <summary><h3>E. Daftar Periksa Audit Indeks Berkala</h3></summary>
  <p><strong>Catatan:</strong> Menyusun siklus evaluasi indeks agar kinerja stabil seiring pertumbuhan data.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan jadwal audit indeks bulanan berdasarkan metrik objektif.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemeriksaan 4 kategori: indeks INVALID, indeks redundan prefix, indeks unused, dan indeks bloat tinggi.</li>
    <li>Pencatatan baseline performa sebelum dan sesudah setiap penambahan atau penghapusan indeks.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Index hygiene: praktik rutin meninjau, merampingkan, dan memelihara seluruh indeks tabel mengikuti perubahan pola kueri aplikasi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Cek indeks <code>INVALID</code> -> hapus/buat ulang. 2) Cek indeks prefix redundan -> hapus non-unik. 3) Cek <code>idx_scan = 0</code> lintas primary+replika -> evaluasi hapus. 4) Cek bloat &gt;50% pada indeks besar -> reindex konkuren.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Audit triwulanan pada 120 indeks menemukan 2 indeks INVALID, 5 redundan prefix, 3 unused, dan 1 bloat parah. Tindakan koreksi menurunkan total indeks aktif dari 120 menjadi 110 (-8,3%) sekaligus memangkas pemakaian disk indeks sebesar 4,6 GB. Latihan: Apa urutan paling aman saat menghapus indeks yang dicurigai tidak terpakai? Jawaban: Pastikan tidak dipakai di replika, siapkan DDL pembuatannya kembali bila perlu, lalu hapus saat lalu lintas normal.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas manajemen hak akses DBA.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup bagian desain & pemeliharaan indeks sebelum masuk ke Optimizer & EXPLAIN (Bab 10-14).</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya menambah indeks baru tiap kali ada keluhan lambat tanpa pernah mengevaluasi dan menghapus indeks lama.</p>
  <p><strong>Sumber:</strong> PostgreSQL 19 Documentation, Bab 27.2 (Monitoring Stats: pg_stat_user_indexes).</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Statistik Optimizer, Histogram, dan Estimasi Kardinalitas</h2></summary>
<p><strong>Catatan:</strong> Bab ini menjelaskan bahan baku matematis yang dipakai Cost-Based Optimizer untuk memilih rencana kueri.</p>
  <details>
  <summary><h3>A. Perintah ANALYZE dan Tabel Statistik pg_stats</h3></summary>
  <p><strong>Catatan:</strong> Memperbarui profil distribusi data tabel agar keputusan planner akurat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan isi statistik inti: <code>n_distinct</code>, <code>most_common_vals</code> (MCV), dan <code>null_frac</code>.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Sampling acak oleh <code>ANALYZE</code> (bukan memindai seluruh tabel 100%) berdasarkan <code>default_statistics_target</code> (default 100).</li>
    <li>Dampak statistik usang setelah pemuatan massal atau penghapusan besar-besaran.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kardinalitas (cardinality): estimasi jumlah baris yang dihasilkan sebuah simpul rencana eksekusi. Selektivitas: rasio jumlah baris lolos terhadap total baris tabel (nilai 0 sampai 1).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Jalankan <code>ANALYZE nama_tabel;</code> segera setelah bulk load atau migrasi besar. 2) Periksa <code>pg_stats</code> untuk melihat nilai MCV dan proporsi <code>NULL</code>. 3) Naikkan target statistik hanya pada kolom miring (skewed) yang estimasinya sering meleset.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Tabel berisi 1.000.000 baris; <code>null_frac = 0,80</code> artinya sekitar 800.000 baris bernilai <code>NULL</code> dan 200.000 terisi. Jika kueri memfilter <code>IS NOT NULL</code>, planner mengestimasi <code>1.000.000 × (1 - 0,80) = 200.000</code> baris. Latihan: Jika ada 500.000 baris dan selektivitas predikat adalah <code>0,004</code>, berapa estimasi jumlah baris keluaran? Jawaban: <code>500.000 × 0,004 = 2.000</code> baris.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas arsitektur internal autovacuum daemon secara menyeluruh.</p>
  <h4>Keterkaitan</h4>
  <p>Menentukan keakuratan estimasi <code>rows</code> pada <code>EXPLAIN</code> di Bab 11.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira <code>ANALYZE</code> mengunci tabel secara eksklusif seperti <code>VACUUM FULL</code>.</p>
  <p><strong>Sumber:</strong> PostgreSQL 19 Documentation, Bab 14.1 (Using EXPLAIN) dan Bab 14.2 (Statistics Used by the Planner).</p>
  </details>
  <details>
  <summary><h3>B. MCV (Most Common Values) dan Histogram Distribusi</h3></summary>
  <p><strong>Catatan:</strong> Memahami cara planner menangani data tidak merata (skewed distribution).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan peran daftar MCV (untuk frekuensi tinggi) dan histogram equi-depth (untuk rentang nilai).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>MCV menyimpan nilai yang paling sering muncul beserta fraksi kemunculannya (<code>most_common_freqs</code>).</li>
    <li>Histogram membagi sisa nilai menjadi ember (bucket) berjumlah baris hampir sama untuk estimasi predikat rentang.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Histogram equi-depth: pembagian rentang nilai kolom ke dalam beberapa bucket dengan jumlah populasi baris yang seimbang per bucket.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Predikat <code>=</code> memeriksa apakah konstanta ada di MCV; bila tidak, gunakan estimasi seragam atas sisa baris. 2) Predikat rentang (<code>&lt;, &gt;, BETWEEN</code>) menghitung proporsi bucket histogram yang tercakup.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Tabel memiliki 1.000.000 baris; MCV menunjukkan kota <code>'Jakarta'</code> memiliki frekuensi 0,40 (400.000 baris). Predikat <code>kota = 'Jakarta'</code> tidak cocok memakai <code>Index Scan</code> karena mencakup 40% tabel; sedangkan <code>kota = 'Sabang'</code> (tidak di MCV, sangat jarang) cocok memakai <code>Index Scan</code>. Latihan: Jika sisa 60% baris (600.000) dibagi ke dalam 100 bucket histogram equi-depth, berapa estimasi baris per bucket? Jawaban: <code>600.000 / 100 = 6.000</code> baris.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas rumus statistik parametrik kompleks.</p>
  <h4>Keterkaitan</h4>
  <p>Menjelaskan fenomena parameter sniffing dan perubahan rencana antar nilai filter pada Bab 14.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyalahkan indeks saat kueri memilih <code>Seq Scan</code> untuk nilai MCV dominan yang memang meliputi 40% tabel.</p>
  <p><strong>Sumber:</strong> PostgreSQL 19 Documentation, Bab 14.1 (Using EXPLAIN) dan Bab 14.2 (Statistics Used by the Planner).</p>
  </details>
  <details>
  <summary><h3>C. Korelasi Fisik Kolom (correlation) dan Biaya Akses Indeks</h3></summary>
  <p><strong>Catatan:</strong> Mengukur seberapa erat urutan nilai kolom cocok dengan urutan fisik halaman di disk.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membaca nilai <code>correlation</code> antara -1 dan +1 untuk menilai efektivitas Index Scan dan BRIN.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Nilai mendekati +1 atau -1: data terurut fisik (baca rentang lewat indeks menyentuh sedikit halaman).</li>
    <li>Nilai mendekati 0: data tersebar acak (baca rentang lewat indeks memicu banyak random I/O).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Korelasi fisik: koefisien statistik antara urutan logis nilai kolom dan posisi fisik halaman tabel di disk.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Cek <code>SELECT attname, correlation FROM pg_stats WHERE tablename = 'nama_tabel';</code>. 2) Jika korelasi mendekati 0 pada tabel besar, waspadai perpindahan planner ke <code>Bitmap Index Scan</code> atau <code>Seq Scan</code>.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Kolom <code>created_at</code> pada tabel append-only memiliki korelasi <code>+0,99</code> sehingga 10.000 baris terakhir berkumpul pada ~100 halaman bersebelahan. Kolom <code>id_acak</code> memiliki korelasi <code>+0,02</code> sehingga 10.000 baris dapat tersebar di ribuan halaman berbeda. Latihan: Indeks apa yang paling memanfaatkan korelasi fisik mendekati +1 atau -1 pada tabel log miliaran baris? Jawaban: BRIN (Block Range Index).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pengurutan fisik dengan <code>CLUSTER</code> yang sudah diulas di Bab 4F.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan Bab 3D (BRIN) dan Bab 12 (Bitmap Scan).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira korelasi bernilai <code>-0,98</code> (terurut menurun sempurna) sama buruknya dengan korelasi <code>0,00</code>.</p>
  <p><strong>Sumber:</strong> PostgreSQL 19 Documentation, Bab 14.1 (Using EXPLAIN) dan Bab 14.2 (Statistics Used by the Planner).</p>
  </details>
  <details>
  <summary><h3>D. Masalah Asumsi Independensi dan Extended Statistics</h3></summary>
  <p><strong>Catatan:</strong> Memperbaiki salah hitung estimasi ketika dua kolom saling berkaitan erat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mendeteksi estimasi meleset akibat korelasi antar-kolom dan memakai <code>CREATE STATISTICS</code> di PostgreSQL.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Asumsi default planner: <code>P(A dan B) = P(A) × P(B)</code>.</li>
    <li>Pada kolom berkorelasi tinggi (misal <code>provinsi = 'Aceh' AND kota = 'Banda Aceh'</code>), perkalian sederhana meremehkan jumlah baris drastis.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Extended statistics: objek statistik multi-variat (<code>dependencies</code>, <code>ndistinct</code>, <code>mcv</code>) di PostgreSQL 10+ yang merekam korelasi aktual antar beberapa kolom.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Bandingkan <code>rows</code> estimasi vs aktual pada <code>EXPLAIN ANALYZE</code> untuk predikat multi-kolom. 2) Jika selisih >10× akibat korelasi kolom, jalankan <code>CREATE STATISTICS st_nama (dependencies, mcv) ON kol1, kol2 FROM tbl;</code>. 3) Jalankan <code>ANALYZE tbl;</code>.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dari 1.000.000 alamat, 20.000 berada di provinsi X (2%) dan 10.000 berada di kota Y (1%). Karena seluruh kota Y berada di provinsi X, jumlah aktual keduanya adalah 10.000 baris. Dengan asumsi independen, planner memperkirakan <code>1.000.000 × 0,02 × 0,01 = 200</code> baris (meleset <code>50×</code> lebih kecil!). Latihan: Apa bahaya bila planner meremehkan hasil 10.000 baris menjadi 200 baris? Jawaban: Planner bisa salah memilih <code>Nested Loop</code> yang lambat alih-alih <code>Hash Join</code>.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas optimasi histogram multi-kolom vendor berbayar.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi solusi penting ketika selisih estimasi <code>EXPLAIN</code> Bab 11 mencapai puluhan kali lipat.</p>
  <h4>Kesalahan umum</h4>
  <p>Terus menambah indeks baru saat akar masalah sebenarnya adalah statistik multi-kolom yang belum dibuat.</p>
  <p><strong>Sumber:</strong> PostgreSQL 19 Documentation, Bab 14.1 (Using EXPLAIN) dan Bab 14.2 (Statistics Used by the Planner).</p>
  </details>
  <details>
  <summary><h3>E. Dampak Over-Estimation vs Under-Estimation pada Rencana Kueri</h3></summary>
  <p><strong>Catatan:</strong> Mengetahui bagaimana kesalahan estimasi baris merusak pilihan operator join.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan akibat meremehkan (under-estimate) dan melebih-lebihkan (over-estimate) kardinalitas.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Under-estimate parah memicu <code>Nested Loop</code> berulang jutaan kali atau <code>Hash Table</code> meluap ke disk.</li>
    <li>Over-estimate parah membuat planner memilih <code>Seq Scan</code> atau <code>Hash Join</code> mahal padahal hanya ada 5 baris.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Misestimate factor: rasio <code>max(est, actual) / min(est, actual)</code>; rasio >10× merupakan sinyal kuat perlu investigasi statistik.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Di <code>EXPLAIN ANALYZE</code>, periksa setiap simpul dari bawah ke atas. 2) Cari simpul pertama yang rasio estimasi vs aktualnya meleset jauh. 3) Perbaiki statistik di simpul akar masalah tersebut sebelum menyentuh simpul di atasnya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Estimasi adalah 5 baris tetapi aktual 50.000 baris; rasio kesalahan = <code>50.000 / 5 = 10.000×</code>. Kesalahan ini menjalar ke operator join di atasnya dan mengubah eksekusi dari 10 ms menjadi 12 detik. Latihan: Jika estimasi 1.000 baris dan aktual 850 baris, apakah perlu perbaikan statistik darurat? Jawaban: Tidak, rasio <code>1.000 / 850 ≈ 1,18×</code> sudah sangat akurat.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas penyetelan parameter biaya planner global.</p>
  <h4>Keterkaitan</h4>
  <p>Dasar diagnostik utama saat membaca pohon <code>EXPLAIN ANALYZE</code> pada Bab 11.</p>
  <h4>Kesalahan umum</h4>
  <p>Langsung menyalahkan simpul teratas pada pohon <code>EXPLAIN</code> padahal salah estimasi berasal dari pemindaian daun di bawah.</p>
  <p><strong>Sumber:</strong> PostgreSQL 19 Documentation, Bab 14.1 (Using EXPLAIN) dan Bab 14.2 (Statistics Used by the Planner).</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Membaca dan Menafsirkan EXPLAIN dan EXPLAIN ANALYZE</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengajarkan pembacaan rencana eksekusi kueri langkah demi langkah dengan fokus pada waktu, baris, dan buffer.</p>
  <details>
  <summary><h3>A. EXPLAIN Biasa vs EXPLAIN (ANALYZE, BUFFERS)</h3></summary>
  <p><strong>Catatan:</strong> Membedakan perkiraan rencana dari pengukuran eksekusi nyata.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih opsi <code>EXPLAIN</code> yang aman dan informatif pada lingkungan pengembangan maupun produksi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li><code>EXPLAIN</code> biasa hanya menampilkan perkiraan planner tanpa mengeksekusi kueri.</li>
    <li><code>EXPLAIN (ANALYZE, BUFFERS)</code> benar-benar mengeksekusi kueri; mulai PostgreSQL 18 opsi <code>BUFFERS</code> aktif otomatis bersama <code>ANALYZE</code>.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p><code>EXPLAIN ANALYZE</code>: perintah diagnostik yang menjalankan kueri dan mencetak waktu aktual, jumlah baris aktual, jumlah putaran (<code>loops</code>), serta pemakaian buffer I/O.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Untuk <code>INSERT/UPDATE/DELETE</code> dengan <code>ANALYZE</code>, wajib bungkus dalam <code>BEGIN; EXPLAIN ANALYZE ...; ROLLBACK;</code> agar data tidak berubah permanen. 2) Selalu sertakan <code>BUFFERS</code> (PostgreSQL) atau <code>FORMAT=TREE</code> (MySQL 8.4).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada MySQL 8.4, <code>EXPLAIN ANALYZE</code> menjalankan kueri lalu menampilkan waktu aktual dalam milidetik per iterator. Di PostgreSQL, <code>EXPLAIN (ANALYZE, BUFFERS)</code> menampilkan blok <code>shared hit</code> dan <code>shared read</code>. Latihan: Mengapa menjalankan <code>EXPLAIN ANALYZE DELETE FROM pelanggan;</code> di luar transaksi berbahaya? Jawaban: Karena <code>EXPLAIN ANALYZE</code> sungguh-sungguh mengeksekusi dan menghapus seluruh baris tabel tersebut.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas alat visualisasi eksternal seperti explain.depesz secara mendalam.</p>
  <h4>Keterkaitan</h4>
  <p>Alat ukur wajib pada seluruh bab optimasi kueri (Bab 12 sampai 19).</p>
  <h4>Kesalahan umum</h4>
  <p>Menjalankan <code>EXPLAIN ANALYZE</code> pada kueri DML tanpa membungkusnya dengan <code>BEGIN ... ROLLBACK</code>.</p>
  <p><strong>Sumber:</strong> PostgreSQL 19 Documentation, Bab 14.1 (Using EXPLAIN) dan Bab 14.2 (Statistics Used by the Planner). PostgresAI Documentation, EXPLAIN (ANALYZE, BUFFERS) Guide (PostgreSQL 18+ default BUFFERS).</p>
  </details>
  <details>
  <summary><h3>B. Menafsirkan Cost (Startup..Total), Rows, dan Width</h3></summary>
  <p><strong>Catatan:</strong> Membaca empat angka perkiraan planner di setiap simpul pohon.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengartikan <code>cost=a..b rows=c width=d</code> secara tepat.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li><code>a</code> (startup cost): biaya sebelum baris pertama dapat dikembalikan (tinggi pada <code>Sort</code>/<code>Hash</code>, rendah pada <code>Index Scan</code>).</li>
    <li><code>b</code> (total cost): biaya mengembalikan seluruh baris; <code>c</code>: perkiraan baris; <code>d</code>: ukuran rata-rata satu baris dalam bita.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Startup vs total cost: ukuran relatif waktu tunggu baris pertama dibanding waktu penyelesaian seluruh keluaran simpul.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Bandingkan <code>cost</code> hanya antar rencana alternatif dari kueri yang sama (bukan antar kueri berbeda). 2) Perhatikan rencana ber-startup cost rendah saat kueri memakai <code>LIMIT</code> kecil.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Simpul <code>Sort (cost=4500.00..4525.00 rows=10000 width=64)</code> memiliki biaya awal 4.500 (harus mengurutkan 10.000 baris dulu sebelum keluar baris ke-1) dan estimasi total data mentah sekitar <code>10.000 × 64 = 640.000</code> bita (640 KB). Latihan: Manakah yang lebih menguntungkan untuk <code>LIMIT 10</code> jika keduanya memiliki total cost sama 5.000: startup 0,5 atau startup 4.800? Jawaban: Startup 0,5, karena langsung berhenti setelah menghasilkan 10 baris pertama.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas rumus internal bobot <code>cpu_tuple_cost</code> secara penuh.</p>
  <h4>Keterkaitan</h4>
  <p>Dasar perbandingan alternatif operator akses pada Bab 12.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira angka <code>cost=4525.00</code> berarti kueri akan berjalan selama 4,5 detik.</p>
  <p><strong>Sumber:</strong> PostgreSQL 19 Documentation, Bab 14.1 (Using EXPLAIN) dan Bab 14.2 (Statistics Used by the Planner).</p>
  </details>
  <details>
  <summary><h3>C. Membaca Actual Time, Rows, dan Jebakan Faktor Loops</h3></summary>
  <p><strong>Catatan:</strong> Menghitung waktu dan baris total sebenarnya pada simpul yang berulang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengalikan <code>actual time</code> dan <code>rows</code> dengan <code>loops</code> untuk menghindari salah tafsir.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Nilai <code>actual time</code> dan <code>rows</code> di PostgreSQL adalah <strong>rata-rata per satu kali loop</strong>, bukan total akumulasi.</li>
    <li>Kesalahan paling umum pemula: melihat <code>actual time=0.05..0.08</code> lalu mengira simpul tersebut cepat padahal <code>loops=50000</code>.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p><code>loops</code>: jumlah kali sebuah simpul anak dieksekusi oleh simpul induknya (umum pada sisi dalam <code>Nested Loop</code> atau pekerja paralel).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Hitung total waktu simpul = <code>actual_total_time × loops</code>. 2) Hitung total baris diproses = <code>rows × loops</code>. 3) Untuk kueri paralel, ingat pekerja berjalan serentak sehingga total waktu CPU bisa melebihi elapsed wall time.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Simpul dalam <code>Index Scan</code> menampilkan <code>actual time=0.02..0.04 rows=1 loops=50000</code>. Total waktu sebenarnya di simpul itu adalah <code>0,04 × 50.000 = 2.000 ms</code> (2 detik) untuk <code>50.000</code> baris! Latihan: Jika sebuah simpul mencatat <code>actual time=0.10..0.25 rows=2 loops=1000</code>, berapa total waktu dan total barisnya? Jawaban: <code>250 ms</code> dan <code>2.000 baris</code>.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas perhitungan wall-clock pekerja paralel yang saling tumpang tindih secara detail.</p>
  <h4>Keterkaitan</h4>
  <p>Krusial saat mendiagnosis <code>Nested Loop</code> lambat pada Bab 13A.</p>
  <h4>Kesalahan umum</h4>
  <p>Membaca <code>actual time=0.04</code> tanpa melihat <code>loops=50000</code> sehingga melewatkan bottleneck utama kueri.</p>
  <p><strong>Sumber:</strong> PostgreSQL 19 Documentation, Bab 14.1 (Using EXPLAIN) dan Bab 14.2 (Statistics Used by the Planner).</p>
  </details>
  <details>
  <summary><h3>D. Analisis Buffers: shared hit, read, temp read/written</h3></summary>
  <p><strong>Catatan:</strong> Mengukur pekerjaan I/O nyata secara objektif tanpa bias cache hangat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menggunakan metrik blok 8 KB pada bagian <code>Buffers</code> untuk menilai beban memori dan disk.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li><code>shared hit</code>: halaman 8 KB dibaca dari buffer pool RAM; <code>shared read</code>: dibaca dari cache OS/disk.</li>
    <li><code>temp read / written</code>: sinyal bahaya operasi <code>Sort</code> atau <code>Hash</code> meluap ke file sementara di disk.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Buffer I/O metric: penghitung jumlah operasi akses halaman 8 KB (PostgreSQL) di setiap simpul rencana eksekusi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Kalikan jumlah blok dengan 8 KB untuk memperkirakan volume data yang diproses. 2) Optimalkan pengurangan total <code>hit + read</code> (bukan hanya <code>read</code>). 3) Jika muncul <code>temp written &gt; 0</code>, periksa kebutuhan <code>work_mem</code> atau indeks pengurut.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Simpul menampilkan <code>Buffers: shared hit=12000 shared read=500</code>. Total volume halaman yang diproses = <code>12.500 × 8 KB = 100.000 KB</code> (~97,7 MiB). Rasio hit = <code>12.000 / 12.500 = 96%</code>. Latihan: Apa arti munculnya <code>temp written=2500</code> pada simpul <code>Sort</code>? Jawaban: Operasi pengurutan melebihi batas RAM <code>work_mem</code> sehingga menulis <code>2.500 × 8 KB = 20.000 KB</code> (~19,5 MiB) ke disk sementara.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas konfigurasi OS page cache secara mendalam.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan ukuran halaman Bab 1A dengan tuning memori Bab 16.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap kueri yang membaca 500.000 <code>shared hit</code> sudah efisien hanya karena eksekusi ke-2 tidak lagi menyentuh disk (<code>read=0</code>).</p>
  <p><strong>Sumber:</strong> PostgresAI Documentation, EXPLAIN (ANALYZE, BUFFERS) Guide (PostgreSQL 18+ default BUFFERS). PostgreSQL 19 Documentation, Bab 14.1 (Using EXPLAIN) dan Bab 14.2 (Statistics Used by the Planner).</p>
  </details>
  <details>
  <summary><h3>E. Memahami Urutan Eksekusi Pohon Rencana (Bottom-Up)</h3></summary>
  <p><strong>Catatan:</strong> Menelusuri aliran data dari daun pemindaian hingga simpul akar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membaca indentasi pohon <code>EXPLAIN</code> untuk menemukan simpul penyumbang waktu terbesar.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Baris paling menjorok ke dalam (daun) dijalankan lebih dulu dan mengalirkan baris ke simpul induk di atasnya.</li>
    <li>Perhatikan baris <code>Rows Removed by Filter</code> yang menandakan kerja pemindaian terbuang.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Inclusive vs exclusive time: waktu inklusif mencakup anak-anak simpul; waktu eksklusif adalah selisih waktu simpul dikurangi total waktu simpul anaknya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Identifikasi waktu eksklusif tiap simpul. 2) Cari lonjakan <code>Rows Removed by Filter</code> (indikasi indeks kurang selektif atau perlu indeks komposit). 3) Fokus optimasi pada simpul dengan waktu eksklusif terbesar.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Simpul <code>Seq Scan</code> menampilkan <code>rows=50</code> dan <code>Rows Removed by Filter: 999950</code>. Artinya <code>999.950 / 1.000.000 = 99,995%</code> data dibaca sia-sia hanya untuk dibuang! Latihan: Jika waktu inklusif simpul induk adalah 150 ms dan total waktu dua anaknya 145 ms, berapa waktu eksklusif simpul induk? Jawaban: <code>150 - 145 = 5 ms</code>.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas parsing JSON/YAML <code>EXPLAIN</code> terprogram.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi metode kerja langsung pada studi kasus optimasi Bab 19.</p>
  <h4>Kesalahan umum</h4>
  <p>Berfokus mengoptimalkan simpul akar <code>Limit (0,01 ms eksklusif)</code> hanya karena waktu inklusifnya terlihat paling besar di baris pertama.</p>
  <p><strong>Sumber:</strong> PostgreSQL 19 Documentation, Bab 14.1 (Using EXPLAIN) dan Bab 14.2 (Statistics Used by the Planner).</p>
  </details>
  <details>
  <summary><h3>F. Perbandingan EXPLAIN di MySQL 8.4 (Tabular, TREE, JSON)</h3></summary>
  <p><strong>Catatan:</strong> Mengenal perbedaan format pembacaan rencana eksekusi di MySQL.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menafsirkan kolom <code>type</code>, <code>key</code>, <code>rows</code>, dan <code>Extra</code> di MySQL 8.4.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Urutan kualitas kolom <code>type</code> dari terbaik ke terburuk: <code>const/eq_ref -&gt; ref -&gt; range -&gt; index -&gt; ALL</code>.</li>
    <li>Petunjuk penting di kolom <code>Extra</code>: <code>Using index</code> (covering index), <code>Using filesort</code>, dan <code>Using temporary</code>.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p><code>Using index</code> (MySQL): menandakan covering index terpakai sehingga tidak perlu kembali ke clustered index. <code>ALL</code>: full table scan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Jalankan <code>EXPLAIN</code> klasik untuk cek <code>type</code> dan <code>Extra</code>. 2) Gunakan <code>EXPLAIN ANALYZE</code> (format TREE) di MySQL 8.0.18+/8.4 untuk melihat waktu aktual dan <code>loops</code>.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Output MySQL menampilkan <code>type=ALL</code>, <code>key=NULL</code>, <code>rows=450000</code>, <code>Extra=Using where; Using filesort</code>. Itu menandakan pemindaian penuh tabel tanpa indeks ditambah pengurutan tambahan. Latihan: Nilai <code>Extra</code> mana yang menunjukkan kueri berhasil memakai covering index di MySQL? Jawaban: <code>Using index</code>.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas utilitas MySQL Workbench visual.</p>
  <h4>Keterkaitan</h4>
  <p>Menyandingkan <code>EXPLAIN</code> PostgreSQL (11A–E) dengan MySQL 8.4.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira <code>type=index</code> di MySQL berarti pencarian cepat; nyatanya itu memindai seluruh pohon indeks (full index scan).</p>
  <p><strong>Sumber:</strong> MySQL 8.4 Reference Manual, Bab 10.8 (Understanding the Query Execution Plan).</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Operator Pemindaian Tabel: Seq, Index, Index-Only, dan Bitmap</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan empat cara utama RDBMS mengambil baris dari tabel beserta aturan pemilihannya.</p>
  <details>
  <summary><h3>A. Sequential Scan (Full Table Scan) dan Kapan Ia Menang</h3></summary>
  <p><strong>Catatan:</strong> Menghapus mitos bahwa Sequential Scan selalu menjadi tanda masalah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengidentifikasi kondisi ketika <code>Seq Scan</code> adalah rencana paling cepat dan termurah.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Tabel kecil (beberapa halaman saja) atau kueri mengambil persentase besar baris (>10-20% tergantung korelasi dan cache).</li>
    <li>Keunggulan Sequential I/O dan bebas biaya penelusuran pohon B-tree tambahan.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Sequential Scan: pembacaan seluruh halaman tabel secara berurutan dari blok pertama hingga terakhir tanpa bantuan indeks.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Periksa jumlah halaman dan baris tabel. 2) Jika tabel sangat kecil (<100 halaman) atau >15-25% baris lolos filter, biarkan <code>Seq Scan</code>. 3) Optimalkan hanya jika tabel besar dan fraksi baris kecil.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Tabel referensi berisi 50 baris (1 halaman 8 KB). Memakai indeks membutuhkan 1 halaman indeks + 1 halaman tabel (2 halaman), sedangkan <code>Seq Scan</code> hanya membaca 1 halaman tabel (50% lebih sedikit I/O). Latihan: Mengapa membaca 60% isi tabel 10 GB dengan <code>Index Scan</code> biasanya lebih lambat daripada <code>Seq Scan</code>? Jawaban: Karena memicu lompatan random I/O ke hampir semua halaman tabel ditambah biaya membaca indeksnya.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas fitur Parallel Seq Scan secara rinci (dibahas di Bab 17).</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan perhitungan biaya Sequential vs Random I/O dari Bab 1B.</p>
  <h4>Kesalahan umum</h4>
  <p>Memaksakan <code>SET enable_seqscan = off</code> di produksi demi membuat semua rencana memakai indeks.</p>
  <p><strong>Sumber:</strong> PostgreSQL 19 Documentation, Bab 14.1 (Using EXPLAIN) dan Bab 14.2 (Statistics Used by the Planner).</p>
  </details>
  <details>
  <summary><h3>B. Index Scan vs Index-Only Scan</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan pemindaian indeks yang menyentuh heap dibanding yang mandiri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan alur baca dan pola biaya <code>Index Scan</code> biasa vs <code>Index-Only Scan</code>.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li><code>Index Scan</code> mengembalikan baris terurut sesuai kunci indeks namun tetap melompat ke heap untuk mengecek visibilitas dan mengambil kolom lain.</li>
    <li><code>Index-Only Scan</code> membaca seluruh kolom dari daun indeks dan melewati heap bila halaman ditandai all-visible di Visibility Map.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Index Scan: penelusuran daun B-tree yang diikuti akses langsung ke alamat <code>ctid</code> tabel heap untuk setiap entri yang cocok.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Pastikan semua kolom <code>SELECT</code> dan <code>WHERE</code> ada di indeks jika menginginkan <code>Index-Only Scan</code>. 2) Cek <code>Heap Fetches</code> pada <code>EXPLAIN ANALYZE</code>.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Mencari 1 baris berdasarkan PK menggunakan <code>Index Scan</code> memakan 4 buffer hit. Mencari 5.000 baris acak dengan <code>Index Scan</code> dapat memakan ~4.500 buffer hit ke heap, sedangkan <code>Index-Only Scan</code> dengan VM bersih hanya ~30 buffer hit. Latihan: Apa yang menyebabkan <code>Index-Only Scan</code> tetap menunjukkan <code>Heap Fetches: 500</code>? Jawaban: Karena 500 baris tersebut berada di halaman heap yang belum ditandai all-visible oleh <code>VACUUM</code>.</p>
  <h4>Batas Cakupan</h4>
  <p>Syarat pembuatan covering index dan klausa <code>INCLUDE</code> sudah dibahas di Bab 6.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan desain Bab 6 dengan pembacaan simpul rencana eksekusi.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira <code>Index-Only Scan</code> tidak akan pernah menyentuh heap dalam kondisi apa pun.</p>
  <p><strong>Sumber:</strong> PostgreSQL 19 Documentation, Bab 14.1 (Using EXPLAIN) dan Bab 14.2 (Statistics Used by the Planner).</p>
  </details>
  <details>
  <summary><h3>C. Bitmap Index Scan dan Bitmap Heap Scan</h3></summary>
  <p><strong>Catatan:</strong> Mengubah pola baca acak menjadi baca berurutan serta menggabungkan beberapa indeks.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan dua tahap kerja Bitmap Scan beserta fenomena <code>lossy</code>.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Tahap 1 (<code>Bitmap Index Scan</code>): mengumpulkan alamat halaman/baris yang cocok ke dalam peta bit memori.</li>
    <li>Tahap 2 (<code>Bitmap Heap Scan</code>): mengurutkan nomor halaman lalu membaca tiap halaman heap tepat satu kali secara berurutan.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Bitmap Heap Scan: strategi akses dua langkah yang menghindari pembacaan ulang halaman heap yang sama serta mendukung penggabungan <code>BitmapAnd</code> / <code>BitmapOr</code>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Cek apakah <code>Bitmap Heap Scan</code> menampilkan baris <code>exact</code> vs <code>lossy</code>. 2) Jika muncul <code>lossy</code> (karena <code>work_mem</code> penuh), pertimbangkan menaikkan <code>work_mem</code> sesi atau membuat indeks komposit yang lebih selektif.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dua indeks tunggal (<code>idx_kota</code> dan <code>idx_kategori</code>) digabungkan lewat <code>BitmapAnd</code> untuk melayani <code>WHERE kota='X' AND kategori='Y'</code>. Tanpa perlu indeks komposit, kedua daftar halaman di-AND-kan di memori. Latihan: Apa arti label <code>Heap Blocks: exact=120 lossy=40</code>? Jawaban: 120 halaman disimpan per baris secara presisi, sedangkan 40 halaman meluap ke tingkat blok sehingga seluruh baris di 40 halaman itu wajib diperiksa ulang (<code>Recheck Cond</code>).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas indeks bitmap fisik permanen gaya Oracle DW.</p>
  <h4>Keterkaitan</h4>
  <p>Sangat berguna ketika dua kondisi <code>OR</code> atau dua indeks terpisah digabungkan.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap <code>Bitmap Heap Scan</code> selalu lebih lambat daripada <code>Index Scan</code> pada rentang ratusan baris acak.</p>
  <p><strong>Sumber:</strong> PostgreSQL 19 Documentation, Bab 14.1 (Using EXPLAIN) dan Bab 14.2 (Statistics Used by the Planner).</p>
  </details>
  <details>
  <summary><h3>D. Indeks Scan untuk Memenuhi LIMIT dengan Cepat</h3></summary>
  <p><strong>Catatan:</strong> Memanfaatkan penghentian dini (early stop) tanpa membaca seluruh baris yang cocok.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan mengapa <code>ORDER BY tgl DESC LIMIT 10</code> sangat cepat memakai indeks terurut.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Jika baris sudah keluar terurut dari daun B-tree, simpul <code>Limit</code> langsung menghentikan pemindaian setelah 10 baris pertama.</li>
    <li>Bahaya jebakan: bila ada filter tambahan langka, planner dapat keliru memakai indeks urut lalu memindai jutaan baris sebelum menemukan 10 baris yang cocok.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Early termination (short-circuit scan): penghentian eksekusi simpul pemindaian segera setelah kuota baris <code>LIMIT</code> terpenuhi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Pastikan kolom filter kesetaraan digabung dengan kolom urut dalam satu indeks komposit. 2) Waspadai bila <code>LIMIT</code> tampak lambat akibat membuang jutaan baris tidak cocok saat menyusuri indeks <code>ORDER BY</code>.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Kueri <code>WHERE status='langka' ORDER BY id DESC LIMIT 10</code> hanya memakai indeks <code>(id)</code>. Karena status <code>'langka'</code> hanya muncul 1 kali tiap 100.000 baris, mesin harus memindai 1.000.000 baris mundur dari ID terbaru sebelum terkumpul 10 baris. Solusinya: buat indeks <code>(status, id DESC)</code>. Latihan: Berapa baris yang dibaca dengan indeks <code>(status, id DESC)</code> untuk <code>LIMIT 10</code>? Jawaban: Tepat 10 baris yang cocok.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas sintaks <code>OFFSET/LIMIT</code> dasar (Buku 01).</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan aturan ESR Bab 5B dengan simpul <code>Limit</code> pada <code>EXPLAIN</code>.</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya mengindeks kolom <code>ORDER BY</code> sambil mengabaikan filter <code>WHERE</code> pada kueri <code>LIMIT</code>.</p>
  <p><strong>Sumber:</strong> Markus Winand (2012), SQL Performance Explained, Bab 3 & Bab 5. PostgreSQL 19 Documentation, Bab 14.1 (Using EXPLAIN) dan Bab 14.2 (Statistics Used by the Planner).</p>
  </details>
  <details>
  <summary><h3>E. Memahami Biaya Recheck Cond dan Filter Post-Scan</h3></summary>
  <p><strong>Catatan:</strong> Membedakan kondisi yang diselesaikan oleh indeks dari yang dibuang setelah membaca tabel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membaca <code>Index Cond</code>, <code>Recheck Cond</code>, dan <code>Filter</code> pada output <code>EXPLAIN</code>.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li><code>Index Cond</code>: predikat yang langsung mempersempit lompatan B-tree.</li>
    <li><code>Filter</code>: predikat tambahan yang baru dievaluasi setelah baris diambil; jika membuang banyak baris, indeks kurang lengkap.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p><code>Index Cond</code> vs <code>Filter</code>: pembedaan antara penyaringan murah di dalam struktur indeks dan penyaringan susulan pada baris hasil baca.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Periksa jumlah baris <code>Rows Removed by Filter</code>. 2) Jika sangat besar dibanding baris hasil akhir, tambahkan kolom filter tersebut ke dalam indeks komposit yang ada.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sebuah <code>Index Scan</code> menampilkan <code>Index Cond: (tenant_id = 5)</code>, mengembalikan 50.000 baris dari indeks, lalu <code>Filter: (status = 'gagal')</code> membuang <code>Rows Removed by Filter: 49.980</code> sehingga hanya tersisa 20 baris. Menambah <code>status</code> menjadi indeks <code>(tenant_id, status)</code> mengeliminasi 49.980 pembuangan. Latihan: Berapa persen efisiensi sebelum perubahan? Jawaban: <code>20 / 50.000 = 0,04%</code> (99,96% terbuang).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas filter agregasi <code>HAVING</code> (Buku 01).</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi alat diagnostik langsung saat menyempurnakan indeks komposit Bab 5.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira munculnya kata <code>Index Scan</code> otomatis berarti seluruh klausa <code>WHERE</code> ditangani optimal oleh indeks.</p>
  <p><strong>Sumber:</strong> PostgreSQL 19 Documentation, Bab 14.1 (Using EXPLAIN) dan Bab 14.2 (Statistics Used by the Planner).</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Algoritma Join pada Rencana Eksekusi: Nested Loop, Hash, Merge</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan cara fisik RDBMS menggabungkan dua himpunan baris beserta kompleksitas dan pemakaian memorinya.</p>
  <details>
  <summary><h3>A. Nested Loop Join: Efisiensi untuk Dataset Kecil Berindeks</h3></summary>
  <p><strong>Catatan:</strong> Mengetahui kapan dua perulangan bersarang menjadi strategi join tercepat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung biaya Nested Loop dengan dan tanpa indeks pada tabel dalam.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Optimal bila hasil filter tabel luar (outer) sangat kecil (misal 10-500 baris) dan tabel dalam (inner) berindeks pada kunci join.</li>
    <li>Menjadi bencana performa (kuadratik O(N×M)) bila estimasi meleset dan ternyata outer berisi puluhan ribu baris.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Nested Loop Join: algoritma yang memindai tiap baris tabel luar lalu mencari pasangan yang cocok di tabel dalam.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Pastikan <code>actual rows</code> tabel luar benar-benar kecil. 2) Pastikan tabel dalam memakai <code>Index Scan</code> (bukan <code>Seq Scan</code>) dengan <code>loops</code> wajar.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Outer menghasilkan 50 baris, inner adalah PK 1.000.000 baris (tinggi B-tree = 3). Total akses pohon ~<code>50 × 3 = 150</code> langkah (sangat cepat). Jika ternyata estimasi meleset dan outer berisi 50.000 baris, terjadi <code>50.000 × 3 = 150.000</code> pencarian berulang sehingga <code>Hash Join</code> jauh lebih unggul. Latihan: Mengapa <code>Nested Loop</code> tanpa indeks pada tabel dalam berukuran besar sangat lambat? Jawaban: Karena seluruh tabel dalam dipindai ulang sebanyak jumlah baris tabel luar (<code>N × M</code>).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas sintaks <code>INNER/LEFT/FULL JOIN</code> (Buku 01).</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan pembacaan faktor <code>loops</code> dari Bab 11C.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan kueri lambat adalah salah desain tabel padahal masalahnya adalah <code>Nested Loop</code> yang salah estimasi baris outer.</p>
  <p><strong>Sumber:</strong> Silberschatz, Korth, dan Sudarshan (2020), Database System Concepts, edisi ke-7, Bab 15.5 (Join Operation). PostgreSQL 19 Documentation, Bab 14 (Performance Tips) dan Bab 19.7 (Query Planning).</p>
  </details>
  <details>
  <summary><h3>B. Hash Join: Pembangunan Hash Table dan Batches Spill</h3></summary>
  <p><strong>Catatan:</strong> Menggabungkan dua dataset besar tidak terurut dalam kompleksitas linear O(N+M).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menafsirkan metrik <code>Buckets</code>, <code>Batches</code>, dan <code>Memory Usage</code> pada simpul Hash Join.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Tahap Build: memasukkan sisi lebih kecil ke hash table di memori (<code>work_mem</code>).</li>
    <li>Tahap Probe: memindai sisi lebih besar dan mencocokkan kunci di hash table dalam O(1) rata-rata; <code>Batches &gt; 1</code> menandakan spill ke disk.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Hash Join: algoritma join kesetaraan (equi-join) yang membangun tabel hash memori dari satu tabel lalu memindai tabel pasangannya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Periksa keluaran <code>EXPLAIN ANALYZE</code> pada baris <code>Hash</code>. 2) Jika <code>Batches: 1</code>, seluruh hash table muat di RAM. 3) Jika <code>Batches &gt; 1</code>, naikkan <code>work_mem</code> sesi atau kurangi kolom yang dipilih sebelum join.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Simpul menampilkan <code>Buckets: 65536 Batches: 1 Memory Usage: 4800kB</code> (muat penuh di RAM). Jika <code>work_mem</code> hanya 4 MB (4.096 KB), mesin memecahnya menjadi <code>Batches: 2</code> atau <code>4</code> sehingga menulis dan membaca ulang file sementara ke disk. Latihan: Dapatkah <code>Hash Join</code> dipakai untuk kondisi non-kesetaraan seperti <code>a.tgl BETWEEN b.mulai AND b.selesai</code>? Jawaban: Tidak, <code>Hash Join</code> hanya mendukung operator kesetaraan (<code>=</code>).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas algoritma hashing kriptografis.</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan pembahasan tuning <code>work_mem</code> pada Bab 16.</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih <code>SELECT *</code> dari tabel lebar sebelum <code>Hash Join</code> sehingga ukuran baris (<code>width</code>) membengkak dan memicu <code>Batches &gt; 1</code>.</p>
  <p><strong>Sumber:</strong> PostgreSQL 19 Documentation, Bab 14 (Performance Tips) dan Bab 19.7 (Query Planning). PostgresAI Documentation, Query Tuning & work_mem Spill Guide.</p>
  </details>
  <details>
  <summary><h3>C. Merge Join (Sort-Merge Join) pada Data Terurut</h3></summary>
  <p><strong>Catatan:</strong> Memanfaatkan urutan indeks atau pengurutan untuk join linear yang stabil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menilai kapan Merge Join unggul atas Hash Join pada dataset raksasa.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Bekerja dengan menyusuri dua aliran data terurut sekaligus seperti ritsleting (O(N+M) bila sudah terurut).</li>
    <li>Efisien untuk tabel sangat besar ketika hash table tidak akan muat di RAM atau ketika hasil akhir memang butuh <code>ORDER BY</code> kunci join.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Merge Join: algoritma join kesetaraan yang memajukan dua pointer pada kedua sisi yang telah diurutkan berdasarkan kolom join.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Periksa apakah kedua sisi sudah keluar terurut dari <code>Index Scan</code> (bebas simpul <code>Sort</code>). 2) Jika keduanya harus disortir terlebih dahulu, bandingkan total biaya terhadap <code>Hash Join</code>.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dua tabel masing-masing 5.000.000 baris sudah memiliki indeks pada kolom kunci join <code>id_transaksi</code>. <code>Merge Join</code> menggabungkan keduanya hanya dengan memajukan dua pointer satu kali (10.000.000 langkah perbandingan linear) tanpa membangun hash table raksasa di RAM. Latihan: Apa prasyarat wajib agar <code>Merge Join</code> berjalan tanpa menambahkan simpul <code>Sort</code>? Jawaban: Kedua masukan harus sudah terurut berdasarkan kunci join yang sama.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pengurutan eksternal k-way merge secara algoritmis penuh.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan desain indeks terurut Bab 5D ke operator join.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira <code>Merge Join</code> selalu lebih cepat daripada <code>Hash Join</code> meskipun kedua sisi belum terindeks.</p>
  <p><strong>Sumber:</strong> Silberschatz, Korth, dan Sudarshan (2020), Database System Concepts, edisi ke-7, Bab 15.5 (Join Operation).</p>
  </details>
  <details>
  <summary><h3>D. Perbandingan Tiga Algoritma Join dan Pengaruh Ukuran Tabel</h3></summary>
  <p><strong>Catatan:</strong> Matriks keputusan pemilihan operator join berdasarkan ukuran dan ketersediaan indeks.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mencocokkan karakteristik dua dataset dengan algoritma join paling ideal.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kecil × Besar (berindeks) -> Nested Loop; Besar × Besar (tak terurut, <code>=</code>) -> Hash Join; Besar × Besar (terurut) -> Merge Join.</li>
    <li>Kondisi join non-kesetaraan (<code>&lt;, &gt;, BETWEEN</code>) umumnya hanya bisa memakai Nested Loop.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Matriks join: ringkasan pilihan fisik CBO berdasarkan selektivitas, keberadaan indeks, memori <code>work_mem</code>, dan operator perbandingan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Identifikasi operator join (<code>=</code> vs rentang). 2) Cek ukuran masing-masing sisi setelah filter lokal diterapkan. 3) Verifikasi pada <code>EXPLAIN ANALYZE</code> apakah pilihan planner sudah sepadan dengan baris aktual.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Menggabungkan 20 baris filter hari ini ke tabel produk 2.000.000 baris ber-PK paling efisien memakai <code>Nested Loop</code>. Menggabungkan 500.000 pesanan ke 200.000 pelanggan tak terurut paling efisien memakai <code>Hash Join</code>. Latihan: Algoritma join mana yang tetap bekerja untuk <code>ON a.skor &gt; b.batas</code>? Jawaban: Nested Loop Join.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas join terdistribusi shuffle pada big data/Spark.</p>
  <h4>Keterkaitan</h4>
  <p>Merangkum Bab 13A-C untuk diterapkan saat mendiagnosis rencana lambat Bab 19.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengubah konfigurasi global <code>enable_hashjoin = off</code> atau <code>enable_nestloop = off</code> secara permanen di produksi.</p>
  <p><strong>Sumber:</strong> PostgreSQL 19 Documentation, Bab 14 (Performance Tips) dan Bab 19.7 (Query Planning).</p>
  </details>
  <details>
  <summary><h3>E. Urutan Join (Join Ordering) dan Bahaya Ledakan Baris Antara</h3></summary>
  <p><strong>Catatan:</strong> Memahami mengapa urutan penyaringan sebelum join menentukan biaya seluruh rencana.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengidentifikasi simpul join perantara yang menghasilkan baris jauh lebih besar daripada hasil akhir.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perkalian kardinalitas (fan-out) ketika dua relasi satu-ke-banyak di-join sebelum disaring.</li>
    <li>Batas <code>join_collapse_limit</code> (default 8 di PostgreSQL) saat jumlah tabel dalam satu kueri sangat besar.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Intermediate result explosion: kondisi ketika hasil antara satu tahap join berjumlah jutaan baris padahal keluaran akhir hanya ratusan baris.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Inspeksi kolom <code>rows</code> di setiap tingkat pohon <code>EXPLAIN</code> dari bawah ke atas. 2) Jika satu join menggandakan baris drastis (misal 1.000 -> 500.000), terapkan filter lokal atau agregasi lebih awal.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Join A (100 baris) × B (100.000 baris) tanpa filter menghasilkan jutaan baris sementara, lalu disaring C menjadi 50 baris. Memfilter B lebih dulu menjadi 50 baris memangkas beban join menjadi hanya <code>100 × 50</code> perbandingan kandidat. Latihan: Pada PostgreSQL, apa default jumlah tabel tempat planner mencoba menyusun ulang seluruh urutan join secara penuh? Jawaban: <code>8</code> tabel (parameter <code>join_collapse_limit</code>).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas penulisan ulang CTE/subkueri SQL secara sintaksis penuh (Buku 01).</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan kualitas statistik Bab 10 dengan kestabilan rencana kueri kompleks.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggabungkan 12 tabel sekaligus dalam satu kueri tanpa memeriksa apakah planner melewatkan urutan join optimal akibat batas collapse.</p>
  <p><strong>Sumber:</strong> PostgreSQL 19 Documentation, Bab 14 (Performance Tips) dan Bab 19.7 (Query Planning).</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Stabilitas Rencana Eksekusi, Prepared Statement, dan Parameter Sniffing</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas mengapa satu kueri yang sama kadang cepat dan kadang tiba-tiba melambat.</p>
  <details>
  <summary><h3>A. Generic Plan vs Custom Plan pada Prepared Statement</h3></summary>
  <p><strong>Catatan:</strong> Memahami perilaku cache rencana eksekusi di PostgreSQL 12+.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan <code>custom plan</code> (disesuaikan nilai parameter) dari <code>generic plan</code> (tanpa nilai konkret).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pada PostgreSQL, 5 eksekusi pertama prepared statement memakai custom plan; mulai eksekusi ke-6 planner mempertimbangkan generic plan jika estimasi biayanya tidak lebih mahal.</li>
    <li>Kelebihan: hemat waktu planning CPU. Risiko: generic plan bisa buruk bagi data miring (skewed).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p><code>plan_cache_mode</code>: parameter PostgreSQL (<code>auto</code>, <code>force_generic_plan</code>, <code>force_custom_plan</code>) yang mengatur strategi caching rencana kueri berparameter.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Pantau kueri berparameter yang latensinya mendadak melonjak setelah 5 kali eksekusi. 2) Bandingkan <code>EXPLAIN</code> dengan literal spesifik vs parameter. 3) Gunakan <code>force_custom_plan</code> hanya untuk kueri miring yang terdampak.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Kueri <code>WHERE status = $1</code> berjalan 2 ms pada 5 kali pertama (status <code>'gagal'</code>, 0,1% tabel). Pada eksekusi ke-6, generic plan memakai asumsi rata-rata 33% tabel sehingga beralih ke <code>Seq Scan</code> 400 ms (melambat <code>200×</code>). Latihan: Setelah berapa kali eksekusi custom plan PostgreSQL mulai mengevaluasi generic plan secara default? Jawaban: 5 kali eksekusi.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas cara menulis kueri berparameter untuk keamanan injeksi (Buku 02 Bab 18A).</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan daftar MCV Bab 10B dengan variasi performa runtime.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira <code>force_generic_plan</code> selalu membuat semua kueri lebih cepat hanya karena memotong 0,5 ms waktu planning.</p>
  <p><strong>Sumber:</strong> PostgreSQL 19 Documentation, Bab 14 (Performance Tips) dan Bab 19.7 (Query Planning).</p>
  </details>
  <details>
  <summary><h3>B. Parameter Sniffing pada SQL Server dan Solusinya</h3></summary>
  <p><strong>Catatan:</strong> Mengenali jebakan rencana ter-cache yang dikunci oleh nilai parameter eksekusi pertama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan gejala dan mitigasi parameter sniffing di SQL Server.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>SQL Server mengkompilasi rencana eksekusi menggunakan nilai parameter panggilan pertama lalu menyimpannya di plan cache.</li>
    <li>Jika panggilan pertama memakai nilai langka (hasil 1 baris), rencana <code>Nested Loop</code> tersimpan dan hancur saat dipanggil nilai populer (100.000 baris).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Parameter sniffing: perilaku SQL Server yang mengoptimalkan rencana kueri untuk nilai parameter eksekusi pertama dan memakainya ulang bagi semua nilai berikutnya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Deteksi kueri dengan variansi latensi ekstrem antar nilai parameter. 2) Pertimbangkan <code>OPTION (OPTIMIZE FOR UNKNOWN)</code>, <code>RECOMPILE</code> (hati-hati CPU), atau pemisahan jalur kueri untuk data miring.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Stored procedure dipanggil pertama kali untuk pelanggan kecil (3 pesanan) -> cache menyimpan Nested Loop (5 ms). Panggilan ke-2 untuk pelanggan korporat besar (250.000 pesanan) memakai rencana yang sama sehingga melonjak ke 18 detik. Latihan: Apa konsekuensi menyisipkan <code>OPTION (RECOMPILE)</code> pada kueri yang dipanggil 5.000 kali/detik? Jawaban: Lonjakan beban CPU akibat kompilasi ulang rencana ribuan kali setiap detik.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas manajemen Query Store penuh di luar konsep identifikasi regresi.</p>
  <h4>Keterkaitan</h4>
  <p>Menyandingkan konsep PostgreSQL (14A) dengan SQL Server.</p>
  <h4>Kesalahan umum</h4>
  <p>Memasang <code>OPTION (RECOMPILE)</code> di setiap kueri tanpa mengukur biaya CPU kompilasinya.</p>
  <p><strong>Sumber:</strong> Microsoft Learn, SQL Server Query Processing Architecture Guide (Parameter Sniffing &amp; Query Hints OPTION RECOMPILE).</p>
  </details>
  <details>
  <summary><h3>C. Mengukur Rasio Planning Time vs Execution Time</h3></summary>
  <p><strong>Catatan:</strong> Mengetahui kapan waktu habis untuk merencanakan kueri alih-alih mengeksekusinya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menginterpretasikan dua baris penutup <code>EXPLAIN ANALYZE</code>.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kueri OLTP sederhana seharusnya memiliki execution time <1-5 ms; jika planning time 4 ms, perencanaan memakan porsi besar.</li>
    <li>Skema tabel yang dipartisi menjadi ratusan/ribuan partisi dapat menaikkan planning time drastis.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Planning time: waktu yang dihabiskan planner untuk memvalidasi, memilih indeks, dan menentukan urutan join sebelum baris pertama dieksekusi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Cek rasio <code>Planning Time / (Planning + Execution Time)</code>. 2) Bila planning time mendominasi pada kueri berpartisi, periksa jumlah partisi dan efektivitas partition pruning saat planning. 3) Gunakan prepared statement bila sesuai.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Output menunjukkan <code>Planning Time: 12.4 ms</code> dan <code>Execution Time: 0.4 ms</code>. Artinya <code>12,4 / 12,8 = 96,9%</code> total waktu kueri habis hanya di tahap perencanaan (biasanya akibat terlalu banyak indeks atau ratusan partisi). Latihan: Kapan planning time sebesar 15 ms tidak menjadi masalah? Jawaban: Pada kueri analitik berat yang execution time-nya mencapai 10.000 ms (hanya 0,15% total waktu).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pengaturan memori internal catalog cache.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan dampak over-indexing Bab 1C terhadap waktu perencanaan.</p>
  <h4>Kesalahan umum</h4>
  <p>Menambah ratusan partisi harian tanpa memeriksa dampaknya pada lonjakan planning time kueri OLTP.</p>
  <p><strong>Sumber:</strong> PostgreSQL 19 Documentation, Bab 14 (Performance Tips) dan Bab 19.7 (Query Planning).</p>
  </details>
  <details>
  <summary><h3>D. Regresi Rencana Setelah Pembaruan Data atau Versi Mesin</h3></summary>
  <p><strong>Catatan:</strong> Mendeteksi dan memulihkan kueri yang mendadak melambat setelah rilis atau pertumbuhan data.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun langkah isolasi penyebab regresi rencana kueri.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perubahan jumlah baris melewati ambang impas <code>Nested Loop</code> vs <code>Hash Join</code>.</li>
    <li>Pentingnya menyimpan arsip baseline <code>EXPLAIN (ANALYZE, BUFFERS)</code> untuk kueri-kueri kritis.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Plan flip: pergantian mendadak rencana eksekusi dari satu strategi ke strategi lain akibat perubahan kecil statistik atau volume data.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Bandingkan output <code>EXPLAIN</code> sebelum dan sesudah regresi. 2) Jalankan <code>ANALYZE</code> bila statistik tertinggal. 3) Periksa apakah terjadi perubahan distribusi data, parameter memori, atau versi RDBMS.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Saat tabel tumbuh dari 80.000 menjadi 120.000 baris (+50%), estimasi melewati ambang sehingga kueri berpindah dari <code>Index Scan</code> ke <code>Seq Scan</code> yang tiba-tiba melambatkan latensi p95 dari 8 ms ke 95 ms. Latihan: Langkah diagnostik pertama yang paling aman saat terjadi plan flip pasca-bulk-load adalah? Jawaban: Menjalankan <code>ANALYZE</code> pada tabel terkait dan membandingkan ulang <code>EXPLAIN ANALYZE</code>.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas alat pemantauan eksternal berbasis eBPF.</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan pembaca pada strategi penulisan ulang kueri Bab 15.</p>
  <h4>Kesalahan umum</h4>
  <p>Langsung me-restart server produksi saat terjadi plan flip tanpa menyimpan bukti rencana yang bermasalah.</p>
  <p><strong>Sumber:</strong> PostgreSQL 19 Documentation, Bab 14 (Performance Tips) dan Bab 19.7 (Query Planning).</p>
  </details>
  <details>
  <summary><h3>E. Bahaya Plan Hints Berlebihan dan Pendekatan Alternatif</h3></summary>
  <p><strong>Catatan:</strong> Memahami mengapa memaksa rencana secara keras menyulitkan perawatan jangka panjang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengutamakan perbaikan statistik, indeks, dan penulisan ulang kueri dibanding query hints.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Query hints (misal <code>FORCE INDEX</code> di MySQL) mengunci rencana hari ini sehingga gagal beradaptasi ketika ukuran tabel naik 10×.</li>
    <li>Alternatif lebih sehat: perbaiki sargability, tambah indeks tepat, atau perbarui extended statistics.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Optimizer hint: direktif eksplisit yang memaksa planner memakai indeks atau strategi join tertentu tanpa mempedulikan estimasi biayanya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Coba perbaikan statistik (<code>ANALYZE</code> / <code>CREATE STATISTICS</code>). 2) Coba perbaikan indeks atau sargability. 3) Gunakan hint hanya sebagai perbaikan darurat sementara disertai tiket pembersihan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pengembang memasang <code>FORCE INDEX (idx_status)</code> saat status <code>'pending'</code> hanya 1% tabel. Setahun kemudian terjadi lonjakan antrean sehingga <code>'pending'</code> menjadi 65% tabel; hint memaksa <code>Index Scan</code> yang kini 8× lebih lambat daripada <code>Seq Scan</code>. Latihan: Apa urutan solusi yang dianjurkan sebelum memakai query hint? Jawaban: Statistik -&gt; indeks -&gt; penulisan ulang kueri (sargability) -&gt; hint hanya sebagai langkah darurat.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas ekstensi pihak ketiga seperti <code>pg_hint_plan</code> secara detail.</p>
  <h4>Keterkaitan</h4>
  <p>Menjembatani stabilitas planner menuju bab sargability (Bab 15).</p>
  <h4>Kesalahan umum</h4>
  <p>Menanam <code>FORCE INDEX</code> di banyak kueri ORM sebagai jalan pintas tanpa memperbaiki akar masalah statistik.</p>
  <p><strong>Sumber:</strong> MySQL 8.4 Reference Manual, Bab 10.8 (Understanding the Query Execution Plan). Markus Winand (2012), SQL Performance Explained, Bab 2 (Where Clause & Sargability) & Bab 6 (Fetching Data).</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Sargability dan Penulisan Ulang Kueri agar Ramah Indeks</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas teknik mengubah predikat SQL agar tetap dapat dievaluasi langsung melalui pencarian B-tree.</p>
  <details>
  <summary><h3>A. Aturan Dasar Sargability: Bebaskan Kolom Terindeks dari Fungsi</h3></summary>
  <p><strong>Catatan:</strong> Menulis ulang ekspresi tanggal dan matematika agar sisi kiri bersih.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengubah predikat non-sargable seperti <code>YEAR(tgl) = 2026</code> menjadi rentang sargable.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Sargable (Search ARGument ABLE): predikat yang memungkinkan mesin memanfaatkan indeks seek/range.</li>
    <li>Memindahkan operasi aritmetika atau fungsi dari kolom terindeks ke sisi konstanta/parameter.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Non-sargable predicate: kondisi <code>WHERE</code> yang membungkus kolom terindeks di dalam fungsi atau ekspresi sehingga memaksa evaluasi per baris penuh.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Identifikasi kolom terindeks yang berada di dalam fungsi. 2) Ubah menjadi batas rentang setengah-terbuka: <code>tgl &gt;= '2026-01-01' AND tgl &lt; '2027-01-01'</code>. 3) Verifikasi munculnya <code>Index Cond</code> pada <code>EXPLAIN</code>.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Predikat <code>EXTRACT(YEAR FROM dibuat_pada) = 2026</code> memindai 5.000.000 baris karena hasil fungsi tidak tersimpan di B-tree. Mengubahnya menjadi <code>dibuat_pada &gt;= '2026-01-01' AND dibuat_pada &lt; '2027-01-01'</code> langsung memanfaatkan indeks (memindai hanya baris tahun 2026 saja). Latihan: Ubah <code>WHERE harga * 1.1 &gt; 110000</code> menjadi bentuk sargable. Jawaban: <code>WHERE harga &gt; 100000</code> (bagi konstanta sisi kanan dengan 1,1).</p>
  <h4>Batas Cakupan</h4>
  <p>Alternatif memakai expression index sudah dibahas di Bab 7C.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan B-tree pencarian rentang Bab 2C ke penulisan predikat.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai <code>BETWEEN '2026-01-01' AND '2026-12-31'</code> pada kolom <code>TIMESTAMPTZ</code> yang justru memotong transaksi pukul 00:01-23:59 pada 31 Desember.</p>
  <p><strong>Sumber:</strong> Markus Winand (2012), SQL Performance Explained, Bab 2 (Where Clause & Sargability) & Bab 6 (Fetching Data).</p>
  </details>
  <details>
  <summary><h3>B. Menghindari Operator OR Lintas Kolom dengan UNION ALL</h3></summary>
  <p><strong>Catatan:</strong> Mengoptimalkan kondisi OR pada dua kolom terindeks berbeda.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membandingkan <code>BitmapOr</code> otomatis dengan pemecahan <code>UNION ALL</code> (hati-hati duplikasi).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li><code>WHERE a = 1 OR b = 2</code> sering membuat planner memilih <code>Seq Scan</code> atau penggabungan dua bitmap yang mahal.</li>
    <li>Pecah menjadi dua cabang sargable digabung <code>UNION ALL</code> (dengan pengecualian <code>AND a &lt;&gt; 1</code> di cabang ke-2 agar bebas duplikat).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>OR-to-UNION rewrite: transformasi predikat disjungsi lintas kolom menjadi dua pencarian indeks independen.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Cek apakah planner sudah memakai <code>BitmapOr</code> secara cepat. 2) Jika tetap jatuh ke <code>Seq Scan</code> lambat, tulis ulang dengan <code>UNION ALL</code> dan saring irisan agar baris yang memenuhi keduanya tidak muncul dua kali.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Kueri mencari <code>pengirim_id = 10 OR penerima_id = 10</code> pada tabel 10.000.000 pesan. Dengan <code>UNION ALL</code> yang memakai indeks <code>(pengirim_id)</code> dan <code>(penerima_id)</code>, cabang 1 mengambil 40 baris dan cabang 2 mengambil 35 baris (total 75 baris tanpa duplikat jika cabang 2 menambah <code>AND pengirim_id &lt;&gt; 10</code>). Latihan: Mengapa memakai <code>UNION</code> biasa (tanpa <code>ALL</code>) lebih berat daripada <code>UNION ALL</code> + pengecualian? Jawaban: Karena <code>UNION</code> memaksa tahap pengurutan/hashing deduplikasi seluruh hasil gabungan.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas sintaks dasar operasi himpunan <code>UNION</code> (Buku 01).</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi pemahaman <code>BitmapOr</code> pada Bab 12C.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengganti <code>OR</code> menjadi <code>UNION ALL</code> tanpa mengecualikan baris yang cocok di kedua cabang sehingga menampilkan baris ganda.</p>
  <p><strong>Sumber:</strong> Markus Winand (2012), SQL Performance Explained, Bab 2 (Where Clause & Sargability) & Bab 6 (Fetching Data).</p>
  </details>
  <details>
  <summary><h3>C. Mengoptimalkan Pola LIKE, Trigram, dan Pencarian Tengah</h3></summary>
  <p><strong>Catatan:</strong> Mengetahui batasan B-tree terhadap wildcard di depan dan alternatifnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan solusi untuk <code>LIKE 'abc%'</code> dibanding <code>LIKE '%abc%'</code>.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Wildcard di akhir (<code>'abc%'</code>) tetap sargable pada B-tree (dengan <code>text_pattern_ops</code> jika non-C locale di PostgreSQL).</li>
    <li>Wildcard di awal (<code>'%abc%'</code>) tidak dapat memakai B-tree standar; gunakan indeks GIN trigram (<code>pg_trgm</code>) atau mesin pencari teks penuh.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p><code>pg_trgm</code>: ekstensi PostgreSQL yang memecah string menjadi urutan 3 karakter (trigram) sehingga dapat diindeks dengan GIN/GiST untuk pencarian substring bebas.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Jika kebutuhan hanya awalan, gunakan B-tree anchored prefix. 2) Jika butuh pencarian tengah <code>'%kata%'</code> pada skala menengah, pertimbangkan <code>GIN (kolom gin_trgm_ops)</code>. 3) Untuk pencarian dokumen kaya fitur berskala masif, pertimbangkan Elasticsearch.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Kata <code>'buku'</code> dipecah oleh trigram menjadi rangkaian potongan 3 karakter (dengan padding spasi). Mencari <code>'%uku%'</code> dapat langsung memanfaatkan indeks GIN trigram tanpa memindai seluruh 2.000.000 baris teks. Latihan: Dapatkah B-tree standar mempercepat <code>WHERE email LIKE '%@gmail.com'</code>? Jawaban: Tidak (kecuali Anda mengindeks ekspresi terbalik <code>REVERSE(email)</code> dan mencari <code>'moc.liamg@%'</code>).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas fitur pencarian semantik atau Elasticsearch secara mendalam (Buku 11).</p>
  <h4>Keterkaitan</h4>
  <p>Memperluas diskusi prefix B-tree Bab 2C.</p>
  <h4>Kesalahan umum</h4>
  <p>Membuat indeks B-tree biasa pada kolom nama dengan harapan mempercepat pencarian autocomplete <code>LIKE '%kata%'</code>.</p>
  <p><strong>Sumber:</strong> Markus Winand (2012), SQL Performance Explained, Bab 2 (Where Clause & Sargability) & Bab 6 (Fetching Data). PostgreSQL 19 Documentation, Bab 11.7 (Indexes on Expressions), 11.8 (Partial Indexes), dan CREATE INDEX CONCURRENTLY.</p>
  </details>
  <details>
  <summary><h3>D. Menghindari Jebakan NOT IN dan Evaluasi Anti-Join</h3></summary>
  <p><strong>Catatan:</strong> Mempercepat pengecekan ketiadaan baris dan menghindari pemindaian ulang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membandingkan performa <code>NOT IN</code>, <code>NOT EXISTS</code>, dan <code>LEFT JOIN ... IS NULL</code>.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kehadiran satu saja nilai <code>NULL</code> di subkueri <code>NOT IN</code> bukan hanya merusak logika (0 baris keluar), tetapi juga membatasi planner untuk memakai <code>Hash Anti Join</code> optimal.</li>
    <li><code>NOT EXISTS</code> lebih aman terhadap <code>NULL</code> dan mudah dipetakan ke <code>Anti Join</code>.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Anti Join: operator rencana eksekusi yang hanya meneruskan baris tabel kiri yang tidak memiliki pasangan cocok di tabel kanan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Ganti <code>NOT IN (subkueri nullable)</code> menjadi <code>NOT EXISTS</code>. 2) Periksa pada <code>EXPLAIN</code> apakah muncul simpul <code>Hash Anti Join</code> atau <code>Nested Loop Anti Join</code>.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Tabel pelanggan 100.000 baris mencari yang belum pernah transaksi. Dengan <code>NOT EXISTS</code> dan indeks pada <code>pesanan(id_pelanggan)</code>, PostgreSQL memilih <code>Hash Anti Join</code> linear sekali jalan. Latihan: Apa syarat agar <code>Anti Join</code> tidak menjadi lambat saat memakai <code>Nested Loop</code>? Jawaban: Kolom kunci penghubung pada tabel kanan harus berindeks.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan semantik tiga nilai <code>NOT IN</code> sudah dijelaskan di Buku 01.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan teori join plan Bab 13 ke optimasi subkueri.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai <code>NOT IN</code> pada kolom yang nullable lalu heran hasilnya kosong dan rencananya lambat.</p>
  <p><strong>Sumber:</strong> PostgreSQL 19 Documentation, Bab 14 (Performance Tips) dan Bab 19.7 (Query Planning).</p>
  </details>
  <details>
  <summary><h3>E. Menghindari SELECT * dan Mengurangi Lebar Baris (width)</h3></summary>
  <p><strong>Catatan:</strong> Mempercepat pemindahan data jaringan, RAM sort, dan membuka peluang covering index.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung penghematan memori dan I/O dari memilih hanya kolom yang dibutuhkan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li><code>SELECT *</code> menarik kolom teks lebar/JSONB yang memaksa pembengkakan buffer <code>Sort</code>/<code>Hash</code> serta mencegah <code>Index-Only Scan</code>.</li>
    <li>Memilih 3 kolom kecil dibanding 25 kolom lebar menurunkan <code>width</code> drastis di rencana eksekusi.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Row width (<code>width</code>): perkiraan ukuran rata-rata satu baris keluaran dalam bita pada pohon rencana <code>EXPLAIN</code>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Sebutkan hanya kolom yang benar-benar digunakan aplikasi. 2) Perhatikan angka <code>width</code> pada simpul <code>Sort</code> dan <code>Hash</code> di <code>EXPLAIN</code>. 3) Verifikasi apakah pengurangan kolom memungkinkan <code>Index-Only Scan</code>.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Mengurutkan 100.000 baris dengan <code>SELECT *</code> (<code>width = 600</code> bita) membutuhkan sekitar <code>60 MB</code> buffer sort (meluap ke disk jika <code>work_mem = 16 MB</code>). Menggantinya dengan <code>SELECT id, tgl, total</code> (<code>width = 24</code> bita) hanya membutuhkan <code>2,4 MB</code> (hemat 96% memori sort dan muat penuh di RAM). Latihan: Sebutkan 2 manfaat sekaligus dari menghindari <code>SELECT *</code>. Jawaban: Memangkas pemakaian RAM <code>Sort/Hash</code> serta memungkinkan pemakaian <code>Index-Only Scan</code>.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas desain payload JSON API di lapisan aplikasi.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan Bab 6 (Covering Index) dan Bab 16 (Memory Spill).</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan <code>SELECT *</code> pada tabel besar yang memuat kolom <code>TEXT</code>/<code>BYTEA</code> panjang hanya untuk menampilkan 3 kolom di layar.</p>
  <p><strong>Sumber:</strong> Markus Winand (2012), SQL Performance Explained, Bab 2 (Where Clause & Sargability) & Bab 6 (Fetching Data). PostgreSQL 19 Documentation, Bab 14 (Performance Tips) dan Bab 19.7 (Query Planning).</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Pengurutan (Sort), Hashing, dan Penyetelan Memori Kueri</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas cara mencegah peluapan operasi Sort/Hash ke disk sementara melalui indeks dan tuning memori.</p>
  <details>
  <summary><h3>A. Metode Sort: quicksort, top-N heapsort, dan external merge</h3></summary>
  <p><strong>Catatan:</strong> Membaca cara kerja simpul Sort di EXPLAIN ANALYZE.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan pengurutan cepat di RAM dari external merge spill di disk.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li><code>top-N heapsort</code>: sangat efisien untuk <code>ORDER BY ... LIMIT N</code> kecil karena hanya menyimpan N kandidat di RAM.</li>
    <li><code>external merge Disk</code>: terjadi bila dataset melebihi <code>work_mem</code> sehingga menulis file sementara.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Sort spill: kondisi ketika operasi pengurutan menulis blok sementara ke disk karena kapasitas RAM <code>work_mem</code> tidak mencukupi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Cek baris <code>Sort Method: ... Memory/Disk: ...kB</code> pada <code>EXPLAIN ANALYZE</code>. 2) Jika muncul <code>Disk</code>, pertimbangkan indeks berurutan atau menaikkan <code>work_mem</code> khusus transaksi tersebut.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: <code>Sort Method: external merge Disk: 24576kB</code> menandakan 24 MB data harus disortir di disk sementara. Jika <code>LIMIT 20</code> dipakai dan muat di RAM, metodenya berubah menjadi <code>top-N heapsort Memory: 27kB</code>. Latihan: Mengapa <code>top-N heapsort</code> untuk <code>LIMIT 10</code> pada 1.000.000 baris jauh lebih hemat RAM daripada <code>quicksort</code>? Jawaban: Karena hanya menahan 10 elemen di heap memori alih-alih seluruh 1.000.000 baris.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas implementasi algoritma pengurutan di bahasa pemrograman aplikasi.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan indeks terurut Bab 5D dengan metrik <code>temp written</code> Bab 11D.</p>
  <h4>Kesalahan umum</h4>
  <p>Menaikkan <code>work_mem</code> global terlalu tinggi sehingga server mengalami Out-of-Memory saat puluhan koneksi berjalan paralel.</p>
  <p><strong>Sumber:</strong> PostgreSQL 19 Documentation, Bab 14 (Performance Tips), Bab 15 (Parallel Query), dan Bab 19 (Server Config). PostgresAI Documentation, work_mem & shared_buffers Tuning Guide.</p>
  </details>
  <details>
  <summary><h3>B. Menghitung Batas Aman work_mem dan hash_mem_multiplier</h3></summary>
  <p><strong>Catatan:</strong> Menyetel memori per-operator tanpa memicu kehabisan RAM server.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengestimasi konsumsi RAM puncak berdasarkan jumlah koneksi aktif dan simpul paralel.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Satu kueri kompleks dapat mengalokasikan <code>work_mem</code> beberapa kali (tiap simpul <code>Sort</code> atau <code>Hash</code> memakai jatah sendiri).</li>
    <li>Di PostgreSQL 13+, simpul hash mendapat batas <code>work_mem × hash_mem_multiplier</code> (default 2,0).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p><code>work_mem</code>: batas maksimum RAM per satu operasi sort atau hash di dalam satu kueri sebelum meluap ke disk sementara.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Hitung anggaran aman: <code>work_mem_maks ≈ (RAM_tersedia_untuk_kueri) / (koneksi_aktif_maks × rata_rata_operator_berat)</code>. 2) Setel <code>SET LOCAL work_mem = '64MB';</code> hanya untuk sesi kueri laporan tertentu.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Server menyisakan 4 GB (4.096 MB) untuk memori kueri, dengan puncak 50 koneksi serentak masing-masing rata-rata 2 simpul sort/hash. Batas aman global = <code>4.096 / (50 × 2) ≈ 40,96 MB</code> (dibulatkan aman 32 MB). Latihan: Jika ada 1 simpul <code>Hash</code> dengan <code>work_mem = 32 MB</code> dan <code>hash_mem_multiplier = 2,0</code>, berapa batas RAM simpul hash tersebut? Jawaban: <code>32 × 2,0 = 64 MB</code>.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas penyetelan memori JVM/Node pada lapisan aplikasi.</p>
  <h4>Keterkaitan</h4>
  <p>Menjawab temuan <code>Batches &gt; 1</code> Bab 13B dan <code>external merge</code> Bab 16A.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyetel <code>work_mem = 1GB</code> secara global pada server ber-RAM 16 GB dengan 200 koneksi aplikasi.</p>
  <p><strong>Sumber:</strong> PostgresAI Documentation, work_mem & shared_buffers Tuning Guide.</p>
  </details>
  <details>
  <summary><h3>C. Peran shared_buffers (PostgreSQL) dan InnoDB Buffer Pool (MySQL)</h3></summary>
  <p><strong>Catatan:</strong> Memahami alokasi cache data utama di tingkat instance basis data.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan porsi RAM awal yang proporsional untuk cache halaman data.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Titik awal umum: PostgreSQL <code>shared_buffers ≈ 25%</code> RAM (sisanya memberi ruang OS page cache); MySQL InnoDB <code>innodb_buffer_pool_size ≈ 50-70%</code> RAM pada server dedikasi.</li>
    <li>Dampak cache hit ratio terhadap latensi kueri berulang.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Working set: himpunan halaman tabel dan indeks aktif yang paling sering diakses oleh beban kerja harian.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Bandingkan ukuran indeks aktif + working set terhadap kapasitas buffer pool. 2) Pantau rasio cache hit; bila rendah dan disk baca tinggi, periksa kueri yang memindai tabel besar atau kekurangan RAM.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada server database dedikasi 32 GB RAM, alokasi awal PostgreSQL <code>shared_buffers = 8GB</code> (25%), sedangkan alokasi awal MySQL InnoDB <code>innodb_buffer_pool_size = 20GB</code> (~62,5%). Latihan: Mengapa PostgreSQL umumnya tidak menyetel <code>shared_buffers</code> sebesar 75% RAM? Jawaban: Karena PostgreSQL juga mengandalkan OS page cache untuk buffer baca ganda (double buffering).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas arsitektur NUMA atau huge pages kernel Linux secara mendalam.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan konsep buffer pool Bab 1A dengan tuning tingkat server.</p>
  <h4>Kesalahan umum</h4>
  <p>Menjalankan server produksi ber-RAM 32 GB dengan nilai bawaan pabrik <code>shared_buffers = 128MB</code>.</p>
  <p><strong>Sumber:</strong> PostgresAI Documentation, work_mem & shared_buffers Tuning Guide. MySQL 8.4 Reference Manual, Bab 10.3 (Optimization and Indexes) & InnoDB Buffer Pool.</p>
  </details>
  <details>
  <summary><h3>D. Menghindari Disk Spill pada DISTINCT, GROUP BY, dan HashAggregate</h3></summary>
  <p><strong>Catatan:</strong> Mencegah operasi pengelompokan membebani penyimpanan sementara.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali indikator <code>Disk Usage</code> pada <code>HashAggregate</code> di PostgreSQL 13+.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>PostgreSQL 13+ mendukung spilling <code>HashAggregate</code> ke disk saat RAM tidak cukup (menggantikan keharusan <code>Sort + GroupAggregate</code>).</li>
    <li>Memakai <code>EXPLAIN ANALYZE</code> untuk memeriksa apakah <code>Batches &gt; 1</code> atau <code>Disk Usage &gt; 0</code>.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p><code>HashAggregate</code>: operator pengelompokan/deduplikasi berbasis tabel hash yang tidak memerlukan masukan terurut.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Kurangi kolom yang tidak perlu sebelum <code>GROUP BY</code>. 2) Saring baris dengan <code>WHERE</code> sedini mungkin. 3) Bila pengelompokan berurutan, sediakan indeks komposit yang selaras.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: <code>GROUP BY user_id</code> atas 10.000.000 baris tetapi sebelumnya tidak difilter rentang tanggal sehingga memuat seluruh histori 5 tahun. Menambah filter 30 hari terakhir menurunkan baris masuk menjadi 200.000 (50× lebih kecil) dan muat penuh di RAM tanpa disk spill. Latihan: Indikator apa pada <code>EXPLAIN ANALYZE</code> yang membuktikan <code>HashAggregate</code> meluap ke disk? Jawaban: Munculnya <code>Batches &gt; 1</code> dan nilai <code>Disk Usage</code> lebih besar dari 0 kB.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas sintaks agregasi SQL dasar <code>GROUP BY/HAVING</code> (Buku 01).</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi analisis memori Hash Join Bab 13B.</p>
  <h4>Kesalahan umum</h4>
  <p>Menambahkan <code>DISTINCT</code> sebagai tambalan untuk menyembunyikan duplikasi akibat join yang salah.</p>
  <p><strong>Sumber:</strong> PostgreSQL 19 Documentation, Bab 14 (Performance Tips), Bab 15 (Parallel Query), dan Bab 19 (Server Config).</p>
  </details>
  <details>
  <summary><h3>E. Efek Pengaturan effective_cache_size pada Keputusan Planner</h3></summary>
  <p><strong>Catatan:</strong> Memberi tahu planner seberapa besar perkiraan RAM yang tersedia untuk caching.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan <code>effective_cache_size</code> (petunjuk planner saja) dari <code>shared_buffers</code> (alokasi RAM nyata).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li><code>effective_cache_size</code> tidak mengalokasikan memori fisik apa pun; ia hanya memengaruhi perhitungan biaya <code>Index Scan</code> vs <code>Seq Scan</code>.</li>
    <li>Nilai tipikal: sekitar 50-75% dari total RAM pada server basis data dedikasi.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p><code>effective_cache_size</code>: parameter perkiraan di PostgreSQL tentang gabungan RAM <code>shared_buffers</code> dan OS page cache yang diharapkan menampung data.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Setel <code>effective_cache_size</code> ke ~70% RAM pada server dedikasi (misal 22-24 GB pada server 32 GB). 2) Pastikan tidak mengubahnya secara asal tanpa memantau rencana kueri.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika server 32 GB dibiarkan memakai default 4 GB, planner meremehkan peluang data sudah ada di cache sehingga lebih sering menghindari <code>Index Scan</code>. Menaikkan ke 24 GB tidak memakai RAM tambahan (0 bita dialokasikan), hanya memperbaiki akurasi model biaya planner. Latihan: Apakah menaikkan <code>effective_cache_size</code> menjadi 100 GB pada server 32 GB akan menyebabkan server kehabisan RAM? Jawaban: Tidak langsung (karena hanya angka estimasi), tetapi membuat planner terlalu optimistis sehingga bisa memilih rencana indeks acak yang lambat.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas monitoring memori OS seperti <code>free -h</code> atau <code>vmstat</code>.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi tuning <code>random_page_cost</code> dari Bab 1B.</p>
  <h4>Kesalahan umum</h4>
  <p>Takut menaikkan <code>effective_cache_size</code> karena mengira parameter tersebut benar-benar mengonsumsi RAM fisik.</p>
  <p><strong>Sumber:</strong> PostgreSQL 19 Documentation, Bab 14 (Performance Tips), Bab 15 (Parallel Query), dan Bab 19 (Server Config).</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Paralelisme Kueri, Partition Pruning, dan Skala Besar</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas pemanfaatan banyak inti CPU dan pemangkasan partisi untuk mempercepat kueri analitik besar.</p>
  <details>
  <summary><h3>A. Cara Kerja Parallel Query di PostgreSQL (Leader &amp; Worker)</h3></summary>
  <p><strong>Catatan:</strong> Memahami kapan kueri dipecah ke beberapa proses worker paralel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membaca simpul <code>Gather</code> / <code>Gather Merge</code> beserta <code>Workers Planned</code> dan <code>Workers Launched</code>.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Cocok untuk pemindaian dan agregasi tabel besar (analitik/laporan), bukan kueri OLTP milidetik.</li>
    <li>Jika <code>Workers Launched &lt; Workers Planned</code>, artinya kuota <code>max_parallel_workers</code> sedang penuh dipakai kueri lain.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p><code>Gather</code>: simpul koordinator yang mengumpulkan baris hasil dari pekerja paralel. <code>Gather Merge</code>: varian yang menjaga urutan baris antar pekerja.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Periksa baris <code>Workers Planned: 2 / Workers Launched: 2</code>. 2) Jangan menyalakan paralelisme agresif untuk beban OLTP berkonkurensi tinggi. 3) Evaluasi waktu dinding (wall time) aktual terhadap konsumsi total CPU.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: <code>Parallel Seq Scan</code> memindai 12.000.000 baris dengan 1 leader + 2 worker (3 proses paralel), sehingga masing-masing proses memindai rata-rata ~4.000.000 baris. Total waktu elapsed turun dari 1.800 ms menjadi ~680 ms (percepatan <code>1.800 / 680 ≈ 2,65×</code>). Latihan: Apa arti jika <code>Workers Planned: 4</code> tetapi <code>Workers Launched: 0</code>? Jawaban: Seluruh kueri berjalan serial (hanya leader) karena pool pekerja paralel server sedang habis terpakai.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas komputasi terdistribusi multi-mesin seperti Spark/Trino.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi pembacaan <code>loops</code> pekerja paralel pada Bab 11C.</p>
  <h4>Kesalahan umum</h4>
  <p>Menaikkan <code>max_parallel_workers_per_gather</code> terlalu tinggi pada database OLTP sehingga memicu perebutan CPU.</p>
  <p><strong>Sumber:</strong> PostgreSQL 19 Documentation, Bab 14 (Performance Tips), Bab 15 (Parallel Query), dan Bab 19 (Server Config).</p>
  </details>
  <details>
  <summary><h3>B. Partition Pruning Statis vs Dinamis pada EXPLAIN</h3></summary>
  <p><strong>Catatan:</strong> Memastikan kueri hanya membaca partisi yang relevan dan melewati sisanya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memverifikasi jumlah partisi yang dipindai dan dilewati melalui output <code>EXPLAIN</code>.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Static pruning: dilakukan saat planning time ketika batas filter berupa konstanta literal.</li>
    <li>Dynamic pruning: dilakukan saat execution time untuk nilai parameter atau hasil subquery (muncul label <code>Subplans Removed: N</code>).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Partition pruning: teknik optimizer menghilangkan partisi anak yang rentangnya mustahil memenuhi predikat <code>WHERE</code> kueri.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Pastikan filter <code>WHERE</code> memakai kolom kunci partisi secara sargable (tanpa fungsi pembungkus). 2) Periksa daftar partisi di <code>EXPLAIN</code>; jika seluruh 36 partisi muncul, pruning gagal.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Tabel log memiliki 36 partisi bulanan (total 360 GB). Kueri memfilter 1 bulan spesifik (<code>tgl &gt;= '2026-11-01' AND tgl &lt; '2026-12-01'</code>). Dengan partition pruning, hanya 1 partisi (~10 GB) dipindai (memangkas <code>35 / 36 = 97,2%</code> volume data). Latihan: Mengapa menulis <code>WHERE DATE_TRUNC('month', tgl) = '2026-11-01'</code> menggagalkan partition pruning? Jawaban: Karena fungsi membungkus kolom kunci partisi sehingga planner tidak dapat mencocokkan batas rentang partisi.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas sintaks DDL pembuatan partisi (Buku 02 Bab 4E).</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan sargability Bab 15A dengan skala tabel terpartisi.</p>
  <h4>Kesalahan umum</h4>
  <p>Mempartisi tabel tetapi aplikasi jarang menyertakan kolom kunci partisi di klausa <code>WHERE</code>.</p>
  <p><strong>Sumber:</strong> PostgreSQL 19 Documentation, Bab 14 (Performance Tips), Bab 15 (Parallel Query), dan Bab 19 (Server Config).</p>
  </details>
  <details>
  <summary><h3>C. Indeks Lokal pada Tabel Terpartisi</h3></summary>
  <p><strong>Catatan:</strong> Memahami pembuatan dan pemeliharaan indeks otomatis di seluruh partisi anak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu merancang indeks induk berpartisi dan membuat indeks konkuren per partisi tanpa downtime.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Membuat indeks di tabel induk langsung membuat indeks identik di tiap partisi anak.</li>
    <li>PostgreSQL tidak mendukung <code>CREATE INDEX CONCURRENTLY</code> langsung pada tabel induk berpartisi; gunakan pola buat konkuren di tiap partisi lalu attach.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Local partitioned index: indeks yang terbagi mengikuti batas partisi tabel sehingga penghapusan partisi lama otomatis membuang indeksnya secara instan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Buat indeks konkuren pada tiap partisi anak secara bertahap (atau gunakan <code>ON ONLY induk</code> lalu <code>ATTACH</code>). 2) Saat partisi lama dilepas (<code>DETACH</code>), tidak ada biaya pemeliharaan sisa entri indeks.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Tabel memiliki 12 partisi aktif (masing-masing 20 GB). Membuat indeks baru di luar transaksi per partisi menggunakan <code>CONCURRENTLY</code> lalu menyambungkannya via <code>ALTER INDEX ... ATTACH PARTITION</code> menjaga downtime penulisan tetap 0 detik. Latihan: Apa keuntungan indeks lokal dibanding satu indeks raksasa saat membuang data 1 bulan? Jawaban: Indeks bulan tersebut langsung ikut terhapus instan bersama partisinya tanpa bloat.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas strategi pelepasan arsip partisi (Buku 02 Bab 10D).</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan <code>CREATE INDEX CONCURRENTLY</code> Bab 9A dengan tabel berpartisi.</p>
  <h4>Kesalahan umum</h4>
  <p>Menjalankan <code>CREATE INDEX</code> biasa pada tabel induk berpartisi ratusan GB sehingga memblokir seluruh transaksi tulis.</p>
  <p><strong>Sumber:</strong> PostgreSQL 19 Documentation, Bab 14 (Performance Tips), Bab 15 (Parallel Query), dan Bab 19 (Server Config).</p>
  </details>
  <details>
  <summary><h3>D. Menghindari Over-Partitioning dan Lonjakan Planning Time</h3></summary>
  <p><strong>Catatan:</strong> Menentukan ukuran partisi yang seimbang antara kecepatan pruning dan biaya metadata.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengevaluasi apakah strategi partisi terlalu halus (terlalu banyak partisi kecil).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Terlalu banyak partisi (misal harian selama 5 tahun = 1.825 partisi) memperlambat perencanaan kueri OLTP dan memperbesar katalog memori.</li>
    <li>Panduan praktis: pertahankan jumlah partisi aktif wajar (misal puluhan hingga beberapa ratus) dengan ukuran tiap partisi minimal ratusan MB hingga beberapa GB.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Over-partitioning: pemecahan tabel menjadi terlalu banyak partisi kecil sehingga overhead metadata dan planning time melampaui keuntungan pruning.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Targetkan ukuran per partisi yang proporsional (umumnya 1-20 GB). 2) Pilih interval tahunan/kuartalan/bulanan sesuai laju pertumbuhan data, bukan harian bila data kecil.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Tabel 5 GB yang dipartisi harian selama 2 tahun menghasilkan 730 partisi berukuran rata-rata <code>5.120 / 730 ≈ 7 MB</code> per partisi (terlalu kecil dan membebani planner). Mempartisi per tahun atau tidak mempartisi sama sekali jauh lebih cepat. Latihan: Jika laju pertumbuhan 15 GB/bulan dan retensi 2 tahun, berapa jumlah partisi bulanan yang ideal? Jawaban: <code>24</code> partisi (masing-masing ~15 GB, sangat ideal).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas sharding lintas server fisik.</p>
  <h4>Keterkaitan</h4>
  <p>Menindaklanjuti peringatan lonjakan planning time Bab 14C.</p>
  <h4>Kesalahan umum</h4>
  <p>Mempartisi tabel kecil (<1 GB) karena mengikuti saran umum tanpa menghitung ukuran aktual per partisi.</p>
  <p><strong>Sumber:</strong> PostgreSQL 19 Documentation, Bab 14 (Performance Tips), Bab 15 (Parallel Query), dan Bab 19 (Server Config).</p>
  </details>
  <details>
  <summary><h3>E. Strategi Read Replica untuk Memisahkan Beban OLAP dari OLTP</h3></summary>
  <p><strong>Catatan:</strong> Melindungi indeks dan cache transaksi utama dari pemindaian analitik besar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan alasan pemisahan kueri laporan berat ke read replica.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Satu kueri laporan besar yang memindai 50 GB di node primary dapat menggusur (evict) seluruh working set indeks OLTP dari buffer pool RAM.</li>
    <li>Mengarahkan kueri baca-berat ke read replica memungkinkan indeks khusus laporan di replika bila diperlukan.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Cache pollution (eviction storm): penggusuran halaman working set penting dari buffer pool akibat pemindaian satu kali oleh kueri analitik besar.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Pantau kueri laporan yang memiliki jumlah buffer baca terbesar. 2) Pindahkan kueri baca-berat yang toleran sedikit jeda replikasi ke read replica. 3) Tetap optimalkan kueri tersebut agar tidak memicu lag berlebih.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Server primary memiliki buffer pool 16 GB yang menampung seluruh 10 GB working set OLTP (hit ratio 99,5%). Ketika laporan bulanan memindai 40 GB data lama, hit ratio OLTP sempat anjlok ke 65% dan latensi transaksi melonjak 10×. Memindahkan laporan ke read replica menjaga latensi transaksi primary tetap datar. Latihan: Apa syarat agar suatu kueri aplikasi aman dipindahkan ke read replica? Jawaban: Bersifat baca-saja dan dapat menoleransi sedikit jeda sinkronisasi replikasi (eventual consistency singkat).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas konfigurasi teknis streaming replication atau failover.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi pemahaman cache hit Bab 16C.</p>
  <h4>Kesalahan umum</h4>
  <p>Menjalankan ekspor CSV jutaan baris dan kueri analitik berat di jam sibuk langsung pada node primary OLTP.</p>
  <p><strong>Sumber:</strong> PostgreSQL 19 Documentation, Bab 14 (Performance Tips), Bab 15 (Parallel Query), dan Bab 19 (Server Config).</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Pemantauan Kueri Lambat dan Identifikasi Bottleneck</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas metodologi menemukan kueri paling mahal di produksi memakai metrik terukur.</p>
  <details>
  <summary><h3>A. Pemanfaatan pg_stat_statements untuk Ranking Total Waktu</h3></summary>
  <p><strong>Catatan:</strong> Memprioritaskan kueri berdasarkan total dampak beban, bukan hanya satu kali lambat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengurutkan kueri paling berat berdasarkan <code>total_exec_time</code>, <code>calls</code>, dan <code>shared_blks_read</code>.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kueri 10 ms yang dipanggil 100.000 kali/jam (1.000 detik total) jauh lebih berdampak daripada kueri laporan 5 detik yang dipanggil 1 kali/hari.</li>
    <li>Normalisasi parameter (<code>$1</code>) mengelompokkan semua variasi literal dari pola kueri yang sama.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p><code>pg_stat_statements</code>: ekstensi resmi PostgreSQL yang mencatat statistik eksekusi teragregasi untuk setiap pola kueri yang dinormalisasi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Urutkan berdasarkan <code>total_exec_time DESC</code> untuk menemukan penyedot CPU/I/O terbesar. 2) Periksa <code>mean_exec_time</code> dan <code>calls</code>. 3) Reset statistik setelah rilis perbaikan besar untuk mengukur dampak bersih.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Kueri A berjalan 8 ms × 200.000 panggilan = <code>1.600 detik</code> total; Kueri B berjalan 4.000 ms × 2 panggilan = <code>8 detik</code> total. Mengoptimalkan Kueri A dari 8 ms ke 2 ms menghemat <code>1.200 detik</code> CPU/jam (150× lebih besar dari seluruh waktu Kueri B). Latihan: Kueri mana yang diprioritaskan jika waktu optimasi terbatas? Jawaban: Kueri A karena memiliki dampak akumulatif terbesar pada beban server.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas integrasi dashboard Grafana/Prometheus eksternal.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi pintu masuk pemilihan kueri yang akan dibedah memakai <code>EXPLAIN ANALYZE</code> (Bab 11).</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya memburu kueri tunggal paling lambat di slow query log sambil mengabaikan kueri cepat berfrekuensi masif.</p>
  <p><strong>Sumber:</strong> PostgreSQL 19 Documentation, Bab 27 (Monitoring Database Activity) & Modul F.32 (pg_stat_statements).</p>
  </details>
  <details>
  <summary><h3>B. Slow Query Log dan Pengukuran Persentil (p95 / p99)</h3></summary>
  <p><strong>Catatan:</strong> Menangkap lonjakan latensi ekor panjang tanpa membanjiri disk log.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menetapkan ambang pencatatan kueri lambat yang proporsional (misal 200-500 ms).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbedaan rata-rata (mean) yang dapat menyembunyikan lonjakan ekor p99 akibat lock wait atau disk spill.</li>
    <li>Parameter PostgreSQL <code>log_min_duration_statement</code> dan <code>auto_explain</code> untuk otomatis merekam rencana eksekusi kueri lambat.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p><code>auto_explain</code>: modul resmi PostgreSQL yang secara otomatis mencatat pohon rencana <code>EXPLAIN</code> ke log ketika durasi kueri melewati ambang batas.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Aktifkan <code>log_min_duration_statement</code> (misal 250 ms) sebagai jaring awal. 2) Nyalakan <code>auto_explain</code> dengan <code>log_analyze = false</code> terlebih dahulu agar minim overhead. 3) Analisis pola lonjakan p95/p99.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dari 1.000 eksekusi, 990 selesai dalam 5 ms dan 10 selesai dalam 2.000 ms (lock/spill). Rata-ratanya tampak jinak <code>(990×5 + 10×2000)/1000 = 24,95 ms</code>, namun p99-nya mencapai 2.000 ms (80× lebih buruk dari rata-rata). Latihan: Mengapa menyetel <code>log_min_duration_statement = 0</code> di produksi sibuk berbahaya? Jawaban: Karena mencatat seluruh ribuan kueri/detik ke disk dan memperlambat server drastis.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas konfigurasi rotasi berkas log OS (logrotate).</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi <code>pg_stat_statements</code> (18A) untuk menangkap anomali sesaat.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengukur kesehatan performa hanya dari angka rata-rata (average) tanpa melihat p95 atau p99.</p>
  <p><strong>Sumber:</strong> PostgreSQL 19 Documentation, Bab 27 (Monitoring Database Activity) & Modul F.32 (pg_stat_statements).</p>
  </details>
  <details>
  <summary><h3>C. MySQL Performance Schema dan Slow Query Log</h3></summary>
  <p><strong>Catatan:</strong> Menemukan kueri mahal di ekosistem MySQL 8.4.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menggunakan tabel <code>events_statements_summary_by_digest</code> untuk ranking kueri MySQL.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Konsep <code>DIGEST</code> yang ekuivalen dengan normalisasi kueri pada PostgreSQL.</li>
    <li>Metrik penting: <code>COUNT_STAR</code>, <code>SUM_TIMER_WAIT</code>, <code>SUM_ROWS_EXAMINED</code>, dan <code>SUM_NO_INDEX_USED</code>.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p><code>SUM_NO_INDEX_USED</code>: penghitung berapa kali pola kueri dieksekusi tanpa memanfaatkan indeks di MySQL 8.4.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Periksa kueri dengan rasio <code>SUM_ROWS_EXAMINED / SUM_ROWS_SENT</code> yang sangat tinggi (indikasi pemindaian sia-sia). 2) Gunakan <code>EXPLAIN ANALYZE</code> untuk menginspeksi rencana kueri teratas.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Kueri memeriksa rata-rata 80.000 baris tetapi hanya mengirim 20 baris kembali (rasio <code>80.000 / 20 = 4.000:1</code>). Ini sinyal kuat kueri kekurangan indeks komposit atau memakai predikat non-sargable. Latihan: Kolom apa di Performance Schema yang menunjukkan jumlah eksekusi tanpa indeks? Jawaban: <code>SUM_NO_INDEX_USED</code>.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas penyetelan instrumen memori Performance Schema tingkat lanjut.</p>
  <h4>Keterkaitan</h4>
  <p>Menyandingkan alat pantau MySQL 8.4 dengan PostgreSQL (18A).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengaktifkan seluruh instrumen consumer Performance Schema tanpa memantau overhead RAM/CPU.</p>
  <p><strong>Sumber:</strong> MySQL 8.4 Reference Manual, Bab 10.3 (Optimization and Indexes) & Performance Schema.</p>
  </details>
  <details>
  <summary><h3>D. Metodologi Tuning Sistematis: Ukur, Hipotesis, Ubah Satu Hal, Verifikasi</h3></summary>
  <p><strong>Catatan:</strong> Menghindari perubahan acak yang tidak terukur saat menangani kueri lambat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjalankan siklus iterasi optimasi berbasis bukti.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Aturan emas: ubah tepat satu variabel (1 indeks, 1 rewrite, atau 1 parameter) per iterasi pengujian.</li>
    <li>Catat selisih <code>Buffers</code>, <code>Execution Time</code>, dan dampak pada penulisan sebelum naik produksi.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Optimization feedback loop: disiplin eksperimen terkontrol yang menuntut bukti angka sebelum dan sesudah perubahan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Rekam baseline (<code>EXPLAIN (ANALYZE, BUFFERS)</code>). 2) Susun hipotesis akar masalah. 3) Terapkan satu perubahan di staging dengan data representatif. 4) Bandingkan metrik; batalkan bila perbaikan tidak signifikan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Hipotesis awal menyatakan indeks <code>(status)</code> akan mempercepat kueri 10×. Uji menunjukkan latensi turun hanya dari 220 ms ke 210 ms (-4,5%) karena <code>status = 'aktif'</code> meliputi 75% tabel. Perubahan dibatalkan dan diganti indeks komposit parsial yang memangkas latensi ke 3 ms (-98,6%). Latihan: Mengapa tidak boleh mengubah 3 indeks sekaligus dalam satu pengujian? Jawaban: Karena kita tidak akan tahu perubahan mana yang benar-benar membantu atau justru merugikan.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas orkestrasi load testing eksternal seperti k6 atau JMeter.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi kerangka kerja seluruh studi kasus optimasi Bab 19.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencoba banyak tweak parameter dan indeks sekaligus di produksi tanpa baseline awal.</p>
  <p><strong>Sumber:</strong> PostgreSQL 19 Documentation, Bab 14 (Performance Tips).</p>
  </details>
  <details>
  <summary><h3>E. Memvalidasi Dampak Samping Optimasi pada Beban Tulis</h3></summary>
  <p><strong>Catatan:</strong> Memastikan penambahan indeks tidak memperlambat endpoint transaksi utama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menilai trade-off baca vs tulis secara kuantitatif setelah menambah indeks baru.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pantau latensi <code>INSERT/UPDATE/DELETE</code>, ukuran disk, dan rasio HOT update setelah indeks baru aktif.</li>
    <li>Pastikan indeks baru tidak memakan ruang RAM buffer pool secara tidak proporsional.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Regression check: pengujian pasca-optimasi untuk memastikan perbaikan satu kueri baca tidak merusak metrik tulis atau kueri lain.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Catat latensi tulis sebelum menambah indeks. 2) Pasang indeks via <code>CONCURRENTLY</code>. 3) Pantau latensi tulis dan pemakaian I/O selama puncak beban berikutnya. 4) Siapkan rencana rollback (<code>DROP INDEX CONCURRENTLY</code>).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Menambah 1 covering index lebar memangkas 1 kueri laporan dari 2 detik ke 100 ms (hemat 1,9 detik × 10 panggilan/jam = 19 detik/jam), tetapi mematikan HOT update dan memperlambat 50.000 <code>UPDATE/jam</code> masing-masing 1 ms (+50 detik/jam). Secara bersih sistem justru merugi <code>50 - 19 = 31 detik/jam</code>. Latihan: Apa tindakan tepat dalam skenario rugi bersih tersebut? Jawaban: Hapus covering index tersebut dan pindahkan laporan ke read replica atau jadwalkan ulang.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pengujian regresi otomatis di CI/CD.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup siklus pemantauan dengan kembali ke prinsip dasar Bab 1C.</p>
  <h4>Kesalahan umum</h4>
  <p>Merayakan percepatan 1 kueri laporan tanpa menyadari seluruh endpoint tulis melambat dua kali lipat.</p>
  <p><strong>Sumber:</strong> Markus Winand (2012), SQL Performance Explained, Bab 1-6.</p>
  </details>
</details>

<details>
<summary><h2>Bab 19: Studi Kasus Optimasi Kueri dan Arsitektur Indeks Produksi</h2></summary>
<p><strong>Catatan:</strong> Bab penutup ini membedah lima skenario optimasi dunia nyata dari diagnosis hingga verifikasi akhir.</p>
  <details>
  <summary><h3>A. Studi Kasus 1: Memangkas Dasbor Multi-Tenant dari 4 Detik ke 5 ms</h3></summary>
  <p><strong>Catatan:</strong> Menggabungkan indeks komposit ESR dan pengurangan filter terbuang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu merancang indeks multi-tenant untuk daftar pesanan terbaru per penyewa.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Masalah awal: indeks terpisah <code>(tenant_id)</code> dan <code>(created_at)</code> memicu <code>Rows Removed by Filter</code> masif dan <code>Sort</code>.</li>
    <li>Solusi: satu indeks komposit <code>(tenant_id, status, created_at DESC)</code> selaras pola ESR.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Tenant-scoped ESR index: indeks komposit yang selalu menempatkan <code>tenant_id</code> di posisi pertama diikuti filter kesetaraan lalu urutan waktu.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Periksa rencana awal (<code>Bitmap Heap Scan</code> + <code>Sort</code>). 2) Rancang <code>CREATE INDEX CONCURRENTLY idx_pesanan_tenant_status_tgl ON pesanan (tenant_id, status, created_at DESC);</code>. 3) Verifikasi hilangnya simpul <code>Sort</code> pada <code>EXPLAIN</code>.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada 20.000.000 baris pesanan, kueri <code>LIMIT 20</code> awalnya membaca 18.000 buffer (4.100 ms) lalu membuang 98% baris. Dengan indeks komposit ESR baru, kueri hanya membaca 20 entri berurutan di daun indeks (~25 buffer hit, 5 ms; percepatan <code>4.100 / 5 = 820×</code>). Latihan: Mengapa kolom <code>tenant_id</code> diletakkan di depan <code>created_at DESC</code>? Jawaban: Karena <code>tenant_id</code> adalah predikat kesetaraan (<code>=</code>) yang langsung memisahkan ruang data penyewa.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas isolasi keamanan multi-tenant memakai FK komposit (Buku 02 Bab 19D).</p>
  <h4>Keterkaitan</h4>
  <p>Mengintegrasikan Bab 5B (ESR), Bab 11 (<code>EXPLAIN BUFFERS</code>), dan Bab 12D (<code>LIMIT</code>).</p>
  <h4>Kesalahan umum</h4>
  <p>Menaruh <code>created_at</code> di paling kiri untuk aplikasi SaaS multi-tenant sehingga harus menyaring tenant lain saat membaca.</p>
  <p><strong>Sumber:</strong> Markus Winand (2012), SQL Performance Explained, Bab 1-6.</p>
  </details>
  <details>
  <summary><h3>B. Studi Kasus 2: Menyelamatkan Kueri Pencarian Pelanggan dan Sargability</h3></summary>
  <p><strong>Catatan:</strong> Mengganti predikat fungsi yang merusak indeks pada tabel jutaan pengguna.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memperbaiki <code>LOWER(email)</code> dan <code>EXTRACT(YEAR ...)</code> menggunakan penulisan ulang atau expression index.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Mengidentifikasi dua masalah umum sekaligus: fungsi membungkus kolom email dan fungsi tahun membungkus tanggal daftar.</li>
    <li>Memakai expression index <code>(LOWER(email))</code> untuk email dan rentang setengah-terbuka untuk tanggal.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Dual sargability fix: kombinasi perbaikan penulisan predikat SQL dan pembuatan indeks fungsional bila fungsi tidak dapat dihindari.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Ubah filter tanggal menjadi <code>&gt;= '2026-01-01' AND &lt; '2027-01-01'</code>. 2) Tambah indeks <code>(LOWER(email))</code> bila pencocokan tak peka huruf besar-kecil tetap diperlukan. 3) Jalankan <code>ANALYZE</code>.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Kueri pada 4.000.000 pengguna turun dari <code>Seq Scan</code> 650 ms (64.000 buffer) menjadi <code>Index Scan</code> 0,8 ms (4 buffer; hemat <code>(64.000 - 4) / 64.000 = 99,99%</code> buffer). Latihan: Apakah predikat <code>tgl_daftar BETWEEN '2026-01-01' AND '2026-12-31'</code> aman untuk tipe <code>TIMESTAMPTZ</code>? Jawaban: Tidak, gunakan batas atas eksklusif <code>&lt; '2027-01-01'</code>.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pencarian substring bebas <code>'%kata%'</code> berbasis Elasticsearch (Buku 11).</p>
  <h4>Keterkaitan</h4>
  <p>Menggabungkan Bab 7C (Expression Index) dan Bab 15A (Sargability).</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis indeks fungsional tetapi tidak menyeragamkan ekspresi di dalam ORM aplikasi.</p>
  <p><strong>Sumber:</strong> PostgreSQL 19 Documentation, Bab 14 (Performance Tips).</p>
  </details>
  <details>
  <summary><h3>C. Studi Kasus 3: Mengatasi Ledakan Disk Spill pada Laporan Tahunan</h3></summary>
  <p><strong>Catatan:</strong> Menghilangkan file sementara dengan membuang SELECT * dan menyetel work_mem sesi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menelusuri <code>external merge Disk</code> dan <code>Hash Batches &gt; 1</code> lalu memulihkannya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Rencana awal menarik 30 kolom lebar (<code>width = 480</code>) sehingga memicu disk spill 180 MB.</li>
    <li>Memilih hanya 4 kolom (<code>width = 32</code>) ditambah <code>SET LOCAL work_mem = '64MB'</code> memindahkan seluruh operasi kembali ke RAM.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Spill elimination: pengurangan jejak memori operasi <code>Sort/Hash</code> melalui pemangkasan lebar baris dan penyesuaian anggaran RAM lokal.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Pangkas kolom yang tidak dipakai di <code>SELECT</code>. 2) Saring baris dengan <code>WHERE</code> sedini mungkin. 3) Verifikasi <code>temp written</code> turun menjadi 0 pada <code>EXPLAIN (ANALYZE, BUFFERS)</code>.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Volume buffer sort turun dari <code>480 / 32 = 15×</code> lebih kecil (dari ~180 MB di disk menjadi ~12 MB di RAM). Waktu eksekusi turun dari 9.500 ms menjadi 420 ms (percepatan <code>22,6×</code>) tanpa mengubah konfigurasi global server. Latihan: Mengapa <code>SET LOCAL work_mem</code> lebih aman daripada <code>ALTER SYSTEM SET work_mem</code>? Jawaban: Karena hanya berlaku untuk transaksi laporan itu saja sehingga tidak membahayakan RAM koneksi OLTP lain.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas ekspor gudang data analitik terpisah.</p>
  <h4>Keterkaitan</h4>
  <p>Menggabungkan Bab 11D (<code>temp written</code>), Bab 15E (<code>width</code>), dan Bab 16B (<code>work_mem</code>).</p>
  <h4>Kesalahan umum</h4>
  <p>Menaikkan RAM global instance server sebelum memangkas kolom <code>SELECT *</code> yang tidak perlu.</p>
  <p><strong>Sumber:</strong> PostgresAI Documentation, work_mem & shared_buffers Tuning Guide.</p>
  </details>
  <details>
  <summary><h3>D. Studi Kasus 4: Pemangkasan Indeks Berlebih pada Tabel Tulis-Berat</h3></summary>
  <p><strong>Catatan:</strong> Mempercepat throughput INSERT harian dengan menghapus indeks redundan dan tidak terpakai.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu melakukan konsolidasi indeks pada tabel event atau transaksi padat.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Tabel memiliki 14 indeks (4 redundan prefix, 3 unused 90 hari, 1 INVALID gagal konkuren).</li>
    <li>Memangkas dari 14 menjadi 6 indeks sehat tanpa mengorbankan satu pun kueri produksi.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Index consolidation: proses menggabungkan dan memangkas indeks tumpang tindih untuk menekan write amplification dan membebaskan buffer pool.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Audit dengan katalog statistik (primary + replika). 2) Hapus indeks <code>INVALID</code>, redundan prefix, dan unused non-unik via <code>DROP INDEX CONCURRENTLY</code>. 3) Ukur ulang throughput tulis dan ruang disk.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Satu <code>INSERT</code> awalnya menyentuh <code>1 + 14 = 15</code> struktur fisik. Setelah dipangkas menjadi 6 indeks (<code>1 + 6 = 7</code> struktur), operasi tulis struktur turun <code>(15 - 7) / 15 = 53,3%</code> dan ruang disk indeks berkurang 9,4 GB. Latihan: Indeks mana dari 14 indeks awal yang paling wajib dihapus segera karena sama sekali tidak memberi manfaat baca? Jawaban: 1 indeks <code>INVALID</code> yang gagal dibuat secara konkuren.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas arsitektur penulisan cepat NoSQL LSM-tree seperti Cassandra (Buku 09).</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan Bab 1C (write amplification), Bab 5E (redundansi), dan Bab 9B (unused audit).</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpan indeks lama bertahun-tahun hanya karena takut menghapusnya meski statistik menunjukkan 0 pembacaan.</p>
  <p><strong>Sumber:</strong> PostgreSQL 19 Documentation, Bab 27 (Monitoring Database Activity) & Modul F.32 (pg_stat_statements).</p>
  </details>
  <details>
  <summary><h3>E. Daftar Periksa Optimasi Indeks dan Kueri Siap Produksi</h3></summary>
  <p><strong>Catatan:</strong> Rangkuman menyeluruh untuk memastikan setiap perubahan performa terukur, aman, dan berkelanjutan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjalankan tinjauan akhir terhadap desain indeks dan rencana eksekusi kueri kritis.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Verifikasi indeks (PK ringkas, FK terindeks di PostgreSQL, aturan ESR, tidak ada redundan/INVALID, <code>CONCURRENTLY</code> di produksi).</li>
    <li>Verifikasi rencana eksekusi (sargability, estimasi <code>rows</code> vs aktual &lt;10×, <code>temp written = 0</code>, rasio buffer masuk akal).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Query Tuning Readiness Checklist: standar verifikasi teknis sebelum menutup tiket optimasi kueri di produksi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Rekam baseline dan bukti hasil <code>EXPLAIN (ANALYZE, BUFFERS)</code>. 2) Pastikan dampak tulis terpantau aman. 3) Periksa apakah ruang lingkup masalah memang berada di indeks/kueri relasional (bukan ranah transaksi ACID atau NoSQL).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dari 8 kriteria audit performa, 7 terpenuhi dan 1 gagal (FK di tabel anak 8.000.000 baris belum diindeks). Menambahkan indeks FK via <code>CONCURRENTLY</code> menaikkan kepatuhan dari <code>7/8 = 87,5%</code> menjadi <code>8/8 = 100%</code>. Latihan: Mengapa buku ini tidak membahas transaksi ACID, normalisasi/ERD, atau NoSQL secara rinci? Jawaban: Karena topik tersebut dicakup terpisah di Buku 04 (transaksi/ACID), Buku 05 (normalisasi/ERD), Buku 06 (view/trigger/procedure), dan rumpun Basis Data NoSQL (Buku 07–12).</p>
  <h4>Batas Cakupan</h4>
  <p>Penutup buku yang menegaskan batas tegas terhadap Buku 01-02, 04-06, dan rumpun NoSQL (Buku 07-12).</p>
  <h4>Keterkaitan</h4>
  <p>Merangkum seluruh alur kerja Buku 03 dari Bab 1 sampai Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Menutup tiket optimasi hanya karena kueri terasa cepat di laptop lokal yang hanya berisi 100 baris data uji.</p>
  <p><strong>Sumber:</strong> PostgreSQL 19 Documentation, Bab 14 (Performance Tips). Markus Winand (2012), SQL Performance Explained, Bab 1-6.</p>
  </details>
</details>
