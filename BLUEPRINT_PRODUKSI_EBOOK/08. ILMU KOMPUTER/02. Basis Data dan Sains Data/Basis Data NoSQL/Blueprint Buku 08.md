<h1>Redis: In-Memory Cache dan Data Structure</h1>

<p><strong>Identitas Buku:</strong> Bidang 08. ILMU KOMPUTER | Cabang Basis Data dan Sains Data | Rumpun Basis Data NoSQL | Buku 08.</p>
<p><strong>Batas Cakupan:</strong> Redis (struktur data: String, Bitmap, Hash, List, Set, Sorted Set/ZSET, HyperLogLog, Geospatial, Filter Probabilistik, dan Streams; pola caching, TTL, serta pencegahan Cache Stampede/Penetration/Avalanche; manajemen memori, eviksi LRU/LFU, dan fragmentasi jemalloc; pipelining, transaksi MULTI/EXEC/WATCH, skrip Lua, dan Redis Functions; Pub/Sub klasik dan Sharded Pub/Sub; persistensi RDB, AOF, dan Multi-Part AOF; replikasi PSYNC2, High Availability Sentinel, dan skalabilitas horizontal Redis Cluster; keamanan ACL/TLS/UU PDP serta observabilitas INFO/SLOWLOG/Hot-Key; studi kasus e-commerce dan fintech Indonesia). TIDAK membahas basis data relasional dan SQL (Buku 01-06), basis data dokumen MongoDB (Buku 07), maupun basis data kolom lebar Cassandra, graf Neo4j, mesin pencari Elasticsearch, dan basis data vektor (Buku 09-12).</p>

<h2>Daftar Bab Buku 08</h2>
<ul>
  <li>Bab 1: Peta Redis dalam Ekosistem Basis Data dan Memori Utama</li>
  <li>Bab 2: Anatomi Kunci, Ruang Nama, dan Struktur Data String serta Bitmap</li>
  <li>Bab 3: Struktur Data Hash dan Optimasi Enkoding Memori</li>
  <li>Bab 4: Struktur Data List, Set, dan Antrean Ringan</li>
  <li>Bab 5: Sorted Set (ZSET), Skip List, dan Papan Peringkat Real-Time</li>
  <li>Bab 6: Struktur Data Probabilistik dan Geospasial</li>
  <li>Bab 7: Pola Caching, TTL, dan Pencegahan Cache Stampede</li>
  <li>Bab 8: Manajemen Memori, Fragmentasi, dan Kebijakan Eviksi</li>
  <li>Bab 9: Pipelining, Transaksi MULTI/EXEC, dan Optimistic Locking</li>
  <li>Bab 10: Skrip Lua, Redis Functions, dan Eksekusi Atomik Sisi Server</li>
  <li>Bab 11: Pub/Sub Klasik dan Komunikasi Real-Time Tanpa Persistensi</li>
  <li>Bab 12: Redis Streams dan Pemrosesan Event Terdistribusi</li>
  <li>Bab 13: Persistensi RDB (Snapshot) dan Mekanisme Copy-on-Write</li>
  <li>Bab 14: Persistensi AOF, Multi-Part AOF, dan Strategi Hibrida</li>
  <li>Bab 15: Replikasi Master-Replica dan Sinkronisasi PSYNC2</li>
  <li>Bab 16: High Availability dengan Redis Sentinel</li>
  <li>Bab 17: Redis Cluster: Hash Slots, Gossip Protocol, dan Skalabilitas Horizontal</li>
  <li>Bab 18: Keamanan, ACL, Enkripsi TLS, dan Isolasi Jaringan</li>
  <li>Bab 19: Observabilitas, Manajemen Hot-Key, dan Studi Kasus Ekosistem Digital Indonesia</li>
</ul>

<details>
<summary><h2>Bab 1: Peta Redis dalam Ekosistem Basis Data dan Memori Utama</h2></summary>
<p><strong>Catatan:</strong> Bab ini memosisikan Redis sebagai penyimpan struktur data in-memory berlatensi sub-milidetik di dalam rumpun Basis Data NoSQL, membedakannya dari basis data relasional maupun mesin NoSQL berbasis disk, serta menguraikan arsitektur event loop dan protokol RESP.</p>
<details>
<summary><h3>A. Kedudukan Redis di antara Basis Data Relasional dan NoSQL Lainnya</h3></summary>
<p><strong>Catatan:</strong> Fokus: Kedudukan Redis di antara Basis Data Relasional dan NoSQL Lainnya.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu memetakan peran arsitektural Redis sebagai cache, message broker ringan, dan penyimpan state cepat dibanding basis data relasional dan NoSQL lain.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Perbedaan model data in-memory pada Redis terhadap RDBMS berbasis disk</li>
<li>Pola polyglot persistence: memadukan PostgreSQL/MySQL dengan Redis</li>
<li>Pemisahan cakupan terhadap MongoDB, Cassandra, Neo4j, Elasticsearch, dan Vector DB</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Redis = Remote Dictionary Server; RAM (Random Access Memory) sebagai media utama; RTT = Round-Trip Time; RDBMS = Relational Database Management System.</p>
<h4>Rumus &amp; prosedur</h4><p>Waktu akses rata-rata: t_total = t_network + t_command_exec + t_serialization. Pada jaringan lokal, latensi Redis ~0,2 sampai 0,8 ms dibanding kueri disk RDBMS 5 sampai 30 ms.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Aplikasi e-commerce melayani 20.000 permintaan/detik untuk harga produk. Dengan cache hit ratio 95% di Redis (0,5 ms), beban baca ke RDBMS turun dari 20.000 menjadi 1.000 kueri/detik. Latihan: Hitung pengurangan latensi rata-rata jika latensi RDBMS 18 ms dan latensi Redis 0,6 ms pada hit ratio 90% (Jawab: Latensi baru = 0,9*0,6 + 0,1*(0,6+18) = 2,4 ms, turun 15,6 ms dari 18 ms).</p>
<h4>Batas Cakupan</h4><p>Membahas posisi arsitektural Redis. Basis data relasional dibahas di Buku 01-06; MongoDB di Buku 07; Cassandra, Neo4j, Elasticsearch, dan Vector DB di Buku 09-12.</p>
<h4>Keterkaitan</h4><p>Prasyarat pengantar seluruh buku; menjadi landasan pemilihan struktur data di Bab 2-6.</p>
<h4>Kesalahan umum</h4><p>Menjadikan Redis sebagai satu-satunya penyimpan primer tanpa perencanaan kapasitas RAM dan strategi persistensi.</p>
  <p><strong>Sumber:</strong> Kleppmann, M. (2017). Designing Data-Intensive Applications (Bab 1 &amp; 3). O'Reilly Media; Sadalage, P. J., &amp; Fowler, M. (2012). NoSQL Distilled. Addison-Wesley.</p>
</details>
<details>
<summary><h3>B. Hierarki Memori, Latensi Akses, dan Keunggulan In-Memory</h3></summary>
<p><strong>Catatan:</strong> Fokus: Hierarki Memori, Latensi Akses, dan Keunggulan In-Memory.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menghitung selisih orde besar antara akses RAM, NVMe SSD, dan jaringan dalam merancang target SLA aplikasi.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Perbandingan latensi L1/L2 cache CPU, DRAM, NVMe SSD, dan HDD</li>
<li>Eliminasi B-Tree page fault dan serialisasi buffer pool disk</li>
<li>Biaya per gigabita RAM dan rasio kompresi data di memori</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>t_DRAM sekitar 100 ns; t_NVMe sekitar 20 sampai 100 us; t_HDD sekitar 5 sampai 10 ms; QPS = Queries Per Second.</p>
<h4>Rumus &amp; prosedur</h4><p>Throughput maksimum satu core tanpa pipelining: QPS_max &lt;= 1 / RTT. Jika RTT = 0,25 ms, maka 1 koneksi serial menghasilkan maks 4.000 QPS meski server sanggup memproses 100.000 ops/detik.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Akses langsung struktur hash di DRAM memerlukan ~100 ns per pointer dereference, sedangkan membaca halaman 4 KB dari NVMe SSD membutuhkan ~50 us (500 kali lebih lambat). Latihan: Jika satu koneksi klien memiliki RTT 0,5 ms, berapa QPS maksimum tanpa pipelining? (Jawab: 1 / 0,0005 = 2.000 QPS).</p>
<h4>Batas Cakupan</h4><p>Fokus pada karakteristik fisik media penyimpanan terhadap kinerja Redis. Optimasi enkoding memori dibahas rinci di Bab 3 dan Bab 8.</p>
<h4>Keterkaitan</h4><p>Memperluas Subbab A; menjadi dasar pemahaman pipelining di Bab 9.</p>
<h4>Kesalahan umum</h4><p>Menyalahkan CPU Redis ketika throughput rendah, padahal bottleneck berada pada RTT jaringan klien yang tidak memakai pipelining.</p>
  <p><strong>Sumber:</strong> Carlson, J. L. (2013). Redis in Action (Bab 1). Manning Publications; Gregg, B. (2020). Systems Performance (2nd ed.). Pearson.</p>
</details>
<details>
<summary><h3>C. Model Eksekusi Single-Threaded Event Loop dan I/O Threads</h3></summary>
<p><strong>Catatan:</strong> Fokus: Model Eksekusi Single-Threaded Event Loop dan I/O Threads.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menjelaskan cara Redis memproses ratusan ribu perintah per detik pada satu thread utama tanpa kunci mutex, serta peran I/O threads sejak Redis 6.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Mekanisme I/O multiplexing (epoll di Linux, kqueue di BSD/macOS)</li>
<li>Alasan bebas race condition pada eksekusi perintah atomik</li>
<li>Arsitektur threaded I/O (io-threads) untuk pembacaan soket dan penulisan balasan</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Event loop: epoll_wait(); io-threads = N (disarankan &lt;= jumlah core fisik, misal 4 pada mesin 8-core); io-threads-do-reads = yes.</p>
<h4>Rumus &amp; prosedur</h4><p>Waktu eksekusi perintah murni: T_cmd = O(1) atau O(log N). Karena dieksekusi berurutan, operasi O(N) berdurasi 50 ms akan memblokir seluruh klien lain selama 50 ms.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Sebuah perintah KEYS * pada 10 juta kunci membutuhkan ~450 ms di thread utama, menyebabkan antrean 45.000 permintaan lain tertahan pada beban 100.000 QPS. Latihan: Jika rata-rata waktu perintah 5 us, berapa kapasitas teoretis 1 thread utama? (Jawab: 200.000 perintah/detik sebelum overhead jaringan).</p>
<h4>Batas Cakupan</h4><p>Membahas concurrency model di dalam satu proses Redis. Pemblokiran oleh skrip Lua dibahas di Bab 10; deteksi slowlog di Bab 19.</p>
<h4>Keterkaitan</h4><p>Melanjutkan Subbab B; prasyarat mutlak untuk Bab 9 (Pipelining) dan Bab 10 (Lua).</p>
<h4>Kesalahan umum</h4><p>Mengira Redis 6+ mengeksekusi perintah secara multi-thread; eksekusi perintah tetap single-threaded dan hanya I/O soket yang diparalelkan.</p>
  <p><strong>Sumber:</strong> Redis Inc. (2024). Redis Latency Monitoring &amp; Threaded I/O Documentation. redis.io/docs.</p>
