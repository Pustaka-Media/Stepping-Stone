<h1>Neo4j: Graph Database dan Cypher</h1>

<p><strong>Identitas Buku:</strong> Bidang 08. ILMU KOMPUTER | Cabang Basis Data dan Sains Data | Rumpun Basis Data NoSQL | Buku 10.</p>
<p><strong>Batas Cakupan:</strong> Neo4j 5.x (model Labeled Property Graph/LPG, Index-Free Adjacency, Native Graph Storage, Page Cache off-heap, transaksi ACID &amp; locking; pemodelan graf Query-Driven, konversi RDBMS ke graf, supernode, Time-Tree, evolusi skema; bahasa Cypher 5 dan standar ISO/IEC 39075 GQL, MATCH/OPTIONAL MATCH/WHERE/WITH, Variable-Length Paths, Quantified Path Patterns, CREATE/MERGE/SET/DETACH DELETE/UNWIND, subkueri CALL{}, APOC Core; traversal BFS/DFS, shortestPath, apoc.path; Range, Text, Point, Full-Text, dan Vector Index serta Constraints; EXPLAIN/PROFILE, Eager operator, Plan Cache, keyset pagination; Driver Bolt 5.x &amp; execute_write; Neo4j Graph Data Science (GDS) PageRank, Louvain/Leiden, Dijkstra/Yen, Node Similarity, FastRP; bulk import neo4j-admin, LOAD CSV, Debezium/Kafka CDC; Autonomous Clustering Raft, Bookmark Causal Consistency, Multi-Database &amp; Composite Databases, backup online; monitoring Prometheus, keamanan TLS/RBAC/FGAC/UU PDP; Knowledge Graph &amp; GraphRAG, serta studi kasus fraud detection, IAM, Customer 360, supply chain BOM, dan rekomendasi). TIDAK membahas basis data relasional dan SQL (Buku 01-06), MongoDB (Buku 07), Redis (Buku 08), Cassandra (Buku 09), Elasticsearch (Buku 11), maupun Vector Database khusus dan pipeline RAG murni (Buku 12).</p>

<h2>Daftar Bab Buku 10</h2>
<ul>
  <li>Bab 1: Peta Basis Data Graf dan Ekosistem Neo4j</li>
  <li>Bab 2: Arsitektur Internal Neo4j: Storage Engine dan Transaksi ACID</li>
  <li>Bab 3: Pemodelan Data Graf: Dari Domain Relasional ke Labeled Property Graph</li>
  <li>Bab 4: Bahasa Kueri Cypher: Fondasi Pola dan Pembacaan Graf</li>
  <li>Bab 5: Manipulasi Data Graf (CRUD) dan Pola Idempotensi Cypher</li>
  <li>Bab 6: Cypher Lanjutan: Subkueri, Kondisi, dan Prosedur Dinamis</li>
  <li>Bab 7: Traversal Graf, Path Finding, dan Ekspansi Jalur</li>
  <li>Bab 8: Indeks, Constraints, dan Integritas Skema di Neo4j 5.x</li>
  <li>Bab 9: Optimasi Kueri, EXPLAIN/PROFILE, dan Performa Cypher</li>
  <li>Bab 10: Standar Bahasa Graf ISO GQL dan Interoperabilitas</li>
  <li>Bab 11: Driver Resmi Neo4j, Protokol Bolt, dan Integrasi Aplikasi</li>
  <li>Bab 12: Neo4j Graph Data Science (GDS): Proyeksi dan Algoritma Graf</li>
  <li>Bab 13: Ingest Data, ETL, dan Sinkronisasi Ekosistem Streaming</li>
  <li>Bab 14: High Availability, Autonomous Clustering, dan Multi-Database</li>
  <li>Bab 15: Operasional Produksi, Monitoring Metrik, dan Penyetelan Performa</li>
  <li>Bab 16: Knowledge Graph, Ontologi Ringan, dan Integrasi GraphRAG</li>
  <li>Bab 17: Keamanan Graf, Kontrol Akses (RBAC), dan Kepatuhan Regulasi</li>
  <li>Bab 18: Studi Kasus Industri I: Deteksi Fraud dan Manajemen Identitas</li>
  <li>Bab 19: Studi Kasus Industri II: Rantai Pasok, Rekomendasi, dan Sintesis</li>
</ul>

<details>
<summary><h2>Bab 1: Peta Basis Data Graf dan Ekosistem Neo4j</h2></summary>
<p><strong>Catatan:</strong> Bab ini memosisikan Neo4j sebagai basis data graf native di dalam rumpun Basis Data NoSQL, menjelaskan keunggulan traversal keterhubungan dibanding JOIN relasional, serta memetakan arsitektur Neo4j 5.x.</p>
<details>
<summary><h3>A. Kedudukan Basis Data Graf dalam Rumpun NoSQL</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu membedakan basis data graf native dari model relasional, dokumen, key-value, dan wide-column pada beban kerja data saling terhubung.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Mengapa data terhubung (connected data) menjadi beban berat bagi JOIN relasional</li>
<li>Perbedaan native graph database vs lapisan graf di atas RDBMS/NoSQL</li>
<li>Batas peran terhadap MongoDB, Redis, Cassandra, Elasticsearch, dan Vector DB</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Graph Database = sistem manajemen basis data yang memperlakukan relasi sebagai entitas kelas satu (first-class citizen); Connected Data = data yang nilainya ditentukan oleh pola keterhubungan antar-entitas.</p>
<h4>Rumus &amp; prosedur</h4><p>Kompleksitas traversal k-hop pada index-free adjacency adalah O(d^k) dengan d derajat rata-rata lokal node, tidak bergantung pada total jumlah node N di seluruh basis data.</p>
<h4>Contoh &amp; latihan</h4><p>Kasus: Jejaring sosial dengan 100 juta pengguna (rata-rata 50 teman) mencari teman dari teman (2-hop). RDBMS melakukan self-JOIN indeks O(log N) berulang, sedangkan Neo4j hanya mengikuti 50 * 50 = 2.500 pointer langsung di memori (~2 ms). Uji pemahaman: Jika rata-rata derajat node d = 10 dan kedalaman traversal k = 3, berapa maksimal simpul yang dikunjungi pada ekspansi penuh? -&gt; 10 + 100 + 1.000 = 1.110 simpul.</p>
<h4>Batas Cakupan</h4><p>Cakupan: Posisi arsitektural Neo4j. Basis data relasional dibahas di Buku 01-06; MongoDB, Redis, Cassandra di Buku 07-09; Elasticsearch dan Vector DB di Buku 11-12.</p>
<h4>Keterkaitan</h4><p>Prasyarat pengantar seluruh buku dan landasan pemodelan graf di Bab 3.</p>
<h4>Kesalahan umum</h4><p>Memakai Neo4j untuk menyimpan log peristiwa tabular tanpa relasi antar-baris padahal Cassandra atau RDBMS jauh lebih efisien.</p>
  <p><strong>Sumber:</strong> Robinson, I., Webber, J., &amp; Eifrem, E. (2015). Graph Databases (2nd ed., Bab 1). O'Reilly Media.</p>
</details>
<details>
<summary><h3>B. Model Labeled Property Graph (LPG) vs RDF Triple Store</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu membandingkan model Labeled Property Graph pada Neo4j dengan model RDF/SPARQL dari W3C dalam hal ekspresivitas properti relasi dan performa.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Empat komponen LPG: Node, Label, Relationship (berarah &amp; bertipe), dan Property</li>
<li>Perbedaan RDF (Subject-Predicate-Object) tanpa properti intrinsik pada edge vs LPG</li>
<li>Kapan memilih LPG (aplikasi transaksional &amp; analitik graf) vs RDF (ontologi web semantik)</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>LPG = Labeled Property Graph; Node = simpul entitas ber-0 atau lebih label; Relationship = sisi berarah wajib punya tepat 1 tipe; Property = pasangan kunci-nilai pada node maupun relationship.</p>
<h4>Rumus &amp; prosedur</h4><p>Pada LPG, bobot atau stempel waktu transaksi disimpan langsung pada sisi `(a)-[:TRANSFER {jumlah: 500000, waktu: ...}]-&gt;(b)` (1 sisi), sedangkan RDF tanpa RDF-star memerlukan reifikasi (minimal 4 triple terpisah).</p>
<h4>Contoh &amp; latihan</h4><p>Kasus: Sistem logistik mencatat rute pengiriman dengan atribut `jarak_km`, `biaya`, dan `waktu_tempuh` langsung di relasi `:RUTE_KE` agar algoritma Dijkstra langsung membaca bobot tanpa node perantara. Uji pemahaman: Bolehkah satu node di Neo4j memiliki dua label sekaligus, misalnya `:Pengguna:Admin`? -&gt; Ya, node mendukung multi-label, sedangkan relasi wajib memiliki tepat satu tipe.</p>
<h4>Batas Cakupan</h4><p>Cakupan: Model LPG di Neo4j; bahasa SPARQL dan ontologi OWL berada di luar buku ini.</p>
<h4>Keterkaitan</h4><p>Menjadi fondasi sintaks pola Cypher di Bab 4.</p>
<h4>Kesalahan umum</h4><p>Memaksa pola skema RDF triple ke dalam Neo4j dengan membuat node perantara untuk setiap atribut relasi sederhana.</p>
  <p><strong>Sumber:</strong> Neo4j Documentation (2024): Graph Database Concepts - Property Graph Model; Angles, R., et al. (2017). Foundations of Modern Query Languages for Graph Databases. ACM Computing Surveys.</p>
</details>
<details>
<summary><h3>C. Index-Free Adjacency dan Native Graph Storage</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu menjelaskan bagaimana Neo4j menyimpan pointer fisik langsung antar-node di disk/page cache sehingga kecepatan traversal konstan terhadap pertumbuhan total data.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Mekanisme pointer fisik pada `neostore.nodestore.db` dan `neostore.relationshipstore.db`</li>
<li>Perbandingan biaya traversal: pointer hopping O(1) per langkah vs index lookup O(log N)</li>
<li>Perbedaan format penyimpanan `aligned`, `standard`, dan `block` di Neo4j 5.x</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Index-Free Adjacency = sifat penyimpanan di mana setiap node menyimpan referensi fisik langsung ke daftar relasi masuk dan keluarnya tanpa mencari indeks global; Record Store = berkas berukuran record tetap.</p>
<h4>Rumus &amp; prosedur</h4><p>Waktu traversal L langkah pada 1 path: T_native = L * t_pointer (~nanodetik di Page Cache), sedangkan JOIN indeks global memakan L * c * log2(N) perbandingan.</p>
<h4>Contoh &amp; latihan</h4><p>Kasus: Basis data tumbuh dari 1 juta menjadi 1 miliar node, namun kueri pencari 3-hop rantai kepemilikan saham dari satu perusahaan tetap selesai dalam ~3 ms karena derajat lokal tetap ~8 relasi per perusahaan. Uji pemahaman: Mengapa pencarian node awal (anchor node) tetap membutuhkan indeks meski traversal berikutnya bersifat index-free? -&gt; Karena untuk menemukan titik mulai pertama dari jutaan node tanpa ID fisik, tetap diperlukan indeks nama/ID.</p>
<h4>Batas Cakupan</h4><p>Cakupan: Konsep storage engine Neo4j; detail tuning Page Cache dibahas di Bab 15.</p>
<h4>Keterkaitan</h4><p>Menjelaskan performa pola `MATCH` di Bab 4 dan pentingnya indeks titik awal di Bab 8.</p>
<h4>Kesalahan umum</h4><p>Mengira index-free adjacency berarti Neo4j sama sekali tidak butuh indeks saat melakukan `MATCH (n:User {email: ...})`.</p>
  <p><strong>Sumber:</strong> Robinson, I., Webber, J., &amp; Eifrem, E. (2015). Graph Databases (2nd ed., Bab 6: Graph Database Internals). O'Reilly Media.</p>
</details>
<details>
<summary><h3>D. Evolusi Neo4j 5.x dan Standar Internasional ISO GQL</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu mengidentifikasi pembaruan arsitektur Neo4j 5.x termasuk Autonomous Clustering, Block Format, Vector Index, serta konvergensi Cypher dengan standar ISO GQL.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Perubahan utama Neo4j 5.x: rilis berkelanjutan (CalVer/5.x), Autonomous Clustering, dan Composite Databases</li>
<li>Peningkatan Cypher 5: Quantified Path Patterns (QPP), `EXIST {}`, `COUNT {}`, dan tipe label ekspresi (`A|B`)</li>
<li>Hubungan openCypher dengan standar resmi ISO/IEC 39075 (GQL) yang terbit 2024</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>ISO GQL = standar bahasa kueri graf internasional pertama (ISO/IEC 39075); QPP = Quantified Path Patterns untuk pencocokan pola jalur berulang dengan filter per-hop.</p>
<h4>Rumus &amp; prosedur</h4><p>Sintaks label modern Cypher 5: `MATCH (n:Pelanggan&amp;Aktif)` untuk irisan label dan `MATCH (n:Mitra|Pemasok)` untuk gabungan label.</p>
<h4>Contoh &amp; latihan</h4><p>Kasus: Tim migrasi dari Neo4j 4.4 ke 5.x mengganti fungsi usang `size((n)-[:BELI]-&gt;())` menjadi ekspresi subkueri `COUNT { (n)-[:BELI]-&gt;() }` yang lebih efisien karena memanfaatkan derajat node langsung tanpa mematerialisasi daftar jalur. Uji pemahaman: Mengapa standar ISO GQL penting bagi ekosistem basis data graf? -&gt; Menyeragamkan sintaks pola graf antar-vendor sebagaimana SQL menyeragamkan RDBMS.</p>
<h4>Batas Cakupan</h4><p>Cakupan: Fitur Neo4j 5.x dan Cypher modern; sintaks khusus vendor non-Neo4j berada di luar cakupan.</p>
<h4>Keterkaitan</h4><p>Menjadi acuan versi di seluruh buku, terutama Bab 4-7 dan Bab 14-16.</p>
<h4>Kesalahan umum</h4><p>Menulis sintaks Cypher 3.x/4.x yang sudah deprecated (seperti `CREATE INDEX ON :Label(prop)`) di klaster Neo4j 5.x.</p>
  <p><strong>Sumber:</strong> Neo4j Documentation (2024): Neo4j 5 Release Notes &amp; Cypher Manual; ISO/IEC 39075:2024 (GQL Standard).</p>
</details>
<details>
<summary><h3>E. Matriks Keputusan: Kapan Memilih dan Menolak Neo4j</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu menilai kelayakan suatu masalah bisnis untuk diselesaikan dengan Neo4j dibanding RDBMS atau NoSQL lainnya.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Beban kerja ideal: deteksi fraud multi-hop, knowledge graph, manajemen akses (IAM), rute jaringan, dan lineage data</li>
<li>Beban kerja tidak cocok: pemindaian agregasi penuh miliaran baris datar, penyimpanan blob biner, atau ingest time-series murni</li>
<li>Pendekatan arsitektur hibrida (polyglot persistence) bersama PostgreSQL atau Cassandra</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Traversal Depth = jumlah lompatan relasi per kueri; Polyglot Persistence = penggunaan beberapa mesin basis data sesuai kekuatan masing-masing dalam satu sistem.</p>
<h4>Rumus &amp; prosedur</h4><p>Aturan kelayakan graf: jika &gt;= 30% kueri inti membutuhkan 2-hop atau lebih relasi banyak-ke-banyak (many-to-many) secara real-time, graf native unggul signifikan.</p>
<h4>Contoh &amp; latihan</h4><p>Kasus: Sistem perbankan menyimpan saldo mutasi harian di RDBMS/Cassandra, lalu mengalirkan graf relasi perangkat, rekening, dan IP ke Neo4j untuk mendeteksi jaringan pencucian uang 4-hop dalam &lt; 20 ms. Uji pemahaman: Mengapa menyimpan berkas PDF atau gambar base64 di dalam properti node Neo4j adalah pilihan buruk? -&gt; Karena membebani memori Page Cache dan memperlambat pembacaan record properti node.</p>
<h4>Batas Cakupan</h4><p>Cakupan: Evaluasi arsitektural Neo4j.</p>
<h4>Keterkaitan</h4><p>Terhubung dengan pemodelan domain di Bab 3 dan studi kasus industri di Bab 19.</p>
<h4>Kesalahan umum</h4><p>Memindahkan seluruh tabel transaksi flat ke Neo4j padahal tidak ada kebutuhan traversal keterhubungan antar-entitas.</p>
  <p><strong>Sumber:</strong> Kleppmann, M. (2017). Designing Data-Intensive Applications (Bab 2: Graph-Like Data Models). O'Reilly Media.</p>
</details>
</details>

<details>
<summary><h2>Bab 2: Arsitektur Internal Neo4j: Storage Engine dan Transaksi ACID</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedah komponen penyimpanan internal Neo4j di disk dan memori, mekanisme Page Cache, serta bagaimana Neo4j menjamin transaksi ACID penuh (Atomicity, Consistency, Isolation, Durability).</p>
<details>
<summary><h3>A. Anatomi Record Store: Node, Relationship, dan Property Store</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu memetakan bagaimana setiap node, relasi, dan properti disimpan dalam berkas berukuran record tetap untuk akses offset O(1).</p>
<h4>Poin bahasan</h4>
<ul>
<li>Struktur `nodestore` (15 byte per record) dan pointer ke relasi pertama serta properti pertama</li>
<li>Struktur `relationshipstore` (34 byte) dengan rantai ganda (doubly-linked list) untuk node awal dan akhir</li>
<li>Penyimpanan string/array panjang pada `stringstore` dan `arraystore` dinamis</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Record ID = indeks bilangan bulat lokasi record; Offset fisik = `record_id * record_size` yang memungkinkan akses langsung tanpa pencarian pohon indeks.</p>
<h4>Rumus &amp; prosedur</h4><p>Ukuran berkas node dasar: 100 juta node * 15 byte ≈ 1,5 GB. Jika sebuah node memiliki k relasi, traversal mengikuti rantai pointer relasi secara berurutan.</p>
<h4>Contoh &amp; latihan</h4><p>Kasus: Saat kueri meminta `(a:User {id:1})-[:IKUTI]-&gt;(b)`, mesin mengambil `id_relasi_pertama` dari record node `a`, melompat ke offset relasi, lalu langsung membaca `id_node_akhir` (`b`). Uji pemahaman: Mengapa properti teks sangat panjang disimpan di `stringstore` terpisah dari `propertystore` tetap? -&gt; Agar ukuran record properti tetap seragam sehingga kalkulasi offset O(1) tidak rusak.</p>
<h4>Batas Cakupan</h4><p>Cakupan: Format penyimpanan klasik/standard; format `block` di Enterprise Edition dibahas ringkas sebagai optimasi lokalitas.</p>
<h4>Keterkaitan</h4><p>Menjelaskan secara teknis mekanisme index-free adjacency dari Bab 1C.</p>
<h4>Kesalahan umum</h4><p>Mengasumsikan seluruh properti node dimuat dalam satu objek JSON variabel seperti MongoDB.</p>
  <p><strong>Sumber:</strong> Robinson, I., Webber, J., &amp; Eifrem, E. (2015). Graph Databases (2nd ed., Bab 6). O'Reilly Media.</p>
</details>
<details>
<summary><h3>B. Page Cache Off-Heap vs JVM Heap pada Neo4j</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu membagi alokasi memori server secara tepat antara JVM Heap (eksekusi kueri/transaksi) dan Page Cache off-heap (penyimpanan graf di RAM).</p>
<h4>Poin bahasan</h4>
<ul>
<li>Mengapa Neo4j menyimpan salinan graf aktif di Page Cache off-heap, bukan di JVM Heap</li>
<li>Pengaturan `server.memory.pagecache.size` dan `server.memory.heap.max_size`</li>
<li>Dampak kekurangan Page Cache (page faults ke disk) terhadap latensi traversal</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Page Cache = cache halaman berukuran 8 KB di memori native (off-heap) yang dikelola langsung oleh Neo4j; Heap = memori terkelola Garbage Collector JVM untuk state transaksi dan hasil antara.</p>
<h4>Rumus &amp; prosedur</h4><p>Rumus alokasi memori standar pada mesin 64 GB: Page Cache = `Ukuran_store_graf_aktif * 1,2` (misal 36 GB), JVM Heap = 12-16 GB (maksimal ~31 GB agar Compressed Oops aktif), sisa RAM untuk OS.</p>
<h4>Contoh &amp; latihan</h4><p>Kasus: Server 64 GB RAM memiliki total berkas store graf 28 GB, namun `pagecache.size` dibiarkan default kecil (8 GB). Akibatnya 70% traversal menyentuh SSD dan latensi p99 mencapai 90 ms; menaikkan Page Cache ke 34 GB menurunkan p99 menjadi 3 ms. Uji pemahaman: Mengapa menaikkan JVM Heap hingga 50 GB justru merugikan jika Page Cache menjadi sempit? -&gt; Karena graf harus lebih sering dibaca dari disk dan jeda Garbage Collection membesar.</p>
<h4>Batas Cakupan</h4><p>Cakupan: Manajemen memori lokal satu instance; manajemen memori GDS dibahas di Bab 12.</p>
<h4>Keterkaitan</h4><p>Prasyarat tuning performa produksi di Bab 15.</p>
<h4>Kesalahan umum</h4><p>Mengira ukuran Page Cache hanya perlu sebesar 10% data seperti di beberapa basis data dokumen.</p>
  <p><strong>Sumber:</strong> Neo4j Operations Manual (2024): Memory Configuration and Page Cache Tuning.</p>
</details>
<details>
<summary><h3>C. Write-Ahead Log (Transaction Log), Checkpoint, dan Pemulihan Crash</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu menjelaskan bagaimana Transaction Log menjamin durabilitas mutasi sebelum perubahan ditulis ke record store utama.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Alur tulis ACID: penulisan berurutan ke `neostore.transaction.db` sebelum commit berhasil</li>
<li>Mekanisme `CHECKPOINT` berkala untuk memindahkan halaman kotor dari Page Cache ke disk</li>
<li>Kebijakan retensi dan rotasi log transaksi (`db.tx_log.rotation.retention_policy`)</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Transaction Log (WAL) = log append-only seluruh mutasi yang telah di-commit; Checkpoint = titik sinkronisasi seluruh halaman termodifikasi ke berkas store sehingga log sebelumnya aman diputar.</p>
<h4>Rumus &amp; prosedur</h4><p>Batas retensi disarankan: `db.tx_log.rotation.retention_policy: 2 days size` atau `10G` agar disk tidak penuh namun tetap cukup untuk sinkronisasi replika klaster.</p>
<h4>Contoh &amp; latihan</h4><p>Kasus: Listrik server padam mendadak 2 detik setelah transaksi transfer saldo mendapat ACK sukses. Saat Neo4j menyala kembali, mesin memutar ulang transaksi ter-commit dari Transaction Log terakhir pasca-checkpoint dan membuang transaksi yang belum selesai. Uji pemahaman: Apa risiko menyetel `keep_all` pada retensi transaction log tanpa pemantauan? -&gt; Disk akan penuh 100% dan menghentikan seluruh operasi tulis klaster.</p>
<h4>Batas Cakupan</h4><p>Cakupan: Durabilitas tingkat penyimpanan Neo4j.</p>
<h4>Keterkaitan</h4><p>Terhubung dengan protokol replikasi log Raft di Bab 14.</p>
<h4>Kesalahan umum</h4><p>Menghapus berkas `neostore.transaction.db.*` secara manual saat server hidup, yang merusak integritas pemulihan dan replikasi klaster.</p>
  <p><strong>Sumber:</strong> Neo4j Operations Manual (2024): Transaction Logs and Checkpointing.</p>
</details>
<details>
<summary><h3>D. Tingkat Isolasi Read Committed dan Mekanisme Penguncian (Locking)</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu menganalisis perilaku konkurensi transaksi di Neo4j termasuk tingkat isolasi `READ_COMMITTED` dan pencegahan deadlock.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Mengapa Neo4j memakai isolasi default `READ_COMMITTED` untuk transaksi baca dan tulis</li>
<li>Pengambilan lock eksklusif pada node dan relationship saat mutasi (`SET`, `CREATE`, `DELETE`)</li>
<li>Pencegahan `DeadlockDetectedException` melalui pengurutan lock atau pola retry di driver</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>READ_COMMITTED = transaksi hanya membaca data yang sudah di-commit tetapi tidak mengunci data selama seluruh durasi baca; Write Lock = kunci eksklusif tingkat entitas selama transaksi tulis berlangsung.</p>
<h4>Rumus &amp; prosedur</h4><p>Saat membuat relasi `(a)-[:IKUTI]-&gt;(b)`, Neo4j mengunci node `a` dan node `b` untuk mencegah penghapusan bersamaan hingga transaksi selesai (`COMMIT`/`ROLLBACK`).</p>
<h4>Contoh &amp; latihan</h4><p>Kasus: Dua thread serentak menjalankan `MATCH (u:User {id:1}), (p:Post {id:99}) CREATE (u)-[:LIKE]-&gt;(p)` sementara thread lain mengubah node supernode `p` yang sama. Pengurutan pembuatan relasi pada node panas dapat memicu deadlock sementara yang ditangani driver lewat `executeWrite` auto-retry. Uji pemahaman: Bagaimana memastikan pembacaan nilai lalu pembaruan atomik tidak mengalami lost update di READ_COMMITTED? -&gt; Lakukan `SET` terlebih dahulu pada node pengunci atau gunakan transaksi tulis penuh.</p>
<h4>Batas Cakupan</h4><p>Cakupan: Konkurensi Neo4j; tidak membahas MVCC snapshot isolation PostgreSQL (Buku 01-06).</p>
<h4>Keterkaitan</h4><p>Prasyarat penulisan transaksi aman pada driver di Bab 11.</p>
<h4>Kesalahan umum</h4><p>Melakukan read-modify-write di luar satu transaksi tunggal lalu terkejut ketika dua request paralel saling menimpa nilai.</p>
  <p><strong>Sumber:</strong> Neo4j Cypher Manual (2024): Transaction Isolation and Locking Behavior.</p>
</details>
<details>
<summary><h3>E. Manajemen Memori Transaksi, Guardrail, dan Pembatasan Kueri Berat</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu membatasi konsumsi memori per transaksi serta menghentikan kueri lintas-graf tak terkendali sebelum menjatuhkan server.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Pengaturan `db.memory.transaction.max` dan `db.memory.transaction.total.max`</li>
<li>Penerapan batas waktu kueri `db.transaction.timeout`</li>
<li>Inspeksi dan penghentian kueri aktif memakai `SHOW TRANSACTIONS` dan `TERMINATE TRANSACTION`</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Transaction Memory Pool = batas RAM heap yang dialokasikan untuk satu atau seluruh transaksi berjalan; `TERMINATE TRANSACTION` = perintah administratif membatalkan kueri macet.</p>
<h4>Rumus &amp; prosedur</h4><p>Konfigurasi pelindung standar: set `db.transaction.timeout=30s` untuk aplikasi OLTP dan `db.memory.transaction.max=2G` agar satu kueri `MATCH (a)-[*]-(b)` tanpa batas tidak memicu `OutOfMemoryError`.</p>
<h4>Contoh &amp; latihan</h4><p>Kasus: Analis menjalankan kueri jalur tak terbatas `MATCH p=(a)-[*..20]-(b) RETURN p` tanpa `LIMIT`, mengonsumsi 6 GB heap dalam 4 detik. Guardrail `db.memory.transaction.max=2G` langsung membatalkan kueri tersebut dan menjaga aplikasi produksi tetap aman. Uji pemahaman: Perintah Cypher apa yang dipakai untuk melihat kueri yang sedang berjalan lambat di Neo4j 5.x? -&gt; `SHOW TRANSACTIONS YIELD transactionId, currentQuery, elapsedTime`.</p>
<h4>Batas Cakupan</h4><p>Cakupan: Guardrail transaksi OLTP Neo4j.</p>
<h4>Keterkaitan</h4><p>Terhubung dengan optimasi profil kueri di Bab 9 dan monitoring Bab 15.</p>
<h4>Kesalahan umum</h4><p>Membiarkan `db.transaction.timeout=0` (tanpa batas) di server produksi yang diakses banyak pengguna.</p>
  <p><strong>Sumber:</strong> Neo4j Operations Manual (2024): Memory Limits and Transaction Management.</p>
</details>
</details>

<details>
<summary><h2>Bab 3: Pemodelan Data Graf: Dari Domain Relasional ke Labeled Property Graph</h2></summary>
<p><strong>Catatan:</strong> Bab ini memandu perancangan model graf yang optimal, mulai dari menerjemahkan tabel RDBMS dan relasi banyak-ke-banyak menjadi node dan sisi, hingga mengatasi supernode dan perubahan struktur skema.</p>
<details>
<summary><h3>A. Aturan Dasar Pemodelan: Kata Benda vs Kata Kerja dan Konteks Kueri</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu menentukan elemen domain mana yang menjadi Node (kata benda), Relationship (kata kerja/peristiwa), Label, dan Property.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Prinsip pemetaan: entitas independen sebagai Node, interaksi/hubungan sebagai Relationship</li>
<li>Penamaan label (PascalCase tunggal, misal `:Pelanggan`) dan tipe relasi (UPPER_SNAKE_CASE, misal `:MEMBELI`)</li>
<li>Pemodelan berbasis pertanyaan bisnis (query-driven graph modeling)</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Domain Entity = objek nyata atau konsep yang berdiri sendiri; Relationship Type = predikat berarah yang menjelaskan peran keterhubungan antara dua node.</p>
<h4>Rumus &amp; prosedur</h4><p>Uji kelayakan Node vs Property: jika sebuah atribut perlu dicari lintas banyak entitas dan menghubungkan entitas-entitas tersebut (misal `kota` atau `nomor_telepon` pada deteksi fraud), promosikan menjadi Node tersendiri.</p>
<h4>Contoh &amp; latihan</h4><p>Kasus: Awalnya `alamat_ip` disimpan sebagai properti string pada `:Pengguna`. Untuk mendeteksi sindikat akun ganda ber-IP sama dengan cepat, `alamat_ip` dipromosikan menjadi node `:AlamatIP` yang terhubung lewat `[:LOGIN_DARI]`. Uji pemahaman: Mengapa menyimpan `[:TEMAN]` sebagai satu relasi berarah tetap bisa ditelusuri dua arah di Cypher? -&gt; Karena Neo4j mendukung traversal dua arah (`(a)-[:TEMAN]-(b)`) tanpa perlu membuat dua sisi berlawanan.</p>
<h4>Batas Cakupan</h4><p>Cakupan: Metodologi pemodelan graf konseptual.</p>
<h4>Keterkaitan</h4><p>Menjadi prasyarat bagi teknik pemodelan lanjutan di Subbab B-E.</p>
<h4>Kesalahan umum</h4><p>Membuat duplikasi relasi dua arah (`A-&gt;B` dan `B-&gt;A`) untuk hubungan simetris seperti `:BERTEMAN`, yang menggandakan biaya tulis dan ruang simpan.</p>
  <p><strong>Sumber:</strong> Robinson, I., Webber, J., &amp; Eifrem, E. (2015). Graph Databases (2nd ed., Bab 3: Data Modeling with Graphs). O'Reilly Media.</p>
