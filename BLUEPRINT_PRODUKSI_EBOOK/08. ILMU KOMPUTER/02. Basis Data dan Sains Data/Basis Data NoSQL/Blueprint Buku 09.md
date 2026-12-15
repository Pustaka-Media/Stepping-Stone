<h1>Cassandra: Column-Family dan AP Model</h1>

<p><strong>Identitas Buku:</strong> Bidang 08. ILMU KOMPUTER | Cabang Basis Data dan Sains Data | Rumpun Basis Data NoSQL | Buku 09.</p>
<p><strong>Batas Cakupan:</strong> Apache Cassandra 4.x dan 5.0 (arsitektur peer-to-peer tanpa leader, Gossip protocol, Phi Accrual Failure Detector, consistent hashing Murmur3Partitioner, Virtual Nodes/VNodes, Snitch dan NetworkTopologyStrategy, Teorema CAP/PACELC, tunable consistency ONE/QUORUM/LOCAL_QUORUM/ALL dan rumus kuorum R+W&gt;N; pemodelan data Query-First, partition key, clustering columns, bucketing time-series, koleksi/UDT/counters; CQL DDL/DML/TTL/BATCH/prepared statements; storage engine LSM-Tree, CommitLog, Memtable, SSTable BTI, Bloom Filter, read/write path; strategi compaction STCS/LCS/TWCS/UCS; tombstones dan gc_grace_seconds; Hinted Handoff, Read Repair, Anti-Entropy Merkle Tree; 2i, SASI, SAI, dan Vector Search; Lightweight Transactions Paxos v1/v2 dan Accord CEP-15; tuning JVM G1GC/ZGC, nodetool, snapshot backup, keamanan TLS/RBAC/Audit/UU PDP, serta studi kasus IoT, e-commerce, perbankan, dan big data). TIDAK membahas basis data relasional dan SQL (Buku 01-06), basis data dokumen MongoDB (Buku 07), in-memory cache Redis (Buku 08), basis data graf Neo4j (Buku 10), mesin pencari full-text Elasticsearch (Buku 11), maupun basis data vektor khusus dan arsitektur RAG penuh (Buku 12).</p>

<h2>Daftar Bab Buku 09</h2>
<ul>
  <li>Bab 1: Peta Apache Cassandra dalam Ekosistem Basis Data Terdistribusi</li>
  <li>Bab 2: Teorema CAP, PACELC, dan Tunable Consistency</li>
  <li>Bab 3: Arsitektur Peer-to-Peer, Gossip Protocol, dan Deteksi Kegagalan</li>
  <li>Bab 4: Consistent Hashing, Token Ring, dan Virtual Nodes (VNodes)</li>
  <li>Bab 5: Topologi Klaster, Snitch, dan Strategi Replikasi</li>
  <li>Bab 6: Model Data Wide-Column dan Prinsip Query-First Design</li>
  <li>Bab 7: Pola Pemodelan Lanjutan: Time-Series, Bucketing, dan Koleksi</li>
  <li>Bab 8: Cassandra Query Language (CQL): DDL, DML, TTL, dan Batch</li>
  <li>Bab 9: Jalur Tulis (Write Path) dan Anatomi Storage Engine LSM-Tree</li>
  <li>Bab 10: Jalur Baca (Read Path), Caching, dan Optimasi Latensi</li>
  <li>Bab 11: Strategi Compaction: STCS, LCS, TWCS, dan UCS</li>
  <li>Bab 12: Tombstones, Penghapusan Data, dan Siklus gc_grace_seconds</li>
  <li>Bab 13: Mekanisme Anti-Entropi: Hinted Handoff, Read Repair, dan Merkle Tree</li>
  <li>Bab 14: Indeks Sekunder, SASI, SAI, dan Pencarian Vektor di Cassandra 5.0</li>
  <li>Bab 15: Lightweight Transactions (Paxos) dan Protokol Konsensus Accord</li>
  <li>Bab 16: Penyebaran Klaster, Manajemen Memori JVM, dan Penyetelan Performa</li>
  <li>Bab 17: Operasional Harian, nodetool, Backup, dan Pemulihan Bencana</li>
  <li>Bab 18: Keamanan Klaster, Tata Kelola Data, dan Kepatuhan Regulasi</li>
  <li>Bab 19: Studi Kasus Industri: IoT, Time-Series, Log Transaksi, dan Big Data</li>
</ul>

<details>
<summary><h2>Bab 1: Peta Apache Cassandra dalam Ekosistem Basis Data Terdistribusi</h2></summary>
<p><strong>Catatan:</strong> Bab ini memosisikan Apache Cassandra sebagai basis data wide-column berarsitektur peer-to-peer dalam rumpun Basis Data NoSQL, menelusuri akar desainnya dari Dynamo dan Bigtable, serta menetapkan kriteria pemilihan beban kerja yang tepat.</p>
<details>
<summary><h3>A. Kedudukan Wide-Column Store di antara Model Basis Data</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu membedakan model data wide-column pada Apache Cassandra dari model relasional, dokumen, key-value in-memory, graf, dan mesin pencari.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Struktur partisi terdistribusi dengan kolom dinamis per baris</li>
<li>Perbedaan skema kueri-sentris dibanding normalisasi BCNF pada RDBMS</li>
<li>Pemisahan peran atas MongoDB, Redis, Neo4j, Elasticsearch, dan Vector DB</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Wide-column store = penyimpan data berbasis keluarga kolom (column-family) terdistribusi; Keyspace = kontainer replikasi tertinggi; Partition = gugus baris dengan partition key identik.</p>
<h4>Rumus &amp; prosedur</h4><p>Kapasitas klaster skala linear: T_klaster = N_node * T_node * (1 / RF), dengan T_node throughput per node dan RF faktor replikasi.</p>
<h4>Contoh &amp; latihan</h4><p>Kasus: Klaster 6 node dengan throughput tulis 25.000 ops/detik per node dan RF=3 membuat kapasitas tulis berkelanjutan (6 * 25.000) / 3 = 50.000 ops/detik. Uji pemahaman: Hitung kapasitas tulis bersih jika klaster diperluas menjadi 12 node dengan RF=3 -> (12 * 25.000) / 3 = 100.000 ops/detik).</p>
<h4>Batas Cakupan</h4><p>Cakupan: posisi konseptual Cassandra; basis data relasional dibahas di Buku 01-06, MongoDB di Buku 07, Redis di Buku 08, serta Neo4j, Elasticsearch, dan Vector DB di Buku 10-12.</p>
<h4>Keterkaitan</h4><p>Menjadi landasan pemetaan seluruh buku dan prasyarat Bab 6 mengenai Query-First Design.</p>
<h4>Kesalahan umum</h4><p>Menganggap tabel Cassandra identik dengan tabel RDBMS hingga mencoba menjalankan JOIN atau normalisasi bertingkat di sisi basis data.</p>
  <p><strong>Sumber:</strong> Lakshman, A., &amp; Malik, P. (2010). Cassandra: A Decentralized Structured Storage System. ACM SIGOPS Operating Systems Review, 44(2), 35-40; Sadalage, P. J., &amp; Fowler, M. (2012). NoSQL Distilled. Addison-Wesley.</p>
</details>
<details>
<summary><h3>B. Akar Sejarah: Sintesis Amazon Dynamo dan Google Bigtable</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu menelusuri bagaimana Cassandra memadukan arsitektur cincin terdistribusi Dynamo dengan model penyimpanan SSTable-Memtable milik Bigtable.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Kelahiran Cassandra di Facebook (2008) untuk fitur Inbox Search sebelum masuk ke Apache Software Foundation</li>
<li>Warisan Amazon Dynamo: consistent hashing, gossip, hinted handoff, dan tanpa leader</li>
<li>Warisan Google Bigtable: model kolom multidimensi terurut, memtable, dan SSTable</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Dynamo (DeCandia et al., 2007) = sistem key-value always-writable; Bigtable (Chang et al., 2006) = peta terurut jarang (sparse, distributed, persistent multi-dimensional sorted map).</p>
<h4>Rumus &amp; prosedur</h4><p>Alur sintesis: Klien -&gt; Koordinator (Dynamo ring) -&gt; Penentuan replika via hash -&gt; Penyimpanan lokal via CommitLog + Memtable + SSTable (Bigtable LSM-tree).</p>
<h4>Contoh &amp; latihan</h4><p>Kasus: Pada klaster awal Facebook, ratusan juta kotak masuk dipecah memakai hash ID pengguna (pola Dynamo) sementara riwayat pesan diurutkan berdasar timestamp dalam satu partisi (pola Bigtable). Uji pemahaman: Identifikasi dua komponen Cassandra yang berasal dari Dynamo dan dua dari Bigtable -> Dynamo = gossip &amp; consistent hashing; Bigtable = memtable &amp; SSTable).</p>
<h4>Batas Cakupan</h4><p>Fokus: evolusi arsitektur inti hingga Cassandra 4.x dan 5.0; bukan detail implementasi HBase atau DynamoDB secara terpisah.</p>
<h4>Keterkaitan</h4><p>Menghubungkan teori sistem terdistribusi dengan arsitektur node di Bab 3 dan storage engine di Bab 9.</p>
<h4>Kesalahan umum</h4><p>Mengira Cassandra masih memakai Thrift API lama; sejak Cassandra 3.x hingga 5.0, CQL adalah antarmuka standar tunggal.</p>
  <p><strong>Sumber:</strong> DeCandia et al. (2007), Dynamo: Highly Available Key-Value Store (SOSP); Chang, F., et al. (2006). Bigtable: A Distributed Storage System for Structured Data. OSDI '06.</p>
</details>
<details>
<summary><h3>C. Arsitektur Simetris Tanpa Leader dan Ketahanan Kegagalan</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu mengurai implikasi operasional dari ketiadaan node master/primary pada setiap operasi baca dan tulis.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Simetri penuh antar-node: setiap node dapat berperan sebagai koordinator</li>
<li>Eliminasi Single Point of Failure (SPOF) dan waktu failover master</li>
<li>Kompromi kompleksitas konsensus dibanding arsitektur primary-replica</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Leaderless / Masterless = arsitektur peer-to-peer di mana seluruh node setara; Koordinator (Coordinator) = node penerima permintaan klien untuk satu siklus kueri.</p>
<h4>Rumus &amp; prosedur</h4><p>Ketersediaan klaster saat F node mati dari N node dengan RF=3 dan CL=QUORUM: operasi tetap berjalan selama replika hidup &gt;= floor(RF/2) + 1 = 2 pada setiap rentang token terdampak.</p>
<h4>Contoh &amp; latihan</h4><p>Kasus: Dalam klaster 9 node (RF=3), jika 1 node mengalami kegagalan disk mendadak, tidak ada proses pemilihan leader baru (0 detik failover); koordinator langsung menulis ke 2 replika tersisa dan menyimpan hint. Uji pemahaman: Mengapa klaster master-replica mengalami jeda tulis saat primary jatuh sedangkan Cassandra tidak? -> Karena tidak ada pemilihan primary baru dan setiap node menerima mutasi secara paralel).</p>
<h4>Batas Cakupan</h4><p>Cakupan: sifat simetris di tingkat klaster; protokol konsensus Paxos dan Accord dibahas khusus di Bab 15.</p>
<h4>Keterkaitan</h4><p>Prasyarat langsung untuk menguasai Gossip Protocol di Bab 3 dan Tunable Consistency di Bab 2.</p>
<h4>Kesalahan umum</h4><p>Menyamakan node seed pada Cassandra dengan node master; seed node hanya membantu bootstrap gossip dan tidak memegang otoritas penulisan.</p>
  <p><strong>Sumber:</strong> Carpenter, J., &amp; Hewitt, E. (2022). Cassandra: The Definitive Guide (3rd ed., Bab 1-2).</p>
</details>
<details>
<summary><h3>D. Evolusi Apache Cassandra 3.x, 4.x, hingga 5.0</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu mengenali lompatan arsitektural utama dari era Cassandra 3.x menuju stabilitas 4.0/4.1 dan fitur modern Cassandra 5.0.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Cassandra 4.0: zero-copy streaming, peningkatan audit logging, dan kestabilan produksi</li>
<li>Cassandra 4.1: Paxos v2 dan guardrail konfigurasi klaster</li>
<li>Cassandra 5.0 (2024): Storage-Attached Indexes (SAI), Vector Search, Unified Compaction Strategy (UCS), dan format SSTable BTI</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>BTI = Big Trie-Indexed SSTable format; SAI = Storage-Attached Index; UCS = Unified Compaction Strategy; CEP = Cassandra Enhancement Proposal.</p>
<h4>Rumus &amp; prosedur</h4><p>Peningkatan arsitektur 5.0: Aktifkan format BTI di cassandra.yaml (sstable: selected_format: bti) dan gunakan Java 11/17 dengan ZGC atau G1GC.</p>
<h4>Contoh &amp; latihan</h4><p>Kasus: Migrasi klaster telemetri dari Cassandra 3.11 ke 5.0 mengganti indeks sekunder klasik dengan SAI dan STCS dengan UCS hingga latensi p99 baca turun dari 42 ms menjadi 11 ms. Uji pemahaman: Sebutkan tiga fitur utama yang diperkenalkan pada rilis Cassandra 5.0 -> SAI, Vector Search, dan Unified Compaction Strategy / BTI SSTables).</p>
<h4>Batas Cakupan</h4><p>Mencakup fitur stabil hingga Cassandra 5.0; fitur eksperimental Accord (CEP-15) ditandai sebagai evolusi menuju rilis 6.0.</p>
<h4>Keterkaitan</h4><p>Menjadi acuan versi di seluruh buku, terutama Bab 9 (BTI), Bab 11 (UCS), Bab 14 (SAI &amp; Vector), dan Bab 16 (JVM).</p>
<h4>Kesalahan umum</h4><p>Menerapkan parameter usang dari tutorial Cassandra 2.x/3.x (seperti Thrift atau CMS GC) pada klaster Cassandra 5.0.</p>
  <p><strong>Sumber:</strong> Apache Software Foundation. (2024). Apache Cassandra 5.0 Release Notes and Official Documentation. https://cassandra.apache.org/doc/stable/</p>
</details>
<details>
<summary><h3>E. Matriks Keputusan: Kapan Memilih dan Menolak Cassandra</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu mengevaluasi kecocokan beban kerja aplikasi atas karakteristik kuat dan keterbatasan struktural Apache Cassandra.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Beban kerja ideal: volume tulis masif, data deret waktu (time-series), log IoT, dan ketahanan multi-datacenter</li>
<li>Beban kerja tidak cocok: kueri ad-hoc kompleks, agregasi analitik penuh, dan transaksi ACID lintas banyak tabel</li>
<li>Analisis biaya operasional minimum klaster produksi (minimal 3 node per datacenter)</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Write-heavy workload = rasio tulis/baca &gt; 50%; Multi-DC active-active = seluruh pusat data menerima tulis lokal secara bersamaan.</p>
<h4>Rumus &amp; prosedur</h4><p>Uji kelayakan 4 syarat: (1) Pola kueri diketahui di muka, (2) Partisi dapat dibatasi ukurannya, (3) Skalabilitas tulis horizontal dibutuhkan, (4) Ketersediaan tinggi mengalahkan JOIN ad-hoc.</p>
<h4>Contoh &amp; latihan</h4><p>Kasus: Sebuah startup SaaS memiliki total data 40 GB dengan 15 kueri pelaporan JOIN dinamis per halaman. Memakai Cassandra justru menambah kompleksitas tanpa manfaat dibanding PostgreSQL tunggal. Uji pemahaman: Evaluasi dua kasus berikut untuk Cassandra: (a) sensor kendaraan mengirim 80.000 titik GPS/detik, (b) sistem akuntansi ERP dengan JOIN 8 tabel -> (a) sangat cocok, (b) tidak cocok).</p>
<h4>Batas Cakupan</h4><p>Berfokus pada evaluasi arsitektur sistem; perbandingan spesifik dengan Elasticsearch atau Neo4j hanya sebatas batas domain.</p>
<h4>Keterkaitan</h4><p>Berhubungan dengan Bab 6 (Query-First Design) dan Bab 19 (Studi Kasus Industri).</p>
<h4>Kesalahan umum</h4><p>Memilih Cassandra semata-mata karena tren big data padahal ukuran data masih muat di satu mesin RDBMS ber-RAM memadai.</p>
  <p><strong>Sumber:</strong> Kleppmann (2017), Designing Data-Intensive Applications (Bab 1 &amp; 5).</p>
</details>
</details>

<details>
<summary><h2>Bab 2: Teorema CAP, PACELC, dan Tunable Consistency</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedah landasan teoretis sistem terdistribusi yang mendasari sifat AP Cassandra, lalu menerjemahkannya ke mekanisme Tunable Consistency per kueri memakai persamaan kuorum.</p>
<details>
<summary><h3>A. Teorema CAP dan Pembuktian Gilbert-Lynch dalam Konteks Nyata</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu mengurai mengapa partisi jaringan memaksa sistem terdistribusi memilih antara konsistensi linearizable (CP) atau ketersediaan penuh (AP).</p>
<h4>Poin bahasan</h4>
<ul>
<li>Definisi formal Consistency (linearizability), Availability, dan Partition Tolerance</li>
<li>Mengapa P bukan pilihan opsional pada jaringan dunia nyata</li>
<li>Kesalahpahaman umum tentang label AP mutlak pada Cassandra</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>C = Linearizability (setiap baca melihat tulis terbaru); A = setiap permintaan ke node hidup mendapat respons non-error; P = jaringan dapat memutus atau menunda pesan antar-node.</p>
<h4>Rumus &amp; prosedur</h4><p>Saat partisi jaringan terjadi (P=1): sistem hanya dapat mempertahankan C (menolak mutasi di sisi minoritas) atau A (menerima mutasi di kedua sisi dengan risiko divergensi sementara).</p>
<h4>Contoh &amp; latihan</h4><p>Kasus: Jaringan antar dua rak putus selama 30 detik. Dengan CL=ONE, kedua sisi tetap melayani tulis (AP), sedangkan dengan CL=QUORUM di sisi minoritas (1 dari 3 replika), tulis ditolak dengan UnavailableException (CP). Uji pemahaman: Mengapa tidak mungkin memilih 'CA' dalam sistem terdistribusi multi-node? -> Karena kegagalan jaringan P tidak dapat dihindari di dunia nyata).</p>
<h4>Batas Cakupan</h4><p>Cakupan: teori CAP dalam konteks Cassandra; bukan pembuktian formal sistem asinkron di luar model replika.</p>
<h4>Keterkaitan</h4><p>Dasar teoretis untuk subbab B (PACELC) dan subbab C-E (Tunable Consistency).</p>
<h4>Kesalahan umum</h4><p>Mengira sistem AP berarti data selalu tidak konsisten, padahal konsistensi dapat disetel per permintaan.</p>
  <p><strong>Sumber:</strong> Brewer, E. (2012). CAP Twelve Years Later: How the 'Rules' Have Changed. IEEE Computer, 45(2), 23-29; Gilbert, S., &amp; Lynch, N. (2002). Brewer's Conjecture and the Feasibility of Consistent, Available, Partition-Tolerant Web Services.</p>
</details>
<details>
<summary><h3>B. Kerangka PACELC: Trade-off Latensi Saat Jaringan Normal</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu menerapkan model PACELC (Abadi, 2012) untuk menganalisis kompromi antara latensi (L) dan konsistensi (C) ketika tidak ada partisi jaringan.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Keterbatasan CAP karena hanya membahas kondisi partisi jaringan</li>
<li>Formulasi PACELC: if Partition -&gt; (A vs C); Else -&gt; (L vs C)</li>
<li>Posisi default Cassandra sebagai PA/EL dan mode kuorum sebagai PA/EC</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>PACELC = Partition (Availability vs Consistency), Else (Latency vs Consistency). PA/EL = pilih Availability saat partisi, pilih Latency rendah saat normal.</p>
<h4>Rumus &amp; prosedur</h4><p>Saat jaringan normal (E): CL=ONE memberi latensi L minimal (1 replika cukup) tetapi melemahkan C; CL=QUORUM menaikkan C tetapi menunggu mayoritas replika (L meningkat ke p50-p99 replika kuorum).</p>
<h4>Contoh &amp; latihan</h4><p>Kasus: Pengukuran latensi tulis pada klaster 3 DC lintas wilayah dengan RF=3: CL=LOCAL_ONE mencatat p99 = 2,1 ms (PA/EL), sedangkan CL=EACH_QUORUM melonjak menjadi 85 ms karena menunggu ACK lintas benua (PA/EC). Uji pemahaman: Klasifikasikan konfigurasi Cassandra dengan CL=ALL ke taksonomi PACELC saat normal -> Memilih C di atas L karena menunggu seluruh replika).</p>
<h4>Batas Cakupan</h4><p>Fokus: aplikasi PACELC di Cassandra; bukan klasifikasi DynamoDB atau Spanner secara mendalam.</p>
<h4>Keterkaitan</h4><p>Melengkapi Subbab A dan mengarah ke perhitungan kuorum di Subbab D.</p>
<h4>Kesalahan umum</h4><p>Mengabaikan dampak tail latency replika tercepat vs replika kuorum saat memilih tingkat konsistensi.</p>
  <p><strong>Sumber:</strong> Abadi, D. J. (2012). Consistency Tradeoffs in Modern Distributed Database System Design: CAP is Only Part of the Story. IEEE Computer, 45(2), 37-42.</p>
</details>
<details>
<summary><h3>C. Spektrum Consistency Level pada Operasi Baca dan Tulis</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu memilih tingkat konsistensi baca dan tulis yang tepat di CQL dari ANY, ONE, TWO, THREE, QUORUM, hingga ALL.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Perbedaan semantik ANY (termasuk hinted handoff) vs ONE untuk operasi tulis</li>
<li>Tingkat konsistensi baca: ONE, QUORUM, ALL, dan SERIAL/LOCAL_SERIAL</li>
<li>Dampak masing-masing level atas throughput dan toleransi kegagalan</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>CL = Consistency Level; ANY = tulis dianggap berhasil jika minimal 1 node (termasuk hint di koordinator) menerima mutasi; ALL = seluruh N replika wajib merespons.</p>
<h4>Rumus &amp; prosedur</h4><p>Urutan kekuatan konsistensi tulis: ANY &lt; ONE &lt; TWO &lt; THREE &lt; QUORUM &lt; ALL. Catatan: ANY tidak berlaku untuk operasi baca.</p>
<h4>Contoh &amp; latihan</h4><p>Kasus: Aplikasi pencatat klik iklan memakai CL=ONE agar tetap menerima tulis meski 2 dari 3 replika lambat, sementara layanan verifikasi saldo memakai CL=QUORUM untuk baca dan tulis. Uji pemahaman: Apa risiko penggunaan CL=ANY pada data kritis jika node yang menyimpan hint rusak permanen sebelum mengirim ulang data? -> Mutasi yang sudah diakui ke klien dapat hilang permanen).</p>
<h4>Batas Cakupan</h4><p>Cakupan: level konsistensi standar CQL; level multi-DC dibahas di Subbab E dan SERIAL di Bab 15.</p>
<h4>Keterkaitan</h4><p>Terhubung langsung ke jalur tulis (Bab 9) dan jalur baca (Bab 10).</p>
<h4>Kesalahan umum</h4><p>Menggunakan CL=ALL di produksi lalu heran ketika seluruh aplikasi berhenti menulis hanya karena satu node sedang di-restart.</p>
  <p><strong>Sumber:</strong> Apache Cassandra Docs (2024): Consistency Levels and Tunable Consistency. https://cassandra.apache.org/doc/stable/cassandra/architecture/dynamo.html</p>
</details>
<details>
<summary><h3>D. Pertidaksamaan Kuorum (R + W &gt; N) dan Konsistensi Kuat</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu menghitung kombinasi Read Consistency (R), Write Consistency (W), dan Replication Factor (N) untuk menjamin irisan replika yang tumpang tindih.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Penurunan matematis syarat irisan himpunan replika baca dan tulis</li>
<li>Perhitungan QUORUM = floor(N / 2) + 1</li>
<li>Batas jaminan R + W &gt; N tanpa timestamp clock sync yang sempurna</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>N = Replication Factor (jumlah replika); W = jumlah replika yang harus ACK tulis; R = jumlah replika yang harus merespons baca; Q = floor(N/2) + 1.</p>
<h4>Rumus &amp; prosedur</h4><p>Syarat konsistensi kuat per partisi: R + W &gt; N. Dengan N=3 dan R=W=QUORUM: Q = floor(3/2)+1 = 2; maka R + W = 2 + 2 = 4 &gt; 3 (dijamin minimal 1 replika beririsan memiliki data terbaru).</p>
<h4>Contoh &amp; latihan</h4><p>Kasus: Untuk N=5, QUORUM = floor(5/2) + 1 = 3. Jika tim memakai W=2 dan R=4, maka 2 + 4 = 6 &gt; 5 tetap memenuhi irisan baca-tulis sambil mempercepat tulis. Uji pemahaman: Pada klaster N=4, berapa nilai QUORUM dan apakah W=2, R=2 menjamin konsistensi kuat? -> QUORUM = 3; W+R = 4 tidak &gt; 4, hingga tidak menjamin irisan).</p>
<h4>Batas Cakupan</h4><p>Berfokus pada konsistensi kuorum dalam satu datacenter; tidak mencakup serializability lintas-partisi.</p>
<h4>Keterkaitan</h4><p>Prasyarat untuk menguasai Read Repair (Bab 10 &amp; 13) serta Last-Write-Wins berbasis timestamp.</p>
<h4>Kesalahan umum</h4><p>Menggunakan RF genap (seperti N=2 atau N=4) yang membuat toleransi kegagalan kuorum tidak efisien dibanding N=3 atau N=5.</p>
  <p><strong>Sumber:</strong> Kleppmann (2017), Designing Data-Intensive Applications (Bab 5: Replication).</p>
</details>
<details>
<summary><h3>E. Konsistensi Multi-Datacenter: LOCAL_ONE, LOCAL_QUORUM, dan EACH_QUORUM</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu merancang konfigurasi konsistensi untuk klaster multi-wilayah guna menjaga latensi lokal sekaligus menjamin integritas lintas pusat data.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Perilaku LOCAL_ONE dan LOCAL_QUORUM yang membatasi koordinasi ke DC lokal</li>
<li>Penggunaan EACH_QUORUM pada tulis untuk menjamin kuorum di setiap DC</li>
<li>Mengapa QUORUM global dan EACH_QUORUM untuk baca sering dihindari</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>LOCAL_QUORUM = floor(RF_dc_lokal / 2) + 1; EACH_QUORUM = kuorum terpenuhi secara independen di setiap datacenter yang terdaftar pada keyspace.</p>
<h4>Rumus &amp; prosedur</h4><p>Pada klaster 2 DC (Jakarta RF=3, Singapura RF=3; total N=6): LOCAL_QUORUM = 2 node di DC lokal; QUORUM global = floor(6/2)+1 = 4 node (memaksa lintas DC).</p>
<h4>Contoh &amp; latihan</h4><p>Kasus: Layanan dompet digital menempatkan klaster di Jakarta dan Singapura dengan NetworkTopologyStrategy {'jakarta': 3, 'singapura': 3}. Transaksi pengguna Jakarta memakai LOCAL_QUORUM (latensi ~3 ms) dan replikasi asinkron mengirim mutasi ke Singapura. Uji pemahaman: Jika DC Jakarta punya RF=3 dan DC Surabaya punya RF=3, berapa node yang harus merespons pada tulis EACH_QUORUM? -> 2 node di Jakarta DAN 2 node di Surabaya = 4 node total).</p>
<h4>Batas Cakupan</h4><p>Fokus: tingkat konsistensi multi-DC; konfigurasi Snitch dan NetworkTopologyStrategy dibahas detail di Bab 5.</p>
<h4>Keterkaitan</h4><p>Melengkapi Bab 5 dan menjadi pola baku di Bab 19 (Studi Kasus klaster 3-DC).</p>
<h4>Kesalahan umum</h4><p>Memakai QUORUM biasa pada klaster multi-DC hingga setiap kueri tanpa sadar menunggu respons WAN lintas region.</p>
  <p><strong>Sumber:</strong> Carpenter, J., &amp; Hewitt, E. (2022). Cassandra: The Definitive Guide (3rd ed., Bab 6).</p>
</details>
</details>

<details>
<summary><h2>Bab 3: Arsitektur Peer-to-Peer, Gossip Protocol, dan Deteksi Kegagalan</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan bagaimana node-node Cassandra saling menemukan, bertukar status kesehatan tanpa server terpusat melalui Gossip Protocol, dan mendeteksi kegagalan secara adaptif memakai Phi Accrual Failure Detector.</p>
<details>
<summary><h3>A. Peran Koordinator dan Eksekusi Kueri Simetris</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu memetakan alur tanggung jawab node koordinator saat menerima koneksi driver klien hingga mengembalikan hasil.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Pemilihan koordinator oleh driver token-aware vs round-robin</li>
<li>Koordinator sebagai proxy yang menjalankan scatter/gather ke replika</li>
<li>Manajemen beban CPU dan memori pada koordinator saat trafik tinggi</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Coordinator node = node yang menerima permintaan CQL dari klien; Replica node = node pemilik rentang token dari partition key target.</p>
<h4>Rumus &amp; prosedur</h4><p>Jumlah hop jaringan: 0 hop tambahan jika driver token-aware mengirim langsung ke salah satu replika sebagai koordinator; 1 hop tambahan jika mendarat di non-replika.</p>
<h4>Contoh &amp; latihan</h4><p>Kasus: Driver Java terhubung ke klaster 12 node. Dengan TokenAwarePolicy, driver menghitung hash Murmur3(partition_key) di sisi klien dan mengirim INSERT langsung ke salah satu dari 3 replika, menghemat 1 hop jaringan. Uji pemahaman: Mengapa koordinator tidak boleh kehabisan thread native_transport_max_threads? -> Karena seluruh kueri klien yang masuk ke node tersebut akan tertahan atau ditolak).</p>
<h4>Batas Cakupan</h4><p>Cakupan: peran koordinator di level jaringan; detail jalur tulis dan baca dibahas di Bab 9 dan Bab 10.</p>
<h4>Keterkaitan</h4><p>Menghubungkan arsitektur simetris (Bab 1) dengan token-aware routing (Bab 4 &amp; 8).</p>
<h4>Kesalahan umum</h4><p>Mengirim seluruh trafik aplikasi ke satu alamat IP node saja hingga node tersebut menjadi bottleneck koordinator tunggal.</p>
  <p><strong>Sumber:</strong> Apache Cassandra Docs (2024): Client Request Coordination and Architecture Overview.</p>