</details>
<details>
<summary><h3>D. Protokol Komunikasi RESP2 dan RESP3</h3></summary>
<p><strong>Catatan:</strong> Fokus: Protokol Komunikasi RESP2 dan RESP3.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu membaca dan membedakan format kawat RESP2 dan RESP3 yang digunakan klien serta server Redis.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Tipe data wire protocol RESP2: Simple String (+), Error (-), Integer (:), Bulk String ($), Array (*)</li>
<li>Tambahan RESP3: Map (%), Set (~), Boolean (#), Double (,), Null (_)</li>
<li>Dukungan client-side caching berbasis tracking di RESP3</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>CRLF = \r\n (2 byte pemisah baris); format Bulk String: $&lt;panjang&gt;\r\n&lt;data&gt;\r\n; perintah HELLO 3 untuk negosiasi RESP3.</p>
<h4>Rumus &amp; prosedur</h4><p>Overhead protokol RESP2 untuk perintah SET k v: *3\r\n$3\r\nSET\r\n$1\r\nk\r\n$1\r\nv\r\n = 27 byte untuk 5 byte muatan.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Balasan HGETALL pada RESP2 dikirim sebagai Array datar (*4\r\n$2\r\nf1\r\n$2\r\nv1...), sedangkan pada RESP3 dikirim sebagai Map (%2\r\n...) sehingga klien langsung memetakannya ke dictionary. Latihan: Hitung ukuran frame RESP2 untuk perintah GET user:42 (Jawab: *2\r\n$3\r\nGET\r\n$7\r\nuser:42\r\n = 26 byte).</p>
<h4>Batas Cakupan</h4><p>Fokus pada lapisan wire protocol Redis. Implementasi driver bahasa pemrograman tertentu tidak dibahas mendalam.</p>
<h4>Keterkaitan</h4><p>Menjembatani Subbab C ke Bab 2 (operasi kunci) dan Bab 9 (Pipelining).</p>
<h4>Kesalahan umum</h4><p>Mengabaikan overhead byte CRLF dan header RESP saat menghitung kebutuhan bandwidth jaringan pada payload kecil berfrekuensi tinggi.</p>
  <p><strong>Sumber:</strong> Redis Inc. (2024). Redis Serialization Protocol (RESP) Specification. redis.io/docs.</p>
</details>
<details>
<summary><h3>E. Konfigurasi Dasar, Siklus Hidup Koneksi, dan Keamanan Awal</h3></summary>
<p><strong>Catatan:</strong> Fokus: Konfigurasi Dasar, Siklus Hidup Koneksi, dan Keamanan Awal.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menata parameter dasar server Redis (port, bind, timeout, tcp-keepalive) dan batas koneksi klien secara aman.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Parameter redis.conf inti: port 6379, bind, protected-mode, daemonize</li>
<li>Batas maxclients dan kaitannya dengan file descriptor OS (ulimit -n)</li>
<li>Siklus koneksi TCP, tcp-backlog, dan idle client timeout</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>maxclients default = 10000; sistem operasi butuh cadangan ~32 FD untuk berkas internal (ulimit -n &gt;= maxclients + 32).</p>
<h4>Rumus &amp; prosedur</h4><p>Jika aplikasi memakai M worker dengan P koneksi pool per worker, total koneksi N_conn = M * P. Syarat aman: N_conn &lt; 0,8 * maxclients.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Sebuah klaster web memiliki 40 pod aplikasi, masing-masing membuka pool 50 koneksi ke Redis. Total koneksi = 2.000, aman di bawah maxclients 10.000, namun akan gagal jika ulimit -n OS masih default 1.024. Latihan: Hitung ulimit -n minimum untuk maxclients = 15.000 (Jawab: minimal 15.032 file descriptor).</p>
<h4>Batas Cakupan</h4><p>Konfigurasi dasar server tunggal; keamanan ACL dan TLS mendalam dibahas di Bab 18.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 1 dan mempersiapkan pembaca masuk ke Bab 2 mengenai struktur data String dan kunci.</p>
<h4>Kesalahan umum</h4><p>Membuka Redis ke 0.0.0.0 tanpa protected-mode atau kata sandi di jaringan publik, yang rentan terhadap eksploitasi penulisan kunci SSH/crontab.</p>
  <p><strong>Sumber:</strong> Redis Inc. (2024). Redis Configuration &amp; Client Handling. redis.io/docs; Carlson, J. L. (2013). Redis in Action (Bab 1).</p>
</details>
</details>

<details>
<summary><h2>Bab 2: Anatomi Kunci, Ruang Nama, dan Struktur Data String serta Bitmap</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan aturan desain kunci Redis, mekanisme internal Simple Dynamic String (SDS), operasi penghitung atomik, serta pemanfaatan Bitmap untuk kompresi status biner berskala jutaan pengguna.</p>
<details>
<summary><h3>A. Konvensi Penamaan Kunci, Panjang Optimal, dan Ruang Nama</h3></summary>
<p><strong>Catatan:</strong> Fokus: Konvensi Penamaan Kunci, Panjang Optimal, dan Ruang Nama.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu merancang skema kunci hierarkis yang konsisten, mudah diaudit, dan hemat memori di seluruh layanan aplikasi.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Pola pemisah titik dua: layanan:entitas:id:atribut</li>
<li>Dampak panjang nama kunci terhadap konsumsi RAM pada jutaan kunci</li>
<li>Pemisahan logis memakai prefiks vs database bernomor (SELECT 0..15)</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Kunci Redis bertipe biner-aman (binary-safe) hingga 512 MB; panjang kunci praktis disarankan &lt; 64 byte.</p>
<h4>Rumus &amp; prosedur</h4><p>Memori tambahan nama kunci untuk N kunci dengan panjang rata-rata L_k: M_keys ~ N * (L_k + overhead_dict_entry_dan_robj), sekitar N * (L_k + 64) byte.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Memperpendek kunci dari 'ecommerce:production:user_session_token:10029384' (52 byte) menjadi 'sess:10029384' (13 byte) pada 50 juta kunci menghemat sekitar 50 jt * 39 byte = 1,95 GB RAM murni dari string kunci. Latihan: Estimasi penghematan RAM untuk 10 juta kunci jika panjang kunci dipangkas 20 byte (Jawab: ~200 MB di luar alokasi jemalloc).</p>
<h4>Batas Cakupan</h4><p>Fokus pada penamaan kunci di satu instance; hash tag {key} untuk klaster dibahas khusus di Bab 17.</p>
<h4>Keterkaitan</h4><p>Memperdalam Bab 1 ke praktik manajemen ruang kunci; menjadi standar penamaan bagi Bab 3-6.</p>
<h4>Kesalahan umum</h4><p>Menggunakan perintah SELECT 1..15 di aplikasi modern; fitur multiple database tidak didukung di Redis Cluster dan mempersulit isolasi.</p>
  <p><strong>Sumber:</strong> Redis Inc. (2024). Redis Data Types &amp; Keys Overview. redis.io/docs; Carlson, J. L. (2013). Redis in Action (Bab 1-2).</p>
</details>
<details>
<summary><h3>B. Simple Dynamic String (SDS) dan Operasi Atomik Dasar</h3></summary>
<p><strong>Catatan:</strong> Fokus: Simple Dynamic String (SDS) dan Operasi Atomik Dasar.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menjelaskan struktur internal SDS (len, alloc, flags, buf) serta menggunakan operasi String atomik seperti INCR, APPEND, dan SET NX EX.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Perbandingan SDS terhadap C-string berakhiran null (O(1) strlen, binary-safe)</li>
<li>Header sdshdr8, sdshdr16, sdshdr32, dan sdshdr64 untuk penghematan header</li>
<li>Operasi baca-tulis atomik: GET, SET, MGET, MSET, INCR, INCRBYFLOAT</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Kapasitas maksimum nilai String = 512 MB (2^29 byte); kompleksitas GET/SET/INCR = O(1), MGET N kunci = O(N).</p>
<h4>Rumus &amp; prosedur</h4><p>Saat panjang string &lt; 1 MB, SDS menggandakan alokasi (alloc = 2 * len_baru) saat APPEND untuk menghindari realokasi berulang; di atas 1 MB, tumbuh per +1 MB.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Menyimpan integer 64-bit seperti '987654' menggunakan tipe objek OBJ_ENCODING_INT sehingga pointer robj menyimpan angka langsung tanpa alokasi buffer SDS terpisah. Latihan: Berapa panggilan jaringan yang dihemat jika 50 kunci dibaca dengan satu MGET dibanding 50 GET berurutan? (Jawab: 49 RTT jaringan).</p>
<h4>Batas Cakupan</h4><p>Membahas tipe String sebagai unit atomik dasar; tidak membahas penguncian terdistribusi Redlock multi-node secara mendalam.</p>
<h4>Keterkaitan</h4><p>Melanjutkan Subbab A; menjadi dasar untuk kunci terstruktur di Bab 3 dan distributed lock sederhana di Subbab D.</p>
<h4>Kesalahan umum</h4><p>Memakai GET lalu SET di sisi klien untuk menaikkan counter, yang memicu race condition; selalu gunakan INCR atau INCRBY atomik.</p>
  <p><strong>Sumber:</strong> Redis Inc. (2024). Redis Strings &amp; Internal Encodings. redis.io/docs.</p>
</details>
<details>
<summary><h3>C. Pengelolaan Siklus Hidup Kunci: TTL, EXPIRE, dan Kedaluwarsa Aktif-Pasif</h3></summary>
<p><strong>Catatan:</strong> Fokus: Pengelolaan Siklus Hidup Kunci: TTL, EXPIRE, dan Kedaluwarsa Aktif-Pasif.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menerapkan masa hidup kunci (TTL) serta memahami bagaimana Redis membersihkan kunci kedaluwarsa secara pasif dan aktif.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Perintah EXPIRE, PEXPIRE, EXPIREAT, TTL, PTTL, dan PERSIST</li>
<li>Mekanisme Passive Expiration (saat kunci diakses) vs Active Expiration (sampling berkala)</li>
<li>Dampak penyetelan TTL seragam terhadap lonjakan CPU dan cache miss</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>TTL dalam detik (EX) atau milidetik (PX); nilai kembalian TTL: -1 = permanen tanpa TTL, -2 = kunci tidak ada.</p>
<h4>Rumus &amp; prosedur</h4><p>Active expiration menguji sampel 20 kunci acak dengan TTL setiap 100 ms (10 Hz); jika &gt; 25% kedaluwarsa, siklus diulang segera hingga rasio turun.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Jika 1 juta kunci sesi diberi EXPIRE 3600 secara bersamaan pada pukul 00:00, pada 01:00 seluruh kunci kedaluwarsa serentak dan memicu badai kueri ke basis data (cache avalanche). Menambah jitter acak +-300 detik meratakan beban. Latihan: Jika kunci dibuat dengan SET k v EX 120 lalu ditimpa SET k v2 tanpa EX, berapa hasil TTL k? (Jawab: -1, karena SET menimpa menghapus TTL lama).</p>
<h4>Batas Cakupan</h4><p>Fokus pada TTL level kunci di Redis. Kebijakan penghapusan akibat penuhnya RAM (eviction) dibahas terpisah di Bab 8.</p>
<h4>Keterkaitan</h4><p>Menghubungkan Subbab B dengan Bab 7 (Pencegahan Cache Stampede) dan Bab 8 (Eviction).</p>
<h4>Kesalahan umum</h4><p>Mengira SET baru mempertahankan TTL kunci sebelumnya; perintah SET tanpa KEEPTTL otomatis menghapus batas waktu kedaluwarsa.</p>
  <p><strong>Sumber:</strong> Redis Inc. (2024). EXPIRE Command &amp; Expiration Mechanics. redis.io/docs.</p>
</details>
<details>
<summary><h3>D. Pola Counter, Idempotensi, dan Mutex Ringan dengan SET NX EX</h3></summary>
<p><strong>Catatan:</strong> Fokus: Pola Counter, Idempotensi, dan Mutex Ringan dengan SET NX EX.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu mengimplementasikan penghitung real-time, kunci idempotensi transaksi, dan mutex sementara secara atomik pada satu node Redis.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Atomisitas SET resource_key lock_token NX PX ttl_ms</li>
<li>Pelepasan kunci aman menggunakan verifikasi token (mencegah penghapusan kunci milik proses lain)</li>
<li>Pola idempotency key untuk mencegah pembayaran ganda pada API</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>NX = Set only if Not eXists; PX = masa berlaku milidetik; token unik (UUID/ULID) sebagai nilai kunci mutex.</p>
<h4>Rumus &amp; prosedur</h4><p>Pelepasan mutex wajib atomik via Lua: if redis.call('get', KEYS[1]) == ARGV[1] then return redis.call('del', KEYS[1]) else return 0 end.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Layanan pembayaran memeriksa SET idemp:trx_9912 done NX EX 86400 sebelum memotong saldo. Jika klien mengirim ulang permintaan akibat timeout jaringan, Redis mengembalikan nil sehingga pemrosesan ganda dibatalkan. Latihan: Mengapa DEL lock_key langsung tanpa cek token berbahaya? (Jawab: jika proses A melampaui TTL dan kunci diambil proses B, DEL dari A akan menghapus kunci milik B).</p>
<h4>Batas Cakupan</h4><p>Fokus pada mutex single-instance untuk proteksi cache/idempotensi. Konsensus terdistribusi ketat (ZooKeeper/etcd/Raft) berada di luar cakupan buku ini.</p>
<h4>Keterkaitan</h4><p>Menggunakan operasi atomik Subbab B-C; menjadi fondasi mitigasi Cache Stampede di Bab 7.</p>
<h4>Kesalahan umum</h4><p>Menggunakan SETNX diikuti EXPIRE dalam dua perintah terpisah; jika proses klien mati di antara keduanya, kunci terkunci permanen.</p>
  <p><strong>Sumber:</strong> Kleppmann, M. (2017). Designing Data-Intensive Applications (Bab 8). O'Reilly Media; Redis Inc. (2024). Distributed Locks with Redis.</p>
</details>
<details>
<summary><h3>E. Struktur Data Bitmap dan Bitfield untuk Pelacakan Biner Skala Besar</h3></summary>
<p><strong>Catatan:</strong> Fokus: Struktur Data Bitmap dan Bitfield untuk Pelacakan Biner Skala Besar.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu mengompresi data status boolean jutaan pengguna ke dalam Bitmap serta menghitung metrik keaktifan dengan BITCOUNT dan BITOP.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Operasi SETBIT, GETBIT, BITCOUNT, BITPOS, dan BITOP (AND, OR, XOR, NOT)</li>
<li>Pemetaan user_id numerik ke offset bit dalam satu kunci String</li>
<li>Operasi BITFIELD untuk pengemasan counter integer lebar bit kustom (misal u4, u8)</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Ukuran memori maksimum Bitmap (untuk offset 2^32 - 1) = 512 MB; 1 bit per pengguna berarti 8 pengguna per byte.</p>
<h4>Rumus &amp; prosedur</h4><p>Kebutuhan memori untuk N pengguna aktif harian: M_byte = ceil(max_user_id / 8). Untuk 10 juta ID berurutan: 10.000.000 / 8 = 1.250.000 byte (~1,19 MB).</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Mengetahui pengguna yang aktif 2 hari berturut-turut dilakukan lewat BITOP AND active:2d dau:2026-12-14 dau:2026-12-15 lalu BITCOUNT active:2d dalam hitungan milidetik. Latihan: Berapa MB memori satu Bitmap untuk menampung user_id hingga 40 juta? (Jawab: 40.000.000 / 8 / 1024^2 = ~4,77 MB).</p>
<h4>Batas Cakupan</h4><p>Fokus pada Bitmap di atas tipe String; struktur probabilistik HyperLogLog dibahas terpisah di Bab 6.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 2 dengan pemanfaatan bit-level dari String; berlanjut ke Bab 3 untuk objek field-value (Hash).</p>
<h4>Kesalahan umum</h4><p>Memakai user_id acak sangat besar (misal 64-bit UUID atau angka 10^9) langsung sebagai offset SETBIT, yang memaksa Redis mengalokasikan blok memori kosong hingga ratusan MB.</p>
  <p><strong>Sumber:</strong> Redis Inc. (2024). Redis Bitmaps &amp; Bitfields Documentation. redis.io/docs; Carlson, J. L. (2013). Redis in Action (Bab 2).</p>
</details>
</details>

<details>
<summary><h2>Bab 3: Struktur Data Hash dan Optimasi Enkoding Memori</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas pemodelan entitas terstruktur memakai Redis Hash, transisi enkoding internal dari listpack ke hashtable, teknik sharded/bucketed hash untuk menekan jejak RAM, serta fitur kedaluwarsa per-field.</p>
<details>
<summary><h3>A. Pemodelan Objek dengan Redis Hash dan Operasi Field Atomik</h3></summary>
<p><strong>Catatan:</strong> Fokus: Pemodelan Objek dengan Redis Hash dan Operasi Field Atomik.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu memodelkan entitas profil pengguna, keranjang belanja, dan konfigurasi layanan ke dalam Redis Hash serta memanipulasi field secara parsial.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Perintah HSET, HGET, HMGET, HGETALL, HDEL, HINCRBY, dan HINCRBYFLOAT</li>
<li>Keunggulan pembaruan parsial dibanding serialisasi JSON utuh pada tipe String</li>
<li>Penggunaan HSCAN untuk iterasi aman pada Hash berukuran besar</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Kompleksitas HSET/HGET/HDEL = O(1) per field; HGETALL = O(N) dengan N jumlah field; HSCAN = O(1) per pemanggilan kursor.</p>
<h4>Rumus &amp; prosedur</h4><p>Penghematan bandwidth saat ubah 1 field pada objek ukuran S_obj dengan ukuran field S_field: rasio hemat = 1 - (S_field / S_obj).</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Keranjang belanja cart:user:501 menyimpan field prod:88 -&gt; 2 dan prod:91 -&gt; 1. Menambah kuantitas cukup dengan HINCRBY cart:user:501 prod:88 1 tanpa membaca atau menulis ulang seluruh JSON keranjang. Latihan: Jika objek profil JSON berukuran 2 KB dan hanya 1 field status (16 byte) sering berubah, berapa persen lalu lintas Redis yang dihemat per pembaruan? (Jawab: ~99%).</p>
<h4>Batas Cakupan</h4><p>Fokus pada Redis Hash datar (flat key-value map); dokumen bersarang mendalam merupakan domain MongoDB di Buku 07.</p>
<h4>Keterkaitan</h4><p>Melanjutkan Bab 2; membandingkan efisiensi objek Hash terhadap kunci String terpisah.</p>
<h4>Kesalahan umum</h4><p>Menjalankan HGETALL pada Hash yang memiliki ratusan ribu field, yang dapat memblokir event loop dan menghabiskan buffer output.</p>
  <p><strong>Sumber:</strong> Redis Inc. (2024). Redis Hashes Documentation. redis.io/docs; Carlson, J. L. (2013). Redis in Action (Bab 1 &amp; 9).</p>
</details>
<details>
<summary><h3>B. Enkoding Internal: Listpack (Redis 7+) vs Hashtable</h3></summary>
<p><strong>Catatan:</strong> Fokus: Enkoding Internal: Listpack (Redis 7+) vs Hashtable.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menyetel ambang enkoding Hash untuk menghemat hingga 5-10 kali lipat RAM dibanding penyimpanan berbasis hashtable standar.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Struktur memori listpack (pengganti ziplist sejak Redis 7.0) yang kontigu tanpa pointer 8-byte per elemen</li>
<li>Parameter hash-max-listpack-entries (default 512) dan hash-max-listpack-value (default 64 byte)</li>
<li>Transisi satu arah dari listpack ke hashtable saat salah satu ambang terlampaui</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>hash-max-listpack-entries = 512; hash-max-listpack-value = 64; inspeksi dengan OBJECT ENCODING &lt;key&gt;.</p>
<h4>Rumus &amp; prosedur</h4><p>Setiap entri di hashtable butuh dictEntry (24 byte) + 2 SDS/robj (~40-64 byte), sedangkan listpack hanya menyimpan header kompak + panjang + data bersebelahan.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Menyimpan 1 juta kunci String terpisah memakan ~85 MB RAM (overhead pointer dan dict), sedangkan mengelompokkannya ke dalam Hash berisi masing-masing 100 field berenkoding listpack hanya memakan ~18 MB RAM. Latihan: Jika satu field dalam Hash berukuran 80 byte (melebihi hash-max-listpack-value 64), apa hasil OBJECT ENCODING kunci tersebut? (Jawab: hashtable).</p>
<h4>Batas Cakupan</h4><p>Fokus pada internal encoding Hash; pola serupa untuk List dan ZSET dibahas pada Bab 4 dan Bab 5.</p>
<h4>Keterkaitan</h4><p>Menjelaskan mekanisme di balik Subbab A dan menjadi dasar teknik bucketing di Subbab C.</p>
<h4>Kesalahan umum</h4><p>Mengubah hash-max-listpack-entries menjadi puluhan ribu tanpa uji beban; pemindaian linear listpack yang terlalu panjang menurunkan kecepatan menjadi O(N).</p>
  <p><strong>Sumber:</strong> Redis Inc. (2024). Memory Optimization &amp; OBJECT ENCODING. redis.io/docs.</p>
</details>
<details>
<summary><h3>C. Pola Bucketed Hash untuk Jutaan Objek Kecil</h3></summary>
<p><strong>Catatan:</strong> Fokus: Pola Bucketed Hash untuk Jutaan Objek Kecil.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu merancang skema sharding kunci ke dalam ember (bucket) Hash berukuran tetap agar tetap berada di dalam batas enkoding listpack.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Pemetaan ID numerik atau hash ke nomor bucket: bucket = id // B atau crc32(id) % M</li>
<li>Penentuan ukuran bucket B agar jumlah entri tidak melewati hash-max-listpack-entries</li>
<li>Trade-off antara penghematan RAM maksimum dan hilangnya TTL per-item pada bucket</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Ukuran bucket optimal B &lt;= 0,8 * hash-max-listpack-entries (misal B = 400 untuk default 512); kunci = map:bucket:&lt;bucket_id&gt;.</p>
<h4>Rumus &amp; prosedur</h4><p>Jumlah kunci utama turun dari N menjadi ceil(N / B). Untuk N = 10.000.000 item dan B = 400, jumlah kunci Redis berkurang menjadi 25.000 kunci.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Pemetaan ID perangkat IoT 10 juta unit ke nilai status 8-byte: dengan membagi ke 25.000 Hash masing-masing 400 field (bucket = device_id // 400, field = device_id % 400), pemakaian RAM turun dari ~800 MB menjadi ~140 MB. Latihan: Hitung nomor bucket dan nama field untuk device_id = 123.456 dengan B = 500 (Jawab: bucket = 246, field = 456).</p>
<h4>Batas Cakupan</h4><p>Fokus pada penghematan RAM untuk data persisten atau berumur panjang tanpa kebutuhan TTL per-entri berbeda.</p>
<h4>Keterkaitan</h4><p>Penerapan langsung dari Subbab B; berkait erat dengan manajemen memori di Bab 8.</p>
<h4>Kesalahan umum</h4><p>Menggunakan bucketed hash untuk data cache yang membutuhkan eviksi TTL independen per item sebelum Redis 7.4.</p>
  <p><strong>Sumber:</strong> Carlson, J. L. (2013). Redis in Action (Bab 9: Reducing Memory Use). Manning Publications.</p>
</details>
<details>
<summary><h3>D. Kedaluwarsa Per-Field pada Hash (HEXPIRE di Redis 7.4+)</h3></summary>
<p><strong>Catatan:</strong> Fokus: Kedaluwarsa Per-Field pada Hash (HEXPIRE di Redis 7.4+).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu memanfaatkan fitur field-level TTL sejak Redis 7.4 serta membandingkannya dengan pendekatan alternatif pada versi Redis lebih lama.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Perintah HEXPIRE, HPEXPIRE, HTTL, HPERSIST, dan HEXPIRETIME</li>
<li>Skenario pemanfaatan: sesi multi-perangkat atau token OTP per saluran dalam satu kunci pengguna</li>
<li>Alternatif pada Redis &lt;= 7.2: menyimpan timestamp kedaluwarsa di nilai field atau memakai ZSET pendamping</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>HEXPIRE key seconds [NX|XX|GT|LT] FIELDS numfields field ...; kembalian 1 = sukses, 0 = syarat NX/XX tidak terpenuhi, -2 = field tidak ada.</p>
<h4>Rumus &amp; prosedur</h4><p>Jika satu kunci Hash memiliki K field dengan TTL berbeda, kompleksitas manajemen tetap O(1) per field pada akses.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Kunci auth:user:77 menyimpan field otp_wa (TTL 180 detik) dan otp_email (TTL 600 detik) secara terpisah dalam satu objek Hash memakai HEXPIRE. Latihan: Pada Redis 7.0 yang belum mendukung HEXPIRE, bagaimana cara memodelkan hal serupa dengan aman? (Jawab: gunakan dua kunci String terpisah dengan EX masing-masing atau simpan JSON berisi epoch kedaluwarsa dan validasi di aplikasi).</p>
<h4>Batas Cakupan</h4><p>Mencatat batas versi Redis &gt;= 7.4 secara eksplisit agar tidak gagal saat diimplementasikan di server produksi Redis 6 atau 7.0/7.2.</p>
<h4>Keterkaitan</h4><p>Melengkapi siklus hidup kunci dari Bab 2 Subbab C pada tingkat field Hash.</p>
<h4>Kesalahan umum</h4><p>Menjalankan perintah HEXPIRE di lingkungan produksi yang masih menjalankan Redis 7.0/7.2 atau Valkey versi awal tanpa verifikasi versi server.</p>
  <p><strong>Sumber:</strong> Redis Inc. (2024). HEXPIRE Command Reference (Redis 7.4+). redis.io/docs.</p>
</details>
<details>
<summary><h3>E. Studi Komparatif: Hash vs String Terpisah vs JSON Dokumen</h3></summary>
<p><strong>Catatan:</strong> Fokus: Studi Komparatif: Hash vs String Terpisah vs JSON Dokumen.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu memilih representasi paling efisien di antara Hash datar, kunci String terpisah, dan modul RedisJSON berdasarkan pola akses.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Matriks keputusan: frekuensi baca seluruh objek vs baca/ubah 1 field</li>
<li>Dampak jumlah kunci pada manajemen memori, RDB snapshot, dan pemindaian SCAN</li>
<li>Kapan memindahkan objek kompleks bersarang ke basis data dokumen seperti MongoDB</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Kriteria pilih: F_read_all (rasio baca penuh), F_partial_write (rasio tulis parsial), D_depth (kedalaman objek).</p>
<h4>Rumus &amp; prosedur</h4><p>Jika F_partial_write &gt; 0,3 dan objek datar (D_depth = 1), Hash mengungguli String JSON; jika F_read_all &gt; 0,95 dan objek padat, String terkompresi (misal zstd/lz4 di klien) lebih hemat.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Objek katalog produk 15 field yang 98% dibaca utuh lebih cepat disimpan sebagai 1 String terkompresi, sedangkan profil sesi dengan counter last_active yang diperbarui tiap permintaan lebih cocok sebagai Hash. Latihan: Tentukan tipe terbaik untuk menyimpan 5 metrik harian per toko yang sering di-increment terpisah (Jawab: Redis Hash dengan HINCRBY).</p>
<h4>Batas Cakupan</h4><p>Menjaga batas terhadap RedisJSON (ekstensi opsional) dan basis data dokumen primer (Buku 07).</p>
<h4>Keterkaitan</h4><p>Menutup Bab 3 dan mengantarkan ke Bab 4 untuk struktur data koleksi berurutan dan himpunan.</p>
<h4>Kesalahan umum</h4><p>Menserialisasi seluruh objek ke dalam String JSON lalu melakukan deserialize-modify-serialize di klien hanya untuk menaikkan satu angka counter.</p>
  <p><strong>Sumber:</strong> Redis Inc. (2024). Data Modeling &amp; Best Practices. redis.io/docs; Carlson, J. L. (2013). Redis in Action (Bab 1 &amp; 9).</p>
</details>
</details>

<details>
<summary><h2>Bab 4: Struktur Data List, Set, dan Antrean Ringan</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas penggunaan Redis List berbasis quicklist untuk antrean kerja sederhana dan feed kronologis, serta Redis Set untuk relasi keanggotaan, irisan, dan gabungan himpunan secara cepat.</p>
<details>
<summary><h3>A. Anatomi List: Quicklist, Operasi Ujung, dan Pemangkasan LTRIM</h3></summary>
<p><strong>Catatan:</strong> Fokus: Anatomi List: Quicklist, Operasi Ujung, dan Pemangkasan LTRIM.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menggunakan Redis List sebagai stack, queue, serta daftar riwayat berkapasitas tetap memakai LTRIM.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Struktur internal quicklist: doubly-linked list dari simpul listpack</li>
<li>Operasi ujung O(1): LPUSH, RPUSH, LPOP, RPOP, LLEN</li>
<li>Pemangkasan daftar terbatas dengan LTRIM key 0 N-1 (capped collection)</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>LPUSH/RPUSH/LPOP/RPOP = O(1); LINDEX/LSET/LRANGE pada indeks tengah = O(N); list-max-listpack-size (default -2 = 8 KB per node).</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk menyimpan tepat K item terbaru secara atomik: LPUSH log:klien item lalu LTRIM log:klien 0 (K-1).</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Menyimpan 50 riwayat pencarian terakhir per pengguna dilakukan dengan LPUSH hist:u12 'laptop' diikuti LTRIM hist:u12 0 49. Latihan: Mengapa LINDEX pada elemen tengah daftar berisi 100.000 item melambat? (Jawab: traversal pointer pada simpul quicklist berwaktu O(N)).</p>
<h4>Batas Cakupan</h4><p>Fokus pada struktur List bawaan Redis. Pemrosesan event dengan Consumer Group yang butuh ack dibahas di Bab 12 (Streams).</p>
<h4>Keterkaitan</h4><p>Melanjutkan Bab 3 ke struktur koleksi linier; menjadi prasyarat antrean pemblokir di Subbab B.</p>
<h4>Kesalahan umum</h4><p>Memakai LRANGE 0 -1 pada List tak terbatas yang terus tumbuh tanpa LTRIM, hingga menghabiskan memori dan memblokir thread utama.</p>
  <p><strong>Sumber:</strong> Redis Inc. (2024). Redis Lists &amp; Quicklist Internals. redis.io/docs.</p>
</details>
<details>
<summary><h3>B. Antrean Tugas Ringan: BLPOP, BRPOP, dan LMOVE</h3></summary>
<p><strong>Catatan:</strong> Fokus: Antrean Tugas Ringan: BLPOP, BRPOP, dan LMOVE.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu membangun antrean pekerja (worker queue) berlatensi rendah menggunakan perintah pemblokir dan pola antrean pemrosesan yang aman.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Mekanisme blocking pop (BLPOP, BRPOP) untuk menghindari polling sibuk</li>
<li>Pola reliable queue memakai LMOVE (pengganti RPOPLPUSH sejak Redis 6.2) ke daftar processing</li>
<li>Penanganan timeout koneksi klien dan pemantauan panjang antrean</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>BLPOP key [key ...] timeout (0 = tunggu tanpa batas); LMOVE src dst LEFT|RIGHT LEFT|RIGHT.</p>
<h4>Rumus &amp; prosedur</h4><p>Rata-rata waktu tunggu pemrosesan: W_avg = L_queue / (R_worker * C_workers), di mana L_queue panjang antrean dan C_workers jumlah pekerja.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Pekerja mengirim LMOVE q:pending q:processing RIGHT LEFT sehingga item tetap tercatat di q:processing jika pekerja crash; setelah selesai pekerja memanggil LREM q:processing 1 item. Latihan: Apa perbedaan kritis antara BLPOP langsung dan LMOVE ke antrean cadangan? (Jawab: BLPOP menghapus item permanen saat dikirim ke pekerja, sehingga pesan hilang jika pekerja crash sebelum selesai).</p>
<h4>Batas Cakupan</h4><p>Membahas antrean ringan di atas Redis List. Untuk sistem pesan multi-konsumen yang persisten, gunakan Redis Streams (Bab 12).</p>
<h4>Keterkaitan</h4><p>Memperluas Subbab A; dibandingkan langsung dengan Streams pada Bab 12.</p>
<h4>Kesalahan umum</h4><p>Memakai BLPOP tanpa batas waktu pada koneksi yang melewati load balancer atau firewall dengan idle timeout TCP, menyebabkan socket terputus diam-diam.</p>
  <p><strong>Sumber:</strong> Carlson, J. L. (2013). Redis in Action (Bab 6: Task Queues). Manning Publications; Redis Inc. (2024). LMOVE Command.</p>
</details>
<details>
<summary><h3>C. Struktur Data Set: Keanggotaan Unik, Intset, dan Operasi Himpunan</h3></summary>
<p><strong>Catatan:</strong> Fokus: Struktur Data Set: Keanggotaan Unik, Intset, dan Operasi Himpunan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menerapkan Redis Set untuk penjaminan keunikan elemen, pengecekan keanggotaan O(1), dan operasi aljabar himpunan.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Operasi dasar: SADD, SREM, SISMEMBER, SMISMEMBER (Redis 6.2+), SCARD, SRANDMEMBER, SPOP</li>
<li>Enkoding hemat memori intset untuk integer hingga set-max-intset-entries (512) dan listpack (Redis 7.2+)</li>
<li>Operasi aljabar himpunan: SINTER, SUNION, SDIFF, serta SINTERCARD (Redis 7.0+)</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>SADD/SISMEMBER = O(1); SINTER pada M himpunan = O(N * M) dengan N kardinalitas himpunan terkecil.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk himpunan beranggotakan integer &lt;= 512 item, intset hanya memakan sizeof(int16/32/64) * N + 8 byte header tanpa overhead hash table.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Fitur penandaan artikel (tag) memakai tag:redis dan tag:nosql sebagai Set berisi ID artikel. Mencari artikel dengan kedua tag cukup menjalankan SINTER tag:redis tag:nosql. Latihan: Perintah apa yang paling aman mengambil 5 pemenang undian acak tanpa duplikasi sekaligus menghapusnya dari Set? (Jawab: SPOP pool:undian 5).</p>
<h4>Batas Cakupan</h4><p>Fokus pada himpunan tak berurut; himpunan berperingkat dibahas pada Bab 5 (Sorted Set).</p>
<h4>Keterkaitan</h4><p>Menjembatani struktur tak berurut (Set) sebelum melangkah ke struktur berurut berdasarkan skor (ZSET).</p>
<h4>Kesalahan umum</h4><p>Menjalankan SMEMBERS pada Set dengan jutaan anggota di jalur panas (hot path); gunakan SSCAN untuk iterasi bertahap atau SINTERCARD untuk hanya menghitung jumlah irisan.</p>
  <p><strong>Sumber:</strong> Redis Inc. (2024). Redis Sets Documentation. redis.io/docs.</p>
</details>
<details>
<summary><h3>D. Pemodelan Graf Sosial Sederhana dan Rekomendasi Berbasis Set</h3></summary>
<p><strong>Catatan:</strong> Fokus: Pemodelan Graf Sosial Sederhana dan Rekomendasi Berbasis Set.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu memodelkan relasi pengikut dan teman bersama menggunakan Set, sekaligus mengenali batas skalabilitasnya terhadap basis data graf.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Representasi daftar pengikut (followers:uid) dan yang diikuti (following:uid)</li>
<li>Pencarian mutual friends dengan SINTER atau SINTERSTORE</li>
<li>Batas skalabilitas: biaya komputasi irisan pada selebritas berjutaan pengikut</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Kompleksitas SINTER(A, B) = O(min(|A|, |B|) * 2) jika diurutkan oleh ukuran himpunan.</p>
<h4>Rumus &amp; prosedur</h4><p>Jika |following:A| = 500 dan |followers:B| = 5.000.000, Redis otomatis memulai iterasi dari himpunan terkecil (500) dan melakukan lookup O(1) ke himpunan 5 juta.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Menampilkan 'teman bersama' antara Budi (400 teman) dan Andi (600 teman) lewat SINTER friends:budi friends:andi hanya memerlukan ~400 lookup O(1) (&lt; 0,2 ms). Latihan: Kapan pemodelan relasi di Redis Set harus digantikan oleh Neo4j? (Jawab: saat kueri membutuhkan penelusuran multi-hop &gt;= 3 lompatan atau pola graf kompleks yang menjadi beban Buku 10).</p>
<h4>Batas Cakupan</h4><p>Menjaga batas tegas terhadap basis data graf (Neo4j di Buku 10); Redis Set hanya cocok untuk relasi 1-hop atau irisan cepat.</p>
<h4>Keterkaitan</h4><p>Aplikasi langsung Subbab C; menjadi pembanding untuk fitur peringkat di Bab 5.</p>
<h4>Kesalahan umum</h4><p>Menjalankan SINTERSTORE berulang kali tiap permintaan halaman tanpa caching hasil atau TTL pada kunci hasil sementara.</p>
  <p><strong>Sumber:</strong> Carlson, J. L. (2013). Redis in Action (Bab 8: Building a Simple Social Network). Manning Publications.</p>
</details>
<details>
<summary><h3>E. Iterasi Aman Produksi: SCAN, HSCAN, SSCAN vs KEYS</h3></summary>
<p><strong>Catatan:</strong> Fokus: Iterasi Aman Produksi: SCAN, HSCAN, SSCAN vs KEYS.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu melakukan pemindaian kunci atau anggota koleksi besar di produksi tanpa memblokir event loop Redis.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Cara kerja kursor reverse-binary iteration pada keluarga perintah SCAN</li>
<li>Parameter MATCH pola dan COUNT petunjuk ukuran batch per panggilan</li>
<li>Jaminan dan keterbatasan SCAN: potensi duplikat elemen saat rehashing</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Kompleksitas total = O(N) tersebar dalam banyak panggilan O(COUNT); kursor = 0 menandai awal dan akhir iterasi.</p>
<h4>Rumus &amp; prosedur</h4><p>Jika terdapat 1.000.000 kunci dan COUNT = 1000, dibutuhkan ~1.000 putaran jaringan singkat (~0,3 ms per putaran) tanpa memblokir perintah lain.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Skrip pembersihan kunci yatim menjalankan SSCAN active_users cursor MATCH temp:* COUNT 500 dan mengumpulkannya dalam set lokal di klien untuk dideduplikasi sebelum DEL/UNLINK. Latihan: Mengapa SCAN dapat mengembalikan satu kunci yang sama dua kali dalam satu siklus penuh? (Jawab: akibat pergeseran indeks bucket saat hash table mengalami rehash di tengah iterasi).</p>
<h4>Batas Cakupan</h4><p>Berlaku lintas struktur (SCAN, HSCAN, SSCAN, ZSCAN); menjadi prosedur standar operasional di seluruh buku.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 4 dan menjadi bekal sebelum mempelajari ZSCAN pada Bab 5 serta pemantauan Big-Key di Bab 19.</p>
<h4>Kesalahan umum</h4><p>Mengira COUNT 1000 berarti Redis pasti mengembalikan tepat 1000 elemen per panggilan, atau memakai MATCH sempit yang tetap memindai seluruh bucket kosong.</p>
  <p><strong>Sumber:</strong> Redis Inc. (2024). SCAN Command Specification. redis.io/docs.</p>
</details>
</details>

<details>
<summary><h2>Bab 5: Sorted Set (ZSET), Skip List, dan Papan Peringkat Real-Time</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengupas tuntas struktur data paling serbaguna di Redis, yaitu Sorted Set (ZSET), mencakup mekanisme skip list berpasangan hash table, pengkodean skor komposit untuk tie-breaking, pengindeksan leksikografis, serta implementasi rate limiter dan leaderboard.</p>
<details>
<summary><h3>A. Arsitektur Ganda ZSET: Skip List dan Hash Table</h3></summary>
<p><strong>Catatan:</strong> Fokus: Arsitektur Ganda ZSET: Skip List dan Hash Table.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menjelaskan alasan Redis memilih Skip List daripada Balanced Binary Tree untuk mengimplementasikan Sorted Set.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Kombinasi dict (lookup skor anggota O(1)) dan zskiplist (urutan rentang O(log N))</li>
<li>Mekanisme level probabilistik pada Skip List (p = 0,25, ZSKIPLIST_MAXLEVEL = 32)</li>
<li>Enkoding listpack untuk ZSET kecil (zset-max-listpack-entries 128, value 64 byte)</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>ZSCORE = O(1); ZADD/ZREM/ZRANK = O(log N); ZRANGE by rank/score = O(log N + M) dengan M elemen dikembalikan.</p>
<h4>Rumus &amp; prosedur</h4><p>Rata-rata jumlah pointer per simpul skip list dengan p = 0,25 adalah 1 / (1 - 0,25) = 1,33 pointer (lebih hemat memori dan lebih mudah diimplementasikan untuk range scan dibanding Red-Black Tree).</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Papan peringkat 2 juta pemain membutuhkan log2(2.000.000) ~ 21 perbandingan untuk ZADD/ZRANK (&lt; 10 us), sementara ZSCORE pemain tertentu tetap O(1) lewat dict. Latihan: Mengapa ZSET membutuhkan dict sekaligus skiplist? (Jawab: dict memberi ZSCORE O(1), sedangkan skiplist memberi urutan peringkat dan kueri rentang O(log N + M)).</p>
<h4>Batas Cakupan</h4><p>Fokus pada struktur internal ZSET Redis. Teori umum struktur data pohon dan skip list dibahas di cabang Algoritma dan Struktur Data.</p>
<h4>Keterkaitan</h4><p>Melanjutkan Bab 4; menjadi inti seluruh aplikasi berperingkat pada Subbab B-F.</p>
<h4>Kesalahan umum</h4><p>Menggunakan ZSET untuk jutaan item tanpa memeriksa konsumsi memori; setiap simpul zskiplist + dictEntry memakan ~100-150 byte overhead di luar nama anggota.</p>
  <p><strong>Sumber:</strong> Pugh, W. (1990). Skip Lists: A Probabilistic Alternative to Balanced Trees. CACM 33(6); Redis Inc. (2024). Sorted Sets Internals.</p>
</details>
<details>
<summary><h3>B. Operasi Dasar, Pengambilan Peringkat, dan ZUNIONSTORE</h3></summary>
<p><strong>Catatan:</strong> Fokus: Operasi Dasar, Pengambilan Peringkat, dan ZUNIONSTORE.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu memakai operasi ZADD (dengan opsi NX/XX/GT/LT/CH), ZINCRBY, ZREVRANK, serta penggabungan papan peringkat lintas periode.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Semantik opsi ZADD: GT (hanya perbarui jika skor baru lebih besar), LT, NX, XX, INCR</li>
<li>Pengambilan rentang terbalik dengan ZRANGE ... REV (pengganti ZREVRANGE)</li>
<li>Agregasi multi-ZSET menggunakan ZUNIONSTORE dan ZINTERSTORE dengan bobot (WEIGHTS)</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Skor ZSET memakai IEEE 754 double-precision float (presisi integer eksak hingga 2^53 = 9.007.199.254.740.992).</p>
<h4>Rumus &amp; prosedur</h4><p>Skor gabungan mingguan: S_total = w1 * S_hari1 + w2 * S_hari2 lewat ZUNIONSTORE lb:week 2 lb:d1 lb:d2 WEIGHTS 1 1 AGGREGATE SUM.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Sistem turnamen game memperbarui skor terbaik pemain memakai ZADD lb:season GT 4500 player:88; skor tidak akan turun jika pemain mendapat nilai lebih rendah. Latihan: Berapa batas integer terbesar yang dapat disimpan akurat sebagai skor ZSET tanpa pembulatan float64? (Jawab: 2^53 atau ~9 * 10^15).</p>
<h4>Batas Cakupan</h4><p>Fokus pada manipulasi skor numerik; pengurutan leksikografis dibahas pada Subbab D.</p>
<h4>Keterkaitan</h4><p>Penerapan operasional dari Subbab A.</p>
<h4>Kesalahan umum</h4><p>Menyimpan ID 64-bit penuh (misal Snowflake ID &gt; 2^53) sebagai skor ZSET, yang menyebabkan kehilangan presisi bit terbawah.</p>
  <p><strong>Sumber:</strong> Redis Inc. (2024). ZADD &amp; ZUNIONSTORE Commands. redis.io/docs.</p>
</details>
<details>
<summary><h3>C. Pengkodean Skor Komposit untuk Tie-Breaking Deterministik</h3></summary>
<p><strong>Catatan:</strong> Fokus: Pengkodean Skor Komposit untuk Tie-Breaking Deterministik.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu merancang skor komposit dalam batasan 53-bit mantissa float64 agar pemain berskor sama tetap terurut berdasarkan siapa yang mencapainya lebih dulu.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Perilaku default ZSET saat skor identik: pengurutan leksikografis pada nama anggota</li>
<li>Teknik penggabungan skor utama dan komponen waktu terbalik (max_ts - epoch_ts) dalam 53 bit</li>
<li>Verifikasi kapasitas bit agar skor tidak melampaui batas presisi 2^53</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Skor komposit: S_comp = skor_utama + (1 - (t_capai / T_max)) atau versi integer bit-shifted (skor &lt;&lt; B_ts) | (max_ts - ts).</p>
<h4>Rumus &amp; prosedur</h4><p>Dengan alokasi 32 bit untuk skor (maks 4,29 miliar) dan 21 bit untuk selisih detik (~24 hari), total bit = 53 bit sehingga presisi tetap eksak di IEEE 754 double.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Pemain A mencapai skor 100 pada t = 1000 dan Pemain B mencapai 100 pada t = 1200. Dengan skor komposit skor + (10^9 - t) / 10^10, A mendapat 100,0999999000 dan B mendapat 100,0999998800 sehingga A tetap di peringkat lebih atas. Latihan: Jika dua pemain punya skor sama dan skor tidak dimodifikasi, siapa yang berada di posisi pertama pada ZRANGE 0 -1 REV? (Jawab: anggota dengan urutan leksikografis lebih besar karena REV membalik urutan kamus).</p>
<h4>Batas Cakupan</h4><p>Fokus pada pengurutan multi-kriteria satu dimensi. Kueri multi-kolom kompleks lebih tepat ditangani SQL (Buku 01-06).</p>
<h4>Keterkaitan</h4><p>Menyelesaikan masalah klasik dari Subbab B pada sistem papan peringkat nyata di Subbab F.</p>
<h4>Kesalahan umum</h4><p>Menambahkan angka desimal timestamp terlalu kecil (misal 10^-16) ke skor besar, yang terhapus oleh pembulatan mantissa 53-bit.</p>
  <p><strong>Sumber:</strong> Carlson, J. L. (2013). Redis in Action (Bab 1 &amp; 5). Manning Publications.</p>
</details>
<details>
<summary><h3>D. Indeks Leksikografis (ZRANGEBYLEX) dan Autocomplete Ringan</h3></summary>
<p><strong>Catatan:</strong> Fokus: Indeks Leksikografis (ZRANGEBYLEX) dan Autocomplete Ringan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu memanfaatkan ZSET berskor seragam 0 untuk melakukan pencarian prefiks (autocomplete) dengan kompleksitas logaritmik.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Syarat mutlak ZRANGE ... BYLEX: seluruh anggota ZSET harus memiliki skor sama (umumnya 0)</li>
<li>Notasi rentang leksikografis: [prefiks (inklusif), (eksklusif), -, +</li>
<li>Perbandingan efisiensi memori dan akurasi terhadap trie atau Elasticsearch</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Kompleksitas ZRANGE key '[abc' '[abc\xff' BYLEX LIMIT 0 10 = O(log N + 10).</p>
<h4>Rumus &amp; prosedur</h4><p>Batas atas pencarian prefiks p dibentuk dengan menambahkan byte \xff (atau karakter tertinggi UTF-8) di akhir prefiks: batas = p + '\xff'.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Daftar 500.000 nama kota disimpan dalam ZSET skor 0. Untuk mencari awalan 'ban', aplikasi menjalankan ZRANGE kota '[ban' '[ban\xff' BYLEX LIMIT 0 10 dan menerima 'banda aceh', 'bandung', 'banjar', dst. dalam &lt; 0,5 ms. Latihan: Mengapa ZRANGEBYLEX gagal memberi hasil benar jika sebagian anggota berskor 1 dan sebagian 0? (Jawab: ZSET mengurutkan berdasarkan skor terlebih dahulu, baru leksikografis).</p>
<h4>Batas Cakupan</h4><p>Terbatas pada pencocokan prefiks eksak; pencarian teks penuh (fuzzy/stemming) dibahas pada Elasticsearch di Buku 11.</p>
<h4>Keterkaitan</h4><p>Menunjukkan fleksibilitas ZSET di luar angka skor.</p>
<h4>Kesalahan umum</h4><p>Menggunakan teknik autocomplete prefiks tanpa membatasi LIMIT, yang berisiko mengembalikan puluhan ribu baris pada prefiks 1 huruf seperti 'a'.</p>
  <p><strong>Sumber:</strong> Redis Inc. (2024). Lexicographical Indexes with Sorted Sets. redis.io/docs.</p>
</details>
<details>
<summary><h3>E. Sliding Window Rate Limiter Berbasis ZSET</h3></summary>
<p><strong>Catatan:</strong> Fokus: Sliding Window Rate Limiter Berbasis ZSET.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu membangun pembatas laju permintaan (rate limiter) berjendela geser presisi tinggi menggunakan ZSET dan skrip atomik.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Perbandingan Fixed Window, Token Bucket, dan Sliding Window Log</li>
<li>Langkah atomik: ZREMRANGEBYSCORE (buang entri lama), ZCARD (hitung aktif), ZADD (catat permintaan baru), EXPIRE</li>
<li>Biaya memori per permintaan dan kapan beralih ke Sliding Window Counter berbasis Hash/String</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Batas laju R permintaan per W milidetik; jendela aktif = [t_now - W, t_now].</p>
<h4>Rumus &amp; prosedur</h4><p>Kebutuhan RAM rate limiter untuk N pengguna aktif dengan batas R permintaan/jendela: M ~ N * R * 120 byte.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: API transfer dibatasi 10 permintaan per 60.000 ms. Saat t = 1700000065000, skrip Lua menghapus skor &lt; 1700000005000, memeriksa ZCARD &lt; 10, lalu menambah anggota unik '1700000065000:uuid'. Latihan: Mengapa nilai anggota pada ZADD rate limiter harus memakai ID unik dan bukan hanya timestamp? (Jawab: dua permintaan pada milidetik sama akan menimpa satu anggota sehingga hitungan meleset).</p>
<h4>Batas Cakupan</h4><p>Fokus pada Sliding Window Log; perbandingan dengan skrip Token Bucket dibahas di Bab 10.</p>
<h4>Keterkaitan</h4><p>Menggabungkan ZSET dengan transaksi/skrip atomik yang diperdalam di Bab 9-10.</p>
<h4>Kesalahan umum</h4><p>Menjalankan ZREMRANGEBYSCORE, ZCARD, dan ZADD secara terpisah dari klien tanpa Lua/MULTI, sehingga dua permintaan serentak sama-sama lolos batas.</p>
  <p><strong>Sumber:</strong> Redis Inc. (2024). Rate Limiting Patterns with Redis. redis.io/docs.</p>
</details>
<details>
<summary><h3>F. Studi Kasus Papan Peringkat Real-Time Berjutaan Pemain</h3></summary>
<p><strong>Catatan:</strong> Fokus: Studi Kasus Papan Peringkat Real-Time Berjutaan Pemain.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu merancang arsitektur papan peringkat (leaderboard) skala nasional dengan ribuan pembaruan skor per detik dan kueri posisi sekitar pengguna.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Kueri peringkat sekitar pemain (neighborhood rank: 5 di atas dan 5 di bawah)</li>
<li>Pengambilan metadata profil pemain memakai MGET atau pipelining setelah ZRANGE</li>
<li>Strategi partisi papan peringkat per liga/wilayah untuk mencegah satu Big-Key ZSET raksasa</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Jika peringkat pemain R = ZREVRANK lb uid, jendela sekitar = ZRANGE lb max(0, R-5) (R+5) REV WITHSCORES.</p>
<h4>Rumus &amp; prosedur</h4><p>Papan peringkat tunggal berisi 10 juta entri memakan ~1,3 GB RAM; membagi ke 100 liga menekan ukuran tiap kunci menjadi ~13 MB.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Aplikasi kuis nasional menampilkan Top 10 dan posisi pengguna ke-142.850 secara bersamaan dalam 1 pipeline berisi ZRANGE REV 0 9 WITHSCORES, ZREVRANK, dan ZRANGE REV (R-2) (R+2). Latihan: Mengapa mengambil nama dan avatar 10 pemain top dari Redis Hash sebaiknya memakai pipeline HGETALL daripada 10 RTT terpisah? (Jawab: memangkas 10 RTT menjadi 1 RTT jaringan).</p>
<h4>Batas Cakupan</h4><p>Menutup Bab 5 dengan arsitektur produksi leaderboard; optimasi klaster untuk key panas dibahas pada Bab 17 dan 19.</p>
<h4>Keterkaitan</h4><p>Sintesis Bab 3 (Hash profil) dan Bab 5 (ZSET); berlanjut ke struktur probabilistik di Bab 6.</p>
<h4>Kesalahan umum</h4><p>Menyimpan JSON profil lengkap di dalam anggota ZSET, yang membuat ukuran kunci membengkak dan mempercepat habisnya RAM.</p>
  <p><strong>Sumber:</strong> Carlson, J. L. (2013). Redis in Action (Bab 5). Manning Publications.</p>
</details>
</details>

<details>
<summary><h2>Bab 6: Struktur Data Probabilistik dan Geospasial</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas struktur data khusus Redis untuk analitik berskala masif dengan jejak memori sangat kecil, meliputi HyperLogLog untuk kardinalitas unik, Geohash untuk pencarian radius lokasi, serta filter probabilistik Bloom, Cuckoo, dan Count-Min Sketch.</p>
<details>
<summary><h3>A. HyperLogLog: Estimasi Kardinalitas Unik dalam 12 KB</h3></summary>
<p><strong>Catatan:</strong> Fokus: HyperLogLog: Estimasi Kardinalitas Unik dalam 12 KB.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menghitung perkiraan jumlah pengunjung unik (unique visitors) jutaan item hanya dengan 12 KB RAM per kunci.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Prinsip pengamatan leading zeros pada nilai hash 64-bit dan 16.384 register 6-bit</li>
<li>Perintah PFADD, PFCOUNT, dan PFMERGE untuk agregasi lintas periode</li>
<li>Trade-off memori konstan 12 KB vs galat standar teoritis 0,81%</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Jumlah register m = 16.384 (2^14); memori maks per kunci HLL = 16.384 * 6 bit = 12.288 byte (~12 KB); standar error SE = 1,04 / sqrt(16384) = 0,81%.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk 100 juta ID unik (panjang 16 byte), Set eksak membutuhkan &gt; 5 GB RAM, sedangkan HyperLogLog tetap 12 KB (penghematan &gt; 99,99%).</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Menghitung total pembeli unik selama promo 7 hari cukup dengan menjalankan PFMERGE uv:promo_minggu uv:h1 uv:h2 ... uv:h7 lalu PFCOUNT uv:promo_minggu. Latihan: Jika PFCOUNT mengembalikan 1.000.000, berapa rentang nilai sebenarnya pada selang kepercayaan 95% (~2 SE)? (Jawab: sekitar 1.000.000 +- 1,62%, yaitu 983.800 sampai 1.016.200).</p>
<h4>Batas Cakupan</h4><p>Hanya menjawab jumlah unik (kardinalitas), tidak dapat mengembalikan daftar elemen yang pernah dimasukkan.</p>
<h4>Keterkaitan</h4><p>Menjadi alternatif ultra-hemat atas Redis Set (Bab 4) ketika angka perkiraan 99% sudah memadai.</p>
<h4>Kesalahan umum</h4><p>Memakai HyperLogLog untuk kebutuhan akuntansi keuangan atau daftar izin akses yang menuntut kepastian 100% eksak.</p>
  <p><strong>Sumber:</strong> Flajolet, P., et al. (2007). HyperLogLog: the analysis of a near-optimal cardinality estimation algorithm. DMTCS; Redis Inc. (2024). HyperLogLog Docs.</p>
</details>
<details>
<summary><h3>B. Geospasial Redis: Geohash 52-Bit dan GEOSEARCH</h3></summary>
<p><strong>Catatan:</strong> Fokus: Geospasial Redis: Geohash 52-Bit dan GEOSEARCH.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menyimpan koordinat lintang-bujur dan mengeksekusi kueri pencarian lokasi terdekat dalam radius atau kotak batas (bounding box).</p>
<h4>Poin bahasan</h4>
<ul>
<li>Pemetaan koordinat (longitude, latitude) ke integer 52-bit terinterleave di dalam ZSET</li>
<li>Perintah GEOADD, GEODIST, GEOPOS, GEOHASH, dan GEOSEARCH (pengganti GEORADIUS)</li>
<li>Batas lintang proyeksi Web Mercator (+-85,05112878 derajat)</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Lintang valid: [-85,05112878, +85,05112878]; bujur valid: [-180, +180]; 52-bit Geohash memberi ketelitian sub-meter.</p>
<h4>Rumus &amp; prosedur</h4><p>Jarak antar dua titik dihitung dengan formula Haversine pada bola bumi jari-jari R = 6.372,79756 km; GEOSEARCH mendukung BYRADIUS dan BYBOX.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Aplikasi ojek daring mencatat posisi mitra lewat GEOADD drivers:jkt 106.827153 -6.175392 drv:402, lalu mencari 10 mitra terdekat dalam radius 3 km via GEOSEARCH drivers:jkt FROMLONLAT 106.8200 -6.1800 BYRADIUS 3 km ASC COUNT 10 WITHDIST. Latihan: Karena GEO disimpan di atas ZSET, perintah apa yang dipakai untuk menghapus satu pengemudi? (Jawab: ZREM drivers:jkt drv:402).</p>
<h4>Batas Cakupan</h4><p>Fokus pada pencarian kedekatan titik (point-in-radius). Kueri poligon kompleks atau routing jalan raya merupakan domain mesin GIS/PostGIS.</p>
<h4>Keterkaitan</h4><p>Penerapan langsung ZSET (Bab 5) dengan pengkodean spasial 52-bit.</p>
<h4>Kesalahan umum</h4><p>Memasukkan urutan (latitude, longitude) ke GEOADD; Redis mewajibkan urutan (longitude, latitude) terlebih dahulu.</p>
  <p><strong>Sumber:</strong> Redis Inc. (2024). Redis Geospatial Indexes Documentation. redis.io/docs.</p>
</details>
<details>
<summary><h3>C. Bloom Filter dan Cuckoo Filter untuk Uji Keanggotaan Hemat Memori</h3></summary>
<p><strong>Catatan:</strong> Fokus: Bloom Filter dan Cuckoo Filter untuk Uji Keanggotaan Hemat Memori.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menerapkan filter probabilistik untuk mendeteksi duplikasi atau mencegah cache penetration dengan false positive terkendali.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Mekanisme bit array dengan k fungsi hash pada Bloom Filter (BF.RESERVE, BF.ADD, BF.EXISTS)</li>
<li>Asimetri jawaban: pasti tidak ada (0% false negative) vs mungkin ada (p false positive)</li>
<li>Cuckoo Filter (CF.ADD, CF.DEL) yang mendukung penghapusan elemen</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Jumlah bit optimal Bloom Filter: m = -(n * ln(p)) / (ln(2))^2; jumlah hash: k = (m / n) * ln(2).</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk n = 10.000.000 item dan false positive p = 0,01 (1%), m ~ 95,85 juta bit (~11,4 MB) dengan k = 7 fungsi hash.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Sistem pendaftaran memeriksa BF.EXISTS used_emails user@contoh.id sebelum melakukan kueri ke basis data; jika 0, email pasti belum terdaftar. Pada sistem berita, Bloom Filter mencegah menampilkan artikel yang sudah dibaca pengguna. Latihan: Mengapa Cuckoo Filter dipilih dibanding Bloom Filter jika item sering dihapus? (Jawab: Bloom Filter standar tidak mendukung penghapusan elemen karena dapat merusak bit milik elemen lain).</p>
<h4>Batas Cakupan</h4><p>Mencatat bahwa Bloom/Cuckoo Filter tersedia melalui modul RedisBloom / Redis Stack (bukan inti OSS sebelum integrasi Redis 8).</p>
<h4>Keterkaitan</h4><p>Menjadi komponen pertahanan utama pada pola Cache Penetration di Bab 7 Subbab E.</p>
<h4>Kesalahan umum</h4><p>Mengabaikan parameter kapasitas awal (capacity) pada BF.RESERVE hingga filter mengalami ekspansi berantai (scaling) yang membebani memori dan CPU.</p>
  <p><strong>Sumber:</strong> Bloom, B. H. (1970). Space/Time Trade-offs in Hash Coding with Allowable Errors. CACM; Redis Inc. (2024). Probabilistic Data Types Docs.</p>
</details>
<details>
<summary><h3>D. Count-Min Sketch untuk Pelacakan Frekuensi dan Top-K</h3></summary>
<p><strong>Catatan:</strong> Fokus: Count-Min Sketch untuk Pelacakan Frekuensi dan Top-K.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu memperkirakan frekuensi akses item (seperti deteksi hot-key atau tren kata kunci) dalam matriks berukuran tetap memakai Count-Min Sketch.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Struktur matriks 2D berukuran w kolom x d baris dengan d fungsi hash independen</li>
<li>Operasi CMS.INITBYPROB, CMS.INCRBY, dan CMS.QUERY (mengambil nilai minimum dari d baris)</li>
<li>Jaminan batas atas galat berbasis parameter epsilon (error rate) dan delta (probabilitas)</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Lebar w = ceil(e / epsilon); kedalaman d = ceil(ln(1 / delta)); estimasi f_hat &gt;= f_sejati (tidak pernah underestimate).</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk epsilon = 0,001 dan delta = 0,001, dibutuhkan w = 2.719 dan d = 7 (~19.033 counter, atau &lt; 150 KB untuk 8-byte counter) terlepas dari jutaan item unik.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Layanan streaming musik memantau frekuensi pemutaran lagu secara real-time untuk menyaring 100 lagu terpanas tanpa menyimpan hash table berjuta lagu di RAM. Latihan: Jika 7 baris CMS mengembalikan hitungan [412, 390, 405, 388, 395, 401, 392], berapa estimasi frekuensi yang diambil CMS.QUERY? (Jawab: nilai minimumnya, yaitu 388).</p>
<h4>Batas Cakupan</h4><p>Fokus pada CMS untuk estimasi frekuensi aproksimatif (modul RedisBloom / Redis Stack); pelacakan hot-key server dibahas pada Bab 19.</p>
<h4>Keterkaitan</h4><p>Melengkapi spektrum struktur probabilistik bersama HyperLogLog dan Bloom Filter.</p>
<h4>Kesalahan umum</h4><p>Memakai Count-Min Sketch untuk penagihan kuota berbayar per hit yang menuntut hitungan eksak.</p>
  <p><strong>Sumber:</strong> Cormode, G., &amp; Muthukrishnan, S. (2005). An improved data stream summary: the count-min sketch and its applications. Journal of Algorithms; Redis Inc. (2024). Count-Min Sketch Docs.</p>
</details>
<details>
<summary><h3>E. T-Digest dan Pemilihan Struktur Probabilistik dalam Praktik</h3></summary>
<p><strong>Catatan:</strong> Fokus: T-Digest dan Pemilihan Struktur Probabilistik dalam Praktik.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu memilih struktur probabilistik yang tepat (HyperLogLog, Bloom/Cuckoo, CMS, T-Digest) sesuai pertanyaan analitik bisnis.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Konsep T-Digest (TDIGEST.ADD, TDIGEST.QUANTILE) untuk menghitung persentil P95/P99 latensi secara streaming</li>
<li>Matriks pemilihan: kardinalitas unik vs keanggotaan vs frekuensi vs kuantil</li>
<li>Strategi kombinasi dengan struktur deterministik untuk akurasi hibrida</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Persentil P99 = nilai q di mana 99% sampel &lt;= q; T-Digest menjaga akurasi lebih tinggi pada ekor distribusi (P01 dan P99) dibanding P50.</p>
<h4>Rumus &amp; prosedur</h4><p>Jika target SLA aplikasi P99 &lt;= 50 ms dengan 1 juta sampel per menit, T-Digest menyimpannya dalam beberapa kilobita centroid terkompresi alih-alih array 8 MB.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Dashboard pemantauan API mencatat latensi tiap gateway dengan TDIGEST.ADD lat:checkout 18.4 lalu membaca P95 dan P99 secara langsung tiap 10 detik. Latihan: Struktur probabilistik apa yang tepat untuk: (1) cek ID penipuan masuk daftar hitam, (2) hitung pengunjung unik harian, (3) estimasi P99 latensi? (Jawab: 1. Bloom/Cuckoo Filter, 2. HyperLogLog, 3. T-Digest).</p>
<h4>Batas Cakupan</h4><p>Menutup Bab 6; tidak membahas analitik OLAP historis gudang data.</p>
<h4>Keterkaitan</h4><p>Menutup blok struktur data (Bab 2-6) dan membuka blok pola caching serta manajemen memori (Bab 7-8).</p>
<h4>Kesalahan umum</h4><p>Menggabungkan sampel persentil P99 dari beberapa node dengan mengambil rata-rata aritmetika; T-Digest mendukung TDIGEST.MERGE yang benar secara matematis.</p>
  <p><strong>Sumber:</strong> Dunning, T., &amp; Ertl, O. (2021). Computing Extremely Accurate Quantiles Using t-Digests. Software Impacts; Redis Inc. (2024). T-Digest Docs.</p>
</details>
</details>

<details>
<summary><h2>Bab 7: Pola Caching, TTL, dan Pencegahan Cache Stampede</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas strategi integrasi Redis sebagai lapisan cache terhadap basis data primer, pola pembaruan serta invalidasi data, serta teknik rekayasa keandalan untuk mencegah fenomena Cache Stampede, Penetration, dan Avalanche.</p>
<details>
<summary><h3>A. Pola Cache-Aside (Lazy Loading) dan Trade-Off Konsistensi</h3></summary>
<p><strong>Catatan:</strong> Fokus: Pola Cache-Aside (Lazy Loading) dan Trade-Off Konsistensi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu mengimplementasikan pola Cache-Aside secara benar beserta urutan pembaruan dan penghapusan kunci yang meminimalkan stale data.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Alur baca: cek Redis -&gt; jika miss baca RDBMS -&gt; tulis ke Redis dengan TTL -&gt; kembalikan hasil</li>
<li>Alur tulis: perbarui RDBMS terlebih dahulu lalu DEL kunci cache (bukan menimpa cache)</li>
<li>Masalah race condition baca-tulis serentak dan teknik delayed double delete</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Hit Ratio H = N_hit / (N_hit + N_miss); Latensi efektif L_eff = H * L_redis + (1 - H) * (L_redis + L_db).</p>
<h4>Rumus &amp; prosedur</h4><p>Jika H = 0,92, L_redis = 0,5 ms, L_db = 25 ms, maka L_eff = 0,92*0,5 + 0,08*25,5 = 2,5 ms (10x lebih cepat dibanding tanpa cache).</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Saat admin mengubah harga barang di PostgreSQL, layanan langsung memanggil DEL prod:402 daripada SET prod:402 karena dua pembaruan berurutan bisa membuat cache tertimpa nilai lama akibat jaringan. Latihan: Mengapa memperbarui DB lalu menghapus cache umumnya lebih aman daripada memperbarui cache dulu lalu DB? (Jawab: jika DB gagal commit, cache tidak terlanjur menyimpan data yang tidak pernah tersimpan di DB).</p>
<h4>Batas Cakupan</h4><p>Fokus pada pola Cache-Aside pada lapisan aplikasi; sinkronisasi via CDC Debezium dibahas singkat pada batas integrasi saja.</p>
<h4>Keterkaitan</h4><p>Melanjutkan penggunaan dasar String/Hash (Bab 2-3) menjadi arsitektur caching aplikasi.</p>
<h4>Kesalahan umum</h4><p>Melakukan DEL cache sebelum COMMIT transaksi DB selesai, sehingga thread baca lain langsung mengisi ulang cache dengan data lama sebelum COMMIT.</p>
  <p><strong>Sumber:</strong> Kleppmann, M. (2017). Designing Data-Intensive Applications (Bab 1 &amp; 11). O'Reilly Media; Redis Inc. (2024). Caching Patterns &amp; Strategies.</p>
</details>
<details>
<summary><h3>B. Pola Read-Through, Write-Through, dan Write-Behind</h3></summary>
<p><strong>Catatan:</strong> Fokus: Pola Read-Through, Write-Through, dan Write-Behind.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu membandingkan pola Read-Through, Write-Through, dan Write-Behind untuk memilih arsitektur sinkronisasi sesuai toleransi kehilangan data.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Perbedaan tanggung jawab aplikasi vs penyedia cache pada Read-Through dan Write-Through</li>
<li>Mekanisme Write-Behind (Write-Back): tulis ke Redis lalu flush asinkron berkala ke basis data</li>
<li>Risiko kehilangan data pada Write-Behind jika Redis mati sebelum flush</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Faktor reduksi tulis Write-Behind: R_write = N_updates_in_window / N_flushes (misal 1.000 increment counter di-flush setiap 5 detik).</p>
<h4>Rumus &amp; prosedur</h4><p>Jika tombol 'Like' menerima 5.000 klik dalam 10 detik pada 1 pos, Write-Through memicu 5.000 UPDATE DB, sedangkan Write-Behind cukup 1 UPDATE DB bernilai +5.000.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Sistem penghitung tayangan video mencatat INCR views:vid_99 di Redis dan pekerja latar memindahkannya ke PostgreSQL setiap 30 detik. Latihan: Kapan Write-Behind dilarang keras digunakan? (Jawab: pada mutasi saldo keuangan atau stok barang kritis yang tidak boleh hilang apabila node Redis padam mendadak).</p>
<h4>Batas Cakupan</h4><p>Membahas pola caching; detail ketahanan disk RDB/AOF Redis dibahas pada Bab 13-14.</p>
<h4>Keterkaitan</h4><p>Melengkapi Subbab A dengan spektrum penuh pola sinkronisasi cache.</p>
<h4>Kesalahan umum</h4><p>Menerapkan Write-Behind untuk data transaksional tanpa antrean persisten atau mekanisme pemulihan ulang saat crash.</p>
  <p><strong>Sumber:</strong> Carlson, J. L. (2013). Redis in Action (Bab 1 &amp; 7). Manning Publications; Redis Inc. (2024). Write-Through vs Write-Behind Caching.</p>
</details>
<details>
<summary><h3>C. Cache Stampede (Thundering Herd) dan Proteksi Mutex</h3></summary>
<p><strong>Catatan:</strong> Fokus: Cache Stampede (Thundering Herd) dan Proteksi Mutex.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu mencegah lonjakan ribuan kueri serentak ke basis data ketika sebuah hot-key populer mengalami kedaluwarsa.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Mekanisme terjadinya Cache Stampede saat TTL kunci panas habis di jam sibuk</li>
<li>Mitigasi memakai distributed mutex (SET lock:key token NX PX) agar hanya 1 thread yang merekonstruksi cache</li>
<li>Penanganan thread tunggu: backoff singkat atau mengembalikan data basi (stale-while-revalidate)</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Beban lonjakan tanpa proteksi = QPS_hotkey * T_rebuild_db. Jika QPS = 5.000 dan rebuild DB = 0,4 detik, 2.000 kueri identik menghantam DB sekaligus.</p>
<h4>Rumus &amp; prosedur</h4><p>Dengan mutex SET lock:prod:1 uid NX PX 2000, hanya 1 proses mengeksekusi kueri DB sementara 1.999 proses lain menunggu 20 ms lalu membaca ulang cache yang sudah terisi.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Halaman depan situs berita (10.000 hit/detik) memakai kunci lock:homepage dengan TTL 2 detik dan mekanisme stale-while-revalidate agar pengguna tetap mendapat versi lama 1 detik sementara 1 worker memperbarui cache di latar belakang. Latihan: Apa yang terjadi jika thread pemegang lock crash sebelum mengisi cache dan lock tidak punya TTL? (Jawab: deadlock permanen bagi seluruh pembaca hingga lock dihapus manual).</p>
<h4>Batas Cakupan</h4><p>Membahas proteksi stampede via mutex aplikasi; pendekatan probabilistik dibahas pada Subbab D.</p>
<h4>Keterkaitan</h4><p>Menggunakan teknik mutex dari Bab 2 Subbab D untuk melindungi basis data primer.</p>
<h4>Kesalahan umum</h4><p>Membuat seluruh 2.000 thread menunggu dengan polling ketat 1 ms tanpa jeda eksponensial, yang justru membanjiri Redis.</p>
  <p><strong>Sumber:</strong> Vattani, A., Chierichetti, F., &amp; Lowenstein, K. (2015). Optimal Probabilistic Cache Stampede Prevention. VLDB 8(8).</p>
</details>
<details>
<summary><h3>D. Probabilistic Early Expiration (Algoritma XFetch)</h3></summary>
<p><strong>Catatan:</strong> Fokus: Probabilistic Early Expiration (Algoritma XFetch).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menerapkan pembaruan cache probabilistik sebelum TTL habis (algoritma XFetch) tanpa memerlukan penguncian mutex sama sekali.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Konsep pembaruan proaktif berdasarkan sisa TTL dan biaya waktu komputasi ulang (delta)</li>
<li>Formula keputusan XFetch: waktu_sekarang - delta * beta * ln(rand()) &gt;= waktu_kedaluwarsa</li>
<li>Keunggulan bebas lock dibanding mutex pada lingkungan multi-region atau latensi tinggi</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Syarat recompute awal: t_now - delta * beta * ln(u) &gt;= t_expiry, dengan u ~ Uniform(0,1), delta = durasi rebuild terakhir, beta &gt;= 1 (default 1,0).</p>
<h4>Rumus &amp; prosedur</h4><p>Jika delta = 0,5 detik, beta = 1, dan sisa TTL = 2 detik, peluang sebuah permintaan memicu rebuild awal adalah exp(-2 / 0,5) = exp(-4) = ~1,83%.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Katalog promo berbiaya kueri 800 ms (delta = 0,8) menyimpan nilai beserta metadata (value, delta, expiry) di Redis. Sekitar 2 detik sebelum kedaluwarsa, tepat satu pembaca acak bernilai ln(u) besar terpilih memperbarui cache lebih awal sehingga TTL selalu segar. Latihan: Mengapa nilai beta yang terlalu besar (misal 5) berisiko? (Jawab: memicu pembaruan awal terlalu dini dan terlalu sering sehingga membebani DB).</p>
<h4>Batas Cakupan</h4><p>Fokus pada algoritma XFetch sisi aplikasi; tidak memerlukan modul tambahan di server Redis.</p>
<h4>Keterkaitan</h4><p>Alternatif bebas-lock atas Subbab C.</p>
<h4>Kesalahan umum</h4><p>Mengatur beta = 0 pada implementasi XFetch, yang menonaktifkan efek probabilistik sepenuhnya dan mengembalikan risiko stampede.</p>
  <p><strong>Sumber:</strong> Vattani, A., Chierichetti, F., &amp; Lowenstein, K. (2015). Optimal Probabilistic Cache Stampede Prevention. Proceedings of the VLDB Endowment, 8(8), 886-897.</p>
</details>
<details>
<summary><h3>E. Pertahanan terhadap Cache Penetration dan Cache Avalanche</h3></summary>
<p><strong>Catatan:</strong> Fokus: Pertahanan terhadap Cache Penetration dan Cache Avalanche.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu membedakan dan memitigasi serangan/anomali Cache Penetration (kunci tak pernah ada) serta Cache Avalanche (kedaluwarsa massal).</p>
<h4>Poin bahasan</h4>
<ul>
<li>Cache Penetration: kueri ID fiktif terus menembus cache ke DB; mitigasi dengan Null-Caching (TTL pendek) dan Bloom Filter</li>
<li>Cache Avalanche: ribuan kunci habis TTL bersamaan atau klaster gagal; mitigasi dengan TTL Jitter dan Circuit Breaker</li>
<li>Integrasi lapisan proteksi di API Gateway dan Redis</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>TTL dengan jitter: TTL_aktual = TTL_dasar + random(-J, +J), misal 3600 + random(-300, +300) detik.</p>
<h4>Rumus &amp; prosedur</h4><p>Jika 50.000 kunci produk dimuat saat warmup jam 02:00 dengan TTL_dasar 3600 s tanpa jitter, seluruhnya kedaluwarsa di detik 03:00:00; dengan J = 600 s, beban tersebar rata ~41 kunci/detik selama 20 menit.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Peretas mengirim 5.000 permintaan/detik untuk user_id = -999999. Dengan menyimpan penanda '__NULL__' ber-TTL 60 detik atau menyaring lewat Bloom Filter (Bab 6), 0 kueri menembus ke PostgreSQL. Latihan: Mengapa penanda '__NULL__' wajib diberi TTL jauh lebih pendek (misal 30-60 detik) daripada data valid (misal 3600 detik)? (Jawab: agar jika ID tersebut nanti benar-benar dibuat, data barunya tidak tertahan terlalu lama sebagai null).</p>
<h4>Batas Cakupan</h4><p>Menghubungkan Bloom Filter (Bab 6) dan siklus TTL (Bab 2) menjadi arsitektur pertahanan cache.</p>
<h4>Keterkaitan</h4><p>Melengkapi spektrum kegagalan cache sebelum membahas penuhnya memori di Bab 8.</p>
<h4>Kesalahan umum</h4><p>Mengabaikan validasi format ID di API sebelum menyentuh Redis atau Bloom Filter, sehingga permintaan sampah berulang tetap menghabiskan slot koneksi.</p>
  <p><strong>Sumber:</strong> Redis Inc. (2024). Caching Best Practices &amp; Anti-Patterns. redis.io/docs.</p>
</details>
<details>
<summary><h3>F. Client-Side Caching dan Invalidation Tracking di RESP3</h3></summary>
<p><strong>Catatan:</strong> Fokus: Client-Side Caching dan Invalidation Tracking di RESP3.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu memanfaatkan fitur Server-Assisted Client-Side Caching pada Redis 6+ untuk meniadakan bahkan RTT jaringan lokal pada data ultra-panas.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Mode Default (melacak kunci yang dibaca klien) vs Mode Broadcasting (prefiks BCAST)</li>
<li>Pesan invalidation push melalui protokol RESP3 (atau saluran khusus pada RESP2)</li>
<li>Kesesuaian untuk hot-key berasio baca &gt; 99% dengan ukuran kecil (misal konfigurasi fitur/kurs)</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>CLIENT TRACKING ON [PREFIX pref ...] [BCAST]; latensi pembacaan dari RAM lokal aplikasi ~100 ns vs 0,3 ms RTT Redis.</p>
<h4>Rumus &amp; prosedur</h4><p>Pada layanan berskala 100.000 QPS untuk 10 kunci konfigurasi global, Client-Side Caching memangkas lalu lintas Redis hampir 100% selama tidak ada mutasi.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Layanan gateway mengaktifkan CLIENT TRACKING ON BCAST PREFIX cfg: untuk menyimpan konfigurasi biaya admin di memori lokal Go/Java, dan otomatis menghapus cache lokal seketika saat Redis mengirim pesan invalidasi jika ada admin mengubah tarif. Latihan: Apa risiko mengaktifkan Client-Side Caching mode Default tanpa BCAST pada server Redis dengan jutaan kunci berbeda? (Jawab: tabel pelacakan invalidasi di RAM server Redis membengkak seiring jumlah kunci yang dilacak).</p>
<h4>Batas Cakupan</h4><p>Terbatas pada Redis &gt;= 6.0 dengan dukungan driver RESP3; tidak menggantikan Redis untuk data yang sangat sering berubah.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 7 dengan teknik caching paling mutakhir; berlanjut ke Bab 8 untuk eviksi dan memori.</p>
<h4>Kesalahan umum</h4><p>Menggunakan mode Default CLIENT TRACKING untuk seluruh kunci dinamis per-pengguna tanpa membatasi ukuran cache lokal aplikasi, yang memicu OOM di server aplikasi.</p>
  <p><strong>Sumber:</strong> Redis Inc. (2024). Client-side Caching in Redis. redis.io/docs.</p>
</details>
</details>

<details>
<summary><h2>Bab 8: Manajemen Memori, Fragmentasi, dan Kebijakan Eviksi</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan mekanisme pengendalian batas RAM Redis (maxmemory), delapan kebijakan eviksi beserta algoritma aproksimasi LRU dan Morris counter LFU, serta diagnosis fragmentasi memori jemalloc.</p>
<details>
<summary><h3>A. Parameter maxmemory dan Delapan Kebijakan Eviksi Redis</h3></summary>
<p><strong>Catatan:</strong> Fokus: Parameter maxmemory dan Delapan Kebijakan Eviksi Redis.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menetapkan batas maxmemory yang aman di bawah RAM fisik server serta memilih salah satu dari delapan kebijakan eviksi sesuai peran Redis.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Peran maxmemory dan cadangan RAM wajib untuk OS, buffer replikasi, dan Copy-on-Write</li>
<li>Perbandingan noeviction, allkeys-lru, volatile-lru, allkeys-lfu, volatile-lfu, allkeys-random, volatile-random, dan volatile-ttl</li>
<li>Perbedaan ruang lingkup allkeys (semua kunci) vs volatile (hanya kunci ber-TTL)</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Rekomendasi batas aman: maxmemory &lt;= 0,65 sampai 0,75 * RAM_total jika memakai RDB/AOF/Replikasi; noeviction mengembalikan error OOM saat penuh.</p>
<h4>Rumus &amp; prosedur</h4><p>Pada server 16 GB RAM yang menjalankan AOF/RDB aktif, batas maxmemory aman disetel ke ~10-11 GB agar ruang cadangan ~5 GB siap menampung lonjakan CoW.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Klaster Redis khusus antrean tugas wajib memakai noeviction agar tugas tidak terhapus diam-diam saat RAM penuh, sedangkan klaster cache murni memakai allkeys-lfu atau allkeys-lru. Latihan: Apa yang terjadi jika maxmemory-policy disetel ke volatile-lru tetapi mayoritas kunci di Redis tidak memiliki TTL? (Jawab: Redis gagal menemukan kandidat untuk dieviksi dan bertindak seperti noeviction saat ruang habis).</p>
<h4>Batas Cakupan</h4><p>Fokus pada pengelolaan batas RAM internal Redis. Perencanaan kapasitas CoW saat BGSAVE dibahas lebih detail pada Bab 13.</p>
<h4>Keterkaitan</h4><p>Melanjutkan siklus TTL (Bab 2 &amp; 7) dengan mekanisme pembersihan akibat tekanan memori.</p>
<h4>Kesalahan umum</h4><p>Memakai kebijakan default noeviction pada server cache murni tanpa pemantauan, yang membuat seluruh perintah SET aplikasi mendadak gagal dengan error OOM.</p>
  <p><strong>Sumber:</strong> Redis Inc. (2024). Key Eviction &amp; Memory Management. redis.io/docs.</p>
</details>
<details>
<summary><h3>B. Algoritma Aproksimasi LRU dan Penyetelan maxmemory-samples</h3></summary>
<p><strong>Catatan:</strong> Fokus: Algoritma Aproksimasi LRU dan Penyetelan maxmemory-samples.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menjelaskan cara Redis mengaproksimasi Least Recently Used (LRU) menggunakan bit jam 24-bit dan sampel acak tanpa linked list global.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Alasan Redis tidak menyimpan doubly-linked list LRU sejati (hemat 16 byte pointer per kunci)</li>
<li>Penyimpanan 24-bit clock (resolusi 1 detik) di dalam field lru pada struct robj</li>
<li>Pengaruh parameter maxmemory-samples (default 5; nilai 10 mendekati LRU sejati)</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>maxmemory-samples default = 5; pada samples = 10 akurasi sangat mendekati LRU eksak dengan biaya CPU sedikit lebih tinggi.</p>
<h4>Rumus &amp; prosedur</h4><p>Setiap siklus eviksi mengambil K = maxmemory-samples kunci acak, menggabungkannya ke pool kandidat 16 elemen terbaik, lalu menghapus kunci dengan waktu idle terbesar.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Menaikkan maxmemory-samples dari 5 ke 10 pada instance cache berukuran 32 GB meningkatkan hit ratio sebesar ~1,5% pada beban kerja dengan distribusi Zipf, tanpa lonjakan latensi berarti. Latihan: Mengapa Redis menyimpan timestamp akses 24-bit (resolusi detik) alih-alih pointer linked-list? (Jawab: menghemat 2 pointer 64-bit = 16 byte per kunci dan menghindari mutasi pointer di setiap operasi baca).</p>
<h4>Batas Cakupan</h4><p>Membahas internal LRU Redis; perbandingan keputusan LRU vs LFU dibahas pada Subbab C.</p>
<h4>Keterkaitan</h4><p>Memperdalam mekanisme di balik kebijakan allkeys-lru dan volatile-lru dari Subbab A.</p>
<h4>Kesalahan umum</h4><p>Menyetel maxmemory-samples = 100 di produksi; biaya pemilihan sampel besar dapat memperlambat setiap perintah tulis saat memori penuh.</p>
  <p><strong>Sumber:</strong> Redis Inc. (2024). Using Redis as an LRU Cache. redis.io/docs.</p>
</details>
<details>
<summary><h3>C. Algoritma LFU: Pencacah Probabilistik Morris dan Faktor Peluruhan</h3></summary>
<p><strong>Catatan:</strong> Fokus: Algoritma LFU: Pencacah Probabilistik Morris dan Faktor Peluruhan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menyetel kebijakan LFU (Least Frequently Used) menggunakan counter logaritmik 8-bit dan parameter lfu-log-factor serta lfu-decay-time.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Pembagian 24-bit lru pada robj saat LFU aktif: 16 bit LDT (menit terakhir turun) + 8 bit counter logaritmik (0..255)</li>
<li>Cara kerja Morris counter: peluang naik berbanding terbalik dengan nilai counter saat ini</li>
<li>Penyetelan lfu-log-factor (default 10) dan lfu-decay-time (default 1 menit)</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Peluang inkremen p = 1 / ((counter - LFU_INIT_VAL) * lfu_log_factor + 1); nilai awal counter LFU_INIT_VAL = 5 (mencegah kunci baru langsung tergusur).</p>
<h4>Rumus &amp; prosedur</h4><p>Dengan lfu-log-factor = 10, counter 8-bit mencapai nilai 255 pada kisaran ~1 juta akses; dengan factor = 100, mencapai 255 pada ~10 juta akses.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Katalog e-commerce dengan ribuan produk musiman memakai allkeys-lfu dan lfu-decay-time = 10 agar produk viral minggu lalu perlahan turun skornya dalam beberapa jam jika tidak lagi diakses, sehingga item tren baru bisa masuk. Latihan: Mengapa kunci baru di LFU langsung diberi counter awal 5 bukan 0? (Jawab: agar kunci yang baru ditulis tidak langsung kalah skor dan segera terhapus pada eviksi pertama sebelum sempat diakses ulang).</p>
<h4>Batas Cakupan</h4><p>Fokus pada LFU di Redis 4.0+. Analisis trafik jangka panjang tetap berada di ranah observabilitas (Bab 19).</p>
<h4>Keterkaitan</h4><p>Melengkapi Subbab B dalam memilih antara kebaruan (LRU) dan frekuensi (LFU).</p>
<h4>Kesalahan umum</h4><p>Memakai LFU pada beban kerja dengan pola akses yang berganti drastis setiap menit tanpa menurunkan lfu-decay-time.</p>
  <p><strong>Sumber:</strong> Redis Inc. (2024). Redis LFU Eviction &amp; Morris Counter. redis.io/docs; Morris, R. (1978). Counting Large Numbers of Events in Small Registers. CACM.</p>
</details>
<details>
<summary><h3>D. Fragmentasi Memori jemalloc dan Active Defragmentation</h3></summary>
<p><strong>Catatan:</strong> Fokus: Fragmentasi Memori jemalloc dan Active Defragmentation.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu membaca rasio fragmentasi memori (mem_fragmentation_ratio) dan menangani pembengkakan RSS akibat alokator jemalloc.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Perbedaan used_memory (data + overhead Redis) vs used_memory_rss (memori fisik dialokasikan OS)</li>
<li>Penyebab fragmentasi eksternal: penghapusan massal kunci berukuran tak seragam atau pembaruan panjang string</li>
<li>Pengaktifan activedefrag yes serta ambang active-defrag-ignore-bytes dan active-defrag-threshold-lower</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>mem_fragmentation_ratio = used_memory_rss / used_memory; rentang sehat = 1,03 sampai 1,50.</p>
<h4>Rumus &amp; prosedur</h4><p>Jika ratio &gt; 1,50 dan (used_memory_rss - used_memory) signifikan (misal &gt; 100 MB), terjadi fragmentasi tinggi; jika ratio &lt; 1,0, OS sedang melakukan swap ke disk (berbahaya!).</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Setelah menghapus 20 juta kunci lama secara acak, INFO memory menunjukkan used_memory = 4 GB namun used_memory_rss = 8,2 GB (rasio 2,05). Mengaktifkan activedefrag yes dengan batas CPU 1%-25% memadatkan halaman jemalloc di latar belakang hingga rasio turun ke 1,15. Latihan: Apa arti mem_fragmentation_ratio = 0,85 pada server produksi? (Jawab: sebagian memori Redis telah di-swap ke disk oleh OS, yang akan melumpuhkan latensi sub-milidetik).</p>
<h4>Batas Cakupan</h4><p>Fokus pada perilaku alokator jemalloc di Linux. Pengaturan sistem operasi lain (seperti Transparent Huge Pages) dibahas pada Subbab E.</p>
<h4>Keterkaitan</h4><p>Menghubungkan konsumsi RAM struktur data (Bab 3-5) ke perilaku fisik sistem operasi.</p>
<h4>Kesalahan umum</h4><p>Membiarkan swap aktif atau mengaktifkan activedefrag dengan ambang CPU terlalu agresif sehingga memakan waktu thread utama.</p>
  <p><strong>Sumber:</strong> Redis Inc. (2024). Memory Fragmentation &amp; Active Defragmentation. redis.io/docs.</p>
</details>
<details>
<summary><h3>E. Penyetelan OS Linux: Overcommit Memory, THP, dan Swap</h3></summary>
<p><strong>Catatan:</strong> Fokus: Penyetelan OS Linux: Overcommit Memory, THP, dan Swap.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menyiapkan parameter kernel Linux yang wajib diterapkan sebelum menjalankan Redis di produksi.</p>
<h4>Poin bahasan</h4>
<ul>
<li>vm.overcommit_memory = 1 agar fork() BGSAVE tidak ditolak kernel meski RAM virtual &gt; RAM fisik tersisa</li>
<li>Menonaktifkan Transparent Huge Pages (THP) yang memicu lonjakan latensi CoW dari 4 KB ke 2 MB per halaman</li>
<li>Penonaktifan swap (vm.swappiness = 0 atau swapoff) serta batas somaxconn dan tcp-backlog</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>vm.overcommit_memory = 1; THP = never (/sys/kernel/mm/transparent_hugepage/enabled); net.core.somaxconn &gt;= 512 (atau 2048).</p>
<h4>Rumus &amp; prosedur</h4><p>Saat THP aktif (halaman 2 MB), satu perubahan 100 byte selama BGSAVE memaksa kernel menyalin seluruh halaman 2 MB alih-alih 4 KB (512x lebih mahal dalam RAM dan CPU!).</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Sebuah server Redis mengalami lonjakan latensi P99 dari 0,8 ms menjadi 350 ms setiap kali BGSAVE berjalan. Setelah menonaktifkan THP (echo never) dan mengatur vm.overcommit_memory = 1, latensi P99 kembali stabil di &lt; 2 ms. Latihan: Mengapa vm.overcommit_memory = 0 sering menyebabkan BGSAVE gagal pada instance Redis yang memakai &gt; 50% RAM? (Jawab: kernel mengira proses anak fork() akan menggandakan seluruh ruang alamat RAM secara langsung dan menolaknya).</p>
<h4>Batas Cakupan</h4><p>Berfokus pada konfigurasi kernel Linux untuk Redis; topik kontainerisasi Kubernetes berada di luar cakupan buku ini.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 8 dan menjadi prasyarat operasional bagi Bab 13 (Persistensi RDB &amp; fork CoW).</p>
<h4>Kesalahan umum</h4><p>Menjalankan Redis di produksi dengan Transparent Huge Pages aktif dan vm.overcommit_memory = 0 bawaan distro Linux.</p>
  <p><strong>Sumber:</strong> Redis Inc. (2024). Redis Administration &amp; Linux Kernel Tuning. redis.io/docs.</p>
</details>
</details>

<details>
<summary><h2>Bab 9: Pipelining, Transaksi MULTI/EXEC, dan Optimistic Locking</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas teknik peningkatan throughput jaringan melalui pipelining, semantik transaksi Redis dengan MULTI/EXEC yang berbeda dari ACID RDBMS, serta mekanisme Optimistic Locking memakai WATCH.</p>
<details>
<summary><h3>A. Pipelining: Memangkas Overhead RTT Jaringan</h3></summary>
<p><strong>Catatan:</strong> Fokus: Pipelining: Memangkas Overhead RTT Jaringan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menggunakan pipelining untuk mengirim ribuan perintah dalam satu paket TCP dan meningkatkan throughput 10-50 kali lipat.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Perbedaan eksekusi serial (1 perintah = 1 RTT) vs pipelined (N perintah = 1 RTT)</li>
<li>Ukuran batch pipeline optimal (umumnya 100-1.000 perintah per batch) agar tidak memblokir memori output buffer</li>
<li>Pipelining bukan transaksi: perintah lain dari klien berbeda dapat menyela di antara batch</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Percepatan teoretis S_p ~ min(N_batch, T_rtt / T_cmd); ukuran batch aman umumnya 100 sampai 500 perintah per flush.</p>
<h4>Rumus &amp; prosedur</h4><p>Jika RTT = 0,5 ms dan eksekusi 1 perintah = 5 us, 1.000 perintah serial butuh 500 ms, sedangkan 1 pipeline butuh 0,5 ms + 5 ms = 5,5 ms (~90x lebih cepat).</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Proses impor harian 100.000 kunci produk memakai batch pipeline isi 500 perintah HSET per kirim hanya butuh 200 putaran jaringan (~1,2 detik) dibanding ~50 detik jika dikirim satu per satu. Latihan: Mengapa mengirim 1 juta perintah sekaligus dalam satu pipeline tunggal tidak disarankan? (Jawab: menghabiskan memori query buffer dan client output buffer di server Redis serta berisiko memicu timeout).</p>
<h4>Batas Cakupan</h4><p>Fokus pada pipelining lapis klien; eksekusi multi-perintah tanpa menyela klien lain dibahas pada Subbab B dan Bab 10.</p>
<h4>Keterkaitan</h4><p>Penerapan langsung pemahaman RTT dan RESP dari Bab 1.</p>
<h4>Kesalahan umum</h4><p>Mengira perintah di dalam pipeline dieksekusi sebagai satu transaksi atomik yang tidak dapat disela oleh klien lain.</p>
  <p><strong>Sumber:</strong> Redis Inc. (2024). Using Pipelining to Speed Up Redis Queries. redis.io/docs; Carlson, J. L. (2013). Redis in Action (Bab 4).</p>
</details>
<details>
<summary><h3>B. Anatomi Transaksi MULTI, EXEC, dan DISCARD</h3></summary>
<p><strong>Catatan:</strong> Fokus: Anatomi Transaksi MULTI, EXEC, dan DISCARD.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menggunakan blok MULTI/EXEC untuk mengeksekusi sekelompok perintah secara berurutan tanpa interupsi klien lain, serta memahami batas tidak adanya rollback.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Tahap antrean (QUEUED) setelah MULTI hingga eksekusi serentak pada EXEC</li>
<li>Pembatalan antrean menggunakan DISCARD</li>
<li>Perbedaan krusial dengan transaksi RDBMS: Redis TIDAK mendukung rollback jika ada perintah gagal saat runtime</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Kompleksitas antrean = O(1) per perintah; seluruh antrean dieksekusi atomik berurutan pada EXEC tanpa jeda konteks.</p>
<h4>Rumus &amp; prosedur</h4><p>Dua jenis kesalahan: (1) kesalahan sintaks sebelum EXEC membatalkan seluruh transaksi (EXECABORT); (2) kesalahan tipe data saat runtime hanya menggagalkan perintah tersebut sementara perintah lain tetap berjalan.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Memindahkan item antar dua daftar memakai MULTI; LREM src 1 item; LPUSH dst item; EXEC memastikan tidak ada pembaca luar melihat item hilang dari kedua daftar secara bersamaan. Latihan: Jika di dalam MULTI/EXEC terdapat INCR string_teks diikuti SET flag 1, apakah SET flag 1 tetap dieksekusi? (Jawab: ya, karena Redis tidak melakukan rollback pada runtime error).</p>
<h4>Batas Cakupan</h4><p>Membahas transaksi single-node/single-slot; transaksi lintas shard di Redis Cluster tidak didukung kecuali semua kunci berada di slot yang sama (Bab 17).</p>
<h4>Keterkaitan</h4><p>Melanjutkan Subbab A; menjadi dasar Compare-And-Set di Subbab C.</p>
<h4>Kesalahan umum</h4><p>Mengandalkan MULTI/EXEC untuk mengembalikan kondisi sebelumnya (rollback) apabila salah satu perintah di tengah gagal secara semantik.</p>
  <p><strong>Sumber:</strong> Redis Inc. (2024). Redis Transactions Documentation. redis.io/docs.</p>
</details>
<details>
<summary><h3>C. Optimistic Locking dengan WATCH (Compare-And-Set)</h3></summary>
<p><strong>Catatan:</strong> Fokus: Optimistic Locking dengan WATCH (Compare-And-Set).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu mengimplementasikan transaksi bersyarat (Check-And-Set) menggunakan WATCH agar pembaruan gagal aman apabila kunci diubah klien lain.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Mekanisme WATCH key sebelum membaca nilai dan memulai MULTI</li>
<li>Deteksi modifikasi eksternal: EXEC mengembalikan nil (null array) sehingga klien harus melakukan retry dengan backoff</li>
<li>Pembersihan pengawasan otomatis saat EXEC/DISCARD atau eksplisit dengan UNWATCH</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Pola CAS: WATCH k -&gt; val = GET k -&gt; hitung val_baru -&gt; MULTI -&gt; SET k val_baru -&gt; EXEC (ulangi jika nil).</p>
<h4>Rumus &amp; prosedur</h4><p>Jika probabilitas konflik per percobaan adalah p_c, rata-rata jumlah percobaan sukses = 1 / (1 - p_c). Bila p_c &gt; 0,3, pertimbangkan skrip Lua (Bab 10).</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Pengurangan stok promo terbatas: klien memanggil WATCH stok:item1; cek stok &gt;= qty; lalu MULTI -&gt; DECRBY stok:item1 qty -&gt; EXEC. Jika pembeli lain lebih dulu memotong stok, EXEC mengembalikan nil sehingga klien membaca ulang stok terbaru. Latihan: Apa yang terjadi jika klien menjalankan WATCH k, membaca k = 10, lalu berubah pikiran dan tidak jadi transaksi? (Jawab: panggil UNWATCH agar koneksi tidak terus memantau kunci k).</p>
<h4>Batas Cakupan</h4><p>Cocok untuk tingkat kontensi rendah hingga menengah; untuk kontensi sangat tinggi pada satu kunci panas, skrip Lua (Bab 10) menghilangkan putaran retry jaringan.</p>
<h4>Keterkaitan</h4><p>Menyempurnakan Subbab B dengan kondisi pembacaan-sebelum-tulis.</p>
<h4>Kesalahan umum</h4><p>Memanggil WATCH di dalam blok MULTI (akan menghasilkan error) atau tidak menyiapkan loop retry saat EXEC mengembalikan nil.</p>
  <p><strong>Sumber:</strong> Carlson, J. L. (2013). Redis in Action (Bab 4: Keeping Data Safe and Ensuring Performance); Redis Inc. (2024). Transactions &amp; WATCH.</p>
</details>
<details>
<summary><h3>D. Connection Pooling dan Pencegahan Head-of-Line Blocking</h3></summary>
<p><strong>Catatan:</strong> Fokus: Connection Pooling dan Pencegahan Head-of-Line Blocking.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu merancang ukuran connection pool di aplikasi serta memisahkan koneksi perintah cepat dari perintah pemblokir atau batch besar.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Karakteristik koneksi TCP tunggal vs pool koneksi pada aplikasi multi-thread</li>
<li>Bahaya mencampur perintah pemblokir (BLPOP, XREAD BLOCK) pada pool perintah reguler</li>
<li>Penyebab Head-of-Line Blocking oleh Big-Key atau perintah O(N)</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Ukuran pool per worker: P_pool disesuaikan dengan konkurensi thread aplikasi (misal 10-50 koneksi per pod, bukan ribuan).</p>
<h4>Rumus &amp; prosedur</h4><p>Jika satu koneksi mengeksekusi BLPOP timeout 30 s di dalam pool berisi 10 koneksi, 10% kapasitas pool langsung terkunci sia-sia.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Layanan microservice memisahkan dua client Redis: pool utama (20 koneksi, timeout 200 ms) untuk GET/HSET cepat, dan koneksi khusus terdedikasi untuk XREADGROUP BLOCK 5000. Latihan: Mengapa membuka koneksi TCP baru per permintaan HTTP tanpa pooling melumpuhkan kinerja Redis? (Jawab: biaya TCP 3-way handshake + TLS handshake jauh melebihi waktu eksekusi Redis 0,2 ms dan cepat menghabiskan ephemeral ports).</p>
<h4>Batas Cakupan</h4><p>Fokus pada pola koneksi klien-server; detail TLS handshake dibahas pada Bab 18.</p>
<h4>Keterkaitan</h4><p>Menghubungkan Bab 1 Subbab E dan pola transaksi/pipeline di Bab 9.</p>
<h4>Kesalahan umum</h4><p>Membuka ribuan koneksi idle dari ratusan pod serverless tanpa batas maxclients atau idle timeout.</p>
  <p><strong>Sumber:</strong> Redis Inc. (2024). Redis Clients &amp; Connection Handling. redis.io/docs.</p>
</details>
<details>
<summary><h3>E. Matriks Keputusan: Pipeline vs MULTI/EXEC vs Skrip Lua</h3></summary>
<p><strong>Catatan:</strong> Fokus: Matriks Keputusan: Pipeline vs MULTI/EXEC vs Skrip Lua.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu memilih mekanisme batching dan atomisitas yang paling tepat di antara Pipeline, MULTI/EXEC, WATCH, dan skrip Lua.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Perbandingan RTT jaringan, isolasi antar-klien, dan kemampuan percabangan logika</li>
<li>Kapan MULTI/EXEC cukup (komposisi perintah tanpa cabang if/else bergantung hasil antara)</li>
<li>Kapan wajib berpindah ke Lua/Redis Functions (logika kondisional atomik tanpa retry)</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Kriteria: butuh hasil perintah ke-1 untuk perintah ke-2? Jika ya -&gt; WATCH+MULTI atau Lua; jika tidak dan tidak perlu isolasi -&gt; Pipeline; jika perlu isolasi tanpa cabang -&gt; MULTI/EXEC.</p>
<h4>Rumus &amp; prosedur</h4><p>Pipeline: 1 RTT, non-atomik. WATCH+MULTI: &gt;= 2 RTT, atomik optimistik. Lua/FCALL: 1 RTT, atomik deterministik.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Mengirim 100 email notifikasi antrean memakai Pipeline; memindahkan item antrean ke set aktif memakai MULTI/EXEC; memvalidasi kuota saldo lalu memotong saldo dalam 1 langkah memakai Lua. Latihan: Mengapa WATCH+MULTI sering lebih lambat daripada skrip Lua pada kunci sangat panas (flash sale)? (Jawab: pada kontensi tinggi, sebagian besar klien gagal pada EXEC dan harus mengulang RTT berkali-kali, sedangkan Lua mengeksekusinya langsung dalam 1 RTT).</p>
<h4>Batas Cakupan</h4><p>Menjadi jembatan langsung dari Bab 9 ke Bab 10 (Skrip Lua dan Redis Functions).</p>
<h4>Keterkaitan</h4><p>Menutup Bab 9 dan mengantar pembaca ke Bab 10.</p>
<h4>Kesalahan umum</h4><p>Memakai MULTI/EXEC tanpa WATCH sambil berharap hasil GET pertama di dalamnya bisa langsung dibaca oleh klien untuk memutuskan perintah kedua sebelum EXEC.</p>
  <p><strong>Sumber:</strong> Carlson, J. L. (2013). Redis in Action (Bab 4 &amp; 11); Redis Inc. (2024). Programmability Overview.</p>
</details>
</details>

<details>
<summary><h2>Bab 10: Skrip Lua, Redis Functions, dan Eksekusi Atomik Sisi Server</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan pemrograman sisi server di Redis menggunakan skrip Lua (EVAL/EVALSHA) dan Redis Functions (Redis 7.0+), meliputi aturan determinisme, pemisahan KEYS[] dan ARGV[], kompatibilitas klaster, serta perlindungan terhadap pemblokiran thread utama.</p>
<details>
<summary><h3>A. Dasar EVAL, EVALSHA, dan Atomisitas Eksekusi Skrip Lua</h3></summary>
<p><strong>Catatan:</strong> Fokus: Dasar EVAL, EVALSHA, dan Atomisitas Eksekusi Skrip Lua.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menulis, memuat, dan memanggil skrip Lua di Redis secara hemat bandwidth menggunakan EVALSHA.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Eksekusi atomik: tidak ada perintah atau skrip lain yang berjalan selama skrip Lua dieksekusi</li>
<li>Pemisahan ketat antara array KEYS (nama kunci) dan ARGV (parameter non-kunci)</li>
<li>Caching skrip di server lewat SCRIPT LOAD dan pemanggilan via SHA1 dengan EVALSHA</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>EVAL script numkeys key [key ...] arg [arg ...]; EVALSHA sha1 numkeys ... (menghemat pengiriman teks skrip berulang kali).</p>
<h4>Rumus &amp; prosedur</h4><p>Skrip 1.500 byte yang dipanggil 50.000 kali/detik dengan EVAL memakan 75 MB/detik bandwidth masuk, sedangkan EVALSHA (40 byte hash) hanya memakan 2 MB/detik.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Implementasi Token Bucket rate limiter yang membaca sisa token, menghitung pengisian ulang berdasar stempel waktu dari ARGV[1], dan memotong 1 token secara atomik dalam satu EVALSHA. Latihan: Mengapa semua nama kunci yang diakses skrip Lua wajib dilewatkan melalui KEYS[] alih-alih digabung sebagai string di dalam kode Lua? (Jawab: agar Redis Cluster dan ACL dapat memeriksa slot serta hak akses kunci sebelum skrip dijalankan).</p>
<h4>Batas Cakupan</h4><p>Fokus pada Lua 5.1 yang tertanam di Redis. Pembahasan Redis Functions versi 7+ diuraikan pada Subbab C.</p>
<h4>Keterkaitan</h4><p>Melanjutkan Matriks Keputusan Bab 9 Subbab E.</p>
<h4>Kesalahan umum</h4><p>Menyusun nama kunci secara dinamis di dalam Lua dari ARGV[] (misal 'user:' .. ARGV[1]), yang memicu error CROSSSLOT atau kegagalan replikasi/ACL.</p>
  <p><strong>Sumber:</strong> Redis Inc. (2024). Scripting with Lua. redis.io/docs; Carlson, J. L. (2013). Redis in Action (Bab 11).</p>
</details>
<details>
<summary><h3>B. Aturan Determinisme, Tipe Data Lua-RESP, dan Replikasi Skrip</h3></summary>
<p><strong>Catatan:</strong> Fokus: Aturan Determinisme, Tipe Data Lua-RESP, dan Replikasi Skrip.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menghindari jebakan konversi tipe data antara RESP dan Lua serta memahami dampak replikasi berbasis efek (effect replication).</p>
<h4>Poin bahasan</h4>
<ul>
<li>Konversi tipe: angka Lua adalah float64 (pecahan terpotong saat jadi integer RESP); false Lua menjadi nil RESP</li>
<li>Perbedaan redis.call() (melempar error ke klien) vs redis.pcall() (menangkap error sebagai tabel Lua)</li>
<li>Replikasi efek (sejak Redis 5.0+): replika menerima perintah mutasi hasil skrip, bukan eksekusi ulang skrip</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Indeks array Lua dimulai dari 1 (KEYS[1], ARGV[1]); batas integer aman tetap 2^53.</p>
<h4>Rumus &amp; prosedur</h4><p>Jika Redis mengembalikan Status Reply '+OK', di Lua bernilai tabel {ok='OK'}; jika nilai tidak ada (nil RESP), di Lua bernilai boolean false (bukan nil!).</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Mengecek kunci kosong di Lua wajib menulis `if not val then` atau `if val == false then`, bukan `if val == nil then`, karena bulk nil RESP dikonversi menjadi `false` di Lua. Latihan: Apa perbedaan perilaku transaksi bila skrip memanggil `redis.call('INCR', KEYS[1])` pada kunci berisi huruf dibanding `redis.pcall`? (Jawab: redis.call langsung menghentikan skrip dan mengembalikan error ke klien, sedangkan redis.pcall mengembalikan tabel error untuk ditangani skrip).</p>
<h4>Batas Cakupan</h4><p>Mencatat bahwa sejak Redis 5.0+, effect replication menggantikan script verbatim replication sebagai default sehingga timestamp lokal tidak lagi merusak replika.</p>
<h4>Keterkaitan</h4><p>Memperdalam keamanan kode dari Subbab A.</p>
<h4>Kesalahan umum</h4><p>Menulis `if redis.call('GET', KEYS[1]) == nil` di Lua; kondisi itu selalu false sehingga cabang kode kunci kosong tidak pernah berjalan.</p>
  <p><strong>Sumber:</strong> Redis Inc. (2024). Lua API &amp; Conversion Rules. redis.io/docs.</p>
</details>
<details>
<summary><h3>C. Redis Functions (Redis 7.0+): Pustaka Terkelola di Server</h3></summary>
<p><strong>Catatan:</strong> Fokus: Redis Functions (Redis 7.0+): Pustaka Terkelola di Server.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu memaketkan logika sisi server menjadi pustaka permanen memakai Redis Functions (FUNCTION LOAD, FCALL) yang bertahan lintas restart dan replikasi.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Kelemahan skrip EVAL ad-hoc: hilang saat SCRIPT FLUSH/restart, tidak terkelola sebagai artefak sistem</li>
<li>Arsitektur Redis Functions: pustaka bernama (library), pendaftaran fungsi dengan redis.register_function, dan pemanggilan FCALL / FCALL_RO</li>
<li>Persistensi otomatis fungsi di berkas RDB/AOF serta replikasi ke seluruh node replika</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>FUNCTION LOAD '#!lua name=mylib\nredis.register_function(...)' [REPLACE]; FCALL func_name numkeys ...; FCALL_RO untuk baca-saja.</p>
<h4>Rumus &amp; prosedur</h4><p>Penanda `#!lua name=...` wajib menjadi baris pertama; FCALL_RO memungkinkan eksekusi fungsi di node replika read-only.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Tim fintech mendaftarkan pustaka `ratelimit` berisi fungsi `sliding_window` saat deployment. Semua microservice memanggil `FCALL sliding_window 1 rl:user:12 60000 10` tanpa perlu menyimpan atau menyinkronkan kode Lua di setiap bahasa pemrograman klien. Latihan: Mengapa FCALL_RO berguna pada topologi dengan banyak replika baca? (Jawab: FCALL_RO menjamin fungsi tidak menulis data sehingga aman dijalankan di replika read-only untuk mendistribusikan beban baca).</p>
<h4>Batas Cakupan</h4><p>Berlaku khusus untuk Redis &gt;= 7.0; sistem yang masih memakai Redis 6.x harus tetap menggunakan EVALSHA.</p>
<h4>Keterkaitan</h4><p>Evolusi arsitektural dari Subbab A-B.</p>
<h4>Kesalahan umum</h4><p>Mengubah kode fungsi di produksi tanpa flag REPLACE atau tanpa menguji kompatibilitas mundur terhadap klien yang memanggil FCALL.</p>
  <p><strong>Sumber:</strong> Redis Inc. (2024). Redis Functions Documentation. redis.io/docs.</p>
</details>
<details>
<summary><h3>D. Batas Waktu Eksekusi, Pencegahan Blokir, dan Evaluasi Kinerja</h3></summary>
<p><strong>Catatan:</strong> Fokus: Batas Waktu Eksekusi, Pencegahan Blokir, dan Evaluasi Kinerja.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu mencegah skrip Lua/Functions melumpuhkan event loop Redis melalui pemantauan lua-time-limit dan pola pembatalan aman.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Parameter lua-time-limit / busy-reply-threshold (default 5000 ms)</li>
<li>Perilaku server saat batas terlampaui: menolak klien dengan error BUSY, hanya mengizinkan SCRIPT KILL / FUNCTION KILL atau SHUTDOWN NOSAVE</li>
<li>Larangan mutlak: skrip yang sudah melakukan operasi tulis tidak bisa dibatalkan dengan SCRIPT KILL</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>lua-time-limit = 5000 ms (bawaan); batas aman eksekusi skrip produksi umumnya &lt; 5 ms.</p>
<h4>Rumus &amp; prosedur</h4><p>Jika sebuah skrip memproses loop 50.000 elemen dalam 25 ms, throughput puncak server turun drastis menjadi maksimal 1 / 0,025 = 40 skrip/detik.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Skrip pembersihan batch memproses maksimal 200 entri per pemanggilan FCALL alih-alih seluruh set berisi 100.000 entri dalam satu loop, menjaga waktu eksekusi &lt; 1 ms. Latihan: Mengapa `SCRIPT KILL` ditolak Redis dengan pesan UNKILLABLE apabila skrip yang macet sudah menjalankan satu perintah `SET`? (Jawab: untuk menjaga sifat atomik agar basis data tidak berada dalam kondisi separuh termodifikasi).</p>
<h4>Batas Cakupan</h4><p>Fokus pada batasan runtime Lua/Functions; profil latensi umum dibahas di Bab 19.</p>
<h4>Keterkaitan</h4><p>Menghubungkan model single-threaded (Bab 1) dengan tanggung jawab penulisan skrip sisi server.</p>
<h4>Kesalahan umum</h4><p>Menulis loop tak terbatas atau pemindaian `KEYS *` di dalam skrip Lua setelah melakukan penulisan kunci, yang memaksa administrator mematikan proses dengan SHUTDOWN NOSAVE.</p>
  <p><strong>Sumber:</strong> Redis Inc. (2024). Scripting Time Limit &amp; Recovery. redis.io/docs.</p>
</details>
<details>
<summary><h3>E. Pola Terapan Lua &amp; Functions: Distributed Lock Aman dan Kuota Stok</h3></summary>
<p><strong>Catatan:</strong> Fokus: Pola Terapan Lua &amp; Functions: Distributed Lock Aman dan Kuota Stok.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menyusun implementasi siap pakai untuk pelepasan kunci mutex aman, perpanjangan TTL bersyarat, dan reservasi stok atomik.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Pola Unlock aman (cek nilai token == ARGV[1] sebelum DEL) dan Lock Renewal (cek token sebelum PEXPIRE)</li>
<li>Pola reservasi stok multi-item atomik (cek semua SKU cukup sebelum mengurangi satu pun)</li>
<li>Kesesuaian skrip untuk Redis Cluster dengan menyatukan kunci via Hash Tag</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Reservasi 2 fase dalam 1 skrip: Fase 1 loop cek `tonumber(GET KEYS[i]) &gt;= tonumber(ARGV[i])`; Fase 2 baru DECRBY semua KEYS[i].</p>
<h4>Rumus &amp; prosedur</h4><p>Jika 3 item dalam 1 keranjang divalidasi dan dipotong dalam 1 FCALL, rasio kegagalan parsial (oversell item ke-2 setelah item ke-1 terpotong) turun menjadi 0%.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Pada flash sale keranjang bundling (SKU A + SKU B), fungsi `reserve_bundle` memastikan keduanya tersedia di Redis sebelum memotong stok keduanya dalam 1 eksekusi atomik (&lt; 0,1 ms). Latihan: Mengapa skrip yang memodifikasi 2 kunci berbeda di Redis Cluster dapat gagal dengan error CROSSSLOT? (Jawab: jika kedua kunci tidak berada di hash slot yang sama; gunakan hash tag seperti `{order:123}:skuA` dan `{order:123}:skuB`).</p>
<h4>Batas Cakupan</h4><p>Menjaga batas terhadap Redis Cluster (slot dibahas penuh di Bab 17) dan akuntansi final di RDBMS.</p>
<h4>Keterkaitan</h4><p>Menutup blok atomisitas &amp; skrip (Bab 9-10) dan mengantarkan ke blok messaging (Bab 11-12).</p>
<h4>Kesalahan umum</h4><p>Melakukan pemotongan stok di Fase 1 sambil mengecek item berikutnya, yang meninggalkan stok item pertama terpotong jika item terakhir habis.</p>
  <p><strong>Sumber:</strong> Carlson, J. L. (2013). Redis in Action (Bab 6 &amp; 11); Redis Inc. (2024). Programmability Patterns.</p>
</details>
</details>

<details>
<summary><h2>Bab 11: Pub/Sub Klasik dan Komunikasi Real-Time Tanpa Persistensi</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas mekanisme Publish/Subscribe klasik Redis untuk pengiriman pesan fire-and-forget berlatensi sangat rendah, fitur Sharded Pub/Sub di Redis 7+, pengendalian buffer klien, serta batasan keandalannya.</p>
<details>
<summary><h3>A. Mekanisme PUBLISH, SUBSCRIBE, dan Pola PSUBSCRIBE</h3></summary>
<p><strong>Catatan:</strong> Fokus: Mekanisme PUBLISH, SUBSCRIBE, dan Pola PSUBSCRIBE.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menggunakan saluran Pub/Sub eksak maupun berbasis pola glob untuk menyiarkan notifikasi instan ke banyak pelanggan sekaligus.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Perintah PUBLISH channel message (mengembalikan jumlah pelanggan yang menerima pesan)</li>
<li>Berlangganan saluran eksak (SUBSCRIBE) dan pola glob (PSUBSCRIBE, misal notif:order:*)</li>
<li>Mode koneksi khusus subscriber: hanya perintah SUBSCRIBE/UNSUBSCRIBE/PING/QUIT yang diizinkan di RESP2</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Kompleksitas PUBLISH = O(N + M) dengan N pelanggan saluran dan M pola aktif; biaya pesan tidak disimpan di memori/disk.</p>
<h4>Rumus &amp; prosedur</h4><p>Jika 1.000 klien terhubung ke saluran `harga:btc`, satu perintah `PUBLISH harga:btc 1500000000` menyebarkan pesan ke seluruh 1.000 soket dalam satu siklus loop.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Aplikasi pemantau harga saham menyiarkan pembaruan ticker `stock:BBCA` melalui PUBLISH ke puluhan server WebSocket yang mendistribusikannya ke browser pengguna. Latihan: Apa yang terjadi pada pesan yang dikirim via PUBLISH ketika 0 subscriber sedang mendengarkan? (Jawab: pesan langsung dibuang dan PUBLISH mengembalikan angka 0).</p>
<h4>Batas Cakupan</h4><p>Fokus pada Pub/Sub klasik yang bersifat ephemeral. Untuk pesan yang butuh retensi, replay, dan consumer group, gunakan Redis Streams (Bab 12).</p>
<h4>Keterkaitan</h4><p>Membuka blok messaging (Bab 11-12) dan menjadi pembanding langsung bagi Bab 12.</p>
<h4>Kesalahan umum</h4><p>Menggunakan satu koneksi yang sama untuk melakukan SUBSCRIBE sekaligus perintah reguler GET/SET di RESP2, yang akan ditolak server.</p>
  <p><strong>Sumber:</strong> Redis Inc. (2024). Redis Pub/Sub Documentation. redis.io/docs; Carlson, J. L. (2013). Redis in Action (Bab 3).</p>
</details>
<details>
<summary><h3>B. Sifat Fire-and-Forget dan Konsekuensi Kehilangan Pesan</h3></summary>
<p><strong>Catatan:</strong> Fokus: Sifat Fire-and-Forget dan Konsekuensi Kehilangan Pesan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu mengevaluasi batas keandalan Pub/Sub klasik saat terjadi putus jaringan, restart pelanggan, atau lonjakan laju siaran.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Tidak ada antrean pesan, tidak ada offset, dan tidak ada mekanisme pengakuan (ACK)</li>
<li>Skenario kehilangan pesan saat pelanggan offline selama 2 detik atau saat restart deployment</li>
<li>Kesesuaian kasus pakai: pembaruan UI sementara, metrik live, invalidasi cache best-effort</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Jaminan pengiriman Pub/Sub = At-Most-Once (maksimal sekali, boleh hilang) selama koneksi aktif; 0% pemulihan historis.</p>
<h4>Rumus &amp; prosedur</h4><p>Jika proses subscriber restart selama 3 detik pada laju 500 pesan/detik, 1.500 pesan di selang waktu tersebut hilang permanen tanpa jejak.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Fitur indikator 'sedang mengetik...' pada aplikasi obrolan sangat tepat memakai Pub/Sub karena informasi tersebut kedaluwarsa dalam hitungan detik dan tidak perlu disimpan. Sebaliknya, notifikasi tagihan pembayaran tidak boleh hanya mengandalkan Pub/Sub. Latihan: Sebutkan dua alasan mengapa Pub/Sub klasik tidak cocok menjadi antrean pemrosesan pesanan e-commerce (Jawab: tidak ada persistensi jika pekerja mati, dan setiap pesan disiarkan ke semua pekerja alih-alih dibagi beban).</p>
<h4>Batas Cakupan</h4><p>Memperjelas batas antara notifikasi sementara (Bab 11) dan antrean/streaming handal (Bab 12).</p>
<h4>Keterkaitan</h4><p>Menjadi justifikasi arsitektural mengapa Redis memperkenalkan Streams pada Bab 12.</p>
<h4>Kesalahan umum</h4><p>Mengandalkan Pub/Sub klasik untuk mengirimkan event audit keuangan atau pemicu alur kerja kritis tanpa fallback ke basis data atau Streams.</p>
  <p><strong>Sumber:</strong> Kleppmann, M. (2017). Designing Data-Intensive Applications (Bab 11). O'Reilly Media; Redis Inc. (2024). Pub/Sub Semantics.</p>
</details>
<details>
<summary><h3>C. Pengendalian Client Output Buffer untuk Pelanggan Lambat</h3></summary>
<p><strong>Catatan:</strong> Fokus: Pengendalian Client Output Buffer untuk Pelanggan Lambat.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menyetel batas client-output-buffer-limit pubsub agar pelanggan yang lambat membaca tidak menghabiskan seluruh RAM server Redis.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Dampak slow consumer: pesan menumpuk di output buffer soket pada proses Redis</li>
<li>Konfigurasi `client-output-buffer-limit pubsub &lt;hard limit&gt; &lt;soft limit&gt; &lt;soft seconds&gt;`</li>
<li>Strategi pemutusan otomatis klien lambat dan mekanisme reconnect aplikasi</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Default bawaan Redis: `client-output-buffer-limit pubsub 32mb 8mb 60` (putus langsung jika &gt;= 32 MB, atau &gt;= 8 MB selama 60 detik).</p>
<h4>Rumus &amp; prosedur</h4><p>Jika laju PUBLISH 2 MB/detik dan 50 subscriber mengalami hang jaringan, tanpa batas buffer kebutuhan RAM akan melonjak 100 MB/detik hingga OOM.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Platform siaran langsung olahraga menaikkan batas pubsub menjadi `128mb 32mb 30` saat jam puncak agar klien tidak mudah terputus oleh jeda GC singkat, sambil tetap melindungi server dari OOM. Latihan: Apa perbedaan antara hard limit 32mb dan soft limit 8mb 60 pada konfigurasi output buffer? (Jawab: hard limit memutus klien seketika saat menyentuh 32 MB, sedangkan soft limit memutus klien jika bertahan di atas 8 MB terus-menerus selama 60 detik).</p>
<h4>Batas Cakupan</h4><p>Fokus pada proteksi memori pelanggan Pub/Sub; pemantauan klien umum dibahas di Bab 19.</p>
<h4>Keterkaitan</h4><p>Menghubungkan manajemen memori (Bab 8) dengan operasional Pub/Sub.</p>
<h4>Kesalahan umum</h4><p>Menyetel `client-output-buffer-limit pubsub 0 0 0` (tak terbatas) di produksi, yang memicu crash OOM jika satu konsumen mengalami deadlock.</p>
  <p><strong>Sumber:</strong> Redis Inc. (2024). Client Output Buffer Limits. redis.io/docs.</p>
</details>
<details>
<summary><h3>D. Sharded Pub/Sub (SPUBLISH &amp; SSUBSCRIBE di Redis 7.0+)</h3></summary>
<p><strong>Catatan:</strong> Fokus: Sharded Pub/Sub (SPUBLISH &amp; SSUBSCRIBE di Redis 7.0+).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu mengatasi kemacetan siaran global pada Redis Cluster menggunakan Sharded Pub/Sub yang diperkenalkan di Redis 7.0.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Masalah Pub/Sub klasik di Redis Cluster: setiap pesan PUBLISH disiarkan ke SELURUH node klaster meski tidak ada subscriber di sana</li>
<li>Cara kerja Sharded Pub/Sub: saluran dipetakan ke satu hash slot CRC16(channel) % 16384</li>
<li>Perintah SPUBLISH, SSUBSCRIBE, dan SUNSUBSCRIBE yang hanya membebani shard pemilik slot</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Skalabilitas beban klaster: Pub/Sub klasik = O(N_nodes * R_publish); Sharded Pub/Sub = O(1_shard * R_publish).</p>
<h4>Rumus &amp; prosedur</h4><p>Pada klaster 20 shard dengan 100.000 pesan/detik, Pub/Sub klasik membebani ke-20 node dengan 100.000 pesan/detik, sedangkan Sharded Pub/Sub rata-rata hanya 5.000 pesan/detik per shard.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Layanan pelacakan lokasi kurir memakai `SPUBLISH kurir:slot:{jkt1} payload` sehingga pesan hanya dirutekan ke satu shard klaster wilayah Jakarta tanpa membanjiri node wilayah lain. Latihan: Apakah PSUBSCRIBE pola wildcard didukung pada Sharded Pub/Sub Redis 7.0? (Jawab: tidak, Sharded Pub/Sub hanya mendukung saluran eksak karena pemetaan hash slot memerlukan nama saluran utuh).</p>
<h4>Batas Cakupan</h4><p>Berlaku untuk Redis &gt;= 7.0 dalam mode Cluster; pada node tunggal, Pub/Sub klasik sudah memadai.</p>
<h4>Keterkaitan</h4><p>Menghubungkan Bab 11 dengan arsitektur Redis Cluster di Bab 17.</p>
<h4>Kesalahan umum</h4><p>Memakai PUBLISH biasa di klaster Redis berpuluh node untuk trafik bervolume tinggi hingga bandwidth antar-node (cluster bus) jenuh.</p>
  <p><strong>Sumber:</strong> Redis Inc. (2024). Sharded Pub/Sub in Redis Cluster (Redis 7.0+). redis.io/docs.</p>
</details>
<details>
<summary><h3>E. Integrasi Keyspace Notifications untuk Audit dan Reaksi Event</h3></summary>
<p><strong>Catatan:</strong> Fokus: Integrasi Keyspace Notifications untuk Audit dan Reaksi Event.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu mengaktifkan Keyspace Notifications secara selektif untuk bereaksi terhadap kejadian kedaluwarsa (expired) atau eviksi kunci.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Konfigurasi `notify-keyspace-events` (kode huruf K, E, x untuk expired, e untuk evicted, g untuk generic)</li>
<li>Perbedaan saluran `__keyspace@0__:&lt;key&gt;` vs `__keyevent@0__:&lt;event&gt;`</li>
<li>Biaya CPU tambahan dan risiko kehilangan event kedaluwarsa jika subscriber terputus</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Flag minimal untuk memantau kunci kedaluwarsa saja: `notify-keyspace-events Ex` (Event + expired); default = `""` (nonaktif).</p>
<h4>Rumus &amp; prosedur</h4><p>Mengaktifkan flag `KEA` (semua event) pada beban 100.000 write/detik menggandakan jumlah operasi internal karena setiap tulis memicu pesan Pub/Sub.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Layanan pemesanan tiket menyetel `notify-keyspace-events Ex` dan berlangganan `__keyevent@0__:expired` untuk mendeteksi kunci `hold:kursi:A12` yang habis masa tunggunya dan mengembalikan kursi ke inventaris. Latihan: Mengapa event `expired` dari Keyspace Notifications tidak dijamin tepat waktu ke detik atau 100% sampai? (Jawab: Redis memicu event saat kunci benar-benar dihapus oleh active/passive expiration, bukan tepat di detik TTL berakhir, dan pengirimannya memakai Pub/Sub tanpa persistensi).</p>
<h4>Batas Cakupan</h4><p>Menekankan sifat best-effort dari Keyspace Notifications; tugas terjadwal kritis harus memakai ZSET polling atau Redis Streams.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 11 dan mempertegas perlunya struktur pesan persisten pada Bab 12 (Redis Streams).</p>
<h4>Kesalahan umum</h4><p>Menyalakan `notify-keyspace-events AKE` di produksi tanpa menyadari lonjakan overhead CPU serta ketiadaan jaminan pengiriman Pub/Sub.</p>
  <p><strong>Sumber:</strong> Redis Inc. (2024). Redis Keyspace Notifications. redis.io/docs.</p>
</details>
</details>

<details>
<summary><h2>Bab 12: Redis Streams dan Pemrosesan Event Terdistribusi</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas Redis Streams sebagai struktur data log append-only yang mendukung persistensi pesan, Consumer Groups, pelacakan pesan tertunda (PEL), pemulihan pekerja gagal via XAUTOCLAIM, serta perbandingan arsitekturalnya terhadap Pub/Sub dan Kafka.</p>
<details>
<summary><h3>A. Anatomi Redis Streams: Radix Tree of Listpacks dan ID Stempel Waktu</h3></summary>
<p><strong>Catatan:</strong> Fokus: Anatomi Redis Streams: Radix Tree of Listpacks dan ID Stempel Waktu.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menulis dan membaca aliran event terurut waktu menggunakan XADD, XREAD, dan XRANGE dengan memahami struktur internalnya.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Struktur internal: Radix Tree (Rax) yang menyimpan blok Listpack terkompresi untuk efisiensi RAM</li>
<li>Format ID entri otomatis `&lt;millisecondsTime&gt;-&lt;sequenceNumber&gt;` (misal `1702631968000-0`)</li>
<li>Operasi tulis XADD dan baca berurutan XREAD [COUNT n] [BLOCK ms] STREAMS key id</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>XADD = O(1); XRANGE = O(log N + M); ID `*` meminta server menghasilkan timestamp dan nomor urut monotonik otomatis.</p>
<h4>Rumus &amp; prosedur</h4><p>Berbeda dari Pub/Sub, entri pada Stream tetap tersimpan di RAM dan di-persist oleh RDB/AOF sehingga konsumen baru dapat membaca ulang dari ID `0-0` atau `$`.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Sistem telemetri IoT menulis `XADD suhu:gudang * sensor s04 nilai 4.2` dan dua layanan terpisah (layanan alarm real-time dan layanan arsip) membaca stream yang sama pada kecepatan masing-masing. Latihan: Apa arti ID `$` pada perintah `XREAD BLOCK 5000 STREAMS suhu:gudang $`? (Jawab: hanya menunggu pesan baru yang datang setelah perintah XREAD dieksekusi, mengabaikan pesan lama).</p>
<h4>Batas Cakupan</h4><p>Fokus pada struktur Stream dasar di Redis 5.0+; manajemen Consumer Group dibahas pada Subbab B-C.</p>
<h4>Keterkaitan</h4><p>Menjawab keterbatasan sifat ephemeral pada Pub/Sub (Bab 11).</p>
<h4>Kesalahan umum</h4><p>Menggunakan `XREAD STREAMS key $` di dalam loop berulang tanpa menyimpan ID terakhir yang diterima; pesan yang datang di jeda antar loop akan terlewat.</p>
  <p><strong>Sumber:</strong> Redis Inc. (2024). Redis Streams Introduction &amp; Internals. redis.io/docs.</p>
</details>
<details>
<summary><h3>B. Consumer Groups: Pembagian Beban dan Pengakuan XACK</h3></summary>
<p><strong>Catatan:</strong> Fokus: Consumer Groups: Pembagian Beban dan Pengakuan XACK.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu membentuk Consumer Group agar sekelompok pekerja membagi pemrosesan event secara merata dengan jaminan at-least-once delivery.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Pembuatan grup: XGROUP CREATE stream group id [MKSTREAM]</li>
<li>Pembacaan eksklusif per pekerja: XREADGROUP GROUP group consumer COUNT n BLOCK ms STREAMS key &gt;</li>
<li>Konfirmasi penyelesaian dengan XACK dan penghapusan dari Pending Entries List (PEL)</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Simbol `&gt;` pada XREADGROUP berarti meminta pesan baru yang belum pernah dikirim ke konsumen mana pun dalam grup tersebut.</p>
<h4>Rumus &amp; prosedur</h4><p>Jika 4 pekerja berada dalam grup `grp_notif` dan masuk 1.000 event, masing-masing pekerja menerima ~250 event unik tanpa saling tumpang tindih.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Layanan pengirim email menjalankan `XGROUP CREATE orders:paid mailer_grp 0 MKSTREAM` dan 3 worker menjalankan `XREADGROUP GROUP mailer_grp w1 COUNT 10 BLOCK 2000 STREAMS orders:paid &gt;`. Setelah email terkirim, worker memanggil `XACK orders:paid mailer_grp &lt;id&gt;`. Latihan: Apa yang terjadi jika worker `w1` membaca pesan dengan `&gt;` lalu lupa memanggil `XACK`? (Jawab: pesan tetap tercatat di PEL milik `w1` selamanya dan memakan RAM hingga di-ACK atau di-claim).</p>
<h4>Batas Cakupan</h4><p>Fokus pada Consumer Group satu stream; pemulihan pesan macet dibahas pada Subbab C.</p>
<h4>Keterkaitan</h4><p>Penerapan langsung Subbab A untuk pemrosesan paralel terdistribusi.</p>
<h4>Kesalahan umum</h4><p>Memakai `0` (bukan `&gt;`) secara terus-menerus pada XREADGROUP di jalur utama, yang hanya membaca ulang riwayat PEL milik konsumen itu sendiri dan tidak mengambil pesan baru.</p>
  <p><strong>Sumber:</strong> Redis Inc. (2024). Redis Streams Consumer Groups. redis.io/docs.</p>
</details>
<details>
<summary><h3>C. Pending Entries List (PEL) dan Pemulihan Pesan via XAUTOCLAIM</h3></summary>
<p><strong>Catatan:</strong> Fokus: Pending Entries List (PEL) dan Pemulihan Pesan via XAUTOCLAIM.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu mendeteksi pesan yang terbengkalai akibat pekerja crash dan mengalihkannya ke pekerja sehat menggunakan XPENDING dan XAUTOCLAIM.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Inspeksi antrean tertunda dengan XPENDING stream group (menampilkan jumlah, min/max ID, per konsumen)</li>
<li>Pengambilalihan pesan macet yang melewati ambang idle time memakai XAUTOCLAIM (Redis 6.2+, pengganti XCLAIM manual)</li>
<li>Penerapan batas delivery count untuk memindahkan pesan beracun (poison pill) ke Dead-Letter Queue (DLQ)</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>XAUTOCLAIM key group consumer min-idle-time start [COUNT count]; mengembalikan ID berikutnya dan daftar pesan yang diambil alih.</p>
<h4>Rumus &amp; prosedur</h4><p>Jika min-idle-time = 60000 ms dan pekerja A mati, setelah 60 detik pekerja B mengambil alih pesan tersebut; jika `delivery_count &gt; 5`, pekerja B memindahkannya ke stream DLQ lalu memanggil XACK.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Pekerja latar menjalankan siklus pemulihan tiap 30 detik: `XAUTOCLAIM orders:paid mailer_grp reaper1 60000 0-0 COUNT 20`. Pesan dengan percobaan &gt; 3 dicatat ke `orders:dlq` agar tidak memblokir pekerja terus-menerus. Latihan: Mengapa pesan beracun (poison pill) wajib dipindahkan ke DLQ setelah N kali gagal alih-alih di-retry selamanya? (Jawab: pesan yang selalu menyebabkan crash akan mematikan setiap pekerja yang melakukan XAUTOCLAIM secara bergantian).</p>
<h4>Batas Cakupan</h4><p>Membahas mekanisme keandalan tingkat pemrosesan Streams (at-least-once); sifat idempoten tetap menjadi tanggung jawab konsumen.</p>
<h4>Keterkaitan</h4><p>Melengkapi Subbab B untuk ketahanan produksi.</p>
<h4>Kesalahan umum</h4><p>Tidak menjalankan pemantau XPENDING / XAUTOCLAIM sama sekali, sehingga setiap crash worker meninggalkan pesan tergantung selamanya di PEL.</p>
  <p><strong>Sumber:</strong> Redis Inc. (2024). XAUTOCLAIM &amp; XPENDING Commands. redis.io/docs.</p>
</details>
<details>
<summary><h3>D. Pemangkasan Stream: MAXLEN ~, MINID, dan Pengendalian Memori</h3></summary>
<p><strong>Catatan:</strong> Fokus: Pemangkasan Stream: MAXLEN ~, MINID, dan Pengendalian Memori.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu membatasi pertumbuhan ukuran Redis Stream agar tidak menghabiskan RAM melalui strategi trimming yang efisien.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Perbedaan pemangkasan eksak (`MAXLEN 10000`) vs perkiraan efisien (`MAXLEN ~ 10000`)</li>
<li>Pemangkasan berbasis batas waktu/ID memakai `MINID ~ &lt;timestamp_ms&gt;-0` (Redis 6.2+)</li>
<li>Penggunaan opsi `LIMIT` pada `XADD ... MAXLEN ~ N LIMIT 100` agar penghapusan node listpack tidak memblokir thread utama</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Tanda `~` (almost exact) hanya menghapus seluruh macro-node listpack yang sudah melewati batas, berkinerja O(1) dibanding pemangkasan eksak per entri.</p>
<h4>Rumus &amp; prosedur</h4><p>Jika 1 stream tumbuh 1.000 pesan/detik @ 500 byte/pesan, tanpa trimming stream bertambah ~43 GB/hari; dengan `MAXLEN ~ 100000`, RAM terkunci di ~50 MB.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Penulis log aktivitas memanggil `XADD audit:login MAXLEN ~ 500000 * uid 101 ip 10.0.0.1` sehingga panjang stream dijaga di kisaran 500 ribu entri terbaru dengan biaya CPU minimal. Latihan: Mengapa penggunaan `MAXLEN ~` lebih disarankan di jalur panas dibanding `MAXLEN` tanpa `~`? (Jawab: tanpa `~`, Redis harus membongkar dan menyalin ulang blok listpack internal setiap kali tepat 1 entri dihapus, yang lebih boros CPU).</p>
<h4>Batas Cakupan</h4><p>Fokus pada retensi memori di dalam RAM Redis; pengarsipan jangka panjang ke S3/gudang data berada di luar cakupan Redis.</p>
<h4>Keterkaitan</h4><p>Menghubungkan manajemen memori (Bab 8) dengan operasional Stream.</p>
<h4>Kesalahan umum</h4><p>Memakai `XADD` tanpa `MAXLEN` atau `XTRIM` pada stream bertrafik tinggi hingga memicu maxmemory/OOM.</p>
  <p><strong>Sumber:</strong> Redis Inc. (2024). XADD &amp; XTRIM Stream Capping. redis.io/docs.</p>
</details>
<details>
<summary><h3>E. Pemrosesan Multi-Grup, Fan-Out, dan Penghapusan Konsumen Yatim</h3></summary>
<p><strong>Catatan:</strong> Fokus: Pemrosesan Multi-Grup, Fan-Out, dan Penghapusan Konsumen Yatim.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu mengelola banyak Consumer Group independen pada satu Stream serta membersihkan metadata konsumen sementara (ephemeral) agar tidak bocor memori.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Pola fan-out terjamin: 1 stream dibaca oleh Grup Analitik, Grup Notifikasi, dan Grup Pencarian secara independen</li>
<li>Pembersihan konsumen pod Kubernetes yang sudah mati lewat `XGROUP DELCONSUMER` setelah mengecek PEL kosong</li>
<li>Pemantauan metrik grup menggunakan `XINFO GROUPS` dan `XINFO CONSUMERS` (termasuk field `lag` di Redis 7+)</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>XINFO GROUPS key; metrik `lag` = selisih entri antara entri terakhir stream dan entri terakhir yang dikirim ke grup.</p>
<h4>Rumus &amp; prosedur</h4><p>Jika pod autoscaling menghasilkan 500 nama konsumen acak per hari tanpa XGROUP DELCONSUMER, metadata konsumen tetap tersimpan di struktur grup meski pod sudah dihapus.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Saat pod worker menerima sinyal SIGTERM, shutdown hook menunggu proses pesan aktif selesai, mengirim XACK, lalu memanggil `XGROUP DELCONSUMER stream grp pod-xyz` (setelah memastikan pending = 0). Latihan: Bagaimana cara mengetahui apakah sebuah Consumer Group tertinggal jauh dari laju masuk pesan di Redis 7+? (Jawab: pantau kolom `lag` pada keluaran `XINFO GROUPS`).</p>
<h4>Batas Cakupan</h4><p>Fokus pada tata kelola operasional grup konsumen; orkestrasi Kubernetes berada di luar cakupan.</p>
<h4>Keterkaitan</h4><p>Melengkapi siklus hidup Consumer Group dari Subbab B-C.</p>
<h4>Kesalahan umum</h4><p>Memanggil `XGROUP DELCONSUMER` sebelum mengalihkan atau menyelesaikan pesan yang masih ada di PEL konsumen tersebut (pesan di PEL ikut terhapus!).</p>
  <p><strong>Sumber:</strong> Redis Inc. (2024). XINFO &amp; Stream Group Maintenance. redis.io/docs.</p>
</details>
<details>
<summary><h3>F. Redis Streams vs Pub/Sub vs Apache Kafka</h3></summary>
<p><strong>Catatan:</strong> Fokus: Redis Streams vs Pub/Sub vs Apache Kafka.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu memutuskan secara objektif kapan memilih Redis Streams, kapan Pub/Sub klasik, dan kapan bermigrasi ke message broker berbasis disk seperti Apache Kafka.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Matriks perbandingan: media penyimpanan (RAM vs Disk), retensi historis, throughput, pengurutan partisi, dan biaya infrastruktur</li>
<li>Keunggulan Redis Streams: latensi sub-milidetik, tanpa broker tambahan jika Redis sudah ada</li>
<li>Batas Redis Streams: kapasitas dibatasi ukuran RAM, tidak ada partisi multi-broker otomatis dalam 1 topik log</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Batas praktis Redis Streams = kapasitas RAM (puluhan GB); Kafka = kapasitas disk terdistribusi (puluhan TB hingga PB).</p>
<h4>Rumus &amp; prosedur</h4><p>Jika kebutuhan retensi event = 7 hari @ 10 MB/detik (~6 TB data), menyimpannya di Redis Streams tidak ekonomis dibanding Kafka; namun untuk retensi 1 jam (~36 GB) atau antrean kerja mikroservis berlatensi &lt; 1 ms, Redis Streams sangat ideal.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Startup fintech yang sudah memakai Redis Cluster memanfaatkan Redis Streams untuk mengantrekan webhook pembayaran dan notifikasi OTP (retensi 24 jam, ~4 GB) tanpa menambah kompleksitas operasi klaster ZooKeeper/Kafka baru. Latihan: Kapan tim wajib memindahkan alur event dari Redis Streams ke Kafka? (Jawab: saat volume log retensi melebihi kapasitas ekonomis RAM atau dibutuhkan pemrosesan stream berskala terabita dengan banyak partisi independen).</p>
<h4>Batas Cakupan</h4><p>Menjaga batas kompetensi: membahas posisi Redis Streams, tanpa mengulas arsitektur internal Apache Kafka secara mendalam.</p>
<h4>Keterkaitan</h4><p>Menutup blok messaging (Bab 11-12) dan membuka blok persistensi serta keandalan (Bab 13-16).</p>
<h4>Kesalahan umum</h4><p>Memaksakan Redis Streams sebagai penyimpan event sourcing jangka panjang bertahun-tahun di dalam RAM.</p>
  <p><strong>Sumber:</strong> Kleppmann, M. (2017). Designing Data-Intensive Applications (Bab 11). O'Reilly Media; Redis Inc. (2024). Redis Streams vs Pub/Sub.</p>
</details>
</details>

<details>
<summary><h2>Bab 13: Persistensi RDB (Snapshot) dan Mekanisme Copy-on-Write</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengupas persistensi berbasis snapshot titik waktu (RDB) di Redis, membedah pemanggilan sistem fork() dan dampak Copy-on-Write (CoW) pada memori serta latensi, serta menyusun perencanaan kapasitas produksi.</p>
<details>
<summary><h3>A. Konsep Snapshot Point-in-Time: SAVE vs BGSAVE</h3></summary>
<p><strong>Catatan:</strong> Fokus: Konsep Snapshot Point-in-Time: SAVE vs BGSAVE.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu membedakan perintah SAVE (pemblokir) dan BGSAVE (latar belakang) serta menyetel aturan snapshot otomatis di redis.conf.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Alur kerja BGSAVE: fork() child process -&gt; tulis berkas temp-rdb -&gt; atomic rename ke dump.rdb</li>
<li>Aturan pemicu `save &lt;seconds&gt; &lt;changes&gt;` (misal `save 3600 1 300 100 60 10000`)</li>
<li>Keunggulan berkas RDB tunggal terkompresi LZF untuk pencadangan jarak jauh (S3/Object Storage) dan restart cepat</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>SAVE = memblokir seluruh klien sampai selesai (O(N)); BGSAVE = non-blocking di luar jeda fork() awal.</p>
<h4>Rumus &amp; prosedur</h4><p>Memuat ulang dataset 10 GB dari berkas RDB saat startup jauh lebih cepat (misal 15-40 detik) dibanding memutar ulang jutaan perintah teks dari berkas AOF.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Konfigurasi produksi menyetel `save 900 1` dan `save 300 100` serta menjadwalkan skrip backup menyalin `dump.rdb` ke bucket objek terenkripsi setiap jam. Latihan: Jika `save 60 10000` aktif dan server mati mendadak 50 detik setelah snapshot terakhir setelah menerima 8.000 penulisan baru, berapa penulisan yang hilang? (Jawab: seluruh 8.000 penulisan sejak snapshot terakhir hilang).</p>
<h4>Batas Cakupan</h4><p>Fokus pada persistensi RDB; persistensi log operasi AOF dibahas pada Bab 14.</p>
<h4>Keterkaitan</h4><p>Membuka blok persistensi (Bab 13-14) yang memanfaatkan pengaturan kernel Linux dari Bab 8 Subbab E.</p>
<h4>Kesalahan umum</h4><p>Menjalankan perintah `SAVE` secara manual di server produksi yang sedang melayani lalu lintas pengguna.</p>
  <p><strong>Sumber:</strong> Redis Inc. (2024). Redis Persistence: RDB Snapshots. redis.io/docs.</p>
</details>
<details>
<summary><h3>B. Mekanisme fork() dan Biaya Copy-on-Write (CoW)</h3></summary>
<p><strong>Catatan:</strong> Fokus: Mekanisme fork() dan Biaya Copy-on-Write (CoW).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menghitung lonjakan memori dan biaya CPU akibat Copy-on-Write saat BGSAVE berjalan bersamaan dengan beban tulis tinggi.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Cara kerja page table sharing saat fork() di Linux: halaman 4 KB ditandai read-only</li>
<li>Proses Copy-on-Write: ketika parent memodifikasi kunci, kernel menyalin halaman 4 KB sebelum menulis</li>
<li>Dampak durasi fork() itu sendiri (memblokir thread utama selama tabel halaman disalin, ~10-20 ms per GB pada VM)</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Ukuran halaman standar Linux = 4 KB; memori ekstra CoW terburuk = hingga 100% dari used_memory jika seluruh halaman dimodifikasi selama BGSAVE.</p>
<h4>Rumus &amp; prosedur</h4><p>Jika dataset = 20 GB dan laju modifikasi menyentuh 30% halaman memori selama 2 menit BGSAVE berjalan, kebutuhan RAM ekstra CoW mencapai ~6 GB.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Pada instance 32 GB RAM dengan used_memory = 24 GB, saat BGSAVE berjalan di jam puncak tulis, kernel menyalin 10 GB halaman CoW sehingga total kebutuhan menjadi 34 GB dan memicu OOM Killer. Menjaga used_memory &lt;= 60% RAM mencegah kejadian ini. Latihan: Mengapa menonaktifkan Transparent Huge Pages (THP) krusial bagi CoW BGSAVE? (Jawab: karena halaman THP berukuran 2 MB, bukan 4 KB, sehingga modifikasi sekecil apa pun menggandakan blok 2 MB sekaligus).</p>
<h4>Batas Cakupan</h4><p>Memperdalam aspek sistem operasi di balik BGSAVE; berlaku pula saat BGREWRITEAOF dan full resync replikasi.</p>
<h4>Keterkaitan</h4><p>Menjelaskan hubungan langsung antara Bab 8 Subbab E (THP &amp; overcommit) dan BGSAVE.</p>
<h4>Kesalahan umum</h4><p>Mengisi RAM server hingga 85-90% lalu mengaktifkan RDB snapshot otomatis di jam beban tulis tertinggi.</p>
  <p><strong>Sumber:</strong> Redis Inc. (2024). Latency Induced by Fork &amp; Copy-on-Write. redis.io/docs.</p>
</details>
<details>
<summary><h3>C. Format Biner RDB, Kompresi LZF, dan Verifikasi Integritas</h3></summary>
<p><strong>Catatan:</strong> Fokus: Format Biner RDB, Kompresi LZF, dan Verifikasi Integritas.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu memeriksa integritas berkas RDB memakai redis-check-rdb serta memahami parameter kompresi dan checksum.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Struktur internal berkas RDB: magic header 'REDISxxxx', metadata, database selector, pasangan key-value + TTL, dan CRC64 checksum di akhir</li>
<li>Parameter `rdbcompression yes` (kompresi LZF pada string) vs `rdbchecksum yes` (verifikasi CRC64)</li>
<li>Penggunaan utilitas `redis-check-rdb dump.rdb` untuk mengaudit berkas sebelum pemulihan</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Kompresi LZF mengurangi ukuran berkas RDB 30-70% pada teks dengan biaya ~5-10% CPU proses anak; rdbchecksum menambah ~10% waktu simpan/muat.</p>
<h4>Rumus &amp; prosedur</h4><p>Berkas dump.rdb dari dataset RAM 10 GB berisi teks JSON sering kali menyusut menjadi ~3,5 GB di disk sehingga lebih hemat biaya transfer jaringan.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Sebelum mengembalikan data cadangan bencana ke server baru, operator menjalankan `redis-check-rdb /backup/dump.rdb` untuk memastikan checksum CRC64 valid dan bebas korup. Latihan: Kapan operator boleh mematikan `rdbcompression` menjadi `no`? (Jawab: hanya jika nilai yang disimpan sudah terkompresi seperti zstd/gzip atau gambar biner, di mana LZF tidak lagi mengecilkan ukuran tetapi membuang CPU).</p>
<h4>Batas Cakupan</h4><p>Fokus pada format dan utilitas RDB; pemulihan berkas AOF dibahas di Bab 14.</p>
<h4>Keterkaitan</h4><p>Melengkapi pemahaman teknis berkas keluaran dari Subbab A.</p>
<h4>Kesalahan umum</h4><p>Menimpa berkas dump.rdb produksi secara langsung saat memulihkan cadangan tanpa mematikan proses Redis atau tanpa memverifikasi `redis-check-rdb`.</p>
  <p><strong>Sumber:</strong> Redis Inc. (2024). RDB File Format &amp; Checksum. redis.io/docs.</p>
</details>
<details>
<summary><h3>D. Dampak Disk I/O, stop-writes-on-bgsave-error, dan Strategi Pemantauan</h3></summary>
<p><strong>Catatan:</strong> Fokus: Dampak Disk I/O, stop-writes-on-bgsave-error, dan Strategi Pemantauan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu mendiagnosis kegagalan BGSAVE dan memahami efek parameter pengaman stop-writes-on-bgsave-error.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Perilaku default `stop-writes-on-bgsave-error yes`: menghentikan seluruh perintah tulis jika BGSAVE terakhir gagal</li>
<li>Memantau metrik `INFO persistence`: `rdb_last_bgsave_status`, `rdb_last_bgsave_time_sec`, dan `rdb_current_bgsave_time_sec`</li>
<li>Memisahkan penulisan RDB pada node replika (offload snapshot) untuk menjaga latensi node master</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Jika `rdb_last_bgsave_status:err`, setiap perintah SET/INCR ditolak dengan `MISCONF Redis is configured to save RDB snapshots...`.</p>
<h4>Rumus &amp; prosedur</h4><p>Memindahkan jadwal `save` ke node replika dan menonaktifkan `save ""` di master memangkas total biaya `fork()` dan I/O disk di jalur tulis utama menjadi nol.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Disk partisi `/var/lib/redis` penuh 100% sehingga BGSAVE gagal dan aplikasi langsung gagal menulis ke Redis. Setelah memperluas disk dan memantau `rdb_last_bgsave_status`, tim memindahkan backup snapshot harian ke node replika. Latihan: Jika persistensi RDB dinonaktifkan total di master (`save ""`) dan hanya dilakukan di replika, apa risiko yang harus diwaspadai jika master restart otomatis? (Jawab: jika master di-restart otomatis oleh supervisor sebelum failover, ia akan menyala kosong dan berpotensi menghapus data di replika saat replika melakukan sinkronisasi!).</p>
<h4>Batas Cakupan</h4><p>Menekankan risiko restart otomatis master tanpa persistensi sebagai peringatan operasional yang nyata.</p>
<h4>Keterkaitan</h4><p>Menghubungkan RDB dengan topologi replikasi di Bab 15.</p>
<h4>Kesalahan umum</h4><p>Menyetel supervisor (systemd) me-restart master secara otomatis sementara persistensi master dimatikan total, yang menyebabkan hilangnya seluruh data klaster saat replika menyinkronkan kekosongan.</p>
  <p><strong>Sumber:</strong> Redis Inc. (2024). Redis Persistence &amp; Replication Safety. redis.io/docs.</p>
</details>
<details>
<summary><h3>E. Perencanaan Kapasitas Memori dan Waktu Pemulihan (RTO/RPO)</h3></summary>
<p><strong>Catatan:</strong> Fokus: Perencanaan Kapasitas Memori dan Waktu Pemulihan (RTO/RPO).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menghitung RPO (Recovery Point Objective) dan RTO (Recovery Time Objective) untuk skema RDB tunggal serta merancang ukuran RAM server.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Hubungan langsung interval `save` dengan RPO (potensi data hilang maksimal sejak snapshot terakhir)</li>
<li>Estimasi RTO: waktu transfer berkas RDB + waktu parsing/rekonstruksi struktur data di RAM</li>
<li>Rumus ukuran RAM host untuk server dengan RDB aktif</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>RAM_host &gt;= maxmemory + overhead_OS + (rasio_CoW * maxmemory); untuk beban tulis sedang-tinggi, targetkan RAM_host &gt;= 1,6 * maxmemory.</p>
<h4>Rumus &amp; prosedur</h4><p>Jika RDB berukuran 8 GB dan kecepatan muat CPU+NVMe = 250 MB/detik, maka RTO pemulihan minimum adalah 8.192 / 250 = ~32,8 detik.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Sistem keranjang belanja mentoleransi RPO 5 menit dan RTO 1 menit untuk 6 GB data. Tim memilih `save 300 100` (RPO &lt;= 5 menit, RTO ~25 detik) dengan RAM server 12 GB untuk ruang CoW. Latihan: Jika bisnis menuntut RPO &lt;= 1 detik, apakah RDB murni cukup? (Jawab: tidak, gunakan AOF dengan `appendfsync everysec` seperti dibahas di Bab 14).</p>
<h4>Batas Cakupan</h4><p>Menutup Bab 13 dan mengantarkan langsung ke Bab 14 untuk persistensi log AOF berdurabilitas tinggi.</p>
<h4>Keterkaitan</h4><p>Menjadi dasar keputusan perbandingan RDB vs AOF di Bab 14.</p>
<h4>Kesalahan umum</h4><p>Menyamakan fungsi persistensi RDB dengan backup eksternal tahan bencana; RDB di disk lokal tetap hilang jika volume penyimpanan rusak.</p>
  <p><strong>Sumber:</strong> Kleppmann, M. (2017). Designing Data-Intensive Applications (Bab 3 &amp; 5). O'Reilly Media; Redis Inc. (2024). Redis Persistence.</p>
</details>
</details>

<details>
<summary><h2>Bab 14: Persistensi AOF, Multi-Part AOF, dan Strategi Hibrida</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas persistensi log operasi Append-Only File (AOF), tiga kebijakan sinkronisasi disk (fsync), proses penulisan ulang BGREWRITEAOF, arsitektur Multi-Part AOF sejak Redis 7.0, serta strategi gabungan RDB dan AOF.</p>
<details>
<summary><h3>A. Mekanisme Append-Only File (AOF) dan Kebijakan Fsync</h3></summary>
<p><strong>Catatan:</strong> Fokus: Mekanisme Append-Only File (AOF) dan Kebijakan Fsync.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu memilih kebijakan `appendfsync` (`always`, `everysec`, `no`) berdasarkan keseimbangan antara durabilitas data dan latensi tulis.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Pencatatan setiap perintah mutasi dalam format RESP ke berkas AOF</li>
<li>Tiga mode fsync: `always` (setiap perintah, latensi tinggi), `everysec` (tiap 1 detik di thread latar, default), `no` (diserahkan ke OS, ~30 detik)</li>
<li>Jendela kehilangan data maksimal 1-2 detik pada mode `everysec` bila terjadi mati listrik mendadak</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>appendonly yes; appendfsync everysec; jendela RPO default everysec &lt;= 1-2 detik.</p>
<h4>Rumus &amp; prosedur</h4><p>Pada NVMe SSD standar (~100 us per fsync), `appendfsync always` membatasi throughput tulis ke ~5.000-10.000 ops/detik, sedangkan `everysec` tetap menembus &gt; 100.000 ops/detik.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Layanan dompet elektronik memakai Redis dengan `appendfsync everysec` untuk menyimpan status transaksi tertunda sehingga kehilangan data saat mati daya dibatasi maksimal 1 detik terakhir. Latihan: Mengapa `appendfsync everysec` tetap bisa memblokir thread utama selama maksimal 2 detik jika disk sedang sangat lambat? (Jawab: jika background fsync sebelumnya belum selesai lebih dari 2 detik, thread utama menunda panggilan write() berikutnya agar tidak menumpuk buffer tak terkendali).</p>
<h4>Batas Cakupan</h4><p>Fokus pada AOF tunggal dan kebijakan fsync; pemadatan log dibahas pada Subbab B-C.</p>
<h4>Keterkaitan</h4><p>Melanjutkan Bab 13 dengan opsi persistensi berdurabilitas jauh lebih tinggi.</p>
<h4>Kesalahan umum</h4><p>Mengaktifkan `appendfsync always` di sistem bertrafik tinggi tanpa mengukur IOPS disk, yang menyebabkan latensi tulis melonjak puluhan kali lipat.</p>
  <p><strong>Sumber:</strong> Redis Inc. (2024). Append-Only File (AOF) Persistence. redis.io/docs.</p>
</details>
<details>
<summary><h3>B. Penulisan Ulang AOF (BGREWRITEAOF) dan Format Hibrida RDB-Preamble</h3></summary>
<p><strong>Catatan:</strong> Fokus: Penulisan Ulang AOF (BGREWRITEAOF) dan Format Hibrida RDB-Preamble.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menyetel pemicu `BGREWRITEAOF` otomatis serta memanfaatkan `aof-use-rdb-preamble` untuk mempercepat waktu muat ulang saat restart.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Masalah pembengkakan log AOF (100 kali INCR menjadi 100 baris log) dan pemadatannya ke keadaan minimal saat ini</li>
<li>Parameter `auto-aof-rewrite-percentage 100` dan `auto-aof-rewrite-min-size 64mb`</li>
<li>Format hibrida `aof-use-rdb-preamble yes` (default Redis 5+): bagian awal RDB biner diikuti delta AOF terbaru</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Kondisi pemicu otomatis: `aof_current_size &gt;= auto-aof-rewrite-min-size` DAN pertumbuhan &gt;= `auto-aof-rewrite-percentage`% dari ukuran rewrite terakhir.</p>
<h4>Rumus &amp; prosedur</h4><p>Jika ukuran dasar AOF = 500 MB dan persentase = 100%, rewrite otomatis berjalan saat AOF menyentuh 1.000 MB; dengan preamble RDB, waktu muat ulang turun 3-5x lebih cepat.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Kunci counter yang diubah 10 juta kali dalam sejam membesarkan AOF hingga 400 MB. Setelah BGREWRITEAOF selesai, seluruh riwayat itu dipadatkan menjadi 1 baris `SET counter 10000000` (atau entri biner RDB-preamble) berukuran puluhan byte. Latihan: Apa yang terjadi jika kedua RDB dan AOF aktif saat server Redis restart? (Jawab: Redis memprioritaskan memuat AOF karena log AOF dijamin lebih mutakhir dibanding snapshot RDB terakhir).</p>
<h4>Batas Cakupan</h4><p>Menjaga fokus pada proses rewrite klasik dan hibrida sebelum arsitektur Multi-Part di Subbab C.</p>
<h4>Keterkaitan</h4><p>Menghubungkan format RDB (Bab 13) dengan kecepatan pemulihan AOF.</p>
<h4>Kesalahan umum</h4><p>Menjalankan BGREWRITEAOF dan BGSAVE secara bersamaan di skrip cron, yang memaksa dua proses fork() berat saling berebut I/O disk.</p>
  <p><strong>Sumber:</strong> Redis Inc. (2024). AOF Rewrite &amp; RDB Preamble. redis.io/docs.</p>
</details>
<details>
<summary><h3>C. Multi-Part AOF di Redis 7.0+ (Base, Incremental, dan Manifest)</h3></summary>
<p><strong>Catatan:</strong> Fokus: Multi-Part AOF di Redis 7.0+ (Base, Incremental, dan Manifest).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu mengelola direktori `appendonlydir` pada Redis 7.0+ yang memisahkan AOF menjadi Base file, Incremental file, dan Manifest.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Kelemahan AOF pra-7.0: buffer rewrite di RAM menggandakan konsumsi memori dan menyalin delta ke disk dua kali</li>
<li>Arsitektur Redis 7.0+: 1 berkas Base (RDB/AOF), beberapa berkas Incremental (incr.aof), dan 1 berkas Manifest</li>
<li>Penghematan RAM dan pengurangan I/O disk selama proses BGREWRITEAOF berlangsung</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Direktori default Redis 7+: `appendonlydir/` berisi `appendonly.aof.1.base.rdb`, `appendonly.aof.1.incr.aof`, dan `appendonly.aof.manifest`.</p>
<h4>Rumus &amp; prosedur</h4><p>Selama rewrite di Redis 7+, Redis langsung membuka file incremental baru (`incr.2.aof`) untuk menulis perintah baru tanpa menyimpan buffer ganda di RAM parent.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Saat melakukan backup berkala di Redis 7.2, operator menonaktifkan auto-rewrite sementara (`CONFIG SET auto-aof-rewrite-percentage 0`), menyalin seluruh folder `appendonlydir/` secara konsisten, lalu mengaktifkan rewrite kembali. Latihan: Mengapa menyalin hanya berkas `.base.rdb` dari `appendonlydir/` tanpa berkas `.incr.aof` dan `.manifest` berakibat kehilangan data terbaru? (Jawab: `.base.rdb` hanya berisi snapshot saat rewrite terakhir, sedangkan seluruh penulisan setelahnya ada di `.incr.aof`).</p>
<h4>Batas Cakupan</h4><p>Berlaku spesifik untuk Redis &gt;= 7.0; sistem Redis 6.x masih menggunakan berkas tunggal `appendonly.aof`.</p>
<h4>Keterkaitan</h4><p>Pembaruan arsitektural langsung atas Subbab B.</p>
<h4>Kesalahan umum</h4><p>Menghapus manual berkas `.incr.aof` lama dari dalam `appendonlydir/` tanpa melalui manifest/rewrite Redis.</p>
  <p><strong>Sumber:</strong> Redis Inc. (2024). Multi-Part AOF Mechanism (Redis 7.0+). redis.io/docs.</p>
</details>
<details>
<summary><h3>D. Pemulihan Log Korup dengan redis-check-aof dan Kesalahan Tak Sengaja</h3></summary>
<p><strong>Catatan:</strong> Fokus: Pemulihan Log Korup dengan redis-check-aof dan Kesalahan Tak Sengaja.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu memperbaiki berkas AOF yang terpotong akibat listrik padam serta menyelamatkan data dari perintah destruktif seperti FLUSHALL.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Deteksi perintah setengah tertulis di akhir berkas AOF saat startup gagal</li>
<li>Perbaikan otomatis dengan `redis-check-aof --fix &lt;file_atau_manifest&gt;` (memotong ekor log yang tidak lengkap)</li>
<li>Prosedur darurat menyelamatkan dataset pasca `FLUSHALL` (jika belum di-rewrite) dengan menghentikan server dan menghapus baris akhir AOF</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Jalankan `redis-check-aof --fix` selalu pada salinan cadangan terlebih dahulu sebelum menyentuh berkas produksi.</p>
<h4>Rumus &amp; prosedur</h4><p>Jika mati daya terjadi saat menulis perintah ke-1.000.000 sehingga 12 byte terakhir tidak lengkap, `--fix` memangkas tepat perintah terakhir tersebut dan menyelamatkan 999.999 perintah sebelumnya.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Operator tidak sengaja menjalankan `FLUSHALL` di server staging-produksi sebelum rewrite berjalan. Tim segera mematikan Redis (`SHUTDOWN NOSAVE`), menyalin `appendonly.aof`, menghapus baris `FLUSHALL` di akhir berkas, memeriksa via `redis-check-aof`, dan menyalakan ulang server. Latihan: Kapan teknik penyelamatan pasca-FLUSHALL dari AOF ini tidak bisa lagi dilakukan? (Jawab: jika BGREWRITEAOF sudah selesai dijalankan setelah FLUSHALL, karena rewrite memadatkan kondisi kosong).</p>
<h4>Batas Cakupan</h4><p>Fokus pada prosedur pemulihan log AOF; pencegahan perintah berbahaya lewat ACL dibahas di Bab 18.</p>
<h4>Keterkaitan</h4><p>Melengkapi keahlian pemulihan berkas bersama `redis-check-rdb` dari Bab 13.</p>
<h4>Kesalahan umum</h4><p>Menjalankan `redis-check-aof --fix` secara membabi buta pada berkas AOF tunggal tanpa mencadangkannya terlebih dahulu.</p>
  <p><strong>Sumber:</strong> Redis Inc. (2024). AOF Corruption &amp; Recovery Guide. redis.io/docs.</p>
</details>
<details>
<summary><h3>E. Matriks Strategi Persistensi: Cache Murni vs RDB vs AOF vs Hibrida</h3></summary>
<p><strong>Catatan:</strong> Fokus: Matriks Strategi Persistensi: Cache Murni vs RDB vs AOF vs Hibrida.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu merumuskan kebijakan persistensi optimal untuk empat profil beban kerja berbeda di perusahaan.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Profil 1: Cache murni (tanpa RDB &amp; AOF) untuk latensi nol I/O saat RDBMS menjadi sumber kebenaran</li>
<li>Profil 2: RDB saja untuk cache hangat (warm cache) yang mahal di-recompute ulang</li>
<li>Profil 3: AOF + RDB (dengan preamble) untuk penyimpanan state kritis, antrean Streams, atau kuota</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Matriks: Cache Murni (RPO=tak hingga, I/O=0); RDB (RPO=menit, restart cepat); AOF everysec+RDB (RPO&lt;=1-2 s, durabilitas tinggi).</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk instance khusus cache 64 GB yang isinya bisa dibangun ulang dari DB dalam 2 menit, mematikan persistensi menghemat 100% ruang disk dan menghilangkan jeda fork().</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Perusahaan memisahkan dua klaster Redis: Klaster A (Session &amp; Streams pembayaran) memakai RDB + Multi-Part AOF `everysec`; Klaster B (Catalog Page Cache) menonaktifkan persistensi total dengan `allkeys-lfu`. Latihan: Mengapa menggabungkan AOF `everysec` dengan RDB di Klaster A tetap disarankan meski saat restart Redis memuat AOF? (Jawab: berkas RDB menyediakan arsip snapshot point-in-time tunggal yang ringkas untuk dipindahkan ke object storage eksternal).</p>
<h4>Batas Cakupan</h4><p>Menutup blok persistensi (Bab 13-14) dan membuka blok High Availability &amp; Replikasi (Bab 15-16).</p>
<h4>Keterkaitan</h4><p>Sintesis Bab 13 dan Bab 14.</p>
<h4>Kesalahan umum</h4><p>Mengaktifkan AOF + RDB pada instance cache sementara berkapasitas penuh tanpa menyisakan ruang RAM dan disk untuk CoW dan rewrite.</p>
  <p><strong>Sumber:</strong> Redis Inc. (2024). Redis Persistence Best Practices. redis.io/docs; Carlson, J. L. (2013). Redis in Action (Bab 4).</p>
</details>
</details>

<details>
<summary><h2>Bab 15: Replikasi Master-Replica dan Sinkronisasi PSYNC2</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan arsitektur replikasi asinkron single-leader Redis, mekanisme Full Resync vs Diskless Replication, protokol PSYNC2 pasca-failover, perhitungan ukuran buffer backlog, serta pencegahan split-brain.</p>
<details>
<summary><h3>A. Arsitektur Replikasi Asinkron dan Peran Read Replica</h3></summary>
<p><strong>Catatan:</strong> Fokus: Arsitektur Replikasi Asinkron dan Peran Read Replica.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menyusun topologi Master-Replica satu arah untuk penskalaan beban baca (read scaling) dan ketahanan data dasar.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Alur replikasi asinkron: Master membalas `+OK` ke klien sebelum meneruskan stream mutasi ke Replica</li>
<li>Konfigurasi `replicaof &lt;masterip&gt; &lt;masterport&gt;` dan mode default `replica-read-only yes`</li>
<li>Pemanfaatan read replica untuk kueri analitik berat (`SCAN`, `ZRANGE`) tanpa mengganggu jalur tulis Master</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Lag replikasi L_rep = master_repl_offset - slave_repl_offset (dalam byte).</p>
<h4>Rumus &amp; prosedur</h4><p>Pada kondisi jaringan sehat LAN (&lt; 0,5 ms), replika tertinggal beberapa ratus mikrodetik; namun saat terjadi lonjakan tulis besar, lag dapat melebar hingga ratusan milidetik atau detik.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Aplikasi berita menempatkan 1 Master untuk menulis komentar baru dan 3 Read Replica untuk melayani 80.000 pembaca/detik. Latihan: Apakah membaca dari Read Replica menjamin read-your-own-writes seketika setelah klien menerima `+OK` dari Master? (Jawab: tidak, karena replikasi Redis bersifat asinkron secara bawaan).</p>
<h4>Batas Cakupan</h4><p>Fokus pada replikasi bawaan Redis; tidak membahas replikasi sinkron multi-master (CRDT Active-Active adalah fitur komersial Redis Enterprise).</p>
<h4>Keterkaitan</h4><p>Membuka blok High Availability (Bab 15-16) setelah persistensi disk (Bab 13-14).</p>
<h4>Kesalahan umum</h4><p>Menjalankan perintah tulis pada replika dengan mengubah `replica-read-only no`, yang menyebabkan data lokal menyimpang dan tertimpa saat full resync.</p>
  <p><strong>Sumber:</strong> Redis Inc. (2024). Redis Replication Documentation. redis.io/docs; Kleppmann, M. (2017). Designing Data-Intensive Applications (Bab 5).</p>
</details>
<details>
<summary><h3>B. Full Resynchronization dan Diskless Replication</h3></summary>
<p><strong>Catatan:</strong> Fokus: Full Resynchronization dan Diskless Replication.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu memahami fase mahal Full Resync serta mengoptimalkannya di lingkungan disk lambat menggunakan Diskless Replication.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Tiga tahap Full Resync: Master menjalankan BGSAVE -&gt; mengirim berkas RDB -&gt; mengirim buffer perintah mutasi selama transfer</li>
<li>Dampak beban: CPU fork(), CoW RAM, disk I/O Master, dan downtime baca di Replica saat memuat RDB</li>
<li>Konfigurasi `repl-diskless-sync yes` dan `repl-diskless-sync-delay 5` untuk mengalirkan RDB langsung lewat soket</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>repl-diskless-sync yes; repl-diskless-sync-delay 5 (detik tunggu agar 1 aliran RDB melayani beberapa replika sekaligus).</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk dataset 40 GB melalui jaringan 10 Gbps (~1 GB/detik) dan NVMe lambat, Diskless Replication menghilangkan penulisan/pembacaan 40 GB ke disk lokal dan memangkas waktu sinkronisasi hingga 50%.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Klaster di cloud dengan disk EBS ber-IOPS terbatas mengaktifkan `repl-diskless-sync yes` dan `repl-diskless-load swapdb` agar replika baru tersinkron langsung melalui jaringan 10 Gbps tanpa membuat disk Master jenuh. Latihan: Kapan `repl-diskless-sync` sebaiknya dimatikan (`no`)? (Jawab: jika jaringan lambat dan disk lokal sangat cepat, atau jika Anda ingin berkas RDB tersimpan sebagai penampung sementara di disk).</p>
<h4>Batas Cakupan</h4><p>Fokus pada sinkronisasi awal skala besar; sinkronisasi parsial dibahas pada Subbab C.</p>
<h4>Keterkaitan</h4><p>Menghubungkan BGSAVE (Bab 13) ke mekanisme transfer antar-node.</p>
<h4>Kesalahan umum</h4><p>Menyalakan banyak replika baru bersamaan saat jam sibuk tanpa `repl-diskless-sync-delay`, yang memaksa Master melakukan berkali-kali fork() RDB.</p>
  <p><strong>Sumber:</strong> Redis Inc. (2024). Diskless Replication &amp; Full Sync. redis.io/docs.</p>
</details>
<details>
<summary><h3>C. Protokol PSYNC2 dan Penentuan Ukuran Replication Backlog</h3></summary>
<p><strong>Catatan:</strong> Fokus: Protokol PSYNC2 dan Penentuan Ukuran Replication Backlog.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menghitung ukuran `repl-backlog-size` yang tepat dan menjelaskan cara PSYNC2 menghindari full resync pasca-failover.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Komponen PSYNC: 40-karakter Replication ID (`master_replid`) dan byte `offset` monotonik</li>
<li>Keunggulan PSYNC2 (Redis 4.0+): menyimpan `master_replid2` dan `second_repl_offset` sehingga replika lain tetap bisa partial-sync ke Master baru hasil promosi</li>
<li>Rumus ukuran circular buffer `repl-backlog-size` (default 1 MB terlalu kecil untuk produksi!)</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>repl_backlog_size &gt;= laju_tulis_byte_per_detik * durasi_putus_maks_detik (kalikan faktor aman 1,5-2x).</p>
<h4>Rumus &amp; prosedur</h4><p>Jika laju tulis puncak = 8 MB/detik dan tim ingin menoleransi putus jaringan replika selama 60 detik tanpa full resync, maka `repl-backlog-size` minimal = 8 * 60 * 1,5 = 720 MB (misal disetel 1 GB).</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Sebelumnya setiap kali Sentinel mempromosikan Replica-1 menjadi Master baru, Replica-2 melakukan full resync 30 GB. Dengan PSYNC2, Replica-2 mencocokkan `master_replid2` milik Replica-1 dan cukup menyedot selisih beberapa MB dari backlog dalam &lt; 1 detik. Latihan: Hitung `repl-backlog-size` minimum untuk laju tulis 5 MB/detik dan toleransi putus 120 detik dengan faktor aman 2x (Jawab: 5 * 120 * 2 = 1.200 MB).</p>
<h4>Batas Cakupan</h4><p>Membahas mekanisme PSYNC2 pada Redis &gt;= 4.0; versi Redis 2.8/3.x tidak lagi disarankan di produksi.</p>
<h4>Keterkaitan</h4><p>Menjadi mekanisme inti agar failover Sentinel (Bab 16) berjalan mulus tanpa badai full sync.</p>
<h4>Kesalahan umum</h4><p>Membiarkan `repl-backlog-size 1mb` bawaan pada server dengan trafik tulis puluhan MB/detik, sehingga gangguan jaringan 1 detik pun memicu full resync berulang.</p>
  <p><strong>Sumber:</strong> Redis Inc. (2024). Partial Resynchronization (PSYNC2). redis.io/docs.</p>
</details>
<details>
<summary><h3>D. Pencegahan Split-Brain dengan min-replicas-to-write</h3></summary>
<p><strong>Catatan:</strong> Fokus: Pencegahan Split-Brain dengan min-replicas-to-write.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu melindungi Master lama yang terisolasi jaringan dari menerima penulisan palsu (split-brain) memakai `min-replicas-to-write` dan `min-replicas-max-lag`.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Skenario split-brain: Master lama terputus dari Sentinel/replika, namun klien masih sempat menulis ke Master lama sebelum menyadari failover</li>
<li>Cara kerja `min-replicas-to-write N` dan `min-replicas-max-lag T` (detik)</li>
<li>Trade-off CAP: menolak penulisan di Master terisolasi demi menjaga konsistensi data pasca-failover</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>min-replicas-to-write 1; min-replicas-max-lag 10 (untuk topologi 1 Master + 2 Replica).</p>
<h4>Rumus &amp; prosedur</h4><p>Jika Master lama tidak menerima ACK heartbeat dari minimal 1 replika dalam 10 detik terakhir, Master lama otomatis menolak seluruh perintah tulis baru dengan error NOREPLICAS.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Pada topologi 1 Master + 2 Replica + 3 Sentinel, `min-replicas-to-write 1` dan `min-replicas-max-lag 5` membatasi kehilangan data saat partisi jaringan maksimal sebesar penulisan dalam 5 detik sebelum Master lama berhenti menerima tulis. Latihan: Apa konsekuensi ketersediaan (availability) jika hanya ada 1 Master + 1 Replica dan kita menyetel `min-replicas-to-write 1`, lalu satu-satunya Replica mati untuk pemeliharaan? (Jawab: Master ikut menolak seluruh perintah tulis hingga Replica menyala kembali).</p>
<h4>Batas Cakupan</h4><p>Membahas mitigasi split-brain pada level node Redis; mekanisme quorum failover dibahas pada Bab 16.</p>
<h4>Keterkaitan</h4><p>Menghubungkan replikasi asinkron dengan ketahanan failover di Bab 16.</p>
<h4>Kesalahan umum</h4><p>Menyetel `min-replicas-to-write 2` pada topologi yang hanya memiliki 2 replika total (satu replika mati akan melumpuhkan seluruh penulisan klaster).</p>
  <p><strong>Sumber:</strong> Kleppmann, M. (2017). Designing Data-Intensive Applications (Bab 5 &amp; 9). O'Reilly Media; Redis Inc. (2024). Replication Safety.</p>
</details>
<details>
<summary><h3>E. Perintah WAIT untuk Replikasi Semi-Sinkron Terbatas</h3></summary>
<p><strong>Catatan:</strong> Fokus: Perintah WAIT untuk Replikasi Semi-Sinkron Terbatas.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu memakai perintah `WAIT` pada transaksi tertentu yang membutuhkan konfirmasi pengiriman ke replika sebelum membalas klien.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Sintaks `WAIT numreplicas timeout_ms` setelah perintah tulis pada koneksi yang sama</li>
<li>Cara kerja: memblokir klien hingga minimal `numreplicas` mencapai offset tulis terkini atau timeout habis</li>
<li>Batas jaminan `WAIT`: memastikan replika menerima perintah di memori, bukan menjamin fsync ke disk replika</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>WAIT 1 1000; kembalian = jumlah replika aktual yang telah menyinkronkan offset tersebut (bisa &lt; numreplicas jika timeout).</p>
<h4>Rumus &amp; prosedur</h4><p>Jika `WAIT 1 500` mengembalikan `0`, aplikasi mengetahui penulisan belum sempat terkirim ke replika mana pun dalam 500 ms dan dapat mencatat peringatan atau mengulang.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Pembuatan token sesi otentikasi kritis menjalankan `MULTI -&gt; SET sess:99 ... -&gt; EXEC` diikuti `WAIT 1 200` sehingga probabilitas token hilang bila Master langsung mati dalam hitungan milidetik berkurang drastis. Latihan: Mengapa `WAIT` tidak mengubah Redis menjadi sistem konsisten linier (linearizable) penuh? (Jawab: perintah tetap sudah dieksekusi di Master sebelum WAIT dan tetap hilang jika Master dan replika belum melakukan fsync atau saat failover tidak sinkron).</p>
<h4>Batas Cakupan</h4><p>Menekankan sifat semi-sinkron terbatas dari `WAIT`; konsensus kuat berada di luar desain utama Redis.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 15 dan mempersiapkan pembaca masuk ke otomasi failover di Bab 16 (Redis Sentinel).</p>
<h4>Kesalahan umum</h4><p>Memakai `WAIT 2 0` (timeout tak terbatas) pada jalur panas API, yang menggantung thread klien selamanya jika satu replika mati.</p>
  <p><strong>Sumber:</strong> Redis Inc. (2024). WAIT Command Specification. redis.io/docs.</p>
</details>
</details>

<details>
<summary><h2>Bab 16: High Availability dengan Redis Sentinel</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas arsitektur Redis Sentinel untuk pemantauan kesehatan otomatis, pembedaan SDOWN dan ODOWN berbasis kuorum, pemilihan replika terbaik saat failover, serta integrasi klien yang sadar Sentinel.</p>
<details>
<summary><h3>A. Arsitektur Sentinel, Topologi Minimal, dan Deteksi SDOWN vs ODOWN</h3></summary>
<p><strong>Catatan:</strong> Fokus: Arsitektur Sentinel, Topologi Minimal, dan Deteksi SDOWN vs ODOWN.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu merancang topologi minimal 3 node Sentinel independen serta membedakan status Subjective Down (SDOWN) dan Objective Down (ODOWN).</p>
<h4>Poin bahasan</h4>
<ul>
<li>Empat tugas Sentinel: Monitoring, Notification, Automatic Failover, dan Configuration Provider</li>
<li>SDOWN (deteksi lokal 1 Sentinel melewati `down-after-milliseconds`) vs ODOWN (konsensus &gt;= `quorum` Sentinel sepakat Master mati)</li>
<li>Penempatan fisik: minimal 3 node Sentinel di zona/host terpisah (bukan di dalam host Master tunggal)</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Topologi standar = N = 3 (atau 5) node Sentinel; quorum Q = floor(N/2) + 1 (untuk N=3, Q=2).</p>
<h4>Rumus &amp; prosedur</h4><p>Jika `down-after-milliseconds = 5000`, satu Sentinel menandai SDOWN setelah 5 detik tanpa balasan PING; setelah minimal Q = 2 Sentinel sepakat, status naik menjadi ODOWN.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Pada topologi 3 zona ketersediaan (AZ-A, AZ-B, AZ-C), Master dan Sentinel-1 di AZ-A, Replica-1 dan Sentinel-2 di AZ-B, Replica-2 dan Sentinel-3 di AZ-C. Jika AZ-A putus, Sentinel-2 dan Sentinel-3 mencapai kuorum Q=2 dan memicu failover. Latihan: Mengapa topologi 2 Sentinel dengan quorum 2 atau 1 tidak direkomendasikan? (Jawab: jika quorum 2, matinya 1 Sentinel melumpuhkan failover; jika quorum 1 pada 2 node, kedua sisi bisa bertindak terpisah saat partisi).</p>
<h4>Batas Cakupan</h4><p>Fokus pada mode High Availability Sentinel (untuk satu set Master-Replica). Mode sharding Redis Cluster (yang punya mekanisme failover sendiri tanpa Sentinel) dibahas di Bab 17.</p>
<h4>Keterkaitan</h4><p>Melanjutkan Bab 15 dengan mengotomatiskan promosi replika ketika Master gagal.</p>
<h4>Kesalahan umum</h4><p>Menjalankan seluruh 3 proses Sentinel di satu VM yang sama dengan Master; jika VM itu mati, seluruh pemantauan ikut lenyap.</p>
  <p><strong>Sumber:</strong> Redis Inc. (2024). High Availability with Redis Sentinel. redis.io/docs.</p>
</details>
<details>
<summary><h3>B. Kuorum Deteksi vs Mayoritas Otorisasi dan Pemilihan Leader Sentinel</h3></summary>
<p><strong>Catatan:</strong> Fokus: Kuorum Deteksi vs Mayoritas Otorisasi dan Pemilihan Leader Sentinel.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu membedakan peran `quorum` (untuk mendeklarasikan ODOWN) dan `majority` (untuk memilih pemimpin failover).</p>
<h4>Poin bahasan</h4>
<ul>
<li>Pemisahan dua ambang: `quorum` hanya menyepakati Master mati; `majority = floor(N/2) + 1` wajib tercapai agar satu Sentinel terpilih menjadi leader failover</li>
<li>Protokol pemilihan leader berbasis Raft-like epoch dan voting acak</li>
<li>Skenario di mana quorum = 2 tercapai pada klaster 5 Sentinel, tetapi failover tertunda karena tidak mencapai majority = 3</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Untuk N = 5 Sentinel: majority = floor(5/2) + 1 = 3. Quorum Q bisa disetel 2 atau 3, namun otorisasi failover mutlak butuh &gt;= 3 suara.</p>
<h4>Rumus &amp; prosedur</h4><p>Jika 2 dari 5 Sentinel berada di partisi minoritas dengan Q = 2, mereka boleh menandai ODOWN tetapi TIDAK dapat memperoleh 3 suara majority untuk melakukan failover ilegal.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Klaster kritis memakai 5 Sentinel (majority = 3) dengan `sentinel monitor mymaster 10.0.1.10 6379 3`. Saat Master gagal, setiap Sentinel menaikkan epoch dan memilih satu leader dalam &lt; 1 detik setelah ODOWN. Latihan: Pada klaster 3 Sentinel dengan quorum disetel 2, jika 2 Sentinel terisolasi bersama 1 Replica (sedangkan Master asli dan 1 Sentinel lain di sisi seberang), apa yang terjadi? (Jawab: sisi dengan 2 Sentinel mencapai quorum 2 dan majority 2 sehingga mempromosikan Replica menjadi Master baru, sementara `min-replicas-to-write` menghentikan penulisan di Master lama).</p>
<h4>Batas Cakupan</h4><p>Fokus pada protokol pemilihan di dalam Sentinel; integrasi klien dibahas pada Subbab D.</p>
<h4>Keterkaitan</h4><p>Memperdalam mekanisme konsensus di balik Subbab A.</p>
<h4>Kesalahan umum</h4><p>Menyetel `quorum` lebih besar dari jumlah Sentinel aktif yang tersisa (misal Q = 3 pada 3 Sentinel lalu 1 Sentinel dimatikan untuk maintenance), yang membuat failover mustahil terjadi.</p>
  <p><strong>Sumber:</strong> Redis Inc. (2024). Sentinel Quorum &amp; Leader Election. redis.io/docs.</p>
</details>
<details>
<summary><h3>C. Seleksi Replika Terbaik, Promosi, dan Epoch Konfigurasi</h3></summary>
<p><strong>Catatan:</strong> Fokus: Seleksi Replika Terbaik, Promosi, dan Epoch Konfigurasi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu memprediksi replika mana yang akan dipromosikan oleh Sentinel berdasarkan aturan peringkat dan menyetel `replica-priority`.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Kriteria penyaringan awal: singkirkan replika yang terputus terlalu lama dari Master (`down-after-milliseconds * 10`)</li>
<li>Urutan seleksi pemenang: (1) `replica-priority` terkecil (&gt; 0), (2) `repl_offset` terbesar (data paling mutakhir), (3) `runid` terkecil secara leksikografis</li>
<li>Parameter `parallel-syncs` untuk mencegah seluruh replika melakukan sinkronisasi ulang serentak membebani Master baru</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>replica-priority default = 100 (nilai 0 = dilarang dipromosikan menjadi Master); parallel-syncs default = 1.</p>
<h4>Rumus &amp; prosedur</h4><p>Jika Replica-A (`priority=100, offset=950.000`) dan Replica-B (`priority=100, offset=952.000`) bersaing, Replica-B menang karena offset-nya lebih mutakhir 2.000 byte.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Replika di pusat data cadangan (DR site) berlatensi tinggi diberi `replica-priority 0` agar ia tetap menerima replikasi tetapi tidak pernah dipilih menjadi Master utama secara otomatis. Latihan: Mengapa `parallel-syncs 1` lebih aman daripada `parallel-syncs 5` pada klaster dengan 5 replika? (Jawab: menjaga agar replika yang tersisa melakukan sinkronisasi ke Master baru secara bergiliran sehingga Master baru tidak langsung terbebani lonjakan transfer serentak).</p>
<h4>Batas Cakupan</h4><p>Fokus pada prosedur internal failover Sentinel; pencegahan kehilangan data asinkron merujuk kembali ke Bab 15 Subbab D.</p>
<h4>Keterkaitan</h4><p>Menjelaskan kelanjutan alur setelah leader terpilih di Subbab B.</p>
<h4>Kesalahan umum</h4><p>Membiarkan `replica-priority 100` pada replika berspesifikasi RAM lebih kecil atau berada di wilayah jarak jauh.</p>
  <p><strong>Sumber:</strong> Redis Inc. (2024). Sentinel Replica Selection &amp; Failover Steps. redis.io/docs.</p>
</details>
<details>
<summary><h3>D. Integrasi Klien Sadar-Sentinel dan Pembaharuan Koneksi</h3></summary>
<p><strong>Catatan:</strong> Fokus: Integrasi Klien Sadar-Sentinel dan Pembaharuan Koneksi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menghubungkan aplikasi ke Redis Sentinel dengan benar agar perpindahan alamat Master pasca-failover berlangsung otomatis.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Alur koneksi klien: tanyakan `SENTINEL get-master-addr-by-name &lt;name&gt;` ke daftar Sentinel -&gt; verifikasi peran dengan `ROLE` -&gt; langganan saluran `+switch-master`</li>
<li>Bahaya menghubungkan klien melalui DNS statis atau HAProxy tanpa mekanisme health-check peran `ROLE: master`</li>
<li>Penanganan error `READONLY` saat koneksi lama masih mengarah ke Master lama yang telah turun pangkat</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Driver klien wajib menerima daftar seluruh host Sentinel (misal 3 IP) dan nama layanan (`mymaster`), bukan IP Master tunggal.</p>
<h4>Rumus &amp; prosedur</h4><p>Total waktu pemulihan layanan sisi aplikasi: T_recover = T_down_detect + T_failover + T_client_reconnect (umumnya 6-15 detik dengan `down-after-milliseconds 5000`).</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Aplikasi Python (`redis.sentinel.Sentinel`) atau Go (`go-redis NewFailoverClient`) langsung memutus koneksi ke Master lama ketika menerima balasan `READONLY You can't write against a read only replica` dan menanyakan alamat Master baru ke Sentinel. Latihan: Mengapa mengarahkan aplikasi ke Virtual IP (VIP) atau Load Balancer TCP tanpa pengecekan perintah `ROLE` berbahaya saat failover? (Jawab: koneksi TCP lama ke Master lama bisa tetap terbuka meski ia sudah berubah menjadi replika read-only).</p>
<h4>Batas Cakupan</h4><p>Membahas prinsip integrasi klien lintas bahasa tanpa terikat pada satu framework spesifik.</p>
<h4>Keterkaitan</h4><p>Menjembatani sisi server Sentinel (Subbab A-C) dengan keandalan aplikasi klien.</p>
<h4>Kesalahan umum</h4><p>Menyimpan hasil IP dari `get-master-addr-by-name` di cache statis aplikasi saat startup tanpa mekanisme refresh saat terjadi error koneksi atau READONLY.</p>
  <p><strong>Sumber:</strong> Redis Inc. (2024). Sentinel Client Specification. redis.io/docs.</p>
</details>
<details>
<summary><h3>E. Uji Chaos Failover dan Pengukuran Jendela Kehilangan Data</h3></summary>
<p><strong>Catatan:</strong> Fokus: Uji Chaos Failover dan Pengukuran Jendela Kehilangan Data.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu merancang skenario pengujian failover terkontrol (game day) di staging untuk memverifikasi waktu pemulihan dan jendela kehilangan data.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Simulasi kegagalan nyata: `DEBUG SEGFAULT` atau isolasi jaringan `iptables` (bukan sekadar `SHUTDOWN` halus)</li>
<li>Pengukuran jumlah transaksi yang hilang selama jendela asinkron sebelum `min-replicas-to-write` aktif</li>
<li>Verifikasi bahwa Master lama yang hidup kembali otomatis turun menjadi replika Master baru tanpa konflik</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Uji metrik utama: T_failover (target &lt; 15 s) dan N_lost_writes (jumlah penulisan berstatus +OK yang tidak ada di Master baru).</p>
<h4>Rumus &amp; prosedur</h4><p>Jika aplikasi mengirim 1.000 tulis/detik dan `down-after-milliseconds = 5000`, saat Master terputus mendadak tanpa `WAIT`, maksimal penulisan yang sempat diterima sebelum `min-replicas-max-lag` menghentikannya adalah sekitar laju tulis dikali lag replikasi.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Tim SRE menjalankan `redis-cli -p 6379 DEBUG SLEEP 10` di staging sambil skrip uji mengirim 500 counter unik/detik dan memverifikasi aplikasi pulih dalam 8 detik dengan Master lama otomatis berubah menjadi replika. Latihan: Mengapa pengujian failover dengan perintah `SHUTDOWN` saja tidak cukup mewakili kegagalan produksi? (Jawab: `SHUTDOWN` menutup soket secara bersih sehingga replika langsung mendeteksi EOF, sedangkan jaringan putus atau kernel hang baru terdeteksi setelah `down-after-milliseconds`).</p>
<h4>Batas Cakupan</h4><p>Menutup Bab 16; menjadi pijakan sebelum beralih ke penskalaan horizontal di Bab 17 (Redis Cluster).</p>
<h4>Keterkaitan</h4><p>Menutup arsitektur High Availability simpul tunggal dan membuka bab sharding terdistribusi.</p>
<h4>Kesalahan umum</h4><p>Menganggap konfigurasi Sentinel sudah siap produksi hanya karena `INFO sentinel` berstatus `ok`, tanpa pernah menguji simulasi pemutusan jaringan nyata.</p>
  <p><strong>Sumber:</strong> Redis Inc. (2024). Testing Sentinel Failover. redis.io/docs.</p>
</details>
</details>

<details>
<summary><h2>Bab 17: Redis Cluster: Hash Slots, Gossip Protocol, dan Skalabilitas Horizontal</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas arsitektur terdistribusi Redis Cluster untuk memecah batasan RAM dan CPU satu mesin melalui partisi 16.384 hash slots, aturan Hash Tags untuk operasi multi-kunci, protokol gossip, pengalihan klien (-MOVED/-ASK), resharding daring, serta batasan konsistensi klaster.</p>
<details>
<summary><h3>A. Partisi 16.384 Hash Slots dan Algoritma CRC16</h3></summary>
<p><strong>Catatan:</strong> Fokus: Partisi 16.384 Hash Slots dan Algoritma CRC16.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menghitung alokasi slot kunci pada Redis Cluster serta menjelaskan alasan jumlah slot ditetapkan tepat 16.384.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Pemetaan deterministik: `slot = CRC16(key) mod 16384` (rentang slot `0` sampai `16383`)</li>
<li>Alasan desain 16.384 (2^14) slot: ukuran bitmap header gossip tiap paket heartbeat hanya 2 KB (16384 / 8 bit), bukan 8 KB seperti 65.536 slot</li>
<li>Topologi minimal produksi Redis Cluster: 3 Master + 3 Replica (6 node, masing-masing Master memegang ~5.461 slot)</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Slot(k) = CRC16(k) mod 16384; bitmap slot di pesan gossip = 2.048 byte (2 KB); batas node klaster praktis &lt;= 1.000 node.</p>
<h4>Rumus &amp; prosedur</h4><p>Pada klaster 3 Master: Master-1 memegang slot 0-5460, Master-2 memegang 5461-10922, dan Master-3 memegang 10923-16383.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Klaster 300 GB RAM dibagi ke 6 shard Master (50 GB per Master) sehingga beban penulisan dan operasi `fork()` BGSAVE tersebar ke 6 mesin berbeda. Latihan: Jika klaster hanya memiliki 2 Master dan 1 Master mati, mengapa klaster berhenti melayani meski Master ke-2 hidup? (Jawab: dengan 2 Master tidak ada mayoritas kuorum (2/2) saat 1 mati, dan separuh slot hilang; minimal dibutuhkan 3 Master untuk kuorum).</p>
<h4>Batas Cakupan</h4><p>Fokus pada Redis Cluster OSS terdesentralisasi; tidak membahas proxy pihak ketiga (seperti Twemproxy) secara mendalam.</p>
<h4>Keterkaitan</h4><p>Membuka solusi penskalaan horizontal ketika kapasitas RAM atau CPU satu Master di Bab 15-16 terlampaui.</p>
<h4>Kesalahan umum</h4><p>Membangun Redis Cluster hanya dengan 2 node Master tanpa replika, yang langsung gagal memenuhi kuorum saat satu node bermasalah.</p>
  <p><strong>Sumber:</strong> Redis Inc. (2024). Redis Cluster Specification. redis.io/docs.</p>
</details>
<details>
<summary><h3>B. Hash Tags `{...}` dan Batasan Operasi Multi-Kunci (CROSSSLOT)</h3></summary>
<p><strong>Catatan:</strong> Fokus: Hash Tags `{...}` dan Batasan Operasi Multi-Kunci (CROSSSLOT).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu merancang penamaan kunci menggunakan Hash Tags agar operasi multi-kunci (`MGET`, `MULTI`, `Lua`) tetap berjalan di Redis Cluster tanpa error `CROSSSLOT`.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Aturan Hash Tag: jika kunci mengandung pasangan kurung kurawal `{...}` tidak kosong pertama, hanya substring di dalam `{...}` yang di-hash CRC16</li>
<li>Error `CROSSSLOT Keys in request don't hash to the same slot` pada perintah multi-kunci lintas slot</li>
<li>Risiko Hash Tag terlalu lebar: seluruh data bertumpuk di satu slot hingga memicu hot-shard</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Contoh: `{user:1001}:profile` dan `{user:1001}:cart` dijamin jatuh ke slot yang sama karena keduanya hanya me-hash `user:1001`.</p>
<h4>Rumus &amp; prosedur</h4><p>Jika seluruh pengguna di Jakarta memakai tag `{jkt}:order:...`, 100% trafik Jakarta jatuh ke 1 dari 16.384 slot (1 shard), merusak pemerataan klaster.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Skrip Lua transfer saldo antar dua akun milik pengguna yang sama memakai kunci `{uid:882}:wallet_idr` dan `{uid:882}:wallet_point` sehingga aman dieksekusi dalam 1 `FCALL` tanpa `CROSSSLOT`. Latihan: Apa hasil hash tag pada kunci `order:{123}:{456}`? (Jawab: Redis hanya menggunakan isi pasangan kurung kurawal tidak kosong pertama, yaitu `123`).</p>
<h4>Batas Cakupan</h4><p>Fokus pada kompatibilitas multi-kunci di klaster; untuk MGET ratusan kunci acak tanpa hash tag, klien memecah permintaan per-shard secara paralel.</p>
<h4>Keterkaitan</h4><p>Penerapan langsung Bab 2 (penamaan kunci) dan Bab 10 (skrip Lua) ke lingkungan klaster.</p>
<h4>Kesalahan umum</h4><p>Menempatkan hash tag konstan seperti `{prod}` pada jutaan kunci produk, yang memaksa seluruh kunci masuk ke satu shard tunggal dan menyebabkan shard itu kehabisan RAM.</p>
  <p><strong>Sumber:</strong> Redis Inc. (2024). Redis Cluster Hash Tags. redis.io/docs.</p>
</details>
<details>
<summary><h3>C. Protokol Gossip dan Pengalihan Klien (-MOVED vs -ASK)</h3></summary>
<p><strong>Catatan:</strong> Fokus: Protokol Gossip dan Pengalihan Klien (-MOVED vs -ASK).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu membedakan respons pengalihan `-MOVED` (permanen) dan `-ASK` (sementara selama resharding) serta cara kerja cluster bus port.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Port data klien (misal 6379) dan port Cluster Bus (port data + 10000, misal 16379) untuk gossip PING/PONG</li>
<li>Respons `-MOVED &lt;slot&gt; &lt;ip&gt;:&lt;port&gt;`: slot memang milik node lain -&gt; klien wajib memperbarui tabel pemetaan slot lokalnya</li>
<li>Respons `-ASK &lt;slot&gt; &lt;ip&gt;:&lt;port&gt;`: slot sedang bermigrasi -&gt; klien kirim `ASKING` lalu perintah ke node tujuan tanpa mengubah tabel slot permanen</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Cluster Bus Port = client_port + 10000 (wajib dibuka di firewall antar-node klaster, jangan dibuka ke publik!).</p>
<h4>Rumus &amp; prosedur</h4><p>Klien cluster-aware menyimpan peta 16.384 slot di memori sehingga 99,9% perintah langsung menuju node yang tepat dalam 1 hop tanpa `-MOVED`.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Ketika Master-1 menerima perintah untuk kunci di slot 7200 yang sudah pindah ke Master-2, Master-1 membalas `-MOVED 7200 10.0.1.12:6379`; driver klien langsung mengulang ke `10.0.1.12:6379` dan memperbarui cache peta slotnya. Latihan: Mengapa klien yang menerima `-ASK` harus mengirim perintah `ASKING` sebelum mengulang perintah aslinya ke node tujuan? (Jawab: selama migrasi belum selesai, node tujuan masih menandai slot sebagai IMPORTING dan akan menolak akses reguler tanpa flag `ASKING` satu kali).</p>
<h4>Batas Cakupan</h4><p>Membahas mekanisme routing klaster di sisi server dan klien; detail firewall dibahas kembali di Bab 18.</p>
<h4>Keterkaitan</h4><p>Menjelaskan cara klien menemukan data secara efisien di atas arsitektur Subbab A.</p>
<h4>Kesalahan umum</h4><p>Lupa membuka port `client_port + 10000` (16379) di security group antar-node, yang membuat node gagal membentuk klaster dan terus berstatus `cluster_state:fail`.</p>
  <p><strong>Sumber:</strong> Redis Inc. (2024). Redis Cluster Protocol &amp; Client Redirections. redis.io/docs.</p>
</details>
<details>
<summary><h3>D. Resharding Daring, Penambahan Node, dan Rebalancing Slot</h3></summary>
<p><strong>Catatan:</strong> Fokus: Resharding Daring, Penambahan Node, dan Rebalancing Slot.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menambah shard baru ke klaster yang sedang berjalan dan memindahkan sebagian hash slot secara daring tanpa menghentikan layanan.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Alur migrasi 1 slot: tandai `IMPORTING` di tujuan, `MIGRATING` di sumber, pindahkan kunci bertahap dengan `MIGRATE`, lalu tetapkan kepemilikan baru `CLUSTER SETSLOT ... NODE`</li>
<li>Penggunaan `redis-cli --cluster reshard` dan `--cluster rebalance`</li>
<li>Dampak Big-Key saat migrasi slot: perintah `MIGRATE` memblokir selama kunci raksasa dipindahkan</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Parameter `cluster-node-timeout` (default 15000 ms) menentukan seberapa cepat node dianggap gagal dan memicu failover klaster.</p>
<h4>Rumus &amp; prosedur</h4><p>Saat menambah Master-4 ke klaster 3 Master, sebanyak ~4.096 slot (16.384 / 4) dipindahkan bertahap dari Master 1, 2, dan 3 ke Master-4.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Sebelum trafik Harbolnas naik 3x lipat, tim menambahkan 2 shard baru dan menjalankan `redis-cli --cluster rebalance` di luar jam puncak agar tiap shard hanya menampung 16.384 / 5 ~ 3.276 slot. Latihan: Mengapa keberadaan Big-Key berukuran 500 MB berbahaya saat proses resharding klaster? (Jawab: pemindahan 1 kunci berukuran ratusan MB lewat `MIGRATE` memblokir kedua node sumber dan tujuan hingga memicu timeout klaster).</p>
<h4>Batas Cakupan</h4><p>Fokus pada ekspansi horizontal klaster; penanganan Big-Key dibahas lebih lanjut di Bab 19.</p>
<h4>Keterkaitan</h4><p>Operasional lanjutan dari Subbab A dan C.</p>
<h4>Kesalahan umum</h4><p>Menghapus node Master lama dari klaster sebelum memindahkan seluruh hash slot-nya ke node lain (`--cluster del-node` akan gagal atau meninggalkan slot kosong).</p>
  <p><strong>Sumber:</strong> Redis Inc. (2024). Redis Cluster Resharding &amp; Rebalancing. redis.io/docs.</p>
</details>
<details>
<summary><h3>E. Failover Otomatis Klaster, Kuorum Master, dan Perilaku Split-Brain</h3></summary>
<p><strong>Catatan:</strong> Fokus: Failover Otomatis Klaster, Kuorum Master, dan Perilaku Split-Brain.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menjelaskan mekanisme failover bawaan Redis Cluster (tanpa Sentinel) serta dampak parameter `cluster-require-full-coverage`.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Deteksi kegagalan Master oleh mayoritas Master lain lewat gossip (`PFAIL` -&gt; `FAIL`)</li>
<li>Promosi otomatis oleh Replica milik Master yang gagal melalui pemungutan suara antar-Master</li>
<li>Perbedaan `cluster-require-full-coverage yes` (default: seluruh klaster berhenti jika ada 1 slot tak terlayani) vs `no`</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Failover klaster membutuhkan mayoritas node Master yang masih hidup (`&gt;= floor(M/2) + 1`) untuk memilih dan mengesahkan promosi replika.</p>
<h4>Rumus &amp; prosedur</h4><p>Jika 1 Master mati dan replikanya belum sempat promosi (atau tidak punya replika), dengan `cluster-require-full-coverage yes` seluruh 16.384 slot menolak permintaan; dengan `no`, 2/3 slot lain tetap melayani.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Klaster cache murni beranggotakan 6 Master menyetel `cluster-require-full-coverage no` agar apabila 1 shard mengalami kegagalan ganda (Master + Replika mati serentak), 5/6 bagian cache lainnya tetap melayani trafik ke aplikasi. Latihan: Mengapa Redis Cluster tidak menggunakan Redis Sentinel terpisah? (Jawab: fungsi pemantauan, konsensus kuorum, dan promosi replika sudah tertanam langsung di antara node-node Master Cluster melalui gossip).</p>
<h4>Batas Cakupan</h4><p>Membahas keandalan internal klaster; membedakannya secara tegas dari arsitektur Sentinel di Bab 16.</p>
<h4>Keterkaitan</h4><p>Membandingkan failover klaster terhadap failover Sentinel (Bab 16).</p>
<h4>Kesalahan umum</h4><p>Membiarkan `cluster-require-full-coverage yes` pada klaster cache besar yang bertoleransi terhadap sebagian cache miss, sehingga 1 kerusakan kecil melumpuhkan seluruh situs.</p>
  <p><strong>Sumber:</strong> Redis Inc. (2024). Redis Cluster Fault Tolerance. redis.io/docs.</p>
</details>
<details>
<summary><h3>F. Memilih Topologi: Single Instance vs Sentinel vs Redis Cluster</h3></summary>
<p><strong>Catatan:</strong> Fokus: Memilih Topologi: Single Instance vs Sentinel vs Redis Cluster.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu memilih arsitektur penyebaran Redis yang paling sederhana namun mencukupi kebutuhan kapasitas, latensi, dan anggaran.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Single Instance: untuk dev/staging atau cache non-kritis yang mudah dibangun ulang</li>
<li>Master-Replica + Sentinel: untuk dataset muat di 1 mesin (&lt; 64-128 GB), butuh HA otomatis dan operasi multi-kunci bebas</li>
<li>Redis Cluster: wajib saat RAM melampaui 1 mesin atau throughput tulis menembus batas 1 core (~100k-200k ops/detik)</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Aturan praktis: jangan pindah ke Redis Cluster sebelum ukuran data &gt; 50-60 GB atau beban tulis mendekati saturasi 1 core CPU Master.</p>
<h4>Rumus &amp; prosedur</h4><p>Sentinel memberi kebebasan transaksi MULTI/Lua lintas semua kunci tanpa Hash Tag, sedangkan Cluster memaksa batasan single-slot untuk operasi multi-kunci.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Aplikasi ERP menengah berdataset Redis 8 GB dengan 15.000 QPS memilih 1 Master + 2 Replica + 3 Sentinel karena lebih sederhana dioperasikan dan bebas error `CROSSSLOT`. Latihan: Apa dua pemicu utama yang memaksa tim bermigrasi dari Sentinel ke Redis Cluster? (Jawab: kebutuhan kapasitas RAM melebihi skala vertikal 1 node yang ekonomis, atau throughput tulis melampaui batas 1 thread utama).</p>
<h4>Batas Cakupan</h4><p>Menutup blok arsitektur terdistribusi (Bab 15-17) dan mengantar ke Bab 18 (Keamanan &amp; ACL).</p>
<h4>Keterkaitan</h4><p>Sintesis strategis atas Bab 15, 16, dan 17.</p>
<h4>Kesalahan umum</h4><p>Mengadopsi Redis Cluster sejak hari pertama untuk dataset 500 MB hanya karena mengira klaster selalu lebih baik, yang justru menambah kerumitan Hash Tag dan biaya 6 node.</p>
  <p><strong>Sumber:</strong> Redis Inc. (2024). Scaling with Redis: Sentinel vs Cluster. redis.io/docs.</p>
</details>
</details>

<details>
<summary><h2>Bab 18: Keamanan, ACL, Enkripsi TLS, dan Isolasi Jaringan</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan lapisan pertahanan keamanan Redis di produksi, mencakup Access Control Lists (ACL) granular sejak Redis 6+, enkripsi lalu lintas TLS, penonaktifan perintah berbahaya, serta isolasi jaringan privat.</p>
<details>
<summary><h3>A. Access Control Lists (ACL) di Redis 6+: Prinsip Hak Minimum</h3></summary>
<p><strong>Catatan:</strong> Fokus: Access Control Lists (ACL) di Redis 6+: Prinsip Hak Minimum.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu membuat akun pengguna terpisah dengan hak akses perintah dan pola kunci terbatas menggunakan ACL Redis.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Kelemahan `requirepass` tunggal pra-Redis 6 (semua klien punya hak penuh setara root)</li>
<li>Sintaks `ACL SETUSER &lt;nama&gt; on &gt;password ~keypattern +@category -@dangerous`</li>
<li>Pembagian akun per peran: akun aplikasi (hanya baca/tulis prefiks layanan), akun pemantau (`+@read -@all`), dan akun admin</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Kategori ACL kunci: `+@read`, `+@write`, `-@dangerous`, `-@admin`; pola kunci `~sess:*`; aturan `%R~` (baca saja) / `%W~` (tulis saja) di Redis 7.0+.</p>
<h4>Rumus &amp; prosedur</h4><p>Memisahkan akun layanan checkout (`~checkout:* +@read +@write -FLUSHALL -KEYS`) membatasi dampak kebocoran kredensial hanya pada prefiks `checkout:*` saja.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Operator membuat akun metrik `ACL SETUSER exporter on &gt;Rahasia99 +INFO +PING +CLIENT|LIST` sehingga agen Prometheus hanya bisa membaca statistik tanpa dapat menyentuh satu pun kunci data pengguna. Latihan: Apa fungsi tanda `~*` vs `~cache:*` pada definisi ACL pengguna? (Jawab: `~*` memberi akses ke seluruh kunci di database, sedangkan `~cache:*` membatasi akses hanya pada kunci berawalan `cache:`).</p>
<h4>Batas Cakupan</h4><p>Berlaku untuk Redis &gt;= 6.0 (dan fitur selektor/izin baca-tulis terpisah di &gt;= 7.0).</p>
<h4>Keterkaitan</h4><p>Menggantikan pendekatan `requirepass` tunggal dari konfigurasi awal Bab 1 Subbab E.</p>
<h4>Kesalahan umum</h4><p>Menyimpan kata sandi ACL polos di dalam `redis.conf` yang dapat dibaca publik alih-alih memakai berkas `aclfile` terpisah dengan izin berkas `0600` atau hash SHA-256.</p>
  <p><strong>Sumber:</strong> Redis Inc. (2024). Redis Access Control Lists (ACL). redis.io/docs.</p>
</details>
<details>
<summary><h3>B. Enkripsi Lalu Lintas In-Transit dengan TLS</h3></summary>
<p><strong>Catatan:</strong> Fokus: Enkripsi Lalu Lintas In-Transit dengan TLS.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu mengaktifkan enkripsi TLS pada komunikasi klien-server maupun antar-node replikasi/klaster serta memperhitungkan dampak CPU-nya.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Konfigurasi `tls-port 6379`, `port 0` (mematikan port polos), `tls-cert-file`, `tls-key-file`, dan `tls-ca-cert-file`</li>
<li>Otentikasi dua arah (mTLS) dengan `tls-auth-clients yes` serta enkripsi jalur replikasi (`tls-replication yes`) dan klaster (`tls-cluster yes`)</li>
<li>Dampak kinerja TLS terhadap CPU dan latensi handshake, serta mitigasi via I/O threads dan connection pooling</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>tls-port 6379; port 0; tls-replication yes; tls-cluster yes; tls-protocols 'TLSv1.2 TLSv1.3'.</p>
<h4>Rumus &amp; prosedur</h4><p>Aktivasi TLS menambah ~0,1-0,3 ms pada tiap RTT baru dan memakan ~15-30% CPU tambahan; pengaktifan `io-threads` membantu mendistribusikan beban enkripsi/dekripsi TLS ke beberapa core.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Lembaga keuangan yang tunduk pada standar PCI-DSS mewajibkan `tls-replication yes` dan `tls-auth-clients yes` (mTLS) agar data sesi dan token antar-zona ketersediaan di cloud terenkripsi penuh. Latihan: Mengapa connection pooling sangat penting ketika TLS diaktifkan di Redis? (Jawab: menghindari pengulangan TLS handshake yang mahal di setiap permintaan aplikasi).</p>
<h4>Batas Cakupan</h4><p>Fokus pada TLS transport Redis; untuk enkripsi data sensitif di sisi nilai (payload), aplikasi mengenkripsi payload sebelum dikirim ke Redis.</p>
<h4>Keterkaitan</h4><p>Menghubungkan pengelolaan koneksi (Bab 9 Subbab D) dan I/O threads (Bab 1) dengan kebutuhan keamanan jaringan.</p>
<h4>Kesalahan umum</h4><p>Mengaktifkan TLS hanya untuk koneksi klien tetapi lupa menyetel `tls-replication yes` dan `tls-cluster yes`, sehingga lalu lintas replikasi antar-node masih polos.</p>
  <p><strong>Sumber:</strong> Redis Inc. (2024). Redis TLS Support. redis.io/docs.</p>
</details>
<details>
<summary><h3>C. Pengamanan Perintah Berbahaya dan Perlindungan terhadap Serangan SSRF</h3></summary>
<p><strong>Catatan:</strong> Fokus: Pengamanan Perintah Berbahaya dan Perlindungan terhadap Serangan SSRF.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menonaktifkan atau membatasi perintah berisiko tinggi (`FLUSHALL`, `FLUSHDB`, `CONFIG`, `EVAL`, `MODULE`, `DEBUG`) serta memahami risiko SSRF.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Penggantian nama atau penonaktifan perintah di `redis.conf` (`rename-command FLUSHALL ""`) vs pembatasan via ACL (`-@dangerous`)</li>
<li>Mengapa `CONFIG SET` dan `SLAVEOF/REPLICAOF` menjadi sasaran utama serangan jika Redis terekspos</li>
<li>Mitigasi SSRF (Server-Side Request Forgery) lintas protokol dan dampak perintah `QUIT`</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Daftar perintah kritis untuk dibatasi bagi klien aplikasi: `FLUSHALL`, `FLUSHDB`, `KEYS`, `CONFIG`, `SHUTDOWN`, `DEBUG`, `BGSAVE`, `REPLICAOF`, `SAVE`.</p>
<h4>Rumus &amp; prosedur</h4><p>Di Redis 6+, menggunakan ACL (`-@dangerous -@admin`) jauh lebih bersih dan fleksibel per akun dibanding `rename-command` global yang memecah alat administrasi.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Setelah memblokir `FLUSHALL`, `KEYS`, dan `CONFIG` pada akun aplikasi melalui ACL, insiden terhapusnya seluruh cache akibat kesalahan skrip developer atau injeksi perintah dapat dicegah 100%. Latihan: Mengapa `CONFIG SET dir /root/.ssh` pada Redis yang terbuka tanpa autentikasi menjadi celah eksekusi kode jarak jauh (RCE) klasik? (Jawab: penyerang dapat menulis kunci publik SSH ke berkas authorized_keys dengan memicu BGSAVE ke direktori tersebut).</p>
<h4>Batas Cakupan</h4><p>Fokus pada pengamanan permukaan perintah Redis. Keamanan sistem operasi di luar proses Redis mengikuti standar hardening Linux umum.</p>
<h4>Keterkaitan</h4><p>Melengkapi Subbab A dalam mengunci permukaan serangan internal.</p>
<h4>Kesalahan umum</h4><p>Mengira menonaktifkan perintah lewat `rename-command` cukup tanpa mengaktifkan autentikasi ACL atau pengikatan jaringan privat.</p>
  <p><strong>Sumber:</strong> Redis Inc. (2024). Redis Security Guidelines. redis.io/docs.</p>
</details>
<details>
<summary><h3>D. Isolasi Jaringan, Protected Mode, dan Pengikatan Antarmuka Privat</h3></summary>
<p><strong>Catatan:</strong> Fokus: Isolasi Jaringan, Protected Mode, dan Pengikatan Antarmuka Privat.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menerapkan pertahanan berlapis pada lapisan jaringan untuk memastikan port Redis tidak pernah dapat dijangkau dari internet publik.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Perilaku `protected-mode yes`: menolak koneksi eksternal jika `bind` tidak disetel dan tidak ada kata sandi</li>
<li>Pengikatan ketat `bind 127.0.0.1 &lt;IP_privat_VPC&gt;` bukan `bind 0.0.0.0`</li>
<li>Aturan Security Group / Firewall VPC: hanya izinkan port 6379 dari subnet grup aplikasi dan port 16379 hanya antar-node klaster</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>bind 127.0.0.1 10.10.2.15; protected-mode yes; blokir port 6379 &amp; 16379 dari CIDR `0.0.0.0/0` di firewall.</p>
<h4>Rumus &amp; prosedur</h4><p>Pertahanan berlapis (Defense in Depth): Lapis 1 VPC/Firewall privat -&gt; Lapis 2 `bind` IP privat -&gt; Lapis 3 mTLS -&gt; Lapis 4 ACL per layanan.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Klaster Redis ditempatkan di private subnet tanpa IP publik sama sekali, dengan aturan firewall hanya menerima trafik TCP 6379 dari Security Group milik server API. Latihan: Apa yang terjadi jika operator menulis `bind 0.0.0.0` dan `protected-mode no` tanpa kata sandi ACL? (Jawab: siapa pun yang bisa menjangkau IP server langsung memperoleh akses penuh baca-tulis-admin ke Redis).</p>
<h4>Batas Cakupan</h4><p>Berfokus pada isolasi jaringan di sekitar node Redis.</p>
<h4>Keterkaitan</h4><p>Memperdalam keamanan dasar dari Bab 1 Subbab E ke standar produksi perusahaan.</p>
<h4>Kesalahan umum</h4><p>Membuka port 6379 sementara ke publik untuk debugging dari laptop lalu lupa menutupnya kembali.</p>
  <p><strong>Sumber:</strong> Redis Inc. (2024). Redis Security &amp; Network Isolation. redis.io/docs.</p>
</details>
<details>
<summary><h3>E. Kepatuhan Data Pribadi (UU PDP) dan Penyamaran Payload di Redis</h3></summary>
<p><strong>Catatan:</strong> Fokus: Kepatuhan Data Pribadi (UU PDP) dan Penyamaran Payload di Redis.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menerapkan prinsip minimasi data dan enkripsi payload sisi klien pada Redis agar selaras dengan regulasi privasi seperti UU No. 27 Tahun 2022 (UU PDP).</p>
<h4>Poin bahasan</h4>
<ul>
<li>Larangan menyimpan data sensitif (NIK, nomor kartu, kata sandi polos) tanpa enkripsi atau tokenisasi di cache</li>
<li>Enkripsi payload sisi aplikasi (AES-256-GCM) sebelum disimpan sebagai nilai String/Hash di Redis</li>
<li>Penetapan TTL wajib pada seluruh data sesi/PII di Redis agar data tidak tertinggal permanen di RDB/AOF</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Untuk data PII di cache: wajib enkripsi aplikasi + TTL eksplisit + `UNLINK` saat pengguna meminta penghapusan akun.</p>
<h4>Rumus &amp; prosedur</h4><p>Jika payload 500 byte dienkripsi AES-256-GCM (overhead tag + nonce = 28 byte), ukuran nilai hanya naik 5,6% namun berkas RDB/AOF di disk aman dari kebocoran plaintext.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Layanan fintech di Indonesia hanya menyimpan token acak (opaque session ID) dan atribut terenkripsi ber-TTL 15 menit di Redis, bukan NIK atau saldo mentah dalam teks polos. Latihan: Mengapa menempatkan TTL pada data PII di Redis belum otomatis menjamin data hilang dari disk seketika saat TTL berakhir? (Jawab: salinan data sebelum kedaluwarsa masih bisa tersimpan di berkas RDB/AOF lama hingga snapshot/rewrite berikutnya menimpanya).</p>
<h4>Batas Cakupan</h4><p>Membahas aspek teknis minimasi dan enkripsi data di Redis sesuai UU PDP tanpa memberikan nasihat hukum formal.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 18 dan menghubungkan keamanan operasional ke studi kasus Indonesia di Bab 19.</p>
<h4>Kesalahan umum</h4><p>Menjadikan kunci Redis mengandung PII langsung seperti `user:3201019001010001:otp` (memakai NIK di nama kunci) yang kemudian tercatat polos di `SLOWLOG`, `MONITOR`, dan berkas AOF.</p>
  <p><strong>Sumber:</strong> Republik Indonesia. (2022). Undang-Undang Nomor 27 Tahun 2022 tentang Pelindungan Data Pribadi; Redis Inc. (2024). Security Best Practices.</p>
</details>
</details>

<details>
<summary><h2>Bab 19: Observabilitas, Manajemen Hot-Key, dan Studi Kasus Ekosistem Digital Indonesia</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyatukan seluruh materi ke dalam praktik observabilitas produksi (INFO, SLOWLOG, Latency Monitor), teknik diagnosis serta mitigasi Hot-Key dan Big-Key, dan dua studi kasus lengkap berskala besar pada ekosistem digital Indonesia.</p>
<details>
<summary><h3>A. Metrik Inti Observabilitas melalui INFO dan Latency Monitoring</h3></summary>
<p><strong>Catatan:</strong> Fokus: Metrik Inti Observabilitas melalui INFO dan Latency Monitoring.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu membaca bagian krusial keluaran `INFO` (memory, stats, replication, persistence, clients) untuk mendeteksi anomali sebelum insiden terjadi.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Menghitung Cache Hit Rate dari `keyspace_hits / (keyspace_hits + keyspace_misses)`</li>
<li>Memantau `evicted_keys`, `expired_keys`, `instantaneous_ops_per_sec`, `connected_clients`, dan `rejected_connections`</li>
<li>Mengaktifkan `latency-monitor-threshold` (misal 10 ms) dan membaca `LATENCY LATEST` / `LATENCY DOCTOR`</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Hit Ratio H = keyspace_hits / (keyspace_hits + keyspace_misses); alert kritis jika `evicted_keys` melonjak pada klaster non-eviksi atau `mem_fragmentation_ratio &gt; 1,5`.</p>
<h4>Rumus &amp; prosedur</h4><p>Jika `keyspace_hits = 9.200.000` dan `keyspace_misses = 800.000`, maka H = 92%. Penurunan mendadak ke 60% menandakan badai cache miss atau eviksi prematur.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Dasbor Grafana memantau 5 metrik emas Redis: latensi P99, pemakaian RAM terhadap `maxmemory`, `evicted_keys/s`, `connected_clients`, dan `master_link_status` replika. Latihan: Mengapa menjalankan perintah `MONITOR` secara terus-menerus di server produksi sangat berbahaya? (Jawab: `MONITOR` menyalin setiap perintah ke soket pemantau dan memangkas throughput Redis hingga &gt; 50%).</p>
<h4>Batas Cakupan</h4><p>Fokus pada metrik bawaan Redis tanpa mengikatkan diri pada satu vendor APM tertentu.</p>
<h4>Keterkaitan</h4><p>Membuka bab penutup dengan alat diagnosis yang memantau seluruh subsistem Bab 1-18.</p>
<h4>Kesalahan umum</h4><p>Menjalankan `redis-cli MONITOR` di server produksi bertrafik 80.000 QPS selama jam sibuk hingga server mengalami lonjakan latensi parah.</p>
  <p><strong>Sumber:</strong> Redis Inc. (2024). INFO Command &amp; Redis Latency Monitoring Framework. redis.io/docs.</p>
</details>
<details>
<summary><h3>B. Diagnosis Perintah Lambat dengan SLOWLOG</h3></summary>
<p><strong>Catatan:</strong> Fokus: Diagnosis Perintah Lambat dengan SLOWLOG.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu mengonfigurasi `SLOWLOG` dan mengidentifikasi perintah O(N) atau Big-Key yang menyumbat thread utama Redis.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Parameter `slowlog-log-slower-than` (dalam mikrodetik, default 10000 us = 10 ms; produksi disarankan 1000-5000 us) dan `slowlog-max-len`</li>
<li>Catatan penting: `SLOWLOG` hanya mengukur waktu eksekusi murni di thread utama, TIDAK termasuk waktu I/O jaringan</li>
<li>Identifikasi penyebab klasik: `KEYS *`, `HGETALL`/`SMEMBERS` koleksi raksasa, `ZRANGE 0 -1`, dan `DEL` Big-Key</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>slowlog-log-slower-than 2000 (2 ms); slowlog-max-len 256; baca dengan `SLOWLOG GET 20`.</p>
<h4>Rumus &amp; prosedur</h4><p>Jika sebuah perintah `SMEMBERS` muncul di SLOWLOG dengan durasi 18.000 us (18 ms), artinya seluruh klien lain di shard tersebut tertahan minimal 18 ms.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Latensi P99 aplikasi melonjak ke 40 ms setiap 5 menit. `SLOWLOG GET 10` mengungkap sebuah skrip cron memanggil `HGETALL notif:queue` berisi 150.000 field (~22 ms). Menggantinya dengan `HSCAN` langsung menurunkan P99 ke 1,2 ms. Latihan: Jika jaringan klien lambat selama 200 ms saat mengirim `GET k`, apakah perintah itu masuk ke `SLOWLOG`? (Jawab: tidak, karena `SLOWLOG` hanya mencatat durasi eksekusi CPU di dalam event loop Redis).</p>
<h4>Batas Cakupan</h4><p>Fokus pada `SLOWLOG` sisi server; pelacakan latensi sisi jaringan klien menjadi domain APM/OpenTelemetry aplikasi.</p>
<h4>Keterkaitan</h4><p>Melengkapi pemantauan Subbab A untuk menemukan akar masalah latensi.</p>
<h4>Kesalahan umum</h4><p>Membiarkan `slowlog-log-slower-than` pada nilai default 10 ms untuk klaster ber-SLA 2 ms, sehingga perintah 6 ms yang sudah merusak P99 tidak pernah tercatat.</p>
  <p><strong>Sumber:</strong> Redis Inc. (2024). SLOWLOG Command Reference. redis.io/docs.</p>
</details>
<details>
<summary><h3>C. Mitigasi Big-Key dan Hot-Key (UNLINK vs DEL, Replikasi Kunci)</h3></summary>
<p><strong>Catatan:</strong> Fokus: Mitigasi Big-Key dan Hot-Key (UNLINK vs DEL, Replikasi Kunci).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu mendeteksi serta menanggulangi Big-Key (kunci berukuran sangat besar) dan Hot-Key (kunci berfrekuensi akses sangat tinggi) pada klaster produksi.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Deteksi Big-Key memakai `redis-cli --bigkeys` atau `MEMORY USAGE &lt;key&gt;` (aman karena memakai SCAN internal)</li>
<li>Penghapusan non-blokir dengan `UNLINK` (melepas memori secara asinkron di thread latar `lazyfree`) alih-alih `DEL` yang memblokir thread utama</li>
<li>Mitigasi Hot-Key: duplikasi kunci dengan sufiks acak (`hotkey:1..K`), client-side caching RESP3, atau baca ke Read Replica</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Ambang umum Big-Key: String &gt; 1 MB atau Koleksi &gt; 10.000 elemen; `lazyfree-lazy-eviction yes`, `lazyfree-lazy-expire yes`, `lazyfree-lazy-server-del yes`.</p>
<h4>Rumus &amp; prosedur</h4><p>Menghapus 1 Hash berisi 2 juta field memakai `DEL` dapat memblokir Redis selama 800 ms, sedangkan `UNLINK` memutus referensi kunci dalam &lt; 0,1 ms dan membebaskan memorinya di background thread.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Kunci jadwal pertandingan piala dunia menerima 120.000 baca/detik sehingga 1 shard Redis Cluster kewalahan. Tim menyebarnya menjadi 10 salinan (`jadwal:wc:0`..`9`) yang tersebar di seluruh shard dan klien memilih sufiks acak 0-9, menurunkan beban per shard 10x menjadi 12.000 QPS. Latihan: Apa syarat mutlak agar klien boleh mengarahkan pembacaan Hot-Key ke Read Replica atau salinan terpartisi? (Jawab: data tersebut bersifat baca-saja/toleran konsistensi eventual dalam hitungan milidetik hingga detik).</p>
<h4>Batas Cakupan</h4><p>Fokus pada mitigasi Big-Key/Hot-Key di level aplikasi dan konfigurasi lazyfree Redis.</p>
<h4>Keterkaitan</h4><p>Menggabungkan pemantauan (Subbab A-B) dengan optimasi Client-Side Caching (Bab 7) dan Cluster (Bab 17).</p>
<h4>Kesalahan umum</h4><p>Menghapus Big-Key jutaan elemen memakai `DEL` di jam sibuk atau menjalankan `redis-cli --bigkeys` tanpa opsi `-i 0.1` (jeda antar batch) di server yang sudah jenuh CPU.</p>
  <p><strong>Sumber:</strong> Redis Inc. (2024). Lazy Freeing (UNLINK) &amp; Big Keys Analysis. redis.io/docs.</p>
</details>
<details>
<summary><h3>D. Studi Kasus 1: Arsitektur Flash Sale E-Commerce Indonesia (Harbolnas 12.12)</h3></summary>
<p><strong>Catatan:</strong> Fokus: Studi Kasus 1: Arsitektur Flash Sale E-Commerce Indonesia (Harbolnas 12.12).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu merancang arsitektur penuh Redis untuk menangani lonjakan trafik flash sale 100x lipat (seperti Harbolnas 12.12 di Indonesia) tanpa overselling dan tanpa melumpuhkan RDBMS.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Pola Multi-Layer: halaman katalog memakai Client-Side Caching + Cache-Aside ber-jitter TTL; stok promo dipegang oleh Redis Cluster dengan Hash Tag per SKU</li>
<li>Pemotongan kuota stok atomik via Redis Function (`FCALL reserve_stock`) yang juga mencatat idempotensi pengguna via Set/Hash agar 1 akun maksimal membeli 1 unit</li>
<li>Penulisan order terkonfirmasi ke Redis Streams (`XADD orders:flashsale MAXLEN ~ 500000`) untuk diserap bertahap oleh worker ke PostgreSQL</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Target SLA checkout flash sale: 100.000 permintaan/detik, 0% oversell, waktu respons API &lt; 20 ms.</p>
<h4>Rumus &amp; prosedur</h4><p>Jika promo menyediakan 5.000 unit ponsel, skrip `FCALL` di Redis menolak 95.000 permintaan berlebih dalam &lt; 1 ms di RAM tanpa satu pun kueri pengunci (`SELECT FOR UPDATE`) menyentuh PostgreSQL.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Pada pukul 00:00 WIB Harbolnas, 5.000 stok berhasil dikunci dalam 1,8 detik di Redis Cluster (dengan `appendfsync everysec` + `min-replicas-to-write 1`), lalu worker menguras Stream `orders:flashsale` ke RDBMS selama 15 detik berikutnya secara mulus. Latihan: Bagaimana mekanisme mengembalikan stok di Redis apabila pembeli yang mendapat kuota tidak membayar dalam 10 menit? (Jawab: jadwalkan pengecekan status bayar di ZSET berdasar timestamp kedaluwarsa; jika belum lunas, panggil FCALL pengembalian kuota + hapus idempotensi).</p>
<h4>Batas Cakupan</h4><p>Menjaga batas: penyelesaian pembayaran final, faktur pajak, dan buku besar akuntansi tetap diproses oleh RDBMS (Buku 01-06).</p>
<h4>Keterkaitan</h4><p>Mengintegrasikan Bab 2, 5, 7, 10, 12, 14, 15, dan 17 ke dalam satu skenario nyata e-commerce nasional.</p>
<h4>Kesalahan umum</h4><p>Mengandalkan `SELECT FOR UPDATE` di PostgreSQL langsung untuk 100.000 permintaan flash sale/detik tanpa lapisan penyaring kuota di Redis.</p>
  <p><strong>Sumber:</strong> Carlson, J. L. (2013). Redis in Action (Bab 6 &amp; 11); Redis Inc. (2024). E-Commerce Inventory &amp; Flash Sale Patterns.</p>
</details>
<details>
<summary><h3>E. Studi Kasus 2: Rate Limiter, Idempotensi, dan Deteksi Anomali API Pembayaran QRIS Fintech</h3></summary>
<p><strong>Catatan:</strong> Fokus: Studi Kasus 2: Rate Limiter, Idempotensi, dan Deteksi Anomali API Pembayaran QRIS Fintech.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu merancang subsistem Redis berkeamanan tinggi untuk gateway pembayaran digital (seperti QRIS/e-wallet) di Indonesia.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Pembatasan laju berlapis (Sliding Window ZSET / Token Bucket Lua) per merchant dan per rekening untuk mencegah brute-force OTP dan penyalahgunaan API</li>
<li>Kunci idempotensi transaksi (`SET idemp:&lt;trx_id&gt; &lt;status_terenkripsi&gt; NX EX 86400`) dengan TTL 24 jam + enkripsi payload patuh UU PDP</li>
<li>Konfigurasi ketahanan dan keamanan ketat: mTLS antar-layanan, ACL terbatas per mikroservis, Multi-Part AOF `everysec`, serta Sentinel di 3 zona ketersediaan</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>RPO &lt;= 1 detik (Multi-Part AOF + Sentinel 3 AZ); keamanan = mTLS + ACL granular + enkripsi payload PII AES-256-GCM.</p>
<h4>Rumus &amp; prosedur</h4><p>Pada gateway 25.000 transaksi/detik, pengecekan rate limit dan idempotensi selesai dalam 1 pipeline/FCALL berdurasi &lt; 0,8 ms sebelum menyentuh sistem inti perbankan.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Saat terjadi gangguan jaringan seluler yang memicu aplikasi kasir mengirim ulang permintaan bayar QRIS 3 kali berturut-turut, kunci idempotensi di Redis memastikan hanya permintaan pertama yang diproses ke core banking, sementara dua permintaan ulang menerima respons status asli yang tersimpan. Latihan: Mengapa pada studi kasus fintech ini digunakan Master-Replica + Sentinel 3 AZ (bukan Cluster tanpa replika) dengan `min-replicas-to-write 1`? (Jawab: mencegah split-brain penulisan ganda dan menjamin RPO minimal lintas zona untuk data kuota serta idempotensi bervolume &lt; 30 GB).</p>
<h4>Batas Cakupan</h4><p>Menutup seluruh rangkaian Blueprint Buku 08 dengan penegasan bahwa Redis berfungsi sebagai lapisan kecepatan, proteksi laju, dan idempotensi, bukan pengganti buku besar perbankan (RDBMS).</p>
<h4>Keterkaitan</h4><p>Sintesis akhir seluruh Bab 1-19.</p>
<h4>Kesalahan umum</h4><p>Menyimpan data saldo utama nasabah hanya di Redis tanpa persistensi disk dan tanpa buku besar transaksional ACID di RDBMS.</p>
  <p><strong>Sumber:</strong> Republik Indonesia. (2022). UU No. 27 Tahun 2022 (UU PDP); Kleppmann, M. (2017). Designing Data-Intensive Applications; Redis Inc. (2024). Financial Services Architecture.</p>
</details>
</details>

<h2>Daftar Pustaka Utama</h2>
<ul>
  <li>Carlson, J. L. (2013). <em>Redis in Action</em>. Manning Publications. ISBN 978-1617290855.</li>
  <li>Kleppmann, M. (2017). <em>Designing Data-Intensive Applications</em>. O'Reilly Media. ISBN 978-1449373320.</li>
  <li>Sadalage, P. J., &amp; Fowler, M. (2012). <em>NoSQL Distilled: A Brief Guide to the Emerging World of Polyglot Persistence</em>. Addison-Wesley.</li>
  <li>Redis Inc. (2024). <em>Redis Documentation (Data Types, Persistence, Sentinel, Cluster, ACL, &amp; Memory Optimization)</em>. https://redis.io/docs</li>
  <li>Vattani, A., Chierichetti, F., &amp; Lowenstein, K. (2015). Optimal Probabilistic Cache Stampede Prevention. <em>Proceedings of the VLDB Endowment</em>, 8(8), 886-897.</li>
  <li>Flajolet, P., Fusy, E., Gandouet, O., &amp; Meunier, F. (2007). HyperLogLog: the analysis of a near-optimal cardinality estimation algorithm. <em>Discrete Mathematics &amp; Theoretical Computer Science</em>.</li>
  <li>Pugh, W. (1990). Skip Lists: A Probabilistic Alternative to Balanced Trees. <em>Communications of the ACM</em>, 33(6), 668-676.</li>
  <li>Republik Indonesia. (2022). <em>Undang-Undang Nomor 27 Tahun 2022 tentang Pelindungan Data Pribadi</em>.</li>
</ul>