</details>
<details>
<summary><h3>B. Transformasi Skema Relasional (1:N, M:N, dan Join Table) ke Graf</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu mengonversi ERD relasional beserta tabel penghubung (junction/join table) menjadi model graf yang bersih tanpa foreign key.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Menghilangkan tabel penghubung murni (many-to-many) menjadi relasi langsung</li>
<li>Menentukan kapan tabel penghubung kaya atribut dipromosikan menjadi Intermediate Node</li>
<li>Menghapus kolom foreign key yang kini diwakili oleh pointer relasi fisik</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Junction Table = tabel perantara RDBMS untuk relasi M:N; Intermediate Node = node perantara yang merepresentasikan peristiwa kompleks (seperti `:Pesanan` atau `:Transaksi`) yang menghubungkan &gt; 2 entitas.</p>
<h4>Rumus &amp; prosedur</h4><p>Transformasi M:N: Tabel `mahasiswa_matkul(id_mhs, id_mk, nilai)` menjadi `(m:Mahasiswa)-[:MENGAMBIL {nilai: 'A'}]-&gt;(k:MataKuliah)`—menghilangkan 1 tabel dan 2 JOIN.</p>
<h4>Contoh &amp; latihan</h4><p>Kasus: Pada e-commerce, `(Pembeli)-[:MEMBELI]-&gt;(Produk)` tidak cukup jika 1 checkout berisi 5 produk, 1 alamat kirim, dan 1 voucher. Promosi `:Pesanan` menjadi node perantara (`(Pembeli)-[:MEMBUAT]-&gt;(Pesanan)-[:BERISI {qty:2}]-&gt;(Produk)`) menjaga keterhubungan tetap rapi. Uji pemahaman: Mengapa kolom `customer_id` tetap disimpan pada node `:Pesanan` meski sudah ada relasi `(Pembeli)-[:MEMBUAT]-&gt;(Pesanan)`? -&gt; Sebagai kunci bisnis unik untuk lookup indeks awal atau integrasi sistem eksternal, bukan untuk traversal.</p>
<h4>Batas Cakupan</h4><p>Cakupan: Konversi ERD ke LPG; tidak membahas ETL pipeline spesifik (dibahas di Bab 13).</p>
<h4>Keterkaitan</h4><p>Menghubungkan konsep RDBMS (Buku 01-06) ke desain graf Neo4j.</p>
<h4>Kesalahan umum</h4><p>Menyalin mentah-mentah kolom `foreign_key` ke setiap node dan melakukan `MATCH (a), (b) WHERE a.id = b.a_id` alih-alih memakai relasi graf.</p>
  <p><strong>Sumber:</strong> Neo4j Developer Guides (2024): Relational to Graph Data Modeling.</p>
</details>
<details>
<summary><h3>C. Mengatasi Supernode (Dense Node) dan Pola Fan-Out Berlebihan</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu mendeteksi node berderajat sangat tinggi (jutaan relasi) dan memecahnya agar traversal tetap berlatensi milidetik.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Dampak supernode (misal akun selebriti atau label kategori global) terhadap traversal</li>
<li>Teknik pemecahan: membagi tipe relasi berdasarkan waktu/kategori (misal `:MEMBELI_2026_12`)</li>
<li>Penggunaan node perantara berjenjang (time-tree / fan-out bucketing)</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Supernode (Dense Node) = node yang memiliki ratusan ribu hingga jutaan relasi; Degree = jumlah total relasi masuk dan keluar pada satu node.</p>
<h4>Rumus &amp; prosedur</h4><p>Jika supernode memiliki D = 5.000.000 relasi `:MENGIKUTI` dan aplikasi butuh mencari 10 pengikut terbaru, memfilter seluruh 5 juta relasi lambat; memecahnya dengan node bucket `:PengikutBulan {bulan: '2026-12'}` membatasi derajat per node ke ribuan saja.</p>
<h4>Contoh &amp; latihan</h4><p>Kasus: Node `:Kota {nama: 'Jakarta'}` terhubung ke 8 juta node `:Pelanggan` lewat `[:TINGGAL_DI]`. Menelusuri dari `:Kota` ke pelanggan berumur 25 tahun memindai 8 juta sisi; dengan menambahkan relasi spesifik atau node `:Kecamatan`, derajat per node turun 100x. Uji pemahaman: Kapan fitur internal `dense node locking` dan `relationship type/direction` di Neo4j membantu tanpa mengubah skema? -&gt; Saat kueri selalu memfilter tipe relasi dan arah yang spesifik karena Neo4j mengelompokkan penyimpanan relasi berdasarkan tipe dan arah pada dense node.</p>
<h4>Batas Cakupan</h4><p>Cakupan: Penanganan supernode di model graf.</p>
<h4>Keterkaitan</h4><p>Sejalan dengan pembatasan ukuran partisi di basis data NoSQL lain (Buku 09) dalam konteks graf.</p>
<h4>Kesalahan umum</h4><p>Menghubungkan jutaan transaksi ke satu node `:MataUang {kode: 'IDR'}` yang tidak pernah dipakai sebagai titik mulai traversal berguna.</p>
  <p><strong>Sumber:</strong> Neo4j Knowledge Base (2024): Handling Supernodes and Dense Node Modeling.</p>
</details>
<details>
<summary><h3>D. Pemodelan Data Temporal: Time-Tree dan Rantai Versi (Linked List)</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu merancang struktur waktu di dalam graf menggunakan pola Time-Tree (Tahun-Bulan-Hari) dan linked list peristiwa untuk kueri kronologis.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Pola hierarki Time-Tree `(:Tahun)-[:BULAN]-&gt;(:Bulan)-[:HARI]-&gt;(:Hari)` untuk membatasi ruang pencarian tanggal</li>
<li>Pola rantai kronologis `(e1)-[:BERIKUTNYA]-&gt;(e2)` untuk melacak urutan kejadian</li>
<li>Kombinasi properti timestamp terindeks vs node tanggal struktural</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Time-Tree = pohon kalender berjenjang di graf; Linked List Graf = rantai node berurutan yang dihubungkan oleh relasi `:SELANJUTNYA` atau `:VERSI_SEBELUMNYA`.</p>
<h4>Rumus &amp; prosedur</h4><p>Pada Time-Tree 3 tingkat, mencari seluruh kejadian pada rentang 1 minggu hanya menyentuh maksimal 7 node `:Hari` alih-alih memindai jutaan node peristiwa.</p>
<h4>Contoh &amp; latihan</h4><p>Kasus: Sistem audit kepegawaian melacak riwayat jabatan karyawan dengan rantai `(j1:Jabatan)-[:DIGANTIKAN_OLEH]-&gt;(j2:Jabatan)` dan properti `berlaku_mulai` serta `berlaku_selesai` pada relasi `:MENJABAT`. Uji pemahaman: Kapan indeks Range pada properti `datetime` lebih baik daripada membuat Time-Tree? -&gt; Saat kueri hanya menyaring rentang tanggal biasa dari satu himpunan node yang sudah terindeks, bukan menelusuri kejadian lintas banyak entitas pada tanggal sama.</p>
<h4>Batas Cakupan</h4><p>Cakupan: Pola temporal di graf Neo4j.</p>
<h4>Keterkaitan</h4><p>Menjadi dasar pemodelan jejak audit dan lineage data.</p>
<h4>Kesalahan umum</h4><p>Membuat satu node `:Tanggal` tunggal untuk setiap milidetik sehingga grafik membengkak oleh jutaan node kalender kosong.</p>
  <p><strong>Sumber:</strong> Robinson, I., Webber, J., &amp; Eifrem, E. (2015). Graph Databases (2nd ed., Bab 3 &amp; 4). O'Reilly Media.</p>
</details>
<details>
<summary><h3>E. Evolusi Skema Tanpa Downtime dan Validasi Model</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu memperbarui label, tipe relasi, dan struktur node pada basis data graf yang sudah berisi jutaan data tanpa menghentikan layanan.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Sifat schema-optional Neo4j yang memudahkan penambahan properti/label baru</li>
<li>Migrasi data bertahap menggunakan `CALL { ... } IN TRANSACTIONS OF 10000 ROWS`</li>
<li>Penerapan Constraints (`UNIQUE`, `NODE KEY`, `EXISTS`) sebagai pagar kualitas data</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Schema Refactoring = perubahan struktur label/relasi di graf hidup; Batched Transaction = pemecahan transaksi tulis besar menjadi potongan kecil agar tidak kehabisan Heap.</p>
<h4>Rumus &amp; prosedur</h4><p>Prosedur migrasi aman: buat relasi/label baru secara bertahap dengan `IN TRANSACTIONS`, ubah aplikasi agar membaca pola baru, lalu hapus pola lama secara bertahap.</p>
<h4>Contoh &amp; latihan</h4><p>Kasus: Mengubah relasi `(:User)-[:WORKED_AT {company: 'PT X'}]-&gt;(:User)` menjadi node `:Perusahaan` baru di atas 5 juta relasi dilakukan memakai `CALL { MATCH ... MERGE (c:Perusahaan ...) ... } IN TRANSACTIONS OF 5000 ROWS` sehingga memori heap tetap di bawah 500 MB. Uji pemahaman: Mengapa menjalankan refactoring jutaan node dalam satu transaksi Cypher tunggal berbahaya? -&gt; Karena seluruh state perubahan ditahan di JVM Heap sebelum commit dan memicu `OutOfMemoryError`.</p>
<h4>Batas Cakupan</h4><p>Cakupan: Evolusi model di Neo4j 5.x.</p>
<h4>Keterkaitan</h4><p>Menghubungkan pemodelan Bab 3 dengan transaksi batch di Bab 6 dan constraints di Bab 8.</p>
<h4>Kesalahan umum</h4><p>Mengubah tipe relasi pada jutaan sisi dalam satu `MATCH ()-[r:LAMA]-&gt;() CREATE ... DELETE r` tanpa batching.</p>
  <p><strong>Sumber:</strong> Neo4j Cypher Manual (2024): Subquery IN TRANSACTIONS and Schema Refactoring.</p>
</details>
</details>

<details>
<summary><h2>Bab 4: Bahasa Kueri Cypher: Fondasi Pola dan Pembacaan Graf</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperkenalkan sintaks deklaratif Cypher untuk mencocokkan pola graf (`MATCH`), menyaring dengan ekspresi predikat, mengagregasi hasil, serta menelusuri jalur panjang variabel dan Quantified Path Patterns.</p>
<details>
<summary><h3>A. Sintaks Pola ASCII-Art: Node, Relationship, dan Path</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu membaca dan menulis pola graf deklaratif di Cypher menggunakan notasi tanda kurung `()` untuk node dan panah `-[:...]-&gt;` untuk relasi.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Anatomi pola node `(variabel:Label {properti: nilai})`</li>
<li>Arah relasi `--&gt;`, `&lt;--`, dan dua arah `--` serta pengikatan tipe `[r:TIPE_A|TIPE_B]`</li>
<li>Pengikatan jalur lengkap ke variabel `p = (a)-[:R1]-&gt;(b)-[:R2]-&gt;(c)`</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>ASCII-Art Pattern = representasi tekstual graf di Cypher; Path (`p`) = urutan berselang-seling node dan relasi yang ditemukan oleh `MATCH`.</p>
<h4>Rumus &amp; prosedur</h4><p>Semantik keunikan hubungan per `MATCH`: dalam satu klausa `MATCH`, Neo4j menjamin sebuah relationship fisik yang sama tidak akan dilalui lebih dari satu kali (relationship isomorphism).</p>
<h4>Contoh &amp; latihan</h4><p>Kasus: `MATCH p = (u:Nasabah {id:'N01'})-[:TRANSFER*1..3]-&gt;(tujuan:Nasabah) RETURN p` menemukan seluruh rantai transfer hingga 3 lompatan tanpa terjebak siklus relasi yang sama berulang kali. Uji pemahaman: Apa perbedaan `MATCH (a)-[:KENAL]-&gt;(b)` dengan `MATCH (a)-[:KENAL]-(b)`? -&gt; Yang pertama hanya mencocokkan relasi keluar dari `a` ke `b`, sedangkan yang kedua mencocokkan relasi keluar maupun masuk.</p>
<h4>Batas Cakupan</h4><p>Cakupan: Fondasi sintaks baca Cypher 5.x.</p>
<h4>Keterkaitan</h4><p>Prasyarat mutlak untuk seluruh klausa lanjutan di Bab 4B-E serta Bab 5-7.</p>
<h4>Kesalahan umum</h4><p>Lupa memberi arah pada relasi saat membuat (`CREATE`) padahal relasi di Neo4j wajib berarah saat dibuat, hanya opsional arah saat `MATCH`.</p>
  <p><strong>Sumber:</strong> Neo4j Cypher Manual (2024): Syntax and Pattern Matching Basics.</p>
</details>
<details>
<summary><h3>B. Klausa MATCH, OPTIONAL MATCH, WHERE, dan Predikat Jalur</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu menggabungkan pencocokan wajib dan opsional serta menyaring properti, pola negatif, dan ekspresi reguler di dalam `WHERE`.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Perbedaan `MATCH` (gagal seluruh baris bila pola tak ditemukan) vs `OPTIONAL MATCH` (mirip LEFT JOIN, menghasilkan `null`)</li>
<li>Filter pola keberadaan di dalam `WHERE`: `EXISTS { (n)-[:PUNYA]-&gt;(:Mobil) }` dan `NOT EXISTS { ... }`</li>
<li>Operator string (`STARTS WITH`, `CONTAINS`, `=~` regex) dan penanganan nilai `null`</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>OPTIONAL MATCH = pencocokan pola yang mengembalikan `null` untuk variabel tak terikat jika pola tidak ada; Three-valued logic = logika `TRUE`, `FALSE`, `UNKNOWN/NULL`.</p>
<h4>Rumus &amp; prosedur</h4><p>Filter `WHERE a.usia &gt; 25 AND NOT EXISTS { (a)-[:DIBLOKIR]-&gt;() }` menyaring node tanpa melakukan produk Kartesius.</p>
<h4>Contoh &amp; latihan</h4><p>Kasus: Menampilkan seluruh pelanggan beserta daftar pesanannya bila ada: `MATCH (p:Pelanggan) OPTIONAL MATCH (p)-[:MEMBUAT]-&gt;(o:Order) RETURN p.nama, count(o) AS jml_order`. Pelanggan tanpa pesanan tetap tampil dengan `jml_order = 0`. Uji pemahaman: Apa yang terjadi jika filter `o.status = 'LUNAS'` ditaruh di `WHERE` setelah `OPTIONAL MATCH` alih-alih di dalam pola atau `WHERE` terpisah? -&gt; Jika `o` bernilai `null`, `o.status = 'LUNAS'` bernilai `null` (falsy) sehingga menghilangkan pelanggan tanpa order; taruh filter di dalam `OPTIONAL MATCH (p)-[:MEMBUAT]-&gt;(o:Order WHERE o.status = 'LUNAS')`.</p>
<h4>Batas Cakupan</h4><p>Cakupan: Klausa penyaringan `MATCH` di Cypher 5.</p>
<h4>Keterkaitan</h4><p>Terhubung dengan pemanfaatan indeks oleh predikat `STARTS WITH` di Bab 8.</p>
<h4>Kesalahan umum</h4><p>Menulis `WHERE n.prop = null` alih-alih `WHERE n.prop IS NULL`, karena perbandingan `= null` selalu menghasilkan `null`.</p>
  <p><strong>Sumber:</strong> Neo4j Cypher Manual (2024): Clauses - MATCH, OPTIONAL MATCH, and WHERE.</p>
</details>
<details>
<summary><h3>C. Klausa RETURN, WITH, ORDER BY, SKIP/LIMIT, dan Agregasi</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu merangkai alur pipa (chaining) kueri multi-tahap menggunakan `WITH` serta melakukan agregasi graf tanpa kebocoran kardinalitas.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Pengelompokan implisit pada fungsi agregasi (`count`, `sum`, `avg`, `collect`, `percentileCont`)</li>
<li>Peran `WITH` sebagai batas pipa untuk menyaring hasil agregasi (setara `HAVING` di SQL)</li>
<li>Pengurutan dan paginasi hasil memakai `ORDER BY`, `SKIP`, dan `LIMIT`</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Grouping Key = seluruh ekspresi non-agregasi pada klausa `RETURN` atau `WITH`; `collect(x)` = fungsi agregasi yang mengumpulkan nilai menjadi sebuah `LIST`.</p>
<h4>Rumus &amp; prosedur</h4><p>Pola Top-N per grup: `MATCH (p:Produk)&lt;-[r:BELI]-(u) WITH p, count(r) AS terjual WHERE terjual &gt; 100 RETURN p.nama, terjual ORDER BY terjual DESC LIMIT 10`.</p>
<h4>Contoh &amp; latihan</h4><p>Kasus: Menghitung rata-rata nilai transaksi per nasabah lalu hanya mengambil nasabah berisiko tinggi (`total &gt; 100.000.000`). `WITH` menyaring hasil agregasi sebelum meneruskan ke tahap pencocokan lanjutan. Uji pemahaman: Apa perbedaan `count(n)` dan `count(*)` ketika `n` berasal dari `OPTIONAL MATCH`? -&gt; `count(n)` mengabaikan nilai `null` (menghasilkan 0 jika tidak cocok), sedangkan `count(*)` tetap menghitung baris `null` sebagai 1.</p>
<h4>Batas Cakupan</h4><p>Cakupan: Transformasi hasil di Cypher; tidak membahas prosedur GDS.</p>
<h4>Keterkaitan</h4><p>Prasyarat untuk penulisan subkueri `CALL { ... }` di Bab 6.</p>
<h4>Kesalahan umum</h4><p>Menggunakan `SKIP` besar (misal `SKIP 1000000`) untuk paginasi mendalam alih-alih keyset pagination (`WHERE id &gt; last_id`).</p>
  <p><strong>Sumber:</strong> Neo4j Cypher Manual (2024): Clauses - WITH, RETURN, and Aggregating Functions.</p>
</details>
<details>
<summary><h3>D. Variable-Length Paths dan Quantified Path Patterns (QPP)</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu menelusuri jalur dengan kedalaman dinamis (`*1..5`) serta menerapkan Quantified Path Patterns modern di Cypher 5 untuk filter ketat di setiap lompatan.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Sintaks klasik `-[:REL*min..max]-&gt;` dan bahaya tidak mencantumkan batas atas `*`</li>
<li>Sintaks Cypher 5 QPP: `((a)-[r:TRANSFER]-&gt;(b) WHERE r.jumlah &gt; 1000000){1,4}`</li>
<li>Perbedaan `shortestPath()` / `allShortestPaths()` bawaan Cypher dengan algoritma berbobot GDS</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Variable-Length Path = pencocokan jalur berulang dari panjang min hingga max; QPP = pola jalur terkuantifikasi di Cypher 5 yang mendukung filter per-elemen di dalam pengulangan.</p>
<h4>Rumus &amp; prosedur</h4><p>Selalu batasi kedalaman jalur (`*1..5` atau `{1,5}`) pada graf padat; tanpa batas atas, jumlah jalur kandidat dapat meledak eksponensial $O(d^L)$.</p>
<h4>Contoh &amp; latihan</h4><p>Kasus: Melacak aliran dana berantai 2 hingga 5 hop di mana setiap transfer wajib bernilai &gt;= Rp50 juta dan berurutan waktu: QPP `((a)-[t:TRANSFER WHERE t.nominal &gt;= 50000000]-&gt;(b)){2,5}` langsung memotong cabang tidak valid di tengah jalan, 20x lebih cepat dibanding `all(r IN relationships(p) ...)` pasca-traversal. Uji pemahaman: Mengapa `shortestPath((a)-[*..6]-(b))` jauh lebih cepat daripada `MATCH p=(a)-[*..6]-(b) RETURN p ORDER BY length(p) LIMIT 1`? -&gt; Karena `shortestPath` memakai pencarian BFS dua arah dan langsung berhenti di kedalaman terpendek pertama.</p>
<h4>Batas Cakupan</h4><p>Cakupan: Pencocokan jalur di Cypher 5.</p>
<h4>Keterkaitan</h4><p>Menghubungkan sintaks QPP Bab 1D dengan deteksi fraud di Bab 19.</p>
<h4>Kesalahan umum</h4><p>Menulis `MATCH (a)-[*]-(b)` pada graf jutaan sisi, yang memicu traversal tak berujung hingga timeout.</p>
  <p><strong>Sumber:</strong> Neo4j Cypher Manual (2024): Patterns - Variable-Length and Quantified Path Patterns.</p>
</details>
<details>
<summary><h3>E. Manipulasi Tipe Data, List Comprehension, dan Map Projections</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu mengolah struktur list, map, tanggal (`datetime`, `duration`), dan fungsi spasial (`point`) secara ekspresif di dalam Cypher.</p>
<h4>Poin bahasan</h4>
<ul>
<li>List comprehension `[x IN list WHERE ... | transform]` dan `reduce()`</li>
<li>Map projection `node {.id, .nama, total: count(...)}` untuk membentuk payload JSON rapi</li>
<li>Tipe temporal (`date`, `datetime`, `duration.between`) dan tipe spasial `point({latitude, longitude})`</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>List Comprehension = ekspresi fungsional pembentuk list baru di Cypher; Map Projection = proyeksi selektif atribut node beserta nilai turunan dalam satu objek Map.</p>
<h4>Rumus &amp; prosedur</h4><p>Menghitung jarak geospasial dua lokasi langsung di Cypher: `point.distance(point({latitude: -6.2, longitude: 106.8}), point({latitude: -6.9, longitude: 107.6}))` mengembalikan meter pada koordinat WGS-84.</p>
<h4>Contoh &amp; latihan</h4><p>Kasus: API backend mengambil profil pengguna beserta 3 pesanan terakhir dalam satu kueri Cypher memakai map projection: `RETURN u {.id, .nama, pesanan: [(u)-[:MEMBUAT]-&gt;(o) | o {.id, .total}][0..3]}`. Uji pemahaman: Bagaimana cara mengubah tipe tanggal string ISO `'2026-12-16'` menjadi objek tanggal Neo4j agar bisa dihitung selisih harinya? -&gt; Gunakan `date('2026-12-16')` lalu `duration.between(d1, d2).days`.</p>
<h4>Batas Cakupan</h4><p>Cakupan: Tipe data dan fungsi bawaan Cypher.</p>
<h4>Keterkaitan</h4><p>Menjadi bekal penulisan kueri bersih untuk driver aplikasi di Bab 11.</p>
<h4>Kesalahan umum</h4><p>Menyimpan tanggal sebagai string teks lalu bingung saat perbandingan rentang atau penghitungan durasi gagal.</p>
  <p><strong>Sumber:</strong> Neo4j Cypher Manual (2024): Expressions, Lists, Maps, and Temporal/Spatial Types.</p>
</details>
<details>
<summary><h3>F. Ekspresi Komparasi, Pattern Comprehension, dan Quantifier Graf</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu mengekspresikan filter eksistensial (`EXISTS {}`), agregasi dalam pola (`COUNT {}`), serta `ALL`/`ANY`/`NONE`/`SINGLE` tanpa memicu ledakan hasil antara.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Perbedaan `EXISTS { MATCH ... }` dan `COUNT { MATCH ... }` sebagai subkueri berkorelasi di Cypher 5</li>
<li>Penggunaan `Pattern Comprehension` `[(n)-[r]-&gt;(m) | m.nama]` untuk proyeksi ringkas</li>
<li>Predikat kuantifikasi list (`ALL`, `ANY`, `NONE`, `SINGLE`) untuk validasi jalur atau properti</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Correlated Subquery = subkueri dalam klausa `WHERE` atau `RETURN` yang mengevaluasi pola terhadap variabel luar tanpa mengubah kardinalitas baris utama; Pattern Comprehension = ekspresi sintaksis yang mengubah kecocokan pola langsung menjadi list.</p>
<h4>Rumus &amp; prosedur</h4><p>Hindari `OPTIONAL MATCH` hanya untuk mengecek keberadaan relasi lalu memfilter `IS NOT NULL`; gunakan `WHERE EXISTS { (u)-[:MEMILIKI]-&gt;(:Lisensi {aktif: true}) }` agar eksekutor berhenti pada kecocokan pertama.</p>
<h4>Contoh &amp; latihan</h4><p>Kasus: Kueri audit kepatuhan mencari pengguna yang memiliki minimal satu peran admin aktif tanpa menggandakan baris pengguna yang punya tiga peran. Uji pemahaman: Mengapa `EXISTS { (u)-[:PUNYA]-&gt;(:Akses) }` lebih cepat daripada `size([(u)-[:PUNYA]-&gt;(a:Akses) | a]) &gt; 0`? -&gt; Karena `EXISTS` melakukan short-circuit begitu satu jalur ditemukan, sedangkan list comprehension mengumpulkan seluruh node terlebih dahulu.</p>
<h4>Batas Cakupan</h4><p>Cakupan: Predikat pola dan komprehensi di Cypher 5.</p>
<h4>Keterkaitan</h4><p>Melengkapi pola pembacaan Bab 4 sebelum penulisan data pada Bab 5.</p>
<h4>Kesalahan umum</h4><p>Menulis `MATCH (u)-[:PUNYA]-&gt;(a)` lalu `WITH u, count(a) AS c WHERE c &gt; 0` ketika hanya perlu mengecek eksistensi, sehingga membebani memori dengan pengurutan/agregasi penuh.</p>
  <p><strong>Sumber:</strong> Neo4j Cypher Manual (2024): Subqueries (`EXISTS`, `COUNT`), List Predicates, and Pattern Comprehension.</p>
</details>
</details>

<details>
<summary><h2>Bab 5: Manipulasi Data Graf (CRUD) dan Pola Idempotensi Cypher</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan cara membuat, memperbarui, dan menghapus node serta relasi secara aman dan idempoten di Cypher, termasuk jebakan umum penggunaan `MERGE` dan penghapusan berskala besar.</p>
<details>
<summary><h3>A. Pembuatan Node dan Relasi dengan CREATE dan Keamanan Duplikasi</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu menggunakan `CREATE` untuk penyisipan entitas baru yang dijamin unik tanpa memeriksa keberadaan sebelumnya.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Sintaks `CREATE (n:Label {prop: val})` dan pembuatan pola terhubung dalam satu pernyataan</li>
<li>Kapan `CREATE` jauh lebih cepat dibanding `MERGE` (misal log peristiwa ber-UUID baru)</li>
<li>Bahaya menjalankan `CREATE (a)-[:R]-&gt;(b)` jika `a` dan `b` tidak diikat dari `MATCH` sebelumnya</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>CREATE = klausa penyisipan tanpa syarat (selalu membuat entitas baru); Anchor Binding = pengikatan variabel node yang sudah ada lewat `MATCH` sebelum membuat relasi di antara keduanya.</p>
<h4>Rumus &amp; prosedur</h4><p>Aturan wajib: untuk menghubungkan dua node yang sudah ada, selalu `MATCH (a:...), (b:...) CREATE (a)-[:REL]-&gt;(b)`, jangan pernah `CREATE (a:...)` lagi jika tidak ingin node duplikat.</p>
<h4>Contoh &amp; latihan</h4><p>Kasus: Menyimpan peristiwa login baru yang pasti unik memakai `MATCH (u:User {id: $uid}) CREATE (u)-[:MEMILIKI_SESI]-&gt;(:Sesi {id: $uuid, waktu: datetime()})` melewati pengecekan indeks `MERGE` dan mencapai throughput tulis 2x lebih tinggi. Uji pemahaman: Apa yang terjadi jika menulis `CREATE (:User {id: 'U1'})-[:BELI]-&gt;(:Produk {id: 'P1'})` padahal kedua node sudah ada di graf? -&gt; Neo4j membuat node `:User` dan `:Produk` duplikat baru kecuali ada Unique Constraint yang membatalkan transaksi.</p>
<h4>Batas Cakupan</h4><p>Cakupan: Klausa `CREATE` Cypher.</p>
<h4>Keterkaitan</h4><p>Menjadi kontras langsung terhadap `MERGE` di Subbab B.</p>
<h4>Kesalahan umum</h4><p>Menjalankan `CREATE` berulang kali dalam skrip seeding tanpa constraint unik sehingga graf dipenuhi node ganda.</p>
  <p><strong>Sumber:</strong> Neo4j Cypher Manual (2024): Clauses - CREATE.</p>
</details>
<details>
<summary><h3>B. Semantik MERGE, ON CREATE SET, dan ON MATCH SET</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu menulis pola *get-or-create* yang idempoten menggunakan `MERGE` serta menghindari jebakan *over-specification* yang menciptakan duplikat tak terduga.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Cara kerja `MERGE`: mencocokkan seluruh pola; jika tidak cocok sama sekali, membuat seluruh pola</li>
<li>Penggunaan `ON CREATE SET` dan `ON MATCH SET` untuk stempel waktu `createdAt` vs `updatedAt`</li>
<li>Jebakan klasik `MERGE (a)-[:REL]-&gt;(b)` tanpa `MERGE` terpisah untuk `a` dan `b`</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>MERGE = operasi atomik 'cocokkan jika ada, buat jika belum'; Over-specification = menyertakan properti non-kunci di dalam pola `MERGE` sehingga perubahan nilai memicu pembuatan node baru.</p>
<h4>Rumus &amp; prosedur</h4><p>Pola `MERGE` aman untuk 2 node + relasi: `MERGE (a:User {id: $uid}) MERGE (b:Produk {id: $pid}) MERGE (a)-[r:LIHAT]-&gt;(b) ON CREATE SET r.pertama = datetime(), r.hitung = 1 ON MATCH SET r.hitung = r.hitung + 1`.</p>
<h4>Contoh &amp; latihan</h4><p>Kasus: Pengembang menulis `MERGE (u:User {id: 'U1', nama: 'Budi'})`. Ketika nama diubah menjadi `'Budi Santoso'`, `MERGE` gagal menemukan pasangan `{id:'U1', nama:'Budi Santoso'}` dan malah membuat node `:User` kedua dengan `id: 'U1'`. Solusinya adalah `MERGE (u:User {id: 'U1'}) SET u.nama = 'Budi Santoso'`. Uji pemahaman: Bagaimana mencegah race condition dua thread serentak melakukan `MERGE (u:User {id: 'U1'})`? -&gt; Wajib buat `CONSTRAINT FOR (u:User) REQUIRE u.id IS UNIQUE` agar Neo4j mengunci nilai kunci di indeks unik.</p>
<h4>Batas Cakupan</h4><p>Cakupan: Idempotensi `MERGE` di Cypher.</p>
<h4>Keterkaitan</h4><p>Terhubung langsung dengan Unique Constraints di Bab 8.</p>
<h4>Kesalahan umum</h4><p>Melakukan `MERGE (a:A {id:1})-[:R]-&gt;(b:B {id:2})` dalam satu klausa ketika `a` sudah ada tapi `r` belum ada—Neo4j akan membuat node `a` dan `b` baru secara penuh!</p>
  <p><strong>Sumber:</strong> Neo4j Cypher Manual (2024): Clauses - MERGE and Concurrency.</p>