</details>
<details>
<summary><h3>B. Mekanisme Gossip Protocol dan Fungsi Seed Nodes</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu mengurai siklus pertukaran status 1-detik pada Gossip Protocol serta peran sejati dari seed nodes.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Siklus Gossip 3-langkah (SYN, ACK, ACK2) setiap 1 detik ke 1-3 node acak</li>
<li>Data yang dipertukarkan: generation, version, status, load, schema version</li>
<li>Fungsi seed nodes saat bootstrap dan aturan agar tidak semua node menjadi seed</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Gossip = protokol epidemi peer-to-peer untuk diseminasi status klaster; Heartbeat = angka versi monotonik yang bertambah tiap detik pada tiap node.</p>
<h4>Rumus &amp; prosedur</h4><p>Konvergensi Gossip dalam klaster N node tumbuh logaritmik: T_konvergen = O(log N) detik. Klaster 100 node umumnya mencapai konsistensi status dalam beberapa detik.</p>
<h4>Contoh &amp; latihan</h4><p>Kasus: Pada klaster 15 node di 3 rak, operator menetapkan tepat 3 seed nodes (1 per rak). Saat node ke-16 menyala, ia menghubungi salah satu seed node untuk memperoleh daftar anggota ring lalu mulai ber-gossip mandiri. Uji pemahaman: Mengapa disarankan memiliki 2-3 seed nodes per datacenter dan tidak menjadikan seluruh 15 node sebagai seed? -> Karena komunikasi seed memusat saat startup dan node baru tidak akan menjalankan bootstrap data jika ia sendiri terdaftar sebagai seed).</p>
<h4>Batas Cakupan</h4><p>Fokus: Gossip sebagai mekanisme metadata klaster; Gossip tidak pernah membawa data baris pengguna.</p>
<h4>Keterkaitan</h4><p>Prasyarat untuk menguasai deteksi kegagalan di Subbab C dan status ring di Subbab D.</p>
<h4>Kesalahan umum</h4><p>Menjadikan node baru yang akan di-bootstrap masuk ke daftar seeds di cassandra.yaml miliknya sendiri, memicu node masuk ring tanpa stream data.</p>
  <p><strong>Sumber:</strong> Lakshman, A., &amp; Malik, P. (2010). Cassandra: A Decentralized Structured Storage System. ACM SIGOPS Operating Systems Review, 44(2), 35-40.</p>
</details>
<details>
<summary><h3>C. Phi Accrual Failure Detector dan Penyetelan phi_convict_threshold</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu menghitung dan menafsirkan nilai kecurigaan (phi) guna membedakan node yang benar-benar mati dari jeda GC atau jitter jaringan.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Kelemahan detektor biner (heartbeat timeout kaku) di lingkungan cloud</li>
<li>Perhitungan probabilistik phi berdasar distribusi historis jeda kedatangan gossip</li>
<li>Penyetelan phi_convict_threshold (default 8) pada jaringan cloud vs bare-metal</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Phi (φ) = nilai kecurigaan kontinu: φ(t_now) = -log10(1 - F(t_now - t_last)), dengan F adalah fungsi distribusi kumulatif interval antar-gossip.</p>
<h4>Rumus &amp; prosedur</h4><p>Interpretasi nilai φ: φ = 1 berarti peluang salah deteksi ~10%; φ = 3 berarti ~0,1%; nilai default phi_convict_threshold = 8 berarti probabilitas salah deteksi sangat kecil (~10^-8).</p>
<h4>Contoh &amp; latihan</h4><p>Kasus: Pada klaster AWS lintas-AZ yang mengalami jitter jaringan 400 ms, operator menaikkan phi_convict_threshold dari 8 menjadi 10 atau 12 agar fluktuasi jaringan singkat tidak memicu penandaan node DOWN dan badai hinted handoff. Uji pemahaman: Jika interval gossip rata-rata 1 detik dan jaringan tiba-tiba macet 8 detik, mengapa φ naik secara eksponensial? -> Karena peluang 1 - F(t) semakin mendekati nol hingga -log10(1 - F(t)) membesar cepat).</p>
<h4>Batas Cakupan</h4><p>Cakupan: deteksi kegagalan antar-node Cassandra; penyetelan GC JVM dibahas lanjut di Bab 16.</p>
<h4>Keterkaitan</h4><p>Menentukan kapan koordinator berhenti mengirim permintaan ke replika dan mulai menyimpan hint (Bab 13).</p>
<h4>Kesalahan umum</h4><p>Menurunkan phi_convict_threshold terlalu rendah (misal 3) hingga jeda Garbage Collection singkat langsung menandai node sehat sebagai mati.</p>
  <p><strong>Sumber:</strong> Hayashibara, N., Defago, X., Yared, R., &amp; Katayama, T. (2004). The Phi Accrual Failure Detector. IEEE Symposium on Reliable Distributed Systems (SRDS), 66-78.</p>
</details>
<details>
<summary><h3>D. Siklus Status Node: Joining, Normal, Leaving, dan Down</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu membaca kode status node (UN, DN, UJ, UL, UM) pada keluaran nodetool status dan menelusuri transisi status di ring.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Arti kode status Up/Down (U/D) dan keadaan Normal/Joining/Leaving/Moving (N/J/L/M)</li>
<li>Alur transisi dari bootstrap (JOINING) hingga siap melayani trafik (NORMAL)</li>
<li>Bagaimana schema disagreement muncul saat DDL dijalankan bersamaan</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>UN = Up Normal; DN = Down Normal; UJ = Up Joining; UL = Up Leaving; Schema Agreement = kesepakatan UUID skema di seluruh node klaster.</p>
<h4>Rumus &amp; prosedur</h4><p>Verifikasi kesehatan klaster: jalankan `nodetool status` untuk memastikan seluruh node berstatus UN dan `nodetool describecluster` untuk memastikan hanya ada satu Schema Version.</p>
<h4>Contoh &amp; latihan</h4><p>Kasus: Saat operator menambah node baru berkapasitas 1 TB, statusnya muncul sebagai `UJ` selama 2 jam proses streaming SSTable. Hanya setelah streaming tuntas, status berubah menjadi `UN`. Uji pemahaman: Apa arti status `DN` pada satu node di `nodetool status` dan apa dampaknya pada klaster RF=3 dengan CL=QUORUM? -> Node Down/Normal; klaster tetap melayani baca/tulis karena 2 dari 3 replika masih UN).</p>
<h4>Batas Cakupan</h4><p>Cakupan: status siklus hidup node; perintah perbaikan dan penggantian node dibahas di Bab 17.</p>
<h4>Keterkaitan</h4><p>Berhubungan erat dengan Bab 4 (rebalancing token) dan Bab 17 (operasional nodetool).</p>
<h4>Kesalahan umum</h4><p>Menjalankan perintah `CREATE TABLE` atau `ALTER TABLE` paralel dari banyak sesi sekaligus hingga memicu split schema versions.</p>
  <p><strong>Sumber:</strong> Apache Cassandra Docs (2024): Nodetool Status and Cluster Lifecycle Management.</p>
</details>
<details>
<summary><h3>E. Penanganan Partisi Jaringan dan Pemulihan Pasca-Split</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu menganalisis perilaku klaster saat terjadi partisi jaringan penuh antar rak atau zona ketersediaan serta langkah rekonsiliasinya.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Apa yang terjadi pada sisi mayoritas vs minoritas saat partisi terjadi</li>
<li>Risiko divergensi data ketika CL=ONE dipakai di kedua sisi partisi</li>
<li>Rekonsiliasi otomatis via Read Repair, Hinted Handoff, dan Anti-Entropy Repair</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Split-brain = kondisi di mana dua kelompok node terpisah tidak saling melihat melalui gossip namun tetap memproses permintaan lokal.</p>
<h4>Rumus &amp; prosedur</h4><p>Batas pemulihan otomatis: Hinted Handoff berlaku selama max_hint_window (default 3 jam); jika partisi lebih lama dari 3 jam, pemulihan wajib memakai `nodetool repair`.</p>
<h4>Contoh &amp; latihan</h4><p>Kasus: Kabel serat optik antar dua gedung putus selama 45 menit. Kedua gedung masih menerima tulis CL=LOCAL_QUORUM. Setelah kabel pulih, Gossip menyatukan ring dan hinted handoff mengirim mutasi tertunda selama 45 menit tersebut (karena &lt; 3 jam). Uji pemahaman: Mengapa `nodetool repair` tetap disarankan setelah partisi jaringan berat meskipun hint sudah terkirim? -> Untuk memastikan tidak ada hint yang terbuang akibat antrean penuh dan menyinkronkan penghapusan/tombstone).</p>
<h4>Batas Cakupan</h4><p>Cakupan: partisi jaringan pada mode AP default; perilaku LWT/Paxos saat partisi dibahas di Bab 15.</p>
<h4>Keterkaitan</h4><p>Menghubungkan teori CAP (Bab 2) dengan mekanisme anti-entropi di Bab 13.</p>
<h4>Kesalahan umum</h4><p>Mematikan node yang baru pulih dari partisi panjang lalu menyalakannya tanpa menjalankan repair, hingga pembacaan lama tetap mengembalikan data usang.</p>
  <p><strong>Sumber:</strong> DeCandia et al. (2007), Dynamo: Highly Available Key-Value Store (SOSP).</p>
</details>
</details>

<details>
<summary><h2>Bab 4: Consistent Hashing, Token Ring, dan Virtual Nodes (VNodes)</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengurai bagaimana Cassandra memetakan data ke node secara deterministik melalui ruang token 64-bit, mengapa Virtual Nodes (VNodes) menggantikan single-token ring klasik, dan bagaimana replika ditempatkan.</p>
<details>
<summary><h3>A. Murmur3Partitioner dan Ruang Token 64-Bit</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu menghitung posisi token dari suatu partition key dan menguasai distribusi seragam fungsi hash Murmur3.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Mengapa Murmur3Partitioner menjadi standar menggantikan RandomPartitioner (MD5) dan ByteOrderedPartitioner</li>
<li>Rentang token 64-bit bertanda: -2^63 hingga 2^63 - 1</li>
<li>Bahaya ByteOrderedPartitioner yang memicu hotspot rentang kunci</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Partitioner = fungsi hash penentu posisi token; Token = bilangan bulat 64-bit bertanda dalam rentang [-9.223.372.036.854.775.808, +9.223.372.036.854.775.807].</p>
<h4>Rumus &amp; prosedur</h4><p>Pemetaan data: token = Murmur3(partition_key). Pemilik primer adalah node pertama pada ring dengan token &gt;= token(partition_key) searah jarum jam.</p>
<h4>Contoh &amp; latihan</h4><p>Kasus: Kueri `SELECT token(user_id), user_id FROM users` mengembalikan nilai -4129873412098712345. Nilai ini tetap konstan di seluruh klaster tanpa perlu tabel indeks lokasi terpusat. Uji pemahaman: Mengapa mengubah partitioner setelah klaster berisi data tidak dapat dilakukan secara in-place? -> Karena seluruh posisi token fisik data di SSTable akan berubah total dan merusak pemetaan ring).</p>
<h4>Batas Cakupan</h4><p>Cakupan: partisi logis di tingkat klaster; struktur BTI/Index dalam SSTable dibahas di Bab 9.</p>
<h4>Keterkaitan</h4><p>Dasar penempatan replika di Subbab D dan token-aware routing di Bab 8.</p>
<h4>Kesalahan umum</h4><p>Memilih ByteOrderedPartitioner demi mendukung range query lintas partisi, yang berujung pada ketimpangan beban ekstrem pada satu atau dua node.</p>
  <p><strong>Sumber:</strong> Apache Cassandra Docs (2024): Data Distribution, Partitioners, and Token Ring.</p>
</details>
<details>
<summary><h3>B. Keterbatasan Ring Token Tunggal vs Arsitektur Virtual Nodes (VNodes)</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu menimbang alokasi satu token per node atas pemecahan satu node fisik menjadi puluhan hingga ratusan rentang token kecil (VNodes).</p>
<h4>Poin bahasan</h4>
<ul>
<li>Masalah ring klasik: kerumitan hitung manual dan ketidakseimbangan saat tambah/hapus node</li>
<li>Konsep VNodes: memecah kepemilikan node menjadi fragmen token merata</li>
<li>Dampak VNodes atas paralelisme streaming saat bootstrap dan repair</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>VNode (Virtual Node) = rentang token kecil yang dimiliki oleh satu node fisik; num_tokens = jumlah rentang token yang dialokasikan per node.</p>
<h4>Rumus &amp; prosedur</h4><p>Pada ring klasik (1 token/node), menambah 1 node hanya mengambil beban dari 1 tetangganya; dengan VNodes (misal num_tokens=16), node baru mengambil ~1/N bagian merata dari seluruh klaster.</p>
<h4>Contoh &amp; latihan</h4><p>Kasus: Pada klaster 8 node dengan 16 VNodes per node (total 128 rentang token), ketika 1 node gagal, 16 rentang tokennya dipulihkan paralel dari beberapa node sekaligus hingga waktu recovery turun drastis. Uji pemahaman: Jika klaster memiliki 10 node dengan num_tokens=16, berapa total rentang token pada ring? -> 10 * 16 = 160 rentang token).</p>
<h4>Batas Cakupan</h4><p>Fokus: konsep VNodes; penyetelan angka num_tokens spesifik dibahas di Subbab C.</p>
<h4>Keterkaitan</h4><p>Memengaruhi efisiensi incremental repair di Bab 13 dan bootstrap di Bab 17.</p>
<h4>Kesalahan umum</h4><p>Menggunakan angka num_tokens=256 (default lama) pada klaster besar (&gt;50 node) tanpa menyadari lonjakan overhead gossip dan repair.</p>
  <p><strong>Sumber:</strong> Carpenter, J., &amp; Hewitt, E. (2022). Cassandra: The Definitive Guide (3rd ed., Bab 5).</p>
</details>
<details>
<summary><h3>C. Penyetelan num_tokens dan Algoritma Alokasi Token Cerdas</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu menentukan nilai num_tokens optimal (16 vs 256) serta mengaktifkan allocate_tokens_for_local_replication_factor.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Mengapa Cassandra 4.0+ memangkas default num_tokens dari 256 menjadi 16</li>
<li>Peran allocate_tokens_for_local_replication_factor dalam menjaga keseimbangan disk</li>
<li>Kapan klaster heterogen butuh variasi num_tokens proporsional</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>num_tokens = jumlah vnode per node (rekomendasi modern: 16 atau 32); Token allocation algorithm = penentuan token baru untuk meminimalkan varians kepemilikan data.</p>
<h4>Rumus &amp; prosedur</h4><p>Dengan num_tokens = 16 dan allocate_tokens_for_local_replication_factor = 3, deviasi kepemilikan ruang disk antar-node umumnya dapat ditekan di bawah 5-10%.</p>
<h4>Contoh &amp; latihan</h4><p>Kasus: Klaster baru dibangun dengan 6 node memakai num_tokens=16 dan allocate_tokens_for_local_replication_factor=3. Hasil `nodetool status` memperlihatkan kepemilikan merata di kisaran 48-52% per node (untuk RF=3). Uji pemahaman: Mengapa terlalu banyak vnode (misal 512) merugikan performa Cassandra? -> Memperbesar ukuran metadata gossip, memperbanyak rentang sub-repair, dan menaikkan probabilitas kegagalan korelasi multi-node).</p>
<h4>Batas Cakupan</h4><p>Cakupan: konfigurasi token di cassandra.yaml; bukan pengubahan num_tokens tanpa rebuild node.</p>
<h4>Keterkaitan</h4><p>Terkait langsung dengan Bab 5 (RF) dan Bab 16 (konfigurasi produksi).</p>
<h4>Kesalahan umum</h4><p>Mencampur node dengan num_tokens=256 dan num_tokens=16 dalam satu datacenter tanpa penyesuaian beban.</p>
  <p><strong>Sumber:</strong> Apache Cassandra Docs (2024): Virtual Nodes and Token Allocation (CASSANDRA-13701).</p>
</details>
<details>
<summary><h3>D. Algoritma Penempatan Replika Searah Jarum Jam</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu melacak node mana saja yang menyimpan replika dari suatu partition key di sepanjang cincin token.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Penentuan koordinator vs replika primer pada cincin token</li>
<li>Penelusuran searah jarum jam (clockwise walk) untuk replika ke-2 hingga ke-RF</li>
<li>Aturan melewati node pada rak sama agar replika tersebar lintas rak</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Primary replica = node pemilik rentang token tempat hash kunci jatuh; Secondary replicas = RF - 1 node berikutnya searah jarum jam yang memenuhi kendala topologi.</p>
<h4>Rumus &amp; prosedur</h4><p>Urutan penempatan untuk RF=3: (1) Hitung t = Murmur3(pk), (2) Cari node pertama dengan token &gt;= t, (3) Lanjutkan searah jarum jam memilih 2 node berbeda secara fisik dan berbeda rak bila memungkinkan.</p>
<h4>Contoh &amp; latihan</h4><p>Kasus: Misalkan ring memiliki node A (rak 1, token 0), B (rak 1, token 100), C (rak 2, token 200), D (rak 3, token 300). Untuk kunci dengan token 350 dan RF=3, replika primer jatuh di A (rak 1, token 0); node B (rak 1, token 100) dilewati karena satu rak dengan A, hingga replika ke-2 dan ke-3 jatuh di C (rak 2) dan D (rak 3). Uji pemahaman: Apa yang terjadi jika jumlah rak lebih sedikit dari RF? -> Cassandra tetap menempatkan replika ke node berbeda di rak sama setelah satu putaran ring gagal menemukan rak unik).</p>
<h4>Batas Cakupan</h4><p>Cakupan: penempatan replika dalam 1 DC; penempatan lintas DC dibahas di Bab 5.</p>
<h4>Keterkaitan</h4><p>Menjelaskan bagaimana token-aware driver dan Read/Write Path memilih target node (Bab 9-10).</p>
<h4>Kesalahan umum</h4><p>Mengasumsikan replika ke-2 dan ke-3 selalu berada di node berdekatan secara IP alih-alih mengikuti posisi token dan aturan rak.</p>
  <p><strong>Sumber:</strong> Lakshman, A., &amp; Malik, P. (2010). Cassandra: A Decentralized Structured Storage System. ACM SIGOPS.</p>
</details>
<details>
<summary><h3>E. Rebalancing Ring Saat Penambahan dan Penghapusan Node</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu merencanakan alur pergerakan rentang token dan pembersihan data lama ketika kapasitas klaster berubah.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Proses bootstrap saat node baru mengambil alih sebagian rentang token</li>
<li>Mengapa Cassandra tidak otomatis menghapus data lama di node asal setelah bootstrap/decommission</li>
<li>Kewajiban menjalankan `nodetool cleanup` setelah penambahan node selesai</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Bootstrap = proses streaming data rentang token baru ke node yang bergabung; Cleanup = pembersihan key/partisi yang bukan lagi tanggung jawab node lokal.</p>
<h4>Rumus &amp; prosedur</h4><p>Prosedur ekspansi klaster aman: (1) Tambah node baru satu per satu (atau paralel terkendali), (2) Tunggu status UN di seluruh klaster, (3) Jalankan `nodetool cleanup` pada node-node lama.</p>
<h4>Contoh &amp; latihan</h4><p>Kasus: Klaster 3 node dengan RF=3 (masing-masing menyimpan 100% data, 600 GB/node) ditambah 3 node baru menjadi 6 node. Setelah bootstrap selesai, penggunaan disk node lama masih 600 GB hingga `nodetool cleanup` dijalankan dan menurunkannya menjadi ~300 GB/node. Uji pemahaman: Apa konsekuensi jika operator langsung menjalankan `nodetool cleanup` sebelum seluruh node baru selesai bergabung? -> Jika ada node baru yang gagal di tengah jalan, data cadangan di node lama bisa terhapus lebih cepat dari semestinya).</p>
<h4>Batas Cakupan</h4><p>Fokus: pergerakan token; perintah operasional spesifik node dibahas di Bab 17.</p>
<h4>Keterkaitan</h4><p>Terhubung langsung ke manajemen kapasitas disk (Bab 11 &amp; 16) dan prosedur operasional (Bab 17).</p>
<h4>Kesalahan umum</h4><p>Lupa menjalankan `nodetool cleanup` setelah scaling out hingga disk node lama tetap penuh oleh data yatim (orphaned data).</p>
  <p><strong>Sumber:</strong> Carpenter, J., &amp; Hewitt, E. (2022). Cassandra: The Definitive Guide (3rd ed., Bab 12).</p>
</details>
</details>

<details>
<summary><h2>Bab 5: Topologi Klaster, Snitch, dan Strategi Replikasi</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas perancangan topologi fisik dan logis klaster Cassandra, mencakup pemilihan strategi replikasi, konfigurasi Snitch yang sadar rak dan pusat data, serta arsitektur multi-region.</p>
<details>
<summary><h3>A. Keyspace, Replication Factor (RF), dan Prinsip Redundansi</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu menetapkan Replication Factor yang seimbang antara ketahanan data, kapasitas penyimpanan, dan biaya kuorum.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Keyspace sebagai unit isolasi konfigurasi replikasi</li>
<li>Analisis trade-off RF=1, RF=2, RF=3, dan RF=5</li>
<li>Mengapa RF=3 menjadi standar industri untuk sistem produksi</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Keyspace = ruang nama tingkat atas yang membungkus tabel-tabel dengan kebijakan replikasi sama; RF = jumlah salinan total setiap partisi di suatu datacenter.</p>
<h4>Rumus &amp; prosedur</h4><p>Kapasitas penyimpanan efektif: Disk_total_dibutuhkan = Data_logis * RF * (1 + overhead_compaction). Untuk STCS, overhead_compaction bisa mencapai 50-100% ruang sementara.</p>
<h4>Contoh &amp; latihan</h4><p>Kasus: Data logis sebesar 2 TB disimpan dengan RF=3 butuh 6 TB data bersih di klaster, plus minimal 30-50% ruang kosong untuk compaction hingga total kapasitas disk klaster minimal ~9-12 TB. Uji pemahaman: Mengapa RF=2 tidak disarankan untuk klaster yang memakai CL=QUORUM? -> Karena QUORUM untuk N=2 adalah 2; matinya 1 node langsung membuat kueri QUORUM gagal total).</p>
<h4>Batas Cakupan</h4><p>Fokus: perencanaan RF; strategi compaction yang memengaruhi ruang disk dibahas di Bab 11.</p>
<h4>Keterkaitan</h4><p>Menjadi parameter kunci dalam rumus kuorum Bab 2 dan perencanaan kapasitas Bab 16.</p>
<h4>Kesalahan umum</h4><p>Mengatur RF=1 di lingkungan staging lalu menyalin skema langsung ke produksi tanpa mengubah RF menjadi 3.</p>
  <p><strong>Sumber:</strong> Apache Cassandra Docs (2024): Data Replication and Keyspace Configuration.</p>
</details>
<details>
<summary><h3>B. SimpleStrategy vs NetworkTopologyStrategy</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu menimbang kedua strategi replikasi Cassandra dan membuktikan mengapa NetworkTopologyStrategy wajib dipakai sejak hari pertama.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Cara kerja SimpleStrategy: menempatkan replika murni berdasar urutan ring</li>
<li>Cara kerja NetworkTopologyStrategy: sadar rak dan mendukung replikasi per-datacenter</li>
<li>Risiko dan rumitnya migrasi strategi replikasi pada klaster yang sudah berjalan</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>SimpleStrategy = strategi dasar 1-DC yang mengabaikan rak/DC; NetworkTopologyStrategy (NTS) = strategi produksi yang memetakan RF secara eksplisit per nama datacenter.</p>
<h4>Rumus &amp; prosedur</h4><p>Sintaks NTS: `CREATE KEYSPACE app_ks WITH replication = {'class': 'NetworkTopologyStrategy', 'dc_jakarta': 3, 'dc_surabaya': 3};`.</p>
<h4>Contoh &amp; latihan</h4><p>Kasus: Tim memulai dengan SimpleStrategy RF=3 di satu DC. Saat perusahaan berekspansi menambah DC kedua untuk disaster recovery, mereka terpaksa menjalankan ALTER KEYSPACE ke NetworkTopologyStrategy diikuti `nodetool repair -full` di seluruh node. Uji pemahaman: Kapan satu-satunya waktu SimpleStrategy boleh digunakan? -> Hanya untuk klaster belajar lokal atau pengujian sementara satu mesin yang tidak pernah berkembang ke multi-rak/multi-DC).</p>
<h4>Batas Cakupan</h4><p>Cakupan: strategi replikasi di tingkat Keyspace; bukan replikasi lintas sistem eksternal.</p>
<h4>Keterkaitan</h4><p>Prasyarat langsung untuk Subbab C (Snitch) dan Subbab D (Rack-Awareness).</p>
<h4>Kesalahan umum</h4><p>Memakai SimpleStrategy di produksi cloud multi-AZ hingga tiga replika bisa saja menumpuk di satu Availability Zone sama.</p>
  <p><strong>Sumber:</strong> Carpenter, J., &amp; Hewitt, E. (2022). Cassandra: The Definitive Guide (3rd ed., Bab 5).</p>
</details>
<details>
<summary><h3>C. Peran Snitch: GossipingPropertyFileSnitch dan Cloud Snitches</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu mengatur Snitch untuk memberi tahu Cassandra posisi fisik node (datacenter dan rack) serta memilih jalur pembacaan tercepat.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Tugas ganda Snitch: pemetaan topologi (DC/rack) dan pengukuran kedekatan jaringan</li>
<li>GossipingPropertyFileSnitch (GPFS) sebagai standar fleksibel via cassandra-rackdc.properties</li>
<li>Ec2Snitch, Ec2MultiRegionSnitch, dan GoogleCloudSnitch di lingkungan cloud</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Snitch = komponen penentu lokasi topologi node (datacenter &amp; rack); Dynamic Snitch = lapisan pemantau latensi baca yang mencegah node lambat sementara.</p>
<h4>Rumus &amp; prosedur</h4><p>Konfigurasi standar di `cassandra-rackdc.properties`: `dc=dc_jakarta` dan `rack=rack_az1`, dipadukan dengan `endpoint_snitch: GossipingPropertyFileSnitch` di `cassandra.yaml`.</p>
<h4>Contoh &amp; latihan</h4><p>Kasus: Pada klaster di AWS region ap-southeast-3 dengan 3 Availability Zone, Ec2Snitch otomatis membaca metadata instance dan memetakan region sebagai DC serta AZ (a, b, c) sebagai rack. Uji pemahaman: Mengapa mengubah nama DC atau rack pada node yang sudah berisi data berbahaya? -> Karena mengubah lokasi topologi mematahkan pemetaan token replika dan dapat memicu data tidak ditemukan saat kueri).</p>
<h4>Batas Cakupan</h4><p>Cakupan: pemilihan dan konfigurasi Snitch; penyetelan parameter dynamic_snitch_badness_threshold dibahas di Bab 16.</p>
<h4>Keterkaitan</h4><p>Menghubungkan definisi keyspace NTS (Subbab B) dengan penempatan fisik di Subbab D.</p>
<h4>Kesalahan umum</h4><p>Memakai PropertyFileSnitch lama yang mewajibkan sinkronisasi manual berkas `cassandra-topology.properties` ke setiap node.</p>
  <p><strong>Sumber:</strong> Apache Cassandra Docs (2024): Snitches and Dynamic Snitching.</p>
</details>
<details>
<summary><h3>D. Rack-Awareness dan Isolasi Domain Kegagalan</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu merancang pemetaan rak logis dan jumlah node per rak agar kegagalan satu rak atau satu Availability Zone tidak menjatuhkan kuorum.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Aturan emas: jumlah rak ideal &gt;= Replication Factor (atau kelipatannya)</li>
<li>Dampak ketimpangan jumlah node antar-rak atas kapasitas disk</li>
<li>Simulasi kegagalan satu rak pada konfigurasi 3-rak vs 2-rak</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Rack-awareness = jaminan NTS bahwa replika dari satu partisi sebisa mungkin disebar ke rak berbeda; Failure Domain = lingkup infrastruktur yang dapat mati bersamaan (switch/power/AZ).</p>
<h4>Rumus &amp; prosedur</h4><p>Keseimbangan ideal: Jumlah_node(rak_1) = Jumlah_node(rak_2) = Jumlah_node(rak_3) untuk RF=3. Jika rak_1 memiliki 2 node dan rak_2 memiliki 4 node, setiap node di rak_1 akan menanggung beban replika 2x lipat.</p>
<h4>Contoh &amp; latihan</h4><p>Kasus: Klaster 6 node dengan RF=3 dibagi ke 3 AZ (masing-masing 2 node di AZ-a, AZ-b, AZ-c). Jika AZ-a padam total, seluruh partisi masih memiliki tepat 2 replika di AZ-b dan AZ-c hingga CL=LOCAL_QUORUM (2) tetap 100% aktif. Uji pemahaman: Apa akibatnya jika klaster 6 node (RF=3) hanya disebar ke 2 rak (3 node di rak 1, 3 node di rak 2)? -> Setiap partisi menaruh 2 replika di satu rak dan 1 di rak lain; jika rak yang memegang 2 replika mati, kueri QUORUM gagal).</p>
<h4>Batas Cakupan</h4><p>Fokus: desain topologi rak dalam satu region/DC; replikasi lintas benua dibahas di Subbab E.</p>
<h4>Keterkaitan</h4><p>Terhubung dengan Bab 4 (penempatan replika) dan Bab 17 (pemulihan node/rak).</p>
<h4>Kesalahan umum</h4><p>Menempatkan jumlah node yang tidak simetris antar-rak hingga satu rak penuh lebih cepat dibanding rak lainnya.</p>
  <p><strong>Sumber:</strong> AxonOps (2024): Cassandra Production Architecture: Racks and Availability Zones.</p>
</details>
<details>
<summary><h3>E. Arsitektur Multi-Region, Isolasi Beban Kerja, dan Latensi WAN</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu merancang klaster multi-datacenter untuk pemulihan bencana aktif-aktif maupun isolasi beban kerja analitik dari lalu lintas OLTP.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Pola 1: Active-Active multi-region untuk latensi pengguna rendah di berbagai benua</li>
<li>Pola 2: Dedicated DC untuk analitik (Spark/Flink) terpisah dari DC OLTP</li>
<li>Optimasi bandwidth WAN: kompresi internode dan penghindaran lintas-DC pada jalur baca</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Inter-DC replication = pengiriman mutasi dari koordinator ke satu node per DC tujuan yang meneruskan ke replika lokal DC tersebut; internode_compression = kompresi lalu lintas antar-node.</p>
<h4>Rumus &amp; prosedur</h4><p>Hemat bandwidth lintas-DC: Koordinator mengirim 1 pesan ke DC tujuan alih-alih RF pesan; total trafik WAN = Ukuran_mutasi * (Jumlah_DC - 1).</p>
<h4>Contoh &amp; latihan</h4><p>Kasus: Perusahaan logistik memisahkan klaster menjadi `dc_oltp` (6 node NVMe, RF=3) untuk aplikasi kurir dan `dc_analytics` (4 node HDD besar, RF=2) untuk pembacaan Spark. Kueri analitik berat di `dc_analytics` tidak memengaruhi p99 latensi `dc_oltp`. Uji pemahaman: Bagaimana driver di aplikasi web mencegah kueri tanpa sadar menyentuh `dc_analytics`? -> Dengan menetapkan `local_datacenter='dc_oltp'` pada driver dan memakai `LOCAL_QUORUM`).</p>
<h4>Batas Cakupan</h4><p>Cakupan: topologi multi-DC Cassandra; detail integrasi Spark/Flink dibahas di Bab 19.</p>
<h4>Keterkaitan</h4><p>Menyempurnakan konsep LOCAL_QUORUM dari Bab 2 dan menjadi dasar studi kasus Bab 19.</p>
<h4>Kesalahan umum</h4><p>Membiarkan `dc_analytics` tanpa isolasi konsistensi lokal hingga kueri OLTP ikut menunggu node analitik yang sibuk menjalankan compaction.</p>
  <p><strong>Sumber:</strong> Carpenter, J., &amp; Hewitt, E. (2022). Cassandra: The Definitive Guide (3rd ed., Bab 10).</p>
