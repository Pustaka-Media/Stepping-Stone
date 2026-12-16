<h1>Elasticsearch: Full-Text Search</h1>

<h2>Daftar Bab Buku 11</h2>

<p><strong>Batas Cakupan:</strong> Elasticsearch (inverted index, mapping, analyzer, query DSL, aggregation; ELK stack: Logstash, Kibana); aplikasi (search, logging, observability); aplikasi di industri Indonesia (Tokopedia, Gojek). TIDAK membahas SQL search (dibahas di Buku 01-06, rumpun Basis Data Relasional dan SQL)</p>

<details>
<summary><h2>Bab 1: Peta Elasticsearch, Mesin Pencari Terdistribusi, dan Ekosistem Elastic Stack</h2></summary>
<p><strong>Catatan:</strong> Bab ini memetakan mengapa pencarian teks penuh memerlukan struktur berbeda dari basis data baris, peran komponen Elastic Stack (Elasticsearch, Logstash, Kibana, Beats), serta fondasi REST API dan keamanan default di Elasticsearch 8.x.</p>
<details>
<summary><h3>A. Evolusi Kebutuhan Pencarian Teks Penuh dan Batasan Pencarian Basis Data Tradisional</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu menjelaskan mengapa pencarian teks penuh memerlukan struktur indeks terbalik (inverted index) alih-alih pemindaian `LIKE '%kata%'` pada basis data baris.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Perbedaan fundamental antara pencarian terstruktur eksak dan pencarian relevansi teks penuh</li>
<li>Mengapa `LIKE '%keyword%'` memicu full table scan $O(N)$ meski kolom sudah memiliki B-Tree index</li>
<li>Peran tokenisasi, normalisasi, dan peringkat relevansi dalam pengalaman pengguna modern</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Full-Text Search = teknik pencarian dokumen berdasarkan kata atau frasa yang telah dipecah dan dinormalisasi beserta urutan relevansinya; B-Tree Index = indeks terurut berbasis prefiks yang gagal mengakselerasi pencarian substring tengah/akhir.</p>
<h4>Rumus &amp; prosedur</h4><p>Gunakan Elasticsearch ketika kueri membutuhkan relevansi (BM25), toleransi salah ketik (fuzzy), sinonim, atau agregasi faset pada jutaan dokumen teks.</p>
<h4>Contoh &amp; latihan</h4><p>Kasus: Katalog 15 juta produk di marketplace mengalami lonjakan latensi hingga 4,8 detik saat pengguna mencari `'sepatu lari pria'` memakai kueri `ILIKE` di basis data relasional. Setelah dipindahkan ke Elasticsearch 8.x, latensi p95 turun ke 18 ms. Uji pemahaman: Mengapa indeks B-Tree standar tidak bisa mempercepat pencarian `'sepatu'` di tengah kalimat `'jual sepatu kulit asli'`? -&gt; Karena B-Tree hanya mengurutkan string dari karakter pertama (prefiks), bukan kata per kata di dalam teks.</p>
<h4>Batas Cakupan</h4><p>Cakupan: Posisi konseptual mesin pencari teks penuh.</p>
<h4>Keterkaitan</h4><p>Menjadi fondasi sebelum membahas arsitektur Elasticsearch pada Subbab B.</p>
<h4>Kesalahan umum</h4><p>Mencoba mengoptimalkan pencarian bebas (free-text search) pada jutaan baris hanya dengan menambah indeks B-Tree standar.</p>
  <p><strong>Sumber:</strong> Gormley, C., &amp; Tong, Z. (2015). Elasticsearch: The Definitive Guide (Bab 1); Elastic Docs v8.</p>
</details>
<details>
<summary><h3>B. Arsitektur Dasar Elasticsearch dan Ekosistem Elastic Stack (ELK)</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu memetakan komponen inti Elastic Stack: Elasticsearch, Logstash, Kibana, dan Beats/Elastic Agent beserta alur datanya.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Peran Elasticsearch sebagai mesin pencari dan analitik terdistribusi berbasis Apache Lucene</li>
<li>Fungsi Logstash dan Beats/Elastic Agent untuk pengumpulan dan transformasi data</li>
<li>Peran Kibana sebagai antarmuka visualisasi, eksplorasi Dev Tools, dan manajemen klaster</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Elastic Stack (ELK) = ekosistem perangkat lunak terintegrasi untuk ingest, penyimpanan, pencarian, dan visualisasi data; Apache Lucene = pustaka inti Java yang menangani indeks terbalik pada level shard.</p>
<h4>Rumus &amp; prosedur</h4><p>Gunakan Elastic Agent atau Beats yang ringan di server aplikasi untuk mengirim log, lalu arahkan ke Elasticsearch Ingest Pipeline atau Logstash untuk parsing kompleks.</p>
<h4>Contoh &amp; latihan</h4><p>Kasus: Tim platform memisahkan tugas: Filebeat di 200 kontainer mengirim log JSON ke Logstash untuk masking PII dan pengayaan GeoIP, lalu menyimpannya ke Elasticsearch 8.x untuk dipantau di Kibana. Uji pemahaman: Mengapa Elasticsearch tidak langsung menggantikan peran Logstash untuk semua integrasi? -&gt; Karena Logstash memiliki ekosistem plugin input/output eksternal (Kafka, JDBC, Syslog) dan buffering disk yang lebih fleksibel daripada Ingest Node internal.</p>
<h4>Batas Cakupan</h4><p>Cakupan: Gambaran umum Elastic Stack 8.x.</p>
<h4>Keterkaitan</h4><p>Menghubungkan konsep pencarian Subbab A dengan detail komponen ekosistem.</p>
<h4>Kesalahan umum</h4><p>Menganggap Kibana sebagai tempat penyimpanan data log, padahal Kibana hanyalah lapisan antarmuka yang mengkueri Elasticsearch.</p>
  <p><strong>Sumber:</strong> Elastic Official Documentation (v8): Elastic Stack Overview.</p>
</details>
<details>
<summary><h3>C. Perbandingan Elasticsearch dengan Pencarian SQL dan Basis Data NoSQL Lain</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu memposisikan Elasticsearch secara tepat sebagai mesin pencari dan analitik sekunder dibandingkan basis data relasional (ACID) atau key-value store.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Perbandingan model konsistensi: Near Real-Time (NRT) pada Elasticsearch vs ACID penuh pada RDBMS</li>
<li>Kapan memakai Elasticsearch vs pencarian dasar SQL atau key-value lookup</li>
<li>Pola sinkronisasi dual-write dan Change Data Capture (CDC) dari basis data sumber kebenaran</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Near Real-Time (NRT) = jeda waktu singkat (default 1 detik) antara penulisan dokumen hingga dokumen tersebut dapat dicari; Source of Truth = sistem penyimpanan utama yang menjamin integritas transaksi.</p>
<h4>Rumus &amp; prosedur</h4><p>Jangan jadikan Elasticsearch sebagai satu-satunya sumber kebenaran (primary database) untuk data transaksi finansial; gunakan RDBMS sebagai sumber utama dan sinkronkan ke Elasticsearch via CDC (Debezium/Kafka).</p>
<h4>Contoh &amp; latihan</h4><p>Kasus: Aplikasi pembayaran menyimpan transaksi di PostgreSQL untuk jaminan ACID, lalu mengalirkan perubahan via Debezium dan Kafka ke Elasticsearch untuk dasbor pencarian riwayat transaksi merchant dalam &lt; 2 detik. Uji pemahaman: Apa risiko menjadikan Elasticsearch sebagai database primer tunggal tanpa backup sumber lain? -&gt; Operasi update dokumen yang sering akan memicu penulisan ulang segmen mahal, dan tidak ada transaksi multi-dokumen ACID lintas shard.</p>
<h4>Batas Cakupan</h4><p>Cakupan: Batasan dan posisi arsitektural Elasticsearch (SQL search dibahas di Buku 01-06).</p>
<h4>Keterkaitan</h4><p>Menegaskan batas cakupan buku sebelum masuk ke struktur dokumen dan indeks.</p>
<h4>Kesalahan umum</h4><p>Menggunakan Elasticsearch untuk transaksi saldo akun atau join relasional kompleks antar banyak tabel.</p>
  <p><strong>Sumber:</strong> Gormley, C., &amp; Tong, Z. (2015). Elasticsearch: The Definitive Guide; Elastic Docs v8: Near Real-Time Search.</p>
</details>
<details>
<summary><h3>D. Anatomi REST API Elasticsearch, Indeks, Dokumen, dan Metadata</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu membaca dan menulis dokumen JSON melalui REST API Elasticsearch 8.x serta memahami field metadata internal (`_index`, `_id`, `_version`, `_source`).</p>
<h4>Poin bahasan</h4>
<ul>
<li>Struktur permintaan HTTP (`PUT`, `POST`, `GET`, `DELETE`) pada endpoint dokumen dan `_search`</li>
<li>Makna metadata `_index`, `_id`, `_version`, `_seq_no`, dan `_primary_term` untuk kontrol konkurensi</li>
<li>Peran `_source` dalam menyimpan dokumen JSON asli dan mekanisme optimistic concurrency control</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Optimistic Concurrency Control = mekanisme pencegahan penimpaan pembaruan konkuren memakai `if_seq_no` dan `if_primary_term`; `_source` = field JSON asli yang disimpan untuk dikembalikan saat kueri atau proses reindex.</p>
<h4>Rumus &amp; prosedur</h4><p>Selalu sertakan `if_seq_no` dan `if_primary_term` saat memperbarui dokumen yang berpotensi diubah bersamaan oleh banyak worker.</p>
<h4>Contoh &amp; latihan</h4><p>Kasus: Dua worker stok memperbarui dokumen produk yang sama secara bersamaan; worker kedua mengirim `PUT /produk/_doc/101?if_seq_no=5&amp;if_primary_term=1` dan menerima HTTP `409 Conflict` sehingga mencegah stok tertimpa data usang. Uji pemahaman: Mengapa menonaktifkan `_source` di mapping berisiko tinggi? -&gt; Karena tanpa `_source`, Anda tidak bisa melakukan `reindex`, `update` parsial, maupun `highlight` berbasis teks asli.</p>
<h4>Batas Cakupan</h4><p>Cakupan: Antarmuka REST API dan metadata dokumen Elasticsearch 8.x.</p>
<h4>Keterkaitan</h4><p>Mempersiapkan praktik pengiriman dokumen sebelum membahas internal Lucene di Bab 2.</p>
<h4>Kesalahan umum</h4><p>Menggunakan `POST /indeks/_doc/id` tanpa kontrol versi saat banyak layanan memperbarui dokumen yang sama.</p>
  <p><strong>Sumber:</strong> Elastic REST APIs Documentation (v8): Document APIs &amp; Optimistic Concurrency Control.</p>
</details>
<details>
<summary><h3>E. Keamanan Dasar dan Pengoperasian Elasticsearch 8.x Sejak Hari Pertama</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu mengonfigurasi autentikasi TLS, API Key, serta memahami perubahan default keamanan pada Elasticsearch 8.x (penghapusan mapping types dan security-by-default).</p>
<h4>Poin bahasan</h4>
<ul>
<li>Perubahan krusial Elasticsearch 8.x: keamanan TLS &amp; autentikasi aktif secara default saat instalasi</li>
<li>Penghapusan permanen `_type` (mapping types) sejak 8.x dan implikasinya pada desain indeks</li>
<li>Penggunaan API Key dan token pendaftaran node untuk akses terprogram yang aman</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Mapping Type Removal = penghapusan konsep multi-tabel dalam satu indeks sehingga setiap indeks hanya memiliki satu skema dokumen (`_doc`); API Key = kredensial terenkripsi dengan hak akses spesifik.</p>
<h4>Rumus &amp; prosedur</h4><p>Gunakan `Authorization: ApiKey &lt;encoded_key&gt;` melalui HTTPS di klien produksi, bukan username/password statis atau HTTP polos.</p>
<h4>Contoh &amp; latihan</h4><p>Kasus: Tim yang bermigrasi dari Elasticsearch 6.x gagal mengindeks dokumen ke 8.x karena masih mengirim `/produk/elektronik/1` yang mengandung tipe `elektronik`; setelah diubah ke `/produk/_doc/1` dan memakai `ApiKey` via HTTPS, pipeline berjalan normal. Uji pemahaman: Mengapa Elasticsearch menghapus multi-type dalam satu indeks? -&gt; Karena field bernama sama namun bertipe beda antar-type di satu indeks Lucene menyebabkan konflik penyimpanan dan pemborosan sparsity.</p>
<h4>Batas Cakupan</h4><p>Cakupan: Fondasi operasional dan perubahan arsitektur Elasticsearch 8.x.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 1 dan menjadi prasyarat sebelum membedah internal Lucene di Bab 2.</p>
<h4>Kesalahan umum</h4><p>Mematikan seluruh fitur TLS dan autentikasi di cluster staging/produksi hanya agar skrip lama cepat berjalan.</p>
  <p><strong>Sumber:</strong> Elastic Docs v8: Security Minimal Setup &amp; Removal of Mapping Types.</p>
</details>
</details>

<details>
<summary><h2>Bab 2: Arsitektur Internal Lucene: Inverted Index, Segmen Imutabel, dan Refresh/Flush</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedah mesin Apache Lucene di balik setiap shard Elasticsearch: cara kerja inverted index dan FST, struktur doc values dan BKD tree, siklus refresh/flush dengan translog, serta implikasi segmen imutabel terhadap operasi update dan merge.</p>
<details>
<summary><h3>A. Struktur Inverted Index: Term Dictionary, Term Index (FST), dan Postings List</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu menjelaskan bagaimana Lucene memetakan kata ke daftar dokumen secara sub-milidetik menggunakan FST di memori dan postings list terkompresi di disk.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Anatomi Inverted Index: Term Dictionary terurut leksikografis dan Postings List (Doc ID + frekuensi + posisi)</li>
<li>Peran Finite State Transducer (FST) sebagai Term Index di memori untuk melompat ke blok Term Dictionary</li>
<li>Teknik kompresi Frame of Reference (FOR) dan Roaring Bitmaps untuk menghemat RAM dan I/O disk</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Term Index (FST) = struktur trie terkompresi di memori yang memetakan prefiks kata ke offset disk pada Term Dictionary; Postings List = daftar ID dokumen yang memuat suatu term beserta posisi dan frekuensinya.</p>
<h4>Rumus &amp; prosedur</h4><p>Pahami bahwa pencarian cepat di Elasticsearch bergantung pada FST dan Page Cache OS yang menampung indeks Lucene di RAM, bukan hanya ukuran JVM Heap.</p>
<h4>Contoh &amp; latihan</h4><p>Kasus: Indeks berisi 100 juta dokumen produk dengan 50 juta term unik tetap mampu mencari kata `'sepatu'` dalam 3 ms karena FST di memori langsung menunjuk offset blok di disk tanpa memindai seluruh kamus. Uji pemahaman: Informasi apa saja yang disimpan di Postings List selain ID dokumen? -&gt; Frekuensi term (`term_freq`), posisi kata (`positions`) untuk kueri frasa, dan offset karakter jika diaktifkan untuk highlighting.</p>
<h4>Batas Cakupan</h4><p>Cakupan: Struktur data inti inverted index Apache Lucene.</p>
<h4>Keterkaitan</h4><p>Menjelaskan mekanisme dasar di balik kecepatan baca yang disebut pada Bab 1A.</p>
<h4>Kesalahan umum</h4><p>Mengalokasikan hampir seluruh RAM server ke JVM Heap sehingga sistem operasi kehabisan Page Cache untuk menyimpan file segmen Lucene.</p>
  <p><strong>Sumber:</strong> Elastic Blog &amp; Lucene Internals; Gormley, C., &amp; Tong, Z. (2015). Elasticsearch: The Definitive Guide.</p>
</details>
<details>
<summary><h3>B. Struktur Pendukung Lucene: Stored Fields (`_source`), Doc Values, dan BKD Trees</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu membedakan struktur penyimpanan di dalam satu segmen Lucene untuk teks (`inverted index`), pengurutan/agregasi (`doc_values`), dan angka/tanggal (`BKD trees`).</p>
<h4>Poin bahasan</h4>
<ul>
<li>Perbedaan akses baris (`_source`) vs penyimpanan kolumnar (`doc_values`) untuk sorting dan agregasi</li>
<li>Mengapa tipe `text` tidak mendukung `doc_values` dan bahaya mengaktifkan `fielddata` di JVM Heap</li>
<li>Cara kerja Points / BKD Trees untuk kueri rentang numerik, tanggal, dan geospasial secara cepat</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Doc Values = struktur penyimpanan kolumnar on-disk yang dioptimalkan untuk membaca nilai satu field di banyak dokumen sekaligus saat sorting/agregasi; BKD Tree = struktur pohon blok K-dimensi untuk indeks numerik dan koordinat.</p>
<h4>Rumus &amp; prosedur</h4><p>Gunakan tipe `keyword` (yang memiliki `doc_values: true` secara default) untuk field yang diagregasi atau diurutkan; hindari mengaktifkan `fielddata: true` pada field `text`.</p>
<h4>Contoh &amp; latihan</h4><p>Kasus: Dasbor analitik mengalami OutOfMemoryError pada JVM Heap karena developer mengaktifkan `fielddata: true` untuk mengurutkan berdasarkan field `deskripsi` bertipe `text`; setelah diganti ke sub-field `keyword` berbasis `doc_values`, penggunaan heap turun drastis. Uji pemahaman: Struktur apa yang dipakai Lucene saat Anda menjalankan `range` query pada field `@timestamp` atau `harga`? -&gt; Points / BKD Trees, bukan inverted index teks biasa.</p>
<h4>Batas Cakupan</h4><p>Cakupan: Empat struktur utama penyimpanan per segmen Lucene.</p>
<h4>Keterkaitan</h4><p>Melengkapi pemahaman inverted index Subbab A sebelum membahas siklus segmen.</p>
<h4>Kesalahan umum</h4><p>Menganggap semua tipe data di Elasticsearch disimpan hanya dalam satu inverted index yang sama.</p>
  <p><strong>Sumber:</strong> Elastic Observability Blog: Elasticsearch Storage Evolution; Elastic Docs v8: doc_values &amp; fielddata.</p>
</details>
<details>
<summary><h3>C. Segmen Imutabel, In-Memory Buffer, Translog, dan Siklus Refresh vs Flush</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu menjelaskan bagaimana Elasticsearch mencapai pencarian Near Real-Time sekaligus durabilitas data melalui buffer memori, segmen imutabel, dan translog.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Alur penulisan dokumen ke In-Memory Indexing Buffer dan pencatatan simultan ke Translog (WAL)</li>
<li>Operasi `refresh` (default setiap 1 detik) yang membentuk segmen Lucene baru di filesystem cache agar bisa dicari</li>
<li>Operasi `flush` (`fsync` ke disk dan pemotongan translog) untuk menjamin ketahanan data setelah restart</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Refresh = proses memindahkan dokumen dari buffer memori ke segmen Lucene baru di OS Page Cache sehingga siap dicari (NRT); Flush = proses `fsync` segmen ke penyimpanan permanen dan pengosongan translog.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk beban bulk indexing berat (seperti migrasi awal), naikkan `index.refresh_interval` sementara dari `1s` ke `30s` atau `-1` untuk mengurangi pembuatan segmen kecil.</p>
<h4>Contoh &amp; latihan</h4><p>Kasus: Pekerjaan migrasi 50 juta log berjalan lambat dan membebani I/O karena `refresh_interval` default `1s` terus melahirkan ribuan segmen kecil; mengubahnya menjadi `30s` selama migrasi meningkatkan throughput indexing hingga 3,5 kali lipat. Uji pemahaman: Apakah dokumen yang baru di-`refresh` sudah aman jika listrik mati mendadak? -&gt; Aman karena dokumen tersebut telah dicatat lebih dulu ke Translog (dengan `durability: request`), meski segmen barunya baru berada di OS Page Cache.</p>
<h4>Batas Cakupan</h4><p>Cakupan: Siklus hidup penulisan dan durabilitas segmen Lucene.</p>
<h4>Keterkaitan</h4><p>Menghubungkan struktur segmen Subbab A-B dengan mekanisme Near Real-Time.</p>
<h4>Kesalahan umum</h4><p>Memanggil endpoint `_refresh` secara manual setelah setiap satu dokumen diindeks dari kode aplikasi.</p>
  <p><strong>Sumber:</strong> Elastic Docs v8: Near Real-Time Search, Translog, and Tune for Indexing Speed.</p>
</details>
<details>
<summary><h3>D. Mekanisme Update/Delete pada Segmen Imutabel dan Segment Merging</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu menjelaskan bagaimana pembaruan dan penghapusan bekerja pada segmen yang tidak dapat diubah, serta peran background segment merging.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Mengapa Lucene tidak mengubah isi segmen: mekanisme `.del` bitmap (tombstone) dan penulisan ulang dokumen</li>
<li>Proses background Segment Merging untuk menggabungkan segmen kecil dan membuang dokumen terhapus secara fisik</li>
<li>Dampak `force_merge` pada indeks aktif vs indeks read-only (data lama)</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Tombstone (`.del` file) = penanda bit bahwa ID dokumen pada segmen tertentu sudah dihapus atau usang; Segment Merging = proses penggabungan beberapa segmen kecil menjadi satu segmen besar yang bersih dari dokumen terhapus.</p>
<h4>Rumus &amp; prosedur</h4><p>Jalankan `_forcemerge?max_num_segments=1` hanya pada indeks yang sudah tidak lagi menerima penulisan (seperti fase Warm/Cold pada ILM), jangan pernah pada indeks yang masih aktif ditulis.</p>
<h4>Contoh &amp; latihan</h4><p>Kasus: Indeks katalog yang menerima 2 juta update harga per jam mengalami pembengkakan ukuran disk 2x lipat dan perlambatan kueri karena banyaknya dokumen bertanda hapus (deleted docs) sebelum merge berjalan. Uji pemahaman: Mengapa operasi `UPDATE` parsial di Elasticsearch lebih mahal daripada di RDBMS? -&gt; Karena Lucene harus membaca `_source` lama, menggabungkan perubahan, menandai dokumen lama di `.del`, dan mengindeks seluruh dokumen baru ke segmen baru.</p>
<h4>Batas Cakupan</h4><p>Cakupan: Operasi mutasi dan pemeliharaan fisik segmen Lucene.</p>
<h4>Keterkaitan</h4><p>Menjelaskan biaya tersembunyi dari pembaruan sering yang disinggung pada Bab 1C.</p>
<h4>Kesalahan umum</h4><p>Menjalankan `_forcemerge` berulang kali setiap malam pada indeks transaksi yang masih aktif menerima penulisan.</p>
  <p><strong>Sumber:</strong> Elastic Docs v8: Force Merge API &amp; TieredMergePolicy.</p>
</details>
<details>
<summary><h3>E. Implementasi Praktis: Menginspeksi Segmen dan Statistik Indeks dengan Cat API</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu mendiagnosis kesehatan segmen, rasio dokumen terhapus, dan penggunaan memori per segmen menggunakan `_cat/segments` dan `_stats`.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Membaca output `GET /_cat/segments/&lt;indeks&gt;?v` (jumlah segmen, ukuran, `docs.deleted`, memori FST)</li>
<li>Memantau metrik `merges`, `refresh`, dan `flush` melalui `GET /&lt;indeks&gt;/_stats`</li>
<li>Mengidentifikasi gejala fragmentasi segmen berlebih dan bloat akibat pembaruan tinggi</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Cat Segments API = antarmuka diagnostik tabular untuk melihat setiap segmen Lucene aktif per shard; `docs.deleted` = jumlah dokumen bertanda hapus yang masih memakan ruang sebelum merge.</p>
<h4>Rumus &amp; prosedur</h4><p>Pantau rasio `docs.deleted` terhadap `docs.count`; jika melampaui 20-30% secara konsisten pada indeks statis, jadwalkan `only_expunge_deletes` atau evaluasi pola update.</p>
<h4>Contoh &amp; latihan</h4><p>Kasus: Administrator mengecek `GET /_cat/segments/pesanan?v` dan menemukan satu shard memiliki 140 segmen dengan 40% `docs.deleted` akibat skrip sinkronisasi yang menimpa seluruh dokumen setiap 5 menit. Uji pemahaman: Kolom apa di `_cat/segments` yang menunjukkan bahwa suatu segmen sedang aktif di RAM untuk pencarian cepat? -&gt; Kolom `searchable` dan `memory.total` yang menampilkan memori struktur Lucene segmen tersebut.</p>
<h4>Batas Cakupan</h4><p>Cakupan: Observasi dan diagnostik segmen Lucene via API.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 2 dengan verifikasi praktis sebelum masuk ke pemodelan mapping di Bab 3.</p>
<h4>Kesalahan umum</h4><p>Hanya memantau ukuran total disk indeks tanpa memeriksa jumlah segmen dan persentase `docs.deleted`.</p>
  <p><strong>Sumber:</strong> Elastic Docs v8: cat segments API &amp; Indices Stats API.</p>
</details>
</details>

<details>
<summary><h2>Bab 3: Pemodelan Data Grafis ke Dokumen: Mapping, Multi-Fields, dan Strategi Relasi</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas perancangan skema dokumen Elasticsearch 8.x: mencegah mapping explosion, membedakan text dan keyword melalui multi-fields, menangani array objek dengan nested vs join, serta mengelola template dan migrasi skema tanpa downtime.</p>
<details>
<summary><h3>A. Mapping Eksplisit vs Dynamic Mapping: Mencegah Mapping Explosion di Produksi</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu merancang skema mapping eksplisit dan mengendalikan `dynamic` (`true`, `false`, `strict`) untuk menghindari ledakan jumlah field.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Bahaya `dynamic: true` pada data JSON tak terstruktur (key dinamis seperti ID pengguna sebagai nama field)</li>
<li>Perbedaan `dynamic: false` (simpan di `_source` tanpa indeks) vs `dynamic: strict` (tolak dokumen)</li>
<li>Batas `index.mapping.total_fields.limit` (default 1000) dan dampaknya pada Cluster State</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Mapping Explosion = pertumbuhan tak terkendali jumlah field dalam satu indeks yang membengkakkan Cluster State dan memicu OutOfMemory di Master Node; Dynamic Template = aturan otomatis penentuan tipe berdasarkan pola nama/tipe field.</p>
<h4>Rumus &amp; prosedur</h4><p>Tetapkan `dynamic: strict` atau `dynamic: false` di produksi untuk indeks bisnis kritis, dan gunakan `flattened` jika harus menyimpan objek JSON dengan key sangat dinamis.</p>
<h4>Contoh &amp; latihan</h4><p>Kasus: Layanan webhook mencatat payload JSON pihak ketiga yang menggunakan UUID transaksi sebagai nama key (`{"tx_99a1": 5000}`); dalam 3 jam indeks mencapai batas 1.000 field dan gagal mengindeks dokumen baru hingga mapping dibatasi memakai tipe `flattened`. Uji pemahaman: Apa perbedaan utama `dynamic: false` dan `dynamic: strict`? -&gt; `dynamic: false` tetap menerima dokumen dan menyimpannya di `_source` tanpa mengindeks field baru, sedangkan `dynamic: strict` langsung menolak dokumen dengan error.</p>
<h4>Batas Cakupan</h4><p>Cakupan: Pengendalian skema dinamis dan pencegahan mapping explosion.</p>
<h4>Keterkaitan</h4><p>Memulai pembahasan pemodelan data setelah memahami struktur internal segmen di Bab 2.</p>
<h4>Kesalahan umum</h4><p>Membiarkan `dynamic: true` aktif pada indeks log aplikasi yang menerima key JSON acak dari berbagai tim.</p>
  <p><strong>Sumber:</strong> Elastic Docs v8: Mapping, Dynamic Mapping, and Flattened Field Type.</p>
</details>
<details>
<summary><h3>B. Tipe Data Inti: `text` vs `keyword`, Multi-Fields (`fields`), dan Numerik/Tanggal</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu memilih tipe `text` atau `keyword` secara tepat serta memanfaatkan fitur `multi-fields` untuk satu field yang butuh dua perilaku.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Perbedaan fundamental: `text` dianalisis menjadi token untuk full-text search; `keyword` disimpan utuh untuk filter/sort/agregasi</li>
<li>Pola `multi-fields` (`nama` bertipe `text` + `nama.keyword` bertipe `keyword` dengan `ignore_above: 256`)</li>
<li>Pemilihan tipe numerik terkecil (`integer`, `long`, `scaled_float` untuk harga/uang) dan format `date`</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Multi-Fields = fitur mapping yang mengindeks satu nilai JSON dengan beberapa cara sekaligus (misalnya untuk pencarian teks penuh dan pengurutan eksak); `ignore_above` = batas panjang karakter `keyword` yang masih diindeks.</p>
<h4>Rumus &amp; prosedur</h4><p>Gunakan `scaled_float` (dengan `scaling_factor: 100`) untuk nilai mata uang daripada `float` guna menghindari galat presisi floating-point dan menghemat ruang.</p>
<h4>Contoh &amp; latihan</h4><p>Kasus: Field `judul_produk` dipetakan sebagai `text` untuk pencarian kata kunci sekaligus memiliki sub-field `judul_produk.raw` bertipe `keyword` untuk keperluan agregasi atau pengurutan alfabetis. Uji pemahaman: Mengapa kita tidak cukup memakai `text` saja jika ingin menghitung jumlah produk per `kategori`? -&gt; Karena field `text` memecah `'Elektronik Rumah'` menjadi dua token terpisah (`elektronik`, `rumah`), sedangkan agregasi kategori membutuhkan nilai utuh `'Elektronik Rumah'` via `keyword`.</p>
<h4>Batas Cakupan</h4><p>Cakupan: Pemilihan tipe data dasar dan multi-fields di Elasticsearch 8.x.</p>
<h4>Keterkaitan</h4><p>Melengkapi desain skema mapping setelah mengendalikan aturan dinamis di Subbab A.</p>
<h4>Kesalahan umum</h4><p>Menggunakan tipe `text` untuk ID transaksi, kode SKU, atau status pesanan yang hanya dicocokkan secara eksak.</p>
  <p><strong>Sumber:</strong> Elastic Docs v8: Text, Keyword, Multi-fields, and Numeric Field Types.</p>