</details>
<details>
<summary><h3>C. Pembaruan Properti dan Label dengan SET dan REMOVE</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu memodifikasi properti secara penuh, parsial (`+=`), bersyarat, serta menambah atau mencabut label pada node.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Perbedaan `SET n = $map` (menimpa seluruh properti) vs `SET n += $map` (menggabungkan/merge properti)</li>
<li>Menghapus properti dengan `REMOVE n.prop` atau `SET n.prop = null`</li>
<li>Menambah label dinamis `SET n:VIP` dan mencabutnya dengan `REMOVE n:VIP`</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Property Mutate (`+=`) = operator pembaruan parsial yang hanya mengubah kunci dalam map dan membiarkan properti lain utuh; `=` = penggantian total seluruh properti entitas.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk memperbarui hanya kolom yang berubah dari API tanpa menghapus properti lain di node: `MATCH (u:User {id: $id}) SET u += $patch_map, u.updatedAt = datetime()`.</p>
<h4>Contoh &amp; latihan</h4><p>Kasus: Layanan profil menerima payload `{'kota': 'Surabaya'}`. Memakai `SET u = $payload` menghapus `nama` dan `email` yang sudah ada di node `u`; menggantinya dengan `SET u += $payload` menjaga properti lama tetap utuh. Uji pemahaman: Bagaimana cara menyalin seluruh properti dari node `a` ke node `b` lalu menimpa tanggalnya? -&gt; `SET b = properties(a), b.copiedAt = datetime()`.</p>
<h4>Batas Cakupan</h4><p>Cakupan: Modifikasi entitas di Cypher.</p>
<h4>Keterkaitan</h4><p>Melengkapi siklus CRUD bersama Subbab A dan D.</p>
<h4>Kesalahan umum</h4><p>Salah memakai `SET n = $map` alih-alih `SET n += $map` sehingga data historis pada node hilang terhapus.</p>
  <p><strong>Sumber:</strong> Neo4j Cypher Manual (2024): Clauses - SET and REMOVE.</p>
</details>
<details>
<summary><h3>D. Penghapusan Aman: DELETE, DETACH DELETE, dan Batch Deletion</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu menghapus node, relasi, maupun subgraf besar tanpa melanggar integritas relasi menggantung atau memicu OutOfMemory.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Mengapa `DELETE n` gagal jika node `n` masih memiliki relasi terhubung</li>
<li>Penggunaan `DETACH DELETE n` untuk memutus seluruh relasi lalu menghapus node</li>
<li>Pola `CALL { ... } IN TRANSACTIONS` untuk menghapus jutaan node dengan aman</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Dangling Relationship = relasi yang kehilangan salah satu ujung nodenya (dilarang keras oleh model graf Neo4j); `DETACH DELETE` = penghapusan beruntun relasi diikuti node.</p>
<h4>Rumus &amp; prosedur</h4><p>Penghapusan skala besar aman: `MATCH (n:LogLama) WHERE n.waktu &lt; $batas CALL { WITH n DETACH DELETE n } IN TRANSACTIONS OF 10000 ROWS;`.</p>
<h4>Contoh &amp; latihan</h4><p>Kasus: Menghapus 2 juta node `:SesiKadaluarsa` memakai `MATCH (s:SesiKadaluarsa) DETACH DELETE s` langsung menumpuk jutaan lock di JVM Heap dan macet. Memecahnya per 10.000 baris via `IN TRANSACTIONS` menuntaskan penghapusan dalam 40 detik dengan heap datar. Uji pemahaman: Bagaimana cara menghapus *hanya* relasinya tanpa menghapus kedua nodenya? -&gt; `MATCH (a)-[r:TIPE]-&gt;(b) DELETE r`.</p>
<h4>Batas Cakupan</h4><p>Cakupan: Penghapusan data di Cypher 5.</p>
<h4>Keterkaitan</h4><p>Terhubung dengan manajemen memori transaksi (Bab 2E) dan batching (Bab 6).</p>
<h4>Kesalahan umum</h4><p>Menjalankan `MATCH (n) DETACH DELETE n` di basis data ber-jutaan node tanpa batching saat membersihkan lingkungan uji.</p>
  <p><strong>Sumber:</strong> Neo4j Cypher Manual (2024): Clauses - DELETE and DETACH DELETE.</p>
</details>
<details>
<summary><h3>E. Pemuatan Massal Efisien: UNWIND, Parameter List, dan Batching</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu memasukkan puluhan ribu baris data per detik melalui driver menggunakan parameter list dan klausa `UNWIND`.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Mengapa `UNWIND $batch AS row` jauh lebih cepat daripada ribuan kueri `CREATE` satu per satu</li>
<li>Kombinasi `UNWIND` dengan `MERGE` untuk upsert massal idempoten</li>
<li>Ukuran batch optimal (1.000–10.000 item per transaksi) untuk menyeimbangkan RTT jaringan dan lock</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>UNWIND = klausa Cypher untuk membongkar sebuah `LIST` menjadi baris-baris terpisah; Parameterized Batching = pengiriman array objek JSON sebagai satu parameter `$rows` dalam 1 round-trip.</p>
<h4>Rumus &amp; prosedur</h4><p>Throughput tulis batch: mengirim 5.000 baris dalam 1 `UNWIND` menghemat 4.999 round-trip jaringan dan 4.999 kompilasi rencana kueri.</p>
<h4>Contoh &amp; latihan</h4><p>Kasus: Pipeline Python mengirim 100.000 transaksi per menit ke Neo4j. Mengubah loop 1-baris-1-kueri menjadi chunk 2.000 item per panggilan `UNWIND $rows AS row MERGE ...` menaikkan laju ingest dari 800 baris/detik menjadi 35.000 baris/detik. Uji pemahaman: Mengapa ukuran batch `UNWIND` 500.000 baris sekaligus justru memperlambat tulis? -&gt; Karena memicu transaksi tunggal raksasa yang menahan terlalu banyak lock dan heap sebelum commit.</p>
<h4>Batas Cakupan</h4><p>Cakupan: Pola ingest via Cypher `UNWIND`; alat offline `neo4j-admin database import` dibahas di Bab 13.</p>
<h4>Keterkaitan</h4><p>Prasyarat untuk pola ETL/streaming di Bab 13 dan driver aplikasi di Bab 11.</p>
<h4>Kesalahan umum</h4><p>Menggabungkan nilai literal langsung ke dalam string Cypher dalam loop alih-alih memakai parameter `$batch` + `UNWIND`.</p>
  <p><strong>Sumber:</strong> Neo4j Cypher Manual (2024): Clauses - UNWIND and Bulk Ingestion Patterns.</p>
</details>
</details>

<details>
<summary><h2>Bab 6: Cypher Lanjutan: Subkueri, Kondisi, dan Prosedur Dinamis</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperdalam penguasaan Cypher modern melalui subkueri `CALL { ... }`, `UNION`, ekspresi kondisional `CASE`, `FOREACH`, serta pemanfaatan pustaka prosedur APOC yang esensial.</p>
<details>
<summary><h3>A. Subkueri Terkorelasikan (CALL { ... }) dan Isolasi Cakupan</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu menulis subkueri `CALL { ... }` untuk melakukan agregasi per-baris, pembatasan `LIMIT` per-grup, dan pemisahan transaksi.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Penerapan aturan `WITH` di awal blok `CALL { WITH x ... }` untuk mengimpor variabel luar</li>
<li>Menyelesaikan masalah klasik Top-K per grup memakai `CALL { ... ORDER BY ... LIMIT K }`</li>
<li>Perbedaan subkueri `CALL {}` biasa dengan subkueri `COUNT {}` dan `EXISTS {}`</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Correlated Subquery = subkueri yang dieksekusi sekali untuk setiap baris masukan dari kueri luar; Scope Isolation = variabel yang dibuat di dalam `CALL {}` tidak bocor keluar kecuali di-`RETURN`.</p>
<h4>Rumus &amp; prosedur</h4><p>Pola Top-3 Produk per Kategori: `MATCH (c:Kategori) CALL { WITH c MATCH (c)&lt;-[:DI_KATEGORI]-(p:Produk) RETURN p ORDER BY p.rating DESC LIMIT 3 } RETURN c.nama, p.nama`.</p>
<h4>Contoh &amp; latihan</h4><p>Kasus: Tanpa `CALL {}`, mengambil 3 transaksi terbaru untuk masing-masing dari 1.000 nasabah memaksa `collect(tx)[0..3]` memuat seluruh jutaan transaksi terlebih dahulu ke memori. Dengan `CALL {}`, `LIMIT 3` dieksekusi per nasabah dengan memori minimal. Uji pemahaman: Apa syarat agar subkueri `CALL {}` tidak membuang baris luar saat subkueri tidak menemukan kecocokan? -&gt; Gunakan `OPTIONAL MATCH` di dalam blok `CALL {}`.</p>
<h4>Batas Cakupan</h4><p>Cakupan: Subkueri Cypher 5.x.</p>
<h4>Keterkaitan</h4><p>Melanjutkan klausa `WITH` (Bab 4C) dan mendukung batch transaksi (Bab 5D).</p>
<h4>Kesalahan umum</h4><p>Menggunakan `LIMIT` di kueri luar dan berharap batas tersebut berlaku per grup entitas.</p>
  <p><strong>Sumber:</strong> Neo4j Cypher Manual (2024): Subqueries - CALL { ... }.</p>
</details>
<details>
<summary><h3>B. Ekspresi Kondisional CASE, COALESCE, dan Pengendalian Alur FOREACH</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu menulis logika percabangan nilai dengan `CASE`, menangani nilai hilang lewat `COALESCE`, dan melakukan mutasi bersyarat memakai `FOREACH`.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Bentuk simple `CASE x WHEN val ...` vs searched `CASE WHEN kondisi ...`</li>
<li>Pemanfaatan `coalesce(a, b, default)` untuk nilai fallback aman</li>
<li>Trik `FOREACH (_ IN CASE WHEN cond THEN [1] ELSE [] END | SET ...)` untuk mutasi bersyarat tanpa `CALL {}`</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>COALESCE = fungsi yang mengembalikan ekspresi non-null pertama dari daftar argumennya; FOREACH = klausa iterasi khusus mutasi (`CREATE`, `MERGE`, `SET`, `DELETE`) di atas list.</p>
<h4>Rumus &amp; prosedur</h4><p>Pola akumulasi aman saat nilai awal mungkin `null`: `SET n.skor = coalesce(n.skor, 0) + 10`.</p>
<h4>Contoh &amp; latihan</h4><p>Kasus: Dalam satu pipeline ingest, status pesanan baru diubah menjadi `'PRIORITAS'` hanya jika `total &gt; 5.000.000`. Memakai `FOREACH (_ IN CASE WHEN row.total &gt; 5000000 THEN [1] ELSE [] END | SET o:Prioritas)` mengeksekusi pelabelan tanpa memecah alur `MATCH`. Uji pemahaman: Bolehkah meletakkan klausa `MATCH` atau `RETURN` di dalam `FOREACH`? -&gt; Tidak boleh; `FOREACH` hanya menerima perintah tulis/mutasi (`CREATE`, `MERGE`, `SET`, `REMOVE`, `DELETE`).</p>
<h4>Batas Cakupan</h4><p>Cakupan: Kontrol alur deklaratif di Cypher.</p>
<h4>Keterkaitan</h4><p>Bermanfaat untuk skrip ETL bersih di Bab 13.</p>
<h4>Kesalahan umum</h4><p>Menulis `SET n.poin = n.poin + 1` ketika `n.poin` belum ada (`null`), yang menghasilkan `null` kembali.</p>
  <p><strong>Sumber:</strong> Neo4j Cypher Manual (2024): Expressions - CASE and Clauses - FOREACH.</p>
</details>
<details>
<summary><h3>C. Penggabungan Hasil dengan UNION, UNION ALL, dan Subkueri Pasca-Proses</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu menggabungkan beberapa jalur pencocokan heterogen memakai `UNION` lalu mengurutkan atau mengagregasi hasil gabungannya.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Perbedaan `UNION` (deduplikasi baris) vs `UNION ALL` (menggabungkan langsung tanpa biaya deduplikasi)</li>
<li>Aturan kesamaan nama dan jumlah kolom antar-cabang `UNION`</li>
<li>Membungkus `UNION` di dalam `CALL { ... }` agar hasil gabungan dapat di-`ORDER BY` dan di-agregasi bersama</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>UNION ALL = penggabungan dua set hasil tanpa menghapus duplikat (O(1) memori ekstra); Post-Union Processing = pembungkusan `CALL { MATCH ... UNION ALL MATCH ... } RETURN ... ORDER BY ...`.</p>
<h4>Rumus &amp; prosedur</h4><p>Selalu pilih `UNION ALL` jika kedua cabang dijamin saling lepas (disjoint), karena `UNION` biasa memaksa hash/sort seluruh hasil untuk deduplikasi.</p>
<h4>Contoh &amp; latihan</h4><p>Kasus: Mencari aktivitas pengguna baik sebagai pengirim (`:MENGIRIM`) maupun penerima (`:MENERIMA`) lalu mengurutkan 20 aktivitas terbaru secara gabungan: bungkus kedua cabang `UNION ALL` di dalam `CALL { ... }` lalu terapkan `ORDER BY waktu DESC LIMIT 20` di luar. Uji pemahaman: Mengapa `UNION` gagal jika cabang pertama me-`RETURN u.nama AS nama` dan cabang kedua me-`RETURN p.judul AS judul`? -&gt; Karena seluruh cabang `UNION` wajib memiliki nama alias kolom yang identik.</p>
<h4>Batas Cakupan</h4><p>Cakupan: Operator himpunan `UNION` di Cypher 5.</p>
<h4>Keterkaitan</h4><p>Melengkapi teknik subkueri pada Subbab A.</p>
<h4>Kesalahan umum</h4><p>Memakai `UNION` biasa secara default pada jutaan baris tanpa menyadari overhead deduplikasi yang besar.</p>
  <p><strong>Sumber:</strong> Neo4j Cypher Manual (2024): Clauses - UNION.</p>
</details>
<details>
<summary><h3>D. Ekosistem APOC Core: Prosedur Dinamis, Refactoring, dan Batching</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu memanfaatkan prosedur `apoc.*` resmi untuk tugas yang melampaui sintaks Cypher murni seperti label/tipe relasi dinamis dan iterasi paralel.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Instalasi dan konfigurasi `apoc.conf` pada Neo4j 5.x (pemisahan APOC Core vs Extended)</li>
<li>Eksekusi massal aman dengan `apoc.periodic.iterate`</li>
<li>Pembuatan relasi bertipe dinamis (`apoc.create.relationship`) dan pelabelan dinamis (`apoc.create.addLabels`)</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>APOC = Awesome Procedures on Cypher (pustaka prosedur resmi Neo4j); `apoc.periodic.iterate` = eksekutor batch dua-langkah (kueri pembaca + kueri mutasi) dengan dukungan `parallel: true`.</p>
<h4>Rumus &amp; prosedur</h4><p>Pola mutasi jutaan data dengan APOC: `CALL apoc.periodic.iterate('MATCH (n:Lama) RETURN n', 'SET n:Baru REMOVE n:Lama', {batchSize: 5000, parallel: false})`.</p>
<h4>Contoh &amp; latihan</h4><p>Kasus: Data CSV memiliki kolom `jenis_hubungan` yang nilainya bervariasi (`'ANAK'`, `'PASANGAN'`, `'REKAN'`). Karena Cypher standar tidak mengizinkan tipe relasi berupa parameter `[:$tipe]`, `CALL apoc.create.relationship(a, row.jenis_hubungan, {}, b)` menyelesaikan masalah dengan bersih. Uji pemahaman: Kapan `parallel: true` pada `apoc.periodic.iterate` aman dipakai? -&gt; Hanya ketika batch-batch tersebut memodifikasi node yang saling terpisah sehingga tidak memicu deadlock lock relasi pada node bersama.</p>
<h4>Batas Cakupan</h4><p>Cakupan: APOC Core pada Neo4j 5.x; prosedur APOC path expander dibahas di Bab 7.</p>
<h4>Keterkaitan</h4><p>Digunakan luas pada pipeline ETL Bab 13 dan refactoring Bab 3E.</p>
<h4>Kesalahan umum</h4><p>Mengaktifkan `parallel: true` saat menghubungkan banyak node ke satu supernode yang sama, yang langsung memicu deadlock massal.</p>
  <p><strong>Sumber:</strong> Neo4j APOC Documentation (2024): APOC Core Overview and Periodic Execution.</p>
</details>
<details>
<summary><h3>E. Fungsi Kustom (UDF) dan Prosedur Java di Neo4j</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu memahami kapan kueri kompleks lebih baik dikapsulasi menjadi User-Defined Function atau Procedure Java di sisi server.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Perbedaan UDF (`@UserFunction`, dipanggil di ekspresi) dan Procedure (`@Procedure`, dipanggil via `CALL`)</li>
<li>Keuntungan akses langsung ke Traversal API Java untuk logika graf super-ketat</li>
<li>Dampak pemeliharaan, keamanan sandbox (`dbms.security.procedures.unrestricted`), dan upgrade versi</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>UDF = fungsi skalar kustom yang dipanggil di dalam `RETURN`/`WHERE`; Stored Procedure = modul Java terkompilasi (.jar di folder `plugins/`) yang dapat mengakses Neo4j GraphDatabaseService API.</p>
<h4>Rumus &amp; prosedur</h4><p>Aturan pakai: gunakan Cypher/QPP terlebih dahulu; buat prosedur Java hanya jika traversal membutuhkan state khusus atau performa mikrodetik yang tidak bisa dicapai Cypher/GDS.</p>
<h4>Contoh &amp; latihan</h4><p>Kasus: Perusahaan telekomunikasi menulis prosedur Java kecil di `plugins/` untuk validasi topologi cincin serat optik menggunakan Traversal Framework berkecepatan jutaan hop/detik. Uji pemahaman: Mengapa prosedur kustom harus dites ulang setiap kali melakukan upgrade minor/mayor Neo4j? -&gt; Karena API internal Java (`GraphDatabaseService`) dapat berubah antar versi mayor sehingga berkas `.jar` perlu dikompilasi ulang.</p>
<h4>Batas Cakupan</h4><p>Cakupan: Arsitektur ekstensi server Neo4j; pemrograman Java detail berada di luar cakupan.</p>
<h4>Keterkaitan</h4><p>Menghubungkan kemampuan Cypher dengan arsitektur internal Bab 2.</p>
<h4>Kesalahan umum</h4><p>Menaruh logika bisnis aplikasi umum ke dalam prosedur Java server sehingga database menjadi sulit di-deploy dan di-scale.</p>
  <p><strong>Sumber:</strong> Neo4j Java Reference (2024): Extending Neo4j with User-Defined Functions and Procedures.</p>
</details>
</details>

<details>
<summary><h2>Bab 7: Traversal Graf, Path Finding, dan Ekspansi Jalur</h2></summary>
<p><strong>Catatan:</strong> Bab ini fokus pada teknik penelusuran jalur graf secara terarah, mulai dari traversal Cypher dan `apoc.path`, pengenalan Neo4j Traversal API, hingga penggunaan algoritma shortest path dan keterhubungan sebelum masuk ke GDS penuh.</p>
<details>
<summary><h3>A. Strategi Pencarian: Breadth-First Search (BFS) vs Depth-First Search (DFS)</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu memprediksi perilaku memori dan waktu eksekusi antara BFS dan DFS saat mencari jalur atau tetangga pada graf berskala besar.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Mekanisme BFS (ekspansi lapis demi lapis, menjamin jumlah hop minimum, memori antrean O(d^k))</li>
<li>Mekanisme DFS (menyelam sedalam mungkin, memori tumpukan O(k), rentan terjebak cabang dalam)</li>
<li>Bidirectional BFS yang digunakan oleh `shortestPath()` bawaan Cypher</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>BFS = Breadth-First Search; DFS = Depth-First Search; Bidirectional BFS = pencarian serentak dari node sumber dan node target yang bertemu di tengah.</p>
<h4>Rumus &amp; prosedur</h4><p>Penghematan Bidirectional BFS untuk jarak L dengan derajat d: pencarian satu arah mengunjungi ~d^L node, sedangkan dua arah hanya mengunjungi ~2 * d^(L/2) node.</p>
<h4>Contoh &amp; latihan</h4><p>Kasus: Mencari jarak terpendek 6-hop pada graf berderajat rata-rata 20. Satu arah memindai hingga 20^6 = 64.000.000 node, sedangkan Bidirectional BFS cukup memindai 2 * 20^3 = 16.000 node (4.000x lebih hemat). Uji pemahaman: Algoritma mana yang menjamin menemukan jalur dengan jumlah hop paling sedikit pada graf tak berbobot? -&gt; Breadth-First Search (BFS).</p>
<h4>Batas Cakupan</h4><p>Cakupan: Strategi traversal fundamental di graf.</p>
<h4>Keterkaitan</h4><p>Menjadi dasar APOC Path Expander (Subbab B) dan GDS Path Finding (Bab 12).</p>
<h4>Kesalahan umum</h4><p>Mengira `MATCH (a)-[*1..6]-(b)` tanpa `shortestPath()` otomatis berhenti setelah menemukan jalur pertama.</p>
  <p><strong>Sumber:</strong> Needham, M., &amp; Hodler, A. E. (2019). Graph Algorithms: Practical Examples in Apache Spark and Neo4j (Bab 2 &amp; 5). O'Reilly Media.</p>
</details>
<details>
<summary><h3>B. APOC Path Expander: Kontrol Keunikan dan Traversal Terarah</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu menggunakan `apoc.path.expandConfig` dan `apoc.path.subgraphNodes` untuk mengatur mode keunikan (`NODE_GLOBAL` vs `RELATIONSHIP_PATH`) secara presisi.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Keterbatasan `uniqueness` bawaan Cypher (RELATIONSHIP_PATH) yang dapat mengunjungi node yang sama berkali-kali</li>
<li>Mode `NODE_GLOBAL` pada `apoc.path` untuk menjangkau setiap node tepat sekali seperti BFS murni</li>
<li>Filter label blacklist (`-Label`), whitelist (`+Label`), dan terminator (`/Label`)</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>NODE_GLOBAL = aturan keunikan traversal di mana setiap node hanya dikunjungi sekali sepanjang seluruh eksekusi (mencegah ledakan kombinasi jalur pada graf padat); Label Filter = sintaks ringkas pengendali ekspansi APOC.</p>
<h4>Rumus &amp; prosedur</h4><p>Contoh filter APOC: `labelFilter: '+Transaksi|/RekeningBeku'` artinya hanya melintasi node `:Transaksi` dan berhenti segera setelah menyentuh `:RekeningBeku`.</p>
<h4>Contoh &amp; latihan</h4><p>Kasus: Pada graf transaksi padat dengan banyak siklus segitiga, `MATCH (a)-[*1..4]-&gt;(b)` memakan waktu 12 detik karena mengulang node lewat jalur berbeda. Memakai `apoc.path.subgraphNodes(a, {maxLevel: 4, uniqueness: 'NODE_GLOBAL'})` memangkas waktu menjadi 18 ms. Uji pemahaman: Kapan mode `NODE_GLOBAL` tidak boleh dipakai? -&gt; Saat kueri memang bertujuan menghitung seluruh rute berbeda antara dua titik, bukan sekadar daftar node terjangkau.</p>
<h4>Batas Cakupan</h4><p>Cakupan: Prosedur ekspansi jalur APOC Core.</p>
<h4>Keterkaitan</h4><p>Menjembatani Cypher dasar (Bab 4D) dengan analisis jejaring Bab 12.</p>
<h4>Kesalahan umum</h4><p>Memakai `MATCH` berpanjang variabel pada graf penuh siklus segitiga untuk sekadar mencari daftar node tetangga dalam radius N.</p>
  <p><strong>Sumber:</strong> Neo4j APOC Documentation (2024): Path Expander Procedures (apoc.path).</p>
</details>
<details>
<summary><h3>C. Pencarian Jalur Terpendek Tak Berbobot vs Berbobot</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu memilih antara `shortestPath()` bawaan Cypher (tak berbobot) dengan algoritma berbobot seperti Dijkstra dan A*.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Penggunaan `shortestPath` dan `allShortestPaths` untuk jumlah hop minimum</li>
<li>Mengapa `shortestPath` tidak memperhitungkan properti bobot seperti jarak km atau biaya</li>
<li>Penerapan Dijkstra dan A* pada graf berbobot positif melalui Neo4j GDS</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Unweighted Shortest Path = jalur dengan jumlah sisi (hop) paling sedikit; Weighted Shortest Path = jalur dengan jumlah total properti bobot sisi paling kecil.</p>
<h4>Rumus &amp; prosedur</h4><p>Kompleksitas Dijkstra dengan binary heap: O((|E| + |V|) log |V|), sedangkan A* menambahkan fungsi heuristik h(n) (misal jarak garis lurus koordinat) untuk memangkas ruang pencarian.</p>
<h4>Contoh &amp; latihan</h4><p>Kasus: Rute penerbangan dari Jakarta ke Medan melalui Singapura (2 hop, 1.900 km) vs melalui Surabaya dan Makassar (3 hop, 4.100 km). Jika bobotnya jumlah tiket/harga, jalur 2 hop bisa lebih mahal daripada 3 hop promo; kasus berbobot wajib memakai Dijkstra GDS, bukan `shortestPath()` Cypher. Uji pemahaman: Dapatkah algoritma Dijkstra dipakai jika ada relasi dengan bobot negatif? -&gt; Tidak; Dijkstra mensyaratkan seluruh bobot relasi &gt;= 0.</p>
<h4>Batas Cakupan</h4><p>Cakupan: Pemahaman konsep jalur berbobot vs tak berbobot; sintaks eksekusi GDS dibahas di Bab 12.</p>
<h4>Keterkaitan</h4><p>Terhubung langsung dengan properti spasial (Bab 4E) dan Bab 12 (GDS).</p>
<h4>Kesalahan umum</h4><p>Menggunakan `shortestPath()` Cypher lalu mengurutkan hasilnya dengan `reduce(s=0, r IN relationships(p) | s + r.jarak)` dengan anggapan jalur tersedikit hop pasti terpendek jaraknya.</p>
  <p><strong>Sumber:</strong> Needham, M., &amp; Hodler, A. E. (2019). Graph Algorithms (Bab 5: Pathfinding and Graph Search). O'Reilly Media.</p>
</details>
<details>
<summary><h3>D. Deteksi Siklus, Komponen Terhubung, dan Penelusuran Lineage</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu merancang kueri untuk mendeteksi siklus tertutup (seperti pencucian uang berputar), akar ketergantungan, dan analisis dampak (*impact analysis*).</p>
<h4>Poin bahasan</h4>
<ul>
<li>Pola deteksi siklus tertutup `(a)-[:TRANSFER*2..6]-&gt;(a)` dan eliminasi duplikat rotasi</li>
<li>Penelusuran hulu (upstream) dan hilir (downstream) pada graf dependensi atau data lineage</li>
<li>Identifikasi simpul jembatan dan node yatim (orphan nodes)</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Cycle Detection = pencarian jalur berarah yang kembali ke node asal; Data Lineage = graf ketergantungan asal-usul dan transformasi tabel/kolom data.</p>
<h4>Rumus &amp; prosedur</h4><p>Menghindari pelaporan siklus yang sama berkali-kali dari setiap titik rotasi: tambahkan syarat `WHERE id(a) = min([x IN nodes(p) | id(x)])` agar setiap siklus hanya dilaporkan dari node ber-ID terkecilnya.</p>
<h4>Contoh &amp; latihan</h4><p>Kasus: Tim tata kelola data memodelkan pipeline ETL sebagai `(:TabelSumber)-[:DIOLAH_KE]-&gt;(:TabelTujuan)`. Saat kolom di sumber berubah, kueri `MATCH (s:Tabel {nama:'raw_tx'})-[:DIOLAH_KE*1..10]-&gt;(dampak) RETURN DISTINCT dampak.nama` langsung menemukan 42 dasbor terdampak dalam 5 ms. Uji pemahaman: Bagaimana menemukan node yatim yang tidak memiliki relasi sama sekali? -&gt; `MATCH (n) WHERE NOT (n)--() RETURN n` (atau `WHERE COUNT { (n)--() } = 0` di Cypher 5).</p>
<h4>Batas Cakupan</h4><p>Cakupan: Pola analisis struktural langsung di Cypher.</p>
<h4>Keterkaitan</h4><p>Menjadi pola inti studi kasus fraud (Bab 19A) dan tata kelola data.</p>
<h4>Kesalahan umum</h4><p>Melaporkan siklus 4-node sebagai 4 baris duplikat karena tidak menormalkan titik awal siklus.</p>
  <p><strong>Sumber:</strong> Neo4j Developer Guides (2024): Graph Patterns for Lineage and Fraud Detection.</p>
</details>
<details>
<summary><h3>E. Pembatasan Traversal dan Pengendalian Ledakan Jalur</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu mencegah ledakan kombinatorial saat menelusuri graf skala besar dengan teknik *pruning* dini dan pemisahan kueri.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Mengapa graf berderajat tinggi meledak secara eksponensial pada kedalaman &gt;= 4</li>
<li>Teknik pruning dini: meletakkan kondisi relasi terketat di hop awal atau di dalam QPP</li>
<li>Mengatur arah traversal dimulai dari node dengan derajat lebih kecil</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Combinatorial Explosion = pertumbuhan jumlah jalur kandidat sebesar O(d^L) saat kedalaman L bertambah; Pruning = pemangkasan cabang pencarian sedini mungkin sebelum ekspansi lanjut.</p>
<h4>Rumus &amp; prosedur</h4><p>Jika node A memiliki 5.000 relasi dan node B hanya memiliki 3 relasi, memulai `MATCH` dari B menuju A mengurangi ruang pencarian awal sebesar ~1.666x.</p>
<h4>Contoh &amp; latihan</h4><p>Kasus: Kueri mencari kesamaan antara `:Pelanggan` (10 juta node, rata-rata 5 transaksi) dan `:Kategori` (20 node, masing-masing 2 juta transaksi). Memulai dari `:Pelanggan` spesifik dan naik ke `:Kategori` jauh lebih cepat daripada mulai dari `:Kategori`. Uji pemahaman: Alat apa di Neo4j untuk melihat apakah perencana kueri memulai traversal dari sisi yang tepat? -&gt; Gunakan `EXPLAIN` atau `PROFILE` untuk memeriksa jumlah `Estimated Rows` dan `DbHits` di tiap operator.</p>
<h4>Batas Cakupan</h4><p>Cakupan: Teknik pencegahan bottleneck traversal.</p>
<h4>Keterkaitan</h4><p>Prasyarat langsung untuk optimasi kueri dan profiling di Bab 9.</p>
<h4>Kesalahan umum</h4><p>Memulai pola `MATCH` dari node label ber-kardinalitas sangat rendah (seperti `:Negara`) menuju node spesifik alih-alih sebaliknya.</p>
  <p><strong>Sumber:</strong> Neo4j Cypher Manual (2024): Query Tuning and Execution Plans.</p>