</details>
</details>

<details>
<summary><h2>Bab 6: Model Data Wide-Column dan Prinsip Query-First Design</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas pergeseran paradigma dari pemodelan relasional menuju Query-First Design pada Cassandra, struktur hierarkis partisi dan baris, serta disiplin perancangan Primary Key untuk mencegah hotspot.</p>
<details>
<summary><h3>A. Hierarki Penyimpanan: Keyspace, Table, Partition, Row, dan Cell</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu memetakan struktur logis tabel CQL ke representasi fisik partisi dan sel bertimestamp dalam storage engine.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Perbedaan tabel CQL logis dengan partisi fisik berdimensi dua</li>
<li>Anatomi setiap Cell: nama kolom, nilai, timestamp penulisan, dan TTL opsional</li>
<li>Konsep sparse storage: kolom bernilai NULL tidak memakan ruang baris</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Partition = unit atomik replikasi yang diidentifikasi oleh Partition Key; Row = entri unik dalam partisi; Cell = pasangan kolom-nilai dengan metadata writetime.</p>
<h4>Rumus &amp; prosedur</h4><p>Jumlah sel maksimum per partisi secara teoretis mencapai 2 miliar sel, namun batas sehat produksi adalah &lt; 100.000 baris atau &lt; 100 MB per partisi.</p>
<h4>Contoh &amp; latihan</h4><p>Kasus: Tabel `user_profiles` memiliki 20 kolom, tetapi baris `u101` hanya mengisi 4 kolom; Cassandra hanya menyimpan 4 sel tanpa mengalokasikan ruang untuk 16 kolom kosong. Uji pemahaman: Jika satu baris memiliki 5 kolom terisi dan 1 di-update, berapa banyak sel yang diperbarui timestamp-nya? -> Hanya 1 sel yang di-update, bukan seluruh baris).</p>
<h4>Batas Cakupan</h4><p>Cakupan: model data fisik dan logis Cassandra; format biner SSTable dibahas di Bab 9.</p>
<h4>Keterkaitan</h4><p>Dasar perancangan Primary Key di Subbab D dan pemahaman Last-Write-Wins di Bab 10.</p>
<h4>Kesalahan umum</h4><p>Menyamakan satu baris CQL dengan satu partisi tunggal padahal satu partisi bisa menampung ribuan baris yang diurutkan oleh clustering columns.</p>
  <p><strong>Sumber:</strong> Apache Cassandra Docs (2024): Data Modeling Concepts: Partitions, Rows, and Cells.</p>
</details>
<details>
<summary><h3>B. Pergeseran Paradigma: Relational Normalization vs Query-First Design</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu menerapkan metodologi desain berorientasi kueri (Chebotko diagrams) dari daftar akses aplikasi menuju definisi tabel CQL.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Mengapa normalisasi 3NF gagal pada klaster tanpa JOIN terdistribusi</li>
<li>Langkah Query-First: identifikasi entitas -&gt; daftar kueri aplikasi -&gt; satu tabel per kueri</li>
<li>Mengelola redundansi data terkendali sebagai kompromi kecepatan baca O(1)</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Query-First Design = perancangan skema dimulai dari pola akses SELECT yang dibutuhkan aplikasi; Denormalisasi = duplikasi atribut ke beberapa tabel demi membaca dari satu partisi.</p>
<h4>Rumus &amp; prosedur</h4><p>Metodologi 4 langkah: (1) Buat Entity-Relationship logis, (2) Daftarkan seluruh kueri + frekuensi/SLA, (3) Petakan tiap kueri ke tabel ber-partition key tunggal, (4) Validasi batas ukuran partisi.</p>
<h4>Contoh &amp; latihan</h4><p>Kasus: Aplikasi toko buku butuh mencari buku berdasar `isbn` dan berdasar `author_id`. Alih-alih indeks mahal, dibuat dua tabel terpisah: `books_by_isbn` dan `books_by_author`. Uji pemahaman: Jika ada 3 pola kueri berbeda untuk data pesanan (`by_order_id`, `by_customer_date`, `by_merchant_status`), berapa tabel Cassandra yang ideal? -> 3 tabel terdenormalisasi).</p>
<h4>Batas Cakupan</h4><p>Fokus: metodologi pemodelan; sinkronisasi tulis lintas tabel dibahas pada Batch di Bab 8.</p>
<h4>Keterkaitan</h4><p>Melanjutkan perbandingan RDBMS di Bab 1 dan menjadi pengantar Subbab C.</p>
<h4>Kesalahan umum</h4><p>Membuat skema tabel terlebih dahulu lalu baru memikirkan kueri SELECT apa yang akan dijalankan di aplikasi.</p>
  <p><strong>Sumber:</strong> Chebotko, A., Kashlev, A., &amp; Lu, S. (2015). A Big Data Modeling Methodology for Apache Cassandra. IEEE International Congress on Big Data, 238-245.</p>
</details>
<details>
<summary><h3>C. Desain Satu-Tabel-per-Kueri dan Pengelolaan Duplikasi Data</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu menghitung biaya penyimpanan akibat denormalisasi dan menjaga konsistensi antar-tabel turunan tanpa mekanisme foreign key.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Trade-off disk murah vs I/O baca acak yang mahal</li>
<li>Pemilihan kolom statis (STATIC) untuk atribut induk yang berulang di satu partisi</li>
<li>Strategi sinkronisasi tulis: UNLOGGED/LOGGED BATCH vs event-driven consumer</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>STATIC column = kolom yang nilainya dibagi bersama oleh seluruh baris dalam satu partition key sama; Write amplification = rasio total bait tertulis dibanding data logis.</p>
<h4>Rumus &amp; prosedur</h4><p>Beban tulis denormalisasi: T_tulis_total = K * T_baris, dengan K jumlah tabel turunan. Penggunaan kolom STATIC menghemat penyimpanan atribut induk sebesar (R - 1) * ukuran_atribut per partisi ber-R baris.</p>
<h4>Contoh &amp; latihan</h4><p>Kasus: Pada tabel `orders_by_customer`, nama dan alamat pelanggan dijadikan kolom `STATIC` hingga disimpan satu kali per partisi meski pelanggan memiliki 500 baris pesanan. Uji pemahaman: Kapan kolom STATIC tidak cocok digunakan? -> Saat nilai kolom tersebut berbeda-beda untuk setiap baris clustering dalam partisi sama).</p>
<h4>Batas Cakupan</h4><p>Cakupan: pola denormalisasi dan kolom STATIC; detail mekanisme BATCH dibahas di Bab 8.</p>
<h4>Keterkaitan</h4><p>Berhubungan dengan Subbab B dan optimasi ruang penyimpanan di Bab 11.</p>
<h4>Kesalahan umum</h4><p>Menduplikasi seluruh payload JSON besar ke 5 tabel sekaligus alih-alih hanya menyalin kolom filter dan atribut ringkas yang benar-benar ditampilkan.</p>
  <p><strong>Sumber:</strong> Carpenter, J., &amp; Hewitt, E. (2022). Cassandra: The Definitive Guide (3rd ed., Bab 4).</p>
</details>
<details>
<summary><h3>D. Anatomi Primary Key: Partition Key dan Clustering Columns</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu menulis definisi `PRIMARY KEY ((pk1, pk2), ck1, ck2)` yang tepat untuk mengontrol baik distribusi node maupun pengurutan di disk.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Sintaks kurung ganda untuk membedakan Partition Key komposit dan Clustering Columns</li>
<li>Peran Partition Key menentukan node pemilik token</li>
<li>Peran Clustering Columns mengurutkan baris di SSTable secara fisik</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>PRIMARY KEY ((K1, K2), C1, C2) menempatkan K1,K2 sebagai penentu hash Murmur3 dan C1,C2 sebagai penentu urutan B-tree/Trie dalam partisi.</p>
<h4>Rumus &amp; prosedur</h4><p>Aturan kueri WHERE: klausa WHERE wajib menyertakan seluruh Partition Key dengan operator `=` (atau `IN` terbatas), dan hanya dapat menjalankan range query (`&gt;`, `&lt;`, `BETWEEN`) pada Clustering Column setelah kolom sebelumnya diset `=`.</p>
<h4>Contoh &amp; latihan</h4><p>Kasus: Tabel `PRIMARY KEY ((sensor_id), recorded_at, event_id)` membuat kueri rentang waktu `WHERE sensor_id = 'S1' AND recorded_at &gt;= '2026-12-01'`. Uji pemahaman: Mengapa kueri `WHERE sensor_id = 'S1' AND event_id = 'E9'` tanpa `recorded_at` ditolak CQL? -> Karena `recorded_at` adalah clustering column pertama yang tidak dapat dilompati dalam urutan pengurutan fisik).</p>
<h4>Batas Cakupan</h4><p>Cakupan: sintaks dan aturan eksekusi Primary Key; klausa `CLUSTERING ORDER BY` dibahas di Bab 7.</p>
<h4>Keterkaitan</h4><p>Prasyarat mutlak untuk menulis DDL di Bab 8 dan menguasai pencarian SSTable di Bab 10.</p>
<h4>Kesalahan umum</h4><p>Menukar posisi Clustering Column yang ber-kardinalitas tinggi di depan kolom filter kesetaraan hingga kueri rentang tidak dapat dieksekusi.</p>
  <p><strong>Sumber:</strong> Apache Cassandra Docs (2024): CQL Primary Key, Partition Key, and Clustering Columns.</p>
</details>
<details>
<summary><h3>E. Composite Partition Key dan Pencegahan Partisi Panas (Hotspots)</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu mendeteksi dan memecah hotspot distribusi dengan menambahkan komponen pengacak atau dimensi waktu ke Partition Key.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Identifikasi kunci ber-kardinalitas rendah (misal `country`, `status`, `boolean`)</li>
<li>Teknik Composite Partition Key untuk menyebar beban ke banyak node</li>
<li>Teknik Write Salting (penambahan bucket integer `0..K-1`) untuk kunci selebriti/super-hot</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Hotspot = kondisi satu atau beberapa node menanggung porsi trafik jauh melebihi rata-rata klaster akibat kemiringan hash kunci; Salting = penambahan sufiks acak/deterministik `0..B-1` ke partition key.</p>
<h4>Rumus &amp; prosedur</h4><p>Dengan K bucket salting (`PRIMARY KEY ((entity_id, salt_bucket), ts)`), beban tulis satu entitas panas tersebar ke min(K, N_node) node, sementara pembacaan lengkap perlu K kueri paralel asinkron.</p>
<h4>Contoh &amp; latihan</h4><p>Kasus: Akun media sosial dengan 50 juta pengikut memicu hotspot jika `account_id` menjadi partition key tunggal untuk feed. Penambahan `bucket_id` (0-15) menyebar penulisan ke 16 partisi berbeda di seluruh klaster. Uji pemahaman: Apa konsekuensi jika `status = 'ACTIVE'` dipakai sebagai partition key tunggal? -> Seluruh data aktif menumpuk di maksimal RF node saja).</p>
<h4>Batas Cakupan</h4><p>Cakupan: pencegahan hotspot pada tingkat skema; pemantauan hot-key via `nodetool toppartitions` dibahas di Bab 17.</p>
<h4>Keterkaitan</h4><p>Melengkapi Subbab D dan menjadi dasar teknik bucketing waktu di Bab 7.</p>
<h4>Kesalahan umum</h4><p>Memakai `status` atau `tenant_tier` berjumlah 3 nilai unik sebagai satu-satunya partition key di klaster 20 node.</p>
  <p><strong>Sumber:</strong> Carpenter, J., &amp; Hewitt, E. (2022). Cassandra: The Definitive Guide (3rd ed., Bab 4).</p>
</details>
<details>
<summary><h3>F. Batas Ukuran Partisi Ideal (&lt; 100 MB, &lt; 100.000 Baris) dan Dampaknya</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu menghitung proyeksi ukuran partisi dari tipe data kolom dan membatasi pertumbuhannya agar tidak melumpuhkan GC dan compaction.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Mengapa partisi raksasa (&gt; 1 GB) mengganggu compaction, repair, dan heap JVM</li>
<li>Rumus estimasi ukuran partisi di disk sebelum kompresi</li>
<li>Pengecekan partisi gemuk memakai `nodetool tablehistograms`</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Wide partition = partisi dengan jumlah baris atau ukuran bait melampaui ambang sehat operasional (&gt; 100 MB atau &gt; 100.000 baris); Partition size = jumlah ukuran header partisi + seluruh sel aktif + tombstone.</p>
<h4>Rumus &amp; prosedur</h4><p>Estimasi ukuran partisi: Size_partisi = N_baris * (Ukuran_clustering_keys + Jumlah_kolom_non_pk * (Ukuran_nama_kolom + Ukuran_nilai + 15 byte metadata)).</p>
<h4>Contoh &amp; latihan</h4><p>Kasus: Sensor mengirim 1 baris berukuran 120 byte setiap 1 detik. Dalam 1 tahun (31.536.000 detik), satu partisi tanpa bucketing membengkak menjadi ~3,78 GB (31,5 juta baris)—jauh melampaui batas 100 MB. Uji pemahaman: Berapa ukuran partisi tersebut jika di-bucket per hari (86.400 detik)? -> 86.400 * 120 B ≈ 10,37 MB, sangat sehat).</p>
<h4>Batas Cakupan</h4><p>Cakupan: kalkulasi kapasitas partisi; strategi bucketing waktu diuraikan di Bab 7.</p>
<h4>Keterkaitan</h4><p>Terkait langsung dengan stabilitas JVM (Bab 16) dan efisiensi Merkle Tree repair (Bab 13).</p>
<h4>Kesalahan umum</h4><p>Membiarkan partisi tumbuh tanpa batas waktu karena mengandalkan klaim historis bahwa Cassandra mendukung 2 miliar kolom.</p>
  <p><strong>Sumber:</strong> AxonOps (2024): Cassandra Data Modeling: Partition Sizing Guidelines.</p>
</details>
</details>

<details>
<summary><h2>Bab 7: Pola Pemodelan Lanjutan: Time-Series, Bucketing, dan Koleksi</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan pola pemodelan tingkat lanjut untuk data deret waktu (time-series), pemakaian tipe koleksi serta UDT secara aman, batas counter terdistribusi, dan penghindaran antipola CQL.</p>
<details>
<summary><h3>A. Pola Time-Series dan Pengurutan Fisik CLUSTERING ORDER BY</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu merancang tabel time-series dengan urutan terbaru-di-awal (`DESC`) agar pembacaan N peristiwa terakhir berlangsung seketika.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Pemanfaatan `WITH CLUSTERING ORDER BY (ts DESC)` pada definisi tabel</li>
<li>Keunggulan baca `LIMIT N` saat baris terbaru tersimpan di awal partisi</li>
<li>Penggunaan `TIMEUUID` vs `TIMESTAMP` untuk mencegah tabrakan peristiwa di milidetik sama</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>CLUSTERING ORDER BY = direktif fisik pengurutan baris dalam partisi pada Memtable dan SSTable; TIMEUUID = UUID versi 1 berbasis waktu 100-nanodetik + pengenal unik.</p>
<h4>Rumus &amp; prosedur</h4><p>Kueri `SELECT * FROM events WHERE device_id = ? AND bucket = ? LIMIT 50` dengan `CLUSTERING ORDER BY (event_ts DESC)` membaca 50 baris pertama langsung dari puncak partisi tanpa memindai baris lama.</p>
<h4>Contoh &amp; latihan</h4><p>Kasus: Sistem pemantauan ATM mencatat status transaksi dengan `PRIMARY KEY ((atm_id, month), event_time)` dan `CLUSTERING ORDER BY (event_time DESC)`. Dasbor operator selalu mengambil 20 kejadian terbaru dalam &lt; 2 ms. Uji pemahaman: Mengapa `TIMESTAMP` tunggal berisiko menimpa data jika dua event terjadi pada milidetik sama di satu perangkat? -> Karena timestamp memiliki resolusi milidetik hingga Primary Key bentrok dan memicu upsert).</p>
<h4>Batas Cakupan</h4><p>Cakupan: pengurutan fisik dalam partisi; bukan windowing analitik Spark.</p>
<h4>Keterkaitan</h4><p>Terhubung dengan TWCS di Bab 11 dan studi kasus IoT di Bab 19.</p>
<h4>Kesalahan umum</h4><p>Mengurutkan secara `ASC` lalu mencoba membaca data terbaru dengan memindai seluruh partisi dari awal.</p>
  <p><strong>Sumber:</strong> Apache Cassandra Docs (2024): Time-Series Data Modeling and Clustering Order.</p>
</details>
<details>
<summary><h3>B. Teknik Time-Bucketing: Harian, Mingguan, dan Bulanan</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu memilih granularitas bucket waktu yang tepat agar ukuran partisi tetap stabil di bawah 100 MB untuk laju ingest yang bervariasi.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Rumus penentuan lebar bucket berdasar laju tulis dan ukuran baris</li>
<li>Pola komposit `((entity_id, time_bucket), event_ts)`</li>
<li>Pola kueri multi-bucket di sisi aplikasi ketika rentang tanggal melintasi batas bucket</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Time-bucketing = pemecahan deret waktu tak terbatas menjadi segmen waktu berhingga (jam, hari, minggu, bulan) yang dijadikan bagian dari Partition Key.</p>
<h4>Rumus &amp; prosedur</h4><p>Lebar bucket maksimal: T_bucket &lt;= (50 MB) / (Rate_baris_per_detik * Ukuran_baris_byte). Target 50 MB memberi ruang aman jauh di bawah batas 100 MB.</p>
<h4>Contoh &amp; latihan</h4><p>Kasus: Perangkat IoT mengirim 500 byte data tiap 5 detik (100 byte/detik = 8,64 MB/hari). Dengan bucket bulanan (~260 MB), partisi terlalu gemuk; dengan bucket mingguan (~60 MB) atau harian (~8,64 MB), ukuran partisi tetap optimal. Uji pemahaman: Jika sensor mengirim 2 KB tiap 10 detik, hitung ukuran partisi 1 hari (8.640 baris) dan tentukan apakah bucket harian aman -> 8.640 * 2 KB = 17,28 MB, sangat aman).</p>
<h4>Batas Cakupan</h4><p>Cakupan: bucketing waktu pada kunci partisi; penghapusan data kedaluwarsa via TTL dan TWCS dibahas di Bab 8 dan 11.</p>
<h4>Keterkaitan</h4><p>Menghindari masalah partisi raksasa (Bab 6F) dan menjadi standar wajib pada Bab 19.</p>
<h4>Kesalahan umum</h4><p>Memakai bucket tahunan untuk data berfrekuensi tinggi hingga satu partisi membengkak hingga puluhan gigabita.</p>
  <p><strong>Sumber:</strong> Carpenter, J., &amp; Hewitt, E. (2022). Cassandra: The Definitive Guide (3rd ed., Bab 4).</p>
</details>
<details>
<summary><h3>C. Tipe Koleksi (Set, List, Map) dan Kata Kunci FROZEN</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu memakai tipe `set`, `list`, dan `map` secara aman serta menguasai kapan wajib membungkusnya dengan `frozen&lt;...&gt;`.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Perbedaan internal koleksi non-frozen (mutasi per-elemen) vs frozen (blob utuh)</li>
<li>Mengapa `list` membuat tombstone saat elemen dihapus atau di-prepend</li>
<li>Batas ukuran koleksi (kurang dari beberapa ratus elemen / &lt; 1 MB) agar tidak memicu baca penuh</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Collection = tipe majemuk CQL (`set&lt;T&gt;`, `list&lt;T&gt;`, `map&lt;K,V&gt;`); frozen&lt;T&gt; = menserialisasikan nilai majemuk menjadi satu nilai biner tunggal yang tidak dapat diubah sebagian.</p>
<h4>Rumus &amp; prosedur</h4><p>Aturan wajib: koleksi yang dijadikan bagian dari `PRIMARY KEY` atau berisi koleksi bersarang wajib bertipe `frozen&lt;...&gt;`. Operasi `UPDATE ... SET tags = tags + {'baru'}` pada `set` non-frozen tidak membaca data lama.</p>
<h4>Contoh &amp; latihan</h4><p>Kasus: Tabel `products` menyimpan label singkat via `tags set&lt;text&gt;` (maksimal 15 item) untuk penambahan atomik, sedangkan metadata konfigurasi statis memakai `frozen&lt;map&lt;text, text&gt;&gt;` agar bisa diindeks SAI dengan overhead minimal. Uji pemahaman: Mengapa menyimpan 50.000 log peristiwa dalam satu kolom `list&lt;text&gt;` adalah antipola berat? -> Setiap pembacaan kolom `list` harus memuat seluruh 50.000 elemen sekaligus ke memori).</p>
<h4>Batas Cakupan</h4><p>Cakupan: tipe koleksi CQL; indeks pada koleksi melalui SAI dibahas di Bab 14.</p>
<h4>Keterkaitan</h4><p>Berhubungan dengan pembahasan tombstone di Bab 12 (terutama operasi `list` index update).</p>
<h4>Kesalahan umum</h4><p>Memakai `list&lt;text&gt;` untuk antrean bervolume besar hingga operasi hapus indeks memicu pembacaan tersembunyi dan penumpukan tombstone.</p>
  <p><strong>Sumber:</strong> Apache Cassandra Docs (2024): CQL Collection Types and Frozen Keyword.</p>
</details>
<details>
<summary><h3>D. User-Defined Types (UDT) dan Kapan Memilih Kolom Datar</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu merancang UDT untuk mengelompokkan atribut bernilai majemuk tanpa mengorbankan fleksibilitas evolusi skema.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Sintaks `CREATE TYPE` untuk tipe seperti alamat atau koordinat</li>
<li>Perbedaan `frozen&lt;udt&gt;` vs non-frozen UDT (Cassandra 3.6+)</li>
<li>Kapan memecah UDT menjadi kolom terpisah lebih baik bagi kompresi dan evolusi</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>UDT (User-Defined Type) = tipe data komposit kustom bernama di tingkat keyspace; Non-frozen UDT = UDT yang tiap field-nya dapat di-update independen seperti sel terpisah.</p>
<h4>Rumus &amp; prosedur</h4><p>Prosedur aman: batasi UDT pada struktur kecil yang selalu dibaca utuh bersama (misal `address_type` berisi jalan, kota, kode_pos), dan hindari kedalaman bersarang &gt; 2 tingkat.</p>
<h4>Contoh &amp; latihan</h4><p>Kasus: Keyspace `ecommerce` mendefinisikan `CREATE TYPE alamat (jalan text, kota text, kode_pos text);` lalu menyematkannya sebagai `alamat_kirim frozen&lt;alamat&gt;`. Uji pemahaman: Apa keterbatasan jika kita menyimpan seluruh objek `order` sebagai `frozen&lt;udt&gt;` padahal hanya `status` yang sering berubah? -> Setiap pembaruan `status` harus menulis ulang seluruh blob UDT).</p>
<h4>Batas Cakupan</h4><p>Fokus: desain UDT di CQL; bukan serialisasi Protobuf/Avro di sisi aplikasi.</p>
<h4>Keterkaitan</h4><p>Melengkapi Subbab C dan DDL di Bab 8.</p>
<h4>Kesalahan umum</h4><p>Membungkus seluruh dokumen JSON bersarang dalam UDT raksasa untuk meniru MongoDB, padahal akses kolom individual jauh lebih efisien di Cassandra.</p>
  <p><strong>Sumber:</strong> Apache Cassandra Docs (2024): CQL User-Defined Types (UDTs).</p>
</details>
<details>
<summary><h3>E. Counters Terdistribusi dan Batas Konsistensinya</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu menerapkan tabel `COUNTER` untuk metrik penjumlahan serta menguasai mengapa counter tidak idempoten.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Isolasi wajib: kolom `counter` tidak boleh dicampur dengan kolom non-counter dalam satu tabel</li>
<li>Mekanisme shard counter internal sejak Cassandra 2.1+</li>
<li>Mengapa retry tulis pada timeout dapat memicu double-counting</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Counter = tipe kolom 64-bit khusus yang hanya mendukung operasi `UPDATE ... SET c = c + N` atau `c - N`; Non-idempoten = pengulangan perintah membuat hasil berbeda.</p>
<h4>Rumus &amp; prosedur</h4><p>Aturan operasional: jangan pernah menyetel `TTL` pada kolom counter, jangan lakukan `INSERT` pada tabel counter, dan hindari retry otomatis driver (`DefaultRetryPolicy` tidak mengulang counter).</p>
<h4>Contoh &amp; latihan</h4><p>Kasus: Portal berita menghitung tayangan artikel per jam lewat `CREATE TABLE page_views (article_id text, hour_bucket text, views counter, PRIMARY KEY ((article_id), hour_bucket))`. Jika terjadi `WriteTimeoutException`, aplikasi tidak mengulang inkremen demi menjaga akurasi perkiraan. Uji pemahaman: Mengapa `counter` tidak cocok untuk saldo rekening bank? -> Karena tidak mendukung LWT/kondisi atomik dan berisiko selisih hitung saat retry atau kehilangan hint).</p>
<h4>Batas Cakupan</h4><p>Cakupan: tipe `counter` bawaan CQL; sistem akuntansi presisi dibahas memakai LWT di Bab 15.</p>
<h4>Keterkaitan</h4><p>Terhubung dengan pengecualian TTL di Bab 8 dan risiko retry di Bab 13.</p>
<h4>Kesalahan umum</h4><p>Mencoba menambahkan kolom `last_updated timestamp` ke tabel yang memiliki kolom `counter`.</p>
  <p><strong>Sumber:</strong> Carpenter, J., &amp; Hewitt, E. (2022). Cassandra: The Definitive Guide (3rd ed., Bab 4 &amp; 9).</p>
</details>
<details>
<summary><h3>F. Antipola Skema: ALLOW FILTERING, Multi-Partition IN, dan Scan Penuh</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu mengenali kueri berbahaya sebelum masuk produksi serta merefaktor skema untuk menghilangkannya.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Mengapa `ALLOW FILTERING` memicu pemindaian seluruh node klaster secara diam-diam</li>
<li>Jebakan `WHERE pk IN (1000_keys)` yang membebani koordinator tunggal</li>
<li>Alternatif aman: tabel denormalisasi, SAI, atau kueri asinkron paralel oleh driver</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>ALLOW FILTERING = perintah eksplisit memaksa koordinator menyaring baris setelah membaca banyak partisi; Scatter-gather = penyebaran satu permintaan baca ke seluruh ring.</p>
<h4>Rumus &amp; prosedur</h4><p>Batas aman operator `IN`: batasi jumlah item `IN (...)` pada partition key &lt;= 10-20 item saja; untuk &gt; 20 kunci, kirim kueri tunggal asinkron per kunci agar driver merutekan langsung ke replika via token-aware routing.</p>
<h4>Contoh &amp; latihan</h4><p>Kasus: Kueri `SELECT * FROM users WHERE city = 'Bandung' ALLOW FILTERING` pada tabel ber-partition key `user_id` harus memeriksa seluruh 50 juta partisi di 12 node. Solusinya adalah membuat tabel `users_by_city` atau memakai indeks SAI. Uji pemahaman: Mengapa `WHERE pk IN (k1, k2, ..., k500)` membuat koordinator berisiko OutOfMemory? -> Karena satu koordinator harus mengumpulkan dan menyatukan 500 respons partisi dari seluruh klaster sekaligus).</p>
<h4>Batas Cakupan</h4><p>Cakupan: antipola CQL; solusi berbasis SAI dibahas lengkap di Bab 14.</p>
<h4>Keterkaitan</h4><p>Menutup rangkaian pemodelan data Bab 6-7 sebelum masuk ke detail eksekusi CQL di Bab 8.</p>
<h4>Kesalahan umum</h4><p>Menambahkan `ALLOW FILTERING` di kode aplikasi sebagai jalan pintas agar pesan error CQL hilang saat pengembangan.</p>
  <p><strong>Sumber:</strong> AxonOps (2024): Cassandra Anti-Patterns: ALLOW FILTERING and Large IN Queries.</p>
</details>
</details>

<details>
<summary><h2>Bab 8: Cassandra Query Language (CQL): DDL, DML, TTL, dan Batch</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas eksekusi operasional CQL mencakup definisi DDL, sifat upsert pada DML berbasis timestamp, siklus Time-To-Live (TTL), semantik BATCH yang sering disalahpahami, serta optimasi driver klien.</p>
<details>
<summary><h3>A. Semantik DDL: Keyspace, Table Properties, dan Evolusi Skema</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu menulis perintah `CREATE/ALTER KEYSPACE` dan `CREATE/ALTER TABLE` beserta properti penyimpanan dan caching-nya.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Properti tabel penting: `compaction`, `compression`, `gc_grace_seconds`, `bloom_filter_fp_chance`</li>
<li>Evolusi skema aman: `ALTER TABLE ADD` tanpa kunci tabel dan batas `ALTER TABLE DROP`</li>
<li>Mengapa `DROP` kolom hanya menyembunyikan metadata sebelum pembersihan fisik</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>DDL = Data Definition Language; Compression = kompresi blok SSTable (LZ4Compressor default, ZstdCompressor untuk rasio tinggi).</p>
<h4>Rumus &amp; prosedur</h4><p>Kompresi standar: `WITH compression = {'class': 'LZ4Compressor', 'chunk_length_in_kb': 16};` menyeimbangkan kecepatan dekompresi baca acak dan penghematan ruang ~40-60%.</p>
<h4>Contoh &amp; latihan</h4><p>Kasus: Menurunkan `chunk_length_in_kb` dari 64 KB ke 16 KB pada tabel ber-baca acak tinggi mengurangi jumlah bait yang didekompresi per kueri titik hingga 4x lipat. Uji pemahaman: Apa syarat mutlak sebelum menjalankan `ALTER TABLE` otomatis di skrip migrasi CI/CD? -> Jalankan DDL secara sekuensial dari satu klien dan tunggu konvergensi schema agreement antar-node).</p>
<h4>Batas Cakupan</h4><p>Cakupan: sintaks DDL CQL; detail parameter tiap properti dibahas pada bab storage (Bab 9-12).</p>
<h4>Keterkaitan</h4><p>Berhubungan dengan schema agreement di Bab 3 dan optimasi read path di Bab 10.</p>
<h4>Kesalahan umum</h4><p>Menjalankan banyak `ALTER TABLE` serentak dari beberapa container aplikasi saat startup hingga memicu schema disagreement.</p>
  <p><strong>Sumber:</strong> Apache Cassandra Docs (2024): CQL Data Definition Language (DDL) Reference.</p>