</details>
<details>
<summary><h3>C. Pemodelan Relasi: Denormalisasi, `object`, `nested`, dan `join` (Parent-Child)</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu memilih strategi pemodelan hubungan satu-ke-banyak di Elasticsearch tanpa merusak korelasi elemen array objek.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Masalah flattening array pada tipe `object` standar yang menyebabkan false-positive lintas elemen</li>
<li>Solusi `nested`: menyimpan setiap elemen array sebagai dokumen Lucene tersembunyi yang terisolasi</li>
<li>Tipe `join` (parent-child) untuk relasi yang induk dan anaknya diperbarui dengan frekuensi sangat berbeda</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Array Flattening = perilaku Lucene yang meratakan array objek menjadi daftar nilai per field sehingga korelasi antar-atribut dalam satu objek hilang; Nested Document = dokumen internal terpisah dalam blok segmen yang sama untuk menjaga korelasi.</p>
<h4>Rumus &amp; prosedur</h4><p>Utamakan denormalisasi untuk performa baca terbaik; gunakan `nested` hanya untuk array objek kecil yang butuh korelasi antar-field (misalnya `varian: [{warna, ukuran, stok}]`), dan hindari `join` kecuali anak sangat sering berubah dibanding induk.</p>
<h4>Contoh &amp; latihan</h4><p>Kasus: Dokumen produk memiliki array varian `[{warna: 'merah', ukuran: 'L'}, {warna: 'biru', ukuran: 'S'}]`. Dengan tipe `object`, kueri `warna: merah AND ukuran: S` secara keliru cocok; mengubah `varian` menjadi `nested` dan memakai `nested` query menghilangkan false-positive tersebut. Uji pemahaman: Apa biaya performa dari tipe `nested`? -&gt; Setiap elemen `nested` dihitung sebagai dokumen Lucene tersendiri sehingga memperbesar jumlah dokumen fisik dan memperlambat update dokumen induk.</p>
<h4>Batas Cakupan</h4><p>Cakupan: Strategi pemodelan data relasional di atas dokumen datar Lucene.</p>
<h4>Keterkaitan</h4><p>Memperdalam struktur dokumen sebelum masuk ke pemrosesan teks pada Bab 4.</p>
<h4>Kesalahan umum</h4><p>Menyimpan array objek berisi banyak field berpasangan dengan tipe `object` biasa lalu mengkuerinya dengan `bool.must` biasa.</p>
  <p><strong>Sumber:</strong> Elastic Docs v8: Nested Field Type, Join Field Type, and Modeling Relationships.</p>
</details>
<details>
<summary><h3>D. Index Templates, Component Templates, dan Strategi Migrasi Skema (`_reindex`)</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu mengelola template skema yang dapat digunakan ulang (`composable index templates`) dan melakukan perubahan mapping tanpa downtime memakai Alias + `_reindex`.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Perbedaan Legacy Template vs Composable Index Templates yang dirangkai dari Component Templates</li>
<li>Mengapa tipe field yang sudah ada di Elasticsearch tidak dapat diubah langsung (`immutable mapping`)</li>
<li>Pola Zero-Downtime Reindex: membuat indeks `v2`, menjalankan `POST /_reindex`, lalu memindahkan Alias secara atomik</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Index Alias = penunjuk logis yang mengarah ke satu atau lebih indeks fisik untuk abstraksi nama di aplikasi; Composable Template = template indeks modular di Elasticsearch 8.x yang menyusun beberapa component template.</p>
<h4>Rumus &amp; prosedur</h4><p>Selalu arahkan aplikasi ke Index Alias (misalnya `produk_read` dan `produk_write`), bukan langsung ke nama indeks fisik (`produk_v1`), agar migrasi skema dapat dilakukan tanpa downtime.</p>
<h4>Contoh &amp; latihan</h4><p>Kasus: Tim perlu mengubah tipe `kode_pos` dari `long` ke `keyword` agar angka nol di depan tidak hilang. Mereka membuat `lokasi_v2` dengan mapping baru, menjalankan `_reindex?wait_for_completion=false`, lalu menukar alias `lokasi_aktif` dari `v1` ke `v2` dalam satu panggilan atomik `_aliases`. Uji pemahaman: Bisakah kita menambah field baru ke mapping indeks yang sudah berjalan tanpa reindex? -&gt; Bisa, penambahan field baru diizinkan langsung lewat `PUT /_mapping`, yang dilarang adalah mengubah tipe field yang sudah terisi.</p>
<h4>Batas Cakupan</h4><p>Cakupan: Manajemen template dan evolusi skema tanpa henti.</p>
<h4>Keterkaitan</h4><p>Menyiapkan tata kelola skema yang rapi sebelum membahas analyzer dan ILM.</p>
<h4>Kesalahan umum</h4><p>Menghapus indeks produksi lalu mengindeks ulang di tempat tanpa alias, yang menyebabkan error 404 pada layanan pencarian aktif.</p>
  <p><strong>Sumber:</strong> Elastic Docs v8: Index Templates, Aliases API, and Reindex API.</p>
</details>
<details>
<summary><h3>E. Parameter Mapping Penting untuk Efisiensi Ruang dan Pencarian (`index`, `norms`, `copy_to`)</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu memangkas ukuran indeks dan mempercepat penulisan dengan menyetel opsi mapping per field seperti `index: false`, `norms: false`, dan `copy_to`.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Menghemat disk dengan `index: false` untuk field yang hanya ditampilkan di hasil tanpa pernah dicari</li>
<li>Menghapus faktor panjang field (`norms: false`) pada field filter atau log guna menghemat RAM</li>
<li>Menggabungkan beberapa field teks ke satu field target pencarian cepat memakai `copy_to` (pengganti `_all`)</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Norms = faktor pembobotan panjang field yang disimpan per dokumen untuk skor BM25; `copy_to` = direktif mapping yang menyalin nilai dari beberapa field ke satu field gabungan saat indexing tanpa menduplikasi `_source`.</p>
<h4>Rumus &amp; prosedur</h4><p>Nonaktifkan `norms: false` pada field log atau tag yang hanya difilter ya/tidak tanpa membutuhkan skor relevansi BM25.</p>
<h4>Contoh &amp; latihan</h4><p>Kasus: Indeks katalog memakai `copy_to: "pencarian_utama"` pada `judul`, `merek`, dan `kategori` sehingga kueri pencarian umum cukup menyasar satu field `pencarian_utama` dengan biaya jauh lebih rendah daripada `multi_match` lintas 6 field. Uji pemahaman: Apakah nilai yang disalin oleh `copy_to` ikut muncul saat kita mengambil dokumen `_source`? -&gt; Tidak, `copy_to` hanya memengaruhi proses indexing (inverted index), bukan isi JSON `_source`.</p>
<h4>Batas Cakupan</h4><p>Cakupan: Optimasi level-field pada skema mapping.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 3 dengan praktik penyetelan mapping yang efisien.</p>
<h4>Kesalahan umum</h4><p>Membiarkan seluruh 80 field dalam dokumen log terindeks dan menyimpan `norms` padahal hanya 10 field yang pernah dicari.</p>
  <p><strong>Sumber:</strong> Elastic Docs v8: Mapping Parameters (`index`, `norms`, `copy_to`, `doc_values`).</p>
</details>
</details>

<details>
<summary><h2>Bab 4: Pipeline Analisis Teks: Character Filter, Tokenizer, Token Filter, dan Normalizer</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan bagaimana Elasticsearch mengubah teks mentah menjadi token terindeks, mulai dari pemilihan tokenizer, rangkaian token filter dan stemmer bahasa Indonesia, autocomplete edge n-gram, sinonim dinamis, hingga normalizer pada field keyword.</p>
<details>
<summary><h3>A. Anatomi Text Analysis: Character Filter, Tokenizer, dan Token Filter</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu menelusuri transformasi teks mentah menjadi daftar token terindeks melalui tiga tahap berurutan dalam pipeline Analyzer.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Urutan eksekusi wajib: `0+ Character Filters` -&gt; `1 Tokenizer` -&gt; `0+ Token Filters`</li>
<li>Fungsi Character Filter (`html_strip`, `mapping`, `pattern_replace`) sebelum pemecahan kata</li>
<li>Pengujian langsung transformasi teks menggunakan `POST /_analyze` sebelum menerapkannya ke indeks</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Analyzer = paket pemrosesan teks yang mengubah string mentah menjadi term pencarian standar; Token Filter = komponen yang memodifikasi, menambah, atau menghapus token hasil keluaran tokenizer.</p>
<h4>Rumus &amp; prosedur</h4><p>Selalu uji custom analyzer Anda dengan endpoint `POST /_analyze` menggunakan sampel kalimat nyata (termasuk tanda baca, HTML, dan angka) sebelum membuat indeks.</p>
<h4>Contoh &amp; latihan</h4><p>Kasus: Deskripsi produk berisi tag HTML `&lt;p&gt;Diskon 50% &amp;amp; Gratis Ongkir&lt;/p&gt;` membuat kata `'p'` ikut terindeks. Menambahkan `html_strip` sebagai `char_filter` membersihkan tag HTML sebelum `standard` tokenizer bekerja. Uji pemahaman: Bolehkah satu analyzer memiliki dua tokenizer sekaligus? -&gt; Tidak boleh; sebuah analyzer hanya boleh memiliki tepat satu tokenizer, meskipun dapat memiliki nol atau banyak character filter maupun token filter.</p>
<h4>Batas Cakupan</h4><p>Cakupan: Arsitektur dasar pipeline analisis teks di Elasticsearch.</p>
<h4>Keterkaitan</h4><p>Memulai pembahasan inti full-text search setelah skema mapping siap di Bab 3.</p>
<h4>Kesalahan umum</h4><p>Langsung membuat indeks produksi dengan custom analyzer tanpa memverifikasi token keluarannya lewat `_analyze`.</p>
  <p><strong>Sumber:</strong> Elastic Docs v8: Text Analysis Overview &amp; Analyze API.</p>