</details>
</details>

<details>
<summary><h2>Bab 8: Indeks, Constraints, dan Integritas Skema di Neo4j 5.x</h2></summary>
<p><strong>Catatan:</strong> Bab ini menjelaskan cara kerja seluruh jenis indeks pada Neo4j 5.x (Range, Text, Point, Full-Text, dan Vector Index) serta peran Constraints dalam menjaga keunikan dan kelengkapan data.</p>
<details>
<summary><h3>A. Range Index dan Text Index untuk Pencarian Anchor Node</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu memilih dan membuat Range Index serta Text Index yang tepat agar pencarian titik awal (`MATCH`) tidak memicu pemindaian seluruh label (*NodeByLabelScan*).</p>
<h4>Poin bahasan</h4>
<ul>
<li>Pergeseran dari B-Tree lama (Neo4j 4.x) ke Range Index dan Text Index khusus di Neo4j 5.x</li>
<li>Kapan Range Index aktif (`=`, `IN`, `&lt;`, `&gt;`, `STARTS WITH`, `IS NOT NULL`) vs Text Index (`CONTAINS`, `ENDS WITH`)</li>
<li>Indeks komposit `CREATE INDEX FOR (n:Label) ON (n.prop1, n.prop2)` untuk filter multi-atribut</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Anchor Node = node titik awal traversal yang ditemukan via indeks; Range Index = indeks terurut serbaguna di Neo4j 5; Text Index = indeks khusus yang dioptimalkan untuk pencocokan substring `CONTAINS`/`ENDS WITH`.</p>
<h4>Rumus &amp; prosedur</h4><p>Sintaks Neo4j 5.x: `CREATE INDEX idx_user_email IF NOT EXISTS FOR (u:User) ON (u.email);` dan `CREATE TEXT INDEX idx_produk_nama FOR (p:Produk) ON (p.nama);`.</p>
<h4>Contoh &amp; latihan</h4><p>Kasus: Kueri `MATCH (p:Produk) WHERE p.nama CONTAINS 'Kopi' RETURN p` sebelumnya melakukan `NodeByLabelScan` pada 2 juta node (450 ms). Setelah menambahkan `TEXT INDEX` pada `p.nama`, Neo4j memakai `NodeIndexContainsScan` dan memangkas waktu menjadi 12 ms. Uji pemahaman: Apakah Range Index bisa mempercepat kueri `WHERE p.nama CONTAINS 'Kopi'`? -&gt; Tidak efektif; Range Index hanya mempercepat `STARTS WITH` (awalan), bukan `CONTAINS` atau `ENDS WITH`.</p>
<h4>Batas Cakupan</h4><p>Cakupan: Range Index dan Text Index Neo4j 5.x.</p>
<h4>Keterkaitan</h4><p>Prasyarat performa titik awal traversal Bab 1C dan profiling Bab 9.</p>
<h4>Kesalahan umum</h4><p>Membuat indeks pada setiap properti semua node secara berlebihan, yang memperlambat setiap operasi tulis dan memperbesar penggunaan disk.</p>
  <p><strong>Sumber:</strong> Neo4j Cypher Manual (2024): Indexes for Search Performance (Range &amp; Text).</p>
</details>
<details>
<summary><h3>B. Point Index untuk Kueri Geospasial dan Koordinat</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu mengindeks koordinat geografis (`WGS-84`) atau Kartesian memakai Point Index untuk pencarian radius jarak dan kotak pembatas (*bounding box*).</p>
<h4>Poin bahasan</h4>
<ul>
<li>Pembuatan `POINT INDEX` pada properti bertipe `point`</li>
<li>Fungsi spasial `point.distance(a.lokasi, $pusat) &lt; $radius_meter` dan `point.withinBBox`</li>
<li>Mengapa properti koordinat yang disimpan sebagai dua float terpisah (`lat`, `lon`) tidak memakai Point Index</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Point Index = indeks spasial khusus (berbasis space-filling curve) di Neo4j 5.x untuk mempercepat pencarian kedekatan 2D/3D; WGS-84 = sistem koordinat lintang-bujur bumi standar GPS.</p>
<h4>Rumus &amp; prosedur</h4><p>Definisi indeks spasial: `CREATE POINT INDEX idx_toko_lokasi FOR (t:Toko) ON (t.koordinat);` untuk mempercepat pencarian seluruh toko dalam radius 5 km dari lokasi kurir.</p>
<h4>Contoh &amp; latihan</h4><p>Kasus: Aplikasi antar-makanan mencari restoran dalam radius 3.000 meter dari pelanggan lalu menelusuri menu populer di restoran tersebut dalam satu kueri graf. Point Index menyaring dari 500.000 restoran menjadi 45 kandidat dalam 2 ms. Uji pemahaman: Mengapa `point.distance` pada koordinat `WGS-84` mengembalikan satuan meter sedangkan pada `Cartesian` mengembalikan satuan unit datar? -&gt; Karena sistem referensi koordinat WGS-84 menghitung jarak geodesik di permukaan bumi.</p>
<h4>Batas Cakupan</h4><p>Cakupan: Indeks spasial bawaan Neo4j 5.x.</p>
<h4>Keterkaitan</h4><p>Melengkapi tipe data spasial di Bab 4E.</p>
<h4>Kesalahan umum</h4><p>Menyimpan `lat` dan `lon` sebagai dua angka `float` terpisah lalu menghitung rumus Haversine manual di `WHERE` yang memicu scan penuh.</p>
  <p><strong>Sumber:</strong> Neo4j Cypher Manual (2024): Point Indexes and Spatial Functions.</p>
</details>
<details>
<summary><h3>C. Full-Text Index (Berbasis Apache Lucene) di Dalam Neo4j</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu menggunakan Full-Text Index untuk pencarian kata kunci teks alami, stemming, pencarian fuzzy, dan pengurutan skor relevansi langsung di graf.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Perbedaan Full-Text Index (tokenisasi kata &amp; skor Lucene) vs Text Index (`CONTAINS` eksak)</li>
<li>Pembuatan indeks lintas banyak label dan banyak properti sekaligus</li>
<li>Pemanggilan `CALL db.index.fulltext.queryNodes('nama_idx', 'kata~') YIELD node, score`</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Full-Text Index = indeks terbalik (inverted index) bertenaga Apache Lucene yang tertanam di Neo4j untuk pencarian teks bebas; Analyzer = komponen pemecah kalimat menjadi token kata dasar.</p>
<h4>Rumus &amp; prosedur</h4><p>Sintaks pembuatan lintas label: `CREATE FULLTEXT INDEX idx_pencarian FOR (n:Artikel|Buku) ON EACH [n.judul, n.ringkasan] OPTIONS {indexConfig: {'fulltext.analyzer': 'indonesian'}};`.</p>
<h4>Contoh &amp; latihan</h4><p>Kasus: Portal pengetahuan mengindeks judul dan abstrak makalah dengan analyzer bahasa Indonesia, memungkinkan pencarian `CALL db.index.fulltext.queryNodes('idx_pencarian', 'graf~ AND transaksi')` dengan toleransi salah ketik (`~`) lalu langsung menelusuri penulis dan sitasinya di graf. Uji pemahaman: Kapan kebutuhan pencarian teks penuh sebaiknya dipisah ke Elasticsearch (Buku 11) daripada memakai Full-Text Index bawaan Neo4j? -&gt; Saat butuh agregasi facet kompleks, jutaan dokumen log teks besar, atau klaster pencarian terdistribusi masif.</p>
<h4>Batas Cakupan</h4><p>Cakupan: Full-Text Index internal Neo4j 5.x; mesin pencari khusus dibahas di Buku 11 (Elasticsearch).</p>
<h4>Keterkaitan</h4><p>Menjaga batas domain jelas antara Neo4j dan Buku 11.</p>
<h4>Kesalahan umum</h4><p>Memakai `WHERE n.deskripsi CONTAINS 'kata'` pada teks panjang ber-jutaan node tanpa Full-Text Index.</p>
  <p><strong>Sumber:</strong> Neo4j Cypher Manual (2024): Full-Text Search Indexes.</p>
</details>
<details>
<summary><h3>D. Vector Index di Neo4j 5.x untuk Pencarian Semantik dan GraphRAG</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu membuat Vector Index berbasis HNSW di dalam Neo4j 5.x untuk menggabungkan kemiripan semantik vektor dengan traversal pengetahuan graf.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Pembuatan `VECTOR INDEX` dengan penentuan dimensi dan fungsi kesamaan (`cosine` / `euclidean`)</li>
<li>Prosedur `CALL db.index.vector.queryNodes('idx_vec', 5, $embedding)`</li>
<li>Pola hibrida GraphRAG: temukan simpul awal via kemiripan vektor lalu perluas konteks 1-2 hop di graf</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Vector Index = indeks tetangga terdekat perkiraan (HNSW) di Neo4j 5.11+ untuk properti array float; GraphRAG = arsitektur Retrieval-Augmented Generation yang memadukan pencarian vektor dan struktur graf.</p>
<h4>Rumus &amp; prosedur</h4><p>Sintaks Neo4j 5.x: `CREATE VECTOR INDEX idx_dok_vec FOR (d:Dokumen) ON (d.embedding) OPTIONS {indexConfig: {`vector.dimensions`: 768, `vector.similarity_function`: 'cosine'}};`.</p>
<h4>Contoh &amp; latihan</h4><p>Kasus: Asisten hukum internal mencari 5 pasal paling mirip secara semantik dengan pertanyaan pengguna via `db.index.vector.queryNodes`, lalu menelusuri relasi `[:MENGUBAH]` dan `[:MERUJUK_KE]` di Neo4j untuk menarik pasal terkait yang tidak mirip kata-katanya. Uji pemahaman: Apa batas peran Vector Index di Neo4j dibanding Vector Database khusus (Buku 12)? -&gt; Vector Index Neo4j ideal ketika vektor melekat langsung pada entitas graf untuk traversal konteks, sedangkan puluhan/ratusan juta vektor murni dengan filtering kompleks lebih cocok di Vector DB khusus (Buku 12).</p>
<h4>Batas Cakupan</h4><p>Cakupan: Vector Index bawaan Neo4j 5.x; arsitektur Vector DB khusus &amp; pipeline RAG penuh dibahas di Buku 12.</p>
<h4>Keterkaitan</h4><p>Menghubungkan fitur AI Neo4j 5.x dengan Bab 16 (Knowledge Graph) dan batas Buku 12.</p>
<h4>Kesalahan umum</h4><p>Memasukkan vektor berdimensi tidak seragam atau dimensi tidak cocok dengan konfigurasi indeks, yang ditolak saat penyimpanan.</p>
  <p><strong>Sumber:</strong> Neo4j Cypher Manual (2024): Vector Indexes and Similarity Search.</p>
</details>
<details>
<summary><h3>E. Constraints: Uniqueness, Node Key, Existence, dan Type Constraints</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu menegakkan integritas data tingkat basis data di Neo4j menggunakan seluruh jenis Constraints termasuk Type Constraints baru di Neo4j 5.x.</p>
<h4>Poin bahasan</h4>
<ul>
<li>`UNIQUE` constraint (otomatis membuat backing Range Index) dan `NODE KEY` (unik + wajib tidak null)</li>
<li>Property Existence constraint (`IS NOT NULL`) pada Node dan Relationship</li>
<li>Property Type constraint (`IS :: INTEGER`, `IS :: STRING`) yang hadir di Neo4j 5.9+</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>NODE KEY = constraint gabungan yang menjamin properti kunci ada (`IS NOT NULL`) dan unik di seluruh node berlabel tertentu; Type Constraint = penegakan tipe data statis pada properti.</p>
<h4>Rumus &amp; prosedur</h4><p>Sintaks Neo4j 5.x: `CREATE CONSTRAINT uniq_nasabah FOR (n:Nasabah) REQUIRE n.nik IS UNIQUE;` dan `CREATE CONSTRAINT tipe_saldo FOR (a:Akun) REQUIRE a.saldo IS :: FLOAT;`.</p>
<h4>Contoh &amp; latihan</h4><p>Kasus: Tim mengaktifkan `REQUIRE n.id IS NODE KEY` pada seluruh entitas inti dan `REQUIRE r.waktu IS NOT NULL` pada relasi `:TRANSFER`. Setiap bug aplikasi yang mengirim `id: null` atau tipe string pada angka langsung ditolak di level transaksi ACID. Uji pemahaman: Apakah `UNIQUE` constraint dapat dibuat di Neo4j Community Edition, atau ada pembatasan edisi? -&gt; `UNIQUE` constraint tersedia di Community dan Enterprise Edition, sedangkan `NODE KEY`, `EXISTS`, dan `TYPE` constraints adalah fitur Enterprise Edition.</p>
<h4>Batas Cakupan</h4><p>Cakupan: Constraints Neo4j 5.x (Community vs Enterprise).</p>
<h4>Keterkaitan</h4><p>Menjadi syarat mutlak agar `MERGE` di Bab 5B berjalan aman tanpa duplikasi.</p>
<h4>Kesalahan umum</h4><p>Membuat indeks manual terlebih dahulu lalu mencoba membuat `UNIQUE` constraint pada properti yang sama tanpa menghapus indeks lama (memicu konflik).</p>
  <p><strong>Sumber:</strong> Neo4j Cypher Manual (2024): Constraints and Data Integrity.</p>
</details>
<details>
<summary><h3>F. Optimasi Kueri Lanjutan: Parameterisasi, Plan Caching, dan Menghindari Eager</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu mencegah kompilasi ulang kueri berulang melalui parameterisasi penuh dan mengenali operator `Eager` yang menghabiskan heap memori.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Mekanisme Query Plan Cache di Neo4j dan dampak literal hardcoded terhadap cache miss</li>
<li>Mengenali operator `Eager` pada `PROFILE` yang memblokir streaming eksekusi baris demi baris</li>
<li>Teknik memisahkan pembacaan dan penulisan (`CALL { ... } IN TRANSACTIONS`) untuk menghindari `Eager`</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Query Plan Cache = penyimpanan rencana eksekusi terkompilasi agar kueri berpola sama tidak dikompilasi ulang; Eager Operator = operator pipeline yang memaksa seluruh baris intermediate dimaterialisasi di memori sebelum langkah berikutnya berjalan.</p>
<h4>Rumus &amp; prosedur</h4><p>Selalu ganti literal seperti `WHERE u.id = 'U101'` dengan parameter `$userId`; pisahkan `MATCH` baca dan `SET`/`CREATE` tulis yang menyentuh label sama ke dalam transaksi terpisah atau `CALL { ... } IN TRANSACTIONS`.</p>
<h4>Contoh &amp; latihan</h4><p>Kasus: Aplikasi API mengalami lonjakan CPU 90% karena mengirim 5.000 kueri Cypher per detik dengan nilai ID tertanam langsung sebagai string literal, menyebabkan Query Plan Cache penuh dan memicu kompilasi ulang terus-menerus. Setelah diubah menjadi parameter `$id`, CPU turun ke 18%. Uji pemahaman: Mengapa operator `Eager` berbahaya pada kueri migrasi 10 juta node? -&gt; Karena ia menahan seluruh 10 juta baris di heap JVM sebelum menulis satu baris pun, berisiko memicu `OutOfMemoryError`.</p>
<h4>Batas Cakupan</h4><p>Cakupan: Plan caching dan mitigasi operator `Eager` di Neo4j 5.x.</p>
<h4>Keterkaitan</h4><p>Menyempurnakan teknik profiling dan indexing pada Bab 8.</p>
<h4>Kesalahan umum</h4><p>Menggabungkan `MATCH (p:Produk)` dengan `CREATE (p2:Produk)` dalam satu pipeline tanpa batas transaksi, lalu heran mengapa memori heap langsung habis oleh operator `Eager`.</p>
  <p><strong>Sumber:</strong> Neo4j Cypher Manual (2024): Execution Plans, Query Tuning, and Eager Operator Avoidance.</p>
</details>
</details>

<details>
<summary><h2>Bab 9: Optimasi Kueri, EXPLAIN/PROFILE, dan Performa Cypher</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas cara membaca rencana eksekusi kueri Cypher menggunakan `EXPLAIN` dan `PROFILE`, memahami konsep `DbHits` serta `Eager` operator, dan menulis ulang kueri lambat menjadi kueri cepat.</p>
<details>
<summary><h3>A. Membaca Rencana Eksekusi dengan EXPLAIN dan PROFILE</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu membedakan `EXPLAIN` (estimasi tanpa eksekusi) dari `PROFILE` (eksekusi nyata dengan metrik aktual) dan membaca pohon operator dari bawah ke atas.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Cara kerja Cost-Based Optimizer (CBO) Cypher Planner</li>
<li>Perbedaan `Estimated Rows` vs `Rows`, serta metrik kunci `DbHits` dan `PageCacheHits/Misses`</li>
<li>Mengenali operator berbahaya: `AllNodesScan`, `NodeByLabelScan` tak terduga, dan `CartesianProduct`</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>DbHits = jumlah unit pekerjaan abstrak pengaksesan storage engine (record/indeks/properti); CartesianProduct = perkalian seluruh kombinasi dua himpunan node yang tidak terhubung dalam pola.</p>
<h4>Rumus &amp; prosedur</h4><p>Aturan audit rencana kueri: periksa operator daun paling bawah (harus `NodeUniqueIndexSeek` atau `NodeIndexSeek`, bukan `AllNodesScan` pada tabel besar) dan pantau rasio `DbHits / Rows`.</p>
<h4>Contoh &amp; latihan</h4><p>Kasus: Kueri laporan berjalan 8 detik. `PROFILE` memperlihatkan `NodeByLabelScan` pada 3 juta node diikuti `Filter` karena properti `email` belum diindeks, menghasilkan 9.000.000 `DbHits`. Menambah indeks menurunkan `DbHits` menjadi 3 dan waktu eksekusi ke 1 ms. Uji pemahaman: Mengapa `EXPLAIN` aman dijalankan pada kueri `DELETE` produksi sedangkan `PROFILE` tidak? -&gt; Karena `EXPLAIN` hanya merencanakan tanpa mengeksekusi mutasi data, sedangkan `PROFILE` benar-benar menjalankan kueri.</p>
<h4>Batas Cakupan</h4><p>Cakupan: Analisis rencana eksekusi Cypher.</p>
<h4>Keterkaitan</h4><p>Menjadi alat verifikasi langsung bagi indeks Bab 8 dan traversal Bab 7.</p>
<h4>Kesalahan umum</h4><p>Melihat waktu total kueri di klien tanpa mengecek `DbHits` dan `PageCacheMisses` di `PROFILE`.</p>
  <p><strong>Sumber:</strong> Neo4j Cypher Manual (2024): Execution Plans - EXPLAIN and PROFILE.</p>
</details>
<details>
<summary><h3>B. Menghindari Eager Operator dan Masalah Kardinalitas Meledak</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu mengenali operator `Eager` dalam rencana eksekusi yang memaksa pemuatan seluruh baris ke memori sebelum langkah berikutnya, serta cara menghilangkannya.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Mengapa perencana Cypher menyisipkan `Eager` untuk menjaga semantik isolasi baca-tulis</li>
<li>Dampak `Eager` pada impor massal (`LOAD CSV` / `UNWIND`): menelan seluruh memori heap</li>
<li>Cara memecah `MATCH ... MERGE/DELETE` atau memakai `IN TRANSACTIONS` agar tetap streaming (lazy)</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Eager Operator = operator pemblokir yang harus mengonsumsi seluruh baris masukan terlebih dahulu ke RAM sebelum meneruskan satu baris pun ke operator di atasnya; Lazy/Streaming = pemrosesan baris demi baris hemat memori.</p>
<h4>Rumus &amp; prosedur</h4><p>Pemicu umum `Eager`: membaca dan menulis pola yang saling tumpang tindih labelnya dalam satu pernyataan, seperti `MATCH (a:User) MERGE (b:User {id: a.mentor_id})`.</p>
<h4>Contoh &amp; latihan</h4><p>Kasus: Impor 1 juta baris dengan `UNWIND` dan `MERGE` memicu `Eager` karena membaca dan membuat label `:Pelanggan` sekaligus, menyebabkan lonjakan heap 4 GB. Memecahnya menjadi dua tahap (`MERGE` node dulu, baru `MATCH` + `MERGE` relasi) menghilangkan `Eager` sepenuhnya. Uji pemahaman: Bagaimana cara cepat memeriksa keberadaan `Eager` sebelum menjalankan skrip migrasi besar? -&gt; Jalankan `EXPLAIN` pada kueri tersebut dan cari operator bernama `Eager` di dalam pohon rencana.</p>
<h4>Batas Cakupan</h4><p>Cakupan: Optimasi aliran eksekusi Cypher.</p>
<h4>Keterkaitan</h4><p>Krusial saat menangani batch besar (Bab 5E) dan ETL (Bab 13).</p>
<h4>Kesalahan umum</h4><p>Mengabaikan peringatan `Eager` pada impor jutaan baris sehingga skrip tiba-tiba gagal dengan OutOfMemoryError.</p>
  <p><strong>Sumber:</strong> Neo4j Cypher Manual (2024): Query Tuning - Avoiding Eager Operators.</p>
</details>
<details>
<summary><h3>C. Plan Cache, Parameterisasi Kueri, dan Query Hints</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu menjaga efisiensi CPU server dengan memanfaatkan Plan Cache melalui kueri terparameterisasi serta memakai Planner Hints secara bijak.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Bagaimana Cypher menyimpan rencana kompilasi di `server.cypher.query_cache_size`</li>
<li>Mengapa nilai literal berbeda (`WHERE u.id = 1`, `= 2`) memaksa kompilasi ulang terus-menerus</li>
<li>Penggunaan hint eksplisit: `USING INDEX`, `USING SCAN`, dan `USING JOIN ON`</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Query Plan Cache = cache rencana eksekusi terkompilasi berdasar teks string Cypher; Parameterization = mengganti nilai literal menjadi `$param` agar string kueri tetap identik.</p>
<h4>Rumus &amp; prosedur</h4><p>Jika `PROFILE` menunjukkan planner memilih indeks yang kurang selektif di antara dua kandidat, arahkan paksa dengan `USING INDEX n:User(email)` setelah `MATCH`.</p>
<h4>Contoh &amp; latihan</h4><p>Kasus: Aplikasi membuat string kueri dinamis dengan `f"MATCH (u:User {{id: '{uid}'}})"` untuk 50.000 pengguna. CPU server mencapai 95% bukan karena traversal, melainkan karena mengompilasi 50.000 rencana baru setiap menit. Mengubahnya ke `$uid` menurunkan CPU menjadi 8%. Uji pemahaman: Kapan `USING INDEX` sebaiknya dihindari? -&gt; Jangan dipaksakan jika distribusi data bisa berubah drastis, kecuali sudah dibuktikan planner terus salah memilih.</p>
<h4>Batas Cakupan</h4><p>Cakupan: Kompilasi dan caching rencana Cypher.</p>
<h4>Keterkaitan</h4><p>Sejalan dengan praktik prepared statement di Cassandra (Buku 09) dan RDBMS.</p>
<h4>Kesalahan umum</h4><p>Menggabungkan nilai input langsung ke string Cypher (selain memboroskan CPU kompilasi, juga membuka celah Cypher Injection).</p>
  <p><strong>Sumber:</strong> Neo4j Cypher Manual (2024): Query Caching and Planner Hints.</p>
</details>
<details>
<summary><h3>D. Menghindari Cartesian Product dan Memisahkan Pola Tidak Terhubung</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu mendeteksi perkalian Kartesius tersembunyi akibat penulisan beberapa pola `MATCH` yang tidak saling terkait tanpa agregasi atau `LIMIT`.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Bagaimana `MATCH (a:A), (b:B)` menghasilkan $|A| \times |B|$ baris</li>
<li>Kapan `MATCH (a), (b)` sah (hanya jika `a` dan `b` masing-masing tunggal hasil pencarian indeks unik sebelum `CREATE (a)-[:R]-&gt;(b)`)</li>
<li>Cara memisahkan pencocokan independen dengan `WITH` atau subkueri</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Cartesian Product = hasil perkalian silang antara dua kelompok node yang tidak dihubungkan oleh relasi apa pun.</p>
<h4>Rumus &amp; prosedur</h4><p>Jika `a` cocok dengan 1.000 node dan `b` cocok dengan 2.000 node dalam satu `MATCH (a), (b)` tanpa relasi, jumlah baris melonjak menjadi 2.000.000.</p>
<h4>Contoh &amp; latihan</h4><p>Kasus: Pengembang ingin menghitung total `:User` dan total `:Produk` sekaligus dengan `MATCH (u:User), (p:Produk) RETURN count(u), count(p)`—kueri ini membuat jutaan pasangan sia-sia! Memisahnya menjadi `MATCH (u:User) WITH count(u) AS jml_u MATCH (p:Produk) RETURN jml_u, count(p)` atau dua `COUNT {}` selesai dalam 1 ms. Uji pemahaman: Mengapa `MATCH (a:User {id: $u}), (b:Produk {id: $p}) CREATE (a)-[:BELI]-&gt;(b)` tidak bermasalah? -&gt; Karena dengan unique constraint, `a` dan `b` masing-masing tepat 1 baris ($1 \times 1 = 1$).</p>
<h4>Batas Cakupan</h4><p>Cakupan: Penulisan pola `MATCH` yang efisien.</p>
<h4>Keterkaitan</h4><p>Melengkapi Subbab A dalam mengeliminasi operator mahal.</p>
<h4>Kesalahan umum</h4><p>Mengambil beberapa himpunan node terpisah dalam satu klausa `MATCH` yang sama untuk dihitung bersamaan.</p>
  <p><strong>Sumber:</strong> Neo4j Cypher Manual (2024): Query Tuning - Avoiding Cartesian Products.</p>
</details>
<details>
<summary><h3>E. Optimasi Agregasi dan Keyset Pagination pada Graf Besar</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu mengganti paginasi `SKIP/LIMIT` yang lambat pada halaman dalam dengan Keyset Pagination serta memanfaatkan `Degree Store` untuk penghitungan relasi.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Mengapa `SKIP 50000 LIMIT 20` tetap harus menghitung dan membuang 50.000 baris pertama</li>
<li>Implementasi Keyset Pagination memakai properti terindeks (`WHERE n.createdAt &lt; $last_ts ORDER BY n.createdAt DESC LIMIT 20`)</li>
<li>Optimasi `COUNT { (n)-[:REL]-&gt;() }` yang membaca langsung penghitung derajat node tanpa membaca node tetangga</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Keyset Pagination (Seek Method) = paginasi berbasis posisi nilai terakhir yang dilihat, menjaga kompleksitas tetap O(log N + K) di halaman keberapa pun; Degree Store = metadata jumlah relasi per tipe/arah pada node.</p>
<h4>Rumus &amp; prosedur</h4><p>Kueri `MATCH (u:User {id: $id}) RETURN COUNT { (u)-[:MENGIKUTI]-&gt;() }` hanya membaca counter derajat internal (1 `DbHit`), bukan melintasi seluruh node yang diikuti.</p>
<h4>Contoh &amp; latihan</h4><p>Kasus: API feed berita memakai `SKIP $offset LIMIT 20`. Pada halaman ke-500, latensi naik menjadi 1,2 detik. Beralih ke `WHERE post.waktu &lt; $cursor` dengan Range Index pada `post.waktu` menjaga latensi konstan di 2 ms dari halaman 1 hingga halaman 10.000. Uji pemahaman: Kapan `COUNT { (n)-[:R]-&gt;() }` tidak bisa memakai pembacaan derajat instan? -&gt; Jika di dalam kurung kurawal ditambahkan filter properti pada relasi atau label pada node target, sehingga mesin tetap harus memeriksa node/relasi tersebut.</p>
<h4>Batas Cakupan</h4><p>Cakupan: Pola optimasi pembacaan produksi di Cypher 5.</p>
<h4>Keterkaitan</h4><p>Menutup topik optimasi Cypher sebelum masuk ke Driver dan Integrasi Aplikasi di Bab 11.</p>
<h4>Kesalahan umum</h4><p>Mengandalkan `SKIP/LIMIT` untuk mengekspor jutaan baris secara bertahap lewat API.</p>
  <p><strong>Sumber:</strong> Neo4j Cypher Manual (2024): Query Tuning - Fast Degree Counting and Pagination.</p>
</details>
</details>

<details>
<summary><h2>Bab 10: Standar Bahasa Graf ISO GQL dan Interoperabilitas</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperkenalkan standar internasional ISO/IEC 39075 (GQL) yang lahir dari evolusi Cypher, memetakan keselarasan fitur antara Cypher 5 dan GQL, serta membahas interoperabilitas ekosistem graf.</p>
<details>
<summary><h3>A. Lahirnya ISO/IEC 39075 (GQL) dan Sejarah Konvergensi Bahasa Graf</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu menelusuri evolusi bahasa kueri graf dari Neo4j Cypher, openCypher, PGQL, dan G-CORE menuju standar resmi ISO GQL 2024.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Mengapa industri membutuhkan standar bahasa graf setara SQL untuk RDBMS</li>
<li>Kontribusi utama openCypher (Neo4j) pada pencocokan pola dan QPP di dalam GQL</li>
<li>Posisi Neo4j sebagai implementasi utama yang menyelaraskan Cypher dengan GQL</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>GQL (Graph Query Language) = standar internasional ISO/IEC 39075:2024 untuk basis data graf properti; openCypher = proyek sumber terbuka yang membuka spesifikasi Cypher sejak 2015.</p>
<h4>Rumus &amp; prosedur</h4><p>Garis evolusi: Cypher (2011) -&gt; openCypher (2015) + PGQL/G-CORE -&gt; Proyek Standar ISO GQL (2019) -&gt; Publikasi Resmi ISO/IEC 39075 (2024).</p>
<h4>Contoh &amp; latihan</h4><p>Kasus: Perusahaan multinasional mensyaratkan teknologi basis data berstandar terbuka agar tidak terkunci vendor (vendor lock-in). Adopsi Cypher yang selaras GQL memastikan keterampilan tim dan pola kueri tetap portabel di ekosistem graf modern. Uji pemahaman: Apakah GQL menggantikan SQL di seluruh basis data? -&gt; Tidak; GQL adalah standar khusus basis data graf properti yang berdampingan dengan SQL (dan ekstensi SQL/PGQ pada RDBMS).</p>
<h4>Batas Cakupan</h4><p>Cakupan: Konteks standar ISO GQL dalam ekosistem Neo4j; tidak membahas SQL/PGQ secara mendalam.</p>
<h4>Keterkaitan</h4><p>Memperdalam pengenalan singkat pada Bab 1D.</p>
<h4>Kesalahan umum</h4><p>Menyangka GQL adalah singkatan dari GraphQL (API web dari Meta); keduanya adalah teknologi yang sama sekali berbeda.</p>
  <p><strong>Sumber:</strong> ISO/IEC 39075:2024 Information Technology — Database Languages — GQL; Deutsch, A., et al. (2022). Graph Pattern Matching in GQL and SQL/PGQ. SIGMOD.</p>