</details>
<details>
<summary><h3>B. Operasi DML sebagai Upsert Berbasis Timestamp (Last-Write-Wins)</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu mengurai mengapa `INSERT` dan `UPDATE` identik di level storage engine serta bagaimana `WRITETIME` menentukan pemenang konflik.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Tidak ada read-before-write pada `INSERT`/`UPDATE` reguler</li>
<li>Penyimpanan timestamp mikrodetik (`USING TIMESTAMP`) di setiap sel</li>
<li>Perilaku `DELETE` kolom/baris dan penyisipan nilai `NULL` yang menciptakan tombstone</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Upsert = operasi tulis yang menyisipkan baris jika belum ada atau menimpa kolom jika sudah ada tanpa memeriksa keberadaan data terlebih dahulu; WRITETIME = fungsi CQL pembaca timestamp sel.</p>
<h4>Rumus &amp; prosedur</h4><p>Resolusi konflik LWW (Last-Write-Wins): jika dua mutasi menulis sel sama dengan `t1 &lt; t2`, nilai dengan `t2` menang; jika `t1 == t2`, pemenang ditentukan oleh perbandingan leksikografis nilai bait secara deterministik.</p>
<h4>Contoh &amp; latihan</h4><p>Kasus: Kueri `SELECT WRITETIME(email) FROM users WHERE user_id = 'u1'` mengembalikan `1734312000123456`. Jika klien menyisipkan `UPDATE users SET phone = null`, Cassandra menulis tombstone penghapusan alih-alih mengabaikan kolom tersebut. Uji pemahaman: Mengapa sinkronisasi waktu NTP/Chrony di seluruh node penting untuk LWW, dan jam siapa yang dipakai? -> Secara default jam node koordinator dipakai, hingga selisih jam antar-koordinator bisa membuat tulis yang lebih baru kalah timestamp).</p>
<h4>Batas Cakupan</h4><p>Cakupan: DML standar tanpa kondisi; Conditional Updates (`IF`) dibahas di Bab 15.</p>
<h4>Keterkaitan</h4><p>Dasar langsung untuk menguasai Write Path (Bab 9) dan Tombstones (Bab 12).</p>
<h4>Kesalahan umum</h4><p>Mengirim nilai `null` pada prepared statement untuk kolom yang tidak ingin diubah, yang tanpa sadar menciptakan ribuan tombstone.</p>
  <p><strong>Sumber:</strong> Kleppmann (2017), Designing Data-Intensive Applications (Bab 5: Detecting Concurrent Writes).</p>
</details>
<details>
<summary><h3>C. Time-To-Live (TTL): Kedaluwarsa Sel Otomatis dan Perhitungannya</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu memakai `USING TTL` dan `default_time_to_live` untuk retensi data otomatis serta memprediksi konversinya menjadi tombstone.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Penetapan TTL tingkat tabel (`default_time_to_live`) vs tingkat pernyataan (`USING TTL detik`)</li>
<li>Bagaimana sel TTL kedaluwarsa otomatis berubah menjadi tombstone pada waktunya</li>
<li>Batas TTL di format SSTable `na`/`nb` (2038 overflow) yang telah diperbaiki di format `oa` Cassandra 5.0</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>TTL = durasi hidup sel dalam detik sejak waktu tulis; localDeletionTime = stempel waktu lokal saat sel akan dianggap kedaluwarsa.</p>
<h4>Rumus &amp; prosedur</h4><p>Kapan sel hilang fisik: T_hapus_fisik &gt;= T_tulis + TTL + gc_grace_seconds, dan hanya setelah compaction memproses SSTable tersebut.</p>
<h4>Contoh &amp; latihan</h4><p>Kasus: Tabel sesi login memakai `default_time_to_live = 86400` (24 jam). Jika operator ingin menonaktifkan retensi di tingkat tabel, nilainya diset ke `0`. Pada Cassandra 4.x, TTL melebihi tahun 2038 ditolak/bermasalah, sedangkan format `oa` di Cassandra 5.0 mendukung hingga tahun 2106+. Uji pemahaman: Jika suatu sel ditulis dengan TTL 3600 detik dan `gc_grace_seconds` = 864000 (10 hari), kapan data tersebut benar-benar bisa dihapus oleh compaction? -> Minimal 3600 + 864000 detik setelah waktu tulis).</p>
<h4>Batas Cakupan</h4><p>Cakupan: mekanisme TTL CQL; sinerginya dengan TWCS dibahas di Bab 11 dan tombstone di Bab 12.</p>
<h4>Keterkaitan</h4><p>Kunci utama untuk manajemen retensi data IoT dan kepatuhan hapus otomatis (Bab 18).</p>
<h4>Kesalahan umum</h4><p>Mengira data bertanda TTL langsung terhapus dan mengosongkan disk detik itu juga saat TTL habis.</p>
  <p><strong>Sumber:</strong> Apache Cassandra Docs (2024): Expiring Data with Time-To-Live (TTL) and Format oa.</p>
</details>
<details>
<summary><h3>D. LOGGED vs UNLOGGED BATCH dan Jebakan Kinerja Lintas Partisi</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu membedakan tujuan asli `BATCH` di Cassandra (atomisitas per partisi/denormalisasi) dari konsep batching performa ala RDBMS.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Perbedaan `LOGGED BATCH` (memakai batchlog di 2 node lain) dan `UNLOGGED BATCH`</li>
<li>Mengapa `BATCH` satu partisi tidak perlu overhead batchlog</li>
<li>Mengapa memasukkan 500 partisi berbeda ke satu `BATCH` melumpuhkan koordinator</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>LOGGED BATCH = batch yang menulis log mutasi ke 2 node koordinator cadangan terlebih dahulu untuk menjamin seluruh mutasi akhirnya diterapkan (atomicity, bukan isolation); UNLOGGED BATCH = tanpa batchlog.</p>
<h4>Rumus &amp; prosedur</h4><p>Aturan pakai batch: (1) Untuk banyak baris dalam SATU partition key -&gt; gunakan `UNLOGGED BATCH`; (2) Untuk menyinkronkan 2-5 tabel denormalisasi bagi entitas sama -&gt; gunakan `LOGGED BATCH` kecil; (3) Untuk bulk load ribuan partisi -&gt; kirim INSERT asinkron paralel tanpa `BATCH`.</p>
<h4>Contoh &amp; latihan</h4><p>Kasus: Memasukkan 50.000 baris sensor dengan 50.000 partition key berbeda melalui satu `UNLOGGED BATCH` membuat satu koordinator menjadi bottleneck tunggal dan memicu `BatchStatement` warning. Mengirimnya sebagai eksekusi asinkron terpisah menaikkan throughput 8x. Uji pemahaman: Apakah `LOGGED BATCH` menjamin isolasi transaksi (pembaca tidak melihat separuh batch)? -> Tidak; klien lain bisa melihat sebagian mutasi sebelum seluruh replika selesai menerapkan batch).</p>
<h4>Batas Cakupan</h4><p>Cakupan: `BATCH` standar; Conditional Batch dalam satu partisi dibahas di Bab 15.</p>
<h4>Keterkaitan</h4><p>Menghubungkan pola denormalisasi Bab 6C dengan performa koordinator Bab 3.</p>
<h4>Kesalahan umum</h4><p>Mengelompokkan ribuan baris dari banyak partisi ke `BATCH` besar dengan anggapan mengurangi round-trip jaringan seperti di SQL.</p>
  <p><strong>Sumber:</strong> Apache Cassandra Docs (2024): Using and Misusing Batches.</p>
</details>
<details>
<summary><h3>E. Prepared Statements dan Token-Aware Routing pada Driver Klien</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu mengoptimasi latensi aplikasi klien melalui pooling `CqlSession`, prepared statements, dan kebijakan perutean token-aware.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Mengapa `CqlSession` harus dibuat satu kali (singleton) per aplikasi, bukan per kueri</li>
<li>Penghematan CPU parsing CQL pada server melalui Prepared Statements</li>
<li>Cara `TokenAwarePolicy` dikombinasikan dengan `DCAwareRoundRobinPolicy`</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Prepared Statement = templat kueri yang dikompilasi sekali oleh klaster dan dirujuk lewat ID biner; Token-Aware Routing = pengiriman kueri langsung ke replika pemilik partition key.</p>
<h4>Rumus &amp; prosedur</h4><p>Penghematan jaringan &amp; CPU: kueri unprepared mengirim string SQL penuh + melewati parser/validator setiap eksekusi; prepared statement hanya mengirim 16-byte Query ID + nilai parameter terikat langsung ke node replika (0 hop koordinator ekstra).</p>
<h4>Contoh &amp; latihan</h4><p>Kasus: Aplikasi Python/Java mem-prepare `INSERT INTO telemetry (id, ts, val) VALUES (?, ?, ?)` saat startup. Driver membaca metadata ring dari klaster hingga setiap pemanggilan langsung mendarat di salah satu replika di DC lokal dengan p99 latensi 1,8 ms. Uji pemahaman: Apa bahaya jika aplikasi membangun string CQL secara dinamis dalam loop lalu memanggil `session.prepare()` berulang kali? -> Memenuhi cache prepared statement di memori server dan memicu peringatan memory pressure).</p>
<h4>Batas Cakupan</h4><p>Fokus: interaksi driver resmi Cassandra (Java/Python/Go); bukan API REST/GraphQL pihak ketiga (Stargate).</p>
<h4>Keterkaitan</h4><p>Menjadi praktik wajib untuk seluruh skenario performa Bab 16 dan Bab 19.</p>
<h4>Kesalahan umum</h4><p>Membuat objek `CqlSession` baru dalam setiap HTTP request handler hingga memicu badai koneksi TCP dan handshake autentikasi.</p>
  <p><strong>Sumber:</strong> Carpenter, J., &amp; Hewitt, E. (2022). Cassandra: The Definitive Guide (3rd ed., Bab 8).</p>
</details>
</details>

<details>
<summary><h2>Bab 9: Jalur Tulis (Write Path) dan Anatomi Storage Engine LSM-Tree</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedah secara mendalam bagaimana Cassandra mencapai throughput tulis sangat tinggi melalui arsitektur Log-Structured Merge-Tree (LSM-Tree), mencakup CommitLog, Memtable, SSTable immutable, serta format Trie-indexed BTI di Cassandra 5.0.</p>
<details>
<summary><h3>A. Alur Tulis Koordinator ke Replika dan Paralelisme Mutasi</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu melacak perjalanan satu mutasi `INSERT` mulai dari koordinator hingga pengakuan kembali ke klien.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Koordinator menghitung token dan mengirim mutasi paralel ke seluruh RF replika hidup</li>
<li>Perbedaan jumlah replika yang dikirimi mutasi vs jumlah yang ditunggu sesuai CL</li>
<li>Apa yang terjadi jika 1 replika lambat sementara CL=QUORUM sudah terpenuhi</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Mutation = paket biner berisi perubahan sel; Write timeout = kegagalan mencapai jumlah ACK sesuai CL dalam batas `write_request_timeout` (default 2.000 ms).</p>
<h4>Rumus &amp; prosedur</h4><p>Jika RF=3 dan CL=QUORUM: koordinator mengirim mutasi ke seluruh 3 replika sekaligus, menunggu 2 ACK tercepat untuk membalas klien, sementara replika ke-3 tetap menerapkan tulis secara asinkron (atau disimpan sebagai hint jika mati).</p>
<h4>Contoh &amp; latihan</h4><p>Kasus: Pada klaster RF=3 dengan CL=ONE, koordinator mengirim mutasi ke node A, B, dan C. Node A merespons dalam 0,7 ms hingga klien langsung mendapat sukses, meski node C merespons pada 4 ms. Uji pemahaman: Jika node C mati saat mutasi dikirim dengan CL=QUORUM dan node A+B merespons, apakah data di node C langsung hilang? -> Tidak, koordinator menyimpan hint untuk node C atau disinkronkan via repair).</p>
<h4>Batas Cakupan</h4><p>Cakupan: alur jaringan tulis reguler; alur LWT Paxos dibahas di Bab 15.</p>
<h4>Keterkaitan</h4><p>Menghubungkan peran koordinator (Bab 3) dan kuorum (Bab 2) ke penyimpanan lokal di Subbab B-D.</p>
<h4>Kesalahan umum</h4><p>Mengira dengan CL=ONE, koordinator hanya mengirim data ke 1 node saja dan membiarkan 2 replika lain kosong.</p>
  <p><strong>Sumber:</strong> Apache Cassandra Docs (2024): Write Path and Storage Engine Architecture.</p>
</details>
<details>
<summary><h3>B. CommitLog: Append-Only Durability dan Mode fsync (Periodic vs Batch)</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu mengatur CommitLog untuk menyeimbangkan antara jaminan durabilitas penuh (`batch`) dan latensi tulis terendah (`periodic`).</p>
<h4>Poin bahasan</h4>
<ul>
<li>Penulisan sekuensial append-only pada segmen CommitLog (tanpa disk seek acak)</li>
<li>Mode `periodic` (default, `commitlog_sync_period`: 10.000 ms) vs mode `batch` (`commitlog_sync_batch_window`: 2 ms)</li>
<li>Mengapa CommitLog sebaiknya berada di perangkat penyimpanan terpisah dari direktori data pada HDD</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>CommitLog = Write-Ahead Log (WAL) lokal per node yang dipakai bersama oleh seluruh tabel untuk pemulihan pasca-crash; Segment = berkas CommitLog berbatas ukuran (default 32 MB).</p>
<h4>Rumus &amp; prosedur</h4><p>Trade-off durabilitas: pada mode `periodic`, tulis langsung diakui ke koordinator dan OS me-flush ke disk tiap 10 detik (risiko hilang &lt;= 10 detik data jika listrik node padam, tetapi terkompensasi oleh RF=3 di node lain); pada mode `batch`, setiap grup mutasi menunggu `fsync` sebelum ACK.</p>
<h4>Contoh &amp; latihan</h4><p>Kasus: Aplikasi perbankan yang hanya memakai RF=3 di satu rak memilih `commitlog_sync: periodic` pada NVMe lokal karena replika lintas node sudah menjamin durabilitas, menjaga latensi tulis &lt; 1 ms. Uji pemahaman: Kapan segmen CommitLog aman dihapus oleh Cassandra? -> Segera setelah seluruh data dirty dalam Memtable yang terkait dengan segmen tersebut berhasil di-flush menjadi SSTable).</p>
<h4>Batas Cakupan</h4><p>Cakupan: CommitLog lokal node; bukan log replikasi antar-node.</p>
<h4>Keterkaitan</h4><p>Langkah pertama jalur tulis lokal sebelum penulisan ke Memtable (Subbab C).</p>
<h4>Kesalahan umum</h4><p>Mengaktifkan mode `batch` tanpa memisahkan disk atau tanpa NVMe berkecepatan fsync tinggi hingga throughput tulis anjlok drastis.</p>
  <p><strong>Sumber:</strong> Apache Cassandra Docs (2024): CommitLog Configuration and Durability.</p>
</details>
<details>
<summary><h3>C. Memtable: Struktur Terurut di Memori dan Pemicu Flush ke Disk</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu mengurai bagaimana Memtable mengurutkan mutasi di memori serta faktor pemicu terjadinya flush ke SSTable.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Struktur data Memtable per tabel yang terurut berdasar Token lalu Clustering Key</li>
<li>Alokasi memori `memtable_heap_space` dan `memtable_offheap_space`</li>
<li>Empat pemicu flush: batas memori memtable, batas `commitlog_total_space`, perintah `nodetool flush`, dan shutdown bersih</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Memtable = struktur memori tulis-balik (write-back buffer) yang menyimpan mutasi terbaru dalam keadaan terurut sebelum ditulis ke disk; Off-heap memtable = penyimpanan memtable di luar heap JVM untuk mengurangi beban GC.</p>
<h4>Rumus &amp; prosedur</h4><p>Ambang flush otomatis: ketika total pemakaian memori seluruh memtable melampaui `memtable_cleanup_threshold` (default `1 / (memtable_flush_writers + 1)`), memtable terbesar di-flush secara asinkron ke disk.</p>
<h4>Contoh &amp; latihan</h4><p>Kasus: Jika server memiliki 16 GB heap dan `memtable_offheap_space` diset 4 GB, ribuan tulis acak yang masuk ke satu partisi terakumulasi di Memtable dan langsung digabung berurutan saat flush menjadi satu berkas SSTable sekuensial. Uji pemahaman: Apa yang terjadi pada kueri baca ketika data baru saja ditulis ke Memtable dan belum di-flush ke SSTable? -> Jalur baca memeriksa Memtable bersamaan dengan SSTable hingga data langsung terbaca).</p>
<h4>Batas Cakupan</h4><p>Cakupan: manajemen Memtable bawaan (SkipList/Trie memtables di 5.0); detail GC JVM dibahas di Bab 16.</p>
<h4>Keterkaitan</h4><p>Menghubungkan CommitLog (Subbab B) dengan pembentukan SSTable (Subbab D).</p>
<h4>Kesalahan umum</h4><p>Memiliki ratusan tabel aktif dalam satu node dengan `commitlog_total_space` kecil hingga Cassandra terus-menerus me-flush SSTable berukuran sangat kecil (mikro-SSTable).</p>
  <p><strong>Sumber:</strong> Carpenter, J., &amp; Hewitt, E. (2022). Cassandra: The Definitive Guide (3rd ed., Bab 6).</p>
</details>
<details>
<summary><h3>D. SSTable (Sorted String Table) Imutabel dan Anatomi Berkas Komponennya</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu mengenali fungsi tiap berkas komponen pembentuk satu SSTable di direktori data Cassandra.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Sifat imutabel (write-once, never-modified) SSTable dan keuntungannya bagi OS Page Cache</li>
<li>Fungsi komponen utama: `Data.db`, `Index.db`, `Summary.db`, `Filter.db`, `Statistics.db`, dan `CompressionInfo.db`</li>
<li>Siklus hidup SSTable dari flush hingga digantikan oleh hasil compaction</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>SSTable = berkas data disk terurut yang tidak pernah dimodifikasi setelah selesai ditulis; Imutabilitas = jaminan isi berkas statis hingga tidak perlu lock tulis saat dibaca.</p>
<h4>Rumus &amp; prosedur</h4><p>Daftar komponen per SSTable generasi N: `Data.db` (baris &amp; partisi terurut), `Filter.db` (Bloom Filter), `Index.db` (pemetaan kunci partisi ke offset Data.db), `Summary.db` (sampel Index.db di memori), `Statistics.db` (min/max timestamp, rasio tombstone).</p>
<h4>Contoh &amp; latihan</h4><p>Kasus: Inspeksi direktori tabel memperlihatkan berkas `nb-42-big-Data.db` dan `nb-42-big-Filter.db`. Jika `Statistics.db` mencatat bahwa estimasi drop-tombstone melebihi ambang, compaction memprioritaskan berkas tersebut. Uji pemahaman: Mengapa Cassandra tidak pernah menjalankan `UPDATE` langsung dalam berkas `Data.db` yang sudah ada? -> Karena memodifikasi berkas di tengah butuh disk seek acak yang lambat dan mengacaukan struktur terurut &amp; kompresi blok).</p>
<h4>Batas Cakupan</h4><p>Cakupan: struktur SSTable standar (`BigFormat`); varian Trie-indexed BTI dibahas di Subbab E.</p>
<h4>Keterkaitan</h4><p>Prasyarat langsung untuk menguasai Read Path (Bab 10) dan Compaction (Bab 11).</p>
<h4>Kesalahan umum</h4><p>Menghapus berkas `*-Data.db` secara manual dari sistem berkas OS saat klaster berjalan, yang memicu korup dan error pembacaan.</p>
  <p><strong>Sumber:</strong> Apache Cassandra Docs (2024): SSTable Components and File Structure.</p>
</details>
<details>
<summary><h3>E. Format SSTable oa dan BTI (Big Trie-Indexed) di Cassandra 5.0</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu menimbang format SSTable klasik (`BigFormat` `nb`/`oa`) dengan format `BTI` (Trie-indexed) yang diperkenalkan di Cassandra 5.0.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Perubahan format `oa` di Cassandra 5.0: dukungan TTL pasca-2038 dan metadata token range</li>
<li>Arsitektur BTI (`CEP-25`): menggantikan `Index.db` + `Summary.db` datar dengan struktur Byte-Ordered Trie pada disk</li>
<li>Keuntungan BTI: pencarian kunci O(panjang_kunci) dengan jejak memori off-heap sangat kecil</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>BTI (Big Trie-Indexed) = format SSTable baru di Cassandra 5.0 yang mengindeks partisi dan baris memakai struktur Trie berlapis halaman disk (page-aligned tries).</p>
<h4>Rumus &amp; prosedur</h4><p>Aktivasi BTI di `cassandra.yaml`: ubah `sstable: selected_format: bti` (default masih `big` demi kompatibilitas upgrade bergulir, dapat diaktifkan setelah seluruh klaster di 5.0).</p>
<h4>Contoh &amp; latihan</h4><p>Kasus: Pada klaster ber-triliunan partisi kecil, format `big` lama butuh gigabita RAM untuk menyimpan `Summary.db` dan `Index.db` di heap/off-heap, sedangkan `BTI` memangkas penggunaan memori indeks secara signifikan sambil menjaga latensi p99 stabil. Uji pemahaman: Mengapa klaster yang sedang menjalankan rolling upgrade dari 4.1 ke 5.0 belum boleh langsung mengaktifkan format `bti`? -> Karena node 4.1 belum dapat membaca berkas berformat `bti` saat streaming/repair).</p>
<h4>Batas Cakupan</h4><p>Cakupan: format SSTable 4.x/5.0; prosedur upgrade bergulir dibahas di Bab 17.</p>
<h4>Keterkaitan</h4><p>Menghubungkan evolusi Cassandra 5.0 (Bab 1D) dengan efisiensi memori baca (Bab 10).</p>
<h4>Kesalahan umum</h4><p>Mengaktifkan `selected_format: bti` sebelum seluruh node di seluruh datacenter selesai di-upgrade ke Cassandra 5.0.</p>
  <p><strong>Sumber:</strong> Apache Cassandra Docs (2024): Trie-Indexed SSTables (BTI) and Storage Engine 5.0.</p>
</details>
<details>
<summary><h3>F. Perbandingan LSM-Tree vs B-Tree pada Beban Kerja Tulis Intensif</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu menganalisis kompromi mendasar antara struktur B-Tree (RDBMS tradisional) dan LSM-Tree (Cassandra) dalam hal Write, Read, dan Space Amplification.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Mengapa B-Tree mengalami write amplification dan page fragmentation pada tulis acak</li>
<li>Bagaimana LSM-Tree mengubah tulis acak menjadi append sekuensial berkecepatan penuh NVMe</li>
<li>Kompensasi LSM-Tree: read amplification (banyak SSTable) dan kebutuhan compaction</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Write Amplification = rasio bait ditulis ke disk dibanding bait logis dari aplikasi; Read Amplification = jumlah pembacaan disk untuk satu kueri; Space Amplification = rasio ruang disk dipakai dibanding ukuran data bersih.</p>
<h4>Rumus &amp; prosedur</h4><p>Perbandingan karakteristik: LSM-Tree memiliki Write Amplification rendah saat ingest awal (O(1) append ke CommitLog + Memtable) namun butuh CPU/I/O latar belakang untuk compaction; B-Tree memiliki Read Amplification stabil (kedalaman pohon log_B(N)) namun mahal pada modifikasi halaman acak.</p>
<h4>Contoh &amp; latihan</h4><p>Kasus: Beban ingest 100.000 sensor/detik dengan kunci acak pada B-Tree memaksa ratusan ribu I/O acak halaman 8 KB/detik (terjebak IOPS), sedangkan LSM-Tree Cassandra menyerapnya ke Memtable dan menulis blok sekuensial besar. Uji pemahaman: Bagaimana cara Cassandra menekan Read Amplification milik LSM-Tree? -> Dengan Bloom Filter untuk melewatkan SSTable yang tidak relevan dan Compaction untuk menggabungkan SSTable).</p>
<h4>Batas Cakupan</h4><p>Fokus: perbandingan struktur penyimpanan; bukan mesin RocksDB atau WiredTiger (Buku 07).</p>
<h4>Keterkaitan</h4><p>Menjadi jembatan langsung ke Bab 10 (Read Path) dan Bab 11 (Compaction).</p>
<h4>Kesalahan umum</h4><p>Menganggap LSM-Tree selalu lebih cepat untuk segala pola baca tanpa memperhitungkan biaya compaction latar belakang.</p>
  <p><strong>Sumber:</strong> O'Neil, P., Cheng, E., Gawlick, D., &amp; O'Neil, E. (1996). The Log-Structured Merge-Tree (LSM-Tree). Acta Informatica, 33(4), 351-385; Kleppmann, M. (2017). DDIA (Bab 3).</p>
</details>
</details>

<details>
<summary><h2>Bab 10: Jalur Baca (Read Path), Caching, dan Optimasi Latensi</h2></summary>
<p><strong>Catatan:</strong> Bab ini menelusuri proses koordinasi pembacaan terdistribusi dan pencarian data lokal dalam node, termasuk peran Bloom Filter, lapisan cache memori, serta rekonsiliasi data antar-replika.</p>
<details>
<summary><h3>A. Koordinasi Baca: Direct Data Request, Digest Request, dan Speculative Retry</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu melacak bagaimana koordinator menggabungkan data penuh dari satu replika dengan hash digest dari replika kuorum lainnya.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Pengiriman 1 permintaan data penuh ke replika tercepat (via Dynamic Snitch) dan R-1 digest request</li>
<li>Apa yang terjadi saat hash digest tidak cocok (background/blocking read repair)</li>
<li>Mekanisme `speculative_retry` (misal `99p`) untuk memangkas tail latency</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Digest Request = permintaan ringkas berisi checksum kriptografis isi partisi untuk menghemat bandwidth jaringan; Speculative Retry = pengiriman ulang permintaan ke replika cadangan jika replika utama melampaui ambang latensi (misal p99).</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk RF=3, CL=QUORUM (R=2): koordinator mengirim 1 Data Request + 1 Digest Request. Jika digest cocok, data langsung dikembalikan (menghemat 50% payload jaringan); jika tidak cocok, koordinator mengambil data penuh dari keduanya dan merekonsiliasi via timestamp terbaru.</p>
<h4>Contoh &amp; latihan</h4><p>Kasus: Sebuah kueri membaca baris berukuran 50 KB dengan CL=QUORUM. Hanya satu replika mengirim 50 KB penuh; replika kedua hanya mengirim digest 32-byte. Uji pemahaman: Bagaimana `speculative_retry = '99p'` membantu saat satu replika tiba-tiba mengalami jeda GC 150 ms? -> Koordinator langsung menembak replika cadangan setelah melewati ambang p99 historis tanpa menunggu timeout penuh 5 detik).</p>
<h4>Batas Cakupan</h4><p>Cakupan: alur baca di tingkat koordinator; detail Read Repair dibahas di Bab 13.</p>
<h4>Keterkaitan</h4><p>Melengkapi jalur tulis (Bab 9) dan kuorum (Bab 2).</p>
<h4>Kesalahan umum</h4><p>Mematikan `speculative_retry` pada aplikasi ber-SLA ketat atau mengaturnya ke `ALWAYS` hingga menggandakan beban baca klaster.</p>
  <p><strong>Sumber:</strong> Apache Cassandra Docs (2024): Read Path and Speculative Retry.</p>
</details>
<details>
<summary><h3>B. Peran Bloom Filter dan Penyetelan bloom_filter_fp_chance</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu menghitung kebutuhan memori Bloom Filter dan mengatur rasio false positive agar SSTable yang tidak relevan langsung dilewati.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Cara kerja Bloom Filter sebagai struktur probabilistik (pasti tidak ada vs mungkin ada)</li>
<li>Trade-off ukuran memori off-heap vs `bloom_filter_fp_chance`</li>
<li>Perbedaan nilai optimal untuk STCS (0,01) vs LCS (0,1)</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Bloom Filter = array bit dengan k fungsi hash untuk menguji keanggotaan partition key dalam suatu SSTable; False Positive = Bloom Filter menyatakan kunci mungkin ada padahal tidak ada di SSTable tersebut.</p>
<h4>Rumus &amp; prosedur</h4><p>Kebutuhan memori Bloom Filter per kunci: m/n ≈ -1,44 * log2(p), dengan p = `bloom_filter_fp_chance`. Untuk p = 0,01 dibutuhkan ~9,6 bit/kunci (~1,2 byte/kunci); untuk p = 0,1 hanya ~4,8 bit/kunci (hemat 50% RAM).</p>
<h4>Contoh &amp; latihan</h4><p>Kasus: Tabel dengan 1 miliar partisi unik memakai `bloom_filter_fp_chance = 0.01` butuh ~1,2 GB memori off-heap untuk Bloom Filter. Pada LCS (di mana sebagian besar SSTable di level tinggi tidak tumpang tindih), menaikkan ke `0.1` memangkas RAM menjadi ~600 MB dengan dampak baca minimal. Uji pemahaman: Apakah Bloom Filter pernah memberi False Negative (menyatakan data tidak ada padahal ada)? -> Tidak pernah).</p>
<h4>Batas Cakupan</h4><p>Cakupan: Bloom Filter pada jalur baca SSTable; dampak ruang memori atas ukuran klaster dibahas di Bab 16.</p>
<h4>Keterkaitan</h4><p>Menghindari disk I/O yang tidak perlu sebelum menyentuh `Summary.db` dan `Index.db` (Subbab C-D).</p>
<h4>Kesalahan umum</h4><p>Mengatur `bloom_filter_fp_chance` ke `0.0001` pada tabel bermiliar-miliar kunci hingga memicu kehabisan memori off-heap node.</p>
  <p><strong>Sumber:</strong> Bloom, B. H. (1970). Space/Time Trade-offs in Hash Coding with Allowable Errors. Communications of the ACM, 13(7), 422-426; Apache Cassandra Docs.</p>