</details>
<details>
<summary><h3>B. Pemilihan Tokenizer: `standard`, `whitespace`, `uax_url_email`, dan Pattern</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu memilih tokenizer yang sesuai untuk teks bahasa alami, URL/email, maupun kode terstruktur seperti nomor seri atau SKU.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Cara kerja `standard` tokenizer berbasis algoritma Unicode Text Segmentation (UAX #29)</li>
<li>Kapan `uax_url_email` menjaga alamat email/URL utuh sebagai satu token dibanding `standard`</li>
<li>Penggunaan `char_group`, `simple_pattern`, dan `keyword` tokenizer untuk pola kode atau SKU</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Standard Tokenizer = pemecah kata default berbasis batas kata Unicode yang membuang tanda baca umum; `uax_url_email` = varian tokenizer yang mengenali URL dan alamat email agar tidak terpecah di titik atau `@`.</p>
<h4>Rumus &amp; prosedur</h4><p>Gunakan `uax_url_email` pada field ulasan atau tiket dukungan yang sering memuat alamat email dan tautan, serta pilih `char_group` daripada regex penuh untuk memisahkan kode SKU yang dipisah tanda hubung.</p>
<h4>Contoh &amp; latihan</h4><p>Kasus: Pencarian alamat email `budi.santoso@toko.id` gagal cocok secara utuh karena `standard` tokenizer memecahnya menjadi `budi.santoso` dan `toko.id`; mengganti tokenizer ke `uax_url_email` menjaga email sebagai satu token utuh. Uji pemahaman: Apa yang dilakukan `keyword` tokenizer? -&gt; Ia tidak memecah teks sama sekali dan mengeluarkan seluruh string sebagai satu token tunggal untuk diproses lebih lanjut oleh token filter.</p>
<h4>Batas Cakupan</h4><p>Cakupan: Perbandingan tokenizer bawaan Elasticsearch 8.x.</p>
<h4>Keterkaitan</h4><p>Mendalami tahap kedua analyzer dari Subbab A.</p>
<h4>Kesalahan umum</h4><p>Menggunakan `pattern` tokenizer dengan regex kompleks pada jutaan dokumen teks panjang sehingga membebani CPU saat indexing.</p>
  <p><strong>Sumber:</strong> Elastic Docs v8: Tokenizer Reference (`standard`, `uax_url_email`, `char_group`).</p>
</details>
<details>
<summary><h3>C. Token Filter Esensial: Lowercase, Stopwords, Stemming, dan ASCII Folding</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu menyusun rangkaian token filter untuk menyeragamkan huruf, melipat aksen, dan menangani imbuhan kata tanpa merusak arti.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Normalisasi dasar dengan `lowercase` dan `asciifolding` (mengubah `café` menjadi `cafe`)</li>
<li>Trade-off `stop` token filter: menghemat indeks vs merusak pencarian frasa pendek (`to be or not to be`)</li>
<li>Stemming bahasa Indonesia (`indonesian` analyzer / stemmer) vs risiko over-stemming pada nama merek</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Stemming = pemangkasan imbuhan kata ke bentuk dasar untuk meningkatkan recall pencarian; ASCII Folding = konversi karakter Unicode beraksen ke padanan ASCII dasar.</p>
<h4>Rumus &amp; prosedur</h4><p>Pertahankan stopwords pada indeks pencarian modern (karena BM25 dan WAND sudah menangani kata umum secara efisien) kecuali ukuran indeks sangat kritis, dan uji stemmer bahasa Indonesia pada nama produk/merek.</p>
<h4>Contoh &amp; latihan</h4><p>Kasus: Pencarian `'memasak'` tidak menemukan artikel berjudul `'cara masak cepat'` hingga analyzer `indonesian` diterapkan; namun nama merek `'berlian'` berisiko terpotong jika tidak dilindungi dengan `stem_exclusion` atau `keyword_marker`. Uji pemahaman: Mengapa `lowercase` sebaiknya ditempatkan sebelum `stop` filter jika daftar stopwords ditulis huruf kecil semua? -&gt; Karena pencocokan stopword bersifat case-sensitive terhadap token yang masuk ke filter tersebut.</p>
<h4>Batas Cakupan</h4><p>Cakupan: Token filter normalisasi dan linguistik di Elasticsearch.</p>
<h4>Keterkaitan</h4><p>Melanjutkan tahap ketiga pipeline analyzer setelah tokenizer pada Subbab B.</p>
<h4>Kesalahan umum</h4><p>Memasang stemmer agresif tanpa pengecualian (`keyword_marker`) pada katalog yang penuh nama merek dan istilah teknis.</p>
  <p><strong>Sumber:</strong> Elastic Docs v8: Token Filter Reference &amp; Language Analyzers (Indonesian).</p>
</details>
<details>
<summary><h3>D. Autocomplete dan Pencarian Parsial: `edge_ngram`, `ngram`, dan `search_as_you_type`</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu mengimplementasikan fitur ketik-langsung (autocomplete) yang responsif tanpa memakai wildcard `*kata*` yang lambat.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Cara kerja `edge_ngram` (prefiks kata: `s`, `se`, `sep`, `sepa`, ...) vs `ngram` penuh</li>
<li>Pola wajib Index-Time vs Search-Time Analyzer yang berbeda pada `edge_ngram`</li>
<li>Tipe bawaan `search_as_you_type` dan `completion` suggester untuk latensi &lt; 10 ms</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Edge N-Gram = pemecahan kata menjadi potongan berawal dari huruf pertama dengan panjang minimum dan maksimum tertentu; `search_as_you_type` = tipe field bawaan yang otomatis membuat sub-field 2-gram dan 3-gram shingle.</p>
<h4>Rumus &amp; prosedur</h4><p>Selalu pasang `edge_ngram` hanya pada `analyzer` (saat indexing) dan gunakan `standard` pada `search_analyzer` agar kueri `'sepat'` tidak dipecah lagi menjadi `'s'`, `'se'`, yang justru mencocokkan kata tak relevan.</p>
<h4>Contoh &amp; latihan</h4><p>Kasus: Kotak pencarian e-commerce memakai `edge_ngram` (`min_gram: 2, max_gram: 15`) saat indexing dan `standard` saat searching, menghasilkan saran instan untuk ketikan `'kemej'` tanpa menyentuh `wildcard` query. Uji pemahaman: Apa akibatnya jika `edge_ngram` juga dipakai sebagai `search_analyzer`? -&gt; Kueri `'sepatu'` akan ikut mencari `'se'` sehingga semua produk berawalan `'se'` (`sepeda`, `selimut`) ikut cocok dan merusak relevansi.</p>
<h4>Batas Cakupan</h4><p>Cakupan: Desain analyzer untuk autocomplete dan pencarian prefiks.</p>
<h4>Keterkaitan</h4><p>Mengaplikasikan kombinasi analyzer indeks dan kueri dari Subbab A-C.</p>
<h4>Kesalahan umum</h4><p>Menggunakan `wildcard` query `*kata*` di kotak autocomplete lalu mengeluhkan CPU klaster mencapai 100%.</p>
  <p><strong>Sumber:</strong> Elastic Docs v8: Edge N-Gram Tokenizer/Filter &amp; Search-as-you-type Field Type.</p>
</details>
<details>
<summary><h3>E. Sinonim Dinamis, Urutan Filter, dan Normalizer pada Field `keyword`</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu mengelola daftar sinonim tanpa memicu ledakan frasa multi-kata serta menyeragamkan field `keyword` memakai `normalizer`.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Perbedaan `synonym` (saat indexing) vs `synonym_graph` (saat pencarian) untuk sinonim multi-kata</li>
<li>Mengelola pembaruan sinonim dinamis menggunakan Synonyms API (Elasticsearch 8.10+) tanpa reindex</li>
<li>Penggunaan `normalizer` (tanpa tokenizer) pada field `keyword` untuk filter/sort case-insensitive</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Normalizer = varian analyzer khusus field `keyword` yang hanya menghasilkan satu token tunggal dan hanya menerima char filter serta token filter per-karakter; `synonym_graph` = filter graf token untuk menangani sinonim multi-kata seperti `laptop &lt;-&gt; komputer jinjing`.</p>
<h4>Rumus &amp; prosedur</h4><p>Pasang `synonym_graph` di `search_analyzer` (dan gunakan Synonyms API di Elasticsearch 8.x) agar perubahan sinonim e-commerce tidak mengharuskan reindex seluruh katalog.</p>
<h4>Contoh &amp; latihan</h4><p>Kasus: Pencarian `'hp'` di toko elektronik harus memunculkan `'handphone'` dan `'telepon genggam'`. Dengan `synonym_graph` di `search_analyzer`, pengguna langsung mendapat hasil relevan dan tim merchandising bisa menambah sinonim baru secara langsung. Uji pemahaman: Mengapa `normalizer` pada field `keyword` tidak boleh menggunakan tokenizer atau stemmer? -&gt; Karena field `keyword` wajib menghasilkan tepat satu token utuh agar tetap bisa digunakan untuk agregasi dan pengurutan eksak.</p>
<h4>Batas Cakupan</h4><p>Cakupan: Sinonim graf dan normalisasi field keyword.</p>
<h4>Keterkaitan</h4><p>Menambah lapisan semantik ringan di atas token filter Subbab C.</p>
<h4>Kesalahan umum</h4><p>Menaruh daftar sinonim besar di `index_time` sehingga setiap perubahan satu kata memaksa reindex jutaan dokumen.</p>
  <p><strong>Sumber:</strong> Elastic Docs v8: Synonyms API, Synonym Graph Token Filter, and Normalizers.</p>
</details>
<details>
<summary><h3>F. Penyetelan Analyzer Lanjutan: Bahasa Campuran, Kode Produk, dan Uji Regresi Analisis</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu menangani teks multibahasa (Indonesia-Inggris) yang lazim di industri lokal serta membangun uji regresi analyzer otomatis.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Strategi teks campuran Indonesia-Inggris: menghindari konflik stemmer lintas bahasa dengan multi-field</li>
<li>Menjaga tanda baca bermakna pada kode teknis (`C++`, `C#`, `Node.js`) memakai `mapping` char filter</li>
<li>Menyusun suite pengujian tokenisasi menggunakan `_analyze` di pipeline CI sebelum deployment skema</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Multi-Language Indexing = pola mengindeks satu field teks ke dua sub-field analyzer bahasa berbeda (`indonesian` dan `english`) lalu menggabungkannya saat kueri; Mapping Char Filter = penggantian string karakter spesifik sebelum tokenisasi.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk teks teknis atau katalog Indonesia yang bercampur istilah Inggris, simpan versi tanpa stemmer (`standard`) dengan bobot lebih tinggi dan versi ber-stemmer (`indonesian`) sebagai cadangan recall.</p>
<h4>Contoh &amp; latihan</h4><p>Kasus: Portal lowongan kerja di Jakarta menerima kueri `'developer C++'` yang awalnya dianggap sama dengan `'developer C'` karena `standard` tokenizer membuang tanda `+`. Menambahkan `mapping` char filter (`"C++ =&gt; cplusplus"`, `"C# =&gt; csharp"`) menyelesaikan masalah tersebut. Uji pemahaman: Mengapa kita sebaiknya tetap menyimpan sub-field `standard` di samping `indonesian` analyzer? -&gt; Agar kecocokan kata eksak (non-stemmed) mendapat skor lebih tinggi dibanding kecocokan hasil pemotongan imbuhan.</p>
<h4>Batas Cakupan</h4><p>Cakupan: Analisis teks campuran dan pengujian regresi analyzer.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 4 sebelum membahas perhitungan skor relevansi BM25 di Bab 5.</p>
<h4>Kesalahan umum</h4><p>Mengubah konfigurasi analyzer di template tanpa menguji regresi terhadap daftar kueri kritis bisnis.</p>
  <p><strong>Sumber:</strong> Elastic Docs v8: Mapping Char Filter &amp; Mixing Languages in One Index.</p>
</details>
</details>

<details>
<summary><h2>Bab 5: Mekanisme Skor Relevansi: TF-IDF ke BM25 dan Tuning Panjang Dokumen</h2></summary>
<p><strong>Catatan:</strong> Bab ini menjelaskan cara Elasticsearch menilai seberapa relevan sebuah dokumen melalui algoritma BM25, penyetelan k1 dan b, pengaruh shard terhadap IDF, penggabungan sinyal bisnis lewat function_score/rank_feature, serta teknik debugging skor dengan Explain API.</p>
<details>
<summary><h3>A. Dari TF-IDF ke BM25: Rumus dan Intuisi Skor Relevansi Modern</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu menjelaskan bagaimana algoritma Okapi BM25 menghitung skor relevansi dan mengapa ia menggantikan TF-IDF klasik sejak Elasticsearch 5+.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Tiga pilar skor BM25: Term Frequency (TF) dengan saturasi, Inverse Document Frequency (IDF), dan panjang field</li>
<li>Perbedaan kurva saturasi TF pada BM25 (asimtotik) vs TF-IDF (akar kuadrat tak terbatas)</li>
<li>Cara kerja penalti dokumen panjang berdasarkan perbandingan panjang dokumen terhadap rata-rata panjang field</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>BM25 (Best Matching 25) = fungsi peringkat probabilistik standar Elasticsearch untuk mengukur relevansi dokumen terhadap kueri; Term Frequency Saturation = batas kontribusi kemunculan kata berulang sehingga spam kata kunci tidak mendominasi.</p>
<h4>Rumus &amp; prosedur</h4><p>Pahami bahwa kemunculan kata ke-20 dalam satu dokumen tidak memberi tambahan skor sebesar kemunculan ke-1 dan ke-2 karena saturasi BM25.</p>
<h4>Contoh &amp; latihan</h4><p>Kasus: Penjual curang mengulang kata `'iphone murah'` sebanyak 40 kali di deskripsi produk, namun produk dengan judul singkat `'iPhone 15 Pro'` tetap menang peringkat di BM25 karena saturasi TF dan normalisasi panjang field. Uji pemahaman: Mengapa kata langka seperti `'nvme'` memberi skor IDF jauh lebih tinggi daripada kata `'baru'`? -&gt; Karena IDF berbanding terbalik dengan jumlah dokumen yang memuat kata tersebut di dalam shard.</p>
<h4>Batas Cakupan</h4><p>Cakupan: Model matematika dan intuisi relevansi BM25.</p>
<h4>Keterkaitan</h4><p>Menghubungkan token hasil Bab 4 dengan peringkat dokumen di hasil pencarian.</p>
<h4>Kesalahan umum</h4><p>Mengira bahwa mengulang-ulang kata kunci yang sama berkali-kali di deskripsi akan terus menaikkan peringkat secara linear.</p>
  <p><strong>Sumber:</strong> Elastic Docs v8: Similarity Module (BM25); Robertson &amp; Zaragoza (2009), The Probabilistic Relevance Framework: BM25 and Beyond.</p>
</details>
<details>
<summary><h3>B. Penyetelan Parameter `k1` dan `b` pada BM25 per Field</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu menyesuaikan parameter `k1` (saturasi frekuensi) dan `b` (penalti panjang field) sesuai karakter bidang teks seperti judul vs artikel panjang.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Efek menaikkan/menurunkan `k1` (default `1.2`) terhadap seberapa cepat frekuensi kata mengalami saturasi</li>
<li>Efek menaikkan/menurunkan `b` (default `0.75`) terhadap kekuatan hukuman dokumen yang lebih panjang dari rata-rata</li>
<li>Kapan menyetel `b = 0` (misalnya pada field pendek atau tag di mana panjang tidak relevan)</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Parameter `k1` = pengatur laju saturasi term frequency pada BM25; Parameter `b` = pengatur intensitas normalisasi panjang dokumen (`0` menonaktifkan penalti panjang, `1` menerapkan penalti penuh).</p>
<h4>Rumus &amp; prosedur</h4><p>Uji perubahan `k1` dan `b` melalui A/B testing atau metrik NDCG offline pada dataset evaluasi sebelum menerapkannya di seluruh indeks.</p>
<h4>Contoh &amp; latihan</h4><p>Kasus: Pada indeks abstrak jurnal ilmiah, judul pendek dan abstrak panjang digabung. Menurunkan `b` dari `0.75` menjadi `0.3` pada field abstrak mencegah jurnal dengan abstrak informatif kalah dari abstrak 1 kalimat. Uji pemahaman: Apa yang terjadi pada skor jika kita menyetel `k1 = 0`? -&gt; Frekuensi kemunculan kata di dalam dokumen tidak lagi membedakan skor (1 kali atau 10 kali dianggap sama), hanya IDF dan panjang field yang berpengaruh.</p>
<h4>Batas Cakupan</h4><p>Cakupan: Kustomisasi similarity BM25 pada level mapping field.</p>
<h4>Keterkaitan</h4><p>Mendalami penyetelan rumus BM25 dari Subbab A.</p>
<h4>Kesalahan umum</h4><p>Mengubah parameter `k1` dan `b` secara global hanya berdasarkan tebakan tanpa mengukur dampaknya pada kueri uji.</p>
  <p><strong>Sumber:</strong> Elastic Docs v8: Similarity Module — Customizing BM25.</p>
</details>
<details>
<summary><h3>C. Distribusi IDF Lintas Shard: Mengapa Skor Bisa Berbeda di Indeks Kecil</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu mendiagnosis ketidakonsistenan skor IDF antar-shard pada dataset kecil serta mengetahui kapan memakai `dfs_query_then_fetch`.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Perilaku default `query_then_fetch`: setiap shard menghitung statistik IDF lokalnya masing-masing</li>
<li>Mengapa indeks berjumlah dokumen kecil dengan banyak shard menghasilkan peringkat yang tampak aneh</li>
<li>Mekanisme `search_type=dfs_query_then_fetch` yang mengumpulkan statistik frekuensi global sebelum skoring</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>DFS Query Then Fetch = mode eksekusi dua fase yang mengumpulkan frekuensi term dan dokumen global dari semua shard terlebih dahulu sebelum menghitung skor BM25; Query Then Fetch = mode default satu fase yang memakai statistik lokal shard.</p>
<h4>Rumus &amp; prosedur</h4><p>Jangan gunakan `dfs_query_then_fetch` sebagai default produksi berskala besar karena menambah satu round-trip jaringan; kurangi jumlah shard pada indeks kecil agar distribusi dokumen merata.</p>
<h4>Contoh &amp; latihan</h4><p>Kasus: Indeks uji berkapasitas 500 dokumen dibagi menjadi 5 primary shard (~100 dokumen/shard). Dua produk identik mendapat skor berbeda karena satu shard kebetulan memiliki lebih banyak dokumen pembanding. Mengurangi shard menjadi 1 menghilangkan distorsi IDF. Uji pemahaman: Pada klaster dengan 50 juta dokumen terdistribusi merata (random routing), apakah IDF lokal shard cukup akurat? -&gt; Ya, berdasarkan hukum bilangan besar, distribusi kata di tiap shard hampir identik dengan distribusi global.</p>
<h4>Batas Cakupan</h4><p>Cakupan: Pengaruh arsitektur terdistribusi terhadap akurasi skor BM25.</p>
<h4>Keterkaitan</h4><p>Menghubungkan perhitungan skor lokal dengan konsep shard yang akan dibahas utuh di Bab 9.</p>
<h4>Kesalahan umum</h4><p>Membagi indeks uji berisi ribuan dokumen menjadi puluhan shard lalu bingung mengapa skor peringkat tidak konsisten.</p>
  <p><strong>Sumber:</strong> Elastic Docs v8: Search Type (`query_then_fetch` vs `dfs_query_then_fetch`).</p>
</details>
<details>
<summary><h3>D. Mengendalikan Peringkat Bisnis: `function_score`, `rank_feature`, dan `boosting`</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu memadukan relevansi teks BM25 dengan sinyal bisnis (popularitas, rating, kebaruan waktu, atau penalti stok habis) secara terkendali.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Menggabungkan skor teks dengan sinyal numerik melalui `function_score` (`field_value_factor`, `gauss` decay)</li>
<li>Mempercepat query scoring berbasis sinyal numerik dengan tipe `rank_feature` (memanfaatkan algoritma WAND)</li>
<li>Menurunkan skor dokumen usang atau berstok kosong secara elegan memakai `boosting` query (`negative_boost`)</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Function Score Query = pembungkus kueri untuk memodifikasi skor BM25 menggunakan fungsi matematika atau peluruhan waktu; `rank_feature` = tipe field khusus yang mempercepat skoring sinyal popularitas tanpa memindai seluruh dokumen.</p>
<h4>Rumus &amp; prosedur</h4><p>Gunakan `rank_feature` untuk sinyal bisnis statis (seperti `popularitas` atau `pagerank`) daripada `function_score` dengan skrip Painless agar optimasi Block-Max WAND tetap bekerja.</p>
<h4>Contoh &amp; latihan</h4><p>Kasus: Situs berita menggabungkan skor relevansi BM25 dengan fungsi peluruhan `gauss` pada field `tanggal_terbit` (`scale: 7d, decay: 0.5`) sehingga berita relevan minggu ini mengalahkan berita lama 3 tahun lalu. Uji pemahaman: Apa keuntungan `boosting` query dibanding mengecualikan dokumen lewat `must_not`? -&gt; `boosting` tetap menampilkan produk relevan jika hasil lain sedikit, tetapi mendorongnya ke halaman bawah dengan mengalikan skornya dengan `negative_boost`.</p>
<h4>Batas Cakupan</h4><p>Cakupan: Modifikasi skor relevansi dengan faktor bisnis dan temporal.</p>
<h4>Keterkaitan</h4><p>Melengkapi skor teks murni BM25 dengan kebutuhan peringkat nyata di aplikasi.</p>
<h4>Kesalahan umum</h4><p>Menulis `script_score` Painless kompleks yang mengeksekusi operasi berat pada jutaan dokumen di setiap permintaan pencarian.</p>
  <p><strong>Sumber:</strong> Elastic Docs v8: Function Score Query, Rank Feature Field Type, and Boosting Query.</p>
</details>
<details>
<summary><h3>E. Mendiagnosis Peringkat dengan `_explain` API dan Rank Evaluation API</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu membedah rincian matematis skor sebuah dokumen menggunakan `_explain` serta mengukur kualitas peringkat dengan metrik MRR/NDCG.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Membaca pohon penjelasan skor `GET /&lt;indeks&gt;/_explain/&lt;id&gt;` untuk mengetahui kontribusi setiap klausa</li>
<li>Menggunakan parameter `explain: true` di `_search` secara terbatas hanya saat debugging</li>
<li>Mengukur dampak perubahan kueri secara kuantitatif dengan `_rank_eval` (Precision@K, MRR, DCG)</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Explain API = alat diagnostik yang mencetak perhitungan skor terperinci (TF, IDF, boost, norm) untuk satu dokumen terhadap satu kueri; Rank Evaluation API = endpoint untuk mengevaluasi kualitas peringkat di atas kumpulan kueri berlabel relevansi.</p>
<h4>Rumus &amp; prosedur</h4><p>Jangan pernah mengaktifkan `"explain": true` pada trafik produksi karena membebani CPU dan ukuran respons JSON secara signifikan.</p>
<h4>Contoh &amp; latihan</h4><p>Kasus: Tim search heran mengapa dokumen B muncul di atas dokumen A; lewat `GET /katalog/_explain/docA` mereka menemukan field `deskripsi` dokumen A sangat panjang sehingga komponen `fieldNorm` menurunkan skornya di bawah B. Uji pemahaman: Metrik apa yang cocok di `_rank_eval` jika urutan posisi 1 vs posisi 3 sangat penting bagi rasio klik pengguna? -&gt; Discounted Cumulative Gain (DCG) atau Mean Reciprocal Rank (MRR).</p>
<h4>Batas Cakupan</h4><p>Cakupan: Audit dan evaluasi kualitas relevansi pencarian.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 5 sebelum masuk ke konstruksi Query DSL pada Bab 6.</p>
<h4>Kesalahan umum</h4><p>Mengubah bobot boost `title^3` berdasarkan opini subjektif tanpa mengukur metrik evaluasi pada kueri uji.</p>
  <p><strong>Sumber:</strong> Elastic Docs v8: Explain API &amp; Rank Evaluation API.</p>
</details>
</details>

<details>
<summary><h2>Bab 6: Query DSL Dasar hingga Lanjutan: Match, Term, Bool, dan Filter Context</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguasai fondasi Query DSL Elasticsearch: pemisahan Query vs Filter Context, perbedaan match dan term, logika bool dengan minimum_should_match, paginasi dalam via search_after + PIT, serta highlighting dan source filtering.</p>
<details>
<summary><h3>A. Query Context vs Filter Context: Performa dan Caching Otomatis</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu memisahkan kondisi pencarian yang membutuhkan skor relevansi (Query Context) dari kondisi biner ya/tidak yang dapat di-cache (Filter Context).</p>
<h4>Poin bahasan</h4>
<ul>
<li>Perbedaan cara kerja Query Context (`must`, `should`) yang menghitung skor BM25 vs Filter Context (`filter`, `must_not`) yang hanya menghasilkan bitset biner</li>
<li>Mekanisme Node Query Cache berbasis Roaring Bitmaps pada klausa `filter`</li>
<li>Aturan emas penempatan `range`, `term`, dan `terms` di dalam `bool.filter` untuk memaksimalkan throughput</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Query Context = konteks eksekusi yang menanyakan 'seberapa cocok dokumen ini?' dan menghasilkan skor float; Filter Context = konteks biner 'apakah dokumen ini lolos?' dengan skor 0 dan otomatis layak masuk cache.</p>
<h4>Rumus &amp; prosedur</h4><p>Pindahkan seluruh syarat status (`status: 'aktif'`), rentang tanggal (`@timestamp`), dan batas harga ke blok `bool.filter`, dan sisakan hanya kueri teks bebas di `bool.must`.</p>
<h4>Contoh &amp; latihan</h4><p>Kasus: Kueri e-commerce yang menaruh filter `kategori_id` dan `stok &gt; 0` di dalam `bool.must` membuang waktu CPU untuk menghitung BM25 pada field kategori; memindahkannya ke `bool.filter` menurunkan latensi p95 sebesar 42% berkat Node Query Cache. Uji pemahaman: Mengapa klausa `must_not` juga berjalan dalam Filter Context? -&gt; Karena pengecualian dokumen bersifat biner (lolos atau dibuang) dan tidak berkontribusi menambah skor relevansi.</p>
<h4>Batas Cakupan</h4><p>Cakupan: Semantik dua konteks eksekusi Query DSL Elasticsearch.</p>
<h4>Keterkaitan</h4><p>Memulai pembahasan Query DSL setelah memahami skoring BM25 di Bab 5.</p>
<h4>Kesalahan umum</h4><p>Menaruh filter rentang tanggal atau status enum di dalam `bool.must` sehingga melewatkan optimasi cache filter.</p>
  <p><strong>Sumber:</strong> Elastic Docs v8: Query and Filter Context &amp; Boolean Query.</p>
</details>
<details>
<summary><h3>B. Term-Level Queries vs Full-Text Queries: `term`, `terms`, `range`, dan `match`</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu membedakan kueri yang melewati analyzer (`match`) dan kueri pencocokan mentah (`term`, `terms`) agar tidak gagal menemukan data.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Mengapa `term` query tidak menjalankan analyzer pada string input (cocok untuk `keyword`, angka, boolean)</li>
<li>Bagaimana `match` query menganalisis teks kueri memakai analyzer field target sebelum mencari di inverted index</li>
<li>Penggunaan `terms` (hingga 65.536 nilai), `range` (`gte`, `lte`), `exists`, dan `ids`</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Term-Level Query = kueri pencocokan tepat nilai terindeks tanpa melalui tahap analisis teks; Full-Text Query = kueri yang terlebih dahulu menganalisis string pencarian memakai analyzer yang sama dengan saat indexing.</p>
<h4>Rumus &amp; prosedur</h4><p>Gunakan `term` hanya pada field `keyword`, `boolean`, atau numerik; selalu gunakan `match` pada field `text`.</p>
<h4>Contoh &amp; latihan</h4><p>Kasus: Developer menjalankan `{"term": {"judul": "Sepatu Lari"}}` pada field `judul` bertipe `text` dan mendapat 0 hasil karena inverted index menyimpan token kecil `"sepatu"` dan `"lari"`, bukan string kapital utuh `"Sepatu Lari"`. Menggantinya ke `match` langsung mengembalikan seluruh produk yang cocok. Uji pemahaman: Bagaimana jika Anda memakai `match` pada field `keyword` yang tidak memiliki normalizer? -&gt; `match` hanya meneruskan string utuh seperti `term`, sehingga tetap aman tetapi lebih eksplisit memakai `term`.</p>
<h4>Batas Cakupan</h4><p>Cakupan: Perbedaan kueri level-term dan kueri teks penuh.</p>
<h4>Keterkaitan</h4><p>Menerapkan pemahaman mapping Bab 3 dan analyzer Bab 4 ke dalam penulisan kueri.</p>
<h4>Kesalahan umum</h4><p>Menggunakan `term` query dengan huruf kapital pada field `text` yang diindeks dengan `lowercase` token filter.</p>
  <p><strong>Sumber:</strong> Elastic Docs v8: Term-level Queries &amp; Full-text Queries.</p>
</details>
<details>
<summary><h3>C. Konstruksi `bool` Query: `must`, `should`, `filter`, `must_not`, dan `minimum_should_match`</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu merangkai logika boolean kompleks dan mengendalikan perilaku `should` saat dikombinasikan dengan `must` atau `filter`.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Perilaku jebakan `should`: wajib minimal 1 cocok jika tidak ada `must`/`filter`, tetapi menjadi opsional (hanya penambah skor) jika ada `must` atau `filter`</li>
<li>Menyetel `minimum_should_match` (angka absolut, persentase, atau ekspresi kondisional seperti `2&lt;-25%`)</li>
<li>Menyusun `bool` bersarang untuk logika `(A AND B) OR (C AND D)`</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>`minimum_should_match` = parameter penentu jumlah minimum klausa `should` yang harus terpenuhi agar dokumen lolos; `bool` Query = kompositor utama Query DSL untuk menggabungkan banyak sub-kueri.</p>
<h4>Rumus &amp; prosedur</h4><p>Jika sebuah `bool` query memiliki klausa `filter` sekaligus `should`, selalu tentukan `"minimum_should_match": 1` secara eksplisit jika minimal satu syarat `should` wajib dipenuhi.</p>
<h4>Contoh &amp; latihan</h4><p>Kasus: Kueri mencari produk kategori `'elektronik'` (`filter`) yang bermerek `'Samsung'` ATAU `'Sony'` (`should`). Tanpa `minimum_should_match: 1`, Elasticsearch mengembalikan seluruh produk elektronik (termasuk merek lain) karena adanya `filter` membuat `should` bernilai opsional (0 wajib). Uji pemahaman: Apa arti ekspresi `"minimum_should_match": "3&lt;75%"`? -&gt; Jika kueri memiliki 1–3 kata, semua wajib cocok; jika lebih dari 3 kata, minimal 75% (dibulatkan ke bawah) harus cocok.</p>
<h4>Batas Cakupan</h4><p>Cakupan: Logika boolean dan pengendalian kecocokan minimum di Query DSL.</p>
<h4>Keterkaitan</h4><p>Memperdalam struktur `bool` setelah memahami Query vs Filter Context pada Subbab A.</p>
<h4>Kesalahan umum</h4><p>Menganggap `should` selalu berarti 'OR wajib minimal satu' meskipun di dalam blok `bool` yang sama terdapat `filter` atau `must`.</p>
  <p><strong>Sumber:</strong> Elastic Docs v8: Boolean Query &amp; Minimum Should Match Parameter.</p>
</details>
<details>
<summary><h3>D. Paginasi Mendalam: `from`/`size`, `search_after` dengan PIT, dan Bahaya Deep Paging</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu memilih metode paginasi yang tepat serta menghindari beban memori kuadratik dari `from + size &gt; 10.000`.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Mengapa `from=9990&amp;size=10` pada 5 shard memaksa setiap shard mengurutkan 10.000 dokumen (total 50.000 di koordinator)</li>
<li>Batas default `index.max_result_window = 10000` dan alasan tidak menaikkannya sembarangan</li>
<li>Solusi `search_after` dikombinasikan dengan Point in Time (PIT) untuk paginasi dalam dan konsisten</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Deep Paging = penelusuran halaman hasil pencarian jauh ke belakang yang menyebabkan biaya CPU dan memori tumbuh linear per shard; Point in Time (PIT) = snapshot ringan status indeks sementara untuk menjaga konsistensi `search_after`.</p>
<h4>Rumus &amp; prosedur</h4><p>Gunakan `from/size` hanya untuk halaman UI dangkal (misal maks 1.000–10.000 hasil); gunakan `search_after` + `pit` dengan tie-breaker unik (`_shard_doc`) untuk ekspor atau infinite scroll.</p>
<h4>Contoh &amp; latihan</h4><p>Kasus: Layanan ekspor data log yang memakai `from/size` menembus halaman 1.000 memicu GC pause berat pada node koordinator. Beralih ke `POST /logs/_pit?keep_alive=1m` dan `search_after` dengan sort `["@timestamp", "_shard_doc"]` menjaga memori konstan di bawah 50 MB. Uji pemahaman: Mengapa `scroll` API tidak lagi direkomendasikan untuk paginasi mendalam di Elasticsearch 8.x? -&gt; Karena `pit` + `search_after` lebih ringan, mendukung indeks yang terus berubah secara lebih terisolasi, dan direkomendasikan resmi oleh Elastic.</p>
<h4>Batas Cakupan</h4><p>Cakupan: Strategi paginasi dangkal dan mendalam di Elasticsearch 8.x.</p>
<h4>Keterkaitan</h4><p>Melengkapi dasar Query DSL sebelum masuk ke kueri tingkat lanjut di Bab 7.</p>
<h4>Kesalahan umum</h4><p>Menaikkan `index.max_result_window` menjadi `1000000` untuk menghindari error tanpa mengganti metode paginasi ke `search_after`.</p>
  <p><strong>Sumber:</strong> Elastic Docs v8: Paginate Search Results (`from`/`size`, `search_after`, Point in Time).</p>
</details>
<details>
<summary><h3>E. Highlighting, Source Filtering (`_source`), dan Kueri Skrip yang Aman</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu menyoroti cuplikan kata cocok di hasil pencarian serta memangkas ukuran payload jaringan dengan `_source` filtering.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Konfigurasi `highlight` (`unified`, `plain`, `fvh`) untuk menampilkan cuplikan teks ber-tag `&lt;em&gt;`</li>
<li>Mengurangi beban bandwidth dengan `_source: ["judul", "harga"]` atau `_source: false` + `fields`</li>
<li>Batasan penggunaan `script` query (Painless) dan mengapa filter biner harus didahulukan sebelum skrip</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Unified Highlighter = highlighter default Elasticsearch berbasis Postings/Offsets untuk menandai kata cocok; Source Filtering = pembatasan field JSON yang dikembalikan dari `_source` dalam respons pencarian.</p>
<h4>Rumus &amp; prosedur</h4><p>Selalu sertakan `_source` filtering pada endpoint pencarian publik agar payload JSON hanya mengirim field yang benar-benar dirender di kartu UI.</p>
<h4>Contoh &amp; latihan</h4><p>Kasus: Dokumen artikel berita berukuran rata-rata 25 KB karena memuat `isi_lengkap`; menyetel `"_source": ["judul", "ringkasan", "tanggal"]` dan `highlight` pada `isi_lengkap` memangkas ukuran respons pencarian 20 artikel dari 500 KB menjadi 18 KB. Uji pemahaman: Parameter mapping apa yang mempercepat `highlight` pada teks sangat panjang? -&gt; `"index_options": "offsets"` pada field `text` agar Unified Highlighter tidak perlu menganalisis ulang teks saat waktu kueri.</p>
<h4>Batas Cakupan</h4><p>Cakupan: Penyajian hasil pencarian dan efisiensi respons jaringan.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 6 dengan teknik penyajian hasil Query DSL dasar.</p>
<h4>Kesalahan umum</h4><p>Mengambil seluruh `_source` dokumen berukuran ratusan kilobyte padahal halaman daftar hanya menampilkan judul dan harga.</p>
  <p><strong>Sumber:</strong> Elastic Docs v8: Highlighting &amp; Source Filtering.</p>
</details>
</details>

<details>
<summary><h2>Bab 7: Pencarian Kompleks: Phrase, Fuzzy, Multi-Match, Nested, dan Geospasial</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperluas kemampuan kueri Query DSL untuk skenario produksi: pencarian lintas-field dengan multi_match, kueri frasa dengan slop, pencarian toleran salah ketik yang aman, kueri nested dengan inner_hits, serta pencarian lokasi geospasial.</p>
<details>
<summary><h3>A. Pencarian Lintas Field: `multi_match` (`best_fields`, `most_fields`, `cross_fields`, `bool_prefix`)</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu memilih mode `multi_match` yang paling akurat untuk skenario pencarian judul+deskripsi vs alamat/nama orang.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Perbedaan `best_fields` (ambil skor tertinggi dari satu field, pakai `tie_breaker`) vs `most_fields` (jumlahkan skor banyak sub-field)</li>
<li>Cara kerja `cross_fields` untuk kueri yang kata-katanya tersebar di dua field berbeda (misal `kota: Bandung` dan `jalan: Braga`)</li>
<li>Mode `bool_prefix` dan `phrase_prefix` untuk kueri ketik-langsung di atas field `search_as_you_type`</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Best Fields = strategi `multi_match` yang menilai kecocokan terkuat pada satu field (dismax); Cross Fields = strategi yang memperlakukan beberapa field seolah satu field gabungan sambil tetap mempertahankan IDF per term.</p>
<h4>Rumus &amp; prosedur</h4><p>Gunakan `best_fields` dengan `tie_breaker: 0.3` untuk pencarian katalog umum (`judul^3`, `deskripsi`), dan gunakan `cross_fields` untuk pencarian alamat atau nama depan+belakang.</p>
<h4>Contoh &amp; latihan</h4><p>Kasus: Pengguna mencari `'Budi Jakarta'` pada indeks pelanggan yang memisah `nama` dan `kota`. Dengan `best_fields` + `operator: and`, tidak ada dokumen yang cocok karena `'Budi'` dan `'Jakarta'` tidak berada di satu field yang sama; beralih ke `cross_fields` langsung menemukan `'Budi'` di `'Jakarta'`. Uji pemahaman: Apa fungsi `tie_breaker` pada `best_fields`? -&gt; Menambahkan sebagian kecil (misal 0.3) skor dari field lain yang juga cocok sebagai pemecah seri saat skor field terbaik sama.</p>
<h4>Batas Cakupan</h4><p>Cakupan: Strategi kueri multi-field di Elasticsearch.</p>
<h4>Keterkaitan</h4><p>Melanjutkan kueri `match` tunggal dari Bab 6B ke pencarian multi-field.</p>
<h4>Kesalahan umum</h4><p>Menggunakan `most_fields` untuk kueri ber-`operator: and` lintas field terpisah seperti `nama_depan` dan `nama_belakang`.</p>
  <p><strong>Sumber:</strong> Elastic Docs v8: Multi-match Query (`best_fields`, `most_fields`, `cross_fields`).</p>
</details>
<details>
<summary><h3>B. Pencarian Frasa, Kedekatan Kata (`slop`), dan `match_phrase_prefix`</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu mencocokkan urutan kata persis maupun toleran sisipan kata memakai `match_phrase` dan parameter `slop`.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Bagaimana `match_phrase` memanfaatkan data `positions` di Postings List untuk memverifikasi urutan kata</li>
<li>Peran `slop` dalam mengizinkan jarak perpindahan posisi antar-kata (termasuk pertukaran urutan kata dengan biaya slop 2)</li>
<li>Optimasi kinerja frasa panjang dengan `index_phrases` (shingle 2-kata terindeks otomatis)</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Slop = jumlah maksimum pergeseran posisi yang diizinkan agar kata-kata dalam `match_phrase` saling berdekatan; Index Phrases = opsi mapping yang mengindeks pasangan kata berurutan untuk mempercepat kueri frasa hingga 10x.</p>
<h4>Rumus &amp; prosedur</h4><p>Kombinasikan `match` utama dengan `should: match_phrase` ber-`slop: 2` untuk mendongkrak skor dokumen yang memuat kata kunci secara berdekatan tanpa menyingkirkan hasil relevan lain.</p>
<h4>Contoh &amp; latihan</h4><p>Kasus: Pencarian `'sepatu lari'` harus menempatkan produk `'Sepatu Lari Pria'` di atas `'Sepatu Santai untuk Jalan dan Lari'`. Menambahkan klausa `should` berisi `match_phrase` dengan `slop: 1` menaikkan peringkat kecocokan frasa persis ke urutan teratas. Uji pemahaman: Mengapa kueri `match_phrase` gagal jika pada mapping field kita menyetel `"index_options": "docs"`? -&gt; Karena `docs` hanya menyimpan ID dokumen tanpa posisi kata (`positions`), sehingga urutan kata tidak bisa diperiksa.</p>
<h4>Batas Cakupan</h4><p>Cakupan: Pencarian frasa dan kedekatan posisi kata.</p>
<h4>Keterkaitan</h4><p>Melengkapi teknik relevansi multi-field Subbab A.</p>
<h4>Kesalahan umum</h4><p>Memakai `match_phrase` secara kaku sebagai filter `must` tunggal tanpa toleransi `slop` pada pencarian konsumen umum.</p>
  <p><strong>Sumber:</strong> Elastic Docs v8: Match Phrase Query &amp; `index_phrases` Mapping Parameter.</p>
</details>
<details>
<summary><h3>C. Toleransi Salah Ketik (`fuzziness`), Wildcard, dan Regexp Tanpa Membunuh Klaster</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu menerapkan pencarian toleran salah ketik (`AUTO` Levenshtein distance) secara aman dan menghindari ledakan ekspansi `wildcard` awal.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Cara kerja Levenshtein edit distance pada parameter `fuzziness: "AUTO"` (0 edit untuk 1–2 huruf, 1 edit untuk 3–5 huruf, 2 edit untuk &gt;5 huruf)</li>
<li>Peran `prefix_length` (default `0`, disarankan `1`–`2`) untuk memangkas jutaan term kandidat di FST</li>
<li>Mengapa `wildcard` dengan awalan `*kata` memindai seluruh Term Dictionary dan alternatif `wildcard` field type</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Fuzziness = toleransi jarak edit karakter (sisip, hapus, ganti, tukar bersebelahan) berbasis Levenshtein Automaton; `prefix_length` = jumlah karakter awal yang wajib sama persis sebelum fuzziness diterapkan.</p>
<h4>Rumus &amp; prosedur</h4><p>Selalu gunakan `"fuzziness": "AUTO"` bersama `"prefix_length": 1` pada kueri pencarian pengguna agar salah ketik huruf belakang ditoleransi tanpa memicu ekspansi term FST berlebih.</p>
<h4>Contoh &amp; latihan</h4><p>Kasus: Pengguna mengetik `'laptop asuss'` dan tidak menemukan `'laptop asus'`; dengan `fuzziness: "AUTO"` dan `prefix_length: 1`, kueri langsung mencocokkan `'asus'` dalam 12 ms. Sementara untuk pencarian substring log `*TimeoutException*`, tim memakai tipe field khusus `wildcard` (n-gram 3-karakter internal) daripada `text`/`keyword` wildcard biasa. Uji pemahaman: Mengapa `prefix_length: 1` sangat membantu performa kueri fuzzy? -&gt; Karena FST hanya perlu menelusuri cabang kamus yang berawalan huruf pertama yang sama, bukan seluruh huruf abjad.</p>
<h4>Batas Cakupan</h4><p>Cakupan: Pencarian perkiraan (fuzzy) dan pencocokan pola aman.</p>
<h4>Keterkaitan</h4><p>Menjawab kebutuhan salah ketik pengguna setelah menguasai frasa di Subbab B.</p>
<h4>Kesalahan umum</h4><p>Mengizinkan kueri `regexp` atau `wildcard` berawalan `*` dari input bebas pengguna di field `keyword` jutaan dokumen.</p>
  <p><strong>Sumber:</strong> Elastic Docs v8: Fuzziness, Wildcard Query, and Wildcard Field Type.</p>
</details>
<details>
<summary><h3>D. Mengkueri Dokumen Terstruktur: `nested` Query, `inner_hits`, dan `has_child`/`has_parent`</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu menulis kueri yang menjaga korelasi atribut di dalam array `nested` serta mengekstrak elemen array spesifik yang cocok lewat `inner_hits`.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Sintaks wajib `nested` query (`path`, sub-query, dan `score_mode`: `avg`, `max`, `sum`, `none`)</li>
<li>Menggunakan `inner_hits` agar respons hanya menampilkan varian spesifik yang lolos filter dalam array besar</li>
<li>Kueri `has_child` dan `has_parent` pada relasi `join` beserta implikasi performanya (global ordinals)</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>`inner_hits` = opsi pada kueri `nested` atau `join` untuk mengembalikan sub-dokumen spesifik yang cocok di dalam dokumen induk; `score_mode` = cara menggabungkan skor dari banyak elemen nested yang cocok menjadi skor induk.</p>
<h4>Rumus &amp; prosedur</h4><p>Gunakan `inner_hits` ketika produk memiliki puluhan varian agar UI langsung mengetahui varian mana (misalnya warna biru ukuran L) yang memenuhi kriteria kueri.</p>
<h4>Contoh &amp; latihan</h4><p>Kasus: Produk kemeja memiliki 20 varian warna-ukuran di field `nested` bernama `varian`. Kueri mencari `varian.warna: 'biru'` AND `varian.stok &gt; 0` dengan `inner_hits: {size: 3}` sehingga aplikasi langsung menyorot 3 varian biru yang tersedia tanpa mem-parsing ulang 20 varian di sisi klien. Uji pemahaman: Apa yang terjadi jika Anda mengkueri `varian.warna` memakai `term` biasa tanpa pembungkus `nested`? -&gt; Kueri akan mengembalikan 0 dokumen karena dokumen nested disimpan tersembunyi di blok terpisah dari dokumen induk.</p>
<h4>Batas Cakupan</h4><p>Cakupan: Kueri relasional di atas tipe `nested` dan `join`.</p>
<h4>Keterkaitan</h4><p>Menindaklanjuti desain skema relasi yang dibuat pada Bab 3C.</p>
<h4>Kesalahan umum</h4><p>Menggunakan `has_child` pada jutaan dokumen dengan pembaruan sangat tinggi tanpa mengevaluasi ulang apakah denormalisasi lebih tepat.</p>
  <p><strong>Sumber:</strong> Elastic Docs v8: Nested Query, Inner Hits, and Has Child / Has Parent Queries.</p>
</details>
<details>
<summary><h3>E. Pencarian Geospasial: `geo_point`, `geo_distance`, `geo_bounding_box`, dan Urutan Jarak</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu memodelkan koordinat lokasi (`geo_point`) dan menjalankan pencarian radius (`geo_distance`) maupun area peta (`geo_bounding_box`) berbasis BKD Tree.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Format penyimpanan `geo_point` (lat/lon object, string, array `[lon, lat]`, geohash)</li>
<li>Performa `geo_bounding_box` (persegi panjang) vs `geo_distance` (lingkaran radius) di atas BKD Tree</li>
<li>Mengurutkan hasil berdasarkan jarak terdekat (`_geo_distance` sort) dengan opsi `distance_type: plane` vs `arc`</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>`geo_point` = tipe field untuk pasangan garis lintang dan bujur yang diindeks memakai BKD Tree; `geo_distance` = filter dokumen dalam radius jarak tertentu dari titik pusat pengguna.</p>
<h4>Rumus &amp; prosedur</h4><p>Terapkan `geo_bounding_box` sebagai filter awal pada aplikasi peta interaktif sebelum menghitung pengurutan jarak `_geo_distance` memakai `distance_type: plane` untuk area dalam kota.</p>
<h4>Contoh &amp; latihan</h4><p>Kasus: Fitur pencarian restoran terdekat dalam radius 5 km di Jakarta memakai `geo_distance` di `bool.filter` dengan `"distance": "5km"` dan diurutkan berdasarkan `_geo_distance` (`unit: "km"`), berjalan di bawah 15 ms untuk 400 ribu gerai. Uji pemahaman: Urutan koordinat apa yang dipakai jika Anda mengirim `geo_point` dalam format array JSON? -&gt; `[longitude, latitude]` (bujur dulu baru lintang, sesuai standar GeoJSON), berkebalikan dengan string `"lat,lon"`.</p>
<h4>Batas Cakupan</h4><p>Cakupan: Pencarian lokasi dan pengurutan geospasial.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 7 sebelum masuk ke analitik agregasi pada Bab 8.</p>
<h4>Kesalahan umum</h4><p>Memakai tipe `float` terpisah untuk `lat` dan `lon` alih-alih `geo_point`, sehingga kehilangan akselerasi BKD Tree geospasial dan fungsi jarak bawaan.</p>
  <p><strong>Sumber:</strong> Elastic Docs v8: Geo-point Field Type, Geo-distance Query, and Geo-bounding-box Query.</p>
</details>
</details>

<details>
<summary><h2>Bab 8: Agregasi Analitik: Bucket, Metric, Pipeline Aggregations, dan Global Ordinals</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas mesin analitik Elasticsearch 8.x: taksonomi agregasi, bucket date_histogram/terms, metrik aproksimasi HyperLogLog++ dan t-digest, pipeline aggregations, paginasi composite, serta optimasi global ordinals dan post_filter.</p>
<details>
<summary><h3>A. Taksonomi Agregasi: Bucket, Metric, Pipeline, dan Matrix Aggregations</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu membedakan empat kategori agregasi Elasticsearch serta menyetel `size: 0` saat hanya membutuhkan hasil analitik tanpa daftar dokumen.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Peran Bucket (`terms`, `date_histogram`, `range`) untuk mengelompokkan dokumen dan Metric (`avg`, `sum`, `stats`) untuk menghitung nilai</li>
<li>Pipeline Aggregations (`derivative`, `moving_fn`, `bucket_script`) yang memproses output agregasi lain</li>
<li>Optimasi `size: 0` agar Elasticsearch tidak mengambil dan menyusun `_source` dokumen bila hanya grafik/faset yang dibutuhkan</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Bucket Aggregation = pengelompokan dokumen ke dalam wadah berdasarkan kriteria nilai atau rentang; Metric Aggregation = perhitungan statistik di dalam setiap bucket atau seluruh hasil kueri.</p>
<h4>Rumus &amp; prosedur</h4><p>Selalu setel `"size": 0` pada permintaan dasbor analitik murni agar shard query cache dapat aktif dan fase fetch `_source` dilewati.</p>
<h4>Contoh &amp; latihan</h4><p>Kasus: Halaman katalog menampilkan daftar produk sekaligus filter faset merek dan rentang harga dalam satu kueri `aggregations`. Untuk dasbor admin yang hanya merender grafik harian, menyetel `size: 0` memangkas latensi dari 95 ms ke 14 ms. Uji pemahaman: Bagaimana cakupan dokumen yang diagregasi jika kita memakai `bool.filter` di level kueri? -&gt; Agregasi hanya menghitung dokumen yang lolos dari kueri utama (termasuk `bool.filter`), kecuali jika memakai `global` aggregation.</p>
<h4>Batas Cakupan</h4><p>Cakupan: Fondasi dan kategori agregasi analitik di Elasticsearch 8.x.</p>
<h4>Keterkaitan</h4><p>Memulai pembahasan analitik setelah menguasai kueri pencarian di Bab 6–7.</p>
<h4>Kesalahan umum</h4><p>Menjalankan agregasi dasbor dengan default `size: 10` padahal 10 dokumen hits tersebut dibuang oleh kode frontend.</p>
  <p><strong>Sumber:</strong> Elastic Docs v8: Aggregations Overview &amp; Shard Request Cache.</p>
</details>
<details>
<summary><h3>B. Agregasi Bucket Populer: `terms`, `date_histogram`, `range`, dan `filters`</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu menyusun faset kategori, grafik deret waktu (`calendar_interval` vs `fixed_interval`), dan pengelompokan rentang kustom.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Perbedaan `calendar_interval` (`1d`, `1M` sadar zona waktu/kabisat) vs `fixed_interval` (`1h`, `5m`) pada `date_histogram`</li>
<li>Memahami `doc_count_error_upper_bound` dan `sum_other_doc_count` pada `terms` aggregation lintas banyak shard</li>
<li>Menggunakan `filters` (jamak) untuk membuat beberapa bucket kueri kustom sekaligus dalam satu lintasan</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>`date_histogram` = agregasi bucket berbasis interval waktu dengan dukungan `time_zone`; `shard_size` = jumlah bucket teratas yang diminta dari setiap shard sebelum digabung di koordinator untuk meningkatkan akurasi `terms` aggregation.</p>
<h4>Rumus &amp; prosedur</h4><p>Sertakan parameter `time_zone` (misalnya `"Asia/Jakarta"` atau `"+07:00"`) pada `date_histogram` agar pengelompokan harian sesuai jam lokal pengguna, bukan UTC.</p>
<h4>Contoh &amp; latihan</h4><p>Kasus: Grafik transaksi harian di Indonesia tampak bergeser ke hari sebelumnya pada transaksi pukul 00:00–06:59 WIB karena `date_histogram` memakai UTC default; menambahkan `"time_zone": "+07:00"` meluruskan grafik secara instan. Uji pemahaman: Mengapa `terms` aggregation pada 10 shard bisa menghasilkan angka `doc_count` yang sedikit meleset pada urutan ke-9 dan ke-10? -&gt; Karena tiap shard hanya mengirim `shard_size` bucket teratas miliknya, sehingga term yang berada di peringkat 15 pada satu shard mungkin terlewat saat penggabungan global.</p>
<h4>Batas Cakupan</h4><p>Cakupan: Bucket aggregations utama untuk faset dan deret waktu.</p>
<h4>Keterkaitan</h4><p>Mendalami kategori Bucket dari taksonomi Subbab A.</p>
<h4>Kesalahan umum</h4><p>Memakai `terms` aggregation dengan `size: 100000` untuk mengekspor seluruh nilai unik, yang memicu lonjakan memori koordinator.</p>
  <p><strong>Sumber:</strong> Elastic Docs v8: Terms Aggregation &amp; Date Histogram Aggregation.</p>
</details>
<details>
<summary><h3>C. Agregasi Metrik dan Aproksimasi Skala Besar: `cardinality` (HyperLogLog++) dan `percentiles` (t-digest)</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu menghitung jumlah pengguna unik (`cardinality`) dan latensi p95/p99 (`percentiles`) pada miliaran dokumen dengan memori konstan.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Mengapa menghitung `COUNT(DISTINCT)` eksak di sistem terdistribusi mahal, dan bagaimana HyperLogLog++ (`cardinality`) menyelesaikannya</li>
<li>Penyetelan `precision_threshold` (default 3000, maks 40000) untuk menyeimbangkan akurasi vs konsumsi RAM</li>
<li>Menghitung persentil p50/p95/p99 secara aproksimasi dengan algoritma `t-digest` pada `percentiles` aggregation</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>HyperLogLog++ = algoritma probabilistik untuk memperkirakan jumlah nilai unik dengan memori tetap (~10–300 KB); t-digest = struktur data ringkas untuk menghitung persentil ekor (p95, p99) secara akurat.</p>
<h4>Rumus &amp; prosedur</h4><p>Gunakan `cardinality` dengan `precision_threshold: 10000` untuk menghitung Daily Active Users (DAU) pada ratusan juta log tanpa menghabiskan RAM klaster.</p>
<h4>Contoh &amp; latihan</h4><p>Kasus: Tim SRE memantau latensi p99 API dari 200 juta log per hari memakai `"percentiles": {"field": "durasi_ms", "percents": [50, 95, 99]}` yang dieksekusi dalam 40 ms berkat t-digest di `doc_values`. Uji pemahaman: Berapa batas aman `precision_threshold` pada `cardinality`? -&gt; Elasticsearch membatasi maksimal `40000` (sekitar 320 KB memori per agregasi per shard); di atas `precision_threshold`, kesalahan standar masih di bawah 1–2%.</p>
<h4>Batas Cakupan</h4><p>Cakupan: Agregasi statistik dan algoritma aproksimasi memori-terbatas.</p>
<h4>Keterkaitan</h4><p>Melengkapi bucket aggregations Subbab B dengan metrik statistik terukur.</p>
<h4>Kesalahan umum</h4><p>Menaikkan `precision_threshold` ke `40000` pada puluhan sub-agregasi bersarang sekaligus sehingga penggunaan RAM meledak.</p>
  <p><strong>Sumber:</strong> Elastic Docs v8: Cardinality Aggregation &amp; Percentiles Aggregation.</p>
</details>
<details>
<summary><h3>D. Pipeline Aggregations dan Analisis Deret Waktu (`buckets_path`, `gap_policy`)</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu merangkai output satu agregasi menjadi input agregasi berikutnya untuk menghitung rasio error, pertumbuhan kumulatif, dan turunan.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Sintaks `buckets_path` untuk menunjuk metrik di dalam bucket (`"total_err&gt;err_count"` atau `_count`)</li>
<li>Menghitung metrik turunan antar-bucket: `bucket_script` (rasio error = error / total), `cumulative_sum`, dan `derivative`</li>
<li>Penanganan bucket kosong menggunakan `gap_policy`: `skip` vs `insert_zeros`</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Pipeline Aggregation = agregasi tingkat kedua yang bekerja di atas pohon hasil agregasi lain, bukan memindai dokumen langsung; `buckets_path` = alamat jalur menuju metrik sumber di pohon agregasi.</p>
<h4>Rumus &amp; prosedur</h4><p>Setel `"gap_policy": "insert_zeros"` pada `date_histogram` saat menghitung rata-rata bergerak (`moving_fn`) metrik trafik/error agar jam tanpa kejadian tidak dilewati begitu saja.</p>
<h4>Contoh &amp; latihan</h4><p>Kasus: Dasbor SRE menghitung persentase error HTTP 5xx per menit dengan menggabungkan `date_histogram`, dua bucket `filter` (`5xx` dan `all`), lalu `bucket_script` dengan rumus `"params.err / params.all * 100"`. Uji pemahaman: Mengapa pipeline aggregation harus ditempatkan di dalam parent `date_histogram` untuk `bucket_script`, bukan di root jika ingin dihitung per menit? -&gt; Karena `bucket_script` (sibling/parent) beroperasi pada setiap bucket di dalam `date_histogram` tempat ia didefinisikan.</p>
<h4>Batas Cakupan</h4><p>Cakupan: Komputasi lanjutan di atas hasil agregasi.</p>
<h4>Keterkaitan</h4><p>Memperdalam kategori Pipeline dari taksonomi Subbab A.</p>
<h4>Kesalahan umum</h4><p>Menarik seluruh data agregasi mentah ke backend aplikasi hanya untuk membagi dua kolom atau menghitung `cumulative_sum`.</p>
  <p><strong>Sumber:</strong> Elastic Docs v8: Pipeline Aggregations &amp; Bucket Script Aggregation.</p>
</details>
<details>
<summary><h3>E. Paginasi Kardinalitas Tinggi dengan `composite` Aggregation dan `random_sampler`</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu menelusuri jutaan kombinasi bucket tanpa kehabisan memori memakai `composite`, serta mempercepat analitik kasar lewat `random_sampler`.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Mengapa `terms` bersarang (`terms` di dalam `terms`) berisiko meledakkan jumlah bucket dan memori koordinator</li>
<li>Cara kerja `composite` aggregation dengan kursor `after` untuk menelusuri seluruh kombinasi bucket dengan memori konstan</li>
<li>Mempercepat agregasi eksplorasi pada miliaran dokumen hingga 10–100x memakai `random_sampler` (Elasticsearch 8.2+)</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Composite Aggregation = agregasi multi-sumber terurut yang memaginasi bucket menggunakan token `after_key` dengan memori konstan; `random_sampler` = agregasi sampling acak cepat sebelum sub-agregasi berjalan.</p>
<h4>Rumus &amp; prosedur</h4><p>Gunakan `composite` saat Anda harus mengekspor seluruh pasangan `(merchant_id, kategori)` dari jutaan data, bukan menaikkan `size` pada `terms` bersarang.</p>
<h4>Contoh &amp; latihan</h4><p>Kasus: Laporan bulanan harus menghitung total transaksi untuk 500 ribu merchant aktif. Menggunakan `terms` dengan `size: 500000` memicu `circuit_breaking_exception`; beralih ke `composite` dengan `size: 5000` per halaman dan `after_key` menyelesaikan ekspor dengan aman. Uji pemahaman: Apa syarat penggunaan `random_sampler` yang tepat? -&gt; Digunakan ketika tren/proporsi statistik perkiraan sudah memadai (bukan untuk laporan akuntansi eksak).</p>
<h4>Batas Cakupan</h4><p>Cakupan: Penanganan kardinalitas tinggi dan sampling pada agregasi.</p>
<h4>Keterkaitan</h4><p>Menyelesaikan tantangan skalabilitas agregasi di produksi.</p>
<h4>Kesalahan umum</h4><p>Menumpuk 4 level `terms` aggregation bersarang dengan `size: 1000` di setiap level (potensi $10^{12}$ bucket).</p>
  <p><strong>Sumber:</strong> Elastic Docs v8: Composite Aggregation &amp; Random Sampler Aggregation.</p>
</details>
<details>
<summary><h3>F. Optimasi Agregasi: `eager_global_ordinals`, `execution_hint`, dan `post_filter`</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu meminimalkan latensi agregasi pada field `keyword` melalui pemanasan Global Ordinals dan memisahkan filter hasil dari hitungan faset dengan `post_filter`.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Cara kerja Global Ordinals untuk memetakan string `keyword` ke integer berurutan lintas segmen shard</li>
<li>Kapan mengaktifkan `eager_global_ordinals: true` pada mapping untuk menghindari lonjakan latensi pada kueri pertama setelah refresh</li>
<li>Memakai `post_filter` pada toko online agar mencentang satu filter merek tidak menghilangkan daftar opsi merek lain di panel faset</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Global Ordinals = struktur pemetaan tingkat shard dari nilai unik `keyword` ke angka integer agar agregasi bekerja cepat pada angka; `post_filter` = filter yang dijalankan setelah agregasi selesai dihitung sehingga faset tetap utuh.</p>
<h4>Rumus &amp; prosedur</h4><p>Aktifkan `eager_global_ordinals: true` hanya pada field `keyword` yang sangat sering diagregasi di indeks pencarian aktif (bukan pada indeks write-only log).</p>
<h4>Contoh &amp; latihan</h4><p>Kasus: Di situs belanja, saat pengguna mencentang filter merek `'Nike'`, panel kiri harus tetap menampilkan merek `'Adidas'` dan `'Puma'` beserta jumlah produknya agar pengguna bisa berganti pilihan. Menaruh filter `'Nike'` di `post_filter` (bukan `bool.filter`) menjaga hitungan faset tetap lengkap. Uji pemahaman: Apa biaya mengaktifkan `eager_global_ordinals: true` pada semua field `keyword`? -&gt; Setiap kali segmen di-refresh (default 1 detik), proses refresh melambat karena harus membangun ulang tabel ordinals meskipun field tersebut tidak sedang diagregasi.</p>
<h4>Batas Cakupan</h4><p>Cakupan: Penyetelan performa internal agregasi dan pola faset UI.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 8 sebelum masuk ke arsitektur klaster terdistribusi di Bab 9.</p>
<h4>Kesalahan umum</h4><p>Menggunakan `post_filter` padahal tidak membutuhkan faset yang utuh, sehingga kehilangan kesempatan memangkas dokumen lebih awal sebelum agregasi.</p>
  <p><strong>Sumber:</strong> Elastic Docs v8: Eager Global Ordinals &amp; Post Filter.</p>
</details>
</details>

<details>
<summary><h2>Bab 9: Arsitektur Klaster Terdistribusi: Node Roles, Shard, Replica, dan Routing</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedah arsitektur terdistribusi Elasticsearch: pemisahan peran node dan kuorum master, penentuan ukuran shard sehat, custom routing multi-tenant, protokol baca-tulis serta status Green/Yellow/Red, hingga disk watermarks dan shrink/split API.</p>
<details>
<summary><h3>A. Peran Node dalam Klaster Elasticsearch: Master, Data Tiers, dan Coordinating</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu memisahkan peran node di klaster produksi (`master`, `data_hot`, `data_warm`, `data_cold`, `ingest`, `coordinating`) demi stabilitas.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Tugas node `master`: mengelola Cluster State, alokasi shard, dan pemilihan pemimpin melalui kuorum Raft-like</li>
<li>Aturan kuorum ganjil (minimal 3 dedicated master-eligible nodes) untuk mencegah split-brain</li>
<li>Pemisahan node `data` berdasarkan tier performa (Hot NVMe vs Warm/Cold) dan node `coordinating-only` untuk agregasi berat</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Cluster State = metadata global klaster (daftar indeks, mapping, lokasi shard) yang dikelola node Master; Dedicated Master Node = node ringan yang hanya mengurus koordinasi klaster tanpa beban kueri data atau indexing.</p>
<h4>Rumus &amp; prosedur</h4><p>Selalu jalankan tepat 3 node `master` terdedikasi pada klaster menengah-besar agar lonjakan kueri atau GC pause pada node `data` tidak memicu hilangnya stabilitas klaster.</p>
<h4>Contoh &amp; latihan</h4><p>Kasus: Klaster 6 node yang memberi semua peran (`master` + `data` + `ingest`) ke semua node mengalami instabilitas setiap kali ada agregasi berat yang memicu GC pause 15 detik pada node yang kebetulan menjadi Master aktif. Memisahkan 3 node master kecil (4 GB RAM) menstabilkan klaster. Uji pemahaman: Mengapa jumlah node master-eligible disarankan ganjil (3 atau 5) dan bukan 2? -&gt; Karena kuorum membutuhkan mayoritas mutlak $\lfloor N/2 \rfloor + 1$; pada 2 node, kuorumnya adalah 2, sehingga jika 1 node mati seluruh klaster berhenti bekerja.</p>
<h4>Batas Cakupan</h4><p>Cakupan: Topologi node dan kuorum klaster Elasticsearch 8.x.</p>
<h4>Keterkaitan</h4><p>Memulai pembahasan arsitektur terdistribusi setelah menguasai operasi satu indeks.</p>
<h4>Kesalahan umum</h4><p>Menjalankan klaster produksi dengan hanya 2 node `master-eligible` lalu mengira klaster memiliki High Availability.</p>
  <p><strong>Sumber:</strong> Elastic Docs v8: Node Roles &amp; High Availability Master Quorum.</p>
</details>
<details>
<summary><h3>B. Primary Shard, Replica Shard, dan Penentuan Jumlah Shard Optimal</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu menentukan ukuran dan jumlah primary shard berdasarkan target 10–50 GB per shard serta mengatur jumlah replica untuk ketersediaan dan throughput baca.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Hubungan Primary Shard (menentukan kapasitas maksimal penskalaan horizontal indeks) dan Replica Shard (failover + paralelisme baca)</li>
<li>Patokan ukuran sehat per shard: 10 GB hingga 50 GB (dan maksimal ~200 juta dokumen) pada Elasticsearch 8.x</li>
<li>Dampak oversharding: setiap shard adalah instans Lucene utuh yang memakan file descriptor, RAM FST, dan thread</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Primary Shard = partisi fisik independen tempat dokumen pertama kali diindeks; Replica Shard = salinan sinkron dari primary shard yang ditempatkan di node berbeda untuk toleransi kegagalan dan pembacaan paralel.</p>
<h4>Rumus &amp; prosedur</h4><p>Hindari oversharding: untuk indeks berukuran total 20 GB, cukup gunakan `number_of_shards: 1` dengan `number_of_replicas: 1`, bukan 5 primary shard default lama.</p>
<h4>Contoh &amp; latihan</h4><p>Kasus: Klaster log membuat indeks harian berukuran hanya 300 MB per hari dengan 5 primary shard + 1 replica = 10 shard/hari. Dalam 1 tahun terdapat 3.650 shard kecil yang menghabiskan 80% heap JVM hanya untuk metadata segmen. Mengubah ke 1 primary shard dan memakai ILM rollover per 30 GB memangkas jumlah shard hingga 95%. Uji pemahaman: Dapatkah kita mengubah `number_of_shards` indeks yang sudah berjalan hanya lewat `_settings`? -&gt; Tidak secara langsung; mengubah jumlah primary shard memerlukan `_reindex`, `_split`, atau `_shrink`.</p>
<h4>Batas Cakupan</h4><p>Cakupan: Desain sharding, sizing, dan pencegahan oversharding.</p>
<h4>Keterkaitan</h4><p>Menjelaskan konsep shard yang sebelumnya memengaruhi IDF pada Bab 5C.</p>
<h4>Kesalahan umum</h4><p>Membuat indeks baru dengan `number_of_shards: 10` untuk dataset berukuran hanya beberapa gigabyte.</p>
  <p><strong>Sumber:</strong> Elastic Docs v8: Size Your Shards &amp; Shard Limits.</p>
</details>
<details>
<summary><h3>C. Mekanisme Document Routing dan Custom Routing untuk Multi-Tenant</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu memahami rumus hashing `_id` ke shard tujuan dan memanfaatkan parameter `routing` untuk mempercepat kueri multi-tenant.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Rumus routing default: `shard_num = hash(_routing) % number_of_primary_shards` (di mana default `_routing` adalah `_id`)</li>
<li>Cara kerja custom `routing=&lt;tenant_id&gt;` saat indexing dan searching agar kueri hanya menyentuh 1 shard, bukan broadcast ke semua shard</li>
<li>Risiko hot-spotting jika satu tenant memiliki data jauh lebih besar daripada tenant lain</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Document Routing = pemetaan deterministik dokumen ke primary shard tertentu; Custom Routing = penentuan nilai kunci routing eksplisit (seperti `organisasi_id`) untuk mengumpulkan data satu tenant di satu shard.</p>
<h4>Rumus &amp; prosedur</h4><p>Gunakan `routing` eksplisit pada indeks multi-tenant berjumlah shard banyak jika distribusi ukuran antar-tenant relatif seimbang, dan pertimbangkan `index.routing_partition_size` untuk tenant raksasa.</p>
<h4>Contoh &amp; latihan</h4><p>Kasus: Aplikasi SaaS menyimpan dokumen 10.000 perusahaan dalam satu indeks berkapasitas 20 shard. Dengan menyertakan `?routing=company_42` saat indexing dan searching, setiap pencarian hanya dieksekusi di 1 shard alih-alih 20 shard, meningkatkan kapasitas QPS hingga 15x. Uji pemahaman: Apa yang terjadi jika Anda mengindeks dokumen dengan `?routing=tenantA` tetapi lupa menyertakan `routing` saat memperbarui atau menghapus dokumen tersebut? -&gt; Operasi update/delete bisa salah sasaran ke shard lain dan gagal menemukan dokumen atau menciptakan duplikat.</p>
<h4>Batas Cakupan</h4><p>Cakupan: Distribusi dokumen dan optimasi kueri berbasis routing.</p>
<h4>Keterkaitan</h4><p>Mendalami alur distribusi dokumen di antara shard yang dibahas pada Subbab B.</p>
<h4>Kesalahan umum</h4><p>Memakai `routing` berdasarkan `tenant_id` ketika 1 tenant raksasa menyumbang 70% total data, sehingga satu shard penuh sesak sementara shard lain kosong.</p>
  <p><strong>Sumber:</strong> Elastic Docs v8: Routing Field &amp; Index Routing Partition Size.</p>
</details>
<details>
<summary><h3>D. Alur Penulisan dan Pembacaan Terdistribusi serta Status Kesehatan Klaster (Green/Yellow/Red)</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu melacak alur eksekusi tulis (primary -&gt; replica) dan baca (adaptive replica selection) serta mendiagnosis status klaster `yellow` dan `red`.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Alur penulisan terdistribusi: koordinator -&gt; primary shard -&gt; paralel ke in-sync replicas -&gt; ACK ke klien</li>
<li>Adaptive Replica Selection (ARS) untuk memilih salinan shard tercepat saat membaca</li>
<li>Diagnosis cepat `GET /_cluster/health` dan `GET /_cluster/allocation/explain`: `green` vs `yellow` (replica belum teralokasi) vs `red` (primary hilang)</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>In-Sync Copies = salinan shard (primary + replica) yang dijamin sinkron oleh Master; Adaptive Replica Selection = pemilihan otomatis node teringan oleh koordinator berdasarkan antrean dan waktu respons.</p>
<h4>Rumus &amp; prosedur</h4><p>Jika klaster berstatus `yellow` atau `red`, langsung jalankan `GET /_cluster/allocation/explain` untuk membaca alasan persis mengapa shard gagal dialokasikan (misal disk watermark 85% terlampaui).</p>
<h4>Contoh &amp; latihan</h4><p>Kasus: Klaster 1-node di lingkungan development berstatus `yellow` karena template indeks default menetapkan `number_of_replicas: 1`, sementara replica tidak boleh ditempatkan di node yang sama dengan primary-nya. Menyetel `number_of_replicas: 0` di dev mengubah status menjadi `green`. Uji pemahaman: Apakah klaster berstatus `yellow` masih bisa melayani baca dan tulis? -&gt; Masih bisa secara penuh karena seluruh primary shard aktif (`green`), namun klaster tidak memiliki toleransi kegagalan untuk shard yang replicanya belum teralokasi.</p>
<h4>Batas Cakupan</h4><p>Cakupan: Protokol replikasi, pembacaan adaptif, dan triase status klaster.</p>
<h4>Keterkaitan</h4><p>Melengkapi pemahaman operasional klaster terdistribusi.</p>
<h4>Kesalahan umum</h4><p>Mengabaikan status `yellow` di klaster produksi selama berminggu-minggu hingga satu node rusak dan menyebabkan kehilangan data (`red`).</p>
  <p><strong>Sumber:</strong> Elastic Docs v8: Cluster Health API, Allocation Explain API, &amp; Adaptive Replica Selection.</p>
</details>
<details>
<summary><h3>E. Disk Watermarks, Split, Shrink, dan Rebalancing Shard Aman</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu mengantisipasi `flood_stage` read-only block saat disk penuh serta mengubah jumlah shard secara aman menggunakan `_shrink` dan `_split`.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Tiga ambang batas disk default: `low` (85%: stop alokasi baru), `high` (90%: pindahkan shard), `flood_stage` (95%: indeks jadi `read_only_allow_delete`)</li>
<li>Mengurangi jumlah shard indeks lama dengan `_shrink` API sebelum memindahkannya ke tier Warm/Cold</li>
<li>Membuka kunci indeks `read_only_allow_delete` setelah ruang disk dibersihkan</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Flood Stage Watermark = batas pemakaian disk 95% yang otomatis mengunci indeks menjadi `read_only_allow_delete` untuk mencegah korupsi data; Shrink API = operasi penyusutan jumlah primary shard ke faktor pembaginya.</p>
<h4>Rumus &amp; prosedur</h4><p>Pantau penggunaan disk sejak 75% dan siapkan pembersihan ILM otomatis jauh sebelum menyentuh batas `low` 85%.</p>
<h4>Contoh &amp; latihan</h4><p>Kasus: Disk salah satu node data mencapai 96% karena lonjakan log error; Elasticsearch mengunci seluruh indeks dengan error `FORBIDDEN/12/index read-only / allow delete`. Setelah menghapus indeks lama dan menyetel `index.blocks.read_only_allow_delete: null`, penulisan kembali pulih. Uji pemahaman: Apa syarat matematis agar indeks dengan 6 primary shard bisa di-`_shrink`? -&gt; Jumlah shard target harus merupakan faktor pembagi dari 6 (yaitu 3, 2, atau 1) dan seluruh shard harus dikumpulkan sementara di satu node.</p>
<h4>Batas Cakupan</h4><p>Cakupan: Proteksi kapasitas disk dan resharding tanpa reindex penuh.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 9 sebelum masuk ke otomatisasi siklus hidup indeks (ILM) di Bab 10.</p>
<h4>Kesalahan umum</h4><p>Menghapus data langsung lewat `DELETE /_doc` saat disk sudah di `flood_stage` 95%, yang justru menambah ukuran sementara karena tombstone sebelum merge.</p>
  <p><strong>Sumber:</strong> Elastic Docs v8: Disk-based Shard Allocation &amp; Shrink Index API.</p>
</details>
</details>

<details>
<summary><h2>Bab 10: Manajemen Siklus Hidup Indeks (ILM), Data Streams, dan Rollover</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas otomasi penyimpanan data deret waktu di Elasticsearch 8.x: Data Streams dan backing indices, kebijakan ILM Hot-Warm-Cold-Frozen-Delete, diagnostik _ilm/explain, downsampling TSDS/Transform, serta standardisasi penamaan ECS.</p>
<details>
<summary><h3>A. Data Streams di Elasticsearch 8.x untuk Data Time-Series (Logs, Metrics, Traces)</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu menggantikan pola indeks harian manual (`logs-2026-12-16`) dengan Data Streams yang otomatis mengelola indeks pendukung dan rollover.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Anatomi Data Stream: satu titik masuk tunggal yang membungkus banyak hidden backing indices (`.ds-...`)</li>
<li>Syarat wajib Data Stream: dokumen append-only memiliki field `@timestamp` dan hanya mendukung operasi `create` (bukan `index`/update acak)</li>
<li>Keuntungan pencarian rentang waktu: Elasticsearch otomatis melewatkan backing indices di luar rentang `@timestamp`</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Data Stream = abstraksi terkelola di Elasticsearch 8.x untuk data deret waktu append-only di atas rangkaian backing indices; Backing Index = indeks fisik tersembunyi yang menampung potongan rentang waktu data stream.</p>
<h4>Rumus &amp; prosedur</h4><p>Selalu gunakan Data Streams untuk log aplikasi, metrik infrastruktur, dan audit trail alih-alih membuat indeks harian manual lewat nama tanggal.</p>
<h4>Contoh &amp; latihan</h4><p>Kasus: Sistem logging sebelumnya menghasilkan 365 indeks harian berukuran acak (mulai 50 MB di akhir pekan hingga 40 GB saat promo). Bermigrasi ke Data Stream `logs-aplikasi-prod` yang terikat kebijakan ILM otomatis menjaga ukuran setiap backing index seragam ~30 GB. Uji pemahaman: Bagaimana cara menghapus atau memperbarui satu dokumen tertentu di dalam Data Stream? -&gt; Tidak bisa langsung lewat nama Data Stream; harus menargetkan nama backing index spesifik tempat dokumen tersebut berada.</p>
<h4>Batas Cakupan</h4><p>Cakupan: Arsitektur Data Streams untuk data deret waktu.</p>
<h4>Keterkaitan</h4><p>Mengotomatiskan manajemen shard Bab 9 untuk beban kerja append-only.</p>
<h4>Kesalahan umum</h4><p>Menggunakan indeks harian statis `logs-YYYY-MM-DD` tanpa rollover sehingga hari sepi melahirkan ratusan shard kosong.</p>
  <p><strong>Sumber:</strong> Elastic Docs v8: Data Streams.</p>
</details>
<details>
<summary><h3>B. Index Lifecycle Management (ILM): Fase Hot, Warm, Cold, Frozen, dan Delete</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu merancang kebijakan ILM 4–5 fase yang memindahkan data secara otomatis dari SSD NVMe mahal ke HDD murah hingga penghapusan terjadwal.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Fase `Hot`: aktif ditulis dan dicari cepat (NVMe SSD), mendukung aksi `rollover` berbasis ukuran/umur/dokumen</li>
<li>Fase `Warm` &amp; `Cold`: indeks menjadi read-only, menjalankan `shrink`, `forcemerge` ke 1 segmen, dan pindah ke node berbiaya rendah</li>
<li>Fase `Frozen` (Searchable Snapshots di S3/GCS) dan fase `Delete` untuk kepatuhan retensi data</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>ILM Policy = aturan deklaratif otomatis untuk mengelola transisi indeks sepanjang umurnya; Searchable Snapshot = kemampuan mencari langsung dari snapshot di object storage (S3/GCS) tanpa menyimpan salinan penuh di disk node.</p>
<h4>Rumus &amp; prosedur</h4><p>Konfigurasikan rollover di fase `Hot` berbasis ukuran (`max_primary_shard_size: "30gb"`) dan umur (`max_age: "7d"`) agar tidak pernah terjadi shard raksasa maupun shard terlalu kecil.</p>
<h4>Contoh &amp; latihan</h4><p>Kasus: Perusahaan fintech menyimpan log transaksi 180 hari: 7 hari pertama di tier `Hot` (NVMe, 1 replica), hari ke-8 hingga 30 di `Warm` (HDD, `forcemerge` 1 segmen), hari ke-31 hingga 180 di `Cold`/`Frozen` berbasis S3, lalu otomatis masuk `Delete` di hari ke-181. Biaya penyimpanan turun 68%. Uji pemahaman: Mengapa `forcemerge` baru aman dijalankan pada fase `Warm` dan bukan fase `Hot`? -&gt; Karena pada fase `Warm` indeks sudah `read_only` sehingga segmen tidak akan ditulis lagi.</p>
<h4>Batas Cakupan</h4><p>Cakupan: Siklus hidup otomatis indeks pada arsitektur Hot-Warm-Cold-Frozen.</p>
<h4>Keterkaitan</h4><p>Menggabungkan Data Streams Subbab A dengan kebijakan ILM.</p>
<h4>Kesalahan umum</h4><p>Membuat kebijakan ILM dengan aksi `delete` tanpa `min_age` yang benar, atau mengabaikan fakta bahwa `min_age` dihitung sejak indeks dibuat/di-rollover.</p>
  <p><strong>Sumber:</strong> Elastic Docs v8: Index Lifecycle Management (ILM) &amp; Data Tiers.</p>
</details>
<details>
<summary><h3>C. Mendiagnosis dan Memperbaiki Kebijakan ILM (`_ilm/explain` dan Error Umum)</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu memantau progres fase tiap indeks dan memecahkan kemacetan ILM menggunakan `_ilm/explain` dan `_ilm/retry`.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Membaca output `GET &lt;indeks&gt;/_ilm/explain` untuk melihat `phase`, `action`, `step`, dan pesan `step_info`</li>
<li>Penyebab umum ILM macet: alias tulis (`is_write_index`) hilang, node tier tujuan tidak ada, atau `shrink` gagal karena disk penuh</li>
<li>Pemulihan langkah macet dengan `POST /&lt;indeks&gt;/_ilm/retry` setelah akar masalah diperbaiki</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>`_ilm/explain` = API diagnostik status siklus hidup per indeks; `is_write_index` = penanda pada alias yang menentukan indeks mana yang saat ini menerima penulisan sebelum rollover.</p>
<h4>Rumus &amp; prosedur</h4><p>Sertakan pemantauan status `ERROR` pada `_ilm/explain` ke dalam sistem alerting operasional agar indeks lama tidak menumpuk di tier `Hot`.</p>
<h4>Contoh &amp; latihan</h4><p>Kasus: Indeks log gagal pindah ke fase `Warm` selama 10 hari karena `allocation` gagal mencari node dengan atribut `data_warm`. Setelah meninjau `_ilm/explain`, tim memperbaiki `node.roles` atau menghapus syarat tier `warm` di kebijakan dan memanggil `_ilm/retry`. Uji pemahaman: Seberapa sering background polling ILM memeriksa indeks? -&gt; Default `indices.lifecycle.poll_interval` adalah setiap 10 menit.</p>
<h4>Batas Cakupan</h4><p>Cakupan: Pemantauan dan pemecahan masalah operasional ILM.</p>
<h4>Keterkaitan</h4><p>Memastikan keandalan kebijakan yang dirancang pada Subbab B.</p>
<h4>Kesalahan umum</h4><p>Mengira perubahan pada ILM Policy akan langsung berlaku mundur seketika dalam 1 detik tanpa menunggu `poll_interval` atau fase berikutnya.</p>
  <p><strong>Sumber:</strong> Elastic Docs v8: Explain Lifecycle API &amp; Retry Lifecycle Step API.</p>
</details>
<details>
<summary><h3>D. Rollup, Transform, dan Downsampling Metrik Jangka Panjang</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu mengompresi data deret waktu historis melalui `Downsampling` atau `Transforms` untuk menghemat ruang penyimpanan analitik jangka panjang.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Downsampling indeks TSDS (Time Series Data Stream) di ILM: meringkas metrik per 10 detik menjadi ringkasan per 1 jam</li>
<li>Memakai Continuous `Transform` (`pivot`) untuk mengubah log kejadian mentah menjadi ringkasan per entitas (misal profil pengguna/merchant)</li>
<li>Perbedaan Downsampling (tetap kompatibel dengan kueri metrik standar) vs Transform (indeks entitas baru)</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Downsampling = proses ILM yang menggabungkan titik data metrik rapat menjadi ringkasan interval lebih lebar (`min`, `max`, `sum`, `avg`); Transform = mesin agregasi kontinu yang menghasilkan indeks entitas baru dari indeks sumber.</p>
<h4>Rumus &amp; prosedur</h4><p>Aktifkan Time Series Data Stream (`index.mode: time_series`) pada data metrik infrastruktur agar downsampling ILM berjalan mulus hingga menghemat &gt;80% ruang disk.</p>
<h4>Contoh &amp; latihan</h4><p>Kasus: Tim observability menyimpan metrik CPU tiap 10 detik selama 7 hari, lalu ILM men-downsample data usia &gt;7 hari menjadi interval 15 menit dan &gt;30 hari menjadi 1 jam, mempertahankan tren tahunan hanya dengan 5% ruang disk awal. Uji pemahaman: Tipe data apa yang mendukung downsampling otomatis di Elasticsearch 8.x? -&gt; Field metrik bertipe `gauge` atau `counter` di dalam Time Series Data Stream (TSDS).</p>
<h4>Batas Cakupan</h4><p>Cakupan: Kompresi historis dan agregasi kontinu.</p>
<h4>Keterkaitan</h4><p>Melengkapi efisiensi penyimpanan jangka panjang setelah ILM Bab 10B.</p>
<h4>Kesalahan umum</h4><p>Menyimpan metrik mentah resolusi 1 detik selama 2 tahun penuh hanya untuk melihat grafik tren bulanan.</p>
  <p><strong>Sumber:</strong> Elastic Docs v8: Downsampling &amp; Transforms.</p>
</details>
<details>
<summary><h3>E. Praktik Terbaik Penamaan, Alias, dan Tata Kelola Indeks di Lingkungan Multi-Tim</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu menyusun konvensi penamaan indeks dan data stream berbasis skema ECS (Elastic Common Schema) agar dasbor dapat dipakai lintas tim.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Konvensi penamaan Data Stream standar Elastic: `&lt;type&gt;-&lt;dataset&gt;-&lt;namespace&gt;` (misal `logs-pembayaran-prod`)</li>
<li>Manfaat mengadopsi Elastic Common Schema (ECS) untuk menyeragamkan nama field (`@timestamp`, `http.response.status_code`, `source.ip`)</li>
<li>Pemanfaatan `index_patterns` pada Kibana dan RBAC berbasis pola nama namespace per tim</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Elastic Common Schema (ECS) = spesifikasi penamaan dan tipe field standar terbuka dari Elastic agar log dari berbagai sumber dapat dikorelasikan dalam satu kueri dan dasbor.</p>
<h4>Rumus &amp; prosedur</h4><p>Terapkan konvensi `&lt;type&gt;-&lt;dataset&gt;-&lt;namespace&gt;` dan field inti ECS sejak awal agar aturan deteksi anomali, dasbor Kibana, dan izin akses RBAC tim mudah diskalakan.</p>
<h4>Contoh &amp; latihan</h4><p>Kasus: Tiga tim microservice awalnya memakai nama field berbeda untuk IP pengguna (`client_ip`, `ip_addr`, `remoteHost`). Setelah menyeragamkannya ke field ECS `source.ip` dan pola data stream `logs-*-prod`, satu dasbor Kibana dapat memantau ketiga layanan sekaligus. Uji pemahaman: Apa keuntungan memisahkan `&lt;namespace&gt;` (`prod`, `staging`) di belakang nama data stream? -&gt; Memudahkan pemberian hak akses RBAC per lingkungan (developer hanya boleh membaca `*-staging`, bukan `*-prod`).</p>
<h4>Batas Cakupan</h4><p>Cakupan: Tata kelola penamaan indeks dan standardisasi ECS.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 10 dan menjembatani ke pipeline ingest ELK pada Bab 11.</p>
<h4>Kesalahan umum</h4><p>Membiarkan setiap microservice memilih nama field dan pola indeks sendiri tanpa standar skema bersama.</p>
  <p><strong>Sumber:</strong> Elastic Docs v8: Elastic Common Schema (ECS) &amp; Data Stream Naming Scheme.</p>
</details>
</details>

<details>
<summary><h2>Bab 11: Ingest Pipeline, Logstash, Beats, dan Elastic Agent dalam ELK Stack</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas lapisan pengumpulan dan transformasi data ELK Stack: Ingest Pipeline internal (dissect vs grok), Logstash dengan Persistent Queue dan DLQ, Beats/Elastic Agent dengan Fleet, sinkronisasi CDC berbasis Kafka, serta pengayaan dan masking PII.</p>
<details>
<summary><h3>A. Ingest Pipeline Internal Elasticsearch: Processor `grok`, `dissect`, `set`, dan `date`</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu memproses, mem-parsing, dan memperkaya dokumen langsung di dalam node Ingest Elasticsearch tanpa memerlukan server Logstash terpisah.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Alur kerja Ingest Pipeline: daftar `processors` yang berjalan berurutan sebelum dokumen masuk ke proses indexing</li>
<li>Memilih `dissect` (berbasis pemisah tetap, sangat cepat) vs `grok` (berbasis regex fleksibel untuk log tidak teratur)</li>
<li>Penanganan error dengan blok `on_failure` dan pengujian cepat lewat `POST /_ingest/pipeline/_simulate`</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Ingest Pipeline = rangkaian pemroses dokumen bawaan Elasticsearch yang memodifikasi JSON sebelum diindeks; `dissect` = parser pola berbasis delimiter yang jauh lebih hemat CPU daripada `grok`.</p>
<h4>Rumus &amp; prosedur</h4><p>Selalu pasang blok `on_failure` (misalnya menambah tag `ingest_error` atau mengarahkan ke indeks `dlq`) dan uji pipeline memakai `_simulate` sebelum menautkannya ke template indeks.</p>
<h4>Contoh &amp; latihan</h4><p>Kasus: Log akses Nginx terstruktur diparsing memakai `dissect` processor hanya dengan 15% CPU dibanding `grok` regex, lalu `date` processor memetakan waktu log ke `@timestamp`. Uji pemahaman: Kapan kita tetap butuh `grok` daripada `dissect`? -&gt; Ketika struktur baris log bervariasi atau memiliki bagian opsional yang hanya bisa dikenali oleh ekspresi reguler.</p>
<h4>Batas Cakupan</h4><p>Cakupan: Transformasi data bawaan di Ingest Node Elasticsearch.</p>
<h4>Keterkaitan</h4><p>Memulai pembahasan ELK Stack dari sisi ingest ringan di Elasticsearch.</p>
<h4>Kesalahan umum</h4><p>Menulis `grok` regex yang tidak berjangkar (`^`) pada log panjang sehingga memicu backtracking CPU ekstrem.</p>
  <p><strong>Sumber:</strong> Elastic Docs v8: Ingest Pipelines, Dissect Processor, &amp; Simulate Pipeline API.</p>
</details>
<details>
<summary><h3>B. Logstash: Arsitektur Input-Filter-Output, Persistent Queues, dan Dead Letter Queue</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu merancang pipeline Logstash untuk integrasi sumber data heterogen (Kafka, JDBC, Syslog) dengan ketahanan terhadap lonjakan trafik.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Tiga tahap pipeline Logstash: `input` -&gt; `filter` (`mutate`, `geoip`, `ruby`) -&gt; `output` (ke Elasticsearch via Bulk API)</li>
<li>Mengaktifkan Persistent Queues (PQ) di disk sebagai penyangga saat klaster Elasticsearch melambat atau restart</li>
<li>Menangkap dokumen yang ditolak Elasticsearch (error mapping) ke Dead Letter Queue (DLQ) agar tidak hilang</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Logstash = mesin ETL sisi server yang mendukung puluhan plugin input/output eksternal; Persistent Queue = antrean berbasis disk di Logstash untuk mencegah kehilangan event saat tujuan sibuk.</p>
<h4>Rumus &amp; prosedur</h4><p>Gunakan Logstash ketika Anda perlu menarik data dari Kafka/JDBC, melakukan pengayaan kompleks, atau membutuhkan disk buffering; untuk pengiriman log file sederhana langsung ke Elasticsearch, cukup pakai Filebeat/Elastic Agent + Ingest Pipeline.</p>
<h4>Contoh &amp; latihan</h4><p>Kasus: Saat klaster Elasticsearch mengalami lonjakan beban selama promo 10.10, Persistent Queue Logstash menahan 40 GB event log di disk lokal dan mengalirkannya kembali secara bertahap setelah beban reda tanpa kehilangan satu pun log audit. Uji pemahaman: Apa fungsi Dead Letter Queue (DLQ) di Logstash? -&gt; Menyimpan dokumen yang ditolak Elasticsearch dengan kode 400/409 (seperti konflik tipe mapping) agar bisa diperbaiki dan diputar ulang tanpa memblokir seluruh pipeline.</p>
<h4>Batas Cakupan</h4><p>Cakupan: Arsitektur dan reliabilitas Logstash dalam ELK Stack.</p>
<h4>Keterkaitan</h4><p>Membandingkan peran Logstash dengan Ingest Pipeline Subbab A.</p>
<h4>Kesalahan umum</h4><p>Memakai `stdout` atau memory queue default tanpa Persistent Queue untuk log kepatuhan kritis yang tidak boleh hilang.</p>
  <p><strong>Sumber:</strong> Elastic Docs v8: Logstash Pipeline Architecture, Persistent Queues, &amp; Dead Letter Queues.</p>
</details>
<details>
<summary><h3>C. Beats dan Elastic Agent: Pengumpulan Data Ringan di Edge dan Fleet Management</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu memilih pengumpul data ringan (`Filebeat`, `Metricbeat`, atau `Elastic Agent`) serta mengelolanya secara terpusat melalui Kibana Fleet.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Peran pengumpul spesifik Beats (Filebeat untuk log, Metricbeat untuk metrik OS, Auditbeat untuk keamanan)</li>
<li>Evolusi ke Elastic Agent terpadu yang dikelola secara terpusat oleh Fleet Server di ribuan host</li>
<li>Integrasi langsung dengan Kafka sebagai buffer antara agen pengumpul dan Logstash/Elasticsearch</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Beats = keluarga agen pengumpul ringan (written in Go) untuk satu jenis telemetri per agen; Elastic Agent + Fleet = agen tunggal terpadu yang konfigurasi dan integrasinya didorong terpusat dari Kibana.</p>
<h4>Rumus &amp; prosedur</h4><p>Pada deployment baru skala menengah-besar, gunakan Elastic Agent dengan Fleet untuk menyederhanakan pembaruan konfigurasi ratusan server dari satu dasbor.</p>
<h4>Contoh &amp; latihan</h4><p>Kasus: Tim infrastruktur memantau 350 VM Kubernetes dan server database. Menggunakan Elastic Agent dengan integrasi `system` dan `postgresql` via Fleet memangkas waktu onboarding host baru dari 2 jam skrip manual menjadi 2 menit. Uji pemahaman: Mengapa organisasi besar sering menempatkan Apache Kafka di antara Filebeat dan Logstash? -&gt; Sebagai lapisan penyangga berkapasitas tinggi yang meredam lonjakan trafik log dan memisahkan produsen log dari laju konsumsi Elasticsearch.</p>
<h4>Batas Cakupan</h4><p>Cakupan: Agen pengumpulan telemetri dan manajemen Fleet.</p>
<h4>Keterkaitan</h4><p>Melengkapi sisi hulu (edge collection) sebelum data masuk ke Logstash/Ingest Node.</p>
<h4>Kesalahan umum</h4><p>Memasang agen Logstash berbasis JVM yang berat di setiap container aplikasi mikro hanya untuk membaca satu file log teks.</p>
  <p><strong>Sumber:</strong> Elastic Docs v8: Elastic Agent &amp; Fleet Overview; Beats Overview.</p>
</details>
<details>
<summary><h3>D. Integrasi Kafka dan CDC (Debezium) untuk Sinkronisasi Real-Time dari Basis Data</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu merancang pipeline sinkronisasi yang andal dari basis data transaksional (PostgreSQL/MySQL) ke Elasticsearch tanpa mengorbankan konsistensi.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Kelemahan pola Dual-Write langsung dari aplikasi (kegagalan parsial membuat DB dan Elasticsearch tidak sinkron)</li>
<li>Arsitektur Outbox / CDC (Debezium -&gt; Kafka -&gt; Kafka Connect Elasticsearch Sink / Logstash) yang idempoten</li>
<li>Penanganan urutan event dan penghapusan (`op: 'd'`) memakai `action: delete` dan `document_id` deterministik</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Change Data Capture (CDC) = penangkapan aliran perubahan baris dari Write-Ahead Log/Binlog basis data secara real-time; Idempotent Sink = penulisan ke Elasticsearch menggunakan ID dokumen tetap agar pemrosesan ulang aman.</p>
<h4>Rumus &amp; prosedur</h4><p>Selalu tetapkan `document_id` Elasticsearch sama dengan primary key sumber (atau kunci komposit stabil) dan gunakan `external` versioning atau `seq_no` jika event dapat datang di luar urutan.</p>
<h4>Contoh &amp; latihan</h4><p>Kasus: E-commerce menyinkronkan perubahan harga dan stok dari MySQL ke indeks katalog Elasticsearch via Debezium + Kafka Connect. Ketika layanan sempat mati 10 menit, Kafka Connect melanjutkan dari offset terakhir dan memperbarui 120 ribu dokumen secara akurat tanpa duplikat. Uji pemahaman: Mengapa pola aplikasi menulis langsung ke MySQL dan Elasticsearch dalam satu endpoint HTTP rawan inkonsistensi? -&gt; Karena tidak ada transaksi dua-fase terdistribusi; jika penulisan ke Elasticsearch timeout setelah commit MySQL, data pencarian menjadi usang permanen.</p>
<h4>Batas Cakupan</h4><p>Cakupan: Sinkronisasi real-time CDC ke Elasticsearch.</p>
<h4>Keterkaitan</h4><p>Menjawab tantangan sinkronisasi yang diidentifikasi sejak Bab 1C.</p>
<h4>Kesalahan umum</h4><p>Mengandalkan cron job `SELECT *` penuh setiap 5 menit yang membebani database produksi dan menghapus jejak penghapusan baris.</p>
  <p><strong>Sumber:</strong> Elastic &amp; Confluent Architecture Guides: CDC Streaming from RDBMS to Elasticsearch.</p>
</details>
<details>
<summary><h3>E. Pengayaan Data saat Ingest: `enrich` Processor dan Masking Data Sensitif (PII)</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu menggabungkan data referensi (lookup) saat indexing memakai `enrich` processor serta menyamarkan data pribadi sebelum tersimpan ke disk.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Cara kerja `enrich` policy (`match` atau `geo_match`) yang membuat indeks lookup teroptimasi untuk pengayaan cepat saat ingest</li>
<li>Pentingnya mengeksekusi `_enrich/policy/&lt;nama&gt;/_execute` saat data referensi diperbarui</li>
<li>Masking/redaksi NIK, nomor kartu, dan email di Ingest Pipeline atau Logstash sebelum dokumen diindeks</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Enrich Processor = pemroses ingest yang menyisipkan field dari indeks referensi (misalnya nama cabang dari kode cabang) ke dokumen masuk; PII Redaction = penyamaran atau penghapusan data pribadi sebelum disimpan permanen.</p>
<h4>Rumus &amp; prosedur</h4><p>Lakukan masking PII (seperti 12 digit pertama nomor kartu atau password di URL query string) di Ingest Pipeline atau Logstash *sebelum* dokumen ditulis ke segmen Lucene.</p>
<h4>Contoh &amp; latihan</h4><p>Kasus: Log transaksi hanya mencatat `merchant_id`. Menggunakan `enrich` processor menyisipkan `kota_merchant` dan `kategori_usaha` saat ingest sehingga dasbor Kibana bisa memfilter berdasarkan kota tanpa melakukan join saat kueri. Uji pemahaman: Mengapa memperbarui dokumen di indeks referensi sumber tidak otomatis mengubah hasil `enrich`? -&gt; Karena `enrich` membaca dari `.enrich-*` indeks ringkas yang baru diperbarui ketika API `_execute` dipanggil ulang.</p>
<h4>Batas Cakupan</h4><p>Cakupan: Pengayaan data dan privasi pada lapisan ingest.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 11 sebelum masuk ke visualisasi dan observabilitas di Kibana pada Bab 12.</p>
<h4>Kesalahan umum</h4><p>Menyimpan token otorisasi, password, atau NIK mentah di indeks log lalu baru mencoba menyembunyikannya di tampilan Kibana.</p>
  <p><strong>Sumber:</strong> Elastic Docs v8: Enrich Your Data &amp; Ingest Redact/Gsub Processors.</p>
</details>
</details>

<details>
<summary><h2>Bab 12: Kibana untuk Eksplorasi Data, Lens Dashboard, dan Observability APM</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas penggunaan Kibana 8.x sebagai pusat kendali Elastic Stack: eksplorasi KQL dan Dev Tools, visualisasi Lens dan Formula, korelasi Observability Logs-Metrics-Traces, sistem Alerting anti-fatigue, serta isolasi multi-tim dengan Kibana Spaces.</p>
<details>
<summary><h3>A. Kibana Discover, KQL (Kibana Query Language), dan Dev Tools Console</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu menelusuri log secara interaktif memakai KQL di Discover serta menguji Query DSL dan REST API dengan cepat di Dev Tools Console.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Sintaks KQL (`status: 500 and not service: "auth"`, wildcard, rentang angka) vs Lucene query syntax lama</li>
<li>Pengelolaan Data Views (pengganti Index Patterns di Kibana 8.x) dan field runtime sementara</li>
<li>Menggunakan Dev Tools Console dengan autocomplete, Ctrl+Enter, dan 'Copy as cURL' untuk debugging API</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>KQL (Kibana Query Language) = bahasa kueri ringkas dan aman untuk pencarian interaktif di Kibana; Data View = konfigurasi Kibana yang memetakan satu atau banyak indeks/data stream untuk dieksplorasi.</p>
<h4>Rumus &amp; prosedur</h4><p>Gunakan Dev Tools Console saat merancang mapping atau menguji Query DSL kompleks sebelum menyalinnya ke kode backend aplikasi.</p>
<h4>Contoh &amp; latihan</h4><p>Kasus: Insinyur on-call membuka Kibana Discover pada Data View `logs-*`, mengetik `http.response.status_code &gt;= 500 and service.name: "checkout"`, dan langsung menemukan trace error dalam 10 detik tanpa menulis JSON Query DSL. Uji pemahaman: Apa keuntungan KQL dibanding mengaktifkan Lucene query syntax di bilah pencarian Kibana? -&gt; KQL memiliki pelengkapan otomatis nama field/nilai yang terhubung ke mapping dan mencegah operator regex berbahaya secara tidak sengaja.</p>
<h4>Batas Cakupan</h4><p>Cakupan: Antarmuka eksplorasi dan pengembangan di Kibana 8.x.</p>
<h4>Keterkaitan</h4><p>Memulai pembahasan lapisan visualisasi K pada ELK Stack.</p>
<h4>Kesalahan umum</h4><p>Menguji kueri JSON panjang lewat perintah `curl` manual di terminal dengan risiko salah tanda kutip, padahal Dev Tools Console menyediakannya secara interaktif.</p>
  <p><strong>Sumber:</strong> Elastic Docs v8: Kibana Query Language (KQL), Data Views, &amp; Dev Tools.</p>
</details>
<details>
<summary><h3>B. Visualisasi Data dengan Kibana Lens, Formula, dan Dashboard Interaktif</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu membangun dasbor KPI operasional menggunakan Kibana Lens drag-and-drop beserta rumus formula seperti rasio dan perbandingan periode.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Membangun grafik bar, line, heatmap, dan metric di Kibana Lens secara cepat di atas agregasi Elasticsearch</li>
<li>Menggunakan Lens Formula (`count(kql='status:500') / count()`) dan `time_shift` untuk membandingkan trafik hari ini vs minggu lalu</li>
<li>Menambahkan kontrol interaktif (dropdown filter, time slider) dan mengoptimalkan refresh dasbor agar tidak membebani klaster</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Kibana Lens = editor visualisasi modern di Kibana untuk menyusun grafik dari agregasi secara drag-and-drop; Time Shift = fungsi Lens untuk menumpangkan data periode sebelumnya di grafik yang sama.</p>
<h4>Rumus &amp; prosedur</h4><p>Hindari memasang terlalu banyak panel bersarang berat dalam satu dasbor dengan auto-refresh `5s` untuk puluhan pengguna bersamaan agar tidak membanjiri klaster Elasticsearch.</p>
<h4>Contoh &amp; latihan</h4><p>Kasus: Tim produk membuat satu dasbor Lens yang menampilkan grafik konversi pencarian per jam hari ini ditumpangkan dengan garis putus-putus 7 hari lalu (`time_shift='7d'`), langsung mendeteksi penurunan mendadak setelah rilis aplikasi. Uji pemahaman: Apa yang terjadi di balik layar ketika sebuah dasbor Kibana dengan 15 panel dibuka? -&gt; Kibana mengirim hingga 15 permintaan `_msearch` agregasi ke Elasticsearch; oleh karena itu penggunaan `size: 0` dan cache shard sangat krusial.</p>
<h4>Batas Cakupan</h4><p>Cakupan: Pembuatan visualisasi dan dasbor analitik di Kibana.</p>
<h4>Keterkaitan</h4><p>Mengubah hasil agregasi Bab 8 menjadi tampilan bisnis di Kibana.</p>
<h4>Kesalahan umum</h4><p>Menyetel auto-refresh 5 detik pada dasbor berat berisi panel `terms` kardinalitas tinggi dan membiarkannya terbuka di layar TV kantor.</p>
  <p><strong>Sumber:</strong> Elastic Docs v8: Kibana Lens &amp; Dashboard Best Practices.</p>
</details>
<details>
<summary><h3>C. Elastic Observability: Korelasi Logs, Metrics, dan Distributed Tracing (APM)</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu menghubungkan log error, metrik CPU/memori, dan distributed trace permintaan pengguna memakai `trace.id` dan `transaction.id`.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Tiga pilar Observability dalam satu penyimpanan Elasticsearch: Logs, Metrics, dan APM Traces</li>
<li>Menyisipkan `trace.id` dan `transaction.id` ke dalam log JSON aplikasi (ECS logging) untuk lompat 1-klik dari trace lambat ke log terkait</li>
<li>Mendeteksi bottleneck antar-microservice melalui Service Map dan flamegraph APM</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Elastic APM = komponen pemantauan performa aplikasi yang merekam span latensi antar-layanan; Log-Trace Correlation = penyertaan ID trace terdistribusi pada setiap baris log aplikasi untuk investigasi terpadu.</p>
<h4>Rumus &amp; prosedur</h4><p>Konfigurasikan logger aplikasi (seperti Winston, Logback, atau Zap) menggunakan formatter ECS agar `trace.id` otomatis tercatat dan langsung tertaut di UI Elastic Observability.</p>
<h4>Contoh &amp; latihan</h4><p>Kasus: Keluhan checkout lambat (&gt;3 detik) ditelusuri di APM Service Map: flamegraph menunjukkan 2,6 detik dihabiskan pada kueri ke layanan inventori; klik 'View Logs' dengan `trace.id` yang sama langsung menampilkan peringatan connection pool penuh di log layanan inventori. Uji pemahaman: Mengapa menyimpan Logs, Metrics, dan Traces di satu klaster Elasticsearch menguntungkan dibanding 3 vendor terpisah? -&gt; Karena operator dapat melakukan korelasi silang instan dengan satu bahasa kueri dan satu konteks waktu tanpa berpindah alat.</p>
<h4>Batas Cakupan</h4><p>Cakupan: Praktik Observability terpadu di Elastic Stack 8.x.</p>
<h4>Keterkaitan</h4><p>Mengaplikasikan Elastic Stack untuk pemantauan sistem produksi.</p>
<h4>Kesalahan umum</h4><p>Mencatat log aplikasi sebagai string teks polos tanpa `trace.id`, memaksa insinyur menebak-nebak korelasi antar-layanan berdasarkan stempel waktu.</p>
  <p><strong>Sumber:</strong> Elastic Docs v8: Elastic Observability &amp; Log Correlation.</p>
</details>
<details>
<summary><h3>D. Alerting, Anomaly Detection (Machine Learning), dan Integrasi Notifikasi</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu menyusun aturan peringatan (Alerting Rules) berbasis ambang batas maupun deteksi anomali musiman tanpa spam notifikasi.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Membuat Alerting Rules di Kibana (Log Threshold, Elasticsearch Query, APM Error Rate) dan konektor ke Slack, PagerDuty, atau Webhook</li>
<li>Mengatasi keterbatasan ambang statis dengan deteksi anomali deret waktu (mengenali pola harian/mingguan)</li>
<li>Pengaturan `notify_when`, `throttle` (cooldown), dan aksi pemulihan agar tim on-call tidak mengalami alert fatigue</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Alerting Rule = pengecekan terjadwal terhadap kondisi Elasticsearch yang memicu aksi notifikasi jika terpenuhi; Alert Fatigue = kelelahan tim akibat terlalu banyak peringatan palsu atau berulang.</p>
<h4>Rumus &amp; prosedur</h4><p>Selalu aktifkan `throttle` / `re-notify interval` dan ukur rasio error (`5xx / total`) alih-alih hitungan absolut agar lonjakan trafik normal tidak memicu alarm palsu.</p>
<h4>Contoh &amp; latihan</h4><p>Kasus: Alarm statis `error &gt; 100/menit` selalu berbunyi palsu saat jam sibuk makan siang padahal rasio errornya tetap 0,05%. Mengubah aturan ke `rasio 5xx &gt; 1%` dengan syarat minimal 500 request/menit menghilangkan 90% alarm palsu. Uji pemahaman: Apa kegunaan aksi `Recovered` pada Kibana Alerting? -&gt; Memberi tahu tim di saluran Slack yang sama bahwa insiden telah kembali normal sehingga tidak perlu eskalasi ganda.</p>
<h4>Batas Cakupan</h4><p>Cakupan: Otomasi deteksi insiden dan pengiriman peringatan di Kibana.</p>
<h4>Keterkaitan</h4><p>Melengkapi pemantauan pasif Subbab C dengan peringatan proaktif.</p>
<h4>Kesalahan umum</h4><p>Mengatur pengecekan alert setiap 10 detik tanpa cooldown sehingga satu gangguan mengirim 300 pesan Slack dalam satu jam.</p>
  <p><strong>Sumber:</strong> Elastic Docs v8: Kibana Alerting &amp; Actions.</p>
</details>
<details>
<summary><h3>E. Kibana Spaces, Manajemen RBAC UI, dan Pemeliharaan Saved Objects</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu mengisolasi dasbor dan Data View antar-departemen menggunakan Kibana Spaces serta mengotomatiskan ekspor-impor Saved Objects.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Isolasi multi-tim dengan Kibana Spaces (misal Space `E-Commerce Search`, Space `SRE Observability`, Space `Security`)</li>
<li>Mengatur hak akses fitur Kibana (Read-only Dashboard vs Edit Discover) per Role</li>
<li>Ekspor, versi Git, dan impor Saved Objects (`ndjson`) antar lingkungan staging dan produksi via Saved Objects API</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Kibana Space = ruang kerja logis terpisah di dalam satu instans Kibana untuk memisahkan aset dasbor, visualisasi, dan Data View antar-tim; Saved Objects = representasi JSON/NDJSON dari dasbor, lens, dan data view yang disimpan di indeks sistem `.kibana`.</p>
<h4>Rumus &amp; prosedur</h4><p>Simpan ekspor NDJSON dasbor dan Data View kritis di repositori Git, lalu deploy ke staging/produksi lewat API Saved Objects alih-alih membuatnya ulang secara manual.</p>
<h4>Contoh &amp; latihan</h4><p>Kasus: Tim Bisnis membutuhkan akses melihat dasbor penjualan tanpa boleh melihat Space SRE atau menyentuh Dev Tools Console. Dengan Kibana Space terpisah dan Role `read_only` pada Space `Bisnis`, isolasi tercapai dalam satu klaster yang sama. Uji pemahaman: Di mana Kibana menyimpan seluruh definisi dasbor dan Data View-nya? -&gt; Di indeks sistem internal `.kibana_*` di dalam klaster Elasticsearch itu sendiri, sehingga ikut terlindungi oleh mekanisme snapshot Elasticsearch.</p>
<h4>Batas Cakupan</h4><p>Cakupan: Tata kelola multi-tim dan portabilitas aset Kibana.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 12 sebelum masuk ke pencarian vektor dan hibrida di Bab 13.</p>
<h4>Kesalahan umum</h4><p>Memberikan akses `superuser` kepada seluruh anggota tim hanya agar mereka bisa membuka satu dasbor Kibana.</p>
  <p><strong>Sumber:</strong> Elastic Docs v8: Kibana Spaces &amp; Saved Objects API.</p>
</details>
</details>

<details>
<summary><h2>Bab 13: Pencarian Vektor dan Hibrida di Elasticsearch 8.x: dense_vector, kNN, dan RRF</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas kapabilitas pencarian AI di Elasticsearch 8.x: pemetaan dense_vector dan graf HNSW, penggabungan BM25 + kNN melalui RRF, pre-filtering kNN, otomasi semantic_text/ELSER, serta batas keputusan terhadap Vector Database khusus.</p>
<details>
<summary><h3>A. Tipe `dense_vector` dan Pencarian kNN (Approximate Nearest Neighbor) di Elasticsearch 8.x</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu memetakan field `dense_vector` dan menjalankan `knn` search berbasis graf HNSW terintegrasi di dalam segmen Lucene.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Konfigurasi mapping `dense_vector`: `dims`, `index: true`, `similarity` (`cosine`, `dot_product`, `l2_norm`), dan kuantisasi `int8_hnsw`</li>
<li>Cara kerja HNSW (Hierarchical Navigable Small World) di atas setiap segmen Lucene di Elasticsearch 8.x</li>
<li>Parameter kueri `knn`: `k`, `num_candidates` (maks 10.000 per shard), dan `oversample`</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>`dense_vector` = tipe field Elasticsearch untuk menyimpan embedding vektor berdimensi tetap; kNN Search = pencarian K tetangga terdekat di ruang vektor menggunakan indeks HNSW per segmen.</p>
<h4>Rumus &amp; prosedur</h4><p>Gunakan `dot_product` jika vektor embedding sudah dinormalisasi ke panjang satuan (unit length) karena perkalian titik lebih cepat daripada perhitungan `cosine` penuh.</p>
<h4>Contoh &amp; latihan</h4><p>Kasus: Portal pengetahuan internal mengindeks 500 ribu paragraf dokumen berdimensi 768 memakai `dense_vector` dengan kuantisasi `int8_hnsw` (menghemat RAM 4x). Kueri `knn` dengan `k: 10` dan `num_candidates: 100` merespons dalam 22 ms. Uji pemahaman: Mengapa `num_candidates` harus disetel lebih besar dari `k` (default `1.5 * k`)? -&gt; Karena pencarian HNSW bersifat aproksimasi per shard; memperbesar `num_candidates` meningkatkan peluang (recall) menemukan tetangga terdekat sejati sebelum diambil `k` terbaik.</p>
<h4>Batas Cakupan</h4><p>Cakupan: Pencarian vektor native di Elasticsearch 8.x (arsitektur Vector DB mandiri dibahas di Buku 12).</p>
<h4>Keterkaitan</h4><p>Menghubungkan kemampuan full-text klasik dengan pencarian semantik modern.</p>
<h4>Kesalahan umum</h4><p>Menyetel `dims` terlalu besar (misal 3072) tanpa kuantisasi `int8_hnsw` sehingga memori RAM node data habis hanya untuk graf HNSW.</p>
  <p><strong>Sumber:</strong> Elastic Docs v8: Dense Vector Field Type &amp; kNN Search.</p>
</details>
<details>
<summary><h3>B. Pencarian Hibrida: Menggabungkan BM25 dan Vector kNN dengan Reciprocal Rank Fusion (RRF)</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu menyatukan kekuatan pencocokan kata kunci eksak (BM25) dan pemahaman makna semantik (kNN) menggunakan Reciprocal Rank Fusion (RRF).</p>
<h4>Poin bahasan</h4>
<ul>
<li>Mengapa pencarian leksikal (BM25) unggul pada kode SKU/nama merek sedangkan pencarian vektor unggul pada sinonim/parafrasa</li>
<li>Rumus RRF: $\text{score}(d) = \sum_{r \in R} \frac{1}{k + \text{rank}_r(d)}$ (default `rank_constant` $k = 60$) tanpa perlu menormalisasi skala skor berbeda</li>
<li>Menulis `retriever` dengan `rrf` di Elasticsearch 8.x untuk menggabungkan kueri `standard` BM25 dan `knn`</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Hybrid Search = penggabungan hasil peringkat leksikal dan semantik dalam satu respons; RRF (Reciprocal Rank Fusion) = metode penggabungan peringkat berbasis posisi urutan (rank) yang kebal terhadap perbedaan skala skor BM25 vs Cosine.</p>
<h4>Rumus &amp; prosedur</h4><p>Gunakan RRF (`rank_constant: 60`, `window_size: 50`) sebagai baseline hybrid search daripada menjumlahkan skor mentah BM25 dan cosine secara langsung.</p>
<h4>Contoh &amp; latihan</h4><p>Kasus: Pengguna mencari `'obat pusing anak 5 tahun'`; BM25 mencocokkan kata eksak `'anak 5 tahun'` sementara vektor mencocokkan produk berjudul `'sirup parasetamol pereda sakit kepala pediatrik'`. RRF menaikkan produk yang masuk 10 besar di kedua daftar ke posisi 1. Uji pemahaman: Mengapa kita tidak boleh langsung menjumlahkan skor BM25 (rentang 0–35) dengan skor cosine (rentang 0–1)? -&gt; Karena skor BM25 yang tidak dibatasi rentangnya akan mendominasi skor cosine kecuali dinormalisasi atau digabung via peringkat RRF.</p>
<h4>Batas Cakupan</h4><p>Cakupan: Pencarian hibrida dan penggabungan peringkat RRF.</p>
<h4>Keterkaitan</h4><p>Memadukan BM25 Bab 5 dengan kNN Subbab A.</p>
<h4>Kesalahan umum</h4><p>Mengandalkan pencarian vektor murni untuk katalog e-commerce yang sering dicari menggunakan kode model persis seperti `'RTX-4070'`.</p>
  <p><strong>Sumber:</strong> Elastic Docs v8: Reciprocal Rank Fusion (RRF) &amp; Hybrid Search.</p>
</details>
<details>
<summary><h3>C. Filtered kNN Search: Pre-Filtering vs Post-Filtering di Elasticsearch</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu menerapkan filter metadata (`filter` di dalam blok `knn`) secara efisien agar hasil kNN tetap relevan dan tidak kosong.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Mengapa post-filtering setelah kNN bisa menghasilkan kurang dari `k` dokumen jika filter ketat (misal hanya 2% produk yang berstatus diskon)</li>
<li>Bagaimana Elasticsearch menerapkan pre-filtering terintegrasi selama penelusuran graf HNSW</li>
<li>Ambang `post_filter_selectivity_threshold` saat fallback ke exact brute-force search untuk filter sangat selektif</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Pre-Filtering kNN = penerapan filter metadata (`term`, `range`) selama penelusuran graf HNSW agar hanya node yang lolos filter yang dihitung sebagai kandidat `k`; Exact kNN Fallback = peralihan otomatis ke pemindaian eksak ketika jumlah dokumen lolos filter sangat kecil.</p>
<h4>Rumus &amp; prosedur</h4><p>Selalu letakkan filter bisnis wajib (seperti `tenant_id`, `stok &gt; 0`, `kategori`) di properti `filter` di dalam objek `knn`, bukan di `post_filter` luar.</p>
<h4>Contoh &amp; latihan</h4><p>Kasus: Toko buku mengindeks 2 juta buku; pengguna mencari buku semantik dengan filter `bahasa: 'id'` dan `harga &lt;= 100000` (hanya 5% katalog). Dengan `knn.filter`, Elasticsearch menjamin 10 hasil teratas yang semuanya memenuhi filter, bukan mengambil 10 global lalu membuang 9 di antaranya. Uji pemahaman: Kapan Elasticsearch otomatis beralih dari graf HNSW ke exact brute-force scan saat ada filter? -&gt; Ketika selektivitas filter sangat rendah (hanya sedikit dokumen lolos) sehingga memindai langsung vektor tersisa lebih cepat daripada menelusuri graf HNSW.</p>
<h4>Batas Cakupan</h4><p>Cakupan: Kombinasi filter terstruktur dengan pencarian kNN.</p>
<h4>Keterkaitan</h4><p>Menyelesaikan masalah filter ketat pada pencarian vektor Subbab A.</p>
<h4>Kesalahan umum</h4><p>Menaruh `tenant_id` di `post_filter` setelah `knn`, yang mengakibatkan sebagian besar hasil terbuang dan berpotensi membocorkan kandidat antar-tenant jika tidak hati-hati.</p>
  <p><strong>Sumber:</strong> Elastic Docs v8: Filtered kNN Search.</p>
</details>
<details>
<summary><h3>D. Inference API dan Field `semantic_text`: Otomasi Embedding di dalam Elasticsearch</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu menyederhanakan arsitektur dengan membiarkan Elasticsearch memanggil model embedding (ELSER atau OpenAI/Cohere/HuggingFace) melalui Inference API dan `semantic_text`.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Konsep `inference_id` dan pipeline inferensi saat indexing dan saat `match` query pada field `semantic_text`</li>
<li>Peran ELSER (Elastic Learned Sparse EncodeR) untuk sparse vector search yang lebih mudah diinterpretasi daripada dense vector</li>
<li>Chunking teks panjang otomatis yang ditangani di balik layar oleh tipe `semantic_text`</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>`semantic_text` = tipe field tingkat tinggi di Elasticsearch 8.x yang otomatis memotong teks panjang (chunking), menghasilkan embedding via Inference API, dan mengindeksnya; ELSER = model sparse retrieval milik Elastic yang melakukan ekspansi term kontekstual.</p>
<h4>Rumus &amp; prosedur</h4><p>Gunakan `semantic_text` jika ingin mengurangi kode orkestrasi chunking dan embedding di aplikasi backend, sambil memantau kuota latensi endpoint inferensi eksternal.</p>
<h4>Contoh &amp; latihan</h4><p>Kasus: Tim developer mengganti skrip Python pemotong teks manual + pemanggil API embedding menjadi satu mapping field `"konten": {"type": "semantic_text", "inference_id": "my-elser-model"}`, lalu cukup mengirim `match` query biasa yang otomatis ditranslasikan ke pencarian semantik. Uji pemahaman: Apa perbedaan utama model sparse seperti ELSER dibanding dense vector 1536 dimensi? -&gt; ELSER menghasilkan bobot kata kontekstual di inverted index sehingga lebih hemat RAM dan dapat menjelaskan kata mana yang memicu kecocokan.</p>
<h4>Batas Cakupan</h4><p>Cakupan: Otomasi inferensi dan sparse/dense semantic search di Elasticsearch 8.x.</p>
<h4>Keterkaitan</h4><p>Menyederhanakan implementasi kNN Subbab A-B dengan fitur native 8.x.</p>
<h4>Kesalahan umum</h4><p>Mengirim ribuan dokumen serentak ke endpoint `inference_id` eksternal berbayar tanpa mengatur ukuran batch atau rate limit.</p>
  <p><strong>Sumber:</strong> Elastic Docs v8: Semantic Text Field Type, Inference API, &amp; ELSER.</p>
</details>
<details>
<summary><h3>E. Batas Cakupan Elasticsearch Vector Search vs Vector Database Khusus</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu menentukan kapan fitur vektor Elasticsearch 8.x sudah mencukupi dan kapan organisasi memerlukan Vector Database khusus.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Keunggulan Elasticsearch untuk workload hybrid (butuh BM25 + agregasi faset + filter kompleks + vektor dalam satu sistem)</li>
<li>Keterbatasan Elasticsearch dibanding Vector DB murni (overhead Lucene segmen untuk update vektor sangat masif, opsi kuantisasi khusus seperti PQ/DiskANN)</li>
<li>Kriteria keputusan arsitektural di produksi agar tidak memelihara dua klaster tanpa alasan kuat</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Unified Search Engine = sistem tunggal yang menangani leksikal, filter analitik, dan vektor dalam satu indeks; Dedicated Vector DB = mesin penyimpanan yang dioptimalkan khusus untuk miliaran vektor dan pembaruan embedding berkecepatan tinggi.</p>
<h4>Rumus &amp; prosedur</h4><p>Pertahankan di Elasticsearch jika Anda sudah memakainya untuk pencarian produk/log dan membutuhkan hybrid search BM25 + kNN dengan agregasi; pertimbangkan Vector DB terpisah (dibahas di Buku 12) jika beban kerja murni miliaran embedding berfrekuensi update tinggi.</p>
<h4>Contoh &amp; latihan</h4><p>Kasus: Startup SaaS yang sudah memiliki klaster Elasticsearch untuk pencarian dokumen membatalkan rencana menyewa layanan Vector DB terpisah setelah menguji fitur `dense_vector` `int8_hnsw` + RRF di Elasticsearch 8.x untuk 3 juta dokumen, menghemat biaya infrastruktur dan sinkronisasi data. Uji pemahaman: Skenario apa yang paling sulit bagi Elasticsearch dibanding Vector DB khusus? -&gt; Pengindeksan miliaran vektor dengan pembaruan/penghapusan vektor berkecepatan sangat tinggi yang memicu segment merge berat di Lucene.</p>
<h4>Batas Cakupan</h4><p>Cakupan: Perbandingan arsitektural batas Elasticsearch Vector Search (Vector DB dibahas detail di Buku 12).</p>
<h4>Keterkaitan</h4><p>Menutup Bab 13 dan memberi batas jelas dengan Buku 12.</p>
<h4>Kesalahan umum</h4><p>Menambahkan klaster Vector DB terpisah padahal klaster Elasticsearch yang ada sudah mendukung hybrid kNN untuk skala data jutaan dokumen.</p>
  <p><strong>Sumber:</strong> Elastic Docs v8: Vector Search Architecture &amp; Benchmarks.</p>
</details>
</details>

<details>
<summary><h2>Bab 14: Optimasi Performa Indexing, Bulk API, dan Tuning Memori JVM/OS Cache</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas penyetelan performa penulisan dan fondasi sistem: Bulk API dan penanganan error parsial, refresh_interval dan ID otomatis, aturan alokasi 50% JVM Heap vs OS Page Cache, Circuit Breakers/Thread Pools, serta bootstrap checks dan Elastic Rally.</p>
<details>
<summary><h3>A. Optimasi Throughput Indexing: Bulk API, Ukuran Batch, dan Multi-Threading</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu memaksimalkan kecepatan penulisan dokumen dengan menyetel ukuran payload Bulk API dan konkurensi klien secara terukur.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Mengapa mengirim dokumen satu per satu gagal menskalakan dan cara kerja `POST /_bulk` (NDJSON)</li>
<li>Menentukan ukuran batch optimal (umumnya 5 MB – 15 MB per permintaan bulk, atau ~1.000–5.000 dokumen tergantung ukuran dokumen)</li>
<li>Penanganan error parsial dalam respons Bulk API (`"errors": true`) dan backoff eksponensial untuk HTTP `429 Too Many Requests`</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Bulk API = antarmuka NDJSON untuk mengirim ribuan operasi index/create/update/delete dalam satu permintaan HTTP; Partial Bulk Failure = kondisi ketika permintaan bulk mengembalikan HTTP 200 tetapi beberapa item di dalamnya gagal.</p>
<h4>Rumus &amp; prosedur</h4><p>Selalu periksa field `"errors": true` pada respons HTTP 200 dari `_bulk` dan lakukan retry selektif hanya untuk item yang gagal dengan status 429 (bukan mengulang seluruh batch).</p>
<h4>Contoh &amp; latihan</h4><p>Kasus: Skrip migrasi mengirim 100 ribu dokumen sekaligus dalam satu payload 80 MB sehingga memicu timeout dan penolakan antrean. Memecahnya menjadi batch 5 MB dengan 4 worker paralel yang menangani `429` dengan exponential backoff meningkatkan laju indexing dari 2.000 menjadi 45.000 dok/detik. Uji pemahaman: Mengapa menyetel batch `_bulk` terlalu besar (misalnya 100 MB) justru menurunkan performa? -&gt; Karena node koordinator harus menahan seluruh payload JSON di JVM Heap sebelum mendistribusikannya ke shard, berisiko memicu GC pause atau `circuit_breaking_exception`.</p>
<h4>Batas Cakupan</h4><p>Cakupan: Penyetelan Bulk API untuk laju indexing tinggi.</p>
<h4>Keterkaitan</h4><p>Memulai pembahasan optimasi performa dari sisi penulisan (indexing).</p>
<h4>Kesalahan umum</h4><p>Menganggap HTTP `200 OK` dari `_bulk` berarti seluruh dokumen di dalam batch berhasil masuk tanpa memeriksa array `items[].index.error`.</p>
  <p><strong>Sumber:</strong> Elastic Docs v8: Bulk API &amp; Tune for Indexing Speed.</p>
</details>
<details>
<summary><h3>B. Penyetelan Indeks untuk Kecepatan Tulis: `refresh_interval`, `translog`, dan Auto-Generated IDs</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu menyetel parameter indeks agar laju ingest log atau migrasi data massal meningkat drastis tanpa mengorbankan kestabilan disk.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Memperpanjang `index.refresh_interval` (misal `30s` untuk log, `-1` selama bulk load awal)</li>
<li>Menggunakan ID dokumen otomatis (`POST /indeks/_doc` tanpa ID) agar Lucene tidak perlu mengecek keunikan ID di setiap segmen</li>
<li>Trade-off `index.translog.durability: async` vs `request` (risiko kehilangan data beberapa detik jika node mati mendadak)</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Auto-Generated ID = pembuatan UUID internal berbasis timestamp (FlakeID) oleh Elasticsearch yang melewati pengecekan keberadaan ID lama di segmen; Async Translog = penulisan `fsync` translog secara periodik (`sync_interval: 5s`), bukan per request.</p>
<h4>Rumus &amp; prosedur</h4><p>Gunakan ID otomatis dari Elasticsearch untuk data log append-only yang tidak pernah diperbarui berdasarkan ID bisnis.</p>
<h4>Contoh &amp; latihan</h4><p>Kasus: Layanan log yang memakai UUID acak v4 buatan klien sebagai `_id` memaksa setiap shard memeriksa struktur FST di semua segmen untuk memastikan ID belum ada. Beralih ke ID otomatis bawaan Elasticsearch meningkatkan throughput indexing sebesar 28%. Uji pemahaman: Kapan `index.translog.durability: async` tidak boleh digunakan? -&gt; Pada indeks data bisnis atau keuangan yang tidak dapat mentoleransi hilangnya data 5 detik terakhir apabila terjadi pemadaman listrik mendadak.</p>
<h4>Batas Cakupan</h4><p>Cakupan: Pengaturan level-indeks untuk akselerasi penulisan.</p>
<h4>Keterkaitan</h4><p>Melengkapi optimasi klien Bulk API Subbab A.</p>
<h4>Kesalahan umum</h4><p>Menyetel `number_of_replicas: 0` dan `refresh_interval: -1` selama migrasi lalu lupa mengembalikannya ke `1` dan `1s` setelah migrasi selesai.</p>
  <p><strong>Sumber:</strong> Elastic Docs v8: Tune for Indexing Speed &amp; Translog Settings.</p>
</details>
<details>
<summary><h3>C. Manajemen Memori: Aturan 50% JVM Heap, Compressed OOPs, dan OS Page Cache</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu mengalokasikan RAM server secara tepat antara JVM Heap dan sistem operasi agar Lucene bekerja pada kecepatan optimal.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Aturan emas: alokasikan maksimal 50% RAM fisik untuk JVM Heap dan tidak melebihi ~31–32 GB (batas Compressed Ordinary Object Pointers)</li>
<li>Mengapa 50%+ sisa RAM harus dibiarkan bebas untuk OS Page Cache guna menampung segmen Lucene (`inverted index`, `doc_values`)</li>
<li>Peran Garbage Collector modern (G1GC default di Elasticsearch 8.x) dan pentingnya menonaktifkan Linux swap (`swapoff`)</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Compressed OOPs = optimasi JVM 64-bit yang memakai pointer 32-bit selama ukuran heap di bawah ~32 GB sehingga menghemat memori objek; OS Page Cache = cache sistem operasi untuk file segmen Lucene di RAM.</p>
<h4>Rumus &amp; prosedur</h4><p>Pada server 64 GB RAM, setel `-Xms30g -Xmx30g` (atau biarkan Elasticsearch 8.x mengaturnya otomatis) dan pastikan `vm.swappiness=1` atau swap nonaktif.</p>
<h4>Contoh &amp; latihan</h4><p>Kasus: Administrator server 64 GB RAM menyetel JVM Heap menjadi 56 GB karena mengira semakin besar heap semakin cepat. Akibatnya hanya tersisa 8 GB untuk OS Page Cache, pembacaan segmen Lucene terpaksa bolak-balik ke disk, dan JVM melewati batas 32 GB Compressed OOPs sehingga kapasitas efektif objek justru menyusut. Uji pemahaman: Mengapa `-Xms` dan `-Xmx` wajib bernilai sama di Elasticsearch? -&gt; Untuk mencegah JVM melakukan alokasi ulang ukuran heap secara dinamis di tengah jalan yang dapat memicu jeda performa.</p>
<h4>Batas Cakupan</h4><p>Cakupan: Arsitektur memori JVM dan sistem operasi untuk node Elasticsearch.</p>
<h4>Keterkaitan</h4><p>Menghubungkan kebutuhan Page Cache Lucene Bab 2 dengan konfigurasi server produksi.</p>
<h4>Kesalahan umum</h4><p>Memberikan 80–90% RAM mesin ke JVM Heap atau menyetel `-Xmx32g` tepat di atas ambang Compressed OOPs.</p>
  <p><strong>Sumber:</strong> Elastic Docs v8: Heap Size Settings &amp; Disable Swapping.</p>
</details>
<details>
<summary><h3>D. Circuit Breakers dan Thread Pools: Melindungi Node dari OutOfMemoryError</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu memahami mekanisme pertahanan diri Elasticsearch (Parent/Fielddata/Request Circuit Breakers) serta membaca penolakan antrean di `_cat/thread_pool`.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Cara kerja `indices.breaker.total.limit` (95% heap untuk Real Memory Circuit Breaker) yang menggagalkan satu kueri rakus demi menyelamatkan seluruh node</li>
<li>Memantau antrean dan penolakan pada thread pool `write`, `search`, dan `management` lewat `GET /_cat/thread_pool?v`</li>
<li>Mengapa menaikkan ukuran antrean (`queue_size`) secara membabi-buta justru memperburuk latensi ekor dan memori</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Circuit Breaker = mekanisme estimasi memori pra-eksekusi yang menolak kueri/agregasi berisiko OOM sebelum meruntuhkan JVM; Thread Pool Rejection = penolakan permintaan (`429`) ketika semua worker thread dan antreannya penuh.</p>
<h4>Rumus &amp; prosedur</h4><p>Jika menemui `circuit_breaking_exception` atau `EsRejectedExecutionException`, perbaiki kueri/agregasi berat atau tambahkan node data—jangan menaikkan batas circuit breaker di atas 95% atau memperbesar thread pool melampaui jumlah core CPU.</p>
<h4>Contoh &amp; latihan</h4><p>Kasus: Kueri agregasi `terms` tanpa batas pada field ber-kardinalitas tinggi memicu `Data too large, data for [&lt;reusable_buffer&gt;] would be larger than limit`. Log tersebut langsung menunjuk kueri pelaku sehingga tim bisa menggantinya ke `composite` aggregation. Uji pemahaman: Apa arti nilai `rejected` yang terus bertambah pada kolom `write` di `_cat/thread_pool`? -&gt; Laju pengiriman `_bulk` dari klien melebihi kapasitas CPU/I/O disk node data; klien harus menurunkan laju pengiriman atau menambah shard/node.</p>
<h4>Batas Cakupan</h4><p>Cakupan: Proteksi stabilitas JVM dan diagnostik thread pool.</p>
<h4>Keterkaitan</h4><p>Melengkapi manajemen memori Subbab C.</p>
<h4>Kesalahan umum</h4><p>Memperbesar `thread_pool.write.queue_size` menjadi 10.000 saat terjadi error `429`, yang hanya menumpuk payload bulk di heap hingga node crash.</p>
  <p><strong>Sumber:</strong> Elastic Docs v8: Circuit Breaker Settings &amp; Thread Pools.</p>
</details>
<details>
<summary><h3>E. Benchmarking Terkendali dengan Rally dan Penyetelan OS (File Descriptors, `vm.max_map_count`)</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu memvalidasi kapasitas klaster menggunakan alat benchmark resmi Elastic Rally serta memastikan prasyarat kernel Linux terpenuhi.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Prasyarat kernel wajib Linux untuk Elasticsearch: `vm.max_map_count &gt;= 262144` (untuk mmap segmen Lucene) dan `ulimit -n &gt;= 65535`</li>
<li>Menggunakan Elastic Rally untuk mengukur throughput indexing, latensi p99 kueri, dan GC time sebelum go-live</li>
<li>Menghindari perangkap benchmark sintetis (seperti cache warming semu atau dataset terlalu kecil yang muat 100% di RAM)</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>`vm.max_map_count` = batas jumlah area memori terpetakan (`mmap`) per proses di Linux yang dibutuhkan Lucene untuk membaca segmen; Elastic Rally = kerangka kerja benchmarking resmi untuk menyimulasikan beban kerja nyata Elasticsearch.</p>
<h4>Rumus &amp; prosedur</h4><p>Jalankan uji beban memakai Elastic Rally dengan track yang menyerupai ukuran dokumen dan distribusi kueri produksi Anda sebelum menentukan spesifikasi final klaster.</p>
<h4>Contoh &amp; latihan</h4><p>Kasus: Kontainer Elasticsearch produksi gagal menyala saat bootstrap check dengan pesan `max virtual memory areas vm.max_map_count [65530] is too low`; menyetel `sysctl -w vm.max_map_count=262144` di host Kubernetes menyelesaikan bootstrap check. Uji pemahaman: Mengapa Elasticsearch menolak berjalan di mode produksi jika `vm.max_map_count` di bawah 262.144? -&gt; Karena Lucene memetakan file segmen langsung ke ruang alamat virtual (`MMapDirectory`); batas terlalu rendah akan menyebabkan kegagalan pembukaan segmen secara acak saat jumlah shard bertambah.</p>
<h4>Batas Cakupan</h4><p>Cakupan: Prasyarat sistem operasi dan metodologi benchmarking.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 14 sebelum masuk ke optimasi performa kueri pada Bab 15.</p>
<h4>Kesalahan umum</h4><p>Menjalankan Elasticsearch di VM produksi dengan batas default `ulimit -n 1024` sehingga gagal membuka file segmen saat beban naik.</p>
  <p><strong>Sumber:</strong> Elastic Docs v8: Important System Configuration &amp; Elastic Rally Documentation.</p>
</details>
</details>

<details>
<summary><h2>Bab 15: Optimasi Performa Kueri, Caching, dan Penghindaran Anti-Pola</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengupas teknik percepatan pencarian di Elasticsearch 8.x: tiga lapisan cache (OS Page Cache, Node Query Cache, Shard Request Cache), diagnostik Profile API dan Slow Logs, refaktor anti-pola, Block-Max WAND dengan track_total_hits, serta Task Management API.</p>
<details>
<summary><h3>A. Tiga Lapisan Cache Elasticsearch: Page Cache, Node Query Cache, dan Shard Request Cache</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu membedakan cara kerja dan target masing-masing lapisan cache di Elasticsearch 8.x agar kueri berulang merespons dalam hitungan milidetik.</p>
<h4>Poin bahasan</h4>
<ul>
<li>OS Page Cache: menyimpan blok file segmen Lucene di RAM tanpa biaya serialisasi JVM</li>
<li>Node Query Cache: men-cache hasil bitset klausa `filter` yang sering dipakai (berbasis segmen dengan &gt;10.000 dokumen atau &gt;3% total shard)</li>
<li>Shard Request Cache: men-cache hasil akhir `size: 0` (agregasi, total hits) per shard yang otomatis diinvalidasi saat `refresh`</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Shard Request Cache = cache tingkat shard untuk hasil akhir permintaan `size: 0` (seperti dasbor agregasi); Node Query Cache = cache bitset dokumen per segmen untuk filter yang sering berulang.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk memaksimalkan Shard Request Cache pada dasbor, bulatkan rentang waktu kueri ke menit atau jam penuh (`now-1h/m`) daripada timestamp detik yang selalu berubah (`now-1h`).</p>
<h4>Contoh &amp; latihan</h4><p>Kasus: Dasbor Kibana menyaring `"gte": "now-1h"` tanpa pembulatan, sehingga setiap detik string kuerinya berubah dan tidak pernah mengenai Shard Request Cache. Mengubahnya ke `"now-1h/m"` meningkatkan cache hit rate dari 0% menjadi 94%. Uji pemahaman: Apa yang terjadi pada Shard Request Cache setiap kali indeks mengalami `refresh` (default setiap 1 detik)? -&gt; Cache tersebut diinvalidasi untuk shard yang menerima segmen baru; itulah sebabnya indeks log yang jarang dibaca tidak banyak terbantu oleh Request Cache jika refresh terlalu sering.</p>
<h4>Batas Cakupan</h4><p>Cakupan: Arsitektur caching multi-lapis di Elasticsearch.</p>
<h4>Keterkaitan</h4><p>Memulai pembahasan optimasi performa baca (query) setelah optimasi tulis di Bab 14.</p>
<h4>Kesalahan umum</h4><p>Menggunakan nilai `now` tanpa pembulatan `/m` di kueri filter berulang sehingga cache kueri selalu miss.</p>
  <p><strong>Sumber:</strong> Elastic Docs v8: Shard Request Cache &amp; Node Query Cache Settings.</p>
</details>
<details>
<summary><h3>B. Mendiagnosis Kueri Lambat dengan Search Profile API dan Slow Logs</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu membedah biaya eksekusi milidetik tiap sub-kueri Lucene lewat `profile: true` serta menangkap kueri bermasalah di produksi via Search Slow Logs.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Mengaktifkan `"profile": true` pada `_search` untuk melihat breakdown waktu per tahap Lucene (`build_scorer`, `next_doc`, `advance`, `match`) per shard</li>
<li>Mengidentifikasi hambatan pada fase `fetch` vs fase `query`</li>
<li>Mengonfigurasi `index.search.slowlog.threshold.query.warn` dan `.fetch.warn` untuk mendeteksi kueri lambat secara pasif di produksi</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Search Profile API = alat diagnostik yang mencatat waktu eksekusi rinci setiap komponen kueri dan agregasi Lucene dalam nanodetik; Search Slow Log = pencatatan otomatis kueri yang melampaui ambang batas latensi tertentu.</p>
<h4>Rumus &amp; prosedur</h4><p>Aktifkan Search Slow Logs pada ambang wajar (misalnya `warn: 2s`, `info: 500ms`) di seluruh indeks produksi agar kueri mahal dari aplikasi langsung terdeteksi.</p>
<h4>Contoh &amp; latihan</h4><p>Kasus: Pencarian lambat 1,8 detik dianalisis memakai `"profile": true`; ternyata fase `query` hanya memakan 12 ms, tetapi fase `fetch` memakan 1.750 ms karena `size: 500` memuat `_source` JSON berukuran 200 KB per dokumen. Menurunkan `size: 20` dan menyaring `_source` memangkas total waktu ke 25 ms. Uji pemahaman: Mengapa `"profile": true` tidak boleh dinyalakan permanen di produksi? -&gt; Karena instrumentasi profil Lucene menambah overhead CPU yang sangat besar pada setiap eksekusi kueri.</p>
<h4>Batas Cakupan</h4><p>Cakupan: Instrumentasi profil kueri dan audit slow logs.</p>
<h4>Keterkaitan</h4><p>Memberikan alat ukur objektif sebelum melakukan perbaikan kueri.</p>
<h4>Kesalahan umum</h4><p>Menebak-nebak bagian kueri yang lambat tanpa memeriksa apakah waktunya habis di fase `query`, `aggregation`, atau `fetch`.</p>
  <p><strong>Sumber:</strong> Elastic Docs v8: Profile API &amp; Index Slow Logs.</p>
</details>
<details>
<summary><h3>C. Anti-Pola Kueri Berbahaya: Leading Wildcard, Deep Paging, dan Script Score Berat</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu mengenali dan merefaktor pola kueri yang menyebabkan lonjakan CPU atau OutOfMemoryError pada klaster.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Refaktor `wildcard: "*kata*"` menjadi `ngram`/`edge_ngram` atau tipe field `wildcard`</li>
<li>Refaktor `from: 50000` menjadi `search_after` + PIT</li>
<li>Mengganti `script` filter di `bool.filter` dengan field turunan pre-computed saat ingest atau `runtime_mappings` yang dibatasi setelah filter indeks</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Pre-Computed Field = nilai hasil kalkulasi yang dihitung sekali saat ingest/indexing agar kueri tinggal melakukan filter cepat di inverted index/BKD tree; Runtime Field = field yang dievaluasi saat kueri (schema on read).</p>
<h4>Rumus &amp; prosedur</h4><p>Jika Anda sering memfilter berdasarkan hasil perhitungan dua field (misalnya `margin = harga - modal`), hitung dan indeks field `margin` saat indexing atau via Ingest Pipeline, bukan di `script` saat kueri.</p>
<h4>Contoh &amp; latihan</h4><p>Kasus: Kueri analitik memakai Painless script `doc['harga'].value - doc['diskon'].value &gt; 100000` pada 50 juta dokumen sehingga setiap kueri memakan waktu 6 detik. Menambahkan field `harga_net` saat ingest dan memakai `range` BKD tree mempercepatnya menjadi 9 ms. Uji pemahaman: Kapan `runtime_mappings` aman digunakan? -&gt; Untuk eksplorasi ad-hoc atau pada subset dokumen kecil yang sudah disaring ketat lebih dulu oleh filter indeks standar di `bool.filter`.</p>
<h4>Batas Cakupan</h4><p>Cakupan: Identifikasi dan refaktor anti-pola kueri produksi.</p>
<h4>Keterkaitan</h4><p>Menerapkan hasil temuan Profile API Subbab B.</p>
<h4>Kesalahan umum</h4><p>Menempatkan kueri skrip atau `runtime_mappings` sebagai satu-satunya syarat tanpa filter indeks awal (`term`/`range`).</p>
  <p><strong>Sumber:</strong> Elastic Docs v8: Tune for Search Speed &amp; Runtime Fields.</p>
</details>
<details>
<summary><h3>D. Mengoptimalkan Pencarian yang Tidak Membutuhkan Skor: `constant_score` dan `track_total_hits`</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu memaksimalkan algoritma Block-Max WAND dan melewati perhitungan hitung-total eksak dengan menyetel `track_total_hits` secara cerdas.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Cara kerja `track_total_hits: 10000` (default Elasticsearch 8.x): berhenti menghitung jumlah kecocokan persis setelah 10.000 dokumen agar Block-Max WAND dapat melompati blok postings list</li>
<li>Dampak menyetel `track_total_hits: true` pada indeks besar (mematikan optimasi early termination WAND)</li>
<li>Menggunakan `constant_score` atau `bool.filter` saat urutan hasil ditentukan oleh `sort` (`@timestamp`, `harga`), bukan relevansi BM25</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Block-Max WAND = algoritma optimasi Lucene yang melompati blok postings list jika skor maksimum blok tersebut tidak mungkin masuk top-K; `track_total_hits` = batas penghitungan jumlah total dokumen cocok.</p>
<h4>Rumus &amp; prosedur</h4><p>Pertahankan `track_total_hits: 10000` (atau setel `false` jika UI tidak menampilkan total halaman) pada kueri pencarian publik agar optimasi Block-Max WAND bekerja maksimal.</p>
<h4>Contoh &amp; latihan</h4><p>Kasus: Situs berita menampilkan teks `'Ditemukan 1.432.890 artikel'` dengan menyetel `track_total_hits: true`, menyebabkan latensi p95 pencarian 220 ms. Mengubahnya ke default `10000` ('Lebih dari 10.000 hasil') menurunkan latensi p95 ke 34 ms. Uji pemahaman: Mengapa menyetel `sort` berdasarkan `@timestamp` tanpa menyaring skor membuat `bool.filter` lebih cepat daripada `bool.must`? -&gt; Karena `bool.filter` tidak perlu menghitung skor BM25 sama sekali untuk dokumen yang cocok.</p>
<h4>Batas Cakupan</h4><p>Cakupan: Early termination (Block-Max WAND) dan penghindaran komputasi skor tak perlu.</p>
<h4>Keterkaitan</h4><p>Melengkapi teknik optimasi kecepatan baca Subbab A–C.</p>
<h4>Kesalahan umum</h4><p>Menyetel `track_total_hits: true` secara global di semua endpoint pencarian hanya untuk menampilkan angka total juta dokumen di UI.</p>
  <p><strong>Sumber:</strong> Elastic Docs v8: Tune for Search Speed (`track_total_hits` &amp; Block-Max WAND).</p>
</details>
<details>
<summary><h3>E. Penyetelan Concurrency Pencarian: `max_concurrent_shard_requests`, Search Shards API, dan Search Cancellation</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu mengendalikan paralelisme kueri lintas shard serta membatalkan kueri bermasalah yang sedang berjalan memakai Task Management API.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Memeriksa shard mana saja yang benar-benar akan disentuh kueri menggunakan `GET /&lt;indeks&gt;/_search_shards`</li>
<li>Mengatur `max_concurrent_shard_requests` agar satu pencarian pada indeks ber-shard banyak tidak memonopoli semua thread node</li>
<li>Memantau dan membatalkan kueri berjalan lama melalui `GET /_tasks?actions=*search*` dan `POST /_tasks/&lt;task_id&gt;/_cancel`</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Task Management API = antarmuka untuk memantau dan membatalkan operasi jangka panjang (seperti `_search`, `_reindex`, `_delete_by_query`) yang sedang berjalan di klaster; `ccs_minimize_roundtrips` = opsi efisiensi pencarian lintas klaster.</p>
<h4>Rumus &amp; prosedur</h4><p>Biasakan menyertakan parameter `timeout` (misalnya `"timeout": "5s"`) pada kueri pencarian pengguna agar kueri anomali berhenti tepat waktu dan tidak menumpuk thread.</p>
<h4>Contoh &amp; latihan</h4><p>Kasus: Insinyur tanpa sengaja menjalankan kueri regex berat di Kibana yang menyita CPU seluruh node data. Dengan `GET /_tasks?detailed=true&amp;actions=*search*`, administrator menemukan `task_id` pelaku dan membatalkannya seketika melalui `POST /_tasks/&lt;id&gt;/_cancel`. Uji pemahaman: Apa yang terjadi di Elasticsearch saat koneksi HTTP klien terputus (`client timeout`) sementara kueri masih berjalan? -&gt; Sejak Elasticsearch 8.x, dukungan pembatalan otomatis ketika klien menutup koneksi membantu menghentikan eksekusi shard lebih cepat jika didukung klien.</p>
<h4>Batas Cakupan</h4><p>Cakupan: Manajemen tugas pencarian aktif dan kontrol konkurensi shard.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 15 sebelum masuk ke keamanan produksi di Bab 16.</p>
<h4>Kesalahan umum</h4><p>Membiarkan kueri `_search` atau `_delete_by_query` berjalan tanpa `timeout` dan tanpa mengetahui cara membatalkannya lewat `_tasks`.</p>
  <p><strong>Sumber:</strong> Elastic Docs v8: Task Management API &amp; Search Shards API.</p>
</details>
</details>

<details>
<summary><h2>Bab 16: Keamanan Klaster Elasticsearch: TLS, RBAC, API Key, dan Enkripsi</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas pengamanan menyeluruh klaster Elasticsearch 8.x: TLS/mTLS transport dan HTTP, RBAC dengan Document/Field-Level Security, integrasi SSO dan API Key, audit logging serta kepatuhan UU PDP, dan hardening produksi.</p>
<details>
<summary><h3>A. Enkripsi Transport Layer &amp; HTTP Layer (TLS/mTLS) di Klaster Produksi</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu mengamankan lalu lintas komunikasi internal antar-node (port 9300) dan lalu lintas klien REST (port 9200) memakai sertifikat TLS.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Perbedaan sertifikat Transport (`9300`, wajib mTLS antar-node untuk mencegah node ilegal bergabung ke klaster) dan HTTP (`9200`, TLS untuk klien/Kibana)</li>
<li>Membuat CA internal dan sertifikat node menggunakan `elasticsearch-certutil`</li>
<li>Verifikasi `verification_mode: full` vs `certificate` dan rotasi sertifikat tanpa downtime</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Transport Layer TLS = enkripsi dan autentikasi timbal balik (mTLS) untuk seluruh komunikasi antar-node klaster pada port 9300; HTTP Layer TLS = enkripsi koneksi REST API klien dan Kibana pada port 9200.</p>
<h4>Rumus &amp; prosedur</h4><p>Jangan pernah menonaktifkan `xpack.security.transport.ssl.enabled` pada klaster multi-node; di mode produksi Elasticsearch 8.x, klaster bahkan menolak menyala jika TLS transport tidak dikonfigurasi.</p>
<h4>Contoh &amp; latihan</h4><p>Kasus: Klaster 5 node menggunakan `elasticsearch-certutil ca` dan `cert --dns` untuk menerbitkan sertifikat PKCS#12 unik per node dengan `verification_mode: full`, sehingga node asing yang mencoba bergabung ke port 9300 otomatis ditolak oleh handshake mTLS. Uji pemahaman: Mengapa `verification_mode: full` lebih aman daripada `certificate`? -&gt; Karena `full` selain memverifikasi rantai tanda tangan CA, juga memverifikasi kesesuaian hostname/IP pada SAN sertifikat untuk mencegah serangan spoofing antar-server.</p>
<h4>Batas Cakupan</h4><p>Cakupan: Keamanan jaringan dan enkripsi komunikasi klaster.</p>
<h4>Keterkaitan</h4><p>Memulai pembahasan keamanan mendalam setelah menyentuh dasar 8.x di Bab 1E.</p>
<h4>Kesalahan umum</h4><p>Memakai satu sertifikat yang sama tanpa verifikasi hostname atau membiarkan HTTP port 9200 terbuka tanpa TLS di jaringan publik.</p>
  <p><strong>Sumber:</strong> Elastic Docs v8: Encrypting Communications in Elasticsearch &amp; Certutil.</p>
</details>
<details>
<summary><h3>B. Kontrol Akses Berbasis Peran (RBAC), Document-Level Security (DLS), dan Field-Level Security (FLS)</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu menerapkan prinsip least-privilege hingga tingkat indeks, baris dokumen (DLS), dan kolom field (FLS).</p>
<h4>Poin bahasan</h4>
<ul>
<li>Menyusun Role dengan hak akses terpisah: `cluster` privileges vs `indices` privileges (`read`, `write`, `create_doc`, `manage`)</li>
<li>Menerapkan Document-Level Security (DLS) memakai Query DSL pada definisi Role (misal `{"term": {"departemen": "keuangan"}}`)</li>
<li>Menerapkan Field-Level Security (FLS) untuk menyembunyikan field sensitif (`gaji`, `nik`) dari peran tertentu</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Document-Level Security (DLS) = pembatasan baris dokumen yang boleh dibaca suatu Role menggunakan filter kueri otomatis; Field-Level Security (FLS) = pembatasan field JSON mana saja yang boleh dikembalikan kepada suatu Role.</p>
<h4>Rumus &amp; prosedur</h4><p>Berikan peran `create_doc` (hanya boleh menambah dokumen baru, tidak boleh menimpa/menghapus) kepada agen pengumpul log seperti Filebeat atau Logstash.</p>
<h4>Contoh &amp; latihan</h4><p>Kasus: Satu indeks `karyawan` menyimpan profil seluruh staf. Dengan DLS `{"term": {"cabang": "Surabaya"}}` dan FLS `"except": ["gaji_pokok", "npwp"]`, manajer cabang Surabaya hanya melihat staf cabangnya tanpa akses ke data gaji dan NPWP. Uji pemahaman: Apa risiko memberikan hak `all` atau `delete` pada indeks log kepada agen Filebeat di server aplikasi? -&gt; Jika satu server aplikasi diretas, penyerang dapat memakai kredensial agen tersebut untuk menghapus jejak log intrusinya di klaster Elasticsearch.</p>
<h4>Batas Cakupan</h4><p>Cakupan: Otorisasi granular RBAC, DLS, dan FLS.</p>
<h4>Keterkaitan</h4><p>Mengamankan akses data setelah saluran komunikasi terenkripsi di Subbab A.</p>
<h4>Kesalahan umum</h4><p>Memberikan role bawaan `superuser` kepada aplikasi backend atau layanan BI yang hanya butuh membaca satu indeks tertentu.</p>
  <p><strong>Sumber:</strong> Elastic Docs v8: Role-Based Access Control (RBAC), Document-Level Security, &amp; Field-Level Security.</p>
</details>
<details>
<summary><h3>C. Autentikasi Enterprise (OIDC, SAML, LDAP) dan Manajemen API Key yang Aman</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu mengintegrasikan login pengguna Kibana dengan penyedia identitas perusahaan (SSO) serta mengelola API Key layanan berumur terbatas.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Konfigurasi Realm urutan autentikasi (`native`, `ldap`, `oidc`, `saml`) di `elasticsearch.yml`</li>
<li>Membuat API Key dengan hak akses tersempit (`role_descriptors`) dan masa berlaku (`expiration`) untuk microservice</li>
<li>Melakukan rotasi dan pencabutan (`invalidate`) API Key secara terpusat tanpa me-restart klaster</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Authentication Realm = modul penyedia verifikasi identitas pengguna di Elasticsearch; Role Mapping = aturan pemetaan grup dari LDAP/OIDC ke Role Elasticsearch secara otomatis.</p>
<h4>Rumus &amp; prosedur</h4><p>Gunakan API Key ber-`expiration` dan pembatasan indeks spesifik untuk setiap microservice alih-alih membagikan akun `elastic` superuser.</p>
<h4>Contoh &amp; latihan</h4><p>Kasus: Perusahaan menghubungkan Kibana dengan Google Workspace/Okta via OIDC; staf baru yang masuk grup `sre-team` otomatis mendapat Role `observability_editor` lewat Role Mapping tanpa perlu membuat akun manual di Elasticsearch. Uji pemahaman: Apa keunggulan API Key dibanding username/password akun `native` untuk koneksi microservice? -&gt; API Key dapat dibatasi cakupannya (hanya irisan hak akses tertentu), memiliki tanggal kedaluwarsa otomatis, dan mudah dicabut per layanan tanpa memengaruhi layanan lain.</p>
<h4>Batas Cakupan</h4><p>Cakupan: Integrasi SSO dan manajemen kredensial layanan.</p>
<h4>Keterkaitan</h4><p>Melengkapi otorisasi RBAC Subbab B dengan autentikasi terpusat.</p>
<h4>Kesalahan umum</h4><p>Menanamkan kredensial akun superuser `elastic` di file `.env` puluhan microservice.</p>
  <p><strong>Sumber:</strong> Elastic Docs v8: Configuring Realms (OIDC/SAML/LDAP) &amp; Create API Key API.</p>
</details>
<details>
<summary><h3>D. Audit Logging, Kepatuhan Privasi (UU PDP), dan Enkripsi Disk</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu mencatat jejak akses data sensitif melalui Audit Logging serta memenuhi kewajiban privasi data pengguna seperti hak penghapusan.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Mengaktifkan `xpack.security.audit.enabled: true` untuk merekam kegagalan autentikasi, akses ditolak, dan perubahan konfigurasi keamanan</li>
<li>Strategi pemenuhan hak hapus (Right to Erasure / UU PDP Indonesia): `_delete_by_query` vs indeks terenkripsi per tenant</li>
<li>Enkripsi data at-rest di lapisan sistem file/volume cloud (LUKS, AWS EBS KMS, GCP CMEK) karena Lucene sendiri tidak mengenkripsi segmen</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Audit Logging = pencatatan peristiwa keamanan (login gagal, akses indeks ditolak, perubahan role) untuk forensik dan kepatuhan; Encryption at Rest = enkripsi penyimpanan disk fisik/volume cloud untuk melindungi file segmen Lucene.</p>
<h4>Rumus &amp; prosedur</h4><p>Aktifkan enkripsi volume disk di level OS/Cloud Provider (KMS) dan pisahkan indeks audit keamanan ke klaster pemantauan terdedikasi agar tidak mudah dimodifikasi.</p>
<h4>Contoh &amp; latihan</h4><p>Kasus: Untuk mematuhi UU PDP, platform menyimpan `user_id` terpseudonimisasi pada log analitik dan mengeksekusi `POST /profil_pelanggan/_delete_by_query` saat pengguna mengajukan penghapusan akun, lalu menjadwalkan `only_expunge_deletes` agar data fisik benar-benar lenyap dari segmen. Uji pemahaman: Mengapa memanggil `DELETE` saja belum langsung menghapus teks asli dari disk di Lucene? -&gt; Karena segmen bersifat imutabel; dokumen baru hanya ditandai di file `.del` hingga proses segment merge berikutnya menulis ulang segmen tanpa dokumen tersebut.</p>
<h4>Batas Cakupan</h4><p>Cakupan: Audit kepatuhan, privasi data, dan enkripsi penyimpanan.</p>
<h4>Keterkaitan</h4><p>Menghubungkan sifat segmen imutabel Bab 2D dengan tuntutan regulasi privasi.</p>
<h4>Kesalahan umum</h4><p>Mengira file segmen Lucene terenkripsi otomatis saat TLS jaringan diaktifkan.</p>
  <p><strong>Sumber:</strong> Elastic Docs v8: Security Audit Logging &amp; Encrypting Data at Rest; UU No. 27 Tahun 2022 (UU PDP).</p>
</details>
<details>
<summary><h3>E. Hardening Node dan Perlindungan Endpoint Berbahaya di Produksi</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu mengeraskan konfigurasi klaster produksi dengan membatasi IP binding, menonaktifkan wildcard delete destruktif, dan memproteksi Painless scripts.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Mengisolasi port `9200` dan `9300` pada jaringan privat/VPC, tidak pernah mengekspos langsung ke internet publik</li>
<li>Menyetel `action.destructive_requires_name: true` agar perintah `DELETE /*` atau `DELETE /_all` yang tidak sengaja tertolak</li>
<li>Membatasi fungsi skrip Painless (`script.allowed_types`, `script.allowed_contexts`) dan menonaktifkan HTTP compression jika memproses rahasia rentan CRIME/BREACH</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Destructive Requires Name = pengaman klaster yang mewajibkan nama indeks eksplisit (melarang wildcard `*`) pada operasi penghapusan indeks; Network Isolation = pembatasan akses klaster hanya dari subnet VPC internal atau Reverse Proxy/API Gateway.</p>
<h4>Rumus &amp; prosedur</h4><p>Selalu aktifkan `action.destructive_requires_name: true` di `elasticsearch.yml` dan tempatkan aplikasi backend sebagai perantara (jangan biarkan browser klien menembak langsung endpoint `_search` Elasticsearch).</p>
<h4>Contoh &amp; latihan</h4><p>Kasus: Operator bermaksud menghapus indeks uji `test-2026` di terminal tetapi salah ketik `DELETE /test*` yang berpotensi menghapus indeks lain; pengaturan `action.destructive_requires_name: true` langsung memblokir perintah tersebut dengan error. Uji pemahaman: Mengapa aplikasi web tidak boleh langsung mengekspos URL Elasticsearch ke JavaScript frontend? -&gt; Karena penyerang dapat memodifikasi payload Query DSL dari browser untuk mengirim kueri mahal (DoS), menguras data lewat `size: 10000`, atau mengeksploitasi agregasi berat.</p>
<h4>Batas Cakupan</h4><p>Cakupan: Hardening operasional dan perlindungan serangan DoS/human error.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 16 sebelum masuk ke pencadangan dan pemulihan bencana di Bab 17.</p>
<h4>Kesalahan umum</h4><p>Mengekspos port 9200 Elasticsearch langsung ke internet publik atau mengizinkan frontend memanggil `_search` tanpa lapisan API backend.</p>
  <p><strong>Sumber:</strong> Elastic Docs v8: Network Settings &amp; Index Deletion Safeguards.</p>
</details>
</details>

<details>
<summary><h2>Bab 17: Snapshot, Restore, Disaster Recovery, dan Cross-Cluster Replication (CCR)</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas ketahanan data dan kelangsungan bisnis: Snapshot/Restore inkremental ke S3/GCS, otomasi SLM dan uji restore, replikasi lintas region (CCR/CCS), rolling upgrade tanpa downtime, serta runbook pemulihan klaster red.</p>
<details>
<summary><h3>A. Arsitektur Snapshot dan Restore: Penyimpanan S3/GCS/MinIO dan Sifat Inkremental</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu mengonfigurasi repositori snapshot ke object storage serta memahami mekanisme deduplikasi segmen inkremental.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Mengapa menyalin folder `/var/lib/elasticsearch` secara langsung saat node menyala menghasilkan backup korup (segmen terus berubah)</li>
<li>Cara kerja Snapshot API: menyalin segmen Lucene yang sudah tidak berubah secara **inkremental** ke S3, GCS, Azure Blob, atau MinIO</li>
<li>Menjalankan `PUT /_snapshot/&lt;repo&gt;/&lt;nama&gt;` dengan `include_global_state` dan memantau progres lewat `_status`</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Snapshot = salinan konsisten titik-waktu dari indeks dan Cluster State yang diambil secara resmi melalui Snapshot API; Incremental Segment Copy = mekanisme snapshot yang hanya mengunggah segmen Lucene baru yang belum ada di repositori.</p>
<h4>Rumus &amp; prosedur</h4><p>Gunakan selalu Snapshot Lifecycle Management (SLM) ke object storage (S3/GCS/MinIO), jangan pernah mengandalkan salinan filesystem mentah atau hanya mengandalkan replica shard sebagai pengganti backup.</p>
<h4>Contoh &amp; latihan</h4><p>Kasus: Indeks katalog 500 GB mengambil snapshot pertama selama 40 menit. Snapshot harian berikutnya hanya memakan waktu 2 menit karena 95% segmen besar belum berubah dan hanya segmen baru yang diunggah ke S3. Uji pemahaman: Mengapa Replica Shard tidak bisa menggantikan Snapshot? -&gt; Karena jika seseorang tidak sengaja menjalankan `DELETE /produk` atau `delete_by_query`, penghapusan tersebut langsung direplikasi ke semua replica secara sinkron.</p>
<h4>Batas Cakupan</h4><p>Cakupan: Mekanisme backup resmi Elasticsearch berbasis Snapshot API.</p>
<h4>Keterkaitan</h4><p>Memulai pembahasan ketahanan data dan pemulihan bencana.</p>
<h4>Kesalahan umum</h4><p>Menganggap `number_of_replicas: 1` sudah cukup sebagai cadangan data dan tidak pernah menyiapkan Snapshot.</p>
  <p><strong>Sumber:</strong> Elastic Docs v8: Snapshot and Restore &amp; S3 Repository Plugin.</p>
</details>
<details>
<summary><h3>B. Otomasi Pencadangan dengan Snapshot Lifecycle Management (SLM) dan Uji Restore Berkala</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu menjadwalkan snapshot otomatis, retensi snapshot lama, serta melakukan restore selektif atau rename indeks tanpa menimpa indeks aktif.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Membuat kebijakan SLM (`schedule` cron, `name` ber-date math, `retention`: `expire_after`, `min_count`, `max_count`)</li>
<li>Teknik Restore aman: memulihkan hanya indeks spesifik dengan `rename_pattern` &amp; `rename_replacement` (misal `produk` -&gt; `produk_restored`)</li>
<li>Pentingnya latihan pemulihan (Restore Drill) ke klaster staging untuk memverifikasi RPO dan RTO</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>SLM (Snapshot Lifecycle Management) = penjadwal otomatis pembuatan dan pembersihan snapshot di dalam Elasticsearch; `rename_pattern` = opsi saat restore untuk mengganti nama indeks tujuan agar tidak bentrok dengan indeks produksi aktif.</p>
<h4>Rumus &amp; prosedur</h4><p>Lakukan uji restore berkala setiap kuartal ke klaster terpisah dan ukur waktu pemulihan aktual (RTO) terhadap target SLA bisnis.</p>
<h4>Contoh &amp; latihan</h4><p>Kasus: Bug skrip sinkronisasi menghapus 50.000 dokumen penting pada indeks `transaksi`. Tim memulihkan snapshot 1 jam lalu memakai `POST /_snapshot/s3_repo/snap-12/_restore` dengan `rename_pattern: "(.+)"`, `rename_replacement: "restored_$1"`, lalu menyalin ulang dokumen yang hilang lewat `_reindex`. Uji pemahaman: Apa fungsi `min_count` pada retensi SLM? -&gt; Menjamin setidaknya sejumlah N snapshot terakhir tidak akan dihapus meskipun umurnya sudah melampaui `expire_after`, mencegah kondisi nol backup jika job snapshot sempat gagal beberapa hari.</p>
<h4>Batas Cakupan</h4><p>Cakupan: Otomasi SLM dan prosedur restore yang aman.</p>
<h4>Keterkaitan</h4><p>Mengotomatiskan mekanisme snapshot dari Subbab A.</p>
<h4>Kesalahan umum</h4><p>Menjadwalkan SLM tanpa pernah menguji proses restore-nya hingga terjadi insiden nyata.</p>
  <p><strong>Sumber:</strong> Elastic Docs v8: Snapshot Lifecycle Management (SLM) &amp; Restore a Snapshot.</p>
</details>
<details>
<summary><h3>C. Cross-Cluster Replication (CCR) dan Cross-Cluster Search (CCS) untuk Multi-Region</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu merancang arsitektur multi-datacenter untuk Disaster Recovery aktif-pasif (CCR) dan pencarian gabungan lintas klaster (CCS).</p>
<h4>Poin bahasan</h4>
<ul>
<li>Cara kerja Cross-Cluster Replication (CCR): leader index di region utama direplikasi secara asinkron ke follower index di region DR</li>
<li>Perbedaan CCR (replikasi data aktif untuk failover RPO rendah &amp; latensi baca lokal) vs Snapshot/Restore (RPO lebih panjang, biaya rendah)</li>
<li>Cross-Cluster Search (CCS) untuk mengkueri klaster regional (misal `cluster_jakarta:logs-*,cluster_singapura:logs-*`) dari satu Kibana pusat</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>CCR (Cross-Cluster Replication) = replikasi asinkron indeks dari leader cluster ke follower cluster untuk DR dan geo-locality; CCS (Cross-Cluster Search) = kemampuan mengeksekusi satu kueri/agregasi lintas beberapa klaster Elasticsearch.</p>
<h4>Rumus &amp; prosedur</h4><p>Gunakan CCS untuk menyatukan tampilan observabilitas klaster regional tanpa memindahkan terabyte log ke satu klaster pusat, dan pertimbangkan CCR jika RPO Disaster Recovery menuntut jeda hitungan detik.</p>
<h4>Contoh &amp; latihan</h4><p>Kasus: Perusahaan multinasional menjalankan klaster Elasticsearch di region Jakarta dan Singapura. Tim SRE pusat memakai CCS dari satu Kibana untuk mengkorelasikan log kedua region, sementara indeks katalog produk direplikasi lewat CCR agar pengguna di kedua negara membaca dari klaster terdekat. Uji pemahaman: Bolehkah aplikasi menulis langsung ke *follower index* pada CCR? -&gt; Tidak; *follower index* bersifat read-only selama replikasi CCR aktif dan hanya bisa ditulis setelah dipromosikan saat failover.</p>
<h4>Batas Cakupan</h4><p>Cakupan: Arsitektur multi-klaster CCR dan CCS.</p>
<h4>Keterkaitan</h4><p>Memperluas strategi ketahanan dari satu klaster ke lintas region.</p>
<h4>Kesalahan umum</h4><p>Mencoba merentangkan satu klaster Elasticsearch tunggal lintas dua region dengan latensi jaringan &gt;30 ms (memicu ketidakstabilan kuorum Master dan replikasi sinkron lambat).</p>
  <p><strong>Sumber:</strong> Elastic Docs v8: Cross-Cluster Replication (CCR) &amp; Cross-Cluster Search (CCS).</p>
</details>
<details>
<summary><h3>D. Rolling Upgrade Elasticsearch 8.x Tanpa Downtime dan Pemeriksaan Kompatibilitas</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu menaikkan versi minor/patch Elasticsearch 8.x secara bertahap per node tanpa menghentikan layanan pencarian.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Urutan wajib upgrade dalam Elastic Stack: Elasticsearch -&gt; Kibana -&gt; Logstash / Elastic Agent</li>
<li>Langkah aman Rolling Upgrade per node: nonaktifkan `shard_allocation: primaries`, `synced_flush`/stop indexing sementara bila perlu, restart node versi baru, tunggu `green`, lalu lanjut node berikutnya</li>
<li>Menggunakan Upgrade Assistant di Kibana untuk mendeteksi pengaturan usang (deprecated settings) sebelum upgrade versi mayor</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Rolling Upgrade = pembaruan versi perangkat lunak node demi node secara bergiliran agar klaster tetap melayani trafik tanpa downtime; Upgrade Assistant = fitur Kibana yang memindai ketidakkompatibilitas indeks dan konfigurasi sebelum upgrade.</p>
<h4>Rumus &amp; prosedur</h4><p>Selalu nonaktifkan alokasi replica sementara (`cluster.routing.allocation.enable: primaries`) sebelum mematikan satu node untuk upgrade agar klaster tidak memindahkan puluhan gigabyte shard ke node lain hanya karena jeda restart 2 menit.</p>
<h4>Contoh &amp; latihan</h4><p>Kasus: Tim menaikkan versi klaster 6 node dari 8.11 ke 8.15 melalui rolling upgrade node demi node (dimulai dari node data, lalu master non-aktif, terakhir master aktif). Seluruh layanan pencarian tetap 100% online selama proses 45 menit. Uji pemahaman: Mengapa kita harus menyetel `cluster.routing.allocation.enable` ke `primaries` sebelum me-restart satu node untuk pemeliharaan? -&gt; Agar Master tidak langsung menyalin ulang seluruh shard yang ada di node tersebut ke node lain selama node sedang di-restart sebentar.</p>
<h4>Batas Cakupan</h4><p>Cakupan: Prosedur upgrade dan pemeliharaan node tanpa henti.</p>
<h4>Keterkaitan</h4><p>Menjaga ketersediaan layanan selama siklus hidup operasional klaster.</p>
<h4>Kesalahan umum</h4><p>Me-restart seluruh node klaster secara bersamaan atau membiarkan alokasi shard penuh memicu badai replikasi saat pemeliharaan rutin.</p>
  <p><strong>Sumber:</strong> Elastic Docs v8: Rolling Upgrades &amp; Upgrade Assistant.</p>
</details>
<details>
<summary><h3>E. Runbook Pemulihan Bencana: Menangani Node Hilang, Split-Brain, dan Unassigned Shards</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu menjalankan langkah triase dan pemulihan saat klaster mengalami kondisi `red` atau node data rusak permanen.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Membedakan penyebab `unassigned shards` via `_cluster/allocation/explain` (`ALLOCATION_DELAYED`, `NODE_LEFT`, `DISK_WATERMARK`)</li>
<li>Memanfaatkan `index.unassigned.node_left.delayed_timeout` (default `1m`, bisa dinaikkan ke `5m`) saat mengganti node rusak</li>
<li>Langkah terakhir saat primary shard benar-benar hilang permanen: memulihkan indeks dari Snapshot terbaru (bukan `allocate_empty_primary` yang menghilangkan data)</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Delayed Allocation = penundaan pemindahan shard sementara ketika sebuah node terputus agar klaster tidak menyalin ulang data jika node kembali online dalam hitungan menit; `reroute` API = perintah manual untuk mengintervensi penempatan shard.</p>
<h4>Rumus &amp; prosedur</h4><p>Jangan pernah menjalankan `POST /_cluster/reroute` dengan `allocate_empty_primary` sebelum memastikan tidak ada lagi node lama yang bisa diselamatkan dan tidak ada snapshot, karena perintah tersebut akan menulis primary kosong permanen.</p>
<h4>Contoh &amp; latihan</h4><p>Kasus: Satu node data mengalami kegagalan disk NVMe permanen sehingga beberapa primary shard yang kebetulan ber-replica 0 (kesalahan konfigurasi lama) membuat indeks berstatus `red`. Tim menghapus indeks rusak dan me-restore-nya dari snapshot SLM 30 menit sebelumnya. Uji pemahaman: Parameter apa yang mengatur berapa lama Master menunggu sebelum mulai mereplikasi ulang shard milik node yang terputus? -&gt; `index.unassigned.node_left.delayed_timeout`.</p>
<h4>Batas Cakupan</h4><p>Cakupan: Prosedur tanggap darurat klaster `red` dan pemulihan shard.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 17 sebelum masuk ke studi kasus industri Indonesia pada Bab 18.</p>
<h4>Kesalahan umum</h4><p>Langsung menjalankan `allocate_empty_primary` pada status `red` untuk memaksa klaster menjadi `green`, padahal hal itu membuang seluruh data pada shard yang hilang.</p>
  <p><strong>Sumber:</strong> Elastic Docs v8: Delayed Allocation, Cluster Reroute API, &amp; Troubleshooting Unassigned Shards.</p>
</details>
</details>

<details>
<summary><h2>Bab 18: Studi Kasus Industri Indonesia: Pencarian E-Commerce (Tokopedia) dan Logging/Observability (Gojek)</h2></summary>
<p><strong>Catatan:</strong> Bab ini menerapkan konsep Elasticsearch pada studi kasus nyata: pencarian katalog e-commerce Indonesia (Tokopedia), logging terpusat &amp; pencarian geospasial super-app (Gojek), audit trail fintech, enterprise search aman, serta integrasi klien aplikasi.</p>
<details>
<summary><h3>A. Studi Kasus E-Commerce Indonesia (Tokopedia): Arsitektur Pencarian Katalog Skala Jutaan Produk</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu merancang arsitektur pencarian marketplace Indonesia yang menangani jutaan SKU, bahasa gaul/singkatan lokal, dan filter faset instan.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Tantangan pencarian marketplace Indonesia: typo tinggi (`hape`, `sepatu cewe`), singkatan lokal (`ori`, `murmer`, `cod`), dan campuran Inggris-Indonesia</li>
<li>Desain skema multi-field: `nama_produk` (`standard` + `indonesian` + `edge_ngram`), `nested` varian warna/ukuran, dan sinyal bisnis (`terjual`, `rating`, `official_store`) lewat `rank_feature`</li>
<li>Pipeline sinkronisasi real-time stok &amp; harga dari database transaksi melalui Kafka CDC agar produk habis tidak terus muncul di peringkat atas</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Merchandising Boost = penyesuaian skor relevansi berbasis sinyal kualitas toko, rating, dan konversi di atas kecocokan teks BM25; Synonym Normalization = pemetaan bahasa gaul dan singkatan lokal ke istilah baku katalog.</p>
<h4>Rumus &amp; prosedur</h4><p>Pisahkan pembaruan frekuensi tinggi (seperti stok/harga yang berubah tiap detik) dari pembaruan deskripsi teks panjang, atau gunakan `rank_feature` dan sinkronisasi CDC bertahap untuk menekan beban segment merge.</p>
<h4>Contoh &amp; latihan</h4><p>Kasus: Pada ajang promo bulanan (seperti WIB / 12.12), trafik pencarian melonjak 8x lipat. Dengan memindahkan filter `lokasi_toko`, `gratis_ongkir`, dan `harga` ke `bool.filter` (Node Query Cache) serta memakai `track_total_hits: 10000`, latensi p99 tetap terjaga di bawah 45 ms. Uji pemahaman: Mengapa kata singkatan seperti `'hp'` atau `'ori'` di marketplace Indonesia sulit ditangani hanya oleh stemmer bahasa Indonesia standar? -&gt; Karena stemmer hanya memotong imbuhan baku, bukan menerjemahkan singkatan gaul; dibutuhkan daftar sinonim terkurasi (`synonym_graph`) dan sinyal perilaku klik.</p>
<h4>Batas Cakupan</h4><p>Cakupan: Arsitektur pencarian e-commerce berskala besar di Indonesia.</p>
<h4>Keterkaitan</h4><p>Mengaplikasikan Bab 3–8 dan Bab 14–15 pada domain marketplace Indonesia.</p>
<h4>Kesalahan umum</h4><p>Mengandalkan satu analyzer `standard` polos tanpa sinonim lokal dan tanpa memisahkan filter faset ke `bool.filter`.</p>
  <p><strong>Sumber:</strong> Tokopedia Engineering Blog &amp; Elastic E-Commerce Search Reference Architectures.</p>
</details>
<details>
<summary><h3>B. Studi Kasus Super-App Indonesia (Gojek): Observability, Centralized Logging, dan Pencarian Geospasial</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu merancang pipeline logging terpusat untuk ribuan microservice serta memahami pola pencarian lokasi geospasial pada super-app.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Pipeline logging terpusat skala ribuan pod Kubernetes: log JSON (ECS) -&gt; Fluent Bit / Filebeat -&gt; Kafka Buffer -&gt; Logstash/Ingest -&gt; Elasticsearch Data Streams</li>
<li>Pengendalian biaya log saat jam sibuk (makan siang &amp; pulang kerja): sampling log `DEBUG/INFO` yang repetitif sambil mempertahankan 100% log `ERROR` dan transaksi kritis</li>
<li>Pencarian POI (Point of Interest) GoFood/alamat memakai kombinasi `multi_match`, `fuzziness`, dan `_geo_distance` untuk memprioritaskan gerai terdekat</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Log Sampling = penyaringan sebagian log berlevel rendah (`INFO`/`DEBUG`) pada trafik sangat tinggi demi efisiensi biaya tanpa membuang error; Geo-Ranked Search = penggabungan relevansi nama tempat dengan peluruhan jarak geografis (`gauss` decay pada `geo_point`).</p>
<h4>Rumus &amp; prosedur</h4><p>Gunakan Kafka sebagai penyangga wajib di antara pengumpul log pod Kubernetes dan Elasticsearch agar lonjakan log saat insiden atau jam sibuk tidak menjatuhkan klaster logging.</p>
<h4>Contoh &amp; latihan</h4><p>Kasus: Pencarian nama restoran `'Martabak Pecenongan'` oleh pengguna di Bandung harus memprioritaskan cabang di Bandung (`_geo_distance` / `gauss` decay `scale: 5km`), bukan cabang Jakarta meskipun cabang Jakarta punya ulasan lebih banyak. Uji pemahaman: Mengapa indeks log pada super-app harus menerapkan ILM `Hot -&gt; Warm -&gt; Delete` yang ketat? -&gt; Karena ribuan microservice dapat menghasilkan puluhan terabyte log per hari; tanpa rollover dan penghapusan otomatis, disk tier Hot akan penuh dalam hitungan jam.</p>
<h4>Batas Cakupan</h4><p>Cakupan: Logging skala besar dan pencarian geospasial pada super-app Indonesia.</p>
<h4>Keterkaitan</h4><p>Mengaplikasikan Bab 7E, Bab 10, Bab 11, dan Bab 12 pada studi kasus Gojek.</p>
<h4>Kesalahan umum</h4><p>Mengirim log mentah aplikasi dari ribuan pod langsung ke Elasticsearch tanpa buffer Kafka dan tanpa pembatasan panjang pesan/field dinamis.</p>
  <p><strong>Sumber:</strong> Gojek Engineering Blog (Observability &amp; Search) &amp; Elastic Docs v8: Geo Decay Functions.</p>
</details>
<details>
<summary><h3>C. Studi Kasus Fintech &amp; Perbankan: Pencarian Riwayat Transaksi, Audit Trail, dan Deteksi Anomali</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu merancang sistem penyimpanan dan pencarian jejak audit serta riwayat transaksi berkeamanan tinggi dengan kepatuhan retensi ketat.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Pemodelan indeks audit trail append-only memakai Data Streams dengan hak akses `create_doc` (immutability log)</li>
<li>Enkripsi TLS mTLS, RBAC + DLS/FLS untuk membatasi akses CS/auditor hanya pada nasabah atau wilayah tertentu</li>
<li>Pencarian riwayat transaksi multi-kriteria (rentang tanggal, nominal, nama merchant, status) serta kebijakan retensi ILM 5–7 tahun di tier Cold/Frozen</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Immutable Audit Log = catatan aktivitas yang hanya dapat ditambah (`create`) dan dilindungi dari pengubahan atau penghapusan oleh pengguna maupun layanan pengirim; Cold/Frozen Tier = penyimpanan jangka panjang berbiaya rendah berbasis Searchable Snapshots.</p>
<h4>Rumus &amp; prosedur</h4><p>Terapkan `create_doc` privilege pada pipeline penulis audit log dan simpan salinan snapshot SLM di bucket S3 dengan Object Lock (WORM) untuk memenuhi standar audit perbankan.</p>
<h4>Contoh &amp; latihan</h4><p>Kasus: Bank digital melayani 10 juta nasabah yang sering memfilter riwayat mutasi berdasarkan nama merchant atau rentang tanggal di aplikasi mobile. Indeks Elasticsearch yang disinkronkan via CDC dengan `routing=&lt;customer_id&gt;` melayani pencarian mutasi dalam &lt; 20 ms tanpa membebani core banking database. Uji pemahaman: Mengapa `routing=&lt;customer_id&gt;` sangat efektif untuk pencarian mutasi nasabah? -&gt; Karena seluruh riwayat mutasi seorang nasabah berada di satu shard tunggal, sehingga klaster tidak perlu menyebar kueri ke seluruh shard.</p>
<h4>Batas Cakupan</h4><p>Cakupan: Pencarian finansial, audit kepatuhan, dan retensi jangka panjang.</p>
<h4>Keterkaitan</h4><p>Mengaplikasikan Bab 9C, Bab 10B, dan Bab 16 pada sektor keuangan.</p>
<h4>Kesalahan umum</h4><p>Membiarkan aplikasi mobile melakukan pencarian teks bebas nama merchant langsung ke database core banking relasional.</p>
  <p><strong>Sumber:</strong> Elastic Financial Services Reference Architecture &amp; OJK/BI IT Audit Best Practices.</p>
</details>
<details>
<summary><h3>D. Studi Kasus Enterprise Search &amp; Portal Pengetahuan Internal (Hybrid RAG Readiness)</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu membangun mesin pencari dokumen perusahaan (PDF, Wiki, Tiket) dengan ekstraksi teks, keamanan akses per dokumen (DLS), dan pencarian hibrida.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Ekstraksi isi lampiran/dokumen (menggunakan parser eksternal seperti Apache Tika sebelum dikirim ke Elasticsearch; menghindari beban ingest attachment berat di node data)</li>
<li>Sinkronisasi ACL (Access Control List) dokumen sumber ke field `allowed_groups` untuk diterapkan lewat DLS atau filter wajib kueri</li>
<li>Mengombinasikan BM25 untuk istilah internal/nomor SOP dengan `dense_vector` + RRF untuk pertanyaan semantik karyawan</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>ACL Filtering = penyaringan hasil pencarian berdasarkan daftar grup/pengguna yang berhak mengakses dokumen asli; Pre-Extraction = penguraian PDF/DOCX menjadi teks bersih di worker eksternal sebelum diindeks ke Elasticsearch.</p>
<h4>Rumus &amp; prosedur</h4><p>Lakukan parsing PDF/Office di worker terpisah (misal Python + Tika) sebelum mengirim JSON ke Elasticsearch, daripada membebani JVM Heap node Elasticsearch dengan plugin `ingest-attachment` untuk file berukuran puluhan megabyte.</p>
<h4>Contoh &amp; latihan</h4><p>Kasus: Portal internal perusahaan mengindeks 200 ribu dokumen SOP dan wiki Confluence. Karyawan HR yang mencari `'prosedur cuti melahirkan'` hanya melihat dokumen yang memuat ID grup HR atau `all_staff` di `allowed_groups`, dengan hasil teratas dipadukan via RRF. Uji pemahaman: Mengapa menjaga sinkronisasi izin akses (`allowed_groups`) sangat kritis pada Enterprise Search? -&gt; Karena pencarian semantik atau snippet highlight dapat membocorkan informasi rahasia (seperti dokumen gaji atau rencana akuisisi) kepada karyawan yang tidak berwenang jika filter ACL terlewat.</p>
<h4>Batas Cakupan</h4><p>Cakupan: Enterprise Search aman dengan Hybrid Search.</p>
<h4>Keterkaitan</h4><p>Menghubungkan Bab 13 (Hybrid Search) dan Bab 16B (Keamanan Akses).</p>
<h4>Kesalahan umum</h4><p>Mengindeks seluruh dokumen rahasia perusahaan ke satu indeks tanpa menyimpan dan memfilter metadata ACL sumbernya.</p>
  <p><strong>Sumber:</strong> Elastic Enterprise Search &amp; Workplace Search Architecture Guides.</p>
</details>
<details>
<summary><h3>E. Pola Integrasi Aplikasi: Klien Resmi Elasticsearch 8.x, Connection Pooling, dan Retry</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu mengintegrasikan Elasticsearch secara tangguh di kode aplikasi (Python/Node.js/Go) dengan manajemen koneksi persisten, timeout, dan circuit breaker aplikasi.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Penggunaan klien resmi `elasticsearch` v8 (`elasticsearch-py`, `@elastic/elasticsearch`, `go-elasticsearch`) dengan HTTP Keep-Alive dan sniffing/load-balancing ke node coordinating</li>
<li>Konfigurasi timeout terukur, retry otomatis hanya untuk error jaringan/503 (bukan 400 Bad Request), dan fallback UI jika klaster search terdegradasi</li>
<li>Pemisahan endpoint baca dan tulis lewat Alias serta pengujian integrasi otomatis memakai Testcontainers</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Connection Pooling = pemakaian ulang koneksi TCP/TLS persisten ke node Elasticsearch untuk menghindari overhead handshake berulang; Graceful Degradation = strategi aplikasi tetap berfungsi (misal menampilkan daftar default) jika layanan pencarian sementara tidak tersedia.</p>
<h4>Rumus &amp; prosedur</h4><p>Selalu aktifkan HTTP Keep-Alive, setel `request_timeout` singkat pada pencarian user-facing (misal 2–3 detik), dan gunakan Testcontainers Elasticsearch dalam suite uji integrasi CI.</p>
<h4>Contoh &amp; latihan</h4><p>Kasus: Layanan API Node.js membuat instans `new Client()` baru di setiap request HTTP sehingga kehabisan port TCP ephemeral dan melakukan TLS handshake berulang. Memindahkannya ke satu singleton `Client` dengan connection pool menurunkan latensi P95 sebesar 35 ms. Uji pemahaman: Mengapa aplikasi tidak boleh otomatis me-retry kueri yang mengembalikan status HTTP `400` (`parsing_exception` atau `circuit_breaking_exception`)? -&gt; Karena permintaan yang cacat atau terlalu berat akan gagal dengan cara yang sama dan hanya membuang sumber daya klaster bila diulang terus.</p>
<h4>Batas Cakupan</h4><p>Cakupan: Integrasi kode aplikasi yang tangguh dengan klaster Elasticsearch.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 18 sebelum sintesis dan perencanaan kapasitas pada Bab 19.</p>
<h4>Kesalahan umum</h4><p>Membuat objek klien Elasticsearch baru di dalam setiap fungsi handler API atau me-retry kueri berat tanpa batas.</p>
  <p><strong>Sumber:</strong> Elastic Official Language Clients Documentation (v8): Python, JavaScript, Go.</p>
</details>
</details>

<details>
<summary><h2>Bab 19: Studi Kasus Enterprise, Perencanaan Kapasitas, dan Sintesis Arsitektural</h2></summary>
<p><strong>Catatan:</strong> Bab penutup ini merangkum perencanaan kapasitas disk/RAM, deployment modern di Kubernetes (ECK) vs Elastic Cloud, Stack Monitoring, perbandingan ekosistem (ES|QL, OpenSearch, Typesense), dan checklist kesiapan produksi.</p>
<details>
<summary><h3>A. Metodologi Perencanaan Kapasitas: Estimasi Disk, RAM, CPU, dan Jumlah Node</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu menghitung kebutuhan ukuran disk (termasuk faktor ekspansi indeks dan replica), RAM (Page Cache + Heap), dan jumlah shard sebelum pengadaan klaster.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Rumus estimasi penyimpanan: $\text{Total Disk} = \text{Data Mentah} \times \text{Faktor Indeks} \times (1 + \text{Replica}) \times 1,25\text{ (overhead merge &amp; watermark 85%)}$</li>
<li>Menentukan faktor rasio indeks terhadap JSON mentah melalui prototipe 100 ribu dokumen nyata (umumnya 0,5x untuk log dengan `LogsDB`/kompresi hingga 1,5x untuk teks penuh dengan banyak multi-field &amp; n-gram)</li>
<li>Aturan rasio RAM-to-Disk berdasarkan tier: tier `Hot` (1:16 hingga 1:30 untuk pencarian cepat), tier `Warm`/`Cold` (1:100+)</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Capacity Sizing = perhitungan kuantitatif kebutuhan disk, RAM, dan core CPU berdasarkan volume data harian, masa retensi, dan target latensi QPS; Headroom Watermark = ruang kosong wajib minimal 20–25% di atas batas disk 85%.</p>
<h4>Rumus &amp; prosedur</h4><p>Jangan menebak rasio kompresi indeks dari teori; selalu indeks 1% sampel data produksi Anda lalu ukur ukuran aktual shard dengan `_cat/indices` sebelum membeli server.</p>
<h4>Contoh &amp; latihan</h4><p>Kasus: Sistem log menerima 500 GB JSON mentah/hari dengan retensi 14 hari di tier `Hot` (1 replica) dan faktor indeks terukur `0,7`. Kebutuhan data bersih: $500 \times 14 \times 0,7 \times 2 = 9.800\text{ GB}$. Dengan margin watermark 85% ($/ 0,80$), dibutuhkan minimal $12,25\text{ TB}$ disk NVMe yang dibagi ke beberapa node data dengan RAM memadai. Uji pemahaman: Mengapa tier `Hot` untuk pencarian katalog e-commerce butuh rasio RAM terhadap disk lebih rapat (misal 1:8–1:16) dibanding tier `Cold` log? -&gt; Karena katalog e-commerce menuntut seluruh struktur FST, doc values, dan blok panas berada di OS Page Cache untuk merespons ratusan QPS dalam &lt; 30 ms.</p>
<h4>Batas Cakupan</h4><p>Cakupan: Perhitungan kapasitas klaster Elasticsearch produksi.</p>
<h4>Keterkaitan</h4><p>Memulai bab penutup dengan kerangka perencanaan infrastruktur terukur.</p>
<h4>Kesalahan umum</h4><p>Membeli kapasitas disk pas-pasan 100% dari ukuran data mentah tanpa menghitung replica, margin watermark 85%, dan ruang sementara segment merge.</p>
  <p><strong>Sumber:</strong> Elastic Docs v8: Sizing &amp; Capacity Planning Guidelines.</p>
</details>
<details>
<summary><h3>B. Penerapan Modern: Elasticsearch di Kubernetes (ECK Operator) vs Elastic Cloud</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu membandingkan opsi deployment terkelola (Elastic Cloud) dengan self-managed di Kubernetes menggunakan Elastic Cloud on Kubernetes (ECK) Operator.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Arsitektur ECK (Elastic Cloud on Kubernetes): StatefulSets otomatis, manajemen sertifikat TLS otomatis, dan upgrade bergilir deklaratif via CRD</li>
<li>Keunggulan PersistentVolume NVMe lokal vs network block storage (EBS/PD-SSD) untuk stabilitas I/O merge dan kueri</li>
<li>Kapan memilih Elastic Cloud (SaaS terkelola di AWS/GCP/Azure) vs ECK self-hosted untuk efisiensi TCO tim</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>ECK (Elastic Cloud on Kubernetes) = operator resmi berbasis CRD untuk mengelola klaster Elasticsearch dan Kibana di Kubernetes secara otomatis; StatefulSet = pengontrol Kubernetes yang menjamin identitas jaringan stabil dan penyimpanan persisten per pod.</p>
<h4>Rumus &amp; prosedur</h4><p>Jika menjalankan Elasticsearch di Kubernetes, gunakan selalu operator resmi ECK dengan `volumeClaimTemplates` SSD/NVMe ber-IOPS terjamin, bukan `Deployment` biasa atau `emptyDir`.</p>
<h4>Contoh &amp; latihan</h4><p>Kasus: Tim platform memilih ECK di GKE dengan `StorageClass` `pd-ssd` untuk klaster observabilitas 12 node; ECK otomatis merotasi sertifikat TLS, memisahkan node `master` dan `data_hot`, serta menjalankan rolling upgrade hanya dengan mengubah satu baris `version: 8.15.0` di YAML manifest. Uji pemahaman: Mengapa NFS atau penyimpanan jaringan berlatensi tinggi tidak disarankan sebagai disk shard Elasticsearch? -&gt; Karena Lucene bergantung pada I/O acak cepat dan `fsync` translog yang stabil; latensi jaringan NFS menyebabkan penumpukan antrean write dan timeout klaster.</p>
<h4>Batas Cakupan</h4><p>Cakupan: Deployment modern Elasticsearch di lingkungan cloud dan Kubernetes.</p>
<h4>Keterkaitan</h4><p>Melengkapi perencanaan kapasitas Subbab A dengan strategi orkestrasi produksi.</p>
<h4>Kesalahan umum</h4><p>Menjalankan pod Elasticsearch di Kubernetes memakai volume `emptyDir` sementara sehingga seluruh indeks hilang saat pod dijadwalkan ulang.</p>
  <p><strong>Sumber:</strong> Elastic Docs v8: Elastic Cloud on Kubernetes (ECK) Official Documentation.</p>
</details>
<details>
<summary><h3>C. Observabilitas Klaster Elasticsearch Sendiri: Stack Monitoring dan Metrik Kritis</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu memantau kesehatan mesin Elasticsearch itu sendiri menggunakan Stack Monitoring sebelum pengguna mengeluhkan penurunan layanan.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Metrik vital klaster yang wajib dipantau: JVM Heap Pressure (&lt; 75%), GC Duration, CPU Load, Disk I/O Wait, dan Indexing/Search Latency</li>
<li>Memantau jumlah segmen, pertumbuhan `docs.deleted`, ukuran antrean thread pool, dan jumlah shard per node (maks ~20 shard per GB heap)</li>
<li>Memisahkan klaster pemantau (Monitoring Cluster) dari klaster produksi agar saat produksi bermasalah, metrik pemantau tetap bisa diakses</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>JVM Heap Pressure = persentase memori heap yang masih terpakai setelah garbage collection; Stack Monitoring = fitur Elastic untuk mengumpulkan dan memvisualisasikan metrik internal kesehatan klaster Elasticsearch dan Kibana.</p>
<h4>Rumus &amp; prosedur</h4><p>Pasang alarm proaktif ketika JVM Heap pasca-GC terus bertahan di atas 75–80% atau ketika `disk.used_percent` melewati 80%.</p>
<h4>Contoh &amp; latihan</h4><p>Kasus: Stack Monitoring mendeteksi bahwa meskipun trafik normal, waktu `GC Old Gen` melonjak setiap 5 menit dan Heap tidak turun di bawah 82%. Investigasi menemukan satu indeks baru mengalami mapping explosion (950 field) akibat payload log tak terkontrol, sehingga segera ditangani sebelum node crash. Uji pemahaman: Mengapa disarankan mengirim metrik Stack Monitoring dari klaster produksi ke klaster pemantau terpisah? -&gt; Karena jika klaster produksi mengalami status `red` atau kehabisan memori, Anda tetap bisa membuka Kibana di klaster pemantau untuk melihat grafik detik-detik menjelang gangguan.</p>
<h4>Batas Cakupan</h4><p>Cakupan: Pemantauan diri (self-monitoring) klaster Elasticsearch.</p>
<h4>Keterkaitan</h4><p>Menjamin keandalan jangka panjang setelah deployment Subbab B.</p>
<h4>Kesalahan umum</h4><p>Hanya memantau apakah port 9200 merespons HTTP 200 tanpa mengawasi JVM Heap Pressure, GC pause, dan jumlah shard.</p>
  <p><strong>Sumber:</strong> Elastic Docs v8: Stack Monitoring &amp; Cluster Metrics.</p>
</details>
<details>
<summary><h3>D. Peta Evolusi &amp; Alternatif: Elasticsearch 8.x/9.x, OpenSearch, dan Mesin Pencari Ringan</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu membandingkan posisi Elasticsearch dalam lanskap mesin pencari modern (OpenSearch, Typesense, Meilisearch) secara objektif.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Konteks lisensi dan cabang ekosistem: Elasticsearch (AGPL/Elastic License/SSPL) vs OpenSearch (Apache 2.0, fork dari ES 7.10)</li>
<li>Kapan mesin pencari ringan in-memory seperti Typesense atau Meilisearch lebih praktis untuk katalog kecil (&lt; 1–5 juta dokumen tanpa kebutuhan ELK/agregasi berat)</li>
<li>Arah perkembangan modern Elasticsearch: LogsDB (penghematan penyimpanan log hingga 65%), BBQ (Better Binary Quantization) untuk vektor, dan ES|QL (piped query language)</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>ES|QL (Elasticsearch Query Language) = bahasa kueri berbasis pipe (`FROM logs-* | WHERE ... | STATS ...`) yang diperkenalkan di Elasticsearch 8.11+; OpenSearch = proyek sumber terbuka turunan Elasticsearch 7.10.</p>
<h4>Rumus &amp; prosedur</h4><p>Pilih Elasticsearch ketika organisasi membutuhkan ekosistem terpadu (Full-Text + Agregasi Analitik + Observability ELK + Hybrid Vector Search) pada skala menengah hingga petabyte; pertimbangkan mesin ringan seperti Meilisearch/Typesense hanya untuk pencarian UI sederhana berskala kecil.</p>
<h4>Contoh &amp; latihan</h4><p>Kasus: Perusahaan SaaS dengan tim kecil berkebutuhan hanya pencarian 80 ribu artikel bantuan memilih Typesense untuk kesederhanaan operasional; sementara platform e-commerce dengan 30 juta produk, faset dinamis, dan klaster logging terpusat tetap memilih Elasticsearch 8.x. Uji pemahaman: Apa inovasi utama bahasa kueri ES|QL dibanding Query DSL JSON tradisional? -&gt; ES|QL memakai sintaks pipe deklaratif yang lebih ringkas dibaca manusia dan mengeksekusi transformasi, filter, serta agregasi dalam satu mesin komputasi baru yang teroptimasi.</p>
<h4>Batas Cakupan</h4><p>Cakupan: Lanskap ekosistem pencarian dan arah evolusi Elasticsearch.</p>
<h4>Keterkaitan</h4><p>Menyediakan perspektif strategis menjelang sintesis akhir buku.</p>
<h4>Kesalahan umum</h4><p>Memilih mesin pencari hanya berdasarkan tren sesaat tanpa mengevaluasi kebutuhan agregasi, ILM, ukuran data, dan keahlian tim operasional.</p>
  <p><strong>Sumber:</strong> Elastic Docs v8: ES|QL Reference, LogsDB Index Mode, &amp; Better Binary Quantization (BBQ).</p>
</details>
<details>
<summary><h3>E. Sintesis Arsitektural: Checklist Produksi dan Posisi Elasticsearch dalam Sistem Data Modern</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu menyatukan seluruh prinsip buku ini ke dalam daftar periksa kesiapan produksi (Production Readiness Checklist) untuk sistem pencarian dan observabilitas.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Checklist Desain Data &amp; Kueri: mapping eksplisit (`dynamic: strict/false`), multi-field `text`+`keyword`, pemisahan `filter` vs `must`, `search_after` + PIT, dan uji analyzer `_analyze`</li>
<li>Checklist Klaster &amp; Operasi: 3 node master terdedikasi, ukuran shard 10–50 GB, 50% JVM Heap (&lt;=31 GB), ILM Data Streams, TLS mTLS + RBAC, dan SLM Snapshot ke S3/GCS + uji restore</li>
<li>Integrasi akhir: Elasticsearch sebagai mesin pencari &amp; analitik sekunder yang tersinkronisasi rapi dari RDBMS (Buku 01-06) dan berdampingan dengan basis data NoSQL lain (Buku 07-10, 12)</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Production Readiness Checklist = daftar verifikasi wajib sebelum klaster Elasticsearch menerima trafik pengguna nyata; Polyglot Persistence = penggunaan beberapa teknologi penyimpanan sesuai kekuatan masing-masing (RDBMS untuk transaksi, Elasticsearch untuk pencarian dan observabilitas).</p>
<h4>Rumus &amp; prosedur</h4><p>Jadikan daftar periksa lima pilar (Skema, Kueri, Sharding/Memori, Keamanan, dan Backup/ILM) sebagai gerbang wajib sebelum setiap peluncuran indeks baru ke klaster produksi.</p>
<h4>Contoh &amp; latihan</h4><p>Kasus: Sebelum meluncurkan fitur pencarian baru, tim memeriksa seluruh daftar periksa: alias `produk_read` aktif, 3 master node sehat, 2 primary shard @ 20 GB dengan 1 replica, `bool.filter` dipakai untuk stok dan kategori, slow log menyala, dan snapshot S3 terjadwal tiap malam. Uji pemahaman: Mengapa sintesis arsitektural selalu menempatkan Elasticsearch bersama basis data sumber kebenaran (RDBMS/CDC) dan bukan sendirian? -&gt; Karena Elasticsearch unggul luar biasa pada inverted index, agregasi kolumnar, dan pencarian hibrida Near Real-Time, sedangkan integritas transaksi ACID jangka panjang tetap dijamin oleh basis data sumber kebenaran.</p>
<h4>Batas Cakupan</h4><p>Cakupan: Sintesis menyeluruh Buku 11 (Elasticsearch: Full-Text Search).</p>
<h4>Keterkaitan</h4><p>Menutup seluruh rangkaian Bab 1–19 Buku 11.</p>
<h4>Kesalahan umum</h4><p>Meluncurkan klaster produksi hanya setelah kueri pertama berhasil berjalan di laptop tanpa memverifikasi sharding, ILM, keamanan, dan snapshot.</p>
  <p><strong>Sumber:</strong> Gormley, C., &amp; Tong, Z. (2015). Elasticsearch: The Definitive Guide; Elastic Official Documentation v8.</p>
</details>
</details>