</details>
<details>
<summary><h3>B. Pemetaan Sintaks: Pola Graf, Label Expressions, dan Subkueri</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu memetakan konstruksi Cypher 5 terhadap padanan resminya dalam spesifikasi GQL.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Ekspresi label GQL (`A&amp;B`, `A|B`, `!A`, `%` wildcard) yang telah diadopsi ke Cypher 5</li>
<li>Quantified Path Patterns (`-&gt;{1,5}`) dan selector jalur (`ANY SHORTEST`, `ALL SHORTEST`)</li>
<li>Komposabilitas linear (`NEXT`) dan struktur `FILTER` vs `WHERE`</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Label Expression = ekspresi boolean atas label node atau tipe relasi; Path Mode Selector = pengatur jalur mana yang dikembalikan (misal `WALK`, `TRAIL`, `ACYCLIC`, `SIMPLE`).</p>
<h4>Rumus &amp; prosedur</h4><p>Di Cypher 5 / GQL: `MATCH (p:Pelanggan&amp;!Diblokir)-[:MEMBELI|MENYEWA]-&gt;(i:Item)` menggantikan pengecekan `WHERE p:Pelanggan AND NOT p:Diblokir` yang lebih panjang.</p>
<h4>Contoh &amp; latihan</h4><p>Kasus: Kueri analitik keamanan ingin mencocokkan node yang berlabel `:Aset` sekaligus `:Kritis` tetapi bukan `:Pensiun`. Ekspresi label `:Aset&amp;Kritis&amp;!Pensiun` membuat pola `MATCH` jauh lebih ringkas dan terbaca oleh perencana kueri. Uji pemahaman: Apa perbedaan path mode `TRAIL` (standar Cypher: tidak mengulang relasi) dengan `SIMPLE` (tidak mengulang node)? -&gt; `TRAIL` mengizinkan kunjungan ulang node lewat sisi berbeda, sedangkan `SIMPLE` melarang kunjungan ulang node.</p>
<h4>Batas Cakupan</h4><p>Cakupan: Fitur sintaks bersama Cypher 5 dan GQL.</p>
<h4>Keterkaitan</h4><p>Memperluas keterampilan penulisan pola dari Bab 4.</p>
<h4>Kesalahan umum</h4><p>Mengira sintaks `MATCH (a)-[:R1|R2]-&gt;(b)` mengizinkan pengikatan variabel berbeda di setiap sisi `|` secara langsung tanpa sintaks baru.</p>
  <p><strong>Sumber:</strong> Neo4j Cypher Manual (2024): GQL Conformance and Cypher 5 Alignment.</p>
</details>
<details>
<summary><h3>C. Graf Berbasis Tipe (Graph Types) vs Graf Fleksibel (Open Graphs)</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu memahami konsep pengetikan skema graf di GQL dan bagaimana Neo4j mendukung fleksibilitas skema maupun penegakan tipe.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Perbedaan *Closed Graph Type* (skema ketat di muka) dan *Open Graph* (schema-optional seperti Neo4j)</li>
<li>Bagaimana Constraints di Neo4j menjembatani fleksibilitas dengan integritas produksi</li>
<li>Portabilitas skema antar-sistem graf berbasis model properti</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Open Graph = graf tanpa kewajiban definisi tipe simpul/sisi sebelum data masuk; Closed Graph Type = graf dengan kontrak tipe simpul, sisi, dan properti yang divalidasi penuh.</p>
<h4>Rumus &amp; prosedur</h4><p>Pendekatan praktis Neo4j: mulai pengembangan cepat dengan Open Graph, lalu kunci entitas inti produksi memakai `NODE KEY` dan `TYPE CONSTRAINTS`.</p>
<h4>Contoh &amp; latihan</h4><p>Kasus: Tim riset mengeksplorasi data awal secara fleksibel tanpa skema kaku, lalu sebelum peluncuran aplikasi pembayaran mereka mengunci tipe `nominal IS :: FLOAT` dan `id IS NODE KEY` untuk menjamin kontrak data. Uji pemahaman: Apa keuntungan mempertahankan Open Graph pada fase prototipe Knowledge Graph? -&gt; Memungkinkan penambahan tipe relasi dan atribut baru secara cepat tanpa migrasi DDL berulang.</p>
<h4>Batas Cakupan</h4><p>Cakupan: Konsep skema fleksibel vs ketat di GQL/Neo4j.</p>
<h4>Keterkaitan</h4><p>Terhubung langsung dengan Constraints Bab 8E.</p>
<h4>Kesalahan umum</h4><p>Membiarkan graf produksi tanpa satupun constraint unik atau tipe hanya karena basis data bersifat schema-optional.</p>
  <p><strong>Sumber:</strong> Francis, N., et al. (2023). A Researcher's Digest of GQL. ICDT.</p>
</details>
<details>
<summary><h3>D. Interoperabilitas Data: Ekspor/Impor JSON, GraphML, dan Apache Arrow</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu memindahkan dan bertukar data graf antara Neo4j dengan ekosistem lain (Python, Spark, RDBMS) menggunakan format standar.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Ekspor dan impor graf menggunakan format JSON/JSONL dan GraphML via APOC</li>
<li>Transfer data kolumnar berkecepatan tinggi menggunakan Apache Arrow Flight (pada Neo4j GDS)</li>
<li>Pertukaran skema dan visualisasi dengan alat graf standar</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>GraphML = format XML standar untuk pertukaran struktur graf; Apache Arrow = format memori kolumnar lintas-bahasa tanpa serialisasi berlebih (zero-copy).</p>
<h4>Rumus &amp; prosedur</h4><p>Kecepatan transfer: Apache Arrow Flight pada GDS mampu mengalirkan jutaan node dan properti ke DataFrame Python (Pandas/Polars) dalam hitungan detik, jauh melampaui ekspor CSV/JSON klasik.</p>
<h4>Contoh &amp; latihan</h4><p>Kasus: Tim Data Science mengekspor subgraf 2 juta node beserta skor PageRank dari Neo4j ke PyTorch Geometric melalui Apache Arrow Flight untuk melatih model Graph Neural Network dalam 3 detik. Uji pemahaman: Kapan format GraphML cocok dipakai dibanding Arrow atau CSV? -&gt; Untuk ukuran graf kecil/menengah yang perlu dibuka langsung di alat visualisasi seperti Gephi atau Cytoscape.</p>
<h4>Batas Cakupan</h4><p>Cakupan: Format pertukaran data graf standar.</p>
<h4>Keterkaitan</h4><p>Berhubungan dengan pipeline Data Science (Bab 12) dan ETL (Bab 13).</p>
<h4>Kesalahan umum</h4><p>Mengekspor seluruh graf ratusan juta sisi ke format JSON tunggal lewat satu kueri klien.</p>
  <p><strong>Sumber:</strong> Neo4j GDS Documentation (2024): Apache Arrow Integration and APOC Export.</p>
</details>
<details>
<summary><h3>E. Strategi Menulis Kueri Portabel dan Tahan Masa Depan</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu menerapkan konvensi penulisan Cypher 5 agar kompatibel dengan arah evolusi GQL dan terhindar dari fitur yang akan dihapus.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Menghindari sintaks usang (deprecated) seperti `CREATE INDEX ON`, fungsi `id()` numerik internal (diganti `elementId()`), dan relasi tanpa arah di `MERGE`</li>
<li>Menggunakan `elementId(n)` sebagai pengenal string stabil antar-versi Neo4j 5.x</li>
<li>Memisahkan kueri aplikasi ke dalam repositori teruji berbasis test suite</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>`elementId()` = fungsi pengganti `id()` di Neo4j 5.x yang mengembalikan pengenal string unik global (aman untuk klaster &amp; composite database); Deprecation Warning = peringatan di log/notifikasi driver saat fitur lama dipakai.</p>
<h4>Rumus &amp; prosedur</h4><p>Ganti selalu `WHERE id(n) = 123` menjadi pencarian indeks bisnis (`WHERE n.uuid = $uuid`) atau `WHERE elementId(n) = $eid` hanya untuk referensi sementara dalam sesi.</p>
<h4>Contoh &amp; latihan</h4><p>Kasus: Aplikasi lama menyimpan `id(n)` integer dari Neo4j 4.4 di cache Redis eksternal. Saat migrasi ke Neo4j 5.x + Composite Database, `id()` memicu peringatan usang dan risiko bentrok ID antar-database. Beralih ke UUID properti bisnis yang diindeks menyelesaikan masalah portabilitas selamanya. Uji pemahaman: Mengapa menyimpan `id(n)` atau `elementId(n)` sebagai kunci permanen di sistem eksternal tidak disarankan? -&gt; Karena pengenal internal dapat berubah saat database di-restore, di-import ulang, atau direplikasi ke topologi baru.</p>
<h4>Batas Cakupan</h4><p>Cakupan: Praktik terbaik penulisan Cypher modern yang portabel.</p>
<h4>Keterkaitan</h4><p>Menutup bagian bahasa kueri (Bab 4-10) sebelum masuk ke Driver Aplikasi (Bab 11).</p>
<h4>Kesalahan umum</h4><p>Mengandalkan `id(n)` internal sebagai primary key bisnis aplikasi alih-alih membuat properti UUID/ID domain sendiri.</p>
  <p><strong>Sumber:</strong> Neo4j Cypher Manual (2024): Deprecations, Additions, and elementId().</p>
</details>
</details>

<details>
<summary><h2>Bab 11: Driver Resmi Neo4j, Protokol Bolt, dan Integrasi Aplikasi</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas integrasi aplikasi backend dengan Neo4j melalui protokol biner Bolt, manajemen koneksi `Driver` dan `Session`, pola transaksi aman dengan retry otomatis, serta eksekusi asinkron.</p>
<details>
<summary><h3>A. Protokol Biner Bolt dan Pemetaan Tipe Data Driver</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu menjelaskan keunggulan protokol Bolt dibanding HTTP REST API lama serta pemetaan tipe data antara bahasa pemrograman dan Neo4j.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Komunikasi biner stateful berlatensi rendah di atas TCP/TLS (port 7687)</li>
<li>Skema routing `neo4j://` vs koneksi langsung `bolt://` pada driver modern</li>
<li>Pemetaan tipe temporal, spasial, dan `Record`/`Node`/`Relationship` di Python, Java, dan JavaScript</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Bolt = protokol biner berorientasi aliran milik Neo4j di port 7687; `neo4j://` = skema URI driver yang mengaktifkan perutean cerdas ke klaster (router), sedangkan `bolt://` = koneksi langsung ke 1 server.</p>
<h4>Rumus &amp; prosedur</h4><p>Penggunaan URI produksi: gunakan `neo4j+s://host:7687` (atau `neo4j://` dengan TLS) agar driver otomatis memetakan pembacaan ke follower dan penulisan ke leader klaster.</p>
<h4>Contoh &amp; latihan</h4><p>Kasus: Layanan Python beralih dari HTTP endpoint lama ke driver Bolt resmi (`neo4j` package), memangkas overhead serialisasi JSON pada payload besar dan menurunkan latensi rata-rata dari 18 ms menjadi 3,5 ms. Uji pemahaman: Mengapa memakai `bolt://` pada klaster multi-node berisiko gagal tulis saat leader berpindah? -&gt; Karena `bolt://` mengunci koneksi ke satu IP spesifik yang mungkin sedang berperan sebagai follower (read-only).</p>
<h4>Batas Cakupan</h4><p>Cakupan: Protokol Bolt dan driver resmi Neo4j 5.x; API GraphQL pihak ketiga berada di luar cakupan.</p>
<h4>Keterkaitan</h4><p>Prasyarat untuk pola transaksi dan pooling di Subbab B-D.</p>
<h4>Kesalahan umum</h4><p>Membuat koneksi HTTP REST manual pada Neo4j 5.x alih-alih menggunakan driver Bolt resmi.</p>
  <p><strong>Sumber:</strong> Neo4j Drivers Manual (2024): Bolt Protocol and Routing URI Schemes.</p>
</details>
<details>
<summary><h3>B. Siklus Hidup Driver, Connection Pooling, dan Manajemen Session</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu mengelola instance `Driver` sebagai singleton berumur panjang serta membuka-tutup `Session` ringan per unit kerja.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Mengapa `GraphDatabase.driver(...)` hanya boleh diinisialisasi satu kali saat aplikasi menyala</li>
<li>Konfigurasi `max_connection_pool_size` (default 100) dan `connection_acquisition_timeout`</li>
<li>Perbedaan `Session` (ringan, tidak thread-safe) dan `driver.executeQuery()` di Driver 5.x</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Driver = objek thread-safe pengelola connection pool dan tabel routing klaster; `executeQuery()` = API tingkat tinggi di Neo4j Driver 5.x yang menangani session, transaksi, dan retry sekaligus.</p>
<h4>Rumus &amp; prosedur</h4><p>Pola modern Driver 5.x: `records, summary, keys = driver.execute_query('MATCH ...', param=val, database_='neo4j', routing_=RoutingControl.READ)`.</p>
<h4>Contoh &amp; latihan</h4><p>Kasus: Aplikasi FastAPI sebelumnya memanggil `GraphDatabase.driver(...)` di dalam setiap route handler, memicu kebocoran ratusan socket TCP dan handshake TLS berulang. Memindahkannya ke lifecycle startup FastAPI menjaga latensi stabil di 2 ms. Uji pemahaman: Apa fungsi parameter `routing_=RoutingControl.READ` pada `execute_query()` di klaster? -&gt; Mengarahkan kueri baca ke server follower/read-replica agar beban server leader tetap ringan.</p>
<h4>Batas Cakupan</h4><p>Cakupan: Praktik manajemen koneksi driver Neo4j 5.x.</p>
<h4>Keterkaitan</h4><p>Sejalan dengan manajemen session singleton pada driver NoSQL modern lainnya.</p>
<h4>Kesalahan umum</h4><p>Membagikan satu objek `Session` yang sama ke banyak thread paralel, yang melanggar aturan thread-safety driver.</p>
  <p><strong>Sumber:</strong> Neo4j Drivers Manual (2024): Driver Lifecycle, Pooling, and executeQuery API.</p>
</details>
<details>
<summary><h3>C. Fungsi Transaksi (executeWrite/executeRead) dan Retry Otomatis</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu membungkus logika bisnis dalam *transaction functions* agar driver otomatis mengulang transaksi saat terjadi deadlock sementara atau pergantian leader klaster.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Perbedaan `session.run()` (auto-commit tanpa retry) vs `session.execute_write()` / `execute_read()`</li>
<li>Idempotensi kode callback di dalam transaction function saat retry terjadi</li>
<li>Penanganan `TransientError` dan `ServiceUnavailable` tanpa menjatuhkan permintaan pengguna</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Transaction Function = fungsi callback yang menerima objek `ManagedTransaction` (`tx`) untuk menjalankan 1 atau lebih kueri dalam satu unit ACID dengan retry otomatis; TransientError = error sementara (misal deadlock atau leader switch).</p>
<h4>Rumus &amp; prosedur</h4><p>Batas retry default driver: mengulang transaksi yang gagal karena `TransientError` dengan backoff eksponensial hingga `max_transaction_retry_time` (default 30 detik).</p>
<h4>Contoh &amp; latihan</h4><p>Kasus: Saat klaster melakukan pergantian leader terencana (rolling restart), `execute_write` menangkap `NotALeaderException`, menyegarkan tabel routing dalam milidetik, dan mengulang transaksi tulis di leader baru secara transparan bagi pengguna. Uji pemahaman: Mengapa callback di dalam `execute_write` TIDAK boleh mengirim email atau memanggil API pembayaran eksternal sebelum transaksi commit? -&gt; Karena jika terjadi deadlock dan driver mengulang callback, efek samping eksternal akan tereksekusi dua kali.</p>
<h4>Batas Cakupan</h4><p>Cakupan: Pola keandalan transaksi di sisi driver.</p>
<h4>Keterkaitan</h4><p>Menghubungkan mekanisme locking Bab 2D dengan kode aplikasi nyata.</p>
<h4>Kesalahan umum</h4><p>Memakai `session.run()` untuk transaksi kritis produksi sehingga setiap deadlock kecil langsung melempar error 500 ke klien.</p>
  <p><strong>Sumber:</strong> Neo4j Drivers Manual (2024): Transaction Functions and Error Handling.</p>
</details>
<details>
<summary><h3>D. Driver Asinkron, Streaming Hasil, dan Pengendalian Backpressure</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu memproses hasil kueri berjumlah besar secara streaming tanpa memuat seluruh record ke memori aplikasi.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Penggunaan `AsyncGraphDatabase.driver` pada Python `asyncio` atau Reactive Driver di Java</li>
<li>Iterasi record secara streaming (pull chunked) menggunakan mekanisme `fetch_size` Bolt</li>
<li>Pencegahan kehabisan memori klien saat membaca ratusan ribu jalur graf</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Backpressure = mekanisme pengendalian laju pengiriman data agar server tidak membanjiri memori klien yang lebih lambat; `fetch_size` = jumlah record per batch tarikan Bolt (default 1.000).</p>
<h4>Rumus &amp; prosedur</h4><p>Jika kueri mengembalikan 200.000 baris, iterasi streaming (`async for record in result`) hanya menahan 1.000 baris di buffer klien pada satu waktu, sedangkan `result.data()` memuat seluruh 200.000 baris ke RAM.</p>
<h4>Contoh &amp; latihan</h4><p>Kasus: Layanan ekspor analitik membaca 500.000 relasi dari Neo4j menggunakan `AsyncSession`. Dengan iterasi streaming dan `fetch_size=2000`, pemakaian RAM kontainer tetap konstan di 120 MB alih-alih melonjak 2,5 GB dan terkena OOMKill. Uji pemahaman: Kapan `result.consume()` atau penutupan cursor penting? -&gt; Saat aplikasi hanya butuh membaca ringkasan metrik (`ResultSummary`) atau berhenti di tengah iterasi agar server membebaskan sumber daya kueri.</p>
<h4>Batas Cakupan</h4><p>Cakupan: Pola asinkron dan streaming driver Neo4j.</p>
<h4>Keterkaitan</h4><p>Melengkapi teknik paginasi Bab 9E untuk pembacaan besar.</p>
<h4>Kesalahan umum</h4><p>Memanggil `.to_list()` atau `.data()` pada hasil kueri masif lalu kehabisan memori di layanan API.</p>
  <p><strong>Sumber:</strong> Neo4j Drivers Manual (2024): Asynchronous Drivers and Result Streaming.</p>
</details>
<details>
<summary><h3>E. Pencegahan Cypher Injection dan Pengujian Integrasi Kueri</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu mengamankan aplikasi dari serangan Cypher Injection serta membangun test suite kueri otomatis memakai Testcontainers.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Mengapa konkatenasi string pada `MATCH` berbahaya seperti SQL Injection (bisa menyisipkan `DETACH DELETE` atau membaca node rahasia)</li>
<li>Kewajiban parameterisasi penuh (`$param`) untuk seluruh nilai properti dan batas `LIMIT`</li>
<li>Pengujian integrasi kueri nyata menggunakan Neo4j Docker / Testcontainers di CI/CD</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Cypher Injection = kerentanan keamanan akibat menyisipkan input pengguna mentah ke string kueri Cypher; Parameterized Query = pemisahan struktur kode kueri dari data input via `$nama_param`.</p>
<h4>Rumus &amp; prosedur</h4><p>Aturan keamanan mutlak: jangan pernah menulis `f"... '{user_input}' ..."`; untuk nama label/tipe dinamis yang tidak bisa diparameterkan, validasi terhadap *allowlist* ketat di kode aplikasi sebelum disusun.</p>
<h4>Contoh &amp; latihan</h4><p>Kasus: Input pencarian `"' OR 1=1 WITH 1 AS x MATCH (u:User) RETURN u //"` gagal total menembus sistem karena seluruh input diikat sebagai string literal di `$keyword`. Di pipeline CI, Testcontainers menjalankan image `neo4j:5` untuk memverifikasi seluruh indeks dan rencana `EXPLAIN`. Uji pemahaman: Bisakah nama Label node dijadikan parameter `$label` di `MATCH (n:$label)` pada Cypher? -&gt; Tidak pada `MATCH` standar; gunakan ekspresi label aman atau validasi allowlist ketat di aplikasi (atau `apoc.cypher.run` hanya untuk input terpercaya).</p>
<h4>Batas Cakupan</h4><p>Cakupan: Keamanan kueri tingkat aplikasi dan pengujian otomatis.</p>
<h4>Keterkaitan</h4><p>Menghubungkan Plan Cache (Bab 9C) dengan keamanan aplikasi (Bab 16).</p>
<h4>Kesalahan umum</h4><p>Menganggap basis data graf kebal terhadap serangan injeksi kueri.</p>
  <p><strong>Sumber:</strong> OWASP / Neo4j Security Guide (2024): Preventing Cypher Injection.</p>
</details>
</details>

<details>
<summary><h2>Bab 12: Neo4j Graph Data Science (GDS): Proyeksi dan Algoritma Graf</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedah mesin analitik Neo4j Graph Data Science (GDS), meliputi proyeksi graf ke memori terkompresi, eksekusi algoritma sentralitas, deteksi komunitas, jalur terpendek, kesamaan, serta machine learning graf.</p>
<details>
<summary><h3>A. Arsitektur GDS: Graph Catalog, Native Projection, dan Cypher Projection</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu memproyeksikan subgraf relevan dari basis data Neo4j ke dalam Graph Catalog in-memory terkompresi milik GDS.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Mengapa GDS menyalin graf ke struktur CSR (Compressed Sparse Row) di memori terpisah dari OLTP</li>
<li>Native Projection (tercepat, membaca langsung dari store) vs Cypher Projection (fleksibel untuk transformasi)</li>
<li>Estimasi memori wajib (`gds.graph.project.estimate`) dan penghapusan graf (`gds.graph.drop`) usai analisis</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Graph Catalog = repositori graf terproyeksi di memori GDS; CSR = format matriks jarang terkompresi untuk traversal algoritma paralel berkecepatan sangat tinggi; Execution Modes = `stream`, `stats`, `mutate`, dan `write`.</p>
<h4>Rumus &amp; prosedur</h4><p>Siklus kerja GDS 4 langkah: (1) Estimasi RAM (`estimate`), (2) Proyeksi ke Catalog (`gds.graph.project`), (3) Jalankan algoritma (`stream`/`mutate`/`write`), (4) Hapus graf dari RAM (`gds.graph.drop`).</p>
<h4>Contoh &amp; latihan</h4><p>Kasus: Sebelum menjalankan PageRank pada 10 juta node dan 80 juta relasi, tim memanggil `gds.graph.project.estimate` dan mengetahui kebutuhan RAM adalah 1,8 GB. Mereka memproyeksikan hanya label `:Akun` dan relasi `:TRANSFER` memakai Native Projection dalam 4 detik. Uji pemahaman: Apa perbedaan mode `mutate` dan `write` pada GDS? -&gt; `mutate` hanya menulis hasil properti ke graf di memori Graph Catalog (untuk dirangkai ke algoritma berikutnya), sedangkan `write` menyimpannya permanen ke basis data Neo4j.</p>
<h4>Batas Cakupan</h4><p>Cakupan: Arsitektur inti Neo4j GDS 2.x di atas Neo4j 5.x.</p>
<h4>Keterkaitan</h4><p>Prasyarat seluruh algoritma di Subbab B-E.</p>
<h4>Kesalahan umum</h4><p>Lupa memanggil `gds.graph.drop` setelah analisis selesai sehingga proyeksi graf menumpuk dan menghabiskan RAM server.</p>
  <p><strong>Sumber:</strong> Neo4j Graph Data Science Manual (2024): Graph Catalog and Projections.</p>
</details>
<details>
<summary><h3>B. Algoritma Sentralitas: PageRank, Betweenness, dan Degree Centrality</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu mengukur tingkat pengaruh, posisi jembatan kritis, dan kepopuleran simpul menggunakan algoritma sentralitas GDS.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Degree Centrality untuk identifikasi hub langsung</li>
<li>PageRank dan Personalized PageRank untuk mengukur pengaruh transitif dari tetangga berpengaruh</li>
<li>Betweenness Centrality untuk menemukan simpul perantara (bottleneck/broker) antar-kelompok</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>PageRank = skor pengaruh iteratif: $PR(u) = (1-d) + d \sum_{v \in B_u} PR(v)/L(v)$ dengan damping factor $d=0,85$; Betweenness = proporsi jalur terpendek antar-pasangan node yang melewati suatu node.</p>
<h4>Rumus &amp; prosedur</h4><p>Penyetelan praktis: gunakan `dampingFactor: 0.85`, `maxIterations: 20` untuk PageRank, dan gunakan `samplingSize` pada Betweenness Centrality jika graf memiliki &gt; 100.000 node agar waktu hitung tetap terkendali.</p>
<h4>Contoh &amp; latihan</h4><p>Kasus: Pada jaringan transaksi B2B, PageRank mengidentifikasi distributor utama ber-omzet besar, sedangkan Betweenness Centrality mengungkap 3 rekening perantara kecil yang menjadi jembatan tunggal penghubung dua klaster sindikat berbeda. Uji pemahaman: Mengapa Personalized PageRank (`sourceNodes`) lebih berguna untuk sistem rekomendasi daripada PageRank global? -&gt; Karena Personalized PageRank mengukur relevansi node relatif terhadap titik awal pengguna tertentu.</p>
<h4>Batas Cakupan</h4><p>Cakupan: Algoritma sentralitas utama di GDS.</p>
<h4>Keterkaitan</h4><p>Digunakan langsung pada kasus fraud dan jejaring rantai pasok (Bab 19).</p>
<h4>Kesalahan umum</h4><p>Menjalankan Betweenness Centrality eksak (tanpa sampling) pada graf 5 juta node yang berisiko memakan waktu berjam-jam ($O(|V||E|)$).</p>
  <p><strong>Sumber:</strong> Needham, M., &amp; Hodler, A. E. (2019). Graph Algorithms (Bab 6: Centrality Algorithms); Neo4j GDS Docs.</p>
</details>
<details>
<summary><h3>C. Deteksi Komunitas: Louvain, Leiden, dan Weakly Connected Components</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu mengelompokkan simpul yang saling terhubung rapat menjadi komunitas otomatis menggunakan WCC, Louvain, dan Leiden.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Weakly Connected Components (WCC) untuk menemukan pulau-pulau subgraf terpisah</li>
<li>Algoritma Louvain (optimasi modularitas hierarkis) dan keunggulannya dibanding Label Propagation</li>
<li>Algoritma Leiden sebagai penyempurnaan Louvain yang menjamin setiap komunitas terhubung baik</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Modularity = ukuran kepadatan koneksi di dalam komunitas dibanding koneksi antar-komunitas; WCC = komponen di mana setiap pasang node terhubung tanpa memandang arah relasi.</p>
<h4>Rumus &amp; prosedur</h4><p>Alur resolusi entitas (Entity Resolution): jalankan `gds.wcc.write` untuk menyatukan akun-akun yang berbagi perangkat/telepon ke dalam satu `clusterId`, lalu jalankan `gds.leiden` pada komponen besar untuk memecah sub-komunitas.</p>
<h4>Contoh &amp; latihan</h4><p>Kasus: Bank mendeteksi jaringan pencucian uang dengan proyeksi `(:Rekening)-[:TRANSFER]-(:Rekening)`. Menjalankan `gds.leiden` memecah 2 juta rekening menjadi 45.000 komunitas transaksi padat, menyoroti 12 kelompok ber-rasio transaksi internal &gt; 90%. Uji pemahaman: Mengapa algoritma Leiden lebih disukai daripada Louvain pada graf modern? -&gt; Karena Louvain terkadang menghasilkan komunitas yang terputus secara internal, sedangkan Leiden menjamin setiap komunitas tetap terhubung.</p>
<h4>Batas Cakupan</h4><p>Cakupan: Algoritma deteksi komunitas di GDS.</p>
<h4>Keterkaitan</h4><p>Berhubungan dengan deteksi komponen di Bab 7D dan studi kasus fraud Bab 19A.</p>
<h4>Kesalahan umum</h4><p>Menganggap hasil ID komunitas dari Louvain/Leiden selalu deterministik 100% antar-eksekusi tanpa menyetel `randomSeed` atau urutan tetap.</p>
  <p><strong>Sumber:</strong> Traag, V. A., Waltman, L., &amp; van Eck, N. J. (2019). From Louvain to Leiden: guaranteeing well-connected communities. Scientific Reports, 9; Neo4j GDS Docs.</p>