</details>
<details>
<summary><h3>C. Lapisan Cache Memori: Key Cache, Row Cache, Chunk Cache, dan OS Page Cache</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu merancang strategi caching lokal Cassandra dan menguasai mengapa Row Cache sering dimatikan demi OS Page Cache.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Key Cache: menyimpan lokasi offset partisi dalam `Index.db` (sangat hemat &amp; efektif)</li>
<li>Chunk Cache (`file_cache_size_in_mb`): caching blok terkompresi SSTable di off-heap</li>
<li>Mengapa Row Cache hampir selalu dinonaktifkan kecuali untuk tabel kecil read-mostly</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Key Cache = cache pasangan (SSTable, Partition Key) -&gt; offset `Data.db`; Row Cache = cache seluruh isi partisi di memori; OS Page Cache = cache halaman sistem berkas oleh kernel Linux.</p>
<h4>Rumus &amp; prosedur</h4><p>Hierarki lookup baca lokal: Memtable -&gt; (opsional Row Cache) -&gt; Bloom Filter -&gt; Key Cache (atau Partition Summary + Index) -&gt; Chunk Cache / OS Page Cache -&gt; `Data.db`.</p>
<h4>Contoh &amp; latihan</h4><p>Kasus: Tabel profil pengguna ber-ukuran total 200 GB memiliki pola baca zipfian (20% akun panas). Mengaktifkan Key Cache sebesar 100 MB memberi hit rate &gt; 90%, menghemat satu disk seek pada `Index.db` untuk setiap pembacaan. Uji pemahaman: Mengapa mengaktifkan Row Cache pada tabel yang barisnya sering di-update justru memangkas kinerja? -> Karena setiap update membatalkan seluruh entri partisi di Row Cache dan memicu invalidasi berulang).</p>
<h4>Batas Cakupan</h4><p>Cakupan: cache internal node Cassandra; caching aplikasi eksternal dibahas di Buku 08 (Redis).</p>
<h4>Keterkaitan</h4><p>Berhubungan erat dengan alokasi RAM server antara JVM Heap dan OS Page Cache di Bab 16.</p>
<h4>Kesalahan umum</h4><p>Mengalokasikan 70% RAM ke JVM Heap untuk Row Cache besar hingga OS Page Cache kekurangan memori untuk SSTable.</p>
  <p><strong>Sumber:</strong> Carpenter, J., &amp; Hewitt, E. (2022). Cassandra: The Definitive Guide (3rd ed., Bab 6).</p>
</details>
<details>
<summary><h3>D. Partition Summary, Partition Index, dan Pencarian Biner pada SSTable</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu menelusuri jalur pencarian offset baris dari `Summary.db` ke `Index.db` hingga pembacaan terarah di `Data.db`.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Sampling kunci pada `Summary.db` berdasar `min_index_interval` dan `max_index_interval`</li>
<li>Pencarian biner di `Index.db` dan penggunaan Promotion/Clustering Index dalam partisi lebar</li>
<li>Bagaimana format BTI (Cassandra 5.0) menyederhanakan jalur ini tanpa `Summary.db`</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Partition Summary = sampel terurut dari `Index.db` di memori (misal tiap 128 kunci); Compression Offset Map = pemetaan posisi logis tidak terkompresi ke offset fisik blok terkompresi di `Data.db`.</p>
<h4>Rumus &amp; prosedur</h4><p>Langkah saat Key Cache miss: (1) Cari rentang terdekat di `Summary.db` (O(log S)), (2) Baca segmen kecil `Index.db` di disk, (3) Dapatkan offset partisi (+ clustering offset bila ada), (4) Baca blok relevan dari `Data.db`.</p>
<h4>Contoh &amp; latihan</h4><p>Kasus: Untuk partisi lebar 50 MB yang berisi 200.000 baris berurutan waktu, pencarian `WHERE ts &gt;= T` memakai indeks klaster internal di `Index.db` untuk melompat langsung ke blok 16 KB tempat `T` berada tanpa membaca 49,9 MB sisanya. Uji pemahaman: Apa dampak memperkecil `min_index_interval` dari 128 menjadi 32? -> Pencarian di `Index.db` sedikit lebih sempit tetapi pemakaian memori `Summary.db` naik 4x lipat).</p>
<h4>Batas Cakupan</h4><p>Cakupan: pencarian pada format `BigFormat` dan perbandingannya dengan `BTI` (Bab 9E).</p>
<h4>Keterkaitan</h4><p>Menjelaskan mengapa `chunk_length_in_kb` (Bab 8A) memengaruhi latensi baca titik.</p>
<h4>Kesalahan umum</h4><p>Memakai `chunk_length_in_kb = 256` pada tabel baca acak baris kecil hingga setiap baca 200 byte memaksa dekompresi 256 KB.</p>
  <p><strong>Sumber:</strong> Apache Cassandra Docs (2024): Read Path Internals: Partition Index and Summary.</p>
</details>
<details>
<summary><h3>E. Penggabungan Multi-SSTable dan Rekonsiliasi Sel Berbasis Timestamp</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu mengurai mengapa pembacaan satu baris harus menggabungkan fragmen dari Memtable dan beberapa SSTable sekaligus serta cara optimasinya.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Mengapa satu baris bisa tersebar di banyak SSTable pada workload update-heavy</li>
<li>Algoritma merge-by-timestamp saat membaca sel-sel dari banyak sumber</li>
<li>Metrik `SSTables per read` di `nodetool tablehistograms` sebagai indikator kesehatan compaction</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>SSTables per read = jumlah berkas SSTable yang harus dibuka untuk merakit satu partisi utuh; Merge-sort iterator = penggabungan terurut fragmen baris berdasar timestamp sel terbaru.</p>
<h4>Rumus &amp; prosedur</h4><p>Target operasional `SSTables per read` pada p99: &lt;= 2-4 SSTables pada LCS/TWCS, dan &lt;= 4-8 SSTables pada STCS. Jika melonjak &gt; 15, latensi baca akan memburuk tajam.</p>
<h4>Contoh &amp; latihan</h4><p>Kasus: Kolom `email` di-update 4 kali pada waktu berbeda sebelum compaction berjalan; ke-4 nilai tersebut berada di 1 Memtable dan 3 SSTable berbeda. Saat dibaca, Cassandra menggabungkan ke-4 kandidat, memilih sel ber-timestamp tertinggi, dan mengabaikan 3 versi lama. Uji pemahaman: Mengapa workload yang sering meng-update baris sama lebih cocok memakai LCS daripada STCS? -> Karena LCS menjaga jumlah SSTable yang harus diperiksa per partisi tetap minimal).</p>
<h4>Batas Cakupan</h4><p>Cakupan: penggabungan data dalam satu node; rekonsiliasi antar-replika dibahas di Bab 13.</p>
<h4>Keterkaitan</h4><p>Menjadi motivasi utama strategi Compaction di Bab 11.</p>
<h4>Kesalahan umum</h4><p>Mengabaikan metrik `SSTables per read` yang terus naik hingga 30+ akibat compaction tertinggal (compaction pending).</p>
  <p><strong>Sumber:</strong> AxonOps (2024): Monitoring Apache Cassandra Read Latency and SSTables per Read.</p>
</details>
</details>

<details>
<summary><h2>Bab 11: Strategi Compaction: STCS, LCS, TWCS, dan UCS</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedah strategi penggabungan SSTable di Cassandra untuk mengendalikan read amplification, pembersihan data usang, serta penggunaan ruang disk, termasuk Unified Compaction Strategy (UCS) di Cassandra 5.0.</p>
<details>
<summary><h3>A. Fungsi Compaction: Mengatasi Read dan Space Amplification</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu mengurai mengapa SSTable hasil flush harus digabung berkala serta menyeimbangkan biaya I/O latar belakang dengan performa baca.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Penggabungan terurut multi-SSTable dan pembuangan sel tertimpa serta tombstone kedaluwarsa</li>
<li>Trade-off I/O compaction vs latensi baca kueri produksi</li>
<li>Dampak kehabisan ruang kosong sementara saat SSTable besar sedang dikompaksi</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Compaction = proses latar belakang menggabungkan beberapa SSTable menjadi satu atau lebih SSTable baru yang bersih; Space Amplification = rasio ruang disk terpakai atas data logis.</p>
<h4>Rumus &amp; prosedur</h4><p>Kebutuhan ruang kosong minimum: sisakan minimal 50% kapasitas disk bebas pada STCS (untuk compaction SSTable terbesar) dan 20-30% pada LCS/TWCS.</p>
<h4>Contoh &amp; latihan</h4><p>Kasus: Empat SSTable masing-masing 10 GB yang menyimpan pembaruan kunci identik digabung menjadi satu SSTable 18 GB, menghemat 22 GB ruang dan memangkas `SSTables per read` dari 4 menjadi 1. Uji pemahaman: Mengapa compaction tidak langsung menghapus data yang baru di-DELETE 5 menit lalu? -> Karena tombstone wajib bertahan minimal selama `gc_grace_seconds` agar replika lain tidak membangkitkan data lama).</p>
<h4>Batas Cakupan</h4><p>Cakupan: prinsip umum compaction; perilaku spesifik tiap strategi dibahas pada Subbab B-E.</p>
<h4>Keterkaitan</h4><p>Menjadi kelanjutan langsung dari Read Path (Bab 10) dan prasyarat pembersihan tombstone (Bab 12).</p>
<h4>Kesalahan umum</h4><p>Mematikan compaction atau mengisi disk hingga 90% penuh hingga compaction terhenti dan latensi baca meroket.</p>
  <p><strong>Sumber:</strong> Apache Cassandra Docs (2024): Compaction Architecture and Strategies.</p>
</details>
<details>
<summary><h3>B. Size-Tiered Compaction Strategy (STCS) untuk Beban Tulis Tinggi</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu mengatur STCS untuk beban kerja write-heavy serta mengantisipasi lonjakan sementara kebutuhan ruang disk.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Pengelompokan SSTable berukuran mirip (`min_threshold=4`, `max_threshold=32`)</li>
<li>Keunggulan I/O tulis rendah dan efisiensi ingest tinggi</li>
<li>Kelemahan STCS: ukuran SSTable raksasa yang sulit dibersihkan dan ruang disk 50% kosong wajib</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>STCS = strategi default yang memicu compaction ketika terkumpul `min_threshold` (default 4) SSTable dalam rentang ukuran sebanding; Bucket = kelompok SSTable berukuran mirip.</p>
<h4>Rumus &amp; prosedur</h4><p>Pertumbuhan ukuran tingkat SSTable pada STCS: tiap tingkat membesar sekitar faktor 4x (`S, 4S, 16S, 64S`), dan selama compaction puncak, salinan lama + baru berdampingan di disk.</p>
<h4>Contoh &amp; latihan</h4><p>Kasus: Node berkapasitas 3 TB sudah terisi 2,1 TB oleh satu SSTable STCS 600 GB dan tiga SSTable lain masing-masing 500 GB. Ketika compaction tier besar terpicu, dibutuhkan ~2,1 TB ruang tambahan sementara (total ~4,2 TB)—node berkapasitas 3 TB langsung kehabisan disk. Uji pemahaman: Untuk workload apa STCS paling cocok? -> Beban tulis sangat tinggi dengan sedikit update/delete dan pembacaan yang jarang memindai banyak versi).</p>
<h4>Batas Cakupan</h4><p>Cakupan: STCS; tidak direkomendasikan untuk data time-series ber-TTL (gunakan TWCS di Subbab D).</p>
<h4>Keterkaitan</h4><p>Dibandingkan langsung dengan LCS (Subbab C) dan UCS (Subbab E).</p>
<h4>Kesalahan umum</h4><p>Memakai STCS pada tabel yang sering meng-update atau menghapus baris lama, memicu data lama terjebak di SSTable raksasa bertahun-tahun.</p>
  <p><strong>Sumber:</strong> Carpenter, J., &amp; Hewitt, E. (2022). Cassandra: The Definitive Guide (3rd ed., Bab 6).</p>
</details>
<details>
<summary><h3>C. Leveled Compaction Strategy (LCS) untuk Beban Baca Dominan</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu menerapkan LCS guna membatasi tumpang tindih kunci antar-SSTable dan menjamin latensi baca rendah yang konsisten.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Susunan level L0, L1, L2, ... dengan rasio ukuran 10x antar-level (`sstable_size_in_mb` default 160 MB)</li>
<li>Jaminan partisi unik di setiap level L1 ke atas hingga tidak ada kunci ganda dalam satu level</li>
<li>Overhead I/O compaction LCS (write amplification lebih tinggi) dan kapan tidak memakainya</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>LCS = strategi berbasis level berukuran tetap (default 160 MB) yang terinspirasi oleh LevelDB; Fanout = faktor pengali kapasitas antar-level (default 10).</p>
<h4>Rumus &amp; prosedur</h4><p>Kapasitas tiap level pada LCS: L1 = 10 * 160 MB (1,6 GB); L2 = 16 GB; L3 = 160 GB; L4 = 1,6 TB. Hampir 90% pembacaan titik cukup menyentuh 1 SSTable di level tertinggi.</p>
<h4>Contoh &amp; latihan</h4><p>Kasus: Tabel profil akun dengan rasio baca 85% dan update 15% bermigrasi dari STCS ke LCS. Hasilnya, p99 latensi baca turun dari 28 ms menjadi 4,5 ms dan ruang disk hemat 35% karena sel lama lebih cepat dibuang. Uji pemahaman: Pada klaster dengan 500 GB data di LCS, berapa maksimum level yang terisi dan berapa % overhead ruang kosong yang dibutuhkan untuk compaction? -> Hingga L4; ruang kosong cukup ~10-20% karena ukuran per SSTable kecil 160 MB).</p>
<h4>Batas Cakupan</h4><p>Cakupan: LCS; tidak cocok untuk beban ingest time-series murni ber-TTL.</p>
<h4>Keterkaitan</h4><p>Menghubungkan tuning `bloom_filter_fp_chance = 0.1` (Bab 10B) dengan karakteristik LCS.</p>
<h4>Kesalahan umum</h4><p>Memakai LCS pada tabel log/IoT tulis-murni bervolume sangat besar hingga compaction terus-menerus memakan 100% IOPS NVMe.</p>
  <p><strong>Sumber:</strong> Apache Cassandra Docs (2024): Leveled Compaction Strategy (LCS).</p>
</details>
<details>
<summary><h3>D. Time-Window Compaction Strategy (TWCS) untuk Data Time-Series</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu menyetel `compaction_window_unit` dan `compaction_window_size` agar SSTable time-series terisolasi per jendela waktu dan dapat dihapus utuh tanpa biaya I/O.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Pengelompokan SSTable berdasar `maxTimestamp` ke jendela waktu tetap</li>
<li>Penggabungan STCS dalam jendela aktif dan penghentian compaction pada jendela lampau</li>
<li>Penghapusan instan seluruh berkas SSTable ketika seluruh sel TTL dalam satu jendela kedaluwarsa</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>TWCS = strategi khusus time-series yang memisahkan data ke ember waktu diskret; Full SSTable Drop = penghapusan langsung berkas SSTable tanpa menulis ulang data.</p>
<h4>Rumus &amp; prosedur</h4><p>Aturan penentuan jendela TWCS: pilih `compaction_window_unit` dan `compaction_window_size` agar membuat total ~30-60 jendela sepanjang masa retensi TTL (misal TTL 30 hari -&gt; jendela 1 hari).</p>
<h4>Contoh &amp; latihan</h4><p>Kasus: Tabel telemetri memiliki TTL 90 hari dan memakai TWCS dengan jendela 1 hari (`HOURS`, 24). Setiap hari ke-91, seluruh SSTable dari hari ke-1 dihapus langsung oleh OS tanpa membaca isi berkas sama sekali. Uji pemahaman: Apa yang merusak jaminan Full SSTable Drop pada TWCS? -> Menulis data dengan timestamp lampau / out-of-order, atau menjalankan `UPDATE`/`DELETE` manual lintas jendela waktu).</p>
<h4>Batas Cakupan</h4><p>Cakupan: TWCS; prasyarat ketat adalah pola insert append-only dengan TTL seragam.</p>
<h4>Keterkaitan</h4><p>Sinergi utama bersama teknik time-bucketing (Bab 7B) dan studi kasus IoT (Bab 19A).</p>
<h4>Kesalahan umum</h4><p>Melakukan `DELETE` eksplisit atau menulis data ber-TTL berbeda-beda pada tabel TWCS hingga SSTable jendela lama tidak pernah bisa dibuang utuh.</p>
  <p><strong>Sumber:</strong> Apache Cassandra Docs (2024): Time Window Compaction Strategy (TWCS).</p>
</details>
<details>
<summary><h3>E. Unified Compaction Strategy (UCS) di Cassandra 5.0</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu memakai Unified Compaction Strategy (`CEP-26`) yang menyatukan fleksibilitas STCS dan LCS melalui parameter `scaling_parameters`.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Keterbatasan STCS/LCS klasik yang kaku saat klaster tumbuh ke skala terabita</li>
<li>Konsep `scaling_parameters` (L untuk leveled, T untuk tiered, N untuk no-compaction) per level</li>
<li>Paralelisme compaction berdasar `target_sstable_size` dan sharding rentang token</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>UCS = strategi compaction baru di Cassandra 5.0 yang menggeneralisasi tiered dan leveled compaction ke kerangka matematis tunggal berbasis kepadatan (density).</p>
<h4>Rumus &amp; prosedur</h4><p>Konfigurasi dasar UCS: `WITH compaction = {'class': 'UnifiedCompactionStrategy', 'scaling_parameters': 'T4, L4'};`—memakai perilaku tiered di level bawah untuk serap tulis dan leveled di atas untuk baca cepat.</p>
<h4>Contoh &amp; latihan</h4><p>Kasus: Pada Cassandra 5.0, tabel beban campuran memakai UCS dengan `scaling_parameters = 'T8, T4, L4'` dan `target_sstable_size = '1GiB'`. Hasilnya, flush awal langsung diserap cepat sementara level atas tetap rapat tanpa lonjakan write amplification LCS murni. Uji pemahaman: Apa keuntungan utama UCS saat memproses compaction di disk NVMe modern dibanding STCS? -> UCS memecah SSTable besar menjadi shard token hingga beberapa thread compactor bekerja paralel).</p>
<h4>Batas Cakupan</h4><p>Cakupan: UCS khusus Cassandra 5.0; belum tersedia di Cassandra 4.x.</p>
<h4>Keterkaitan</h4><p>Melengkapi fitur Cassandra 5.0 bersama BTI SSTables (Bab 9E) dan SAI (Bab 14C).</p>
<h4>Kesalahan umum</h4><p>Menggunakan parameter STCS/LCS seperti `sstable_size_in_mb` dalam blok `UnifiedCompactionStrategy` hingga ditolak CQL.</p>
  <p><strong>Sumber:</strong> Apache Cassandra Docs (2024): Unified Compaction Strategy (UCS) - CEP-26.</p>
</details>
<details>
<summary><h3>F. Penyetelan concurrent_compactors dan compaction_throughput</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu menyetel konkurensi dan batas bandwidth compaction agar pembersihan SSTable mengimbangi laju tulis tanpa mencekik latensi kueri klien.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Penyesuaian `concurrent_compactors` berdasar jumlah inti CPU dan jenis disk (NVMe vs SATA)</li>
<li>Pelonggaran `compaction_throughput_mb_per_sec` (default lama 16 MB/s terlalu rendah untuk NVMe)</li>
<li>Pemantauan antrean lewat `nodetool compactionstats` dan `PendingTasks`</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Compaction throughput = batas laju baca/tulis gabungan seluruh thread compaction dalam MB/detik (atau MiB/s di 5.0); Compaction pending = jumlah tugas compaction yang menunggu antrean.</p>
<h4>Rumus &amp; prosedur</h4><p>Pedoman produksi NVMe modern: set `concurrent_compactors` = min(8, jumlah_core_CPU / 2) dan `compaction_throughput` = `64 MiB/s` hingga `256 MiB/s` (atau `0` jika diisolasi I/O).</p>
<h4>Contoh &amp; latihan</h4><p>Kasus: Klaster pada AWS i3en.2xlarge (NVMe) mengalami penumpukan 400 compaction pending karena memakai batas lama 16 MB/s. Menaikkan `compaction_throughput` secara dinamis lewat `nodetool setcompactionthroughput 128` menguras antrean dalam 25 menit tanpa menaikkan p99 latensi baca. Uji pemahaman: Mengapa menyetel `concurrent_compactors` terlalu tinggi (misal 32 pada mesin 16 core) justru memperlambat kueri? -> Karena thread compaction berebut CPU cache dan antrean I/O dengan thread baca/tulis CQL).</p>
<h4>Batas Cakupan</h4><p>Cakupan: tuning I/O compaction; strategi alokasi CPU/RAM lain dibahas di Bab 16.</p>
<h4>Keterkaitan</h4><p>Menghubungkan metrik `nodetool compactionstats` (Bab 17) dengan kesehatan Read Path (Bab 10).</p>
<h4>Kesalahan umum</h4><p>Membiarkan `compaction_throughput` pada angka 16 MB/s di server NVMe modern berkecepatan tulis 500 MB/s.</p>
  <p><strong>Sumber:</strong> AxonOps (2024): Tuning Cassandra Compaction Throughput and Concurrent Compactors.</p>
</details>
</details>

<details>
<summary><h2>Bab 12: Tombstones, Penghapusan Data, dan Siklus gc_grace_seconds</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengurai mekanisme penghapusan terdistribusi di Cassandra melalui penanda tombstone, bahaya kebangkitan data zombie, ambang peringatan pemindaian, serta cara merancang skema yang minim tombstone.</p>
<details>
<summary><h3>A. Mengapa Penghapusan Menghasilkan Tombstone, Bukan Hapus Fisik</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu mengurai alasan arsitektural di balik penulisan penanda tombstone pada sistem terdistribusi tanpa master.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Mengapa menghapus langsung di satu node memicu replika yang sempat mati mengembalikan data lama</li>
<li>Tombstone sebagai mutasi tulis baru bertimestamp yang menang atas data lama</li>
<li>Dampak penumpukan tombstone atas performa baca dan tekanan heap JVM</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Tombstone = penanda penghapusan bertimestamp yang ditulis ke CommitLog dan Memtable layaknya data biasa; Read tombstone scan = keharusan mesin baca membaca dan membuang tombstone sebelum merakit hasil.</p>
<h4>Rumus &amp; prosedur</h4><p>Waktu hidup tombstone minimal: T_tombstone &gt;= gc_grace_seconds (default 864.000 detik = 10 hari) sebelum boleh dibuang permanen saat compaction.</p>
<h4>Contoh &amp; latihan</h4><p>Kasus: Klien menghapus 100.000 baris lama dalam satu partisi memakai `DELETE`. Ketika aplikasi menjalankan `SELECT ... LIMIT 10` pada partisi itu, Cassandra tetap harus memindai 100.000 tombstone di disk sebelum menemukan 10 baris aktif, membuat latensi melonjak dari 2 ms menjadi 400 ms. Uji pemahaman: Mengapa `DELETE` pada Cassandra sebenarnya menghabiskan ruang disk lebih dulu sebelum membebaskannya? -> Karena `DELETE` menulis rekaman tombstone baru ke SSTable dan data lama baru hilang setelah compaction pasca-`gc_grace_seconds`).</p>
<h4>Batas Cakupan</h4><p>Cakupan: konsep dasar tombstone; jenis tombstone dan batas peringatan dibahas di Subbab B-D.</p>
<h4>Keterkaitan</h4><p>Prasyarat mutlak untuk menguasai siklus `nodetool repair` di Bab 13.</p>
<h4>Kesalahan umum</h4><p>Memakai Cassandra sebagai antrean kerja (queue) dengan pola tulis-baca-hapus cepat dalam satu partisi yang memicu bencana tombstone.</p>
  <p><strong>Sumber:</strong> Apache Cassandra Docs (2024): Deletes, Tombstones, and Garbage Collection.</p>
</details>
<details>
<summary><h3>B. Jenis Tombstone: Cell, Row, Range, Partition, dan TTL Expired</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu membedakan lima bentuk tombstone yang dihasilkan oleh perintah CQL berbeda dan mengenali jejaknya di `sstabledump`.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Cell tombstone dari `UPDATE ... SET col = null` atau `DELETE col`</li>
<li>Row tombstone dari `DELETE FROM t WHERE pk = ? AND ck = ?`</li>
<li>Range tombstone dari `DELETE ... WHERE pk = ? AND ck &gt; ?`, Partition tombstone, serta TTL expired cell</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Range Tombstone = penanda tunggal yang menghapus rentang clustering rows sekaligus tanpa menulis satu tombstone per baris; Shadowing = proses tombstone menimpa sel lama ber-timestamp lebih kecil.</p>
<h4>Rumus &amp; prosedur</h4><p>Efisiensi penghapusan: menghapus 10.000 baris lewat `DELETE FROM t WHERE pk = 'A' AND ck &gt;= 1 AND ck &lt;= 10000` hanya menciptakan 1 Range Tombstone, sedangkan 10.000 `DELETE` per baris menciptakan 10.000 Row Tombstone.</p>
<h4>Contoh &amp; latihan</h4><p>Kasus: Kueri inspeksi `sstabledump` memperlihatkan tipe `range_tombstone_bound` dengan batas awal dan akhir yang sangat hemat ruang dibanding ribuan entri `liveness_info` mati. Uji pemahaman: Apa yang memicu terciptanya Cell Tombstone secara tidak sengaja di kode ORM aplikasi? -> Menyimpan objek yang field opsionalnya bernilai `null` melalui `INSERT` atau `UPDATE` penuh tanpa `UNSET`).</p>
<h4>Batas Cakupan</h4><p>Cakupan: anatomi internal tombstone; alat `sstabledump` dibahas juga di Bab 17.</p>
<h4>Keterkaitan</h4><p>Menjelaskan saran penggunaan `UNSET` pada prepared statements (Bab 8E).</p>
<h4>Kesalahan umum</h4><p>Mengirim nilai `null` eksplisit pada kolom yang tidak diisi alih-alih memakai `Statement.unset()` atau mengabaikannya dari klausa `INSERT`.</p>
  <p><strong>Sumber:</strong> Carpenter, J., &amp; Hewitt, E. (2022). Cassandra: The Definitive Guide (3rd ed., Bab 6 &amp; 9).</p>
</details>
<details>
<summary><h3>C. Bahaya Data Zombie (Resurrection) dan Penyetelan gc_grace_seconds</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu mengurai mekanisme kemunculan kembali data yang sudah dihapus serta cara menyetel `gc_grace_seconds` selaras dengan jadwal repair.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Skenario zombie data: node C mati -&gt; data dihapus di A &amp; B -&gt; tombstone dibuang -&gt; node C hidup kembali membawa data lama</li>
<li>Mengapa `gc_grace_seconds` default (10 hari) memberi jendela waktu untuk repair</li>
<li>Kapan aman memangkas `gc_grace_seconds` (misal ke 1-2 hari atau 0 pada kasus spesifik)</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Zombie data (resurrection) = kondisi data terhapus muncul kembali ke hasil kueri karena tombstone-nya sudah terhapus sebelum node replika yang sempat offline menerima penghapusan tersebut.</p>
<h4>Rumus &amp; prosedur</h4><p>Aturan emas: Interval_Full_Repair &lt; gc_grace_seconds. Jika repair rutin selesai setiap 3 hari, `gc_grace_seconds` dapat disetel aman ke 432.000 detik (5 hari) atau tetap 864.000 detik (10 hari).</p>
<h4>Contoh &amp; latihan</h4><p>Kasus: Operator memangkas `gc_grace_seconds` menjadi 3600 (1 jam) untuk membuang tombstone cepat, namun sebuah node mati selama 3 jam untuk penggantian RAM. Setelah node menyala, data yang dihapus kemarin muncul kembali di kueri baca dan tersebar ke replika lain via Read Repair. Uji pemahaman: Kapan `gc_grace_seconds = 0` aman digunakan? -> Hanya pada tabel RF=1, atau tabel TWCS di mana seluruh data kedaluwarsa lewat TTL seragam tanpa pernah ada `DELETE` manual).</p>
<h4>Batas Cakupan</h4><p>Cakupan: hubungan `gc_grace_seconds` dan zombie data; jadwal repair dibahas di Bab 13E.</p>
<h4>Keterkaitan</h4><p>Krusial bagi keandalan penghapusan data (termasuk hak hapus regulasi di Bab 18D).</p>
<h4>Kesalahan umum</h4><p>Menyetel `gc_grace_seconds = 0` pada klaster multi-node yang aktif menjalankan operasi `DELETE`.</p>
  <p><strong>Sumber:</strong> Apache Cassandra Docs (2024): Tombstones and gc_grace_seconds.</p>
</details>
<details>
<summary><h3>D. Ambang Peringatan: tombstone_warn_threshold dan failure_threshold</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu mendiagnosis peringatan pemindaian tombstone di log server sebelum memicu `TombstoneOverwhelmingException` yang menggagalkan kueri.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Batas default `tombstone_warn_threshold` (1.000) dan `tombstone_failure_threshold` (100.000)</li>
<li>Membaca log `Read ... live rows and ... tombstone cells` untuk menemukan kueri bermasalah</li>
<li>Mengapa menaikkan failure threshold secara membabi-buta berbahaya bagi JVM</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>TombstoneOverwhelmingException = pengecualian fatal yang dilempar koordinator/replika ketika satu kueri membaca tombstone melampaui `tombstone_failure_threshold`.</p>
<h4>Rumus &amp; prosedur</h4><p>Diagnostik rasio sehat: jika jumlah tombstone terindeks &gt; 10x jumlah baris hidup yang dikembalikan pada satu kueri, skema atau pola hapus perlu direfaktor.</p>
<h4>Contoh &amp; latihan</h4><p>Kasus: Log Cassandra mencatat: `Scanned over 100001 tombstones during query 'SELECT * FROM inbox WHERE user_id = u99' (0 live rows)`. Alih-alih menaikkan batas gagal, tim mengubah tabel menjadi partisi ber-bucket harian dengan `CLUSTERING ORDER BY` dan mencegah `DELETE` per sel. Uji pemahaman: Apa akibat menaikkan `tombstone_failure_threshold` menjadi 5.000.000 pada server dengan 8 GB heap? -> Kueri tunggal dapat mengalokasikan jutaan objek tombstone di memori sekaligus dan memicu OutOfMemoryError / GC pause fatal).</p>
<h4>Batas Cakupan</h4><p>Cakupan: parameter pelindung tombstone di `cassandra.yaml`; manajemen heap JVM dibahas di Bab 16.</p>
<h4>Keterkaitan</h4><p>Berhubungan dengan pemantauan log dan `nodetool tablehistograms` (Bab 17).</p>
<h4>Kesalahan umum</h4><p>Menaikkan `tombstone_failure_threshold` hingga jutaan demi menghilangkan error aplikasi alih-alih memperbaiki pola penghapusan.</p>
  <p><strong>Sumber:</strong> AxonOps (2024): Troubleshooting TombstoneOverwhelmingException in Apache Cassandra.</p>