</details>
<details>
<summary><h3>D. Pencarian Jalur Terpendek Lanjutan dan Kesamaan Node (Similarity)</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu mengeksekusi algoritma rute berbobot (Dijkstra, A*, Yen's K-Shortest Paths) serta menghitung kemiripan antar-simpul menggunakan Node Similarity dan KNN.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Dijkstra Source-Target &amp; Single-Source serta Yen's Algorithm untuk K rute alternatif terbaik</li>
<li>Node Similarity (Jaccard &amp; Overlap) berdasarkan tetangga bersama</li>
<li>K-Nearest Neighbors (KNN) di GDS berbasis properti vektor atau fitur node</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Jaccard Similarity = $|N(u) \cap N(v)| / |N(u) \cup N(v)|$; Yen's Algorithm = pencarian K jalur terpendek berbeda (loopless) secara berurutan.</p>
<h4>Rumus &amp; prosedur</h4><p>Eksekusi Dijkstra GDS: `CALL gds.shortestPath.dijkstra.stream('rute_graf', {sourceNode: $src, targetNode: $dst, relationshipWeightProperty: 'biaya'})`.</p>
<h4>Contoh &amp; latihan</h4><p>Kasus: Sistem logistik memakai `gds.shortestPath.yens.stream` (`k: 3`) untuk memberi 3 opsi rute pengiriman termurah bila rute utama terkena macet. Di sisi lain, `gds.nodeSimilarity` merekomendasikan produk ke pelanggan yang memiliki kesamaan Jaccard &gt; 0,6 dengan pembeli lain. Uji pemahaman: Apa perbedaan utama Node Similarity dengan KNN di GDS? -&gt; Node Similarity membandingkan himpunan tetangga langsung di graf, sedangkan KNN membandingkan kesamaan vektor/properti fitur node.</p>
<h4>Batas Cakupan</h4><p>Cakupan: Pathfinding berbobot dan algoritma kesamaan di GDS.</p>
<h4>Keterkaitan</h4><p>Melengkapi konsep dasar jalur berbobot pada Bab 7C.</p>
<h4>Kesalahan umum</h4><p>Menggunakan Dijkstra GDS pada graf yang memiliki properti bobot bernilai negatif (yang seharusnya memakai Bellman-Ford).</p>
  <p><strong>Sumber:</strong> Neo4j GDS Manual (2024): Path Finding and Node Similarity Algorithms.</p>
</details>
<details>
<summary><h3>E. Graph Embeddings (FastRP, Node2Vec) dan Link Prediction Pipeline</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu mengubah struktur topologi graf menjadi vektor numerik berdimensi rendah untuk melatih model prediksi relasi (*link prediction*) dan klasifikasi simpul.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Fast Random Projection (FastRP): embedding graf sangat cepat berbasis matriks acak</li>
<li>Node2Vec: embedding berbasis random walk terarah (kombinasi BFS/DFS)</li>
<li>Pipeline ML di dalam GDS: fitur topologis + embedding -&gt; Link Prediction / Node Classification</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Graph Embedding = pemetaan simpul graf menjadi vektor berdimensi tetap $d$ (misal 128) yang mempertahankan kedekatan struktur topologi; Link Prediction = prediksi probabilitas terbentuknya relasi baru antar dua simpul.</p>
<h4>Rumus &amp; prosedur</h4><p>Alur FastRP + Link Prediction: jalankan `gds.fastRP.mutate` (`embeddingDimension: 128`), tambahkan fitur pasangan (`Common Neighbors`, `Adamic-Adar`), lalu latih pipeline klasifikasi biner di GDS (atau ekspor via Arrow).</p>
<h4>Contoh &amp; latihan</h4><p>Kasus: Platform e-commerce memprediksi potensi tautan penipuan antar-akun yang belum terhubung langsung dengan menghitung embedding FastRP 128-dimensi lalu melatih Random Forest di GDS Link Prediction Pipeline, mencapai AUC-ROC 0,94. Uji pemahaman: Mengapa FastRP sering dipilih terlebih dahulu sebelum Node2Vec pada graf puluhan juta node? -&gt; Karena FastRP berorde besar lebih cepat dan hemat CPU dibanding simulasi jutaan random walk pada Node2Vec.</p>
<h4>Batas Cakupan</h4><p>Cakupan: Fitur embedding dan ML pipeline di Neo4j GDS; arsitektur Vector DB eksternal dibahas di Buku 12.</p>
<h4>Keterkaitan</h4><p>Menghubungkan struktur graf dengan Vector Index (Bab 8D) dan studi kasus rekomendasi.</p>
<h4>Kesalahan umum</h4><p>Memasukkan label target atau relasi masa depan ke dalam graf proyeksi saat melatih Link Prediction (data leakage).</p>
  <p><strong>Sumber:</strong> Neo4j GDS Manual (2024): Machine Learning Pipelines and Graph Embeddings.</p>
</details>
</details>

<details>
<summary><h2>Bab 13: Ingest Data, ETL, dan Sinkronisasi Ekosistem Streaming</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas strategi memasukkan data ke Neo4j secara efisien sesuai skalanya, mulai dari `LOAD CSV` dan `neo4j-admin database import` untuk miliaran record awal hingga sinkronisasi real-time dari Kafka dan RDBMS.</p>
<details>
<summary><h3>A. Impor Awal Skala Miliaran: neo4j-admin database import</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu melakukan pemuatan awal (*initial bulk load*) jutaan hingga miliaran node dan relasi dalam hitungan menit menggunakan alat impor offline.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Mengapa `neo4j-admin database import` 10-50x lebih cepat daripada Cypher `CREATE`/`MERGE`</li>
<li>Format berkas CSV terpisah (`--nodes=Label=file.csv` dan `--relationships=TIPE=rel.csv`) beserta header tipe</li>
<li>Batasan: bekerja secara offline pada basis data baru/kosong</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Offline Bulk Import = penulisan langsung ke berkas record store biner Neo4j tanpa melewati parser Cypher, locking transaksi, atau Transaction Log; `:START_ID` / `:END_ID` = kolom penghubung relasi pada CSV impor.</p>
<h4>Rumus &amp; prosedur</h4><p>Perintah inti: `neo4j-admin database import full --nodes=Nasabah=nasabah.csv --relationships=TRANSFER=tx.csv --overwrite-destination neo4j` (lalu buat indeks/constraint setelahnya).</p>
<h4>Contoh &amp; latihan</h4><p>Kasus: Memuat 50 juta node dan 300 juta relasi lewat Cypher `UNWIND` memakan waktu 6 jam. Dengan `neo4j-admin database import full` pada server 16-core NVMe, seluruh graf selesai terbangun dalam 11 menit! Uji pemahaman: Mengapa indeks dan constraint sebaiknya dibuat *setelah* proses `neo4j-admin` atau sebelum `UNWIND`? -&gt; Pada `neo4j-admin`, indeks baru dibuat setelah impor selesai (karena impornya offline); sedangkan pada `UNWIND` + `MERGE` online, constraint unik wajib dibuat *sebelum* impor agar lookup `MERGE` cepat.</p>
<h4>Batas Cakupan</h4><p>Cakupan: Impor awal offline Neo4j 5.x.</p>
<h4>Keterkaitan</h4><p>Melengkapi teknik batching online `UNWIND` pada Bab 5E.</p>
<h4>Kesalahan umum</h4><p>Mencoba menjalankan `neo4j-admin database import full` pada basis data aktif yang sedang menyala atau untuk pembaruan inkremental harian.</p>
  <p><strong>Sumber:</strong> Neo4j Operations Manual (2024): Neo4j-admin database import.</p>
</details>
<details>
<summary><h3>B. LOAD CSV untuk Impor Menengah dan Pembersihan Data</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu menulis skrip `LOAD CSV WITH HEADERS` dikombinasikan dengan `IN TRANSACTIONS` untuk pemuatan data terstruktur berukuran ribuan hingga jutaan baris.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Penempatan berkas di folder `import/` (atau URL HTTP) sesuai `server.directories.import`</li>
<li>Konversi tipe eksplisit (`toInteger`, `toFloat`, `date`) karena semua kolom CSV dibaca sebagai string</li>
<li>Kombinasi wajib `CALL { WITH row ... } IN TRANSACTIONS OF 5000 ROWS`</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>LOAD CSV = perintah Cypher bawaan untuk membaca berkas CSV baris demi baris; Type Coercion = pengubahan tipe teks CSV menjadi numerik/boolean/temporal saat impor.</p>
<h4>Rumus &amp; prosedur</h4><p>Pola dua lintasan (Two-Pass): lintasan pertama membuat semua Node unik (`MERGE` + unique constraint), lintasan kedua membaca CSV relasi dan membuat sisi antar node yang sudah ada (menghindari `Eager` dan deadlock).</p>
<h4>Contoh &amp; latihan</h4><p>Kasus: Tim mengimpor 800.000 baris transaksi dari `file:///transaksi.csv`. Mereka menjalankan lintasan pertama untuk `MERGE (a:Akun {id: row.dari})` dan `MERGE (b:Akun {id: row.ke})`, lalu lintasan kedua membuat relasi `:TRANSFER` memakai `IN TRANSACTIONS OF 10000 ROWS` dalam 25 detik. Uji pemahaman: Apa yang terjadi jika sel CSV kosong pada kolom `diskon`? -&gt; `row.diskon` bernilai `null` (atau string kosong jika tidak di-trim); gunakan `CASE WHEN row.diskon IS NOT NULL THEN toFloat(row.diskon) END` agar aman.</p>
<h4>Batas Cakupan</h4><p>Cakupan: Utilitas `LOAD CSV` di Cypher 5.</p>
<h4>Keterkaitan</h4><p>Menerapkan penghindaran `Eager` dari Bab 9B.</p>
<h4>Kesalahan umum</h4><p>Membuat node sekaligus relasi dari satu CSV dalam satu lintasan tanpa constraint, sehingga memicu `NodeByLabelScan` jutaan kali.</p>
  <p><strong>Sumber:</strong> Neo4j Cypher Manual (2024): LOAD CSV and Importing Data.</p>
</details>
<details>
<summary><h3>C. Pipeline CDC dari RDBMS dan Integrasi Apache Kafka</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu menghubungkan basis data relasional ke Neo4j secara mendekati real-time menggunakan pola Change Data Capture (Debezium) dan Neo4j Kafka Connector.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Arsitektur CDC: PostgreSQL/MySQL -&gt; Debezium -&gt; topik Kafka -&gt; Neo4j Sink Connector</li>
<li>Menulis Cypher Sink template yang idempoten (`MERGE` berdasarkan kunci bisnis) untuk menangani event `INSERT`, `UPDATE`, dan `DELETE`</li>
<li>Penanganan urutan pesan per-kunci partisi Kafka agar relasi tidak dibuat sebelum nodenya ada</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>CDC (Change Data Capture) = penangkapan perubahan log transaksi RDBMS secara streaming; Sink Connector = konsumen Kafka Connect yang menerjemahkan event JSON/Avro menjadi transaksi Cypher `UNWIND` batch.</p>
<h4>Rumus &amp; prosedur</h4><p>Aturan keandalan CDC ke graf: partisi topik Kafka berdasarkan kunci entitas dan terapkan pola *dead-letter queue* (DLQ) atau `MERGE` placeholder node jika event relasi tiba lebih dulu dari event node.</p>
<h4>Contoh &amp; latihan</h4><p>Kasus: Aplikasi e-commerce tetap menyimpan transaksi di PostgreSQL, sementara Debezium mengirim event `orders` dan `order_items` ke Kafka. Neo4j Sink Connector menyerap 5.000 event/detik ke graf rekomendasi tanpa membebani PostgreSQL produksi. Uji pemahaman: Mengapa `MERGE` wajib dipakai di Cypher Sink template alih-alih `CREATE`? -&gt; Karena pengiriman Kafka bersifat *at-least-once*, sehingga pesan duplikat saat retry tidak boleh membuat node ganda.</p>
<h4>Batas Cakupan</h4><p>Cakupan: Pola integrasi streaming menuju Neo4j; konfigurasi rinci broker Kafka di luar cakupan.</p>
<h4>Keterkaitan</h4><p>Menghubungkan sistem RDBMS (Buku 01-06) ke ekosistem graf Neo4j (Bab 1E).</p>
<h4>Kesalahan umum</h4><p>Mengirim event mutasi ke Neo4j secara paralel tanpa memperhatikan urutan pembuatan node sebelum pembuatan relasi.</p>
  <p><strong>Sumber:</strong> Neo4j Kafka Connector Documentation (2024): CDC and Sink Patterns.</p>
</details>
<details>
<summary><h3>D. Menjaga Konsistensi Graf Saat Sinkronisasi dengan Sistem Sumber</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu mengelola penghapusan (*soft delete* vs *hard delete*) dan rekonsiliasi data antara basis data sumber dan Neo4j.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Penanganan tombstone CDC: menghapus atau menandai node `:Dihapus` dengan `DETACH DELETE`</li>
<li>Penggunaan properti `sync_version` atau `updated_at` untuk mencegah event lama menimpa data baru (out-of-order)</li>
<li>Audit rekonsiliasi berkala jumlah node dan cek integritas antara sumber dan graf</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Out-of-order guard = kondisi `WHERE coalesce(n.ver, 0) &lt;= row.ver` pada `MERGE`/`SET` agar event terlambat tidak menimpa status terbaru; Soft Delete = penambahan label `:Arsip` sebelum pembersihan terjadwal.</p>
<h4>Rumus &amp; prosedur</h4><p>Pola guard versi di Cypher: `MERGE (p:Produk {id: $id}) ON MATCH SET p += CASE WHEN coalesce(p.ver, 0) &lt; $ver THEN $props ELSE {} END`.</p>
<h4>Contoh &amp; latihan</h4><p>Kasus: Akibat gangguan jaringan singkat, dua pesan pembaruan harga dari sistem sumber tiba terbalik. Dengan pengecekan `p.ver &lt; $ver`, harga lama tidak menimpa harga baru di Neo4j. Uji pemahaman: Kapan `Soft Delete` (`SET n:Dihapus`) lebih aman daripada `DETACH DELETE` langsung pada sinkronisasi? -&gt; Saat node masih menjadi bagian dari rantai audit sejarah yang tidak boleh terputus.</p>
<h4>Batas Cakupan</h4><p>Cakupan: Tata kelola sinkronisasi data menuju Neo4j.</p>
<h4>Keterkaitan</h4><p>Melengkapi Subbab C dan Bab 5D.</p>
<h4>Kesalahan umum</h4><p>Menjalankan `DELETE` mentah saat event hapus tiba tanpa memikirkan relasi atau jejak audit graf.</p>
  <p><strong>Sumber:</strong> Kleppmann, M. (2017). Designing Data-Intensive Applications (Bab 11: Stream Processing). O'Reilly Media.</p>
</details>
<details>
<summary><h3>E. Alat Resmi Pendukung: Neo4j Data Importer dan Spark Connector</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu memilih alat visual untuk pemodelan awal (Neo4j Data Importer) serta Neo4j Connector for Apache Spark untuk pemrosesan big data terdistribusi.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Pemetaan visual CSV ke Node/Relasi tanpa menulis skrip menggunakan Neo4j Data Importer</li>
<li>Pembacaan dan penulisan paralel antara DataFrame Spark dan Neo4j via Spark Connector</li>
<li>Kapan memakai Spark Connector (transformasi analitik skala terabita) vs `UNWIND` Python sederhana</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Neo4j Data Importer = antarmuka web bebas-kode untuk memetakan CSV ke model LPG dan langsung mengimpornya; Spark Connector = pustaka resmi yang mempartisi pembacaan/penulisan Cypher secara paralel dari klaster Spark.</p>
<h4>Rumus &amp; prosedur</h4><p>Optimasi Spark Connector: selalu atur `batch.size` (misal 5.000) dan partisi ulang DataFrame berdasarkan kunci node target sebelum menulis agar menghindari deadlock penguncian node yang sama oleh dua eksekutor Spark.</p>
<h4>Contoh &amp; latihan</h4><p>Kasus: Tim Data Engineering memproses 200 GB log mentah di Spark menjadi tabel ringkas entitas dan relasi agregat, lalu menulis 15 juta relasi hasilnya ke Neo4j melalui Spark Connector dengan `partitions=1` atau partisi kunci terurut untuk menghindari deadlock. Uji pemahaman: Mengapa mempartisi DataFrame Spark secara acak saat menulis relasi ke Neo4j sering memicu `DeadlockDetectedException`? -&gt; Karena dua eksekutor berbeda dapat mencoba mengunci node hub yang sama secara bersamaan dalam urutan berlawanan.</p>
<h4>Batas Cakupan</h4><p>Cakupan: Alat ekosistem resmi Neo4j 5.x.</p>
<h4>Keterkaitan</h4><p>Menutup topik ingest data sebelum masuk ke High Availability dan Clustering di Bab 14.</p>
<h4>Kesalahan umum</h4><p>Menulis paralel dari 64 eksekutor Spark sekaligus ke graf dengan banyak supernode tanpa pengelompokan kunci.</p>
  <p><strong>Sumber:</strong> Neo4j Documentation (2024): Neo4j Data Importer and Connector for Apache Spark.</p>
</details>
</details>

<details>
<summary><h2>Bab 14: High Availability, Autonomous Clustering, dan Multi-Database</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas arsitektur klaster Neo4j Enterprise Edition 5.x yang menjamin ketersediaan tinggi dan skalabilitas baca melalui protokol konsensus Raft, Autonomous Clustering, serta fitur Multi-Database dan Composite Databases.</p>
<details>
<summary><h3>A. Arsitektur Klaster Berbasis Protokol Konsensus Raft</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu menjelaskan bagaimana Neo4j Clustering (sejak Causal Clustering hingga Autonomous Clustering di 5.x) memakai protokol Raft untuk menjamin konsistensi kuat (CP) dan keamanan tulis.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Perbedaan peran Primary (Leader + Follower dalam grup Raft) dan Secondary (read-replica asinkron)</li>
<li>Mekanisme pemilihan Leader Raft dan syarat kuorum Mayoritas (`floor(N/2) + 1`)</li>
<li>Mengapa klaster minimal membutuhkan 3 Primary server untuk toleransi kegagalan 1 node</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Raft = protokol konsensus terdistribusi berbasis leader yang menjamin setiap mutasi tercatat oleh mayoritas node Primary sebelum diakui; Causal Consistency = jaminan klien membaca hasil tulisannya sendiri lewat Bookmark.</p>
<h4>Rumus &amp; prosedur</h4><p>Rumus kuorum Primary Raft: Q = floor(N_primary / 2) + 1. Dengan 3 Primary, kuorum = 2 (tahan 1 node mati); dengan 5 Primary, kuorum = 3 (tahan 2 node mati).</p>
<h4>Contoh &amp; latihan</h4><p>Kasus: Klaster produksi memakai 3 Primary + 2 Secondary. Saat 1 Primary mengalami kegagalan hardware, 2 Primary tersisa tetap memenuhi kuorum (2 &gt;= 2) dan memilih Leader baru dalam &lt; 3 detik tanpa kehilangan 1 transaksi pun yang sudah di-commit. Uji pemahaman: Apa yang terjadi jika 2 dari 3 Primary server mati bersamaan? -&gt; Klaster kehilangan kuorum Raft dan beralih ke mode read-only (menolak seluruh operasi tulis) demi mencegah split-brain.</p>
<h4>Batas Cakupan</h4><p>Cakupan: Arsitektur klaster konsensus Raft pada Neo4j Enterprise 5.x.</p>
<h4>Keterkaitan</h4><p>Kontras menarik terhadap model AP tanpa leader pada Cassandra (Buku 09).</p>
<h4>Kesalahan umum</h4><p>Membangun klaster 2 Primary dengan anggapan sudah high availability, padahal matinya 1 node langsung menjatuhkan kuorum (floor(2/2)+1 = 2).</p>
  <p><strong>Sumber:</strong> Ongaro, D., &amp; Ousterhout, J. (2014). In Search of an Understandable Consensus Algorithm (Raft). USENIX ATC; Neo4j Operations Manual (2024).</p>
</details>
<details>
<summary><h3>B. Autonomous Clustering dan Topologi Database di Neo4j 5.x</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu mengelola penempatan database secara fleksibel pada klaster Neo4j 5.x menggunakan perintah `CREATE DATABASE ... TOPOLOGY` dan `ALTER DATABASE`.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Pergeseran dari konfigurasi statis Neo4j 4.x menuju Autonomous Clustering dinamis di 5.x</li>
<li>Mengatur jumlah replika Primary dan Secondary per database (`TOPOLOGY 3 PRIMARIES 2 SECONDARIES`)</li>
<li>Server tags, alokasi otomatis oleh klaster, dan perintah `ENABLE/REALLOCATE`</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Autonomous Clustering = arsitektur klaster Neo4j 5.x di mana setiap database logis dapat memiliki topologi dan jumlah replika berbeda di atas kolam server yang sama; Server Tag = label lokasi/kapasitas pada server klaster.</p>
<h4>Rumus &amp; prosedur</h4><p>Sintaks deklaratif 5.x: `CREATE DATABASE graf_fraud TOPOLOGY 3 PRIMARIES 2 SECONDARIES;`—Neo4j otomatis menempatkan replika pada server yang tersedia tanpa edit `neo4j.conf` manual.</p>
<h4>Contoh &amp; latihan</h4><p>Kasus: Satu klaster fisik berisi 6 server menampung dua database: `graf_utama` diset `3 PRIMARIES 3 SECONDARIES` untuk beban baca masif, sedangkan `graf_uji` diset `1 PRIMARY 0 SECONDARIES` agar hemat sumber daya. Uji pemahaman: Mengapa `ALTER DATABASE ... SET TOPOLOGY` lebih unggul daripada manajemen klaster manual 4.x? -&gt; Karena administrator dapat menambah atau memindahkan replika cukup lewat perintah Cypher di database `system` tanpa restart server.</p>
<h4>Batas Cakupan</h4><p>Cakupan: Manajemen topologi Autonomous Clustering Neo4j 5.x.</p>
<h4>Keterkaitan</h4><p>Melanjutkan dasar Raft di Subbab A.</p>
<h4>Kesalahan umum</h4><p>Menempatkan seluruh replika Primary pada satu rak fisik atau satu Availability Zone yang sama.</p>
  <p><strong>Sumber:</strong> Neo4j Operations Manual (2024): Autonomous Clustering and Server Management.</p>
</details>
<details>
<summary><h3>C. Causal Consistency dan Mekanisme Bookmark pada Driver</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu menjamin konsistensi *Read-Your-Own-Writes* ketika aplikasi menulis ke Primary Leader lalu segera membacanya dari Secondary read-replica.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Masalah replikasi asinkron: pembacaan langsung ke Secondary sesaat setelah commit di Leader bisa melihat data lama</li>
<li>Cara kerja `Bookmark`: token posisi transaksi Raft yang dikirim driver pada kueri baca berikutnya</li>
<li>Bagaimana `execute_query()` dan `Session` modern mengelola Bookmark secara otomatis</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Bookmark = penanda posisi log transaksi terakhir yang dilihat oleh suatu sesi klien; Read-Your-Own-Writes = jaminan klien pasti melihat efek mutasi yang baru saja ia lakukan.</p>
<h4>Rumus &amp; prosedur</h4><p>Alur Bookmark: (1) Sesi tulis menerima `bookmark_tx_105` usai commit di Leader, (2) Klien meneruskan `bookmark_tx_105` ke permintaan baca di Secondary, (3) Secondary menunggu hingga log internalnya &gt;= 105 sebelum mengeksekusi baca.</p>
<h4>Contoh &amp; latihan</h4><p>Kasus: Pengguna mengubah foto profil (tulis ke Leader) lalu langsung me-refresh halaman (baca ke Secondary). Dengan meneruskan Bookmark dari respons tulis ke sesi baca, Secondary menunggu ~5 ms agar log sinkron sehingga profil baru pasti tampil. Uji pemahaman: Mengapa `driver.execute_query()` lebih disukai daripada mengelola `BookmarkManager` manual? -&gt; Karena `execute_query()` secara default sudah mengaktifkan `BookmarkManager` internal antar-pemanggilan dalam satu instance driver.</p>
<h4>Batas Cakupan</h4><p>Cakupan: Konsistensi kausal pada klaster Neo4j.</p>
<h4>Keterkaitan</h4><p>Terhubung langsung dengan penggunaan Driver Bab 11.</p>
<h4>Kesalahan umum</h4><p>Mengaktifkan perutean baca ke Secondary untuk alur baca-tulis seketika tanpa menyertakan Bookmark.</p>
  <p><strong>Sumber:</strong> Neo4j Operations Manual (2024): Causal Consistency and Bookmarks.</p>
</details>
<details>
<summary><h3>D. Multi-Database dan Composite Databases untuk Federasi Graf</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu memisahkan beberapa graf terisolasi dalam satu DBMS (`CREATE DATABASE`) serta melakukan kueri gabungan lintas-graf menggunakan Composite Databases.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Isolasi data multi-tenant menggunakan Multi-Database (satu database per tenant/domain)</li>
<li>Penggabungan graf terdistribusi memakai `CREATE COMPOSITE DATABASE` dan `ALIAS`</li>
<li>Eksekusi kueri terfederasi dengan `USE compositedb.alias MATCH ...`</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Multi-Database = kemampuan menjalankan banyak basis data graf terpisah dalam satu instance/klaster Neo4j; Composite Database = basis data virtual (pengganti Fabric di 5.x) yang menyatukan beberapa basis data fisik menjadi satu titik kueri.</p>
<h4>Rumus &amp; prosedur</h4><p>Pola federasi: buat `CREATE COMPOSITE DATABASE hub_analitik`, tambahkan alias `CREATE ALIAS hub_analitik.pelanggan FOR DATABASE db_crm`, lalu jalankan `USE hub_analitik MATCH ...`.</p>
<h4>Contoh &amp; latihan</h4><p>Kasus: Perusahaan besar memisahkan graf `db_pelanggan` (100 juta node) dan `db_transaksi` (500 juta node) pada server terpisah demi batas memori Page Cache, lalu mengeksekusi kueri gabungan lintas-keduanya melalui Composite Database untuk investigasi kasus tertentu. Uji pemahaman: Kapan isolasi Multi-Database lebih baik daripada menaruh semua data dalam satu database dengan label berbeda? -&gt; Saat dibutuhkan isolasi penuh backup, kontrol akses RBAC terpisah, atau penghapusan cepat data per-tenant.</p>
<h4>Batas Cakupan</h4><p>Cakupan: Multi-Database dan Composite Databases Neo4j 5.x Enterprise.</p>
<h4>Keterkaitan</h4><p>Menjadi bagian dari arsitektur skalabilitas klaster bersama Subbab B.</p>
<h4>Kesalahan umum</h4><p>Membuat ratusan ribu database terpisah untuk tiap pengguna di satu instance Neo4j (setiap database punya overhead Page Cache, thread, dan transaction log sendiri).</p>
  <p><strong>Sumber:</strong> Neo4j Cypher Manual (2024): Managing Multiple Databases and Composite Databases.</p>
</details>
<details>
<summary><h3>E. Strategi Backup Online, Restore, dan Pemulihan Bencana Klaster</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu melakukan pencadangan konsisten secara online tanpa menghentikan trafik (`neo4j-admin database backup`) serta menguji pemulihannya.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Full backup vs Differential/Incremental backup pada Neo4j Enterprise Edition</li>
<li>Offline `dump`/`load` pada Neo4j Community Edition</li>
<li>Penyimpanan backup ke Object Storage (S3/GCS) dan uji coba pemulihan berkala (DR Drill)</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Online Backup = penyalinan konsisten berkas store dan transaction log tanpa menghentikan transaksi aktif; Incremental Backup = pencadangan hanya selisih transaksi sejak backup terakhir.</p>
<h4>Rumus &amp; prosedur</h4><p>Prosedur backup aman: jalankan `neo4j-admin database backup --from=secondary-ip:6362 --to-path=/backup neo4j` (menunjuk ke Secondary agar beban Leader OLTP tidak terganggu).</p>
<h4>Contoh &amp; latihan</h4><p>Kasus: Jadwal otomatis mengambil full backup tiap Minggu pukul 02.00 dan incremental backup tiap 6 jam dari server Secondary. Saat terjadi kesalahan penghapusan massal oleh skrip, tim melakukan `neo4j-admin database restore` ke titik sebelum insiden dalam 15 menit. Uji pemahaman: Mengapa backup klaster Enterprise sebaiknya diarahkan ke node Secondary, bukan Primary Leader? -&gt; Agar beban I/O disk dan jaringan selama pembacaan store backup tidak mengganggu latensi transaksi tulis di Leader.</p>
<h4>Batas Cakupan</h4><p>Cakupan: Prosedur backup dan pemulihan Neo4j 5.x.</p>
<h4>Keterkaitan</h4><p>Melengkapi kesiapan operasional bersama Bab 15.</p>
<h4>Kesalahan umum</h4><p>Menyalin langsung folder `data/databases/` dengan perintah `cp` OS saat Neo4j sedang menyala, yang menghasilkan berkas korup dan tidak konsisten.</p>
  <p><strong>Sumber:</strong> Neo4j Operations Manual (2024): Backup and Restore Operations.</p>
</details>
</details>

<details>
<summary><h2>Bab 15: Operasional Produksi, Monitoring Metrik, dan Penyetelan Performa</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas pengelolaan klaster Neo4j di lingkungan produksi sehari-hari, mencakup pemantauan metrik Page Cache, GC, transaksi, serta langkah sistematis mendiagnosis penurunan performa.</p>
<details>
<summary><h3>A. Metrik Kritis: Page Cache Hit Ratio, Heap GC, dan Transaction Rate</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu memantau metrik kesehatan Neo4j melalui endpoint Prometheus (`/metrics`) dan dasbor Grafana untuk mendeteksi gejala penurunan sebelum terjadi outage.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Target sehat `page_cache_hit_ratio` (&gt; 98% untuk beban kerja OLTP berlatensi rendah)</li>
<li>Pemantauan durasi jeda JVM GC (`vm_gc_time`) dan persentase pemakaian heap</li>
<li>Pelacakan `cypher_replan_events` dan antrean koneksi Bolt (`bolt_connections_opened`)</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Page Cache Hit Ratio = rasio pembacaan halaman yang ditemukan langsung di RAM dibanding harus membaca disk (`hits / (hits + faults)`); Replan Event = kompilasi ulang rencana Cypher akibat perubahan statistik graf.</p>
<h4>Rumus &amp; prosedur</h4><p>Ambang peringatan SRE: alert jika Page Cache Hit Ratio &lt; 95% secara persisten, jeda GC &gt; 200 ms, atau `bolt_threads_active` mendekati batas `server.bolt.thread_pool_max_size`.</p>
<h4>Contoh &amp; latihan</h4><p>Kasus: Dasbor Prometheus memperlihatkan `page_cache_hit_ratio` turun dari 99,2% ke 81% setelah pertumbuhan data 3 bulan melampaui alokasi `pagecache.size`. Penambahan RAM dan penyesuaian `pagecache.size` langsung memulihkan latensi p99 dari 65 ms ke 3 ms. Uji pemahaman: Apa arti lonjakan metrik `bolt_connections_idle` dan `pool_exhausted` di sisi driver? -&gt; Aplikasi membuka terlalu banyak sesi paralel melebihi batas pool atau lupa menutup transaksi/sesi.</p>
<h4>Batas Cakupan</h4><p>Cakupan: Observabilitas dan pemantauan metrik Neo4j 5.x.</p>
<h4>Keterkaitan</h4><p>Menghubungkan alokasi memori (Bab 2B) dengan operasi nyata produksi.</p>
<h4>Kesalahan umum</h4><p>Hanya memantau utilisasi CPU OS tanpa memantau Page Cache faults dan jeda GC JVM.</p>
  <p><strong>Sumber:</strong> Neo4j Operations Manual (2024): Monitoring with Prometheus and Metrics Reference.</p>
</details>
<details>
<summary><h3>B. Analisis Query Log dan Penemuan Kueri Lambat</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu mengaktifkan `query.log` secara selektif untuk menangkap kueri lambat atau kueri ber-alokasi memori tinggi di produksi.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Pengaturan `db.logs.query.enabled=INFO` dan `db.logs.query.threshold=500ms`</li>
<li>Membaca informasi log: `elapsedTimeMs`, `planningTimeMs`, `allocatedBytes`, dan `pageHits/pageFaults`</li>
<li>Melacak kueri bermasalah langsung dengan `SHOW TRANSACTIONS` dan `query.log`</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Query Log = catatan terstruktur eksekusi Cypher yang melampaui ambang waktu tertentu; `allocatedBytes` = total memori heap yang dialokasikan selama satu eksekusi kueri.</p>
<h4>Rumus &amp; prosedur</h4><p>Konfigurasi produksi aman: set `db.logs.query.enabled=INFO` dengan `db.logs.query.threshold=200ms` (bukan `0ms` agar disk log tidak penuh oleh jutaan kueri cepat) serta `obfuscate_literals=true` bila berisi data sensitif.</p>
<h4>Contoh &amp; latihan</h4><p>Kasus: Log mencatat kueri dengan `elapsedTimeMs: 4200, pageFaults: 85000, allocatedBytes: 940000000` (940 MB heap!). Inspeksi via `PROFILE` menemukan adanya `CartesianProduct` tersembunyi akibat typo nama variabel di `MATCH`. Uji pemahaman: Mengapa `db.logs.query.parameter_logging_enabled` perlu dipertimbangkan hati-hati di produksi? -&gt; Karena mencatat parameter input mentah ke berkas log dapat mengekspos data pribadi (PII) atau kredensial pengguna.</p>
<h4>Batas Cakupan</h4><p>Cakupan: Audit kueri lambat di Neo4j 5.x.</p>
<h4>Keterkaitan</h4><p>Berhubungan langsung dengan `PROFILE` (Bab 9A) dan kepatuhan privasi (Bab 17).</p>
<h4>Kesalahan umum</h4><p>Menyalakan logging *seluruh* kueri (`threshold=0ms`) di server ber-10.000 QPS yang langsung menjenuhkan I/O disk.</p>
  <p><strong>Sumber:</strong> Neo4j Operations Manual (2024): Query Logging and Diagnostics.</p>
</details>
<details>
<summary><h3>C. Pemeliharaan Store: Defragmentasi, Compact Store, dan Statistik</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu menjaga efisiensi ukuran berkas di disk dan akurasi statistik perencana kueri (`Cost-Based Optimizer`) saat graf mengalami banyak penghapusan.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Mengapa penghapusan jutaan node/relasi meninggalkan lubang kosong di berkas record store</li>
<li>Penggunaan `neo4j-admin database copy --compact-node-store` untuk memadatkan store secara offline</li>
<li>Pembaruan statistik indeks (`db.index.fulltext` / `apoc` / pemeliharaan indeks) untuk akurasi CBO</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Store Compaction (Offline Copy) = pembuatan salinan bersih berkas database yang membuang ruang kosong bekas record terhapus dan merapatkan ID fisik; Graph Statistics = penghitung jumlah node per label dan relasi per pola.</p>
<h4>Rumus &amp; prosedur</h4><p>Kapan menjalankan compaction offline: hanya jika rasio ruang kosong bekas `DELETE` besar melampaui 30-40% dan memboroskan Page Cache (karena halaman 8 KB menjadi jarang terisi).</p>
<h4>Contoh &amp; latihan</h4><p>Kasus: Setelah membersihkan 60% data historis lama lewat `DETACH DELETE`, ukuran berkas store tetap 90 GB. Tim menjalankan `neo4j-admin database copy --compact-node-store` ke salinan baru, menyusutkan ukuran menjadi 38 GB dan meningkatkan efisiensi Page Cache secara drastis. Uji pemahaman: Apakah `neo4j-admin database copy` dapat dijalankan saat database target sedang melayani trafik tulis? -&gt; Tidak, proses pemadatan store dengan `copy` dilakukan offline atau pada salinan terpisah sebelum ditukar.</p>
<h4>Batas Cakupan</h4><p>Cakupan: Pemeliharaan penyimpanan Neo4j 5.x.</p>
<h4>Keterkaitan</h4><p>Melengkapi arsitektur record store di Bab 2A.</p>
<h4>Kesalahan umum</h4><p>Menghapus 80% isi graf lalu heran mengapa ukuran folder `data/databases/neo4j` di disk tidak langsung mengecil.</p>
  <p><strong>Sumber:</strong> Neo4j Operations Manual (2024): Database Copy and Store Compaction.</p>
</details>
<details>
<summary><h3>D. Penyediaan Infrastruktur, Storage NVMe, dan Konfigurasi Linux</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu menyiapkan sistem operasi Linux dan perangkat keras NVMe agar tidak membatasi kinerja Page Cache maupun Transaction Log.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Pemilihan NVMe SSD ber-IOPS tinggi dan sistem berkas `ext4` atau `xfs` dengan opsi `noatime`</li>
<li>Penonaktifan `transparent_hugepage` dan pengaturan `vm.swappiness=1` serta batas `ulimit -n` (file descriptors &gt;= 40000)</li>
<li>Konfigurasi `page_cache_warmup` pada Enterprise Edition untuk memulihkan cache cepat usai restart</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>THP (Transparent Huge Pages) = fitur kernel Linux yang sering memicu jeda alokasi memori pada database JVM; `nofile` limit = batas maksimum berkas terbuka yang wajib &gt;= 40.000 untuk Neo4j.</p>
<h4>Rumus &amp; prosedur</h4><p>Checklist Linux wajib sebelum start Neo4j: `ulimit -n 65536`, `vm.swappiness = 1`, nonaktifkan THP, dan pastikan direktori `data` serta `transactions` berada di volume NVMe cepat.</p>
<h4>Contoh &amp; latihan</h4><p>Kasus: Server baru sering mengalami error `Too many open files` saat klaster sibuk melakukan checkpoint dan membuka segmen indeks Lucene. Menaikkan `LimitNOFILE=65536` di systemd unit Neo4j menyelesaikan masalah permanen. Uji pemahaman: Apa fungsi `db.memory.pagecache.warmup.enable=true`? -&gt; Mencatat halaman mana saja yang sering diakses sebelum shutdown dan memuatnya kembali ke Page Cache saat startup agar tidak mengalami cold-cache latency.</p>
<h4>Batas Cakupan</h4><p>Cakupan: Persiapan OS dan infrastruktur untuk Neo4j.</p>
<h4>Keterkaitan</h4><p>Sejalan dengan praktik Linux produksi basis data lain namun spesifik ke parameter Neo4j.</p>
<h4>Kesalahan umum</h4><p>Membiarkan `ulimit -n` pada default 1024 di Linux produksi.</p>
  <p><strong>Sumber:</strong> Neo4j Operations Manual (2024): Linux File System Tuning and System Requirements.</p>
</details>
<details>
<summary><h3>E. Upgrade Versi Neo4j 4.x ke 5.x dan Migrasi Format Store</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu merencanakan jalur upgrade aman dari Neo4j 4.4 LTS menuju Neo4j 5.x termasuk pembaruan indeks lama dan sintaks Cypher.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Langkah prasyarat: backup penuh, audit sintaks Cypher 5 (menghapus `CREATE INDEX ON` &amp; `id()`), dan cek kompatibilitas APOC/GDS</li>
<li>Menjalankan `neo4j-admin database migrate` untuk mengubah format store 4.x ke 5.x</li>
<li>Pengujian regresi rencana kueri dan performa sebelum cutover produksi</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Store Migration = konversi format metadata dan indeks internal dari rilis mayor lama ke baru (`db.format: aligned` atau `block`); Rolling Upgrade = pembaruan node satu per satu di dalam rilis minor seri 5.x.</p>
<h4>Rumus &amp; prosedur</h4><p>Catatan penting: upgrade antar-versi *minor* di dalam keluarga 5.x dapat dilakukan rolling tanpa downtime di klaster, sedangkan lompatan *mayor* dari 4.4 ke 5.x memerlukan migrasi terencana dan pembaruan driver ke versi 5.x.</p>
<h4>Contoh &amp; latihan</h4><p>Kasus: Tim menguji upgrade dump 4.4 ke 5.x di staging, menemukan 4 kueri yang masih memakai B-Tree index hint lama dan `size((a)-[:R]-&gt;())`. Setelah memperbarui sintaks menjadi `Range Index` dan `COUNT {}`, migrasi produksi berjalan mulus. Uji pemahaman: Mengapa plugin `apoc` dan `graph-data-science` harus diganti dengan versi yang cocok tepat dengan versi Neo4j target saat upgrade? -&gt; Karena plugin menggunakan API internal JVM Neo4j yang terikat ketat pada versi rilis.</p>
<h4>Batas Cakupan</h4><p>Cakupan: Prosedur upgrade ke Neo4j 5.x.</p>
<h4>Keterkaitan</h4><p>Menghubungkan evolusi Neo4j 5.x (Bab 1D) dengan operasional klaster (Bab 14).</p>
<h4>Kesalahan umum</h4><p>Menjalankan `neo4j:5` langsung di atas folder data 4.4 tanpa mengaktifkan `server.db.allow_upgrade` atau menjalankan `neo4j-admin database migrate`.</p>
  <p><strong>Sumber:</strong> Neo4j Upgrade and Migration Guide (2024): Upgrading from Neo4j 4.4 to 5.</p>
</details>
</details>

<details>
<summary><h2>Bab 16: Knowledge Graph, Ontologi Ringan, dan Integrasi GraphRAG</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas pembangunan Knowledge Graph (KG) modern di Neo4j, pemodelan taksonomi dan resolusi entitas, serta integrasi Neo4j dengan Large Language Models (LLM) melalui pola GraphRAG.</p>
<details>
<summary><h3>A. Arsitektur Knowledge Graph di Atas Labeled Property Graph</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu merancang Knowledge Graph perusahaan yang menyatukan berbagai sumber data heterogen (dokumen, database, API) ke dalam satu jaringan entitas yang saling terhubung.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Komponen KG: entitas inti, taksonomi (`:IS_A` / `:BAGIAN_DARI`), dan relasi semantik lintas-domain</li>
<li>Menggabungkan data terstruktur (RDBMS) dan hasil ekstraksi teks tak terstruktur (NER) ke dalam satu graf</li>
<li>Menjaga asal-usul fakta (provenance) dengan properti sumber dan tingkat kepercayaan</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Knowledge Graph = jaringan entitas dunia nyata beserta deskripsi semantik hubungannya; Provenance = pelacakan sumber dokumen dan tanggal ekstraksi untuk setiap fakta/relasi di KG.</p>
<h4>Rumus &amp; prosedur</h4><p>Pola provenance aman: simpan `sumber_dokumen` dan `confidence` pada relasi atau hubungkan fakta ke node `:DokumenSumber` agar setiap klaim dapat diaudit kembali.</p>
<h4>Contoh &amp; latihan</h4><p>Kasus: Perusahaan energi menyatukan data aset pipa, laporan inspeksi PDF, dan catatan insiden ke dalam satu KG di Neo4j. Teknisi dapat langsung menelusuri hubungan dari gejala kebocoran -&gt; komponen katup -&gt; pemasok -&gt; kontrak perawatan dalam satu kueri. Uji pemahaman: Mengapa menyimpan provenance di KG penting saat dipakai oleh sistem AI? -&gt; Untuk mencegah halusinasi dengan memberi rujukan sumber asli bagi setiap fakta yang ditarik.</p>
<h4>Batas Cakupan</h4><p>Cakupan: Desain Knowledge Graph praktis di Neo4j.</p>
<h4>Keterkaitan</h4><p>Menghubungkan pemodelan graf Bab 3 dengan aplikasi AI modern di Subbab C-E.</p>
<h4>Kesalahan umum</h4><p>Mengekstrak ribuan entitas dari teks tanpa normalisasi nama sehingga 'PT Telkom' dan 'Telkom Indonesia' menjadi dua node terpisah.</p>
  <p><strong>Sumber:</strong> Hogan, A., et al. (2021). Knowledge Graphs. ACM Computing Surveys, 54(4), 1-37; Neo4j Developer Guides.</p>
</details>
<details>
<summary><h3>B. Entity Resolution dan Penggabungan Entitas Lintas Sumber</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu menyatukan entitas duplikat dari berbagai sistem sumber di dalam Neo4j menggunakan aturan pencocokan deterministik dan algoritma kesamaan graf.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Tantangan duplikasi: perbedaan ejaan nama, alamat, atau ID eksternal yang berbeda antar-departemen</li>
<li>Pemakaian simpul perantara pengenal (`:Email`, `:NomorHP`, `:NPWP`) dan `gds.wcc` untuk menyatukan klaster identitas</li>
<li>Penggabungan aman dua node menggunakan `apoc.refactor.mergeNodes`</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Entity Resolution = proses mengenali dan menyatukan beberapa catatan yang merujuk pada entitas dunia nyata yang sama; Canonical Entity = node induk tunggal hasil penggabungan.</p>
<h4>Rumus &amp; prosedur</h4><p>Prosedur merge aman: pilih node pemenang, pindahkan seluruh relasi masuk/keluar, gabungkan array ID eksternal (`external_ids`), lalu hapus node duplikat via `apoc.refactor.mergeNodes([n1, n2], {properties: 'combine'})`.</p>
<h4>Contoh &amp; latihan</h4><p>Kasus: Data CRM dan data layanan purnajual memiliki 120.000 pelanggan yang tumpang tindih dengan ID berbeda. Dengan menghubungkan keduanya ke node `:Email` bersama lalu menjalankan WCC + `apoc.refactor.mergeNodes`, tim menyatukan 35.000 profil ganda menjadi satu pandangan 360 derajat. Uji pemahaman: Mengapa membuat node `:Pengenal` terpisah lebih fleksibel daripada langsung menimpa node? -&gt; Karena memungkinkan pelacakan histori penggabungan dan pemisahan kembali jika ditemukan kesalahan pencocokan.</p>
<h4>Batas Cakupan</h4><p>Cakupan: Entity resolution berbasis graf di Neo4j.</p>
<h4>Keterkaitan</h4><p>Memanfaatkan `gds.wcc` dari Bab 12C dan APOC dari Bab 6D.</p>
<h4>Kesalahan umum</h4><p>Menjalankan `mergeNodes` tanpa strategi resolusi konflik properti sehingga nilai terbaru tertimpa nilai lama.</p>
  <p><strong>Sumber:</strong> Neo4j Developer Guides (2024): Entity Resolution with Neo4j and GDS.</p>
</details>
<details>
<summary><h3>C. Pola GraphRAG: Memadukan Vector Index dan Traversal Graf</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu membangun alur Retrieval-Augmented Generation berbasis graf (GraphRAG) di Neo4j untuk menjawab pertanyaan kompleks multi-dokumen yang gagal dijawab oleh RAG vektor murni.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Kelemahan RAG vektor murni (chunk terisolasi kehilangan konteks struktural dan hubungan lintas-dokumen)</li>
<li>Pola Retriever GraphRAG: `db.index.vector.queryNodes` -&gt; ekspansi 1-2 hop ke entitas dan ringkasan terkait</li>
<li>Pemodelan `(:Dokumen)-[:MEMILIKI_CHUNK]-&gt;(:Chunk)-[:MENYEBUT]-&gt;(:Entitas)` di Neo4j</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>GraphRAG = arsitektur RAG yang memanfaatkan struktur graf untuk memperkaya konteks yang ditarik LLM; Lexical Graph = graf struktur dokumen-bagian-chunk; Domain Graph = graf entitas-relasi yang diekstrak dari teks.</p>
<h4>Rumus &amp; prosedur</h4><p>Kueri GraphRAG gabungan: (1) Cari top-5 `:Chunk` via `db.index.vector.queryNodes`, (2) Ikuti `[:MENYEBUT]-&gt;(e:Entitas)&lt;-[:MENYEBUT]-(tetangga)` atau relasi antar-entitas 1-2 hop, (3) Susun konteks teks + fakta graf ke prompt LLM.</p>
<h4>Contoh &amp; latihan</h4><p>Kasus: Pertanyaan "Proyek mana saja yang terdampak jika pemasok chip X terlambat?" tidak terjawab oleh kemiripan vektor chunk tunggal. Dengan GraphRAG di Neo4j, pencarian vektor menemukan node `:Pemasok {nama:'X'}` lalu traversal 3-hop `[:MEMASOK]-&gt;(:Komponen)&lt;-[:MEMAKAI]-(:Proyek)` memberi jawaban lengkap 100% akurat. Uji pemahaman: Apa batas cakupan Neo4j dalam arsitektur ini dibanding Buku 12? -&gt; Buku 10 fokus pada lapisan graf, Vector Index internal Neo4j, dan traversal konteksnya, sementara arsitektur Vector DB khusus skala masif dan teori embedding mendalam dibahas di Buku 12.</p>
<h4>Batas Cakupan</h4><p>Cakupan: Pola GraphRAG di Neo4j 5.x; teori Vector DB khusus dibahas di Buku 12.</p>
<h4>Keterkaitan</h4><p>Mengintegrasikan Vector Index (Bab 8D) dengan Knowledge Graph (Subbab A).</p>
<h4>Kesalahan umum</h4><p>Mengembalikan seluruh subgraf ribuan karakter ke prompt LLM tanpa penyaringan hop atau batas token.</p>
  <p><strong>Sumber:</strong> Neo4j GraphRAG Documentation (2024): GraphRAG Patterns and Retrievers.</p>
</details>
<details>
<summary><h3>D. Ekstraksi Graf Otomatis dari Teks dan Text2Cypher yang Aman</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu memahami teknik ekstraksi entitas-relasi menggunakan LLM menjadi skema graf terkendali serta pengamanan pola *Text2Cypher*.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Penerapan *schema-guided extraction* (memberi daftar label &amp; relasi yang diizinkan ke LLM saat membangun KG)</li>
<li>Pola *Text2Cypher* untuk menerjemahkan pertanyaan bahasa alami menjadi kueri Cypher baca-saja</li>
<li>Guardrail wajib Text2Cypher: akun `READ-ONLY`, validasi sintaks via `EXPLAIN`, dan batas `LIMIT`</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Schema-Guided Extraction = pembatasan ekstraksi entitas/relasi oleh LLM agar mematuhi ontologi/skema target; Text2Cypher = generasi kueri Cypher dinamis oleh LLM berdasarkan skema `db.schema.visualization()`.</p>
<h4>Rumus &amp; prosedur</h4><p>Lapisan pengaman Text2Cypher wajib: (1) Eksekusi dengan role database `reader` (mustahil melakukan `CREATE`/`DELETE`), (2) Jalankan `EXPLAIN` terlebih dahulu untuk memblokir error sintaks, (3) Paksakan timeout transaksi pendek (misal 5 detik).</p>
<h4>Contoh &amp; latihan</h4><p>Kasus: Asisten analitik internal memakai Text2Cypher agar manajer bisnis bisa bertanya dalam Bahasa Indonesia. Karena kueri dijalankan melalui sesi `RoutingControl.READ` dengan role `reader` dan `db.transaction.timeout=5s`, kueri halusinasi tidak pernah merusak data maupun menggantung server. Uji pemahaman: Mengapa memberi prompt daftar skema (`Node labels`, `Relationship types`, `Properties`) wajib pada Text2Cypher? -&gt; Tanpa informasi skema aktual, LLM akan mengarang nama label dan tipe relasi yang tidak ada di basis data.</p>
<h4>Batas Cakupan</h4><p>Cakupan: Integrasi LLM-ke-Neo4j yang aman.</p>
<h4>Keterkaitan</h4><p>Melengkapi pola GraphRAG pada Subbab C.</p>
<h4>Kesalahan umum</h4><p>Menghubungkan hasil kueri Text2Cypher dari LLM ke koneksi database bersuperuser `neo4j` (admin).</p>
  <p><strong>Sumber:</strong> Neo4j GenAI Ecosystem (2024): LLM Graph Builder and Safe Text2Cypher.</p>
</details>
<details>
<summary><h3>E. Tata Kelola, Kualitas, dan Pemeliharaan Knowledge Graph</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu menjaga agar Knowledge Graph tetap akurat, bersih dari entitas usang, dan relevan sepanjang waktu.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Mendeteksi inkonsistensi ontologi dan simpul yatim secara berkala</li>
<li>Menangani kedaluwarsa fakta (temporal validity `valid_from` / `valid_to`) alih-alih menimpa sejarah</li>
<li>Pengukuran metrik kualitas KG: cakupan entitas, kepadatan relasi, dan rasio duplikat</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Temporal Validity = pencatatan rentang waktu berlakunya suatu relasi di KG agar fakta historis tidak hilang saat fakta baru muncul; KG Governance = disiplin pemeliharaan kualitas struktur dan konten graf.</p>
<h4>Rumus &amp; prosedur</h4><p>Aturan pembaruan fakta KG: saat jabatan CEO berubah, tutup relasi lama dengan `SET r.valid_to = date()` dan buat relasi baru `{valid_from: date()}`, jangan langsung `DELETE r` bila sejarah diperlukan.</p>
<h4>Contoh &amp; latihan</h4><p>Kasus: KG korporasi menyimpan riwayat kepemilikan anak perusahaan dengan `valid_from` dan `valid_to`. Kueri investigasi tahun 2022 tetap dapat merekonstruksi struktur kepemilikan tepat pada tahun tersebut. Uji pemahaman: Mengapa membuang node yatim yang tidak lagi terhubung ke entitas aktif perlu dijadwalkan rutin? -&gt; Agar indeks dan Page Cache tidak dipenuhi sisa entitas mati hasil pembaruan dokumen lama.</p>
<h4>Batas Cakupan</h4><p>Cakupan: Pemeliharaan jangka panjang KG di Neo4j.</p>
<h4>Keterkaitan</h4><p>Menghubungkan pemodelan temporal (Bab 3D) dengan Knowledge Graph.</p>
<h4>Kesalahan umum</h4><p>Menimpa fakta lama tanpa stempel waktu sehingga KG tidak mampu menjawab pertanyaan historis.</p>
  <p><strong>Sumber:</strong> Hogan, A., et al. (2021). Knowledge Graphs. ACM Computing Surveys, 54(4).</p>
</details>
</details>

<details>
<summary><h2>Bab 17: Keamanan Graf, Kontrol Akses (RBAC), dan Kepatuhan Regulasi</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan pengamanan menyeluruh pada Neo4j Enterprise 5.x, mulai dari enkripsi TLS Bolt/HTTP, RBAC tingkat label dan properti (Fine-Grained Access Control), audit logging, hingga pemenuhan UU PDP Indonesia.</p>
<details>
<summary><h3>A. Enkripsi Jaringan: TLS Bolt, HTTPS, dan Komunikasi Antar-Klaster</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu mengamankan seluruh jalur komunikasi antara klien, browser, dan antar-server klaster Neo4j dengan TLS 1.2/1.3.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Konfigurasi `server.bolt.tls_level=REQUIRED` dan sertifikat PKI pada `conf/certificates/`</li>
<li>Mengaktifkan `dbms.ssl.policy.cluster` untuk enkripsi Raft dan replikasi antar-node klaster</li>
<li>Pemakaian skema `neo4j+s://` (CA terpercaya) pada driver klien</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Bolt TLS = enkripsi saluran biner port 7687; Cluster TLS = enkripsi lalu lintas konsensus Raft dan streaming backup antar-anggota klaster; `neo4j+s://` = URI driver dengan verifikasi sertifikat penuh.</p>
<h4>Rumus &amp; prosedur</h4><p>Konfigurasi minimum produksi: atur `server.bolt.tls_level=REQUIRED`, nonaktifkan HTTP biasa (`server.http.enabled=false`), dan aktifkan hanya HTTPS (`server.https.enabled=true`).</p>
<h4>Contoh &amp; latihan</h4><p>Kasus: Klaster fintech menonaktifkan koneksi plaintext di `neo4j.conf`, memasang sertifikat Let's Encrypt/PKI internal untuk Bolt dan Cluster, sehingga seluruh traversal data nasabah antar-node di cloud terenkripsi penuh. Uji pemahaman: Apa perbedaan `neo4j+s://` dan `neo4j+ssc://` di URI driver Neo4j? -&gt; `+s` memverifikasi rantai sertifikat terhadap CA terpercaya (wajib di produksi), sedangkan `+ssc` menerima sertifikat self-signed (hanya untuk pengembangan).</p>
<h4>Batas Cakupan</h4><p>Cakupan: Keamanan transport jaringan Neo4j 5.x.</p>
<h4>Keterkaitan</h4><p>Prasyarat keamanan infrastruktur sebelum membuka akses RBAC di Subbab B.</p>
<h4>Kesalahan umum</h4><p>Memakai `neo4j+ssc://` atau mematikan TLS di produksi karena malas mengelola pembaruan sertifikat.</p>
  <p><strong>Sumber:</strong> Neo4j Operations Manual (2024): SSL/TLS Framework Configuration.</p>
</details>
<details>
<summary><h3>B. RBAC Tingkat Halus: Kontrol Akses Label, Relasi, dan Properti</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu menerapkan Role-Based Access Control (RBAC) di Neo4j Enterprise untuk membatasi pengguna hanya membaca label atau properti tertentu.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Peran bawaan (`PUBLIC`, `reader`, `editor`, `publisher`, `architect`, `admin`) dan pembuatan role kustom</li>
<li>Pemberian izin tingkat halus: `GRANT TRAVERSE`, `READ {properti}`, dan `DENY READ {gaji}`</li>
<li>Integrasi autentikasi eksternal (LDAP / OIDC SSO) pada Enterprise Edition</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>FGAC (Fine-Grained Access Control) = pembatasan hak akses di dalam satu database graf hingga ke tingkat label node, tipe relasi, dan nama properti tertentu; `DENY` = aturan penolakan tegas yang selalu menang atas `GRANT`.</p>
<h4>Rumus &amp; prosedur</h4><p>Contoh kebijakan HR: `GRANT TRAVERSE ON GRAPH hr NODES * TO analis; GRANT READ {*} ON GRAPH hr NODES * TO analis; DENY READ {gaji, nik} ON GRAPH hr NODES Karyawan TO analis;`.</p>
<h4>Contoh &amp; latihan</h4><p>Kasus: Tim analitik bisnis perlu melihat struktur organisasi dan proyek di graf HR, tetapi dilarang melihat kolom `gaji` dan `nik`. Dengan `DENY READ {gaji, nik}`, kueri `MATCH (k:Karyawan) RETURN k.nama` berhasil, sedangkan `RETURN k.gaji` langsung ditolak atau disembunyikan sesuai hak akses. Uji pemahaman: Mengapa aturan `DENY` selalu mengalahkan `GRANT` pada RBAC Neo4j? -&gt; Untuk menerapkan prinsip keamanan *fail-safe* sehingga larangan eksplisit tidak bisa bocor akibat penggabungan beberapa role.</p>
<h4>Batas Cakupan</h4><p>Cakupan: RBAC Enterprise Edition Neo4j 5.x.</p>
<h4>Keterkaitan</h4><p>Mendukung isolasi data sensitif dan Text2Cypher aman (Bab 16D).</p>
<h4>Kesalahan umum</h4><p>Memberikan role `admin` kepada seluruh layanan microservice aplikasi alih-alih membuat role spesifik berhak minimum (least privilege).</p>
  <p><strong>Sumber:</strong> Neo4j Cypher Manual (2024): Access Control and Fine-Grained Privileges.</p>
</details>
<details>
<summary><h3>C. Security Logging, Audit Aktivitas, dan Deteksi Penyalahgunaan</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu mengaktifkan `security.log` dan audit log kueri untuk melacak upaya login gagal, perubahan hak akses, dan aktivitas mencurigakan.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Pemantauan `logs/security.log` untuk kejadian autentikasi sukses/gagal dan modifikasi role/user</li>
<li>Korelasi antara `security.log` dan `query.log` menggunakan identitas pengguna dan ID transaksi</li>
<li>Penerusan log ke SIEM perusahaan dengan format terstruktur JSON</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Security Log = log khusus peristiwa autentikasi dan otorisasi; Structured JSON Logging = format log `format: json` agar mudah diindeks sistem pemantauan keamanan (SIEM).</p>
<h4>Rumus &amp; prosedur</h4><p>Aktifkan `server.logs.config.format=JSON` atau arahkan agen log ke `security.log` dan `query.log` untuk mendeteksi anomali seperti lonjakan `failed authentication` atau ekspor massal.</p>
<h4>Contoh &amp; latihan</h4><p>Kasus: SIEM mendeteksi 50 kali percobaan login gagal ke akun `neo4j` dari IP tak dikenal dalam 1 menit di `security.log`, lalu tim keamanan segera memblokir IP tersebut dan mengaudit sesi aktif via `SHOW TRANSACTIONS`. Uji pemahaman: Mengapa akun default `neo4j` tidak boleh dipakai oleh aplikasi maupun dibiarkan dengan password standar? -&gt; Karena nama user `neo4j` menjadi target pertama serangan brute-force dan memiliki hak superuser penuh.</p>
<h4>Batas Cakupan</h4><p>Cakupan: Pencatatan keamanan di Neo4j 5.x.</p>
<h4>Keterkaitan</h4><p>Melengkapi query logging operasional di Bab 15B.</p>
<h4>Kesalahan umum</h4><p>Mengabaikan rotasi dan pemantauan `security.log` sampai terjadi kebocoran data.</p>
  <p><strong>Sumber:</strong> Neo4j Operations Manual (2024): Security Logging and Auditing.</p>
</details>
<details>
<summary><h3>D. Enkripsi At-Rest dan Pemenuhan Hak Hapus UU PDP Indonesia</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu merancang kepatuhan penyimpanan data pribadi di graf Neo4j terhadap Undang-Undang Nomor 27 Tahun 2022 (UU PDP).</p>
<h4>Poin bahasan</h4>
<ul>
<li>Enkripsi volume disk (`LUKS`/`dm-crypt`/cloud KMS) untuk record store, transaction log, dan backup</li>
<li>Eksekusi Hak Penghapusan (Right to Erasure) di graf: `DETACH DELETE` vs anonimisasi (pseudonymization) agar topologi graf tetap utuh</li>
<li>Kebijakan retensi transaction log dan rotasi backup lama agar data terhapus tidak tersisa di arsip</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Pseudonymization = penggantian properti pengenal pribadi (nama, NIK, email) dengan token acak atau null sementara struktur relasi anonim tetap dipertahankan untuk analitik statistik; Right to Erasure = hak subjek data meminta penghapusan data pribadi.</p>
<h4>Rumus &amp; prosedur</h4><p>Pilihan strategi penghapusan UU PDP pada graf: (1) Hapus fisik penuh `DETACH DELETE` jika node berdiri sendiri, atau (2) Anonimisasi properti PII (`REMOVE u.nama, u.email, u.nik SET u:Anonim`) jika riwayat relasi transaksi harus dipertahankan untuk integritas audit keuangan.</p>
<h4>Contoh &amp; latihan</h4><p>Kasus: Pengguna meminta penghapusan akun pada aplikasi fintech. Karena catatan transaksi historis wajib disimpan oleh regulasi keuangan, tim menghapus label `:Pengguna`, membuang seluruh PII (`nama`, `nik`, `no_hp`), dan memutus hubungannya ke perangkat, sementara simpul anonim transaksi tetap utuh. Uji pemahaman: Mengapa backup incremental dan full backup lama juga wajib masuk dalam kebijakan retensi UU PDP? -&gt; Karena salinan data pribadi di arsip backup akan tetap ada hingga masa retensi backup kedaluwarsa atau di-crypto-shred.</p>
<h4>Batas Cakupan</h4><p>Cakupan: Implementasi teknis privasi data di Neo4j; bukan nasihat hukum formal.</p>
<h4>Keterkaitan</h4><p>Menjaga konsistensi kepatuhan regulasi lintas buku basis data.</p>
<h4>Kesalahan umum</h4><p>Hanya menghapus properti di node utama tanpa memeriksa apakah data pribadi (seperti nomor HP) tersalin di node `:Sesi` atau properti relasi.</p>
  <p><strong>Sumber:</strong> Republik Indonesia (2022). Undang-Undang Nomor 27 Tahun 2022 tentang Pelindungan Data Pribadi; Neo4j Security Docs.</p>
</details>
<details>
<summary><h3>E. Hardening Server, Pembatasan Prosedur, dan Keamanan Port</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu menutup celah konfigurasi default pada server Neo4j sebelum diekspos ke jaringan produksi.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Pembatasan daftar prosedur berhak akses penuh melalui `dbms.security.procedures.allowlist`</li>
<li>Menonaktifkan Neo4j Browser/HTTPS publik di produksi dan membatasi port 7687/7473 ke subnet aplikasi</li>
<li>Memisahkan akun proses OS non-root dan menjaga hak akses berkas `neo4j.conf` (`chmod 600`)</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Procedure Allowlist = daftar putih prosedur APOC/GDS yang diizinkan berjalan di server; Unrestricted Procedures = daftar minimal prosedur yang butuh akses ke API internal JVM (jangan gunakan `*`).</p>
<h4>Rumus &amp; prosedur</h4><p>Aturan hardening: set `dbms.security.procedures.allowlist=apoc.coll.*,apoc.text.*,apoc.periodic.*,gds.*` sesuai kebutuhan nyata, bukan `apoc.*` atau `*` secara luas.</p>
<h4>Contoh &amp; latihan</h4><p>Kasus: Pengembang sebelumnya memasang `dbms.security.procedures.unrestricted=apoc.*` yang membuka prosedur `apoc.load.json` ke URL internal cloud metadata (`169.254.169.254` / SSRF). Membatasi allowlist dan menonaktifkan prosedur I/O eksternal APOC menutup risiko SSRF sepenuhnya. Uji pemahaman: Port mana saja yang wajib ditutup dari akses internet publik pada server klaster Neo4j? -&gt; Seluruh port klaster (5000, 6000, 7000, 6362), HTTP/HTTPS (7474/7473), dan Bolt (7687) hanya dibuka ke subnet aplikasi internal melalui VPC/VPN.</p>
<h4>Batas Cakupan</h4><p>Cakupan: Hardening konfigurasi server Neo4j 5.x.</p>
<h4>Keterkaitan</h4><p>Menutup bab keamanan sebelum studi kasus industri di Bab 18-19.</p>
<h4>Kesalahan umum</h4><p>Mengaktifkan `apoc.import.file.enabled=true` dan `unrestricted=apoc.*` di server produksi yang menerima kueri pengguna.</p>
  <p><strong>Sumber:</strong> Neo4j Operations Manual (2024): Hardening and Securing Neo4j.</p>
</details>
</details>

<details>
<summary><h2>Bab 18: Studi Kasus Industri I: Deteksi Fraud dan Manajemen Identitas</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedah penerapan nyata Neo4j pada dua kasus kritis bernilai bisnis tinggi: deteksi penipuan transaksi keuangan real-time (fraud rings) serta sistem manajemen identitas dan hak akses (IAM).</p>
<details>
<summary><h3>A. Arsitektur Deteksi Fraud Ring Real-Time pada Fintech &amp; Perbankan</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu memodelkan jaringan rekening, perangkat, kartu, dan alamat IP di Neo4j untuk mendeteksi sindikat penipuan terorganisir dalam hitungan milidetik.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Model graf fraud: `(:Nasabah)-[:MEMILIKI]-&gt;(:Rekening)-[:TRANSFER]-&gt;(:Rekening)` plus `(:Perangkat)`, `(:AlamatIP)`, `(:NomorHP)`</li>
<li>Pola red flag graf: siklus dana berputar, banyak akun berbagi 1 ID perangkat, dan jalur pendek ke akun daftar hitam</li>
<li>Eksekusi pengecekan sinkron &lt; 30 ms saat transaksi terjadi</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Fraud Ring = sindikat akun palsu/terkoordinasi yang berbagi infrastruktur fisik atau pola aliran dana; First-Party Fraud = penipuan oleh identitas sintetis atau akun sah yang bekerja sama.</p>
<h4>Rumus &amp; prosedur</h4><p>Skoring risiko real-time (2-3 hop): `MATCH (a:Rekening {id: $rek})-[:DIOPERASIKAN_DI|TERHUBUNG_KE*1..3]-(b:EntitasBerisiko) WHERE b:DaftarHitam RETURN count(DISTINCT b)`.</p>
<h4>Contoh &amp; latihan</h4><p>Kasus: Bank digital mendeteksi 45 pengajuan pinjaman baru yang secara tabular terlihat sebagai 45 individu berbeda. Di Neo4j, traversal 2-hop langsung menemukan ke-45 akun tersebut bermuara pada 2 `device_fingerprint` dan 3 nomor telepon darurat yang sama, mencegah kerugian Rp2,4 miliar sebelum dana cair. Uji pemahaman: Mengapa deteksi pola multi-hop ini sulit dijalankan secara real-time di RDBMS? -&gt; Karena melibatkan JOIN polimorfik lintas 4-5 tabel berulang yang latensinya melonjak saat volume transaksi harian mencapai jutaan.</p>
<h4>Batas Cakupan</h4><p>Cakupan: Pemodelan dan kueri fraud graf real-time.</p>
<h4>Keterkaitan</h4><p>Menggabungkan pola siklus (Bab 7D), WCC (Bab 12C), dan QPP (Bab 4D).</p>
<h4>Kesalahan umum</h4><p>Menghubungkan seluruh transaksi ke node umum seperti `:Bank {nama:'BCA'}` sehingga traversal antar-nasabah bocor melewati supernode raksasa.</p>
  <p><strong>Sumber:</strong> Robinson, I., Webber, J., &amp; Eifrem, E. (2015). Graph Databases (2nd ed., Bab 5); Neo4j Fraud Detection Solutions.</p>
</details>
<details>
<summary><h3>B. Scoring Risiko Berbasis GDS dan Pencegahan Pencucian Uang (AML)</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu memadukan pengecekan kueri OLTP cepat dengan pembaruan skor risiko berkala dari Neo4j GDS (Louvain/Leiden, PageRank, dan FastRP).</p>
<h4>Poin bahasan</h4>
<ul>
<li>Arsitektur 2-kecepatan: kueri Cypher real-time (latensi &lt; 20 ms) + pekerjaan batch GDS tiap jam/malam</li>
<li>Menulis balik skor komunitas dan sentralitas (`gds.pageRank.write`) sebagai properti indeks untuk penyaringan cepat</li>
<li>Deteksi pola smurfing (pemecahan transfer besar menjadi banyak transfer kecil di bawah ambang lapor)</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Smurfing = teknik pencucian uang dengan memecah dana besar ke puluhan rekening perantara (money mules) sebelum dikumpulkan kembali di rekening tujuan akhir; Hybrid Scoring = penggabungan aturan graf lokal dan fitur GDS.</p>
<h4>Rumus &amp; prosedur</h4><p>Alur batch AML: proyeksikan graf transaksi 30 hari terakhir -&gt; jalankan `gds.leiden.write` dan `gds.betweenness.write` -&gt; tandai komunitas dengan rasio aliran masuk-keluar mendekati 1:1 dalam jendela waktu singkat.</p>
<h4>Contoh &amp; latihan</h4><p>Kasus: Tim kepatuhan AML menemukan pola smurfing 4-hop di mana 1 sumber memecah Rp1,5 miliar ke 30 rekening kurir lalu mengumpul ke 1 rekening penampung dalam 4 jam. Kueri QPP Cypher 5 + skor komunitas Leiden memunculkan peringatan otomatis ke tim investigasi. Uji pemahaman: Mengapa hasil algoritma GDS ditulis balik (`write`) sebagai properti node alih-alih dihitung ulang setiap kali ada transaksi masuk? -&gt; Karena algoritma global seperti PageRank memindai seluruh graf (butuh detik-menit), sehingga tidak cocok dieksekusi per permintaan OLTP.</p>
<h4>Batas Cakupan</h4><p>Cakupan: Arsitektur AML berbasis Neo4j + GDS.</p>
<h4>Keterkaitan</h4><p>Melanjutkan Subbab A dengan kekuatan analitik Bab 12.</p>
<h4>Kesalahan umum</h4><p>Mencoba menjalankan `gds.graph.project` ulang untuk setiap 1 transaksi API yang masuk.</p>
  <p><strong>Sumber:</strong> Needham, M., &amp; Hodler, A. E. (2019). Graph Algorithms (Bab 8: Graph Algorithms in Practice). O'Reilly Media.</p>
</details>
<details>
<summary><h3>C. Manajemen Identitas dan Hak Akses (IAM) Skala Enterprise</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu memodelkan hierarki organisasi, grup dinamis, pewarisan peran (RBAC/ABAC), dan evaluasi izin berantai menggunakan graf Neo4j.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Model IAM: `(:Pengguna)-[:ANGGOTA_DARI]-&gt;(:Grup)-[:MEMILIKI_PERAN]-&gt;(:Peran)-[:DIIZINKAN_KE]-&gt;(:SumberDaya)`</li>
<li>Evaluasi pewarisan izin bertingkat (`*0..10`) serta penolakan eksplisit (`:DILARANG_KE`)</li>
<li>Audit dampak cepat: "Siapa saja yang bisa mengakses berkas rahasia X?" dan "Apa yang bisa diakses karyawan Y?"</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Transitive Permission = hak akses yang diwariskan melalui rantai keanggotaan grup atau hierarki folder bersarang; Reverse Lookup = penelusuran terbalik dari sumber daya sensitif ke seluruh subjek pengakses.</p>
<h4>Rumus &amp; prosedur</h4><p>Evaluasi izin 1 kueri: `MATCH p = (u:Pengguna {id:$uid})-[:ANGGOTA_DARI*0..8]-&gt;()-[:MEMILIKI_PERAN]-&gt;()-[:AKSES {aksi:'WRITE'}]-&gt;(r:Resource {id:$rid}) WHERE NOT EXISTS { (u)-[:DILARANG]-&gt;(r) } RETURN count(p) &gt; 0 AS diizinkan`.</p>
<h4>Contoh &amp; latihan</h4><p>Kasus: Perusahaan SaaS dengan 500.000 pengguna dan struktur folder bersarang hingga 12 tingkat sebelumnya menghabiskan 300 ms mengevaluasi izin via rekursi CTE SQL. Memindahkan graf IAM ke Neo4j memangkas waktu verifikasi izin menjadi 2 ms dan memudahkan audit kepatuhan akses. Uji pemahaman: Mengapa graf IAM membutuhkan indeks pada `u.id` dan `r.id`? -&gt; Karena evaluasi izin selalu dimulai dari kedua titik jangkar tersebut (pencarian dua arah antara subjek dan objek).</p>
<h4>Batas Cakupan</h4><p>Cakupan: Pemodelan IAM di Neo4j; protokol OAuth/OIDC berada di luar cakupan.</p>
<h4>Keterkaitan</h4><p>Memanfaatkan variabel panjang jalur (Bab 4D) untuk otorisasi aplikasi.</p>
<h4>Kesalahan umum</h4><p>Menyalin seluruh daftar izin terhitung (materialized permissions) ke tabel datar setiap kali ada 1 perubahan grup, yang memicu badai tulis saat restrukturisasi.</p>
  <p><strong>Sumber:</strong> Robinson, I., Webber, J., &amp; Eifrem, E. (2015). Graph Databases (2nd ed., Bab 5: Authorization and Access Control). O'Reilly Media.</p>
</details>
<details>
<summary><h3>D. Resolusi Identitas Pelanggan (Customer 360) dan Konsolidasi Perangkat</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu menyatukan jejak interaksi anonim (cookie/perangkat) dengan profil pelanggan terautentikasi menjadi graf Customer 360 yang akurat.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Menghubungkan sesi pra-login (`:Cookie`, `:DeviceID`) dengan transaksi pasca-login (`:Pelanggan`)</li>
<li>Menghitung bobot kepercayaan tautan berdasarkan frekuensi dan kebaruan interaksi</li>
<li>Pemanfaatan Customer 360 untuk personalisasi penawaran dan pencegahan penyalahgunaan promo</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Identity Graph = pemetaan dinamis antara pengenal sementara/perangkat dan identitas pelanggan tetap; Promo Abuse = pembuatan banyak akun baru di satu perangkat demi mengklaim voucher pengguna baru berkali-kali.</p>
<h4>Rumus &amp; prosedur</h4><p>Deteksi penyalahgunaan promo: `MATCH (d:Perangkat)&lt;-[:LOGIN_DARI]-(u:Pengguna)-[:KLAIM]-&gt;(v:Voucher {kode: 'NEWUSER'}) WITH d, count(DISTINCT u) AS jml WHERE jml &gt; 3 RETURN d.id, jml`.</p>
<h4>Contoh &amp; latihan</h4><p>Kasus: Platform ritel menemukan 18.000 akun berbeda yang mengklaim subsidi ongkir pengguna baru ternyata terhubung ke klaster perangkat dan alamat pengiriman yang sama di graf Customer 360, menghemat anggaran promo Rp1,1 miliar per bulan. Uji pemahaman: Bagaimana mencegah node `:AlamatIP` publik (seperti IP kantor atau WiFi kafe) salah menggabungkan ribuan orang tak terkait menjadi satu identitas? -&gt; Beri bobot kepercayaan rendah pada IP bersama atau batasi derajat maksimum node pengenal sebelum dipakai untuk penggabungan WCC.</p>
<h4>Batas Cakupan</h4><p>Cakupan: Pemodelan Customer 360 di Neo4j.</p>
<h4>Keterkaitan</h4><p>Melengkapi Entity Resolution pada Bab 16B.</p>
<h4>Kesalahan umum</h4><p>Menganggap alamat IP seluler/CGNAT sebagai pengenal unik permanen satu individu.</p>
  <p><strong>Sumber:</strong> Neo4j Developer Guides (2024): Customer 360 and Identity Resolution.</p>
</details>
<details>
<summary><h3>E. Deteksi Fraud Asuransi dan Jaringan Klaim Berulang</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu memodelkan hubungan pemegang polis, bengkel, dokter, pengacara, dan lokasi kecelakaan untuk membongkar kolusi klaim asuransi.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Model graf asuransi: `(:Polis)-[:MENGAJUKAN]-&gt;(:Klaim)-[:DITANGANI]-&gt;(:Bengkel|:Klinik)`</li>
<li>Deteksi pola kolusi bintang dan segitiga antar-aktor klaim berulang</li>
<li>Penilaian skor risiko otomatis sebelum pencairan klaim</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Collusion Ring = jaringan aktor (penggugat, saksi, penyedia layanan) yang muncul berulang kali pada klaim kecelakaan terpisah; Bipartite Projection = proyeksi keterhubungan dua aktor melalui klaim bersama.</p>
<h4>Rumus &amp; prosedur</h4><p>Deteksi pasangan mencurigakan: `MATCH (b:Bengkel)&lt;-[:DITANGANI]-(k:Klaim)&lt;-[:MENGAJUKAN]-(p:Polis) WITH b, p, count(k) AS kolusi WHERE kolusi &gt;= 3 RETURN b.nama, p.nomor, kolusi`.</p>
<h4>Contoh &amp; latihan</h4><p>Kasus: Perusahaan asuransi kendaraan menemukan 14 klaim tabrakan terpisah dalam 6 bulan melibatkan pengemudi berbeda, namun semuanya memakai 2 bengkel dan 1 saksi yang sama di graf Neo4j, menghemat pembayaran klaim fiktif Rp850 juta. Uji pemahaman: Mengapa menyimpan saksi sebagai node `:Orang` tersendiri lebih efektif daripada kolom teks `nama_saksi` di tabel klaim? -&gt; Karena jika seseorang muncul sebagai saksi di 5 klaim dan sebagai pemohon di klaim ke-6, graf langsung menyatukan perannya.</p>
<h4>Batas Cakupan</h4><p>Cakupan: Pemodelan fraud asuransi di Neo4j.</p>
<h4>Keterkaitan</h4><p>Melengkapi pola fraud perbankan pada Subbab A-B.</p>
<h4>Kesalahan umum</h4><p>Menyimpan nomor polis dan nama bengkel hanya sebagai string properti pada node `:Klaim` tanpa mempromosikannya menjadi node terhubung.</p>
  <p><strong>Sumber:</strong> Robinson, I., Webber, J., &amp; Eifrem, E. (2015). Graph Databases (2nd ed., Bab 5); Neo4j Insurance Fraud Guide.</p>
</details>
</details>

<details>
<summary><h2>Bab 19: Studi Kasus Industri II: Rantai Pasok, Rekomendasi, dan Sintesis</h2></summary>
<p><strong>Catatan:</strong> Bab penutup ini menyajikan studi kasus rantai pasok (Supply Chain), sistem rekomendasi real-time, perencanaan kapasitas klaster graf, serta sintesis menyeluruh ekosistem Neo4j 5.x.</p>
<details>
<summary><h3>A. Pemodelan Rantai Pasok (Supply Chain) dan Bill of Materials (BOM)</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu merancang graf Bill of Materials bertingkat dan jaringan distribusi logistik untuk analisis risiko titik kegagalan tunggal (*single point of failure*).</p>
<h4>Poin bahasan</h4>
<ul>
<li>Struktur BOM rekursif: `(:ProdukJadi)-[:TERDIRI_DARI {qty: 4}]-&gt;(:Subrakitan)-[:TERDIRI_DARI {qty: 2}]-&gt;(:Komponen)`</li>
<li>Penghitungan total kebutuhan bahan baku di seluruh kedalaman pohon BOM memakai `reduce()`</li>
<li>Identifikasi pemasok kritis (bottleneck) dan simulasi rute pengiriman alternatif saat gangguan</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Bill of Materials (BOM) = struktur pohon/DAG berarah yang merinci seluruh komponen penyusun produk hingga bahan mentah; Ripple Effect Analysis = penelusuran dampak keterlambatan satu bahan baku hingga ke produk akhir yang terjual.</p>
<h4>Rumus &amp; prosedur</h4><p>Perhitungan total kuantitas komponen pada jalur BOM: `MATCH p = (akhir:Produk {sku:$sku})-[:TERDIRI_DARI*1..10]-&gt;(bahan:Bahan) RETURN bahan.nama, sum(reduce(q = 1, r IN relationships(p) | q * r.qty)) AS total_butuh`.</p>
<h4>Contoh &amp; latihan</h4><p>Kasus: Pabrik otomotif menghadapi kelangkaan satu jenis mikrokontroler. Kueri BOM di Neo4j menelusuri dari komponen tersebut ke atas (reverse traversal) dan dalam 8 ms menemukan tepat 14 model kendaraan yang terdampak serta 2 pemasok alternatif tersertifikasi di graf. Uji pemahaman: Mengapa struktur DAG (Directed Acyclic Graph) pada BOM tetap penting dijaga dari siklus? -&gt; Karena sebuah komponen tidak mungkin menjadi penyusun bagi dirinya sendiri; siklus di BOM menandakan kesalahan input data yang dapat membuat perhitungan `reduce()` keliru.</p>
<h4>Batas Cakupan</h4><p>Cakupan: Graf BOM dan logistik rantai pasok.</p>
<h4>Keterkaitan</h4><p>Menggunakan traversal berarah (Bab 4 &amp; 7) dan Dijkstra (Bab 12D).</p>
<h4>Kesalahan umum</h4><p>Memakai tabel relasional dengan kolom `level_1, level_2, level_3` yang kaku sehingga gagal ketika produk memiliki kedalaman perakitan 12 tingkat.</p>
  <p><strong>Sumber:</strong> Robinson, I., Webber, J., &amp; Eifrem, E. (2015). Graph Databases (2nd ed., Bab 5); Neo4j Supply Chain Use Cases.</p>
</details>
<details>
<summary><h3>B. Sistem Rekomendasi Real-Time: Collaborative Filtering dan Konteks Graf</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu membangun mesin rekomendasi produk atau konten berlatensi rendah dengan menggabungkan riwayat interaksi pengguna, kemiripan item, dan konteks kategori di Neo4j.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Pola Collaborative Filtering berbasis graf: Pengguna -&gt; Item -&gt; Pengguna Lain -&gt; Item Rekomendasi</li>
<li>Pemberian bobot multi-sinyal (`:LIHAT`, `:KERANJANG`, `:BELI`) dalam satu kueri Cypher</li>
<li>Penyaringan stok dan item yang sudah dibeli secara real-time saat rekomendasi diminta</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Graph Collaborative Filtering = rekomendasi berdasarkan irisan jalur interaksi bersama; Context-Aware Recommendation = penyaringan kandidat rekomendasi berdasar atribut waktu, lokasi, atau ketersediaan stok terkini.</p>
<h4>Rumus &amp; prosedur</h4><p>Kueri rekomendasi cepat: `MATCH (u:User {id:$uid})-[:BELI]-&gt;(p:Produk)&lt;-[:BELI]-(lain:User)-[:BELI]-&gt;(rek:Produk) WHERE NOT (u)-[:BELI]-&gt;(rek) AND rek.stok &gt; 0 RETURN rek.id, count(DISTINCT lain) AS skor ORDER BY skor DESC LIMIT 10`.</p>
<h4>Contoh &amp; latihan</h4><p>Kasus: Situs belanja buku menyatukan sinyal pembelian, penulis favorit, dan topik yang diikuti ke dalam Neo4j. Saat pelanggan melihat halaman buku baru, rekomendasi yang disesuaikan stok gudang lokal selesai dihitung dalam 6 ms. Uji pemahaman: Bagaimana mencegah rekomendasi dari item super-populer (yang dibeli 1 juta orang) memindai seluruh klaster? -&gt; Batasi jumlah tetangga atau sampel pengguna lain yang diambil pada tahap `WITH` sebelum ekspansi ke langkah berikutnya.</p>
<h4>Batas Cakupan</h4><p>Cakupan: Mesin rekomendasi graf real-time di Neo4j.</p>
<h4>Keterkaitan</h4><p>Menggabungkan Node Similarity (Bab 12D) dengan kueri OLTP (Bab 9).</p>
<h4>Kesalahan umum</h4><p>Membiarkan kueri rekomendasi melintasi item terlaris tanpa `LIMIT` per tahap sehingga memicu ledakan jutaan jalur kandidat.</p>
  <p><strong>Sumber:</strong> Neo4j Developer Guides (2024): Real-Time Recommendation Engines with Neo4j.</p>
</details>
<details>
<summary><h3>C. Perencanaan Kapasitas Klaster Neo4j dan Estimasi Memori</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu menghitung kebutuhan ukuran disk, RAM Page Cache, JVM Heap, dan jumlah server klaster berdasarkan proyeksi jumlah node, relasi, dan beban GDS.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Menghitung ukuran store mentah: `N_node * 15 B + N_rel * 34 B + Properti + Indeks`</li>
<li>Menentukan ukuran Page Cache minimum agar &gt;= 100% graf aktif muat di RAM</li>
<li>Menambahkan alokasi ruang memori khusus untuk proyeksi GDS (atau memisahkannya ke server Secondary khusus GDS)</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Store Footprint = total ukuran berkas database di disk (tanpa transaction log); GDS Memory Overhead = RAM tambahan yang dibutuhkan struktur CSR di luar Page Cache.</p>
<h4>Rumus &amp; prosedur</h4><p>Rumus kapasitas RAM server produksi: `RAM_Total &gt;= (Ukuran_Store_Aktif * 1,2) + Heap_OLTP + Memori_GDS_Opsional + RAM_OS`.</p>
<h4>Contoh &amp; latihan</h4><p>Kasus: Proyeksi klaster 100 juta node (`1,5 GB`), 600 juta relasi (`20,4 GB`), properti &amp; indeks (`28 GB`) -&gt; total store ~50 GB. Dengan target Page Cache 60 GB + Heap 16 GB + OS 8 GB, dibutuhkan server minimal 96–128 GB RAM per node, serta 3 Primary + 1 Secondary khusus analitik GDS terisolasi. Uji pemahaman: Mengapa analitik GDS berat sering dijalankan pada node Secondary terpisah atau instans AuraDS khusus? -&gt; Agar lonjakan pemakaian RAM dan CPU oleh proyeksi CSR dan algoritma iteratif tidak mengganggu SLA kueri OLTP pengguna.</p>
<h4>Batas Cakupan</h4><p>Cakupan: Perencanaan kapasitas dan infrastruktur Neo4j.</p>
<h4>Keterkaitan</h4><p>Menyatukan pengetahuan storage (Bab 2), GDS (Bab 12), dan clustering (Bab 14).</p>
<h4>Kesalahan umum</h4><p>Menghitung kebutuhan RAM hanya berdasarkan ukuran file CSV mentah tanpa memperhitungkan ukuran record relasi, indeks, dan ruang GDS.</p>
  <p><strong>Sumber:</strong> Neo4j Operations Manual (2024): Capacity Planning and Sizing Guide.</p>
</details>
<details>
<summary><h3>D. Deployment Modern: Neo4j di Kubernetes, AuraDB, dan CI/CD Skema Graf</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu menerapkan klaster Neo4j di Kubernetes memakai StatefulSets atau layanan terkelola AuraDB beserta manajemen migrasi skema otomatis.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Deployment klaster Neo4j di Kubernetes dengan Helm Chart resmi dan PersistentVolume NVMe</li>
<li>Pertimbangan layanan terkelola Neo4j AuraDB / AuraDS dibanding self-managed</li>
<li>Otomasi migrasi indeks dan constraint di CI/CD memakai alat seperti Liquibase Neo4j atau skrip idempoten</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>StatefulSet = pengontrol beban kerja Kubernetes yang menjamin identitas jaringan stabil dan penyimpanan persisten per pod klaster; Schema Migration = penerapan berversi perintah `CREATE CONSTRAINT IF NOT EXISTS`.</p>
<h4>Rumus &amp; prosedur</h4><p>Aturan migrasi skema CI/CD: selalu gunakan `IF NOT EXISTS`, jalankan pembuatan indeks sebelum trafik produksi masuk, dan pantau `SHOW INDEXES` hingga status `ONLINE` (`populationPercent = 100.0`).</p>
<h4>Contoh &amp; latihan</h4><p>Kasus: Tim DevOps menjalankan klaster 3-Primary Neo4j di Kubernetes menggunakan Helm Chart resmi dengan `StorageClass` NVMe lokal (`WaitForFirstConsumer`), sementara pipeline GitHub Actions mengeksekusi migrasi constraint idempoten sebelum deploy microservice. Uji pemahaman: Mengapa `Deployment` standar Kubernetes tanpa `StatefulSet` tidak cocok untuk klaster Neo4j? -&gt; Karena setiap node klaster Raft membutuhkan identitas server stabil dan volume disk persisten yang terikat tetap pada pod tersebut.</p>
<h4>Batas Cakupan</h4><p>Cakupan: Deployment Neo4j di Kubernetes/cloud.</p>
<h4>Keterkaitan</h4><p>Melengkapi perencanaan kapasitas Subbab C sebelum sintesis Subbab D.</p>
<h4>Kesalahan umum</h4><p>Menjalankan pod Neo4j di Kubernetes memakai `emptyDir` sementara sehingga seluruh data graf hilang saat pod restart.</p>
  <p><strong>Sumber:</strong> Neo4j Operations Manual (2024): Kubernetes Deployment and Neo4j AuraDB Architecture.</p>
</details>
<details>
<summary><h3>E. Sintesis Arsitektural: Posisi Neo4j 5.x dalam Ekosistem Basis Data Modern</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu merangkum seluruh pilar teknologi Neo4j 5.x dan menyusun daftar periksa kesiapan produksi sebelum meluncurkan sistem graf.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Sintesis 4 pilar: Model LPG + Index-Free Adjacency, Cypher/ISO GQL, ACID + Raft Clustering, serta GDS + GraphRAG</li>
<li>Kapan Neo4j bekerja tunggal vs berdampingan dalam arsitektur polyglot bersama PostgreSQL, Cassandra, Elasticsearch, dan Vector DB</li>
<li>Daftar periksa 6 poin sebelum go-live: Pemodelan tanpa supernode liar, Indeks/Constraints lengkap, `PROFILE` bebas scan penuh, Bookmark klaster, Backup Secondary teruji, dan RBAC/TLS aktif</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Architectural Readiness = kepastian bahwa model data, rencana kueri, topologi klaster, dan tata kelola keamanan telah teruji terhadap beban puncak nyata.</p>
<h4>Rumus &amp; prosedur</h4><p>Evaluasi 6 gerbang kesiapan produksi: (1) Semua `MERGE` punya `UNIQUE`/`NODE KEY` constraint, (2) `PROFILE` kueri inti bebas `AllNodesScan`/`Eager`, (3) `PageCache &gt;= 1,2 * Store`, (4) Driver memakai `neo4j+s://` + `execute_write`, (5) Backup Secondary diuji restore, (6) TLS + RBAC least-privilege aktif.</p>
<h4>Contoh &amp; latihan</h4><p>Kasus: Sebelum meluncurkan platform investigasi fraud nasional berbasis Neo4j 5.x, tim arsitektur menjalankan audit 6 gerbang tersebut—menemukan satu kueri `MERGE` tanpa constraint dan memisahkan beban GDS ke node Secondary—sehingga peluncuran berjalan mulus dengan latensi p99 4,2 ms. Uji pemahaman: Mengapa pemahaman lintas-buku NoSQL (MongoDB, Redis, Cassandra, Neo4j, Elasticsearch, Vector DB) krusial bagi arsitek data? -&gt; Karena setiap mesin unggul di pola akses spesifik; menggabungkan kekuatan masing-masing secara tepat menghasilkan sistem yang jauh lebih tangguh dan hemat biaya.</p>
<h4>Batas Cakupan</h4><p>Cakupan: Sintesis penutup seluruh Buku 10 (Neo4j: Graph Database dan Cypher).</p>
<h4>Keterkaitan</h4><p>Mengikat seluruh rangkaian Bab 1 hingga Bab 19 menjadi panduan keputusan produksi.</p>
<h4>Kesalahan umum</h4><p>Menganggap satu jenis basis data (termasuk graf) sebagai solusi tunggal untuk seluruh jenis beban kerja tanpa mempertimbangkan batas cakupan.</p>
  <p><strong>Sumber:</strong> Robinson, I., Webber, J., &amp; Eifrem, E. (2015). Graph Databases (2nd ed.); Neo4j 5.0 Documentation (2024).</p>
</details>
</details>