</details>
<details>
<summary><h3>E. Strategi Penghindaran Tombstone: TRUNCATE, DROP, dan Append-Only</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu menerapkan pola arsitektural yang meminimalkan atau meniadakan tombstone pada sistem berthroughput tinggi.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Keunggulan `TRUNCATE TABLE` dan `DROP TABLE` (hapus metadata + SSTable langsung tanpa tombstone)</li>
<li>Penggunaan `Statement.unset()` pada driver agar kolom opsional tidak mengirim `null`</li>
<li>Pola partisi bergulir (rolling partitions) untuk membuang data lama sekaligus</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>UNSET = penanda protokol native CQL v4+ yang memberi tahu server untuk tidak menulis sel maupun tombstone pada parameter prepared statement yang tidak diisi.</p>
<h4>Rumus &amp; prosedur</h4><p>Perbandingan biaya hapus: `DELETE` 1 juta baris = 1 juta tombstone + compaction berat; `DROP TABLE` / `TRUNCATE` = operasi instan O(1) dengan `auto_snapshot` opsional.</p>
<h4>Contoh &amp; latihan</h4><p>Kasus: Sistem pelaporan bulanan sebelumnya memakai satu tabel besar dan menjalankan `DELETE` setiap akhir bulan. Tim mengubahnya menjadi pola tabel/partisi ber-TTL dengan TWCS, memangkas jumlah tombstone terindeks dari 40 juta menjadi nol. Uji pemahaman: Mengapa `TRUNCATE` tetap memicu snapshot cadangan otomatis jika `auto_snapshot: true` di `cassandra.yaml`? -> Sebagai pengaman agar data masih bisa dipulihkan jika operator salah menjalankan `TRUNCATE`).</p>
<h4>Batas Cakupan</h4><p>Cakupan: pola penghindaran tombstone; pembersihan snapshot dibahas di Bab 17D.</p>
<h4>Keterkaitan</h4><p>Menutup topik tombstone dan berlanjut ke mekanisme perbaikan replika di Bab 13.</p>
<h4>Kesalahan umum</h4><p>Lupa menghapus snapshot otomatis hasil `TRUNCATE` atau `DROP TABLE` hingga ruang disk tetap penuh.</p>
  <p><strong>Sumber:</strong> Carpenter, J., &amp; Hewitt, E. (2022). Cassandra: The Definitive Guide (3rd ed., Bab 4 &amp; 9).</p>
</details>
</details>

<details>
<summary><h2>Bab 13: Mekanisme Anti-Entropi: Hinted Handoff, Read Repair, dan Merkle Tree</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengurai tiga lapisan mekanisme penyembuhan diri (self-healing) Cassandra untuk menjaga konsistensi replika berkala: Hinted Handoff, Read Repair, dan Anti-Entropy Repair berbasis Merkle Tree.</p>
<details>
<summary><h3>A. Hinted Handoff: Penampungan Mutasi Sementara Saat Replika Mati</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu mengatur Hinted Handoff untuk memulihkan mutasi yang terlewat akibat gangguan node singkat (&lt; 3 jam).</p>
<h4>Poin bahasan</h4>
<ul>
<li>Cara koordinator menyimpan berkas hint lokal untuk replika yang tidak merespons</li>
<li>Batas waktu `max_hint_window` (default 3 jam) dan batas ruang disk `hints_directory`</li>
<li>Mengapa Hinted Handoff tidak dihitung sebagai pemenuhan `CL=QUORUM` (hanya `CL=ANY`)</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Hint = rekaman mutasi tertunda yang disimpan di node koordinator disertai metadata ID target replika; max_hint_window = durasi maksimum sejak replika terdeteksi mati di mana koordinator masih mau menyimpan hint.</p>
<h4>Rumus &amp; prosedur</h4><p>Alur pemulihan: begitu replika mati terdeteksi `UP` kembali oleh Gossip, koordinator mengalirkan berkas hint dengan kecepatan terbatasi (`hinted_handoff_throttle`) lalu menghapus berkas hint.</p>
<h4>Contoh &amp; latihan</h4><p>Kasus: Sebuah node direstart selama 12 menit untuk pembaruan kernel Linux. Koordinator lain menampung 180 MB hint. Saat node kembali online, seluruh mutasi selama 12 menit terkejar dalam 45 detik tanpa perlu full repair mendesak. Uji pemahaman: Apa yang terjadi jika node mati selama 5 jam (melebihi `max_hint_window` 3 jam)? -> Koordinator berhenti menyimpan hint setelah jam ke-3, hingga pemulihan penuh wajib memakai `nodetool repair`).</p>
<h4>Batas Cakupan</h4><p>Cakupan: mekanisme hint; pemulihan node mati permanen dibahas di Bab 17B.</p>
<h4>Keterkaitan</h4><p>Terhubung langsung dengan deteksi kegagalan Gossip (Bab 3C) dan Read Path (Bab 10).</p>
<h4>Kesalahan umum</h4><p>Mengandalkan Hinted Handoff saja tanpa pernah menjadwalkan `nodetool repair`, padahal hint bisa hilang jika koordinatornya sendiri ikut rusak.</p>
  <p><strong>Sumber:</strong> Apache Cassandra Docs (2024): Hinted Handoff and Anti-Entropy Overview.</p>
</details>
<details>
<summary><h3>B. Blocking vs Asynchronous Read Repair pada Jalur Baca</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu membedakan bagaimana Read Repair menyelaraskan replika secara oportunistik saat kueri baca menemukan ketidaksesuaian digest.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Kapan Read Repair terpicu: ketidakcocokan digest antar-replika kuorum</li>
<li>Perbedaan Blocking Read Repair (menunggu ACK perbaikan sebelum balas klien) demi konsistensi monotonik</li>
<li>Penghapusan `read_repair_chance` probabilistik sejak Cassandra 4.0</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Read Repair = perbaikan data usang pada replika yang terdeteksi saat koordinator menimbang respons digest; Monotonic Read = jaminan klien tidak melihat data mundur setelah membaca versi lebih baru.</p>
<h4>Rumus &amp; prosedur</h4><p>Sejak Cassandra 4.0, Read Repair berbasis kueri kuorum bersifat *blocking*: jika replika A punya versi v2 dan replika B punya v1, koordinator mengirim mutasi v2 ke B dan menunggu ACK dari B sebelum membalas klien.</p>
<h4>Contoh &amp; latihan</h4><p>Kasus: Klien membaca `SELECT status FROM orders WHERE id='o1'` dengan CL=QUORUM. Replika A mengembalikan 'PAID' (t=200) dan replika B mengembalikan 'PENDING' (t=100). Koordinator memperbarui replika B ke 'PAID' secara blocking hingga pembacaan QUORUM berikutnya oleh siapapun dijamin melihat 'PAID'. Uji pemahaman: Mengapa Read Repair tidak cukup untuk memperbaiki data yang jarang dibaca (cold data)? -> Karena Read Repair hanya bekerja pada partisi yang aktif di-SELECT).</p>
<h4>Batas Cakupan</h4><p>Cakupan: Read Repair pada Cassandra 4.0/5.0; konfigurasi usang `dclocal_read_repair_chance` dari 3.x telah dihapus.</p>
<h4>Keterkaitan</h4><p>Menghubungkan Read Path (Bab 10A) dengan Anti-Entropy Repair (Subbab C).</p>
<h4>Kesalahan umum</h4><p>Mengira Read Repair memperbaiki seluruh isi tabel secara menyeluruh seperti halnya `nodetool repair`.</p>
  <p><strong>Sumber:</strong> Apache Cassandra Docs (2024): Read Repair in Apache Cassandra 4.0+.</p>
</details>
<details>
<summary><h3>C. Anti-Entropy Repair dan Validasi Kriptografis Merkle Tree</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu mengurai cara kerja Merkle Tree dalam menimbang jutaan baris antar-replika tanpa mentransfer seluruh data melalui jaringan.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Konsep pohon hash biner (Merkle Tree) yang dibangun per rentang token</li>
<li>Tahap Validation Compaction untuk menghitung hash daun hingga akar pohon</li>
<li>Tahap Streaming: hanya mengirim rentang partisi yang akar/cabang hash-nya berbeda</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Merkle Tree = pohon biner di mana setiap daun berisi hash dari sekelompok baris/partisi dan setiap simpul induk adalah hash dari anak-anaknya; Anti-Entropy = sinkronisasi berkala seluruh replika.</p>
<h4>Rumus &amp; prosedur</h4><p>Efisiensi bandwidth: dua replika masing-masing 500 GB cukup bertukar pohon Merkle berukuran beberapa MB; jika hash akar identik, 0 byte data baris perlu di-stream.</p>
<h4>Contoh &amp; latihan</h4><p>Kasus: Dalam klaster 6 node, dua replika menimbang Merkle Tree untuk rentang token T1-T2. Dari 65.536 daun, hanya 3 daun berbeda hash, hingga Cassandra hanya men-stream 12 MB data selisih alih-alih menyalin ratusan gigabita. Uji pemahaman: Mengapa validation compaction saat membangun Merkle Tree memakan beban baca disk cukup tinggi? -> Karena node harus membaca seluruh SSTable pada rentang token target untuk menghitung ulang hash aktual).</p>
<h4>Batas Cakupan</h4><p>Cakupan: mekanisme internal Merkle Tree; opsi jenis repair dibahas di Subbab D.</p>
<h4>Keterkaitan</h4><p>Prasyarat untuk menguasai mengapa partisi besar (Bab 6F) memperburuk resolusi Merkle Tree.</p>
<h4>Kesalahan umum</h4><p>Mengira ukuran satu daun Merkle Tree hanya berisi satu baris; pada tabel raksasa satu daun bisa mewakili banyak partisi hingga satu sel beda memicu stream lebih luas.</p>
  <p><strong>Sumber:</strong> DeCandia et al. (2007), Dynamo: Highly Available Key-Value Store (SOSP); Apache Cassandra Docs.</p>
</details>
<details>
<summary><h3>D. Incremental Repair vs Full Repair dan Subrange Repair</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu memilih jenis repair yang tepat sesuai ukuran klaster, topologi vnodes, dan versi Cassandra.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Full Repair (`nodetool repair -full`): memvalidasi seluruh data termasuk yang sudah diperbaiki sebelumnya</li>
<li>Incremental Repair (default sejak Cassandra 4.0): menandai SSTable yang sudah repaired agar tidak dihitung ulang</li>
<li>Subrange Repair (`-pr` / `-st` `-et`) dan orkestrasi otomatis memakai Cassandra Reaper</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Incremental Repair = repair yang memisahkan SSTable ke pool `repaired` dan `unrepaired` hingga siklus berikutnya hanya memvalidasi data baru; `-pr` = `--partitioner-range` (hanya rentang primer node lokal).</p>
<h4>Rumus &amp; prosedur</h4><p>Menjalankan `nodetool repair -pr` secara bergantian di setiap node mencegah perbaikan rentang token sama sebanyak RF kali (hemat beban 3x untuk RF=3).</p>
<h4>Contoh &amp; latihan</h4><p>Kasus: Klaster 12 node berkapasitas 1,5 TB/node memakai Cassandra Reaper untuk menjalankan subrange incremental repair secara terjadwal di luar jam sibuk, membatasi beban CPU/I/O per node di bawah 15%. Uji pemahaman: Apa konsekuensi menjalankan `nodetool repair` tanpa flag `-pr` di seluruh 12 node sekaligus dengan RF=3? -> Setiap rentang data akan divalidasi dan diperbaiki 3 kali lipat secara mubazir).</p>
<h4>Batas Cakupan</h4><p>Cakupan: jenis repair; pemantauan progress repair dibahas di Bab 17.</p>
<h4>Keterkaitan</h4><p>Menghubungkan ukuran VNodes (Bab 4C) dengan jumlah subrange yang harus diproses.</p>
<h4>Kesalahan umum</h4><p>Menjalankan `nodetool repair` serentak di seluruh node klaster serentak pada jam trafik puncak.</p>
  <p><strong>Sumber:</strong> Apache Cassandra Docs (2024): Repair Types: Full, Incremental, and Subrange.</p>
</details>
<details>
<summary><h3>E. Penjadwalan Rutin Repair Sebelum Batas gc_grace_seconds</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu menyusun jadwal operasional repair yang menjamin konsistensi jangka panjang dan mencegah kebangkitan tombstone.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Aturan penjadwalan: siklus penuh repair harus tuntas sebelum `gc_grace_seconds` berakhir</li>
<li>Penggunaan alat orkestrasi (Cassandra Reaper atau AxonOps) untuk throttling otomatis</li>
<li>Audit status `RepairedAt` pada metadata SSTable</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Repair SLA = batas waktu maksimum satu putaran lengkap perbaikan di seluruh node dan keyspace; Repair window = durasi efektif yang disisihkan di bawah `gc_grace_seconds`.</p>
<h4>Rumus &amp; prosedur</h4><p>Rumus cadangan waktu aman: Target_Siklus_Repair &lt;= 0,5 * gc_grace_seconds (misal 5 hari untuk default 10 hari), memberi ruang 5 hari untuk menangani keterlambatan atau gangguan node.</p>
<h4>Contoh &amp; latihan</h4><p>Kasus: Tim SRE menjadwalkan `repair` bertahap agar seluruh 18 node tuntas dalam 72 jam setiap minggu (3 hari &lt;&lt; 10 hari `gc_grace_seconds`), memastikan data yang dihapus tidak pernah bangkit kembali dan semua hint yang hilang tetap tersinkronisasi. Uji pemahaman: Jika tabel hanya berisi data append-only dengan TTL 7 hari dan tidak pernah ada `DELETE`, apakah `nodetool repair` tetap wajib? -> Ya, tetap dianjurkan untuk menyinkronkan mutasi tulis yang mungkin terlewat melewati batas `max_hint_window` 3 jam).</p>
<h4>Batas Cakupan</h4><p>Cakupan: tata kelola jadwal repair; perintah recovery darurat dibahas di Bab 17.</p>
<h4>Keterkaitan</h4><p>Mengunci keterkaitan antara Bab 12C (`gc_grace_seconds`) dan operasi klaster berkelanjutan.</p>
<h4>Kesalahan umum</h4><p>Tidak menjadwalkan repair sama sekali di produksi selama berbulan-bulan hingga muncul divergensi data diam-diam dan zombie records.</p>
  <p><strong>Sumber:</strong> Carpenter, J., &amp; Hewitt, E. (2022). Cassandra: The Definitive Guide (3rd ed., Bab 12).</p>
</details>
</details>

<details>
<summary><h2>Bab 14: Indeks Sekunder, SASI, SAI, dan Pencarian Vektor di Cassandra 5.0</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas evolusi mekanisme pengindeksan di luar Primary Key, mulai dari keterbatasan Secondary Index klasik (2i) dan SASI hingga hadirnya Storage-Attached Indexes (SAI) dan Vector Search pada Cassandra 5.0.</p>
<details>
<summary><h3>A. Keterbatasan Secondary Index (2i) Klasik dan Masalah Scatter-Gather</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu mengurai mengapa indeks sekunder bawaan (`CREATE INDEX`) sering gagal di skala produksi dan kapan masih dapat ditoleransi.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Arsitektur lokal 2i (indeks tersembunyi disimpan per node, bukan terdistribusi menurut nilai kolom)</li>
<li>Masalah scatter-gather: kueri tanpa partition key harus menghubungi seluruh node di ring</li>
<li>Bahaya kardinalitas terlalu tinggi (UUID) atau terlalu rendah (boolean/gender) pada 2i klasik</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>2i (Secondary Index) = indeks lokal di setiap node untuk kolom non-primary-key; Scatter-gather = penyebaran kueri oleh koordinator ke setiap rentang token klaster.</p>
<h4>Rumus &amp; prosedur</h4><p>Skala biaya 2i tanpa partition key: jika klaster memiliki N node dan RF=3, minimal ceil(N/RF) node harus dipindai; pada 30 node, minimal 10 node dihubungi per kueri.</p>
<h4>Contoh &amp; latihan</h4><p>Kasus: Menaruh 2i klasik pada kolom `country` (195 nilai) untuk tabel 100 juta baris memicu setiap partisi indeks lokal menjadi sangat besar, sedangkan menaruhnya pada `email` (100 juta nilai unik) memaksa kueri `WHERE email = ?` menanyakan ke puluhan node. Uji pemahaman: Kapan 2i klasik cukup aman dipakai? -> Hanya bila kueri SELALU menyertakan Partition Key pada klausa WHERE hingga hanya 1 partisi di RF node yang disentuh).</p>
<h4>Batas Cakupan</h4><p>Cakupan: 2i klasik (`CREATE INDEX`); solusi modern SAI dibahas di Subbab C.</p>
<h4>Keterkaitan</h4><p>Menjadi perbandingan langsung dengan pendekatan denormalisasi Bab 6B.</p>
<h4>Kesalahan umum</h4><p>Membuat banyak 2i klasik pada tabel besar agar aplikasi dapat menjalankan filter bebas seperti di RDBMS.</p>
  <p><strong>Sumber:</strong> Apache Cassandra Docs (2024): Secondary Indexes (2i) Limitations.</p>
</details>
<details>
<summary><h3>B. SSTable-Attached Secondary Index (SASI) untuk Prefix dan Range Query</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu mengevaluasi kemampuan SASI dalam mendukung pencarian teks awalan (`LIKE 'abc%'`) serta batasannya yang digantikan oleh SAI.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Ide inti SASI: siklus hidup berkas indeks menempel pada setiap SSTable dan ikut compaction</li>
<li>Dukungan mode `PREFIX`, `CONTAINS`, dan `SPARSE` untuk pencarian rentang numerik</li>
<li>Status SASI di Cassandra 4.x/5.0 sebagai pendahulu konsep menuju SAI</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>SASI = SSTable-Attached Secondary Index (diperkenalkan di Cassandra 3.4); Mode `PREFIX` = mengindeks awalan string; Mode `SPARSE` = indeks untuk nilai dengan frekuensi kemunculan rendah.</p>
<h4>Rumus &amp; prosedur</h4><p>Karena berkas indeks SASI dibangun saat Memtable di-flush dan digabung saat compaction, SASI mencegah write amplification terpisah milik 2i klasik.</p>
<h4>Contoh &amp; latihan</h4><p>Kasus: Aplikasi katalog memakai `CREATE CUSTOM INDEX ON products (sku) USING 'org.apache.cassandra.index.sasi.SASIIndex'` untuk pencarian `WHERE sku LIKE 'ELEC-%'`. Namun, di Cassandra 5.0 tim bermigrasi ke SAI demi performa memori dan dukungan multi-kolom yang lebih stabil. Uji pemahaman: Apa perbedaan utama siklus hidup berkas indeks pada SASI dibanding 2i klasik? -> SASI menempel per-SSTable dan dibuat saat flush/compaction, sedangkan 2i disimpan dalam tabel sistem terpisah).</p>
<h4>Batas Cakupan</h4><p>Cakupan: SASI secara ringkas sebagai jembatan evolusi ke SAI; bukan untuk full-text search kompleks (lihat Buku 11 Elasticsearch).</p>
<h4>Keterkaitan</h4><p>Menjadi prasyarat konseptual untuk menguasai SAI di Subbab C.</p>
<h4>Kesalahan umum</h4><p>Menggunakan SASI mode `CONTAINS` pada teks panjang dan mengharapkan relevansi skor BM25 seperti Elasticsearch.</p>
  <p><strong>Sumber:</strong> Apache Cassandra Docs (2024): SASI Index Architecture and Migration Notes.</p>
</details>
<details>
<summary><h3>C. Storage-Attached Indexes (SAI) di Cassandra 5.0</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu merancang dan menerapkan SAI (`CEP-7`) untuk kueri multi-kriteria berlatensi rendah di Cassandra 5.0.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Arsitektur SAI: indeks per-SSTable (kolom-terikat) dan indeks per-Memtable secara real-time</li>
<li>Kemampuan kueri gabungan `AND` lintas beberapa kolom berindeks SAI dalam satu tabel</li>
<li>Keunggulan memori dan disk SAI dibanding 2i dan SASI (berbagi metadata antar-kolom)</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>SAI = Storage-Attached Index (`USING 'sai'`), standar indeks modern Cassandra 5.0 yang mendukung pencocokan kesetaraan, rentang numerik/tanggal, string (dengan analyzer), koleksi, dan vektor.</p>
<h4>Rumus &amp; prosedur</h4><p>Sintaks CQL Cassandra 5.0: `CREATE INDEX idx_status ON orders (status) USING 'sai';` dan `CREATE INDEX idx_total ON orders (total) USING 'sai';` membuat `SELECT * FROM orders WHERE customer_id = ? AND status = 'PAID' AND total &gt; 500000;`.</p>
<h4>Contoh &amp; latihan</h4><p>Kasus: Dengan SAI pada tabel `orders` (partisi `customer_id`), satu tabel kini melayani 6 kombinasi filter (`status`, `created_at`, `total`, `channel`) tanpa perlu membuat 6 tabel denormalisasi terpisah, memangkas beban tulis 6x lipat. Uji pemahaman: Mengapa menyertakan Partition Key bersama filter SAI tetap jauh lebih cepat daripada kueri SAI murni lintas klaster? -> Karena Partition Key membatasi pencarian ke satu node pemilik token, mencegah scatter-gather ke seluruh ring).</p>
<h4>Batas Cakupan</h4><p>Cakupan: fitur SAI inti di Cassandra 5.0; fitur vektor dibahas di Subbab D.</p>
<h4>Keterkaitan</h4><p>Merupakan salah satu pilar utama Cassandra 5.0 (Bab 1D) dan mengubah strategi pemodelan Bab 6.</p>
<h4>Kesalahan umum</h4><p>Membuat 10 indeks SAI pada satu tabel lalu menjalankan kueri tanpa Partition Key dengan ekspektasi ribuan QPS di klaster 50 node.</p>
  <p><strong>Sumber:</strong> Apache Cassandra Docs (2024): Storage-Attached Indexes (SAI) - CEP-7.</p>
</details>
<details>
<summary><h3>D. Pencarian Vektor (VECTOR&lt;FLOAT, N&gt;) dan Indeks HNSW di SAI</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu menyimpan embedding vektor di Cassandra 5.0 dan menjalankan kueri Approximate Nearest Neighbor (ANN) memakai metrik kesamaan vektor.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Tipe data baru `VECTOR&lt;FLOAT, N&gt;` di Cassandra 5.0</li>
<li>Indeks HNSW (Hierarchical Navigable Small World) dalam SAI dengan fungsi `COSINE`, `DOT_PRODUCT`, dan `EUCLIDEAN`</li>
<li>Klausa `ORDER BY embedding ANN OF [...] LIMIT K` dan penyetelan dimensi</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>ANN = Approximate Nearest Neighbor; HNSW = struktur graf berlapis untuk pencarian vektor cepat berdimensi tinggi; `similarity_function` = metrik jarak (`cosine`, `dot_product`, `euclidean`).</p>
<h4>Rumus &amp; prosedur</h4><p>Definisi skema 5.0: `embedding VECTOR&lt;FLOAT, 768&gt;` disertai `CREATE INDEX ON docs (embedding) USING 'sai' WITH OPTIONS = {'similarity_function': 'cosine'};`.</p>
<h4>Contoh &amp; latihan</h4><p>Kasus: Katalog produk e-commerce menyimpan deskripsi produk beserta vektor 384-dimensi di Cassandra 5.0 dan mengeksekusi `SELECT product_id, title FROM products ORDER BY vec ANN OF [0.12, ...] LIMIT 10;` untuk rekomendasi produk serupa langsung tanpa memelihara klaster database kedua. Uji pemahaman: Kapan tim tetap butuh Vector Database khusus di luar Cassandra 5.0? -> Saat butuh fitur RAG lanjutan, re-ranking kompleks, atau ratusan juta vektor ber-latensi sub-milidetik khusus AI yang dibahas di Buku 12).</p>
<h4>Batas Cakupan</h4><p>Cakupan: fitur Vector Search bawaan Cassandra 5.0; sistem Vector Database khusus &amp; arsitektur RAG penuh dibahas di Buku 12.</p>
<h4>Keterkaitan</h4><p>Menghubungkan kemampuan multi-modal Cassandra 5.0 dengan batas cakupan Buku 12.</p>
<h4>Kesalahan umum</h4><p>Memilih fungsi kesamaan `euclidean` padahal model embedding membuat vektor ternormalisasi yang dirancang untuk `cosine` atau `dot_product`.</p>
  <p><strong>Sumber:</strong> Apache Cassandra Docs (2024): Vector Search in Apache Cassandra 5.0 (CEP-30).</p>
</details>
<details>
<summary><h3>E. Panduan Keputusan: Denormalisasi Tabel Baru vs Menggunakan SAI</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu menimbang secara kuantitatif kapan tetap memakai tabel denormalisasi murni dan kapan memakai SAI.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Metrik keputusan: QPS target, kardinalitas, keberadaan Partition Key pada kueri, dan rasio tulis/baca</li>
<li>Aturan praktis: High-QPS tanpa partition key -&gt; wajib tabel baru; Low/Medium-QPS atau dengan partition key -&gt; SAI</li>
<li>Perbandingan biaya ruang disk dan write amplification keduanya</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Selectivity = rasio baris cocok dibanding total baris di klaster; Partition-scoped query = kueri yang menyertakan Partition Key lengkap.</p>
<h4>Rumus &amp; prosedur</h4><p>Matriks pilih: (1) QPS &gt; 5.000/detik tanpa Partition Key -&gt; Buat tabel denormalisasi baru; (2) Filter ad-hoc dalam 1 partisi -&gt; SAI sangat ideal; (3) Filter admin/backoffice ber-QPS rendah lintas partisi -&gt; SAI dapat diterima.</p>
<h4>Contoh &amp; latihan</h4><p>Kasus: Aplikasi butuh lookup pengguna berdasar `username` saat login (10.000 QPS, tanpa `user_id`). Tim tetap membuat tabel `users_by_username` (1 hop token-aware), sementara filter dasbor admin (`WHERE status = 'SUSPENDED' AND region = 'JKT'`) diserahkan ke SAI. Uji pemahaman: Mengapa tabel denormalisasi tetap lebih unggul daripada SAI untuk kueri titik ber-QPS sangat tinggi tanpa partition key? -> Karena tabel denormalisasi merutekan kueri langsung ke RF node saja via Murmur3, bukan scatter-gather).</p>
<h4>Batas Cakupan</h4><p>Fokus: keputusan arsitektural di Cassandra 5.0.</p>
<h4>Keterkaitan</h4><p>Menyatukan pelajaran pemodelan Bab 6-7 dengan teknologi indeks Bab 14.</p>
<h4>Kesalahan umum</h4><p>Menghapus seluruh tabel denormalisasi dan menggantinya total dengan SAI tanpa menguji beban scatter-gather pada QPS puncak.</p>
  <p><strong>Sumber:</strong> AxonOps (2024): Data Modeling with Storage-Attached Indexes (SAI) in Cassandra 5.0.</p>
</details>
</details>

<details>
<summary><h2>Bab 15: Lightweight Transactions (Paxos) dan Protokol Konsensus Accord</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedah cara Cassandra menyediakan linearizability dan transaksi kondisional melalui Lightweight Transactions (LWT) berbasis Paxos, optimasi Paxos v2, serta pengenalan protokol Accord (CEP-15) untuk transaksi ACID multi-partisi.</p>
<details>
<summary><h3>A. Operasi Kondisional CQL (IF NOT EXISTS, IF) dan Semantik LWT</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu menerapkan operasi Compare-And-Set (CAS) berbasis CQL untuk operasi kritis yang tidak boleh mengalami race condition.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Sintaks `INSERT ... IF NOT EXISTS` dan `UPDATE ... SET ... IF kondisi`</li>
<li>Konsistensi `SERIAL` dan `LOCAL_SERIAL` untuk pembacaan linearizable</li>
<li>Mengapa operasi reguler dan LWT pada tabel sama tidak boleh dicampur</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>LWT (Lightweight Transaction) = operasi Compare-And-Set satu partisi yang menjamin linearizability memakai protokol konsensus Paxos; SERIAL = tingkat konsistensi baca yang memaksa fase Paxos agar melihat nilai komitmen terbaru.</p>
<h4>Rumus &amp; prosedur</h4><p>Aturan isolasi LWT: seluruh mutasi pada baris/kolom yang dijaga LWT wajib memakai `IF` atau `CL=SERIAL`; menulis ke baris sama dengan `INSERT` reguler (`CL=QUORUM`) dapat melewati antrean Paxos dan merusak linearizability.</p>
<h4>Contoh &amp; latihan</h4><p>Kasus: Pendaftaran akun unik memakai `INSERT INTO users_by_email (email, user_id) VALUES (?, ?) IF NOT EXISTS;` dengan hasil kolom `[applied] = True/False`. Jika dua pengguna mendaftar email identik pada milidetik sama, tepat satu yang mendapat `[applied] = True`. Uji pemahaman: Apa tingkat konsistensi baca yang harus dipakai jika aplikasi ingin memastikan `SELECT` selalu melihat hasil LWT terbaru? -> `SERIAL` atau `LOCAL_SERIAL`).</p>
<h4>Batas Cakupan</h4><p>Cakupan: LWT satu-partisi; transaksi multi-partisi Accord dibahas di Subbab D.</p>
<h4>Keterkaitan</h4><p>Melengkapi spektrum konsistensi dari Bab 2 menuju jaminan CP selektif.</p>
<h4>Kesalahan umum</h4><p>Melakukan `SELECT` biasa dengan `CL=ONE` setelah menulis dengan `LWT` lalu bingung mengapa nilai baru belum terlihat.</p>
  <p><strong>Sumber:</strong> Apache Cassandra Docs (2024): Lightweight Transactions (LWT) and Linearizability.</p>
</details>
<details>
<summary><h3>B. Protokol Paxos 4-Fase dan Biaya Latensi Round-Trip</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu menelusuri keempat fase eksekusi Paxos pada Cassandra 3.x/4.0 serta menghitung dampak latensinya atas throughput klaster.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Fase 1: Prepare / Promise (mendapatkan ballot timeuuid terbaru dan status proposal sebelumnya)</li>
<li>Fase 2: Propose / Accept (mengajukan nilai baru jika kondisi `IF` terpenuhi)</li>
<li>Fase 3 &amp; 4: Commit / Acknowledge dan pembersihan status Paxos di `system.paxos`</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Ballot = pengenal proposal unik berbasis TimeUUID; `system.paxos` = tabel sistem lokal per node yang menyimpan status proposal Paxos yang sedang berjalan.</p>
<h4>Rumus &amp; prosedur</h4><p>Biaya jaringan LWT Paxos v1: 4 kali round-trip (Prepare, Read/Check, Propose, Commit) antar-koordinator dan replika kuorum (SERIAL), hingga latensinya sekitar 3x-4x lebih lambat dari tulis `QUORUM` biasa.</p>
<h4>Contoh &amp; latihan</h4><p>Kasus: Jika RTT antar-AZ adalah 1,5 ms, tulis `LOCAL_QUORUM` biasa selesai dalam ~2 ms, sedangkan LWT Paxos v1 pada kunci sama butuh ~8-10 ms dan rentan atas `WriteTimeout` jika terjadi kontensi tinggi (dua klien merebut kunci sama bersamaan). Uji pemahaman: Mengapa LWT berkinerja buruk jika ratusan klien secara serentak memperebutkan satu kunci `counter` sama? -> Karena kontensi ballot memicu banyak proposal saling membatalkan dan mengulang fase Prepare).</p>
<h4>Batas Cakupan</h4><p>Cakupan: Paxos v1; peningkatan di Paxos v2 dibahas di Subbab C.</p>
<h4>Keterkaitan</h4><p>Menghubungkan teori sistem terdistribusi (Lamport) dengan implementasi praktis Cassandra.</p>
<h4>Kesalahan umum</h4><p>Memakai LWT di setiap operasi tulis rutin (misal log IoT) hingga throughput klaster jatuh 75%.</p>
  <p><strong>Sumber:</strong> Lamport, L. (2001). Paxos Made Simple. ACM SIGACT News, 32(4), 18-25; Carpenter &amp; Hewitt (2022), Cassandra: The Definitive Guide (3rd ed.).</p>
</details>
<details>
<summary><h3>C. Optimasi Paxos v2 di Cassandra 4.1+ dan Performa LWT Modern</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu memakai Paxos v2 (`paxos_variant: v2`) pada Cassandra 4.1 dan 5.0 untuk memangkas round-trip serta mengatasi kontensi ballot.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Pengurangan dari 4 round-trip menjadi 2 round-trip (atau 1 RTT pada kasus tertentu) di Paxos v2</li>
<li>Pemangkasan overhead tabel `system.paxos` dan jaminan kebenaran yang diuji dengan Jepsen/Harry</li>
<li>Cara mengaktifkan `paxos_variant: v2` secara aman di `cassandra.yaml`</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Paxos v2 (CEP-14) = implementasi ulang mesin konsensus LWT di Cassandra 4.1+ yang menggabungkan fase read-before-write dan menghilangkan round-trip berlebih.</p>
<h4>Rumus &amp; prosedur</h4><p>Pada kondisi tanpa kontensi, Paxos v2 memangkas latensi LWT hingga ~50% dibanding Paxos v1 serta menyelesaikan `SERIAL` reads dalam 1 round-trip penuh pada keadaan stabil.</p>
<h4>Contoh &amp; latihan</h4><p>Kasus: Sistem reservasi tiket pada Cassandra 5.0 mengaktifkan `paxos_variant: v2`, memangkas latensi rata-rata pemesanan kursi (`UPDATE ... IF status = 'AVAILABLE'`) dari 12 ms menjadi 5,5 ms sekaligus menaikkan kapasitas CAS per partisi hingga 2x lipat. Uji pemahaman: Apakah perubahan `paxos_variant` dari `v1` ke `v2` perlu perubahan kode CQL di aplikasi? -> Tidak, antarmuka CQL `IF` dan `SERIAL` tetap identik).</p>
<h4>Batas Cakupan</h4><p>Cakupan: Paxos v2 di Cassandra 4.1+/5.0; bukan protokol Raft.</p>
<h4>Keterkaitan</h4><p>Melanjutkan Subbab B dan menjadi standar produksi LWT modern.</p>
<h4>Kesalahan umum</h4><p>Mengaktifkan `paxos_variant: v2` di tengah rolling upgrade ketika masih ada node versi 4.0 di klaster.</p>
  <p><strong>Sumber:</strong> Apache Cassandra Docs (2024): Paxos v2 (CEP-14) and Linearizable Transactions.</p>
</details>
<details>
<summary><h3>D. Protokol Accord (CEP-15): Menuju Transaksi ACID Multi-Partisi</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu menguasai arsitektur dasar protokol konsensus Accord dan bagaimana ia melampaui batas satu-partisi milik LWT klasik.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Keterbatasan historis Cassandra: tidak ada transaksi lintas banyak partisi atau banyak tabel</li>
<li>Cara kerja Accord: konsensus tanpa leader berbasis grafik ketergantungan (dependency graph) dalam 1 RTT</li>
<li>Posisi roadmap Accord (CEP-15) sebagai fondasi transaksi ACID terdistribusi di evolusi Cassandra modern</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Accord (CEP-15) = protokol konsensus general-purpose tanpa leader (terinspirasi EPaxos) yang mendukung transaksi baca-tulis atomik dan strict serializability lintas banyak partisi dan tabel.</p>
<h4>Rumus &amp; prosedur</h4><p>Perbandingan target RTT: Paxos klasik = 2-4 RTT per partisi tunggal; Accord pada jalur cepat (fast path tanpa konflik) = 1 RTT lintas banyak partisi sekaligus.</p>
<h4>Contoh &amp; latihan</h4><p>Kasus: Operasi transfer dana antara rekening `A` (partisi di node 1) dan rekening `B` (partisi di node 4) secara tradisional harus diselesaikan di level aplikasi atau memakai Saga. Dengan transaksi Accord (`BEGIN TRANSACTION ... COMMIT TRANSACTION`), kedua pembaruan dieksekusi secara atomik dan strictly serializable. Uji pemahaman: Apa perbedaan cakupan utama antara LWT Paxos dan Accord? -> LWT Paxos terbatas pada satu partition key saja, sedangkan Accord mendukung multi-partisi dan multi-tabel).</p>
<h4>Batas Cakupan</h4><p>Cakupan: konsep arsitektur Accord (CEP-15) sesuai dokumentasi resmi dan status pengembangannya; bukan detail implementasi kode internal Java.</p>
<h4>Keterkaitan</h4><p>Menghubungkan posisi Cassandra pada spektrum CAP/PACELC (Bab 2) dengan arah masa depan di Bab 19F.</p>
<h4>Kesalahan umum</h4><p>Mengasumsikan fitur multi-partition ACID Accord sudah aktif secara default di Cassandra 4.x/5.0 tanpa memeriksa versi rilis dan konfigurasi CEP-15.</p>
  <p><strong>Sumber:</strong> Apache Cassandra Enhancement Proposals. (2024). CEP-15: General Purpose Transactions (Accord).</p>
</details>
<details>
<summary><h3>E. Kapan Memakai LWT vs Merancang Ulang Model Data agar Cukup Kuorum</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu mengevaluasi apakah suatu kebutuhan bisnis benar-benar perlu LWT atau dapat diselesaikan lebih cepat melalui pemodelan data idempoten.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Mengidentifikasi operasi yang mutlak butuh CAS (registrasi unik, alokasi inventori, state machine kritis)</li>
<li>Pola alternatif tanpa LWT: penggunaan UUID/TIMEUUID unik agar operasi bersifat append-only idempoten</li>
<li>Menghitung anggaran kapasitas node ketika sebagian kueri memakai LWT</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Idempotensi = sifat operasi yang membuat keadaan akhir identik meski dijalankan berkali-kali; State-machine guard = validasi transisi status di sisi basis data.</p>
<h4>Rumus &amp; prosedur</h4><p>Rasio kapasitas kasar: 1 transaksi LWT membebani CPU dan I/O koordinator/replika setara dengan ~3-4 operasi tulis `QUORUM` biasa.</p>
<h4>Contoh &amp; latihan</h4><p>Kasus: Aplikasi e-commerce memisahkan alur: pembuatan ID keranjang dan pencatatan log klik memakai `INSERT` biasa ber-`TIMEUUID` (100% kuorum cepat), sedangkan pemotongan kuota voucher terbatas (`remaining_quota &gt; 0`) memakai LWT Paxos v2. Uji pemahaman: Apakah pengecekan duplikasi pesan Kafka consumer cukup memakai `INSERT` idempoten dengan `message_id` sebagai Primary Key, atau butuh `IF NOT EXISTS`? -> Jika efek sampingnya cukup menyimpan baris sama, `INSERT` biasa sudah idempoten tanpa perlu LWT).</p>
<h4>Batas Cakupan</h4><p>Fokus: keputusan desain aplikasi di Cassandra.</p>
<h4>Keterkaitan</h4><p>Menutup pembahasan konsistensi dan transaksi sebelum masuk ke infrastruktur dan operasional (Bab 16-18).</p>
<h4>Kesalahan umum</h4><p>Membungkus setiap operasi CRUD di aplikasi dengan `IF EXISTS` / `IF NOT EXISTS` demi rasa aman semu ala RDBMS.</p>
  <p><strong>Sumber:</strong> Carpenter, J., &amp; Hewitt, E. (2022). Cassandra: The Definitive Guide (3rd ed., Bab 9).</p>
</details>
</details>

<details>
<summary><h2>Bab 16: Penyebaran Klaster, Manajemen Memori JVM, dan Penyetelan Performa</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas perencanaan perangkat keras produksi, pemilihan Garbage Collector JVM modern (G1GC vs ZGC), pembagian RAM untuk Heap dan OS Page Cache, serta benchmarking memakai cassandra-stress dan NoSQLBench.</p>
<details>
<summary><h3>A. Spesifikasi Perangkat Keras: NVMe SSD, IOPS, dan Isolasi CommitLog</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu menentukan rasio CPU, RAM, penyimpanan NVMe, dan jaringan untuk node Cassandra produksi tanpa bottleneck.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Keunggulan NVMe SSD (antrean paralel tinggi) dibanding SATA SSD dan HDD</li>
<li>Isolasi direktori `commitlog_directory` dan `data_file_directories`</li>
<li>Batas aman kapasitas data per node (~1-3 TB NVMe untuk waktu recovery &amp; repair cepat)</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Data density = jumlah data terkompresi yang disimpan per node fisik; IOPS = Input/Output Operations Per Second; XFS/ext4 = sistem berkas Linux standar produksi.</p>
<h4>Rumus &amp; prosedur</h4><p>Aturan kepadatan produksi: batasi &lt;= 2-3 TB data per node pada NVMe agar proses bootstrap, penggantian node, dan `nodetool repair` selesai dalam hitungan jam, bukan hari.</p>
<h4>Contoh &amp; latihan</h4><p>Kasus: Klaster menyimpan 18 TB data fisik (termasuk RF=3). Memilih 9 node NVMe (2 TB/node) jauh lebih tangguh saat recovery dibanding 3 node besar (6 TB/node). Uji pemahaman: Mengapa menonaktifkan Linux `swap` (`swapoff -a`) wajib pada server Cassandra? -> Karena swapping memori JVM ke disk memicu jeda GC ekstrem dan memicu deteksi kegagalan Gossip palsu).</p>
<h4>Batas Cakupan</h4><p>Cakupan: infrastruktur node Cassandra; konfigurasi cloud Snitch dibahas di Bab 5C.</p>
<h4>Keterkaitan</h4><p>Dasar alokasi memori di Subbab B-C dan prosedur operasi node di Bab 17.</p>
<h4>Kesalahan umum</h4><p>Mengisi satu node dengan 10 TB HDD lalu terkejut ketika penggantian 1 node rusak butuh waktu streaming 4 hari.</p>
  <p><strong>Sumber:</strong> Apache Cassandra Docs (2024): Hardware Choices and OS Tuning for Production.</p>
</details>
<details>
<summary><h3>B. Pemilihan Garbage Collector JVM: G1GC vs ZGC/Shenandoah</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu memilih dan menyetel Garbage Collector pada Java 11/17 guna menekan stop-the-world pause di bawah batas timeout Gossip dan SLA.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Mengapa CMS (Concurrent Mark Sweep) sudah dihapus pada Java modern dan Cassandra 5.0</li>
<li>Penyetelan G1GC (`-XX:+UseG1GC`, `MaxGCPauseMillis`) untuk heap 16-31 GB</li>
<li>Dukungan ZGC (`-XX:+UseZGC`) dan Shenandoah di Cassandra 5.0 pada Java 17 untuk jeda &lt; 1 ms</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>STW (Stop-The-World) = jeda eksekusi aplikasi saat JVM membersihkan objek mati; ZGC = Garbage Collector rendah latensi berskala terabita dengan jeda sub-milidetik.</p>
<h4>Rumus &amp; prosedur</h4><p>Batas heap aman pada G1GC: &lt;= 31 GB (menjaga Compressed Oops tetap aktif pada arsitektur 64-bit dan membatasi durasi pause).</p>
<h4>Contoh &amp; latihan</h4><p>Kasus: Klaster pada Cassandra 5.0 + Java 17 beralih dari G1GC (heap 24 GB, p99.9 pause 180 ms) ke Generational ZGC, memangkas jeda GC maksimum ke &lt; 1,5 ms hingga lonjakan tail latency saat flush Memtable hilang. Uji pemahaman: Mengapa menyetel heap JVM menjadi 64 GB dengan G1GC pada mesin 128 GB RAM tidak disarankan? -> Kehilangan Compressed Oops memboroskan memori pointer dan berisiko memicu STW Full GC berdurasi puluhan detik).</p>
<h4>Batas Cakupan</h4><p>Cakupan: penyetelan JVM untuk Cassandra 4.x/5.0; analisis heap dump mendalam di luar bab ini.</p>
<h4>Keterkaitan</h4><p>Menentukan distribusi RAM di Subbab C dan stabilitas Read/Write Path (Bab 9-10).</p>
<h4>Kesalahan umum</h4><p>Menyalin flag JVM `-XX:+UseConcMarkSweepGC` dari tutorial lama ke Cassandra 5.0/Java 17 hingga proses node gagal start.</p>
  <p><strong>Sumber:</strong> Apache Cassandra Docs (2024): JVM Garbage Collection Tuning (G1GC &amp; ZGC).</p>
</details>
<details>
<summary><h3>C. Alokasi Heap JVM vs OS Page Cache untuk SSTable</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu membagi total RAM server secara optimal antara JVM Heap, memori off-heap Memtable/Bloom Filter, dan OS Page Cache.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Rumus pembagian RAM untuk server 32 GB, 64 GB, dan 128 GB</li>
<li>Peran vital OS Page Cache dalam mempercepat pembacaan SSTable tanpa membebani GC</li>
<li>Konfigurasi `memtable_allocation_type: offheap_objects`</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Heap = memori terkelola GC JVM; Off-heap = memori native di luar kendali GC (tempat Bloom Filter, Compression Offset Map, dan off-heap Memtable); Page Cache = sisa RAM bebas yang dipakai kernel Linux untuk caching berkas disk.</p>
<h4>Rumus &amp; prosedur</h4><p>Pembagian standar pada mesin 64 GB RAM: 16-24 GB untuk JVM Heap, ~4-8 GB untuk off-heap native/OS, dan sisanya (~32-44 GB) dibiarkan bebas sebagai OS Page Cache.</p>
<h4>Contoh &amp; latihan</h4><p>Kasus: Mesin 64 GB awalnya diset 48 GB Heap, menyisakan hanya 12 GB untuk OS Page Cache. Menurunkan Heap ke 20 GB membebaskan 40 GB untuk Page Cache, menaikkan cache hit SSTable dan memangkas p99 baca dari 19 ms ke 4 ms. Uji pemahaman: Komponen SSTable apa saja yang tinggal di memori off-heap, bukan di JVM Heap? -> Bloom Filter, Compression metadata, Chunk Cache, dan off-heap Memtable).</p>
<h4>Batas Cakupan</h4><p>Cakupan: manajemen RAM per node; cache logis Key/Row dibahas di Bab 10C.</p>
<h4>Keterkaitan</h4><p>Menghubungkan ukuran Bloom Filter (Bab 10B) dengan ketersediaan RAM server.</p>
<h4>Kesalahan umum</h4><p>Memberikan &gt; 50% RAM mesin ke JVM Heap dengan asumsi makin besar heap makin cepat database.</p>
  <p><strong>Sumber:</strong> Carpenter, J., &amp; Hewitt, E. (2022). Cassandra: The Definitive Guide (3rd ed., Bab 11).</p>
</details>
<details>
<summary><h3>D. Benchmarking Beban Kerja Menggunakan cassandra-stress dan NoSQLBench</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu merancang uji beban sintetis dan realistis sebelum masuk produksi guna menemukan titik jenuh I/O, CPU, dan jaringan.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Uji cepat bawaan memakai `cassandra-stress` (write, read, mixed, dan profil YAML skema kustom)</li>
<li>Pengujian realistis skala penuh dengan NoSQLBench (distribusi Zipfian, laju konstan tanpa coordinated omission)</li>
<li>Mengukur kurva throughput vs latensi p99 dan memantau kejenuhan disk NVMe</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Coordinated Omission = bias benchmark di mana alat uji melambatkan laju pengiriman saat server lambat hingga menyembunyikan lonjakan latensi asli; Zipfian = distribusi akses di mana sebagian kecil kunci diakses jauh lebih sering.</p>
<h4>Rumus &amp; prosedur</h4><p>Perintah uji dasar: `cassandra-stress user profile=./skema.yaml ops\(insert=3,read1=1\) n=1000000 -rate threads=64 -node 10.0.1.11`.</p>
<h4>Contoh &amp; latihan</h4><p>Kasus: Tim menjalankan uji beban NoSQLBench pada klaster 6 node dengan target 40.000 ops/detik. Pada 55.000 ops/detik, p99 tulis melonjak dari 3 ms menjadi 45 ms akibat antrean compaction menjenuhkan disk, menetapkan batas aman kapasitas di 40.000 ops/detik. Uji pemahaman: Mengapa memakai profil `cassandra-stress` default (`keyspace1.standard1`) saja tidak cukup untuk memvalidasi skema aplikasi nyata? -> Karena ukuran partisi, panjang baris, dan distribusi akses aplikasi nyata berbeda jauh dari kunci acak standar).</p>
<h4>Batas Cakupan</h4><p>Cakupan: alat benchmarking utama Cassandra; bukan pengujian aplikasi web end-to-end.</p>
<h4>Keterkaitan</h4><p>Memvalidasi hasil desain skema (Bab 6-7) dan pilihan compaction (Bab 11).</p>
<h4>Kesalahan umum</h4><p>Menguji hanya pada 1 node lokal dengan 10.000 baris yang semua muat di Memtable/Page Cache lalu mengklaim klaster mampu melayani jutaan QPS.</p>
  <p><strong>Sumber:</strong> Apache Cassandra Docs (2024): Benchmarking with cassandra-stress and NoSQLBench.</p>
</details>
<details>
<summary><h3>E. Penyetelan Parameter Kritis cassandra.yaml untuk Produksi</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu mengaudit dan menyesuaikan parameter inti di `cassandra.yaml` meliputi konkurensi, timeout, guardrail, dan kompresi.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Penyetelan `concurrent_reads` (16 * jumlah disk atau 32-64 di NVMe) dan `concurrent_writes` (8 * core CPU)</li>
<li>Konfigurasi `native_transport_max_threads` dan batasan guardrail Cassandra 4.1+/5.0 (`partition_size_warn_threshold`)</li>
<li>Timeout kueri: `read_request_timeout`, `write_request_timeout`, dan `range_request_timeout`</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Guardrails = batas pengaman konfigurasi di Cassandra 4.1+/5.0 yang memberi peringatan atau menolak skema/kueri berisiko (misal terlalu banyak tabel, ukuran partisi berlebih, atau terlalu banyak indeks SAI).</p>
<h4>Rumus &amp; prosedur</h4><p>Audit cepat `cassandra.yaml`: pastikan `authenticator: PasswordAuthenticator`, `authorizer: CassandraAuthorizer`, `concurrent_writes` selaras CPU, dan aktifkan `partition_size_warn_threshold: 100MiB`.</p>
<h4>Contoh &amp; latihan</h4><p>Kasus: Mengaktifkan guardrail `tables_warn_threshold: 100` dan `partition_size_warn_threshold: 100MiB` langsung mengirim peringatan ke log aplikasi setiap kali pengembang membuat partisi gemuk di staging. Uji pemahaman: Apa perbedaan tujuan `concurrent_reads` dan `concurrent_writes`? -> `concurrent_reads` membatasi thread pembacaan disk SSTable, sedangkan `concurrent_writes` membatasi thread penulisan ke Memtable yang bersaing di CPU).</p>
<h4>Batas Cakupan</h4><p>Cakupan: parameter kinerja dan guardrail di `cassandra.yaml`; parameter keamanan TLS/audit dibahas di Bab 18.</p>
<h4>Keterkaitan</h4><p>Menghubungkan seluruh teori mesin penyimpanan (Bab 9-12) menjadi konfigurasi nyata.</p>
<h4>Kesalahan umum</h4><p>Membiarkan `cassandra.yaml` tetap pada pengaturan default pengembangan saat menjalankan klaster produksi berskala besar.</p>
  <p><strong>Sumber:</strong> Apache Cassandra Docs (2024): Configuration Reference (cassandra.yaml &amp; Guardrails).</p>
</details>
</details>

<details>
<summary><h2>Bab 17: Operasional Harian, nodetool, Backup, dan Pemulihan Bencana</h2></summary>
<p><strong>Catatan:</strong> Bab ini membekali operator klaster dengan prosedur praktis harian memakai nodetool, ekspansi dan penggantian node tanpa downtime, pencadangan berbasis snapshot, serta strategi upgrade bergulir.</p>
<details>
<summary><h3>A. Diagnostik Kesehatan Klaster: status, tpstats, tablestats, dan tablehistograms</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu membaca metrik kunci dari perintah `nodetool` untuk mendeteksi bottleneck thread pool, partisi besar, atau tombstone menumpuk.</p>
<h4>Poin bahasan</h4>
<ul>
<li>`nodetool status` dan `nodetool info` untuk memantau status ring, load disk, dan uptime</li>
<li>`nodetool tpstats` untuk mendeteksi antrean `Pending` atau `Blocked` pada Stage (MutationStage, ReadStage)</li>
<li>`nodetool tablestats` dan `nodetool tablehistograms` untuk membaca p99 latensi, ukuran partisi, dan SSTables per read</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Thread Pool (`tpstats`) = kumpulan thread terpisah per tahap eksekusi (SEDA architecture); `All time blocked` = jumlah tugas yang tertahan karena antrean thread pool penuh.</p>
<h4>Rumus &amp; prosedur</h4><p>Daftar periksa diagnostik 3 perintah: (1) `nodetool status` (semua UN?), (2) `nodetool tpstats` (ada `Dropped` atau `Pending` tinggi?), (3) `nodetool tablehistograms ks tbl` (p99 `SSTables` &lt; 8 &amp; `Max Partition Size` &lt; 100 MB?).</p>
<h4>Contoh &amp; latihan</h4><p>Kasus: Latensi aplikasi naik mendadak. `nodetool tpstats` memperlihatkan `MutationStage Pending = 14.000` dan `Dropped = 850`, menandakan disk node tidak mampu mengimbangi laju tulis atau compaction. Uji pemahaman: Apa yang ditunjukkan oleh baris `Tombstones` dan `Live cells` pada `nodetool tablehistograms`? -> Distribusi persentil jumlah tombstone dan sel hidup yang dipindai per kueri baca).</p>
<h4>Batas Cakupan</h4><p>Cakupan: utilitas CLI `nodetool`; integrasi dashboard Prometheus/Grafana JMX dibahas ringkas di Bab 19.</p>
<h4>Keterkaitan</h4><p>Menjadi alat ukur langsung untuk gejala yang dibahas di Bab 10, 11, dan 12.</p>
<h4>Kesalahan umum</h4><p>Menghiraukan angka `Dropped` pada `nodetool tpstats` karena kueri masih sesekali berhasil.</p>
  <p><strong>Sumber:</strong> Apache Cassandra Docs (2024): Nodetool Operational Commands Reference.</p>
</details>
<details>
<summary><h3>B. Penambahan Node (Bootstrap) dan Penggantian Node Rusak (replace_address)</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu menambah kapasitas klaster dengan aman dan mengganti node yang mengalami kegagalan perangkat keras permanen tanpa kehilangan data.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Prosedur bootstrap node baru dengan konfigurasi `auto_bootstrap: true` (default)</li>
<li>Mengganti node mati memakai flag JVM `-Dcassandra.replace_address_first_boot=&lt;IP_LAMA&gt;`</li>
<li>Verifikasi status streaming memakai `nodetool netstats`</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Bootstrap = inisialisasi node baru agar menerima aliran data rentang tokennya dari replika lain sebelum berstatus UN; `replace_address_first_boot` = opsi startup untuk mengambil alih tepat posisi token node yang mati permanen.</p>
<h4>Rumus &amp; prosedur</h4><p>Urutan ganti node mati permanen: (1) Pastikan node lama benar-benar mati, (2) Siapkan node baru dengan IP berbeda &amp; konfigurasi DC/rack sama, (3) Tambahkan `-Dcassandra.replace_address_first_boot=&lt;IP_LAMA&gt;` pada `jvm.options`, (4) Start Cassandra dan pantau `nodetool netstats`, (5) Hapus flag setelah sukses.</p>
<h4>Contoh &amp; latihan</h4><p>Kasus: Disk NVMe node `10.0.1.14` rusak total. Operator menyiapkan server baru `10.0.1.24` dengan flag `replace_address_first_boot=10.0.1.14`. Dalam 90 menit, klaster menyalin seluruh rentang tokennya dari 2 replika lain dan ring kembali sehat. Uji pemahaman: Mengapa flag `replace_address_first_boot` hanya boleh dipakai saat boot pertama kali? -> Karena setelah masuk ring, restart berikutnya cukup berjalan normal sebagai anggota tetap; membiarkan flag aktif tidak lagi relevan).</p>
<h4>Batas Cakupan</h4><p>Cakupan: ekspansi dan penggantian node; penghapusan node dibahas di Subbab C.</p>
<h4>Keterkaitan</h4><p>Melengkapi konsep token ring dan VNodes di Bab 4.</p>
<h4>Kesalahan umum</h4><p>Memulai node baru pengganti node mati tanpa `replace_address_first_boot` dan tanpa `auto_bootstrap`, hingga node baru masuk kosong dan mengembalikan hasil kosong pada kueri.</p>
  <p><strong>Sumber:</strong> Carpenter, J., &amp; Hewitt, E. (2022). Cassandra: The Definitive Guide (3rd ed., Bab 12).</p>
</details>
<details>
<summary><h3>C. Prosedur Decommission dan Removenode Tanpa Kehilangan Data</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu mengecilkan klaster secara teratur melalui `decommission` maupun membersihkan anggota ring yang mati permanen lewat `removenode`.</p>
<h4>Poin bahasan</h4>
<ul>
<li>`nodetool decommission` pada node hidup agar ia mengalirkan datanya ke tetangga sebelum keluar</li>
<li>`nodetool removenode &lt;Host_ID&gt;` dari node lain ketika node target sudah mati permanen dan tidak diganti</li>
<li>`nodetool assassinate` sebagai jalan terakhir darurat jika gossip tersangkut</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Decommission = pelepasan node hidup secara terkontrol (stream data keluar terlebih dahulu); Removenode = penghapusan metadata node mati dari ring hingga replika lain membangun ulang salinan RF.</p>
<h4>Rumus &amp; prosedur</h4><p>Urutan mengecilkan klaster dari 6 ke 5 node: jalankan `nodetool decommission` pada 1 node, tunggu proses selesai (status `UL` lalu menghilang dari `nodetool status`), baru matikan proses Cassandra.</p>
<h4>Contoh &amp; latihan</h4><p>Kasus: Setelah lonjakan trafik musiman usai, klaster dikecilkan dengan menjalankan `nodetool decommission` satu per satu. Node yang dilepas memindahkan seluruh partisi miliknya ke pemilik token baru sebelum dimatikan, menjaga RF=3 tetap utuh. Uji pemahaman: Kapan `nodetool removenode` dipakai alih-alih `decommission`? -> Saat node target sudah rusak total/tidak bisa dinyalakan hingga tidak bisa men-stream datanya sendiri).</p>
<h4>Batas Cakupan</h4><p>Cakupan: pelepasan node; pemulihan via `replace_address` ada di Subbab B.</p>
<h4>Keterkaitan</h4><p>Menjaga integritas RF (Bab 5A) dan keseimbangan token (Bab 4E).</p>
<h4>Kesalahan umum</h4><p>Langsung mematikan VM dan memanggil `nodetool assassinate` padahal node masih hidup atau `removenode` masih bisa berjalan normal.</p>
  <p><strong>Sumber:</strong> Apache Cassandra Docs (2024): Removing and Decommissioning Nodes.</p>
</details>
<details>
<summary><h3>D. Strategi Backup Berbasis Snapshot, Incremental Backup, dan sstableloader</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu merancang pencadangan klaster terdistribusi memakai hard-link snapshot tanpa jeda layanan serta memulihkannya ke klaster baru.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Cara kerja `nodetool snapshot` membuat hard link SSTable secara instan (0 byte ruang tambahan awal)</li>
<li>Kombinasi snapshot berkala + `incremental_backups: true` dan ekspor ke Object Storage (S3/GCS)</li>
<li>Pemulihan lintas topologi klaster berbeda memakai `sstableloader`</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Snapshot = kumpulan hard link ke SSTable yang aktif pada suatu titik waktu; Incremental backup = penyalinan hard link otomatis setiap kali Memtable baru di-flush ke disk; `sstableloader` = utilitas streaming SSTable ke klaster dengan jumlah node/token berbeda.</p>
<h4>Rumus &amp; prosedur</h4><p>Prosedur backup aman: (1) Ekspor skema (`cqlsh -e 'DESCRIBE SCHEMA'`), (2) Jalankan `nodetool snapshot -t backup_harian` serentak di seluruh node, (3) Unggah berkas snapshot ke S3/GCS, (4) Bersihkan snapshot lokal via `nodetool clearsnapshot -t backup_harian`.</p>
<h4>Contoh &amp; latihan</h4><p>Kasus: Karena ukuran SSTable tidak berubah (immutabel), `nodetool snapshot` pada node berkapasitas 1,5 TB selesai dalam &lt; 2 detik tanpa membebani CPU. Saat dipulihkan ke klaster staging berukuran lebih kecil (3 node vs 6 node), `sstableloader` membaca berkas snapshot dan merutekan ulang partisi sesuai ring tujuan. Uji pemahaman: Mengapa hard-link snapshot pada akhirnya tetap memakan ruang disk seiring waktu? -> Karena ketika SSTable asli dihapus oleh compaction, blok disknya tetap tertahan oleh hard link di folder snapshot hingga `clearsnapshot` dijalankan).</p>
<h4>Batas Cakupan</h4><p>Cakupan: backup bawaan Cassandra; orkestrasi pihak ketiga seperti Medusa atau Velero hanya disebut sebagai opsi.</p>
<h4>Keterkaitan</h4><p>Berhubungan dengan `auto_snapshot` pada `TRUNCATE`/`DROP` di Bab 12E.</p>
<h4>Kesalahan umum</h4><p>Lupa menjalankan `nodetool clearsnapshot` setelah unggah ke S3 hingga disk penuh oleh SSTable tua hasil compaction yang tertahan hard link.</p>
  <p><strong>Sumber:</strong> Apache Cassandra Docs (2024): Backup and Restore Procedures.</p>
</details>
<details>
<summary><h3>E. Upgrade Rolling Tanpa Downtime Antar Versi Minor dan Mayor</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu merencanakan dan mengeksekusi rolling upgrade klaster dari Cassandra 4.x ke 5.0 tanpa menghentikan trafik aplikasi.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Prasyarat sebelum upgrade: seluruh node `UN`, bebas schema disagreement, backup snapshot, dan `nodetool drain`</li>
<li>Larangan menjalankan `nodetool repair` atau DDL selama klaster berada dalam versi campuran (mixed-version)</li>
<li>Tahap pasca-upgrade: menjalankan `nodetool upgradesstables` (bila lintas format mayor)</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Rolling Upgrade = pembaruan perangkat lunak Cassandra satu node demi satu node sementara klaster tetap melayani kueri; `nodetool drain` = flush seluruh Memtable ke SSTable dan menghentikan koneksi masuk sebelum shutdown bersih.</p>
<h4>Rumus &amp; prosedur</h4><p>Urutan upgrade per node: `nodetool drain` -&gt; hentikan layanan Cassandra -&gt; pasang paket versi baru &amp; sesuaikan `cassandra.yaml` -&gt; nyalakan layanan -&gt; verifikasi log &amp; `nodetool status` UN -&gt; lanjut ke node berikutnya.</p>
<h4>Contoh &amp; latihan</h4><p>Kasus: Tim meng-upgrade klaster 9 node dari Cassandra 4.1 ke 5.0. Selama 3 jam jendela upgrade, seluruh DDL dan repair ditunda. Setelah seluruh 9 node berstatus UN di 5.0, barulah `nodetool upgradesstables` dijalankan bertahap dan fitur BTI/SAI diaktifkan. Uji pemahaman: Mengapa `nodetool drain` penting dilakukan sebelum mematikan proses Cassandra saat upgrade? -> Agar seluruh Memtable di-flush menjadi SSTable dan segmen CommitLog dikosongkan hingga startup versi baru tidak perlu memutar ulang CommitLog lama).</p>
<h4>Batas Cakupan</h4><p>Cakupan: upgrade standar Cassandra 4.x -&gt; 5.0.</p>
<h4>Keterkaitan</h4><p>Menjaga kompatibilitas format SSTable `nb`/`oa` -&gt; `bti` (Bab 9E) dan Paxos v2 (Bab 15C).</p>
<h4>Kesalahan umum</h4><p>Mengubah skema tabel (`ALTER TABLE`) di tengah-tengah klaster berstatus versi campuran (sebagian 4.1, sebagian 5.0).</p>
  <p><strong>Sumber:</strong> Apache Cassandra Docs (2024): Upgrading Apache Cassandra Clusters.</p>
</details>
</details>

<details>
<summary><h2>Bab 18: Keamanan Klaster, Tata Kelola Data, dan Kepatuhan Regulasi</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan lapisan pertahanan keamanan pada Cassandra produksi, mencakup enkripsi lalu lintas TLS, RBAC, audit logging, pemenuhan hak penghapusan data regulasi seperti UU PDP Indonesia, serta isolasi jaringan.</p>
<details>
<summary><h3>A. Enkripsi In-Transit: TLS Client-to-Node dan Internode</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu mengamankan seluruh komunikasi jaringan memakai TLS 1.2/1.3 baik antara klien-koordinator maupun antar-node klaster.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Konfigurasi `client_encryption_options` (port 9042) dan `server_encryption_options` (port 7000/7001)</li>
<li>Manajemen sertifikat PKI, keystore/truststore (PKCS12/JKS), dan mutual TLS (mTLS)</li>
<li>Dampak latensi enkripsi TLS (~5-10% CPU) dan akselerasi AES-NI</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Client-to-Node TLS = enkripsi koneksi driver CQL; Internode TLS = enkripsi streaming SSTable, Gossip, dan replikasi antar-node; mTLS = autentikasi sertifikat dua arah.</p>
<h4>Rumus &amp; prosedur</h4><p>Migrasi aman ke TLS di produksi: set `optional: true` sementara pada `client_encryption_options` agar klien lama dan baru tetap terhubung, lalu ubah ke `enabled: true, optional: false` setelah seluruh aplikasi bermigrasi.</p>
<h4>Contoh &amp; latihan</h4><p>Kasus: Klaster fintech mengaktifkan `internode_encryption: all` dengan mTLS memakai OpenSSL/Netty native agar lalu lintas replikasi lintas-AZ terenkripsi penuh tanpa kebocoran data nasabah. Uji pemahaman: Port berapa saja yang harus dilindungi saat mengaktifkan TLS antar-node di Cassandra? -> Port 7001 untuk SSL storage communication, menggantikan atau melengkapi port 7000 non-TLS).</p>
<h4>Batas Cakupan</h4><p>Cakupan: enkripsi jaringan; enkripsi disk/at-rest dibahas di Subbab D.</p>
<h4>Keterkaitan</h4><p>Prasyarat keamanan infrastruktur sebelum membuka klaster ke aplikasi di Subbab B-E.</p>
<h4>Kesalahan umum</h4><p>Memakai sertifikat self-signed tanpa rotasi berkala hingga klaster mendadak putus komunikasi antar-node saat sertifikat kedaluwarsa.</p>
  <p><strong>Sumber:</strong> Apache Cassandra Docs (2024): Configuring TLS Encryption for Client and Internode.</p>
</details>
<details>
<summary><h3>B. Autentikasi PasswordAuthenticator dan Otorisasi RBAC</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu menerapkan kontrol akses berbasis peran (Role-Based Access Control) serta mengamankan keyspace sistem autentikasi.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Mengganti `AllowAllAuthenticator` default dengan `PasswordAuthenticator` dan `CassandraAuthorizer`</li>
<li>Menaikkan Replication Factor keyspace `system_auth` dari default 1 menjadi RF=3 per DC</li>
<li>Prinsip least privilege: membuat role aplikasi terpisah dari superuser dengan `GRANT`/`REVOKE`</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>RBAC = Role-Based Access Control; `system_auth` = keyspace internal penyimpan kredensial hash bcrypt dan izin peran; `CL=LOCAL_QUORUM` pada auth = pembacaan autentikasi oleh koordinator.</p>
<h4>Rumus &amp; prosedur</h4><p>Langkah kritis setelah mengaktifkan autentikasi: segera ubah RF `system_auth` menjadi `NetworkTopologyStrategy` dengan RF=3 di setiap DC, lalu jalankan `nodetool repair system_auth` dan ganti kata sandi default `cassandra`.</p>
<h4>Contoh &amp; latihan</h4><p>Kasus: Aplikasi layanan pembayaran hanya diberi role `svc_payment` dengan izin `SELECT, MODIFY ON KEYSPACE payment_ks` tanpa hak `DROP` atau akses ke keyspace lain. Uji pemahaman: Apa yang terjadi jika node penyimpan satu-satunya replika `system_auth` (RF=1 default) mati saat `PasswordAuthenticator` aktif? -> Seluruh klien baru tidak dapat login dan aplikasi gagal membuka koneksi baru).</p>
<h4>Batas Cakupan</h4><p>Cakupan: autentikasi &amp; otorisasi internal CQL; integrasi LDAP/Kerberos eksternal tidak dibahas mendalam.</p>
<h4>Keterkaitan</h4><p>Berhubungan dengan audit logging di Subbab C dan isolasi aplikasi di Bab 19.</p>
<h4>Kesalahan umum</h4><p>Membiarkan `system_auth` pada `SimpleStrategy RF=1` di klaster produksi hingga matinya 1 node melumpuhkan autentikasi seluruh klaster.</p>
  <p><strong>Sumber:</strong> Apache Cassandra Docs (2024): Security: Authentication and Role-Based Access Control.</p>
</details>
<details>
<summary><h3>C. Audit Logging CQL dan Pelacakan Akses Administratif</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu mengaktifkan Audit Logging bawaan Cassandra 4.0+ untuk mencatat seluruh aktivitas DDL, DML sensitif, dan kegagalan otentikasi.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Arsitektur `audit_logging_options` yang ringkas dan rendah overhead memakai Chronicle Queue biner</li>
<li>Pemfilteran kategori log (`AUTH`, `DDL`, `DML`, `QUERY`, `ADMIN`) serta pengecualian keyspace/user</li>
<li>Penerusan log audit ke SIEM eksternal dan rotasi berkas log</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Audit Logging = pencatatan tak terbantahkan atas siapa menjalankan apa dan kapan pada klaster; `included_categories` = daftar jenis perintah yang dicatat.</p>
<h4>Rumus &amp; prosedur</h4><p>Konfigurasi produksi hemat disk: aktifkan `audit_logging_options` dengan `included_categories: DDL, AUTH, DCL, ADMIN` (atau tambah `DML` hanya pada keyspace data pribadi/keuangan).</p>
<h4>Contoh &amp; latihan</h4><p>Kasus: Auditor keamanan butuh bukti seluruh perubahan skema dan login gagal. Mengaktifkan kategori `DDL, AUTH, DCL` mencatat setiap `CREATE/DROP` dan `FAILED LOGIN` dalam format biner berlatensi &lt; 1% overhead. Uji pemahaman: Mengapa mencatat kategori `QUERY` penuh pada tabel telemetri IoT ber-100.000 QPS tidak disarankan? -> Karena volume log audit akan melebihi ukuran data aktual dan menjenuhkan disk I/O).</p>
<h4>Batas Cakupan</h4><p>Cakupan: fitur Audit Logging bawaan sejak Cassandra 4.0.</p>
<h4>Keterkaitan</h4><p>Mendukung kepatuhan regulasi pada Subbab D.</p>
<h4>Kesalahan umum</h4><p>Menaruh direktori keluaran audit log di partisi root OS (`/var/log`) tanpa batas rotasi hingga memenuhi sistem berkas root.</p>
  <p><strong>Sumber:</strong> Apache Cassandra Docs (2024): Audit Logging in Apache Cassandra 4.0+.</p>
</details>
<details>
<summary><h3>D. Enkripsi At-Rest dan Penghapusan Data Sesuai UU PDP Indonesia</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu menyelaraskan penyimpanan terenkripsi dan siklus penghapusan data pribadi dengan ketentuan Undang-Undang Perlindungan Data Pribadi (UU No. 27 Tahun 2022).</p>
<h4>Poin bahasan</h4>
<ul>
<li>Enkripsi disk tingkat OS/volume (LUKS/dm-crypt, AWS EBS/KMS) untuk data SSTable dan CommitLog</li>
<li>Tantangan hak penghapusan (Right to Erasure) akibat imutabilitas SSTable dan backup snapshot</li>
<li>Solusi arsitektural: Crypto-Shredding (hapus kunci enkripsi per pengguna) atau isolasi partisi + TTL + audit `gc_grace_seconds`</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Enkripsi At-Rest = pengamanan data tersimpan di media fisik; Crypto-Shredding = metode penghapusan efektif dengan memusnahkan kunci enkripsi unik milik subjek data hingga data terenkripsi di SSTable &amp; backup tak lagi terbaca.</p>
<h4>Rumus &amp; prosedur</h4><p>Alur kepatuhan penghapusan UU PDP pada Cassandra: (1) Jalankan `DELETE` pada seluruh tabel turunan berdasar `user_id`, (2) Pastikan siklus compaction melewati `gc_grace_seconds` (atau gunakan Crypto-Shredding untuk penghapusan instan lintas backup), (3) Catat bukti penghapusan.</p>
<h4>Contoh &amp; latihan</h4><p>Kasus: Platform kesehatan digital di Indonesia menyimpan rekam medis terenkripsi dengan kunci per-pasien (DEK disimpan di KMS terpisah). Saat pasien meminta penghapusan data berdasar UU PDP, penghapusan kunci DEK membuat salinan lama di SSTable maupun snapshot S3 langsung tidak dapat didekripsi. Uji pemahaman: Mengapa `DELETE` CQL biasa tidak otomatis menghapus data dari snapshot backup 30 hari lalu? -> Karena snapshot bersifat imutabel dan terpisah dari klaster aktif; diperlukan retensi snapshot terbatas atau crypto-shredding).</p>
<h4>Batas Cakupan</h4><p>Cakupan: aspek teknis arsitektur data; bukan nasihat hukum formal.</p>
<h4>Keterkaitan</h4><p>Menghubungkan siklus hidup SSTable/tombstone (Bab 12) dan snapshot (Bab 17D) dengan regulasi nyata.</p>
<h4>Kesalahan umum</h4><p>Mengklaim data pengguna sudah terhapus permanen padahal masih tersimpan utuh di SSTable yang belum terkompaksi dan di arsip snapshot lama.</p>
  <p><strong>Sumber:</strong> Republik Indonesia. (2022). Undang-Undang Nomor 27 Tahun 2022 tentang Pelindungan Data Pribadi; Carpenter &amp; Hewitt (2022), Cassandra: The Definitive Guide (3rd ed.).</p>
</details>
<details>
<summary><h3>E. Isolasi Jaringan, Firewall Port, dan Hardening Produksi</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu menutup permukaan serangan jaringan klaster Cassandra melalui segmentasi VPC, aturan firewall ketat, dan penonaktifan akses JMX jarak jauh yang tidak aman.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Pemetaan port krusial: 9042 (CQL), 7000/7001 (Internode), 7199 (JMX lokal)</li>
<li>Mengapa node Cassandra tidak boleh pernah memiliki IP publik langsung ke internet</li>
<li>Mengamankan JMX dengan autentikasi atau membatasinya hanya ke `localhost`</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>JMX (Java Management Extensions) = antarmuka manajemen JVM yang dipakai `nodetool` pada port 7199; Bastion/Private Subnet = zona jaringan terisolasi tanpa rute internet langsung.</p>
<h4>Rumus &amp; prosedur</h4><p>Aturan firewall minimum (Security Group): Port 7000/7001 HANYA terbuka antar-node klaster; Port 9042 HANYA terbuka dari subnet aplikasi; Port 7199 HANYA `localhost` (atau SSH tunnel/agent lokal).</p>
<h4>Contoh &amp; latihan</h4><p>Kasus: Audit keamanan menemukan port JMX 7199 terbuka ke seluruh jaringan kantor tanpa password, membuat siapa saja menjalankan `nodetool stopdaemon`. Tim segera mengikat JMX ke `127.0.0.1` dan memakai agen pemantau lokal. Uji pemahaman: Mengapa port 7000/7001 tidak boleh dibuka ke subnet aplikasi klien? -> Karena port tersebut hanya untuk komunikasi internal antar-node Cassandra, bukan untuk kueri driver klien).</p>
<h4>Batas Cakupan</h4><p>Cakupan: hardening jaringan dan JMX; detail RBAC dibahas di Subbab B.</p>
<h4>Keterkaitan</h4><p>Menutup seluruh rangkaian kesiapan produksi sebelum studi kasus industri di Bab 19.</p>
<h4>Kesalahan umum</h4><p>Membuka port 9042 atau 7199 ke `0.0.0.0/0` pada server cloud saat pengujian lalu lupa menutupnya.</p>
  <p><strong>Sumber:</strong> Apache Cassandra Docs (2024): Network Security and JMX Hardening.</p>
</details>
</details>

<details>
<summary><h2>Bab 19: Studi Kasus Industri: IoT, Time-Series, Log Transaksi, dan Big Data</h2></summary>
<p><strong>Catatan:</strong> Bab penutup ini menyatukan seluruh konsep arsitektur, pemodelan, storage engine, dan operasional ke empat studi kasus industri skala besar serta perencanaan kapasitas dan arah masa depan Cassandra.</p>
<details>
<summary><h3>A. Arsitektur Telemetri IoT Jutaan Sensor per Detik dengan TWCS</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu merancang sistem ingest telemetri IoT bervolume masif mulai dari definisi tabel ber-bucket hingga penyetelan TWCS dan retensi otomatis.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Skema `sensor_readings` dengan `PRIMARY KEY ((device_id, day_bucket), recorded_at)` dan `CLUSTERING ORDER BY (recorded_at DESC)`</li>
<li>Pemanfaatan TWCS jendela 1 hari dan `USING TTL 7776000` (90 hari) untuk nol-tombstone drop</li>
<li>Penyerapan lonjakan trafik dari broker pesan (Kafka) memakai batch asinkron terpisah</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Ingest Pipeline = aliran data dari perangkat IoT -&gt; MQTT/Kafka -&gt; Consumer -&gt; Cassandra; Zero-tombstone expiration = penghapusan SSTable utuh oleh TWCS tanpa pemindaian tombstone.</p>
<h4>Rumus &amp; prosedur</h4><p>Perhitungan kapasitas: 500.000 sensor mengirim 100 byte tiap 10 detik = 50.000 baris/detik = 5 MB/detik logis (~432 GB/hari mentah; ~170 GB/hari terkompresi LZ4; ~510 GB/hari dengan RF=3).</p>
<h4>Contoh &amp; latihan</h4><p>Kasus: Platform armada kendaraan memantau 500.000 truk di seluruh Indonesia. Dengan bucket harian, tiap partisi berisi 8.640 baris (~864 KB), TWCS membuang SSTable hari ke-91 seketika, dan klaster 39 node NVMe (masing-masing 2 TB, total 78 TB) menampung data 90 hari (45,9 TB terkompresi RF=3) dengan headroom 40% (butuh 76,5 TB). Uji pemahaman: Apa yang terjadi jika satu perangkat mengirim data terlambat 5 hari dengan TTL 90 hari? -> Data mendarat di jendela TWCS hari ini namun kedaluwarsa lebih cepat/berbeda dari mayoritas isi SSTable hingga menunda penghapusan utuh SSTable tersebut).</p>
<h4>Batas Cakupan</h4><p>Fokus: lapisan penyimpanan Cassandra; arsitektur broker Kafka di luar cakupan mendalam.</p>
<h4>Keterkaitan</h4><p>Menyatukan teknik bucketing (Bab 7B), TTL (Bab 8C), dan TWCS (Bab 11D).</p>
<h4>Kesalahan umum</h4><p>Memakai `device_id` tanpa `day_bucket` hingga seluruh riwayat sensor selama bertahun-tahun menumpuk dalam satu partisi raksasa.</p>
  <p><strong>Sumber:</strong> Carpenter, J., &amp; Hewitt, E. (2022). Cassandra: The Definitive Guide (3rd ed., Bab 4 &amp; 10).</p>
</details>
<details>
<summary><h3>B. Platform Pelacakan Pesanan dan Riwayat Aktivitas E-Commerce Nasional</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu memodelkan sistem pelacakan status pengiriman dan riwayat pesanan jutaan pengguna dengan ketersediaan tinggi saat puncak festival belanja.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Desain multi-tabel Query-First: `orders_by_id`, `orders_by_customer_month`, dan `tracking_events_by_order`</li>
<li>Menjaga konsistensi antar-tabel turunan memakai `LOGGED BATCH` kecil atau event sourcing</li>
<li>Menghadapi lonjakan trafik 10x saat Harbolnas memakai `LOCAL_QUORUM` dan `speculative_retry`</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Multi-table projection = pemeliharaan beberapa tabel ber-partition key berbeda untuk satu entitas pesanan; Peak load factor = rasio beban puncak musiman atas trafik rata-rata.</p>
<h4>Rumus &amp; prosedur</h4><p>Pola tulis atomik: `BEGIN BATCH` memasukkan ringkasan ke `orders_by_customer_month` dan detail ke `orders_by_id` serentak karena hanya menyentuh 2 partisi terkait.</p>
<h4>Contoh &amp; latihan</h4><p>Kasus: Saat promo tanggal kembar, laju pembuatan pesanan melonjak dari 4.000 ke 45.000 pesanan/detik. Karena tiap kueri membaca/menulis hanya ke 1 partisi via Token-Aware Driver dan `CL=LOCAL_QUORUM`, klaster 24 node di 2 region tetap menjaga p99 di bawah 8 ms tanpa single point of failure. Uji pemahaman: Mengapa fitur pencarian katalog bebas berdasar kata kunci nama produk tetap diserahkan ke Elasticsearch (Buku 11) alih-alih Cassandra? -> Karena full-text scoring, sinonim, dan agregasi facet adalah kekuatan mesin pencari, bukan wide-column store).</p>
<h4>Batas Cakupan</h4><p>Cakupan: sisi penyimpanan pesanan di Cassandra; full-text search dibahas di Buku 11 dan caching keranjang di Buku 08 (Redis).</p>
<h4>Keterkaitan</h4><p>Menggabungkan Query-First Design (Bab 6), Batch (Bab 8D), dan Multi-DC (Bab 5E).</p>
<h4>Kesalahan umum</h4><p>Menaruh seluruh riwayat pesanan seumur hidup satu merchant raksasa dalam satu partisi tanpa pemecahan bulan/minggu.</p>
  <p><strong>Sumber:</strong> Chebotko, A., Kashlev, A., &amp; Lu, S. (2015). A Big Data Modeling Methodology for Apache Cassandra. IEEE BigData.</p>
</details>
<details>
<summary><h3>C. Buku Besar Log Audit dan Deteksi Anomali Transaksi Perbankan</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu memadukan mode AP berkecepatan tinggi untuk log peristiwa dan LWT selektif untuk penjagaan idempotensi pada sistem keuangan.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Pemisahan jalur cepat (`INSERT` append-only ber-`TIMEUUID` untuk jejak audit) vs jalur kritis (`LWT` untuk pencegahan duplikasi idempotensi)</li>
<li>Kombinasi dengan SAI pada Cassandra 5.0 untuk investigasi anomali multi-atribut dalam satu partisi akun</li>
<li>Kepatuhan retensi panjang dan Audit Logging akses administrator</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Idempotency key = kunci unik transaksi untuk mencegah pendebitan ganda akibat retry jaringan; Immutable audit trail = catatan peristiwa keuangan yang hanya bertambah dan tidak pernah diubah.</p>
<h4>Rumus &amp; prosedur</h4><p>Pola hybrid: Tabel `tx_idempotency` memakai `INSERT ... IF NOT EXISTS` dengan Paxos v2 (`LOCAL_SERIAL`), sedangkan tabel `tx_ledger_by_account` menerima penulisan paralel `LOCAL_QUORUM` berurutan waktu.</p>
<h4>Contoh &amp; latihan</h4><p>Kasus: Sistem pembayaran QRIS mencatat 30.000 transaksi/detik ke `tx_ledger_by_account` (partisi `(account_id, month)`). Penggunaan Paxos v2 hanya pada pengecekan kunci idempotensi menjaga p99 keseluruhan tetap &lt; 12 ms sambil menjamin tidak ada transaksi ganda. Uji pemahaman: Mengapa transaksi pembukuan antar-rekening yang butuh isolasi ketat lintas dua baris sekaligus tidak cukup memakai `LOCAL_QUORUM` saja? -> Karena `LOCAL_QUORUM` per partisi tidak memberi atomisitas/isolasi lintas banyak partisi seperti pada transaksi ACID penuh atau protokol Accord).</p>
<h4>Batas Cakupan</h4><p>Cakupan: pemanfaatan Cassandra di sistem log dan ledger; transaksi perbankan inti berelasi kompleks tetap dipertimbangkan atas RDBMS/Accord.</p>
<h4>Keterkaitan</h4><p>Menghubungkan LWT Paxos v2 (Bab 15C), SAI (Bab 14C), dan UU PDP/Keamanan (Bab 18).</p>
<h4>Kesalahan umum</h4><p>Menggunakan kolom `counter` CQL untuk mencatat saldo rekening nasabah.</p>
  <p><strong>Sumber:</strong> Kleppmann (2017), Designing Data-Intensive Applications (Bab 7 &amp; 9).</p>
</details>
<details>
<summary><h3>D. Integrasi Pipeline Analitik Spark/Flink Tanpa Membebani Klaster OLTP</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu menghubungkan Apache Spark atau Flink ke Cassandra melalui Spark Cassandra Connector memakai DC analitik terisolasi.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Arsitektur 2-DC: `dc_oltp` (NVMe, RF=3) dan `dc_analytics` (kapasitas besar, RF=2) dalam satu klaster</li>
<li>Pembacaan paralel per rentang token (`spark.cassandra.input.split.sizeInMB`) langsung dari node lokal tanpa koordinator tunggal</li>
<li>Menghindari `SELECT *` lintas klaster yang menembak DC OLTP</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Data Locality = penjadwalan tugas eksekutor Spark pada node sama atau satu rak dengan replika Cassandra pemilik rentang token; Token range scan = pembacaan paralel terpecah berdasar batas token.</p>
<h4>Rumus &amp; prosedur</h4><p>Konfigurasi konektor aman: arahkan `spark.cassandra.connection.localDC = dc_analytics` dan gunakan `spark.cassandra.input.consistency.level = LOCAL_ONE` agar pemindaian jutaan baris tidak pernah mengganggu `dc_oltp`.</p>
<h4>Contoh &amp; latihan</h4><p>Kasus: Pekerjaan Spark malam hari memindai 8 TB data riwayat klik di `dc_analytics` untuk melatih model rekomendasi, lalu menulis hasilnya kembali ke tabel `recommendations_by_user` dengan throttling tulis terukur agar replikasi ke `dc_oltp` tetap mulus. Uji pemahaman: Apa bahaya menjalankan `spark.read` dengan `consistency.level = LOCAL_QUORUM` tanpa mengisolasi DC analitik? -> Beban baca sekuensial masif menguras OS Page Cache dan antrean I/O node OLTP hingga latensi pengguna melonjak).</p>
<h4>Batas Cakupan</h4><p>Cakupan: pola integrasi analitik; pemrograman Spark/Flink mendalam berada di luar cakupan buku ini.</p>
<h4>Keterkaitan</h4><p>Mempraktikkan arsitektur isolasi multi-DC dari Bab 5E.</p>
<h4>Kesalahan umum</h4><p>Menghubungkan klaster analitik langsung ke node OLTP pada jam sibuk tanpa pembatasan laju baca/tulis.</p>
  <p><strong>Sumber:</strong> DataStax / Apache Cassandra Ecosystem. (2024). Spark Cassandra Connector Architecture &amp; Locality.</p>
</details>
<details>
<summary><h3>E. Perencanaan Kapasitas Klaster 3-Datacenter dan Analisis TCO</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu menghitung jumlah node, kebutuhan IOPS, kapasitas NVMe, bandwidth lintas-region, dan estimasi TCO untuk klaster 3-DC.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Rumus kebutuhan ruang disk bersih: `Data_logis * Rasio_kompresi * RF * Overhead_compaction`</li>
<li>Kalkulasi kebutuhan node berdasar batas dimensi terketat (CPU/throughput, RAM, atau batas 2 TB disk/node)</li>
<li>Perbandingan TCO self-managed Apache Cassandra vs layanan terkelola</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Total Cost of Ownership (TCO) = biaya komputasi + penyimpanan NVMe + transfer data antar-AZ/region + biaya rekayasa operasional; Headroom = cadangan kapasitas minimal 30-40% untuk lonjakan trafik dan kegagalan node.</p>
<h4>Rumus &amp; prosedur</h4><p>Rumus jumlah node per DC: `N_node = max(ceil(Disk_total_DC / Kapasitas_aman_per_node), ceil(Target_OPS_DC / OPS_aman_per_node))`, dibulatkan ke kelipatan jumlah rak (misal kelipatan 3 untuk 3 AZ).</p>
<h4>Contoh &amp; latihan</h4><p>Kasus: Data logis 4 TB terkompresi menjadi 2 TB; dengan RF=3 per DC -&gt; 6 TB bersih; ditambah 40% headroom compaction/pertumbuhan -&gt; ~10 TB alokasi per DC. Dengan batas aman 2 TB/node dan 3 AZ, dibutuhkan 6 node per DC (2 per AZ), atau 18 node total untuk klaster 3-DC. Uji pemahaman: Jika satu dari 3 node di sebuah DC kecil (RF=3) mati, berapa % kenaikan beban CPU pada 2 node tersisa saat melayani `CL=LOCAL_QUORUM`? -> Setiap node tersisa kini terlibat di 100% permintaan kuorum alih-alih ~67%, hingga beban per node naik sekitar 50%).</p>
<h4>Batas Cakupan</h4><p>Fokus: metodologi kalkulasi kapasitas Cassandra; harga spesifik penyedia cloud dapat berubah sewaktu-waktu.</p>
<h4>Keterkaitan</h4><p>Menyatukan parameter RF (Bab 5A), kompresi (Bab 8A), compaction (Bab 11), dan hardware (Bab 16A).</p>
<h4>Kesalahan umum</h4><p>Menghitung kapasitas hanya berdasar ukuran data logis hari ini tanpa memasukkan faktor RF=3, ruang compaction, dan pertumbuhan 12 bulan ke depan.</p>
  <p><strong>Sumber:</strong> Carpenter, J., &amp; Hewitt, E. (2022). Cassandra: The Definitive Guide (3rd ed., Bab 11).</p>
</details>
<details>
<summary><h3>F. Sintesis Arsitektural: Evolusi Cassandra 5.0 dan Arah Masa Depan</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu merangkum hubungan utuh seluruh subsistem Cassandra serta memposisikan peran Cassandra 5.0 dan era Accord di masa depan.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Sintesis 4 pilar Cassandra: Ring Terdistribusi (Dynamo), Storage LSM-Tree (Bigtable), Query-First CQL, dan Operasional Anti-Entropi</li>
<li>Transformasi Cassandra 5.0: BTI Trie SSTables, SAI, Vector Search, UCS, dan Java 17 ZGC</li>
<li>Peta jalan evolusi: Accord (CEP-15) membawa transaksi ACID multi-partisi ke arsitektur tanpa leader</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Pilar Arsitektural = kesatuan desain peer-to-peer, partisi token konsisten, penyimpanan LSM-Tree imutabel, dan konsistensi yang dapat disetel; Multi-model evolution = penggabungan wide-column, indeks SAI, dan pencarian vektor dalam satu mesin.</p>
<h4>Rumus &amp; prosedur</h4><p>Kerangka tinjauan arsitektur akhir: verifikasi setiap rancangan sistem Cassandra atas 5 pertanyaan—(1) Apakah partisi terikat &lt; 100 MB?, (2) Apakah CL cocok dengan SLA?, (3) Apakah strategi compaction sesuai pola baca/tulis/TTL?, (4) Apakah repair terjadwal &lt; `gc_grace_seconds`?, (5) Apakah keamanan TLS/RBAC/UU PDP terpenuhi?</p>
<h4>Contoh &amp; latihan</h4><p>Kasus: Tim arsitektur meninjau sistem baru berbasis Cassandra 5.0 sebelum rilis: skema memakai bucketing mingguan (15 MB/partisi), `UnifiedCompactionStrategy`, SAI untuk filter sekunder, `LOCAL_QUORUM`, ZGC, serta Reaper repair 3-harian—lulus seluruh 5 gerbang kesiapan produksi. Uji pemahaman: Bagaimana hadirnya SAI dan Accord mengubah batasan klasik Cassandra di masa depan? -> SAI mengurangi kebutuhan tabel denormalisasi untuk filter sekunder/vektor, sementara Accord memperluas jaminan atomisitas lintas-partisi tanpa menghilangkan arsitektur tanpa leader).</p>
<h4>Batas Cakupan</h4><p>Merupakan sintesis penutup seluruh buku Cassandra; tidak mengulang detail dasar bab-bab sebelumnya.</p>
<h4>Keterkaitan</h4><p>Mengikat seluruh rangkaian Bab 1 hingga Bab 18 menjadi satu kerangka evaluasi produksi.</p>
<h4>Kesalahan umum</h4><p>Mengadopsi fitur baru seperti SAI atau Vector Search secara membabi-buta tanpa tetap mematuhi disiplin ukuran partisi dan kapasitas klaster.</p>
  <p><strong>Sumber:</strong> Apache Software Foundation. (2024). Apache Cassandra 5.0 Architecture &amp; Roadmap (CEP-7, CEP-15, CEP-25, CEP-26, CEP-30).</p>
</details>
</details>
