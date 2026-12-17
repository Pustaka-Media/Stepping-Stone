<h1>Transaksi: ACID dan Isolation Level</h1>

<h2>Daftar Bab Buku 04</h2>

<p><strong>Batas Cakupan:</strong> Transaksi (ACID: atomicity, consistency, isolation, durability; isolation level: read uncommitted, read committed, repeatable read, serializable; MVCC; penguncian eksplisit dan InnoDB; 2PL; deadlock; WAL/ARIES; outbox dan saga konseptual); aplikasi (banking, e-commerce, QRIS, BI-FAST di Indonesia). TIDAK membahas replikasi (dibahas di Buku 13-17, rumpun Rekayasa Data dan Pipeline), SQL query (Buku 01), DDL/DML dasar (Buku 02), indeks dan EXPLAIN (Buku 03), normalisasi/ERD (Buku 05), serta view, trigger, dan stored procedure (Buku 06).</p>


<details>
<summary><h2>Bab 1: Konsep Dasar Transaksi dan Batas Eksekusi</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperkenalkan unit kerja logis transaksi beserta siklus hidupnya pada RDBMS.</p>
  <details>
  <summary><h3>A. Definisi Transaksi sebagai Unit Kerja Logis Atomik</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa beberapa operasi baca-tulis harus diperlakukan sebagai satu kesatuan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memetakan sekumpulan perintah SQL ke dalam satu batas transaksi yang utuh.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Sifat semua-atau-tidak-sama-sekali (all-or-nothing) pada pemindahan saldo antar rekening.</li>
    <li>Dampak kegagalan listrik, jaringan, atau galat aplikasi di tengah rangkaian pernyataan SQL.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Transaksi (<code>T</code>): urutan operasi baca (<code>R(x)</code>) dan tulis (<code>W(x)</code>) yang diperlakukan RDBMS sebagai satu kesatuan logis tak terbagi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Identifikasi seluruh mutasi yang wajib berhasil atau batal bersama. 2) Bungkus dalam <code>BEGIN</code> dan <code>COMMIT</code>. 3) Jalankan <code>ROLLBACK</code> jika terjadi kegagalan di langkah mana pun.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Transfer Rp500.000 dari Rekening A (saldo Rp2.000.000) ke Rekening B (saldo Rp1.000.000) terdiri atas 2 tulis. Jika sistem gagal setelah mendebit A tanpa mengkredit B, Rp500.000 hilang; dalam 1 transaksi, kedua rekening kembali ke nilai semula (total tetap Rp3.000.000). Latihan: Berapa total saldo gabungan sebelum dan sesudah transfer sah? Jawaban: Tetap Rp3.000.000 (A = Rp1.500.000, B = Rp1.500.000).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas replikasi transaksi lintas node (Buku 13-17) maupun sintaks DDL/DML dasar (Buku 02).</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi fondasi bagi properti ACID pada Bab 2 dan perintah kontrol transaksi pada Bab 3.</p>
  <h4>Kesalahan umum</h4>
  <p>Menjalankan transfer dua rekening dalam mode autocommit tanpa blok transaksi eksplisit.</p>
  <p><strong>Sumber:</strong> Silberschatz, Korth, dan Sudarshan (2020), Database System Concepts, edisi ke-7, Bab 17.1 (Transaction Concept). ISO/IEC 9075-2:2023 (SQL/Foundation), Bagian 16 (Transaction Management).</p>
  </details>
  <details>
  <summary><h3>B. Diagram Status Transaksi: Active, Partially Committed, Committed, Aborted</h3></summary>
  <p><strong>Catatan:</strong> Memahami perpindahan status internal transaksi dari awal hingga selesai.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menelusuri transisi status transaksi termasuk jalur pembatalan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Transisi normal: Active -&gt; Partially Committed -&gt; Committed.</li>
    <li>Transisi gagal: Active/Partially Committed -&gt; Failed -&gt; Aborted (memicu undo/rollback).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Partially committed: kondisi setelah pernyataan terakhir selesai dieksekusi tetapi catatan komit belum tertulis tahan lama (durable) di disk.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Saat <code>BEGIN</code>, status menjadi Active. 2) Saat pernyataan akhir selesai, status menjadi Partially Committed. 3) Setelah catatan commit di-flush ke WAL, status menjadi Committed; jika gagal, menjadi Failed lalu Aborted.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dari 1.000 transaksi per jam, 940 mencapai Committed, 45 gagal validasi saat Active lalu Aborted, dan 15 gagal saat menulis ke log (Failed -&gt; Aborted). Total transaksi gagal = <code>45 + 15 = 60</code> (6%). Latihan: Jika server mati saat transaksi berstatus Partially Committed sebelum log WAL tertulis, apa status akhirnya saat pulih? Jawaban: Aborted (perubahan dibatalkan).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas protokol komit terdistribusi 2PC antar banyak server (dibahas ringkas di Bab 17).</p>
  <h4>Keterkaitan</h4>
  <p>Mendasari pembahasan durabilitas WAL pada Bab 15 dan 16.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira transaksi sudah permanen di disk saat aplikasi belum menerima balasan sukses dari <code>COMMIT</code>.</p>
  <p><strong>Sumber:</strong> Silberschatz, Korth, dan Sudarshan (2020), Database System Concepts, edisi ke-7, Bab 17.2 (A Simple Transaction Model & Transaction States).</p>
  </details>
  <details>
  <summary><h3>C. Mode Autocommit dan Bahaya Transaksi Menggantung (Idle in Transaction)</h3></summary>
  <p><strong>Catatan:</strong> Membedakan perilaku autocommit bawaan klien dari transaksi eksplisit panjang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali risiko koneksi yang dibiarkan terbuka dalam status <code>idle in transaction</code>.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pada mode autocommit, setiap perintah tunggal langsung dibungkus transaksi sendiri dan dikomit otomatis.</li>
    <li>Transaksi terbuka lama menahan snapshot MVCC, mencegah pembersihan tuple mati, dan menahan kunci baris.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Idle in transaction: status sesi PostgreSQL ketika <code>BEGIN</code> telah dijalankan tetapi klien belum mengirim <code>COMMIT</code> atau <code>ROLLBACK</code> dan tidak sedang menjalankan kueri.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Jaga durasi transaksi sesingkat mungkin (milidetik, bukan menit). 2) Jangan pernah memanggil API eksternal (gateway pembayaran/email) di dalam blok transaksi terbuka. 3) Setel <code>idle_in_transaction_session_timeout</code> (misal 30 detik).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Koneksi menahan transaksi terbuka selama 20 menit sambil menunggu balasan webhook pembayaran. Selama itu, 120.000 tuple mati tidak dapat dibersihkan oleh <code>VACUUM</code>. Jika timeout 30 detik aktif, sesi diputus aman pada detik ke-30. Latihan: Mengapa panggilan HTTP ke layanan eksternal harus berada di luar transaksi database? Jawaban: Karena latensi jaringan tak terduga dapat menahan kunci database dan menghabiskan connection pool.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas penyetelan pooler seperti PgBouncer secara detail.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan batas transaksi dengan manajemen kunci pada Bab 10.</p>
  <h4>Kesalahan umum</h4>
  <p>Membuka transaksi <code>BEGIN</code> di awal handler HTTP lalu menahannya sampai pengiriman email selesai.</p>
  <p><strong>Sumber:</strong> PostgreSQL Documentation (current / v17+), Bab 13.1 (Introduction) dan Bab 20.11 (Client Connection Defaults: idle_in_transaction_session_timeout).</p>
  </details>
  <details>
  <summary><h3>D. Jadwal (Schedule) Serial vs Konkuren</h3></summary>
  <p><strong>Catatan:</strong> Memodelkan eksekusi tumpang tindih dua transaksi sebagai urutan operasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan apakah sebuah jadwal konkuren ekuivalen dengan eksekusi serial.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Jadwal serial menjalankan T1 sampai tuntas baru T2; menjamin konsistensi tetapi throughput rendah.</li>
    <li>Jadwal konkuren menyisipkan operasi T1 dan T2 (interleaving) demi meningkatkan pemanfaatan CPU dan I/O.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Conflict serializable: jadwal konkuren yang dapat diubah menjadi jadwal serial hanya dengan menukar pasangan operasi berdekatan yang tidak saling berkonflik.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Identifikasi operasi berkonflik (dua transaksi berbeda mengakses item data sama, minimal satu adalah tulis). 2) Bangun precedence graph (T_i -&gt; T_j). 3) Jika graf tidak memiliki siklus, jadwal bersifat conflict serializable.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk 3 transaksi (T1, T2, T3), terdapat <code>3! = 6</code> urutan jadwal serial yang valid. Jika jadwal konkuren menghasilkan siklus T1 -&gt; T2 -&gt; T1 pada graf dependensi, jadwal tersebut <strong>bukan</strong> conflict serializable. Latihan: Berapa jumlah urutan jadwal serial yang mungkin untuk 4 transaksi? Jawaban: <code>4! = 24</code> urutan.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pembuktian teori view-serializability tingkat lanjut.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi dasar formal anomali isolasi pada Bab 5 dan 2PL pada Bab 12.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira setiap jadwal yang menghasilkan akhir kebetulan sama selalu aman pada semua nilai input data.</p>
  <p><strong>Sumber:</strong> Silberschatz, Korth, dan Sudarshan (2020), Database System Concepts, edisi ke-7, Bab 17.5 (Serializability & Schedules).</p>
  </details>
  <details>
  <summary><h3>E. Peta Peran Transaksi pada Sistem Perbankan dan E-Commerce</h3></summary>
  <p><strong>Catatan:</strong> Menempatkan konsep transaksi dalam skenario produksi nyata.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan invarian bisnis yang wajib dilindungi transaksi pada keuangan dan perdagangan daring.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Invarian perbankan: total saldo tidak pernah berubah akibat transfer (hukum kekekalan nilai) dan saldo tidak negatif.</li>
    <li>Invarian e-commerce: stok tidak boleh minus saat flash sale (overselling) dan pembayaran tidak tercatat ganda.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Invarian bisnis: aturan konsistensi domain yang harus selalu bernilai benar sebelum transaksi dimulai dan sesudah transaksi dikomit.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Tulis invarian secara eksplisit (misal <code>stok &gt;= 0</code>). 2) Tentukan batas transaksi yang melingkupi pengecekan dan pembaruan. 3) Pilih kombinasi batasan DDL (<code>CHECK</code>) dan level isolasi/penguncian.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada flash sale dengan sisa stok 5 unit dan 200 pembeli serentak menekan bayar, tanpa transaksi terisolasi/kunci, misalnya 12 pesanan lolos (overselling 7 unit). Dengan pembaruan atomik terproteksi, tepat 5 pesanan berhasil dan 195 ditolak rapi. Latihan: Sebutkan 1 contoh invarian transaksi pada sistem pembayaran QRIS lokal. Jawaban: Satu kode referensi pembayaran unik (idempotency key) hanya boleh mendebit saldo tepat 1 kali.</p>
  <h4>Batas Cakupan</h4>
  <p>Studi kasus penuh perbankan, e-commerce, dan aplikasi Indonesia diulas mendalam di Bab 18 dan 19.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan konsep awal dengan tujuan praktis seluruh buku.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap kata kunci <code>BEGIN ... COMMIT</code> otomatis mencegah overselling tanpa memperhatikan isolation level atau row lock.</p>
  <p><strong>Sumber:</strong> Martin Kleppmann (2017), Designing Data-Intensive Applications, Bab 7 (Transactions: The Slippery Concept of a Transaction).</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Properti ACID Secara Mendalam</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan masing-masing pilar Atomicity, Consistency, Isolation, dan Durability beserta batasannya.</p>
  <details>
  <summary><h3>A. Atomicity (Atomisitas): All-or-Nothing dan Peran Undo</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan jaminan tidak ada perubahan parsial yang tampak setelah kegagalan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan perbedaan atomisitas basis data dari atomisitas multi-thread di pemrograman.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Di basis data, atomisitas berarti kemampuan membatalkan (abort) seluruh tulisan transaksi bila terjadi galat di tengah jalan.</li>
    <li>Bukan sekadar tidak terputus, melainkan pemulihan bersih ke keadaan sebelum transaksi dimulai.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Atomicity: jaminan bahwa semua operasi dalam satu transaksi selesai seluruhnya atau dibatalkan seluruhnya tanpa meninggalkan efek parsial.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Setiap mutasi mencatat informasi pemulihan (citra lama di undo log atau penanda <code>xmin/xmax</code> di MVCC PostgreSQL). 2) Jika transaksi gagal, efek perubahan dibatalkan atau ditandai tidak terlihat.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Transaksi menyisipkan 1 baris header pesanan dan 4 baris item (5 operasi tulis). Operasi ke-5 gagal karena stok tidak cukup. Dengan atomisitas, 0 header dan 0 item yang tersimpan (seluruh 4 operasi sebelumnya batal). Latihan: Apakah atomisitas saja cukup untuk mencegah dua transaksi membaca saldo lama bersamaan? Jawaban: Tidak, perlindungan dari interferensi konkuren adalah tugas properti Isolation.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas implementasi fisik undo tablespace InnoDB sebelum Bab 15.</p>
  <h4>Keterkaitan</h4>
  <p>Berkaitan dengan perintah <code>ROLLBACK</code> dan <code>SAVEPOINT</code> di Bab 3.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyamakan atomisitas basis data dengan lock mutex dalam bahasa pemrograman.</p>
  <p><strong>Sumber:</strong> Martin Kleppmann (2017), Designing Data-Intensive Applications, Bab 7 (The Meaning of ACID: Atomicity). Silberschatz et al. (2020), Bab 19.1 (Failure Classification).</p>
  </details>
  <details>
  <summary><h3>B. Consistency (Konsistensi): Tanggung Jawab Bersama DB dan Aplikasi</h3></summary>
  <p><strong>Catatan:</strong> Membedakan konsistensi ACID dari konsistensi pada teorema CAP.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan bahwa huruf C pada ACID bergantung pada invarian yang ditegakkan aplikasi dan constraint DB.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>RDBMS membantu menegakkan konsistensi melalui <code>PRIMARY KEY</code>, <code>FOREIGN KEY</code>, <code>UNIQUE</code>, dan <code>CHECK</code>.</li>
    <li>Aturan bisnis kompleks (misal debit = kredit) tetap menjadi tanggung jawab logika aplikasi di dalam batas transaksi.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Consistency (ACID): perpindahan basis data dari satu keadaan valid (memenuhi seluruh invarian) ke keadaan valid berikutnya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Terjemahkan aturan data menjadi constraint deklaratif DDL. 2) Tempatkan verifikasi invarian lintas tabel di dalam transaksi. 3) Jangan mengira database tahu makna bisnis jika aturan tidak pernah didefinisikan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Database akan dengan senang hati mengomit transfer Rp1.000.000 yang mendebit A tetapi lupa mengkredit B apabila aplikasi hanya menulis perintah debit dan tidak ada constraint penyeimbang. Latihan: Sebutkan 2 contoh dukungan konsistensi yang dapat langsung ditegakkan RDBMS. Jawaban: <code>CHECK (saldo &gt;= 0)</code> dan <code>FOREIGN KEY</code> antar tabel transaksi dan rekening.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas model konsistensi eventual pada replikasi NoSQL (Buku 09 & Buku 13-17).</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan materi integritas Buku 02 dengan keamanan transaksi Buku 04.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira huruf C pada ACID otomatis menjamin seluruh perhitungan akuntansi aplikasi bebas bug logika.</p>
  <p><strong>Sumber:</strong> Martin Kleppmann (2017), Designing Data-Intensive Applications, Bab 7 (The Meaning of ACID: Consistency).</p>
  </details>
  <details>
  <summary><h3>C. Isolation (Isolasi): Mengendalikan Interferensi Konkuren</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan spektrum kekuatan isolasi antara performa dan kebenaran.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan mengapa isolasi penuh (serializability) sering dikendurkan demi throughput.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Isolasi ideal membuat setiap transaksi berjalan seolah-olah sendirian di dalam database.</li>
    <li>Trade-off utama: level isolasi rendah meningkatkan konkurensi tetapi membuka celah anomali; level tinggi mencegah anomali tetapi berisiko lock wait atau abort/retry.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Isolation: properti yang mengatur kapan dan bagaimana perubahan oleh transaksi konkuren yang belum selesai atau baru komit terlihat oleh transaksi lain.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Identifikasi anomali mana yang berbahaya bagi kasus bisnis. 2) Pilih level isolasi terendah yang tetap menjamin keamanan (atau gunakan explicit locking di <code>READ COMMITTED</code>). 3) Siapkan mekanisme retry bila memakai <code>SERIALIZABLE</code>.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada pembaruan profil pengguna, dua request jarang bentrok sehingga <code>READ COMMITTED</code> memadai. Pada pemindahan saldo atau pemesanan kursi konser, diperlukan row lock (<code>FOR UPDATE</code>) atau <code>SERIALIZABLE</code>. Latihan: Mengapa banyak RDBMS (termasuk PostgreSQL) tidak menjadikan <code>SERIALIZABLE</code> sebagai default? Jawaban: Karena memerlukan overhead deteksi konflik dan penanganan retry transaksi di sisi aplikasi.</p>
  <h4>Batas Cakupan</h4>
  <p>Detail keempat level isolasi dibahas lengkap pada Bab 6 hingga Bab 8.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi tema sentral Paruh Pertama dan Kedua Buku 04.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira properti Isolation selalu berarti seluruh transaksi berjalan seolah-olah <code>SERIALIZABLE</code>.</p>
  <p><strong>Sumber:</strong> Martin Kleppmann (2017), Designing Data-Intensive Applications, Bab 7 (The Meaning of ACID: Isolation). PostgreSQL Documentation (current / v17+), Bab 13.2 (Transaction Isolation).</p>
  </details>
  <details>
  <summary><h3>D. Durability (Durabilitas): Jaminan Bertahan dari Crash</h3></summary>
  <p><strong>Catatan:</strong> Memahami mekanisme flush log ke penyimpanan non-volatil sebelum COMMIT sukses.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan penulisan ke buffer memori RAM dari <code>fsync</code> ke disk permanen.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Peran Write-Ahead Log (WAL) di PostgreSQL dan Redo Log di MySQL InnoDB.</li>
    <li>Trade-off parameter <code>synchronous_commit</code> (PostgreSQL) dan <code>innodb_flush_log_at_trx_commit</code> (MySQL) antara durabilitas penuh vs kecepatan tulis.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Durability: jaminan bahwa transaksi yang telah menerima konfirmasi <code>COMMIT</code> tidak akan hilang meskipun terjadi pemadaman listrik atau crash sistem sesudahnya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Pastikan pengaturan durabilitas penuh aktif untuk data transaksi finansial (<code>synchronous_commit = on</code> / <code>innodb_flush_log_at_trx_commit = 1</code>). 2) Jangan matikan <code>fsync</code> di produksi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada MySQL InnoDB, nilai <code>1</code> melakukan flush log ke disk pada setiap komit (maksimal 0 transaksi hilang saat crash OS). Nilai <code>2</code> hanya menulis ke OS cache tiap komit dan flush per detik, sehingga berisiko kehilangan hingga ~1 detik transaksi terakhir saat mati listrik mendadak. Latihan: Pada laju 500 transaksi/detik, berapa perkiraan transaksi maksimal yang hilang jika mati listrik saat flush tertunda 1 detik? Jawaban: Hingga ~500 transaksi terakhir.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas durabilitas replikasi sinkron multi-server (Buku 13-17).</p>
  <h4>Keterkaitan</h4>
  <p>Diperdalam secara teknis pada Bab 15 (WAL & Redo/Undo Log).</p>
  <h4>Kesalahan umum</h4>
  <p>Mematikan <code>fsync = off</code> atau menyetel flush log ke 0 demi skor benchmark tinggi pada data produksi keuangan.</p>
  <p><strong>Sumber:</strong> PostgreSQL Documentation (current / v17+), Bab 28.1 (Write-Ahead Logging). MySQL 8.4 Reference Manual, Bagian 17.6.5 (Redo Log).</p>
  </details>
  <details>
  <summary><h3>E. Ringkasan Interaksi dan Batas Nyata ACID di Produksi</h3></summary>
  <p><strong>Catatan:</strong> Menyatukan keempat properti dalam analisis kegagalan nyata.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menilai pilar ACID mana yang terganggu pada suatu insiden basis data.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kegagalan di tengah batch tanpa transaksi -&gt; melanggar Atomicity.</li>
    <li>Overselling stok -&gt; melanggar Isolation (dan/atau Consistency).</li>
    <li>Kehilangan data pasca-crash listrik -&gt; melanggar Durability.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Fault taxonomy ACID: pemetaan gejala kerusakan data produksi ke pelanggaran spesifik salah satu dari empat properti ACID.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Kumpulkan bukti kronologi insiden. 2) Klasifikasikan apakah masalah berasal dari parsial tulis (A), aturan bisnis (C), interferensi konkuren (I), atau kehilangan komit (D). 3) Terapkan mitigasi tepat sasaran.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Saldo negatif muncul saat 2 penarikan Rp800.000 dilakukan serentak pada saldo Rp1.000.000. Masing-masing transaksi sudah atomik dan durable, tetapi gagal di pilar Isolation (dan Consistency tanpa <code>CHECK (saldo &gt;= 0)</code>). Latihan: Jika server restart dan transaksi yang sudah mendapat balasan HTTP 200 lenyap, properti mana yang gagal? Jawaban: Durability.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas transaksi terdistribusi BASE pada NoSQL (Buku 07-12).</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi penutup Bab 2 sebelum masuk ke perintah kendali transaksi Bab 3.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan label ACID-compliant sebagai jaminan otomatis tanpa memeriksa konfigurasi isolasi dan durabilitas mesin.</p>
  <p><strong>Sumber:</strong> Martin Kleppmann (2017), Designing Data-Intensive Applications, Bab 7 (The Meaning of ACID).</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Perintah Kontrol Transaksi: BEGIN, COMMIT, ROLLBACK, dan SAVEPOINT</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas penggunaan langsung sintaks TCL pada sesi interaktif maupun kode aplikasi.</p>
  <details>
  <summary><h3>A. BEGIN/START TRANSACTION, COMMIT, dan ROLLBACK</h3></summary>
  <p><strong>Catatan:</strong> Menulis blok transaksi standar ISO/IEC 9075 di PostgreSQL dan MySQL.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membuka, mengakhiri, dan membatalkan transaksi secara eksplisit termasuk transaksi baca-saja.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li><code>BEGIN</code> (PostgreSQL) atau <code>START TRANSACTION</code> (standar ISO/MySQL).</li>
    <li>Penggunaan <code>START TRANSACTION READ ONLY</code> untuk melindungi kueri laporan dari mutasi tak sengaja.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>TCL (Transaction Control Language): perintah SQL pengendali batas eksekusi transaksi (<code>BEGIN</code>, <code>COMMIT</code>, <code>ROLLBACK</code>, <code>SAVEPOINT</code>).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Awali blok dengan <code>START TRANSACTION</code> (atau <code>BEGIN</code>). 2) Jalankan perintah baca/tulis terkait. 3) Akhiri dengan <code>COMMIT</code> jika seluruh langkah sah, atau <code>ROLLBACK</code> jika ada satu saja kegagalan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dalam transaksi 3 langkah (potong stok, buat pesanan, catat pembayaran), bila langkah ke-3 gagal validasi, memanggil <code>ROLLBACK</code> mengembalikan perubahan langkah 1 dan 2 ke keadaan semula (0 perubahan tersimpan). Latihan: Apakah perintah <code>BEGIN READ ONLY</code> mencegah kueri <code>INSERT</code> di PostgreSQL? Jawaban: Ya, <code>INSERT</code> langsung ditolak dengan galat cannot execute INSERT in a read-only transaction.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas blok penanganan error bahasa aplikasi tertentu secara mendalam.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan konsep transaksi Bab 1 ke praktik sintaks nyata.</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis <code>ROLLBACK</code> hanya pada akhir skrip padahal koneksi sudah mati duluan (otomatis ter-rollback).</p>
  <p><strong>Sumber:</strong> ISO/IEC 9075-2:2023 (SQL/Foundation), Bagian 16 (START TRANSACTION, COMMIT, ROLLBACK). PostgreSQL Documentation (current / v17+), Bab 13.1.</p>
  </details>
  <details>
  <summary><h3>B. SAVEPOINT untuk Pembatalan Parsial di Dalam Transaksi</h3></summary>
  <p><strong>Catatan:</strong> Menandai titik aman internal guna membatalkan sebagian langkah tanpa membatalkan semuanya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menggunakan <code>SAVEPOINT</code>, <code>ROLLBACK TO SAVEPOINT</code>, dan <code>RELEASE SAVEPOINT</code>.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Sangat berguna pada PostgreSQL karena satu galat SQL di dalam transaksi memicu status aborted (seluruh transaksi ditolak kecuali kembali ke savepoint).</li>
    <li>Peringatan: savepoint tidak dikomit mandiri; perubahan sebelum savepoint tetap batal jika transaksi induk akhirnya di-rollback.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p><code>SAVEPOINT nama</code>: penanda titik pemulihan parsial di dalam transaksi aktif.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Buat <code>SAVEPOINT sp1;</code> sebelum langkah berisiko gagal. 2) Bila langkah gagal, panggil <code>ROLLBACK TO SAVEPOINT sp1;</code>. 3) Jika berhasil, panggil <code>RELEASE SAVEPOINT sp1;</code>. 4) Tutup transaksi utama dengan <code>COMMIT;</code>.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Transaksi menyisipkan 1 pesanan utama, lalu mencoba 1 kode promo opsional di dalam <code>SAVEPOINT sp_promo</code>. Kode promo ternyata kedaluwarsa (gagal). Dengan <code>ROLLBACK TO SAVEPOINT sp_promo;</code>, pesanan utama tetap tersimpan saat <code>COMMIT;</code> (hanya penerapan promo yang batal). Latihan: Berapa baris tersimpan jika setelah itu transaksi utama memanggil <code>ROLLBACK;</code>? Jawaban: 0 baris (rollback utama membatalkan segalanya).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas overhead subtransaksi dalam jumlah ribuan di PostgreSQL secara mendalam (dibahas singkat di 3E).</p>
  <h4>Keterkaitan</h4>
  <p>Membantu penanganan galat elegan dalam satu transaksi panjang.</p>
  <h4>Kesalahan umum</h4>
  <p>Membuat savepoint di dalam loop 10.000 kali di PostgreSQL sehingga memicu degradasi subtransaction cache.</p>
  <p><strong>Sumber:</strong> ISO/IEC 9075-2:2023 (SQL/Foundation), Bagian 16.2 (SAVEPOINT). PostgreSQL Documentation (current / v17+), SQL Commands: SAVEPOINT.</p>
  </details>
  <details>
  <summary><h3>C. Mengatur Isolation Level per Transaksi vs per Sesi</h3></summary>
  <p><strong>Catatan:</strong> Menentukan kekuatan isolasi tepat pada cakupan yang dibutuhkan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menulis <code>SET TRANSACTION ISOLATION LEVEL ...</code> sebelum kueri pertama transaksi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Di PostgreSQL, <code>SET TRANSACTION</code> hanya berlaku untuk transaksi berjalan dan wajib dijalankan sebelum perintah DML/SELECT pertama.</li>
    <li><code>SET SESSION CHARACTERISTICS</code> atau <code>SET SESSION TRANSACTION</code> memengaruhi seluruh transaksi berikutnya dalam koneksi tersebut.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Transaction-scoped isolation: penerapan level isolasi khusus untuk satu transaksi kritis tanpa mengubah beban seluruh aplikasi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Mulai transaksi dengan <code>BEGIN;</code>. 2) Segera setel <code>SET TRANSACTION ISOLATION LEVEL SERIALIZABLE;</code>. 3) Lakukan operasi baca/tulis dan akhiri dengan <code>COMMIT;</code>.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dari 50 endpoint aplikasi, 49 cukup memakai <code>READ COMMITTED</code> (default PostgreSQL) dan hanya 1 endpoint penutupan kas harian yang disetel ke <code>SERIALIZABLE</code>. Ini menjaga throughput 98% endpoint tetap tinggi. Latihan: Apa yang terjadi jika <code>SET TRANSACTION ISOLATION LEVEL REPEATABLE READ</code> dipanggil setelah menjalankan <code>SELECT</code> pertama di PostgreSQL? Jawaban: Ditolak dengan galat karena snapshot transaksi sudah terlanjur ditetapkan.</p>
  <h4>Batas Cakupan</h4>
  <p>Detail perilaku masing-masing level isolasi ada pada Bab 6 sampai Bab 8.</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan pengaturan kode aplikasi untuk Bab 6-8.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengubah level isolasi per sesi di connection pooler lalu lupa meresetnya sehingga memengaruhi klien berikutnya.</p>
  <p><strong>Sumber:</strong> PostgreSQL Documentation (current / v17+), Bab 13.2 (SET TRANSACTION). MySQL 8.4 Reference Manual, Bagian 17.7.2.1 (Transaction Isolation Levels).</p>
  </details>
  <details>
  <summary><h3>D. Perbedaan Perilaku Galat dalam Transaksi: PostgreSQL vs MySQL</h3></summary>
  <p><strong>Catatan:</strong> Menghindari kejutan ketika satu pernyataan gagal di tengah blok transaksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan status <code>25P02</code> (in_failed_sql_transaction) di PostgreSQL dibanding kelanjutan transaksi di MySQL.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Di PostgreSQL, satu galat (misal unique violation) meracuni seluruh transaksi hingga dipanggil <code>ROLLBACK</code> atau <code>ROLLBACK TO SAVEPOINT</code>.</li>
    <li>Di MySQL InnoDB, sebagian besar galat pernyataan hanya membatalkan pernyataan itu sendiri (kecuali deadlock yang membatalkan seluruh transaksi).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p><code>SQLSTATE 25P02</code>: galat PostgreSQL yang menandakan perintah saat ini diabaikan sampai blok transaksi diakhiri/di-rollback.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Di PostgreSQL, gunakan <code>ON CONFLICT</code> atau <code>SAVEPOINT</code> bila ingin melanjutkan transaksi setelah kemungkinan bentrok. 2) Di MySQL, selalu tangani kode galat per pernyataan dan lakukan <code>ROLLBACK</code> eksplisit saat bisnis mengharuskan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dalam transaksi PostgreSQL berisi 3 <code>INSERT</code>, baris ke-2 gagal unique violation. Baris ke-3 akan langsung ditolak <code>25P02</code> walaupun datanya valid. Di MySQL, baris ke-3 tetap bisa berhasil jika aplikasi lupa membatalkan transaksi secara eksplisit. Latihan: Mengapa aplikasi di MySQL tetap wajib memanggil <code>ROLLBACK</code> bila langkah ke-2 gagal? Jawaban: Agar langkah ke-1 tidak terkomit sendiri secara parsial ketika aplikasi akhirnya memanggil <code>COMMIT</code>.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas sintaks <code>ON CONFLICT</code> secara mendalam (Buku 02 Bab 14).</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan aturan penanganan galat Buku 02 dengan keamanan transaksi.</p>
  <h4>Kesalahan umum</h4>
  <p>Membiarkan kode aplikasi menangkap error langkah ke-2 lalu tetap memanggil <code>COMMIT</code> di akhir blok pada MySQL.</p>
  <p><strong>Sumber:</strong> PostgreSQL Documentation (current / v17+), Bab 13.2 (error handling dalam blok transaksi). MySQL 8.4 Reference Manual, Bagian 17.7.2.4 (InnoDB Error Handling).</p>
  </details>
  <details>
  <summary><h3>E. Bahaya Subtransaksi (Savepoint) Berlebih di PostgreSQL</h3></summary>
  <p><strong>Catatan:</strong> Mengenali batas skalabilitas savepoint bersarang di beban tinggi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghindari penggunaan <code>SAVEPOINT</code> berlebih di dalam loop besar pada PostgreSQL.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Setiap <code>SAVEPOINT</code> yang menulis data menghasilkan sub-XID tersendiri.</li>
    <li>Jika lebih dari 64 subtransaksi aktif dalam satu transaksi, cache <code>pg_subtrans</code> meluap ke disk sehingga memperlambat kueri lain secara drastis.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>SubXID overflow: kondisi PostgreSQL ketika satu transaksi memiliki &gt;64 subtransaksi berpenulisan sehingga pemeriksaan visibilitas melambat.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Jangan pernah membungkus loop ribuan baris dengan <code>SAVEPOINT</code>. 2) Untuk impor idempoten, gunakan <code>INSERT ... ON CONFLICT</code> yang tidak membuat subtransaksi. 3) Pantau metrik <code>SubtransSLRU</code> bila memakai ORM.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Memproses 1.000 baris impor dengan <code>SAVEPOINT</code> di tiap iterasi menciptakan 1.000 sub-XID (jauh melampaui batas cache 64; rasio <code>1.000 / 64 = 15,6×</code>). Menggantinya dengan batch <code>ON CONFLICT DO NOTHING</code> menghasilkan tepat 1 XID transaksi saja. Latihan: Berapa batas default subtransaksi per sesi sebelum cache <code>PGPROC</code> PostgreSQL meluap? Jawaban: 64 subtransaksi.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas arsitektur internal SLRU buffer secara rinci.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi pemahaman bijak penggunaan <code>SAVEPOINT</code> pada Bab 3B.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan blok try/except dengan savepoint implisit pada loop ORM di dalam satu transaksi raksasa.</p>
  <p><strong>Sumber:</strong> PostgreSQL Documentation (current / v17+), Bab 13.1 dan dokumentasi SQL Commands: SAVEPOINT (overhead subtransaksi & suboverflow).</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Anomali Konkurensi Standar SQL dan Anomali Modern</h2></summary>
<p><strong>Catatan:</strong> Bab ini mendefinisikan lima anomali klasik dan modern yang terjadi ketika transaksi saling tumpang tindih.</p>
  <details>
  <summary><h3>A. Dirty Read dan Dirty Write</h3></summary>
  <p><strong>Catatan:</strong> Memahami bahaya membaca atau menimpa tulisan transaksi yang belum dikomit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mensimulasikan skenario dirty read dan dirty write pada dua sesi konkuren.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Dirty read: T1 membaca data yang ditulis T2 sebelum T2 melakukan <code>COMMIT</code>; bila T2 akhirnya <code>ROLLBACK</code>, T1 mengambil keputusan atas data fiktif.</li>
    <li>Dirty write: T1 menimpa tulisan belum-terkomit milik T2 sehingga urutan perubahan rusak antar dua tabel.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Dirty read (P1): pembacaan data belum dikomit milik transaksi lain. Dirty write: penimpaan data belum dikomit milik transaksi lain.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Pastikan level isolasi minimal <code>READ COMMITTED</code> (default pada PostgreSQL, MySQL, SQL Server). 2) Jangan pernah memakai <code>READ UNCOMMITTED</code> untuk keputusan bisnis.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Saldo awal = Rp1.000.000. T1 mengubah ke Rp500.000 (belum komit). T2 membaca Rp500.000 lalu menolak penarikan Rp700.000. Kemudian T1 di-rollback sehingga saldo kembali Rp1.000.000. Penolakan T2 salah karena membaca data kotor. Latihan: Mengapa dirty write lebih berbahaya pada transfer dua tabel? Jawaban: Karena baris Tabel A bisa menyimpan nilai akhir T1 sementara Tabel B menyimpan nilai akhir T2 (keadaan campuran).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas anomali replikasi eventual (Buku 13-17).</p>
  <h4>Keterkaitan</h4>
  <p>Dasar pemetaan tabel anomali standar ISO pada Bab 6A.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai <code>WITH (NOLOCK)</code> di SQL Server secara luas lalu mengabaikan kemunculan dirty read pada laporan keuangan.</p>
  <p><strong>Sumber:</strong> Berenson, H. et al. (1995), A Critique of ANSI SQL Isolation Levels, ACM SIGMOD (definisi P0 dan P1). Martin Kleppmann (2017), Bab 7 (Weak Isolation Levels).</p>
  </details>
  <details>
  <summary><h3>B. Non-Repeatable Read (Fuzzy Read)</h3></summary>
  <p><strong>Catatan:</strong> Memahami perubahan nilai baris yang sudah pernah dibaca dalam transaksi yang sama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan non-repeatable read dari dirty read berdasarkan status komit transaksi pengubah.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>T1 membaca baris R (nilai 100); T2 memperbarui R menjadi 80 lalu <code>COMMIT</code>; T1 membaca ulang R dan memperoleh 80.</li>
    <li>Terjadi secara sah pada level <code>READ COMMITTED</code> karena tiap pernyataan mendapat snapshot baru.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Non-repeatable read (P2): dua pembacaan baris yang sama dalam satu transaksi menghasilkan nilai berbeda akibat komit transaksi lain di antaranya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Bila satu transaksi memerlukan konsistensi seluruh pembacaan ulang baris yang sama, naikkan isolasi ke <code>REPEATABLE READ</code>. 2) Pada <code>READ COMMITTED</code>, simpan hasil baca di variabel bila tidak butuh membaca ulang.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: T1 membaca saldo A (Rp1.000.000), lalu T2 mentransfer Rp200.000 keluar dan komit. Saat T1 membaca ulang saldo A untuk cetak struk di akhir transaksi yang sama, nilainya menjadi Rp800.000 (selisih Rp200.000 dalam 1 transaksi). Latihan: Apakah non-repeatable read membaca data yang belum dikomit? Jawaban: Tidak, T2 sudah melakukan <code>COMMIT</code> sebelum pembacaan kedua T1.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas sintaks <code>SELECT</code> dasar (Buku 01).</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi pembeda utama antara <code>READ COMMITTED</code> dan <code>REPEATABLE READ</code> pada Bab 6.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira seluruh <code>SELECT</code> di dalam satu blok <code>BEGIN ... COMMIT</code> pada <code>READ COMMITTED</code> melihat data yang sama.</p>
  <p><strong>Sumber:</strong> Berenson, H. et al. (1995), ACM SIGMOD (definisi P2). PostgreSQL Documentation (current / v17+), Bab 13.2 (Non-repeatable read).</p>
  </details>
  <details>
  <summary><h3>C. Phantom Read pada Kueri Rentang</h3></summary>
  <p><strong>Catatan:</strong> Memahami kemunculan atau hilangnya baris baru di dalam himpunan hasil filter rentang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan phantom read (baris baru/terhapus) dari non-repeatable read (baris sama berubah nilai).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>T1 menjalankan kueri rentang (misal <code>WHERE tgl = '2026-12-17'</code>) dan mendapat 10 baris; T2 menyisipkan baris baru yang cocok lalu komit; T1 mengulang kueri dan mendapat 11 baris.</li>
    <li>Snapshot Isolation (PostgreSQL <code>REPEATABLE READ</code>) sudah mencegah phantom read untuk pembacaan non-locking.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Phantom read (P3): perubahan keanggotaan baris yang memenuhi kondisi pencarian yang sama ketika diulang dalam satu transaksi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Gunakan <code>REPEATABLE READ</code> berbasis snapshot (PostgreSQL) untuk konsistensi baca rentang. 2) Untuk pencegahan phantom saat penulisan berbasis rentang (seperti reservasi slot), gunakan <code>SERIALIZABLE</code> atau gap lock / exclusion constraint.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Laporan kas menghitung total 50 transaksi hari ini (Rp5.000.000). Sebelum mencetak daftar rincian di transaksi yang sama pada <code>READ COMMITTED</code>, T2 menyisipkan 1 transaksi Rp100.000 dan komit, sehingga rincian berisi 51 baris (Rp5.100.000 — selisih Rp100.000). Latihan: Apa perbedaan utama phantom read dan non-repeatable read? Jawaban: Non-repeatable read mengubah nilai baris yang sudah ada; phantom read menambah/menghapus baris dalam hasil rentang.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas indeks GiST untuk exclusion constraint secara mendalam (Buku 03 Bab 3C).</p>
  <h4>Keterkaitan</h4>
  <p>Mengarahkan pembaca ke gap lock InnoDB (Bab 11) dan Serializable (Bab 8).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira phantom read hanya mungkin terjadi saat perintah <code>INSERT</code> (padahal <code>DELETE</code> atau <code>UPDATE</code> yang membuat baris masuk/keluar filter juga memicunya).</p>
  <p><strong>Sumber:</strong> Berenson, H. et al. (1995), ACM SIGMOD (definisi P3). PostgreSQL Documentation (current / v17+), Bab 13.2 (Phantom read).</p>
  </details>
  <details>
  <summary><h3>D. Lost Update (Pembaruan yang Hilang)</h3></summary>
  <p><strong>Catatan:</strong> Mendeteksi timpa-menimpa nilai lama pada pola read-modify-write.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali pola read-modify-write yang rawan lost update serta tiga cara mencegahnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>T1 dan T2 sama-sama membaca counter = 10; T1 menghitung 11 lalu menulis 11; T2 menghitung 11 lalu menulis 11 (1 kenaikan hilang).</li>
    <li>Pencegahan: (1) tulis atomik <code>SET x = x + 1</code>, (2) row lock <code>FOR UPDATE</code>, atau (3) optimistic concurrency control (kolom versi).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Lost update: anomali ketika dua transaksi membaca versi awal yang sama dan tulisan transaksi kedua secara diam-diam menimpa hasil tulisan pertama.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Ganti pola baca-ke-aplikasi-lalu-tulis dengan pembaruan atomik SQL (<code>SET stok = stok - 1 WHERE stok &gt;= 1</code>). 2) Bila logika kompleks di aplikasi, gunakan <code>SELECT ... FOR UPDATE</code> atau cek versi <code>WHERE versi = $old</code>.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dua pembelian mengurangi stok awal 10 unit masing-masing 2 dan 3 unit. Dengan lost update (keduanya baca 10): T1 menulis 8, lalu T2 menulis 7 (stok akhir 7, padahal seharusnya <code>10 - 2 - 3 = 5</code>; selisih 2 unit hilang). Latihan: Mana yang lebih cepat untuk pengurangan stok sederhana, <code>SET stok = stok - 2 WHERE stok &gt;= 2</code> atau <code>SERIALIZABLE</code>? Jawaban: Pembaruan atomik SQL (lebih singkat, tanpa overhead retry penuh).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas CRDT pada replikasi NoSQL multi-master (Buku 09/13).</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi fokus studi kasus pencegahan overselling di Bab 18 dan 19.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira <code>READ COMMITTED</code> otomatis mencegah lost update pada pola baca-ke-aplikasi-lalu-simpan.</p>
  <p><strong>Sumber:</strong> Martin Kleppmann (2017), Designing Data-Intensive Applications, Bab 7 (Preventing Lost Updates). Berenson, H. et al. (1995), ACM SIGMOD (definisi P4).</p>
  </details>
  <details>
  <summary><h3>E. Write Skew dan Anomali Serialisasi</h3></summary>
  <p><strong>Catatan:</strong> Memahami anomali halus yang bahkan lolos pada Snapshot Isolation (REPEATABLE READ).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan contoh klasik dokter jaga (on-call) untuk membuktikan mengapa write skew terjadi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Aturan: minimal 1 dokter harus tetap jaga (saat ini 2 dokter: A dan B).</li>
    <li>T1 membaca 2 dokter lalu menonaktifkan A; T2 pada snapshot sama membaca 2 dokter lalu menonaktifkan B. Keduanya menulis baris berbeda sehingga tidak bentrok kunci baris, lalu komit menghasilkan 0 dokter jaga!</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Write skew: anomali serialisasi ketika dua transaksi membaca snapshot yang sama, mengambil keputusan dari himpunan tersebut, lalu memodifikasi objek <strong>berbeda</strong> sehingga melanggar invarian gabungan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Periksa apakah keputusan transaksi bergantung pada baris lain selain baris yang ditulis. 2) Bila ya, Snapshot Isolation saja tidak cukup. 3) Gunakan <code>SERIALIZABLE</code> (SSI), materializing conflicts (lock baris induk bersama), atau constraint DDL bila memungkinkan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dua dokter (A dan B) sama-sama mengajukan izin off serentak. Karena T1 menulis baris A dan T2 menulis baris B, tidak ada konflik tulis langsung pada baris yang sama. Akhirnya kedua transaksi komit dan jumlah dokter jaga menjadi <code>2 - 1 - 1 = 0</code> (melanggar syarat minimal 1). Latihan: Mengapa <code>REPEATABLE READ</code> di PostgreSQL tidak menolak write skew ini? Jawaban: Karena kedua transaksi memodifikasi dua baris berbeda pada snapshot yang valid.</p>
  <h4>Batas Cakupan</h4>
  <p>Mekanisme deteksi otomatis SSI dibahas mendalam pada Bab 8.</p>
  <h4>Keterkaitan</h4>
  <p>Menunjukkan alasan mengapa <code>SERIALIZABLE</code> tetap dibutuhkan pada sistem kritis.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap <code>REPEATABLE READ</code> sudah sama kuat dengan <code>SERIALIZABLE</code> untuk semua aturan bisnis.</p>
  <p><strong>Sumber:</strong> Martin Kleppmann (2017), Designing Data-Intensive Applications, Bab 7 (Write Skew and Phantoms). PostgreSQL Documentation (current / v17+), Bab 13.2.3 (Serializable Isolation Level).</p>
  </details>
</details>
<details>
<summary><h2>Bab 5: Isolation Level Standar ISO: Matriks, Kritik, dan Pemilihan</h2></summary>
<p><strong>Catatan:</strong> Bab ini memetakan tingkat isolasi resmi standar SQL terhadap implementasi RDBMS nyata tanpa mengulang definisi anomali di Bab 4.</p>
  <details>
  <summary><h3>A. Empat Tingkat Isolasi Resmi ISO/IEC 9075</h3></summary>
  <p><strong>Catatan:</strong> Memahami hierarki isolasi dari yang paling longgar hingga paling ketat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengurutkan keempat tingkat isolasi standar SQL beserta sintaks pengaturannya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Urutan resmi: <code>READ UNCOMMITTED</code>, <code>READ COMMITTED</code>, <code>REPEATABLE READ</code>, dan <code>SERIALIZABLE</code>.</li>
    <li>Pengaturan per transaksi memakai <code>SET TRANSACTION ISOLATION LEVEL ...</code> sebelum pernyataan baca/tulis pertama.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Tingkat isolasi (<em>isolation level</em>): kontrak formal antara aplikasi dan RDBMS mengenai jaminan konsistensi baca dan tulis terhadap transaksi paralel.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Rujuk anomali yang relevan dari Bab 4. 2) Pilih tingkat isolasi terendah yang masih mencegah anomali bisnis tersebut. 3) Tetapkan secara eksplisit memakai <code>SET TRANSACTION ISOLATION LEVEL</code>.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Aplikasi memiliki 4 jenis alur: laporan agregat harian (<code>READ COMMITTED</code>), pemotongan saldo (<code>SERIALIZABLE</code>), pembacaan katalog (<code>READ COMMITTED</code>), dan audit akhir bulan (<code>REPEATABLE READ</code>). Latihan: Jika default basis data adalah <code>READ COMMITTED</code>, berapa alur yang wajib menaikkan tingkat isolasi secara eksplisit? Jawaban: 2 alur (pemotongan saldo dan audit akhir bulan).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengulang simulasi anomali P0-P4/A5B (sudah dibahas pada Bab 4).</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi peta acuan bagi pembahasan mendalam tiap tingkat isolasi pada Bab 6 hingga Bab 8.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap seluruh RDBMS memakai perilaku default yang identik (PostgreSQL default <code>READ COMMITTED</code>, InnoDB default <code>REPEATABLE READ</code>).</p>
  <p><strong>Sumber:</strong> ISO/IEC 9075-2:2023 (SQL/Foundation), Bagian 4.37 dan Bagian 16 (Transaction Management). PostgreSQL Documentation (current / v17+), Bab 13.2 (Transaction Isolation), https://www.postgresql.org/docs/current/transaction-iso.html.</p>
  </details>
  <details>
  <summary><h3>B. Sejarah dan Kritik Berenson dkk. atas Ambiguitas ANSI SQL-92</h3></summary>
  <p><strong>Catatan:</strong> Memahami mengapa tabel isolasi standar lama tidak cukup menjelaskan perilaku RDBMS modern.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan perumusan ketat (P1-P3) vs perumusan longgar (A1-A3) serta keterbatasan definisi berbasis kunci.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>ANSI SQL-92 awalnya merumuskan anomali terlalu sempit dengan gaya penguncian (locking-centric), sehingga membuka celah interpretasi.</li>
    <li>Makalah Berenson dkk. (1995) membedakan definisi ketat (P) dari definisi longgar (A) dan menunjukkan adanya anomali di luar tabel asli seperti snapshot isolation dan write skew.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Notasi Berenson: fenomena <code>P_i</code> mencakup pola umum yang lebih luas daripada <code>A_i</code>, sehingga sistem berbasis MVCC bisa lolos uji sempit namun masih memiliki celah serialisasi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Jangan hanya membaca tabel ANSI SQL-92 saat mengevaluasi RDBMS. 2) Verifikasi bagaimana vendor mendefinisikan ulang tiap tingkat isolasi pada dokumentasi resminya. 3) Uji langsung kasus tepi seperti snapshot multi-baris.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dalam tabel ANSI SQL-92 klasik hanya tercantum 3 fenomena (A1, A2, A3), sedangkan evaluasi Berenson dkk. memperluas cakupan menjadi sedikitnya 5 fenomena penting (P0, P1, P2, P3, P4) ditambah A5B (write skew). Latihan: Berapa tambahan kategori fenomena inti dibanding daftar 3 item ANSI SQL-92 awal? Jawaban: Sedikitnya 3 fenomena tambahan (P0, P4, dan A5B).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengulang simulasi ulang masing-masing anomali (lihat Bab 4).</p>
  <h4>Keterkaitan</h4>
  <p>Menjelaskan alasan mengapa Snapshot Isolation (Bab 7) tidak persis sama dengan <code>SERIALIZABLE</code> (Bab 8).</p>
  <h4>Kesalahan umum</h4>
  <p>Menjadikan tabel ringkasan ANSI SQL-92 sebagai satu-satunya acuan tanpa membaca perilaku MVCC vendor.</p>
  <p><strong>Sumber:</strong> Berenson, H. et al. (1995), A Critique of ANSI SQL Isolation Levels, ACM SIGMOD. Kleppmann, M. (2017), Designing Data-Intensive Applications, Bab 7 (Transactions).</p>
  </details>
  <details>
  <summary><h3>C. Matriks Komparatif Standar ISO vs Implementasi PostgreSQL</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan kontrak standar SQL dengan perilaku aktual PostgreSQL pada setiap tingkat isolasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membaca matriks pencegahan anomali spesifik PostgreSQL secara akurat.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Di PostgreSQL, <code>READ UNCOMMITTED</code> dipetakan internal ke <code>READ COMMITTED</code> sehingga dirty read tidak pernah terjadi.</li>
    <li><code>REPEATABLE READ</code> di PostgreSQL memakai Snapshot Isolation yang mencegah phantom read, namun masih mengizinkan serialization anomaly seperti write skew.</li>
    <li>Hanya <code>SERIALIZABLE</code> (SSI) yang menjamin bebas seluruh anomali serialisasi.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Matriks PostgreSQL (4 tingkat x 4 anomali utama: Dirty, Non-Repeatable, Phantom, Write Skew): <code>RU/RC</code> mencegah 1/4, <code>RR</code> mencegah 3/4, dan <code>Serializable</code> mencegah 4/4.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Pastikan versi PostgreSQL produksi. 2) Gunakan <code>READ COMMITTED</code> untuk operasi baris tunggal. 3) Wajib pilih <code>SERIALIZABLE</code> bila invarian melibatkan banyak baris berbeda.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika sebuah tim memindahkan 4 endpoint finansial dari <code>READ COMMITTED</code> (pencegahan 1/4 anomali) ke <code>REPEATABLE READ</code> (pencegahan 3/4 anomali), perlindungan meningkat +2 kategori anomali per endpoint. Latihan: Anomali apa yang tetap lolos di <code>REPEATABLE READ</code> PostgreSQL namun tertutup di <code>SERIALIZABLE</code>? Jawaban: Write skew (serialization anomaly).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas replikasi baca lintas node (Buku 13-17).</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan dasar teknis bagi Bab 6 (RC), Bab 7 (RR), dan Bab 8 (SSI).</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap <code>READ UNCOMMITTED</code> di PostgreSQL benar-benar dapat membaca data yang belum komit.</p>
  <p><strong>Sumber:</strong> PostgreSQL Documentation (current / v17+), Bab 13.2 (Transaction Isolation), https://www.postgresql.org/docs/current/transaction-iso.html.</p>
  </details>
  <details>
  <summary><h3>D. Matriks Komparatif Standar ISO vs Implementasi MySQL InnoDB</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan perilaku snapshot baca biasa dan locking read pada MySQL 8.4 InnoDB.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghindari salah tafsir saat memindahkan kode isolasi ke MySQL InnoDB.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>MySQL InnoDB default adalah <code>REPEATABLE READ</code> (berbeda dari default PostgreSQL).</li>
    <li>Di InnoDB, <code>READ UNCOMMITTED</code> benar-benar mengizinkan dirty read pada pembacaan non-locking.</li>
    <li>Pada <code>REPEATABLE READ</code>, consistent read mencegah phantom pada <code>SELECT</code> biasa, sedangkan next-key lock mencegah phantom pada locking read (<code>FOR UPDATE</code>).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Perbandingan kunci: <code>PostgreSQL RR</code> menolak konflik baris dengan error <code>40001</code>, sedangkan <code>InnoDB RR</code> memakai gap/next-key lock yang bisa memicu tunggu kunci atau deadlock <code>1213</code>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Periksa <code>SELECT @@transaction_isolation;</code> pada server target. 2) Bedakan jalur pembacaan snapshot biasa vs locking read. 3) Rancang indeks yang tepat agar next-key lock tidak melebar.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Aplikasi yang membandingkan 2 mesin RDBMS memiliki default berbeda: PostgreSQL pada tingkat ke-2 (<code>READ COMMITTED</code>) dan MySQL InnoDB pada tingkat ke-3 (<code>REPEATABLE READ</code>). Latihan: Jika suatu kueri memakai <code>READ UNCOMMITTED</code> di MySQL InnoDB, apakah dirty read bisa terjadi? Jawaban: Ya, berbeda dengan PostgreSQL.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas detail struktur fisik gap/next-key lock (dibahas pada Bab 11).</p>
  <h4>Keterkaitan</h4>
  <p>Menjelaskan konteks perbedaan perilaku locking read sebelum Bab 7D dan Bab 11.</p>
  <h4>Kesalahan umum</h4>
  <p>Memindahkan skrip uji dari PostgreSQL ke MySQL tanpa menyesuaikan penanganan error deadlock vs serialisasi.</p>
  <p><strong>Sumber:</strong> MySQL 8.4 Reference Manual, Bagian 17.7.2.1 (Transaction Isolation Levels), https://dev.mysql.com/doc/refman/8.4/en/innodb-transaction-isolation-levels.html.</p>
  </details>
  <details>
  <summary><h3>E. Dampak Pemilihan Isolation Level terhadap Latensi dan Konkurensi</h3></summary>
  <p><strong>Catatan:</strong> Menimbang biaya performa, kebutuhan memori snapshot, dan tingkat kegagalan transaksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memperkirakan dampak kenaikan tingkat isolasi terhadap throughput sistem.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Semakin ketat isolasi, semakin besar biaya koordinasi (kunci baris, predicate lock, atau retry <code>40001</code>).</li>
    <li>Peningkatan durasi snapshot panjang turut memperbesar beban pembersihan versi lama (dead tuple di PostgreSQL atau history list length di InnoDB).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Model beban sederhana: <code>waktu_total ≈ waktu_eksekusi + waktu_tunggu_kunci + (peluang_retry x waktu_ulang)</code>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Ukur latensi p50/p95 dan abort rate pada isolasi dasar. 2) Naikkan isolasi hanya pada transaksi yang benar-benar membutuhkannya. 3) Pastikan transaksi selalu singkat dan terindeks.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Suatu transaksi membutuhkan 10 ms eksekusi murni. Pada <code>READ COMMITTED</code> peluang retry = 0% (rata-rata 10 ms). Pada <code>SERIALIZABLE</code> dengan kontensi tinggi dan peluang retry 25% (1x ulang 10 ms + backoff 20 ms), rata-rata waktu naik menjadi <code>10 + 0,25 x 30 = 17,5 ms</code>. Latihan: Jika peluang retry ditekan menjadi 4% berkat indeks yang baik, berapa rata-rata waktu baru? Jawaban: <code>10 + 0,04 x 30 = 11,2 ms</code>.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas penyetelan memori OS atau SSD (Buku 10-12).</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan metrik pengambilan keputusan sebelum masuk ke Bab 6-8 dan uji beban Bab 19.</p>
  <h4>Kesalahan umum</h4>
  <p>Menaikkan isolasi global seluruh basis data ke <code>SERIALIZABLE</code> padahal 80% endpoint cukup dengan <code>READ COMMITTED</code>.</p>
  <p><strong>Sumber:</strong> PostgreSQL Documentation (current / v17+), Bab 13.2 (Transaction Isolation), https://www.postgresql.org/docs/current/transaction-iso.html. Kleppmann, M. (2017), Designing Data-Intensive Applications, Bab 7 (Transactions).</p>
  </details>
  <details>
  <summary><h3>F. Panduan Keputusan Memilih Isolation Level per Jenis Fitur</h3></summary>
  <p><strong>Catatan:</strong> Menyusun aturan praktis pemilihan tingkat isolasi yang siap dipakai tim rekayasa.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memetakan kebutuhan bisnis spesifik ke tingkat isolasi dan pola penguncian minimum.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Laporan/pencarian katalog non-kritis: <code>READ COMMITTED</code>.</li>
    <li>Ekspor multi-kueri atau rekonsiliasi harian: <code>REPEATABLE READ READ ONLY</code>.</li>
    <li>Mutasi saldo tunggal: <code>READ COMMITTED</code> dengan <code>UPDATE</code> atomik bersyarat atau <code>FOR UPDATE</code>.</li>
    <li>Invarian kompleks lintas banyak baris: <code>SERIALIZABLE</code> lengkap dengan mekanisme retry.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Prinsip arsitektur: atur default global konservatif-efisien, lalu beri <em>override</em> per transaksi untuk jalur kritis.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Daftar seluruh transaksi mutasi penting. 2) Identifikasi apakah invarian hanya menyentuh 1 baris atau banyak baris. 3) Dokumentasikan pilihan isolation level di komentar kode dan uji paralelnya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sebuah platform memiliki 20 endpoint API: 12 baca katalog (<code>READ COMMITTED</code>), 3 laporan konsisten (<code>REPEATABLE READ READ ONLY</code>), 3 mutasi stok/saldo 1 baris (<code>READ COMMITTED</code> + atomik), dan 2 aturan kuota lintas baris (<code>SERIALIZABLE</code>). Latihan: Berapa persen endpoint yang cukup memakai <code>READ COMMITTED</code>? Jawaban: <code>(12 + 3) / 20 = 75%</code>.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas strategi konsistensi lintas layanan/event (dibahas pada Bab 17).</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi jembatan penutup Bab 5 menuju pembahasan teknis Bab 6, Bab 7, dan Bab 8.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengandalkan satu pengaturan isolasi bawaan tanpa pernah mendokumentasikan kebutuhan tiap fitur bisnis.</p>
  <p><strong>Sumber:</strong> PostgreSQL Documentation (current / v17+), Bab 13.2 (Transaction Isolation), https://www.postgresql.org/docs/current/transaction-iso.html. MySQL 8.4 Reference Manual, Bagian 17.7.2.1 (Transaction Isolation Levels), https://dev.mysql.com/doc/refman/8.4/en/innodb-transaction-isolation-levels.html.</p>
  </details>
</details>
<details>
<summary><h2>Bab 6: READ UNCOMMITTED dan READ COMMITTED</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas tingkat isolasi paling rendah dan tingkat isolasi default PostgreSQL beserta perilaku baca-tulisnya.</p>
  <details>
  <summary><h3>A. Perilaku READ UNCOMMITTED dan Alasan Jarang Dipakai</h3></summary>
  <p><strong>Catatan:</strong> Mengenal risiko dirty read serta perbedaan perlakuan antar RDBMS.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menilai kapan <code>READ UNCOMMITTED</code> berbahaya dan bagaimana RDBMS menanganinya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Di MySQL InnoDB, <code>READ UNCOMMITTED</code> memungkinkan dirty read pada pembacaan non-locking.</li>
    <li>Di PostgreSQL, <code>READ UNCOMMITTED</code> otomatis diperlakukan sama dengan <code>READ COMMITTED</code>.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Sintaks: <code>SET TRANSACTION ISOLATION LEVEL READ UNCOMMITTED;</code> (aktif hanya untuk transaksi saat ini).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Audit apakah ada kode lama yang menyetel <code>READ UNCOMMITTED</code>. 2) Pastikan tidak dipakai pada proses finansial, otorisasi, atau penentuan stok.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika 5% transaksi mengalami rollback karena saldo kurang dan kueri analitik memakai <code>READ UNCOMMITTED</code> di MySQL pada 10.000 transaksi/jam, potensi baris kotor yang terbaca mencapai <code>0,05 x 10.000 = 500</code> baris per jam. Latihan: Berapa dirty read yang terjadi di PostgreSQL pada skenario yang sama? Jawaban: 0 dirty read.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas replikasi baca lag pada replica (Buku 13-17).</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan matriks isolasi pada Bab 5 menuju opsi standar produksi <code>READ COMMITTED</code>.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai <code>READ UNCOMMITTED</code> (mis. <code>NOLOCK</code>) demi kueri laporan lebih cepat tanpa menyadari angka bisa tidak konsisten.</p>
  <p><strong>Sumber:</strong> PostgreSQL Documentation (current / v17+), Bab 13.2 (Transaction Isolation), https://www.postgresql.org/docs/current/transaction-iso.html. MySQL 8.4 Reference Manual, Bagian 17.7.2.1 (Transaction Isolation Levels), https://dev.mysql.com/doc/refman/8.4/en/innodb-transaction-isolation-levels.html.</p>
  </details>
  <details>
  <summary><h3>B. Mekanisme Snapshot Per-Pernyataan pada READ COMMITTED</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan bagaimana setiap kueri <code>SELECT</code> melihat potret data terbaru yang sudah komit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memprediksi hasil dua pernyataan SQL berurutan dalam satu transaksi <code>READ COMMITTED</code>.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pada <code>READ COMMITTED</code>, setiap pernyataan SQL mengambil snapshot baru tepat saat pernyataan tersebut mulai dieksekusi.</li>
    <li>Perubahan yang belum komit oleh transaksi lain tidak pernah terlihat.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Aturan visibilitas: <code>SELECT</code> ke-k hanya melihat transaksi yang statusnya <code>COMMITTED</code> sebelum waktu mulai <code>t_k</code>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Pisahkan transaksi menjadi pernyataan <code>S1, S2, ..., Sn</code>. 2) Catat commit transaksi paralel yang terjadi di antara <code>t_1</code> dan <code>t_2</code>. 3) Evaluasi hasil <code>S2</code> dengan memasukkan commit baru tersebut.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Saldo A = Rp100.000, Saldo B = Rp100.000. <code>T1</code> membaca A pada t=1 (Rp100.000). Pada t=2, <code>T2</code> mentransfer Rp50.000 dari A ke B lalu komit (A=Rp50.000, B=Rp150.000). Pada t=3, <code>T1</code> membaca B dan mendapat Rp150.000. Total yang dibaca <code>T1</code> = Rp250.000 (terjadi skew Rp50.000). Latihan: Mengapa total yang dibaca <code>T1</code> lebih besar Rp50.000? Jawaban: Karena <code>S1</code> dan <code>S2</code> memakai dua snapshot berbeda.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menguraikan struktur header tuple MVCC (dibahas pada Bab 9).</p>
  <h4>Keterkaitan</h4>
  <p>Menunjukkan keterbatasan utama <code>READ COMMITTED</code> sebelum beralih ke <code>REPEATABLE READ</code> di Bab 7.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung rasio atau persentase menggunakan dua kueri <code>SELECT</code> terpisah pada <code>READ COMMITTED</code>.</p>
  <p><strong>Sumber:</strong> PostgreSQL Documentation (current / v17+), Bab 13.2 (Transaction Isolation), https://www.postgresql.org/docs/current/transaction-iso.html. Kleppmann, M. (2017), Designing Data-Intensive Applications, Bab 7 (Transactions).</p>
  </details>
  <details>
  <summary><h3>C. Pembaruan Konkuren dan Evaluasi Ulang Kondisi WHERE</h3></summary>
  <p><strong>Catatan:</strong> Memahami perilaku <code>UPDATE</code> dan <code>DELETE</code> ketika dua transaksi menunggu baris yang sama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memprediksi hasil pembaruan paralel pada baris yang terkunci di <code>READ COMMITTED</code>.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Jika <code>T2</code> mencoba mengubah baris yang sedang diubah <code>T1</code>, <code>T2</code> menunggu hingga <code>T1</code> komit atau batal.</li>
    <li>Jika <code>T1</code> komit, PostgreSQL mengevaluasi ulang klausa <code>WHERE</code> pada versi terbaru baris tersebut (<em>EvalPlanQual</em>).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Aturan: Jika versi baru baris masih memenuhi <code>WHERE</code>, <code>T2</code> memodifikasi versi baru; jika tidak, baris dilewati.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Identifikasi apakah pernyataan <code>UPDATE</code> memakai predikat yang bisa berubah oleh transaksi lain. 2) Periksa nilai akhir kolom berdasarkan eksekusi berurutan setelah kunci dilepas.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Stok = 1. <code>T1</code> menjalankan <code>UPDATE produk SET stok = stok - 1 WHERE id = 7 AND stok >= 1</code>. <code>T2</code> menjalankan perintah identik sebelum <code>T1</code> komit. Setelah <code>T1</code> komit (stok = 0), <code>T2</code> mengevaluasi ulang <code>stok >= 1</code> -> FALSE, sehingga 0 baris terubah oleh <code>T2</code> (tidak oversell). Latihan: Jika ada 3 transaksi paralel pada stok = 2, berapa transaksi yang berhasil memperbarui 1 baris? Jawaban: 2 transaksi (1 transaksi mendapat 0 baris).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas indeks pendukung klausa <code>WHERE</code> (Buku 03).</p>
  <h4>Keterkaitan</h4>
  <p>Menjelaskan sinergi pembaruan atomik dengan penguncian baris pada Bab 10.</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis logika <code>SELECT stok</code> di aplikasi lalu <code>UPDATE stok = nilai_lama - 1</code> tanpa syarat <code>WHERE stok >= 1</code>.</p>
  <p><strong>Sumber:</strong> PostgreSQL Documentation (current / v17+), Bab 13.2 (Transaction Isolation), https://www.postgresql.org/docs/current/transaction-iso.html.</p>
  </details>
  <details>
  <summary><h3>D. Kelebihan dan Beban Kinerja READ COMMITTED</h3></summary>
  <p><strong>Catatan:</strong> Menimbang trade-off konsistensi vs latensi dan kegagalan serialisasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memutuskan kapan <code>READ COMMITTED</code> merupakan pilihan paling tepat di produksi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Tidak memicu error serialisasi (<code>40001</code>) sehingga logika retry aplikasi lebih sederhana.</li>
    <li>Mengurangi waktu tunggu snapshot panjang dibanding isolasi lebih tinggi pada beban OLTP tinggi.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Metrik evaluasi: bandingkan jumlah transaksi batal akibat konflik (<code>abort_rate</code>) dan risiko anomali bisnis yang diizinkan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Kelompokkan kueri menjadi baca tunggal, pembaruan atomik satu baris, dan invarian multi-baris. 2) Gunakan <code>READ COMMITTED</code> untuk dua kelompok pertama. 3) Wajib uji kasus race condition pada kelompok ketiga.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika 80% endpoint sistem berupa baca tunggal atau pembaruan atomik 1 baris, dan 20% berupa transfer/invarian multi-baris, menerapkan <code>READ COMMITTED</code> untuk 80% endpoint dan <code>SERIALIZABLE</code>/<code>FOR UPDATE</code> untuk 20% sisanya menjaga latensi p95 tetap rendah. Latihan: Dari 500 request/detik, berapa request/detik yang berjalan di <code>READ COMMITTED</code>? Jawaban: <code>0,80 x 500 = 400</code> request/detik.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pooling koneksi atau tuning OS (Buku 10-12).</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi dasar pemilihan strategi hybrid antara <code>READ COMMITTED</code> dan kunci eksplisit (Bab 10).</p>
  <h4>Kesalahan umum</h4>
  <p>Menaikkan seluruh sistem ke <code>SERIALIZABLE</code> tanpa kebutuhan bisnis atau mekanisme retry.</p>
  <p><strong>Sumber:</strong> PostgreSQL Documentation (current / v17+), Bab 13.2 (Transaction Isolation), https://www.postgresql.org/docs/current/transaction-iso.html. Kleppmann, M. (2017), Designing Data-Intensive Applications, Bab 7 (Transactions).</p>
  </details>
  <details>
  <summary><h3>E. Pencegahan Race Condition Sederhana dengan Pembaruan Atomik</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan ekspresi SQL atomik di tingkat <code>READ COMMITTED</code> untuk menghindari lost update.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengubah pola read-modify-write rentan menjadi satu perintah SQL atomik.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Operasi <code>SET saldo = saldo - 50000 WHERE id = 1 AND saldo >= 50000</code> dieksekusi secara atomik di sisi RDBMS.</li>
    <li>Tambahkan klausa <code>RETURNING</code> (PostgreSQL) untuk langsung mengetahui apakah mutasi berhasil beserta nilai akhirnya.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pola aman: <code>UPDATE akun SET saldo = saldo - :amt WHERE id = :id AND saldo >= :amt RETURNING saldo;</code>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Hapus pemisahan <code>SELECT</code> lalu <code>UPDATE</code> di kode aplikasi. 2) Pindahkan kalkulasi dan syarat validasi ke dalam satu <code>UPDATE</code>. 3) Periksa jumlah baris terdampak (<code>rowcount == 1</code>).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dua permintaan penarikan Rp300.000 datang bersamaan pada rekening bersaldo Rp500.000. Dengan <code>UPDATE</code> atomik bersyarat, permintaan pertama mengubah saldo menjadi Rp200.000 (<code>rowcount = 1</code>), permintaan kedua gagal syarat (<code>rowcount = 0</code>). Saldo akhir = Rp200.000. Latihan: Jika ada 5 permintaan paralel masing-masing Rp120.000 pada saldo Rp500.000, berapa yang berhasil? Jawaban: 4 permintaan berhasil (sisa saldo Rp20.000).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas sintaks <code>INSERT ... ON CONFLICT</code> dasar (Buku 02).</p>
  <h4>Keterkaitan</h4>
  <p>Membandingkan efisiensi pembaruan atomik terhadap penguncian eksplisit di Bab 10.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung saldo baru di memori aplikasi lalu menulis nilai absolut tanpa pengecekan versi atau syarat atomik.</p>
  <p><strong>Sumber:</strong> PostgreSQL Documentation (current / v17+), Bab 13.2 (Transaction Isolation), https://www.postgresql.org/docs/current/transaction-iso.html. Silberschatz, Korth, dan Sudarshan (2020), Database System Concepts, edisi ke-7, Bab 17-19.</p>
  </details>
</details>
<details>
<summary><h2>Bab 7: REPEATABLE READ dan Snapshot Isolation</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas konsistensi potret data (snapshot) selama satu transaksi penuh serta anomali yang masih bisa lolos.</p>
  <details>
  <summary><h3>A. Cara Kerja Snapshot Isolation (SI) Selama Transaksi</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan konsep satu potret data beku untuk seluruh pernyataan dalam transaksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan perbedaan snapshot per-pernyataan dan snapshot per-transaksi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Snapshot diambil pada pernyataan non-kontrol pertama setelah <code>BEGIN</code>, bukan tepat saat <code>BEGIN</code> ditulis.</li>
    <li>Seluruh kueri baca berikutnya melihat keadaan basis data persis pada titik snapshot tersebut.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Aturan visibilitas SI: <code>T</code> melihat hasil dari transaksi lain yang sudah <code>COMMITTED</code> sebelum waktu snapshot <code>t_snap(T)</code>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Buka transaksi dengan <code>BEGIN ISOLATION LEVEL REPEATABLE READ</code>. 2) Jalankan pernyataan baca pertama untuk mengunci snapshot. 3) Jalankan seluruh kalkulasi laporan atau ekspor sebelum <code>COMMIT</code>.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Ekspor laporan bulanan membutuhkan 3 kueri: total penjualan, detail item, dan total pajak. Total waktu ekspor 20 detik, sementara 50 pesanan baru masuk di tengah proses. Dengan snapshot di t=0, ketiga kueri tetap konsisten pada 0 pesanan baru tersebut. Latihan: Jika memakai <code>READ COMMITTED</code> dan 20 pesanan masuk di antara kueri ke-1 dan ke-2, apakah total penjualan cocok dengan jumlah detail item? Jawaban: Tidak, ada selisih 20 pesanan.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas detail struktur internal XID/undo log (Bab 9).</p>
  <h4>Keterkaitan</h4>
  <p>Mengatasi anomali Non-Repeatable Read dari Bab 5 dan Bab 6.</p>
  <h4>Kesalahan umum</h4>
  <p>Menjalankan transaksi <code>REPEATABLE READ</code> kosong berjam-jam sehingga menahan pembersihan versi lama (<code>VACUUM</code>/purge).</p>
  <p><strong>Sumber:</strong> Kleppmann, M. (2017), Designing Data-Intensive Applications, Bab 7 (Transactions). PostgreSQL Documentation (current / v17+), Bab 13.2 (Transaction Isolation), https://www.postgresql.org/docs/current/transaction-iso.html.</p>
  </details>
  <details>
  <summary><h3>B. Aturan First-Committer-Wins pada Konflik Tulis</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan bagaimana RDBMS mencegah Lost Update di bawah Snapshot Isolation.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menelusuri siapa yang menang dan siapa yang batal saat dua transaksi menulis baris sama.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Ketika dua transaksi konkuren mencoba memperbarui baris yang sama, transaksi pertama yang komit menang.</li>
    <li>Di PostgreSQL, transaksi kedua pada <code>REPEATABLE READ</code> gagal dengan error <code>40001: could not serialize access due to concurrent update</code>.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Konflik: jika <code>T1</code> dan <code>T2</code> saling tumpang tindih dan sama-sama menulis baris <code>x</code>, maka hanya satu yang boleh <code>COMMIT</code>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Tangkap kode error SQLSTATE <code>40001</code> pada aplikasi. 2) Lakukan <code>ROLLBACK</code> bersih. 3) Ulangi seluruh transaksi dari awal dengan backoff singkat.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: <code>T1</code> dan <code>T2</code> sama-sama membaca saldo = Rp1.000.000 di bawah <code>REPEATABLE READ</code> PostgreSQL. <code>T1</code> menambah Rp200.000 dan komit (Rp1.200.000). Saat <code>T2</code> mencoba mengurangi Rp100.000, <code>T2</code> menunggu lalu gagal dengan error <code>40001</code>. Setelah aplikasi mengulang <code>T2</code>, <code>T2</code> membaca Rp1.200.000 dan menghasilkan Rp1.100.000. Latihan: Apa yang terjadi jika aplikasi tidak menangkap error <code>40001</code>? Jawaban: Permintaan kedua gagal total dan tidak mengurangi saldo.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas mekanisme retry pada antrean pesan (Buku 17).</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi prasyarat wajib pola retry pada Bab 14.</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya mengulang satu pernyataan <code>UPDATE</code> yang gagal tanpa mengulang seluruh blok transaksi dari <code>BEGIN</code>.</p>
  <p><strong>Sumber:</strong> PostgreSQL Documentation (current / v17+), Bab 13.2 (Transaction Isolation), https://www.postgresql.org/docs/current/transaction-iso.html. Kleppmann, M. (2017), Designing Data-Intensive Applications, Bab 7 (Transactions).</p>
  </details>
  <details>
  <summary><h3>C. Anomali Write Skew yang Tetap Lolos pada Snapshot Isolation</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan bahwa Snapshot Isolation bukan serializability sejati.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mendeteksi dan mereproduksi kasus write skew pada lingkungan uji.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Write skew terjadi bila dua transaksi membaca baris yang sama/beririsan tetapi menulis baris berbeda.</li>
    <li>Karena tidak ada konflik tulis pada baris yang sama, aturan first-committer-wins tidak membatalkan keduanya.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Contoh pola: <code>T1: read(x,y), write(x)</code> dan <code>T2: read(x,y), write(y)</code> dengan invarian <code>f(x,y) >= C</code>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Periksa apakah syarat validasi bergantung pada baris lain di luar baris yang diubah. 2) Reproduksi dengan dua sesi SQL paralel di <code>REPEATABLE READ</code>. 3) Naikkan ke <code>SERIALIZABLE</code> atau kunci baris penjaga.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Kuota pendaftaran kelas maksimum 30 peserta, saat ini 29 terisi. <code>T1</code> dan <code>T2</code> sama-sama menghitung <code>COUNT(*) = 29</code>. <code>T1</code> menyisipkan baris peserta #30 dan <code>T2</code> menyisipkan baris peserta #31 (kunci primer berbeda). Keduanya komit sehingga total menjadi 31 peserta (melebihi kuota 1 orang). Latihan: Mengapa first-committer-wins tidak mencegah kelebihan kuota ini? Jawaban: Karena <code>T1</code> dan <code>T2</code> menyisipkan dua baris berbeda.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas teknik distributed lock eksternal (Buku 13-17).</p>
  <h4>Keterkaitan</h4>
  <p>Mendorong penggunaan SSI pada Bab 8 atau penguncian induk pada Bab 10.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap kuota maksimum aman hanya karena memakai <code>REPEATABLE READ</code> tanpa mengunci baris kelas.</p>
  <p><strong>Sumber:</strong> Kleppmann, M. (2017), Designing Data-Intensive Applications, Bab 7 (Transactions). PostgreSQL Documentation (current / v17+), Bab 13.2 (Transaction Isolation), https://www.postgresql.org/docs/current/transaction-iso.html.</p>
  </details>
  <details>
  <summary><h3>D. Perbedaan REPEATABLE READ di PostgreSQL vs MySQL InnoDB</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan detail implementasi locking read dan konsistensi snapshot antar dua mesin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghindari bug portabilitas saat berpindah antara PostgreSQL dan MySQL InnoDB.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Di PostgreSQL, <code>REPEATABLE READ</code> tidak mengizinkan phantom read dan memicu <code>40001</code> pada konflik tulis.</li>
    <li>Di MySQL InnoDB, plain <code>SELECT</code> memakai consistent read snapshot, sedangkan locking read (<code>FOR UPDATE</code>) memakai record/gap/next-key lock yang bisa memicu deadlock atau menunggu kunci.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Aturan uji: selalu cek perbedaan perilaku <code>SELECT</code> biasa vs <code>SELECT ... FOR UPDATE</code> di kedua mesin.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Dokumentasikan versi RDBMS dan isolation level di arsitektur layanan. 2) Tulis uji integrasi paralel khusus untuk mesin target.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada 100 pengujian konkuren pembaruan baris sama di <code>REPEATABLE READ</code>, PostgreSQL melempar error <code>40001</code> pada transaksi yang kalah dan wajib di-retry aplikasi. Di MySQL InnoDB, pernyataan <code>UPDATE</code> membaca versi terbaru (current read) setelah kunci dilepas tanpa langsung melempar error serialisasi. Latihan: Mesin mana yang membutuhkan logika retry <code>40001</code> pada <code>REPEATABLE READ</code> untuk konflik baris? Jawaban: PostgreSQL.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membandingkan sintaks DDL indeks (Buku 02 dan Buku 03).</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan konteks sebelum membahas gap lock dan next-key lock InnoDB pada Bab 11.</p>
  <h4>Kesalahan umum</h4>
  <p>Memindahkan kode transaksi dari MySQL ke PostgreSQL tanpa menambahkan penanganan error <code>40001</code>.</p>
  <p><strong>Sumber:</strong> PostgreSQL Documentation (current / v17+), Bab 13.2 (Transaction Isolation), https://www.postgresql.org/docs/current/transaction-iso.html. MySQL 8.4 Reference Manual, Bagian 17.7.2.1 (Transaction Isolation Levels), https://dev.mysql.com/doc/refman/8.4/en/innodb-transaction-isolation-levels.html.</p>
  </details>
  <details>
  <summary><h3>E. Pemanfaatan REPEATABLE READ untuk Backup, Laporan, dan Rekonsiliasi</h3></summary>
  <p><strong>Catatan:</strong> Menentukan skenario bisnis yang paling cocok memakai transaksi read-only snapshot.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu merancang sesi laporan dan rekonsiliasi konsisten tanpa memblokir penulis.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Transaksi <code>READ ONLY</code> di <code>REPEATABLE READ</code> tidak mengambil kunci eksklusif baris sehingga pembaca dan penulis tidak saling memblokir.</li>
    <li>Di PostgreSQL, utilitas <code>pg_dump</code> memakai snapshot <code>REPEATABLE READ</code> agar seluruh tabel diekspor pada satu titik waktu logis.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Sintaks: <code>BEGIN TRANSACTION ISOLATION LEVEL REPEATABLE READ READ ONLY;</code>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Pastikan sesi analitik/ekspor dibuka dengan mode <code>READ ONLY</code>. 2) Batasi durasi eksekusi agar tidak menumpuk dead tuple. 3) Gunakan <code>DEFERRABLE</code> hanya pada kondisi <code>SERIALIZABLE READ ONLY</code> di PostgreSQL.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Rekonsiliasi harian memeriksa 3 tabel (pesanan, pembayaran, mutasi bank) selama 15 detik dengan laju masuk 200 transaksi/detik. Tanpa snapshot, ada selisih <code>15 x 200 = 3.000</code> transaksi baru di antara pembacaan tabel. Dengan <code>REPEATABLE READ READ ONLY</code>, selisih antar tabel = 0 transaksi. Latihan: Berapa banyak kunci baris tulis yang diambil transaksi <code>READ ONLY</code> tersebut? Jawaban: 0 kunci baris tulis.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas replikasi read replica untuk offloading laporan (Buku 13-17).</p>
  <h4>Keterkaitan</h4>
  <p>Berkaitan dengan beban MVCC dan <code>VACUUM</code> pada Bab 9.</p>
  <h4>Kesalahan umum</h4>
  <p>Membuka transaksi <code>REPEATABLE READ</code> untuk rekonsiliasi tetapi lupa menutupnya dengan <code>COMMIT</code> atau <code>ROLLBACK</code>.</p>
  <p><strong>Sumber:</strong> PostgreSQL Documentation (current / v17+), Bab 13.2 (Transaction Isolation), https://www.postgresql.org/docs/current/transaction-iso.html. Silberschatz, Korth, dan Sudarshan (2020), Database System Concepts, edisi ke-7, Bab 17-19.</p>
  </details>
</details>
<details>
<summary><h2>Bab 8: SERIALIZABLE dan Serializable Snapshot Isolation (SSI)</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas jaminan isolasi tertinggi agar eksekusi paralel setara dengan eksekusi berurutan satu per satu.</p>
  <details>
  <summary><h3>A. Definisi Conflict Serializability dan Eksekusi Setara Serial</h3></summary>
  <p><strong>Catatan:</strong> Memahami landasan matematis mengapa sebuah jadwal transaksi disebut serializable.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membangun graf presedensi sederhana untuk memeriksa apakah jadwal transaksi serializable.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Suatu jadwal paralel disebut <em>serializable</em> jika hasil akhirnya dan nilai yang dibaca sama dengan salah satu urutan eksekusi serial (<code>T1 -> T2</code> atau <code>T2 -> T1</code>).</li>
    <li>Graf presedensi (<em>precedence graph</em>) memiliki simpul transaksi dan sisi berarah untuk setiap konflik RW, WR, atau WW.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Syarat cukup <em>conflict serializability</em>: graf presedensi tidak memiliki siklus (asiklik / DAG).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Daftar seluruh pasangan operasi konflik pada item data yang sama. 2) Tarik panah dari transaksi lebih awal ke lebih akhir. 3) Jika terbentuk siklus (<code>T1 -> T2 -> T1</code>), jadwal tidak conflict serializable.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Terdapat jadwal dengan <code>R1(x), W2(x), R2(y), W1(y)</code>. Konflik <code>x</code> memberi panah <code>T1 -> T2</code>; konflik <code>y</code> memberi panah <code>T2 -> T1</code>. Terbentuk siklus panjang 2 sehingga jadwal tidak serializable. Latihan: Jika ada 3 transaksi membentuk <code>T1 -> T2 -> T3</code> tanpa panah balik, apakah jadwal conflict serializable? Jawaban: Ya, urutan serial setaranya adalah <code>T1, T2, T3</code>.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas serializability lintas shard terdistribusi (Buku 13-17).</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi dasar teori untuk 2PL ketat (Bab 12) dan SSI pada subbab berikutnya.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira eksekusi serializable berarti transaksi harus dijalankan satu per satu secara fisik.</p>
  <p><strong>Sumber:</strong> Silberschatz, Korth, dan Sudarshan (2020), Database System Concepts, edisi ke-7, Bab 17-19. Kleppmann, M. (2017), Designing Data-Intensive Applications, Bab 7 (Transactions).</p>
  </details>
  <details>
  <summary><h3>B. Prinsip Serializable Snapshot Isolation (SSI) di PostgreSQL</h3></summary>
  <p><strong>Catatan:</strong> Mengenal algoritma optimistik yang melacak ketergantungan baca-tulis tanpa memblokir pembaca.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan konsep SIRead lock dan deteksi pola struktur berbahaya pada SSI.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>SSI berjalan di atas MVCC Snapshot Isolation sehingga pembaca tidak memblokir penulis dan penulis tidak memblokir pembaca.</li>
    <li>PostgreSQL melacak konflik rw-antidependency menggunakan kunci predikat ringan (<code>SIRead</code>) dan membatalkan transaksi jika mendeteksi struktur siklus berbahaya (<em>dangerous structure</em>).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pola pemicu pembatalan: dua sisi <code>rw-antidependency</code> berurutan (<code>T1 -rw-> T2 -rw-> T3</code>) yang dapat menutup siklus.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Aktifkan <code>SERIALIZABLE</code> pada transaksi yang menjaga invarian lintas baris. 2) Siapkan penanganan retry untuk error <code>40001</code>. 3) Pantau metrik <code>SIReadLock</code> agar tidak memenuhi memori bersama.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada skenario kuota kelas maksimum 30 (isi awal 29), <code>T1</code> dan <code>T2</code> membaca rentang peserta (mendapat SIRead predicate lock). Saat keduanya menyisipkan baris berbeda lalu komit, SSI mendeteksi siklus <code>T1 -rw-> T2 -rw-> T1</code>; satu transaksi komit (total = 30) dan satu transaksi dibatalkan (<code>40001</code>). Latihan: Berapa peserta akhir yang sah setelah SSI bekerja? Jawaban: 30 peserta.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas konfigurasi parameter <code>max_pred_locks_per_transaction</code> di luar konteks dasar (Buku 10).</p>
  <h4>Keterkaitan</h4>
  <p>Mengatasi write skew dari Bab 7 dengan throughput lebih tinggi dibanding 2PL klasik (Bab 12).</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap kunci <code>SIRead</code> memblokir transaksi lain seperti kunci eksklusif <code>FOR UPDATE</code>.</p>
  <p><strong>Sumber:</strong> PostgreSQL Documentation (current / v17+), Bab 13.2 (Transaction Isolation), https://www.postgresql.org/docs/current/transaction-iso.html. Kleppmann, M. (2017), Designing Data-Intensive Applications, Bab 7 (Transactions).</p>
  </details>
  <details>
  <summary><h3>C. Trade-off SSI: Abort Rate, False Positive, dan Read-Only Deferrable</h3></summary>
  <p><strong>Catatan:</strong> Memahami biaya kegagalan serialisasi yang kadang bersifat konservatif (false positive).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menekan angka pembatalan transaksi SSI tanpa menurunkan jaminan kebenaran.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>SSI bisa membatalkan transaksi secara konservatif walau secara ketat tidak terjadi anomali, demi menghindari pelacakan graf siklus yang mahal.</li>
    <li>Transaksi <code>SERIALIZABLE READ ONLY DEFERRABLE</code> di PostgreSQL dapat berjalan tanpa risiko dibatalkan oleh error <code>40001</code> setelah menunggu snapshot aman.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Rasio abort: <code>abort_rate = (transaksi_error_40001 / total_transaksi) x 100%</code>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Ukur abort rate SSI pada beban puncak. 2) Pisahkan kueri panjang baca-saja ke mode <code>READ ONLY DEFERRABLE</code>. 3) Perkecil cakupan baca dan pastikan indeks tersedia agar granularitas SIRead lock halus.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dari 2.000 transaksi <code>SERIALIZABLE</code>, terjadi 40 error <code>40001</code>. Maka <code>abort_rate = (40 / 2.000) x 100% = 2,0%</code>. Jika indeks ditambahkan sehingga pemindaian tabel menyempit ke 1 halaman indeks dan abort turun menjadi 8 transaksi, abort rate baru = <code>0,4%</code> (turun 80%). Latihan: Jika transaksi gagal 3 kali berturut-turut, apa tindakan yang aman? Jawaban: Lakukan backoff eksponensial dan beri batas retry (mis. 5 kali) sebelum mengembalikan status gagal sementara.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas tuning perangkat keras disk untuk WAL (Bab 16).</p>
  <h4>Keterkaitan</h4>
  <p>Berkaitan erat dengan desain pola retry aplikasi pada Bab 14.</p>
  <h4>Kesalahan umum</h4>
  <p>Membiarkan transaksi <code>SERIALIZABLE</code> melakukan sequential scan penuh sehingga memicu terlalu banyak konflik predikat.</p>
  <p><strong>Sumber:</strong> PostgreSQL Documentation (current / v17+), Bab 13.2 (Transaction Isolation), https://www.postgresql.org/docs/current/transaction-iso.html.</p>
  </details>
  <details>
  <summary><h3>D. Perbandingan Eksekusi Serial vs 2PL vs SSI</h3></summary>
  <p><strong>Catatan:</strong> Memilih pendekatan serializability yang tepat sesuai karakter beban kerja.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membandingkan kelebihan dan kekurangan eksekusi serial tunggal, 2PL, dan SSI.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Eksekusi serial (satu thread) tidak memiliki overhead konflik namun terbatas pada satu inti CPU.</li>
    <li><em>Two-Phase Locking</em> (2PL) bersifat pesimistik: memblokir lebih awal, bebas false positive write skew, tetapi rentan deadlock.</li>
    <li>SSI bersifat optimistik: tinggi konkurensi baca, bebas deadlock dari pembaca, tetapi butuh retry pada kontensi tulis tinggi.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Aturan praktis: jika kontensi tulis > 20-30% transaksi pada baris yang sama, strategi pesimistik (2PL / <code>FOR UPDATE</code>) sering lebih efisien daripada SSI karena lebih sedikit retry.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Profilkan rasio baca:tulis dan tingkat konflik baris. 2) Pilih SSI untuk dominasi baca dengan konflik jarang. 3) Pilih penguncian eksplisit untuk baris panas (hot row) seperti saldo kas besar.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sistem tiket konser dengan 10.000 pembeli memperebutkan 100 baris kursi panas memiliki kontensi sangat tinggi; SSI akan memicu badai error <code>40001</code>. Dengan penguncian pesimistik berurut atau pembaruan atomik, retry turun drastis. Latihan: Untuk aplikasi dengan 95% baca dan konflik tulis hanya 1%, pendekatan mana yang lebih disarankan? Jawaban: SSI.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas konsensus Raft/Paxos pada basis data terdistribusi (Buku 13-17).</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi jembatan langsung ke MVCC (Bab 9), penguncian (Bab 10-12), dan perbandingan optimistik vs pesimistik (Bab 14).</p>
  <h4>Kesalahan umum</h4>
  <p>Menyamaratakan SSI selalu lebih cepat daripada 2PL pada setiap jenis beban kerja.</p>
  <p><strong>Sumber:</strong> Kleppmann, M. (2017), Designing Data-Intensive Applications, Bab 7 (Transactions). Silberschatz, Korth, dan Sudarshan (2020), Database System Concepts, edisi ke-7, Bab 17-19.</p>
  </details>
  <details>
  <summary><h3>E. Pola Kode Aman Retry untuk Transaksi SERIALIZABLE</h3></summary>
  <p><strong>Catatan:</strong> Merancang pembungkus transaksi yang tahan error <code>40001</code> dan efek samping ganda.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menulis helper transaksi retry yang idempoten dan bebas efek samping eksternal.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Hanya ulang transaksi bila kode galat merupakan galat konkurensi sementara (<code>40001</code> serialization failure atau <code>40P01</code> deadlock).</li>
    <li>Jangan menaruh panggilan HTTP eksternal (seperti API pembayaran atau email) di dalam loop transaksi yang bisa diulang.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pola retry: <code>for attempt in range(max_retry): try: run_tx(); break; except (40001, 40P01): sleep_with_jitter(attempt)</code>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Isolasi seluruh efek samping eksternal ke luar blok transaksi (atau ke tabel outbox). 2) Pastikan fungsi <code>run_tx</code> murni memodifikasi basis data. 3) Berikan jitter acak pada jeda agar transaksi tidak bertabrakan ulang serentak.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dengan <code>max_retry = 5</code> dan jeda dasar 20 ms eksponensial (20, 40, 80, 160 ms), total waktu tunggu maksimum sebelum percobaan ke-5 tanpa jitter adalah <code>20 + 40 + 80 + 160 = 300</code> ms. Latihan: Mengapa panggilan kirim email tidak boleh berada di dalam blok retry transaksi? Jawaban: Karena setiap kali transaksi dibatalkan lalu diulang, email berisiko terkirim berkali-kali ke pengguna.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas implementasi message broker eksternal (Buku 17).</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi prasyarat bagi studi kasus perbankan dan outbox pada Bab 17 dan Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Menangkap seluruh exception secara umum lalu me-retry error logika seperti pelanggaran <code>UNIQUE</code> atau <code>CHECK</code>.</p>
  <p><strong>Sumber:</strong> PostgreSQL Documentation (current / v17+), Bab 13.2 (Transaction Isolation), https://www.postgresql.org/docs/current/transaction-iso.html. Kleppmann, M. (2017), Designing Data-Intensive Applications, Bab 7 (Transactions).</p>
  </details>
</details>
<details>
<summary><h2>Bab 9: MVCC (Multi-Version Concurrency Control): Tuple, Snapshot, dan VACUUM</h2></summary>
<p><strong>Catatan:</strong> Bab ini menjelaskan cara RDBMS modern menyimpan banyak versi baris agar pembaca dan penulis tidak saling memblokir.</p>
  <details>
  <summary><h3>A. Arsitektur Multi-Versi: Pembaca Tidak Memblokir Penulis</h3></summary>
  <p><strong>Catatan:</strong> Memahami keunggulan utama MVCC dibanding penguncian baca klasik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan mengapa kueri <code>SELECT</code> biasa tetap berjalan lancar saat transaksi lain sedang menjalankan <code>UPDATE</code>.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pada MVCC, <code>UPDATE</code> tidak menimpa data di tempat melainkan membuat versi baris baru.</li>
    <li>Pembaca melihat versi yang sah menurut snapshot-nya sementara penulis bekerja pada versi terbaru.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Prinsip inti MVCC: setiap operasi baca mengakses potret historis konsisten sehingga konflik baca-tulis tidak memicu tunggu kunci.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Pisahkan beban baca analitik dari mutasi singkat. 2) Hindari menganggap <code>SELECT</code> biasa menahan transaksi <code>UPDATE</code>. 3) Gunakan penguncian eksplisit (Bab 10) hanya bila aplikasi membutuhkan koordinasi tulis.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada tabel saldo dengan 50 kueri baca/detik dan 10 kueri <code>UPDATE</code>/detik, model MVCC mengizinkan seluruh 50 pembaca langsung mengembalikan hasil tanpa menunggu 10 penulis menyelesaikan komit. Latihan: Apakah <code>UPDATE</code> pada dua transaksi berbeda yang menyentuh baris yang sama saling memblokir di MVCC? Jawaban: Ya, konflik tulis-tulis tetap diserialisasi dengan kunci baris.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas penguncian OS atau page cache memori (Buku 10-12).</p>
  <h4>Keterkaitan</h4>
  <p>Menjelaskan fondasi fisik di balik Snapshot Isolation (Bab 7) dan SSI (Bab 8).</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan MVCC menghapus kebutuhan kunci baris untuk operasi tulis konkuren.</p>
  <p><strong>Sumber:</strong> PostgreSQL Documentation (current / v17+), Bab 13 (Concurrency Control), https://www.postgresql.org/docs/current/mvcc.html. Kleppmann, M. (2017), Designing Data-Intensive Applications, Bab 7 (Transactions).</p>
  </details>
  <details>
  <summary><h3>B. Metadata Tuple PostgreSQL: xmin, xmax, dan Visibilitas Snapshot</h3></summary>
  <p><strong>Catatan:</strong> Mengenal kolom sistem yang menentukan apakah sebuah versi baris terlihat oleh transaksi saat ini.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengevaluasi apakah sebuah tuple terlihat berdasarkan <code>xmin</code>, <code>xmax</code>, dan daftar transaksi aktif.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li><code>xmin</code> menyimpan ID transaksi (<code>xid</code>) yang menyisipkan atau menciptakan versi baris.</li>
    <li><code>xmax</code> menyimpan ID transaksi yang menghapus atau menggantikan versi baris (bernilai 0 jika belum dihapus).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Syarat visibilitas ringkas: <code>xmin</code> sudah komit sebelum snapshot transaksi saat ini, dan <code>xmax</code> bernilai 0 atau belum komit menurut snapshot tersebut.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Bandingkan <code>xmin</code> dengan batas bawah snapshot. 2) Periksa status komit <code>xmin</code> pada log transaksi (CLOG). 3) Pastikan <code>xmax</code> belum aktif/komit pada snapshot yang sama.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Baris memiliki <code>xmin = 100</code> (committed) dan <code>xmax = 105</code> (committed). Transaksi dengan snapshot pada titik <code>102</code> masih melihat baris tersebut karena <code>100 <= 102 < 105</code>. Transaksi baru pada titik <code>106</code> tidak lagi melihatnya. Latihan: Jika <code>xmax = 105</code> akhirnya dibatalkan (aborted), apakah transaksi pada titik <code>106</code> melihat baris itu? Jawaban: Ya, baris tetap aktif.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pembungkusan 32-bit XID secara mendalam selain konsep dasar di subbab E.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan teori snapshot (Bab 7) dengan kenyataan fisik penyimpanan halaman tabel.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira <code>DELETE</code> langsung menghapus byte baris dari disk seketika saat pernyataan selesai.</p>
  <p><strong>Sumber:</strong> PostgreSQL Documentation (current / v17+), Bab 13 (Concurrency Control), https://www.postgresql.org/docs/current/mvcc.html.</p>
  </details>
  <details>
  <summary><h3>C. Perbandingan MVCC Out-of-Place (PostgreSQL) vs Undo Log (InnoDB)</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan dua desain penyimpanan versi lama yang paling banyak dipakai di industri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan konsekuensi kinerja dan bloat antara PostgreSQL dan MySQL InnoDB.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>PostgreSQL menyimpan versi baru langsung di heap tabel (append-only/out-of-place) sehingga memunculkan <em>dead tuple</em> yang harus dibersihkan <code>VACUUM</code>.</li>
    <li>MySQL InnoDB memperbarui baris di tempat (clustered index) dan memindahkan versi lama ke <em>undo log</em> rollback segment.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Trade-off: PostgreSQL membuat <code>ROLLBACK</code> sangat cepat (tanpa menyalin balik baris), tetapi indeks sekunder perlu diperbarui pada <code>UPDATE</code> non-HOT; InnoDB menjaga heap tetap padat tetapi <code>ROLLBACK</code> besar lebih lambat karena harus memutar ulang undo log.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Evaluasi rasio <code>UPDATE</code> pada beban kerja. 2) Di PostgreSQL, pantau bloat tabel dan <code>autovacuum</code>. 3) Di InnoDB, pantau ukuran <em>history list length</em> dan undo tablespace.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sebuah tabel 1.000.000 baris menerima 500.000 <code>UPDATE</code> per jam. Di PostgreSQL tanpa <code>VACUUM</code> tepat waktu, jumlah tuple fisik membengkak menjadi 1.500.000 (500.000 dead tuple atau 33,3% dari total ruang fisik; meningkat 50% dari ukuran awal). Di InnoDB, versi lama masuk ke undo segment hingga tidak ada snapshot lama yang membutuhkannya. Latihan: Mengapa <code>ROLLBACK</code> transaksi besar lebih cepat di PostgreSQL? Jawaban: Karena baris lama masih berada utuh di heap dan tidak perlu ditulis ulang dari undo log.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas penyetelan buffer pool atau parameter disk (Buku 10-12).</p>
  <h4>Keterkaitan</h4>
  <p>Berkaitan langsung dengan undo log pemulihan crash pada Bab 15.</p>
  <h4>Kesalahan umum</h4>
  <p>Menerapkan strategi pemeliharaan tabel PostgreSQL secara membabi buta pada MySQL InnoDB atau sebaliknya.</p>
  <p><strong>Sumber:</strong> PostgreSQL Documentation (current / v17+), Bab 13 (Concurrency Control), https://www.postgresql.org/docs/current/mvcc.html. Kleppmann, M. (2017), Designing Data-Intensive Applications, Bab 7 (Transactions).</p>
  </details>
  <details>
  <summary><h3>D. Dead Tuple, Table Bloat, dan Peran Autovacuum</h3></summary>
  <p><strong>Catatan:</strong> Memahami dampak transaksi panjang terhadap pembersihan ruang disk.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengidentifikasi penyebab bloat tabel dan memitigasinya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li><code>VACUUM</code> hanya dapat menghapus dead tuple yang sudah tidak terlihat oleh transaksi aktif mana pun.</li>
    <li>Satu transaksi <code>idle in transaction</code> yang dibiarkan terbuka menahan batas pembersihan seluruh basis data.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Rumus estimasi bloat sederhana: <code>rasio_dead = (dead_tuples / (live_tuples + dead_tuples)) x 100%</code>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Pantau statistik <code>n_dead_tup</code> dan <code>idle in transaction</code> secara berkala. 2) Setel <code>idle_in_transaction_session_timeout</code> agar koneksi macet otomatis terputus. 3) Pastikan <code>autovacuum</code> tidak tertinggal pada tabel ber-churn tinggi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Tabel keranjang belanja memiliki 200.000 live tuple dan 300.000 dead tuple akibat pembaruan status berulang. Maka <code>rasio_dead = (300.000 / 500.000) x 100% = 60%</code>. Ruang kosong ini memperlambat sequential scan dan meningkatkan beban cache. Latihan: Apakah menjalankan <code>VACUUM</code> biasa langsung mengecilkan ukuran berkas disk ke sistem operasi? Jawaban: Tidak, <code>VACUUM</code> menandai ruang untuk dipakai ulang internal oleh PostgreSQL.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pemeliharaan <code>VACUUM FULL</code> lanjutan atau partitioning skala besar (Buku 10-12).</p>
  <h4>Keterkaitan</h4>
  <p>Mengingatkan risiko transaksi <code>REPEATABLE READ</code> yang terlalu lama dari Bab 7.</p>
  <h4>Kesalahan umum</h4>
  <p>Mematikan <code>autovacuum</code> di produksi dengan alasan ingin menghemat CPU sementara bloat terus membengkak.</p>
  <p><strong>Sumber:</strong> PostgreSQL Documentation (current / v17+), Bab 13 (Concurrency Control), https://www.postgresql.org/docs/current/mvcc.html.</p>
  </details>
  <details>
  <summary><h3>E. Transaction ID Wraparound dan Pemeliharaan Jangka Panjang</h3></summary>
  <p><strong>Catatan:</strong> Memahami risiko kehabisan ruang penomoran ID transaksi 32-bit pada PostgreSQL.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan konsep wraparound dan peran <code>VACUUM FREEZE</code>.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>PostgreSQL memakai XID 32-bit (~4,2 miliar ID) dengan aritmatika modulo melingkar (~2,1 miliar transaksi ke masa depan dan ~2,1 miliar ke masa lalu).</li>
    <li>Jika tuple tua tidak di-<em>freeze</em>, ID transaksi lama bisa tampak seolah berasal dari masa depan sehingga data tiba-tiba hilang dari snapshot.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Batas operasional: PostgreSQL secara otomatis menolak penulisan baru ketika mendekati batas aman wraparound demi mencegah kehilangan data.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Pantau usia XID tertinggi (<code>age(datfrozenxid)</code>). 2) Pastikan <code>autovacuum</code> berjalan lancar pada tabel besar dan jarang diubah. 3) Tutup transaksi panjang agar freezing tidak terhambat.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Basis data melayani 1.000 transaksi tulis/detik atau <code>86.400.000</code> transaksi/hari. Jarak aman 2 miliar transaksi akan tercapai dalam sekitar <code>2.000.000.000 / 86.400.000 ≈ 23,1</code> hari jika tidak ada freezing. Latihan: Apa tindakan preventif utama agar server tidak sampai berhenti menerima perintah tulis? Jawaban: Menjaga <code>autovacuum</code> aktif dan memantau usia <code>datfrozenxid</code>.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas arsitektur replikasi logis berbasis WAL (Buku 13-17).</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi pemahaman penuh siklus hidup MVCC sebelum masuk ke penguncian eksplisit di Bab 10.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan peringatan wraparound pada log PostgreSQL hingga basis data masuk mode read-only darurat.</p>
  <p><strong>Sumber:</strong> PostgreSQL Documentation (current / v17+), Bab 13 (Concurrency Control), https://www.postgresql.org/docs/current/mvcc.html.</p>
  </details>
</details>
<details>
<summary><h2>Bab 10: Penguncian Eksplisit (FOR UPDATE, FOR SHARE, NOWAIT, SKIP LOCKED)</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan cara aplikasi meminta kunci baris secara sadar untuk mengoordinasikan akses konkuren.</p>
  <details>
  <summary><h3>A. SELECT ... FOR UPDATE untuk Pola Read-Modify-Write</h3></summary>
  <p><strong>Catatan:</strong> Mengunci baris secara eksklusif sejak awal pembacaan agar transaksi lain tidak memodifikasinya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menggunakan <code>FOR UPDATE</code> dengan benar pada skenario pembaruan saldo atau stok.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li><code>SELECT ... FOR UPDATE</code> mengambil kunci eksklusif baris yang dibaca hingga transaksi <code>COMMIT</code> atau <code>ROLLBACK</code>.</li>
    <li>Transaksi lain yang mencoba <code>UPDATE</code>, <code>DELETE</code>, atau <code>FOR UPDATE</code> pada baris sama harus menunggu.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pola: <code>BEGIN; SELECT saldo FROM akun WHERE id = 1 FOR UPDATE; UPDATE akun SET saldo = saldo - 100 WHERE id = 1; COMMIT;</code>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Selalu bungkus <code>FOR UPDATE</code> dalam transaksi eksplisit. 2) Urutkan ID baris yang dikunci (mis. <code>ORDER BY id</code>) untuk mencegah deadlock. 3) Minimalkan logika aplikasi di antara <code>SELECT</code> dan <code>COMMIT</code>.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dua transfer masing-masing Rp200.000 membaca akun A (saldo Rp300.000) dengan <code>FOR UPDATE</code>. Transfer ke-1 mendapat kunci, mengecek saldo cukup, lalu mengurangi menjadi Rp100.000 dan komit. Transfer ke-2 baru membaca saldo Rp100.000, mendeteksi tidak cukup, lalu membatalkan. Latihan: Apa yang terjadi bila <code>FOR UPDATE</code> dijalankan dalam mode autocommit? Jawaban: Kunci dilepas seketika setelah <code>SELECT</code> selesai sehingga tidak melindungi pernyataan berikutnya.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas penguncian gap khusus InnoDB (Bab 11).</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi alternatif pesimistik terhadap retry SSI di Bab 8.</p>
  <h4>Kesalahan umum</h4>
  <p>Melakukan panggilan API lambat saat sedang memegang kunci <code>FOR UPDATE</code> sehingga memblokir seluruh antrean.</p>
  <p><strong>Sumber:</strong> PostgreSQL Documentation (current / v17+), Bab 13 (Concurrency Control), https://www.postgresql.org/docs/current/mvcc.html. MySQL 8.4 Reference Manual, Bagian 17.7.3 (Locks Set by Different SQL Statements in InnoDB), https://dev.mysql.com/doc/refman/8.4/en/innodb-locks-set.html.</p>
  </details>
  <details>
  <summary><h3>B. SELECT ... FOR SHARE dan Kunci Bersama (Shared Lock)</h3></summary>
  <p><strong>Catatan:</strong> Melindungi baris referensi agar tidak diubah atau dihapus selama transaksi lain membutuhkannya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan kapan memakai <code>FOR SHARE</code> dibanding <code>FOR UPDATE</code>.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Banyak transaksi boleh memegang kunci <code>FOR SHARE</code> pada baris yang sama secara bersamaan.</li>
    <li>Kunci ini memblokir <code>UPDATE</code>/<code>DELETE</code>/<code>FOR UPDATE</code> oleh transaksi lain hingga seluruh pemegang <code>FOR SHARE</code> selesai.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Aturan kompatibilitas: <code>SHARE + SHARE = Boleh</code>; <code>SHARE + UPDATE = Tunggu</code>; <code>UPDATE + UPDATE = Tunggu</code>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Gunakan <code>FOR SHARE</code> ketika transaksi hanya membaca baris induk (mis. aturan promo atau status akun) dan tidak mengubahnya. 2) Pastikan transaksi lain yang ingin menonaktifkan baris induk memakai <code>UPDATE</code> atau <code>FOR UPDATE</code>.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 5 transaksi checkout secara serentak membaca kupon promo id=10 dengan <code>FOR SHARE</code>; kelimanya langsung jalan paralel tanpa menunggu satu sama lain. Pada saat bersamaan, admin mencoba menonaktifkan kupon tersebut; admin menunggu hingga 5 checkout selesai. Latihan: Berapa banyak transaksi <code>FOR SHARE</code> yang bisa aktif bersamaan pada baris yang sama? Jawaban: Banyak transaksi sekaligus tanpa saling memblokir.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas foreign key internal trigger (Buku 02 dan Buku 06).</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi matriks kompatibilitas kunci baris sebelum masuk ke mode <code>FOR NO KEY UPDATE</code>.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai <code>FOR UPDATE</code> untuk baris referensi yang tidak pernah diubah sehingga menurunkan konkurensi.</p>
  <p><strong>Sumber:</strong> PostgreSQL Documentation (current / v17+), Bab 13 (Concurrency Control), https://www.postgresql.org/docs/current/mvcc.html. MySQL 8.4 Reference Manual, Bagian 17.7.3 (Locks Set by Different SQL Statements in InnoDB), https://dev.mysql.com/doc/refman/8.4/en/innodb-locks-set.html.</p>
  </details>
  <details>
  <summary><h3>C. Opsi NOWAIT: Gagal Cepat Saat Baris Sedang Terkunci</h3></summary>
  <p><strong>Catatan:</strong> Mencegah antrean koneksi menumpuk saat kunci baris tidak tersedia.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan <code>NOWAIT</code> untuk menjaga latensi API tetap terkendali.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Tanpa <code>NOWAIT</code>, transaksi menunggu hingga kunci dilepas atau <code>lock_timeout</code> habis.</li>
    <li>Dengan <code>NOWAIT</code>, RDBMS langsung mengembalikan error jika baris target sudah dikunci transaksi lain.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Sintaks: <code>SELECT * FROM kursi WHERE id = 42 FOR UPDATE NOWAIT;</code>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Gunakan <code>NOWAIT</code> pada fitur interaktif yang lebih baik langsung memberi tahu pengguna bahwa item sedang diproses orang lain. 2) Tangkap error lock not available (PostgreSQL <code>55P03</code>) di aplikasi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada pemesanan kursi bioskop, 20 pengguna mengklik kursi C5 di milidetik yang sama. Pengguna ke-1 mengunci baris C5; 19 pengguna lain dengan <code>NOWAIT</code> langsung menerima pesan "Kursi sedang dipilih" dalam < 5 ms tanpa memenuhi connection pool. Latihan: Bagaimana kondisi pool koneksi jika tanpa <code>NOWAIT</code> dan pengguna ke-1 menahan kunci 30 detik? Jawaban: 19 koneksi tertahan selama 30 detik sehingga berisiko melumpuhkan layanan.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas konfigurasi pooler seperti PgBouncer (Buku 10-12).</p>
  <h4>Keterkaitan</h4>
  <p>Berpasangan dengan opsi <code>SKIP LOCKED</code> pada subbab berikutnya.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan <code>NOWAIT</code> pada proses background kritis tanpa memberi mekanisme retry atau antrean ulang.</p>
  <p><strong>Sumber:</strong> PostgreSQL Documentation (current / v17+), Bab 13 (Concurrency Control), https://www.postgresql.org/docs/current/mvcc.html. MySQL 8.4 Reference Manual, Bagian 17.7.3 (Locks Set by Different SQL Statements in InnoDB), https://dev.mysql.com/doc/refman/8.4/en/innodb-locks-set.html.</p>
  </details>
  <details>
  <summary><h3>D. Opsi SKIP LOCKED untuk Antrean Pekerjaan (Job Queue) di RDBMS</h3></summary>
  <p><strong>Catatan:</strong> Membangun mekanisme worker paralel yang aman tanpa memproses pekerjaan yang sama dua kali.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menulis kueri pengambilan tugas antrean konkuren dengan <code>SKIP LOCKED</code>.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li><code>SKIP LOCKED</code> memerintahkan RDBMS melewati baris yang sudah dikunci transaksi lain dan mengambil baris berikutnya yang bebas.</li>
    <li>Ideal untuk pola tabel antrean (mis. pengiriman notifikasi, outbox worker) dengan beberapa proses worker paralel.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pola: <code>SELECT id FROM jobs WHERE status = 'pending' ORDER BY created_at LIMIT 1 FOR UPDATE SKIP LOCKED;</code>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Ambil 1 atau N baris pending memakai <code>FOR UPDATE SKIP LOCKED</code>. 2) Ubah status menjadi <code>processing</code> dan komit. 3) Gunakan indeks parsial pada <code>status = 'pending'</code> agar pemindaian tetap cepat.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Tersedia 10 pekerjaan pending dan 3 worker mengambil masing-masing 1 baris secara serentak. Worker A mengunci job #1, Worker B melewati #1 dan mengunci #2, Worker C melewati #1-#2 dan mengunci #3. Waktu tunggu antar worker = 0 ms dan duplikasi pemrosesan = 0. Latihan: Mengapa <code>SKIP LOCKED</code> tidak cocok untuk laporan keuangan yang butuh total akurat? Jawaban: Karena baris yang sedang terkunci dilewati sehingga hasil agregasi tidak lengkap.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas message broker khusus seperti Kafka atau RabbitMQ (Buku 17).</p>
  <h4>Keterkaitan</h4>
  <p>Digunakan kembali pada implementasi Outbox Pattern di Bab 17.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai <code>SKIP LOCKED</code> pada kueri verifikasi saldo atau penghitungan total persediaan.</p>
  <p><strong>Sumber:</strong> PostgreSQL Documentation (current / v17+), Bab 13 (Concurrency Control), https://www.postgresql.org/docs/current/mvcc.html. MySQL 8.4 Reference Manual, Bagian 17.7.3 (Locks Set by Different SQL Statements in InnoDB), https://dev.mysql.com/doc/refman/8.4/en/innodb-locks-set.html.</p>
  </details>
  <details>
  <summary><h3>E. Lock Timeout, Statement Timeout, dan Keseimbangan Ketersediaan</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan pagar pengaman waktu tunggu agar satu transaksi macet tidak menjatuhkan sistem.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan fungsi <code>lock_timeout</code> dan <code>statement_timeout</code>.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li><code>lock_timeout</code> membatasi berapa lama pernyataan boleh menunggu kunci sebelum dibatalkan.</li>
    <li><code>statement_timeout</code> membatasi total durasi eksekusi pernyataan SQL termasuk pembacaan disk dan komputasi.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Prinsip: <code>lock_timeout</code> harus lebih kecil daripada timeout HTTP/gateway aplikasi agar koneksi dibersihkan sebelum klien memutus sambungan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Tetapkan default global yang aman di level database/user. 2) Untuk migrasi atau kueri analitik tertentu, setel ulang per sesi secara lokal. 3) Catat setiap error timeout ke log pemantauan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Gateway API memiliki batas 5 detik. Jika transaksi disetel <code>lock_timeout = '1500ms'</code> dan <code>statement_timeout = '3000ms'</code>, server masih memiliki margin 2 detik untuk rollback dan mengirim respons galat yang rapi. Latihan: Jika sebuah kueri membutuhkan 4 detik murni untuk sorting tanpa menunggu kunci, parameter mana yang menghentikannya? Jawaban: <code>statement_timeout</code>.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas timeout jaringan TCP/load balancer (Buku 10-12).</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi strategi pencegahan dampak deadlock pada Bab 13.</p>
  <h4>Kesalahan umum</h4>
  <p>Membiarkan <code>lock_timeout = 0</code> (tak terbatas) di produksi sehingga antrean kueri menumpuk hingga server kehabisan koneksi.</p>
  <p><strong>Sumber:</strong> PostgreSQL Documentation (current / v17+), Bab 13 (Concurrency Control), https://www.postgresql.org/docs/current/mvcc.html.</p>
  </details>
</details>
<details>
<summary><h2>Bab 11: Penguncian InnoDB: Record, Gap, Next-Key, dan Intention Locks</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas mekanisme penguncian spesifik pada mesin penyimpanan MySQL InnoDB yang membedakannya dari PostgreSQL.</p>
  <details>
  <summary><h3>A. Record Lock pada Indeks Clustered dan Sekunder</h3></summary>
  <p><strong>Catatan:</strong> Memahami bahwa kunci baris InnoDB sebenarnya menempel pada entri indeks.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu melacak baris mana yang terkunci ketika kueri memakai indeks vs pemindaian tabel.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>InnoDB mengunci entri indeks (<em>index record</em>), bukan slot halaman heap seperti PostgreSQL.</li>
    <li>Jika tabel tidak memiliki indeks yang dipakai klausa <code>WHERE</code>, InnoDB memindai clustered index dan bisa mengunci jauh lebih banyak baris.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Aturan: kueri pencarian kesetaraan pada <code>UNIQUE</code>/<code>PRIMARY KEY</code> yang ada datanya hanya memasang record lock tunggal pada <code>REPEATABLE READ</code>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Periksa rencana eksekusi (Buku 03) sebelum memakai <code>FOR UPDATE</code> di InnoDB. 2) Pastikan kolom di klausa <code>WHERE</code> terindeks untuk menghindari penguncian berlebihan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Tabel memiliki 100.000 baris. Kueri <code>SELECT * FROM users WHERE id = 500 FOR UPDATE</code> mengunci 1 record indeks saja. Sebaliknya, <code>WHERE email_tanpa_indeks = 'a@b.id' FOR UPDATE</code> memindai dan mengunci hingga 100.000 entri indeks. Latihan: Mengapa ketiadaan indeks di InnoDB dapat membuat transaksi lain ikut terblokir? Jawaban: Karena InnoDB mengunci semua record yang dipindai selama pencarian.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas struktur fisik B-Tree secara rinci (Buku 03).</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi prasyarat memahami gap lock dan next-key lock di subbab berikutnya.</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis <code>UPDATE ... WHERE kolom_tanpa_indeks = ...</code> di transaksi besar pada tabel sibuk.</p>
  <p><strong>Sumber:</strong> MySQL 8.4 Reference Manual, Bagian 17.7.3 (Locks Set by Different SQL Statements in InnoDB), https://dev.mysql.com/doc/refman/8.4/en/innodb-locks-set.html. MySQL 8.4 Reference Manual, Bagian 17.7.1 (InnoDB Locking), https://dev.mysql.com/doc/refman/8.4/en/innodb-locking.html.</p>
  </details>
  <details>
  <summary><h3>B. Gap Lock: Mengunci Celah Antar Nilai Indeks</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mekanisme MySQL InnoDB mencegah phantom insert di antara nilai indeks yang ada.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan rentang celah indeks yang terkunci oleh gap lock.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li><em>Gap lock</em> mengunci celah (interval terbuka) di antara dua entri indeks, atau sebelum entri pertama/sesudah entri terakhir.</li>
    <li>Gap lock hanya mencegah transaksi lain menyisipkan baris baru ke dalam celah tersebut; dua transaksi boleh memegang gap lock pada celah yang sama sekaligus.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Notasi interval: jika indeks berisi <code>{10, 20, 30}</code>, celah yang ada adalah <code>(-inf, 10)</code>, <code>(10, 20)</code>, <code>(20, 30)</code>, dan <code>(30, +inf)</code>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Gambar nilai indeks yang berdekatan di sekitar predikat <code>WHERE</code>. 2) Identifikasi apakah kueri berjalan di <code>REPEATABLE READ</code>. 3) Hati-hati terhadap deadlock saat dua transaksi sama-sama memegang gap lock lalu keduanya mencoba <code>INSERT</code>.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Tabel berisi id <code>{10, 20, 30}</code>. Transaksi <code>T1</code> menjalankan <code>SELECT * FROM t WHERE id = 15 FOR UPDATE</code> (data tidak ada). Di <code>REPEATABLE READ</code>, InnoDB memasang gap lock pada interval <code>(10, 20)</code> sehingga <code>T2</code> yang mencoba <code>INSERT id = 12</code> harus menunggu. Latihan: Apakah <code>T2</code> yang mencoba <code>INSERT id = 25</code> terblokir? Jawaban: Tidak, karena 25 berada di celah <code>(20, 30)</code>.</p>
  <h4>Batas Cakupan</h4>
  <p>Gap lock tidak aktif untuk pembacaan kesetaraan pada indeks unik saat baris ditemukan, dan dinonaktifkan pada <code>READ COMMITTED</code>.</p>
  <h4>Keterkaitan</h4>
  <p>Menjelaskan bagaimana InnoDB memenuhi pencegahan phantom di <code>REPEATABLE READ</code> (Bab 7).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira gap lock saling memblokir antara dua pembaca <code>SELECT ... FOR UPDATE</code> pada celah yang sama.</p>
  <p><strong>Sumber:</strong> MySQL 8.4 Reference Manual, Bagian 17.7.1 (InnoDB Locking), https://dev.mysql.com/doc/refman/8.4/en/innodb-locking.html. MySQL 8.4 Reference Manual, Bagian 17.7.3 (Locks Set by Different SQL Statements in InnoDB), https://dev.mysql.com/doc/refman/8.4/en/innodb-locks-set.html.</p>
  </details>
  <details>
  <summary><h3>C. Next-Key Lock: Gabungan Record Lock dan Gap Lock</h3></summary>
  <p><strong>Catatan:</strong> Memahami kunci default pada pemindaian indeks di <code>REPEATABLE READ</code> InnoDB.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menuliskan interval setengah terbuka yang dilindungi next-key lock.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li><em>Next-key lock</em> = record lock pada sebuah entri indeks ditambah gap lock pada celah tepat sebelum entri tersebut.</li>
    <li>Mewakili interval setengah terbuka <code>(a, b]</code> (tidak termasuk a, termasuk b).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Contoh himpunan indeks <code>{10, 11, 13, 20}</code>: next-key lock meliputi <code>(-inf, 10]</code>, <code>(10, 11]</code>, <code>(11, 13]</code>, <code>(13, 20]</code>, dan <code>(20, +inf)</code>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Urutkan entri indeks yang tersentuh pemindaian. 2) Tetapkan kunci record dan gap sebelumnya. 3) Verifikasi dengan tabel sistem <code>performance_schema.data_locks</code>.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Indeks berisi <code>{10, 20, 30}</code>. Kueri <code>SELECT * FROM t WHERE k > 15 AND k <= 25 FOR UPDATE</code> pada indeks non-unik mengunci next-key <code>(10, 20]</code> dan <code>(20, 30]</code>. Maka penyisipan nilai 18, 20, 25, maupun 29 sama-sama diblokir. Latihan: Apakah penyisipan nilai 35 diizinkan? Jawaban: Ya, karena berada di luar interval <code>(20, 30]</code>.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas optimasi kunci <code>READ COMMITTED</code> secara menyeluruh selain perbandingannya.</p>
  <h4>Keterkaitan</h4>
  <p>Mengungkap penyebab utama deadlock tak terduga di MySQL InnoDB pada Bab 13.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengasumsikan kueri <code>WHERE k <= 25</code> hanya mengunci baris dengan nilai persis 25.</p>
  <p><strong>Sumber:</strong> MySQL 8.4 Reference Manual, Bagian 17.7.1 (InnoDB Locking), https://dev.mysql.com/doc/refman/8.4/en/innodb-locking.html. MySQL 8.4 Reference Manual, Bagian 17.7.3 (Locks Set by Different SQL Statements in InnoDB), https://dev.mysql.com/doc/refman/8.4/en/innodb-locks-set.html.</p>
  </details>
  <details>
  <summary><h3>D. Insert Intention Lock dan Potensi Deadlock Saat INSERT Paralel</h3></summary>
  <p><strong>Catatan:</strong> Mengenal kunci khusus saat dua transaksi menyisipkan baris berbeda ke dalam gap yang sama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan perilaku insert intention lock terhadap gap lock.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li><em>Insert intention lock</em> adalah jenis gap lock yang dipasang oleh <code>INSERT</code> tepat sebelum baris dimasukkan.</li>
    <li>Dua transaksi <code>INSERT</code> ke nilai berbeda di celah yang sama tidak saling memblokir, kecuali ada transaksi yang terlebih dahulu memegang gap lock.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Aturan konflik: <code>Gap Lock</code> memblokir <code>Insert Intention Lock</code>; <code>Insert Intention + Insert Intention</code> di kunci berbeda tidak konflik.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Periksa apakah terdapat kueri cek-lalu-sisip (<code>SELECT ... FOR UPDATE</code> diikuti <code>INSERT</code>) pada indeks yang sama. 2) Gunakan <code>INSERT ... ON DUPLICATE KEY UPDATE</code> atau constraint unik bila memungkinkan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: <code>T1</code> dan <code>T2</code> sama-sama menjalankan <code>SELECT id FROM t WHERE id = 15 FOR UPDATE</code> (baris tidak ada, keduanya mendapat gap lock <code>(10, 20)</code>). Lalu keduanya menjalankan <code>INSERT id = 15</code>. <code>T1</code> menunggu gap lock <code>T2</code>, dan <code>T2</code> menunggu gap lock <code>T1</code> -> deadlock! Latihan: Mengapa kedua <code>SELECT</code> awalnya bisa sama-sama berhasil tanpa menunggu? Jawaban: Karena gap lock bersifat kompatibel satu sama lain.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas strategi sharding ID (Buku 13-17).</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi salah satu skenario klasik pada diagnosis deadlock Bab 13.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai pola cek keberadaan baris dengan <code>FOR UPDATE</code> sebelum <code>INSERT</code> pada beban tinggi tanpa menangani deadlock.</p>
  <p><strong>Sumber:</strong> MySQL 8.4 Reference Manual, Bagian 17.7.1 (InnoDB Locking), https://dev.mysql.com/doc/refman/8.4/en/innodb-locking.html.</p>
  </details>
  <details>
  <summary><h3>E. Intention Locks (IS, IX) dan Hierarki Kunci Tabel-Ke-Baris</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan bagaimana InnoDB mengoordinasikan kunci level tabel dengan kunci level baris secara cepat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membaca matriks kompatibilitas IS, IX, S, dan X.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li><code>IS</code> (Intention Shared) menandakan transaksi bermaksud memasang shared lock pada beberapa baris di tabel.</li>
    <li><code>IX</code> (Intention Exclusive) menandakan transaksi bermaksud memasang exclusive lock pada beberapa baris di tabel.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kompatibilitas: <code>IS</code> dan <code>IX</code> selalu kompatibel satu sama lain (<code>IS+IS</code>, <code>IS+IX</code>, <code>IX+IX</code> = Boleh). Konflik hanya terjadi terhadap kunci level tabel <code>S</code> atau <code>X</code> (mis. DDL).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Saat melihat <code>IX</code> di <code>data_locks</code>, jangan panik bahwa seluruh tabel terkunci eksklusif. 2) Periksa baris record lock spesifik di bawahnya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dua transaksi memperbarui baris #1 dan baris #99 secara bersamaan. Keduanya memasang kunci tabel <code>IX</code> (tidak saling memblokir) dan kunci baris <code>X</code> masing-masing. Jika admin menjalankan <code>LOCK TABLES t WRITE</code> (kunci tabel <code>X</code>), admin langsung tahu ada pemegang <code>IX</code> tanpa memindai 1.000.000 baris. Latihan: Apakah <code>IX</code> memblokir <code>IX</code> lain dari transaksi berbeda? Jawaban: Tidak.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas DDL online secara rinci (Buku 02).</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan dasar teori hierarki kunci (multi-granularity locking) pada Bab 12.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira status <code>IX</code> pada log deadlock berarti seluruh tabel tidak dapat diakses transaksi lain.</p>
  <p><strong>Sumber:</strong> MySQL 8.4 Reference Manual, Bagian 17.7.1 (InnoDB Locking), https://dev.mysql.com/doc/refman/8.4/en/innodb-locking.html. Silberschatz, Korth, dan Sudarshan (2020), Database System Concepts, edisi ke-7, Bab 18 (Concurrency Control).</p>
  </details>
</details>
<details>
<summary><h2>Bab 12: Two-Phase Locking (2PL), Lock Escalation, dan Advisory Locks</h2></summary>
<p><strong>Catatan:</strong> Bab ini menghubungkan protokol penguncian teoritis dengan mekanisme penguncian praktis di luar baris tabel.</p>
  <details>
  <summary><h3>A. Prinsip Two-Phase Locking (2PL): Growing dan Shrinking Phase</h3></summary>
  <p><strong>Catatan:</strong> Memahami protokol klasik yang menjamin conflict serializability.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan fase pertumbuhan dan fase pelepasan kunci dalam transaksi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pada <em>growing phase</em>, transaksi hanya boleh memperoleh kunci dan tidak boleh melepas kunci apa pun.</li>
    <li>Pada <em>shrinking phase</em>, transaksi hanya boleh melepas kunci dan tidak boleh meminta kunci baru.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Titik puncak (<em>lock point</em>): saat transaksi memperoleh kunci terakhirnya, yang menentukan posisi serial setaranya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Pastikan tidak ada pelepasan kunci di tengah transaksi lalu meminta kunci baru lagi. 2) Pahami bahwa 2PL menjamin conflict serializability tetapi belum otomatis bebas dari deadlock.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Transaksi mengambil kunci <code>A</code> (growing), kunci <code>B</code> (growing), lalu melepas kunci <code>A</code> (shrinking), lalu melepas kunci <code>B</code> (shrinking). Urutan ini sah menurut 2PL. Jika setelah melepas <code>A</code> ia meminta kunci <code>C</code>, itu melanggar 2PL. Latihan: Apakah 2PL dasar bebas dari deadlock? Jawaban: Tidak, dua transaksi masih dapat saling menunggu pada growing phase.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas algoritma SSI optimistik (Bab 8).</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi fondasi bagi Strict 2PL pada subbab berikutnya.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap pelepasan kunci lebih awal selalu aman tanpa memperhitungkan cascading rollback.</p>
  <p><strong>Sumber:</strong> Silberschatz, Korth, dan Sudarshan (2020), Database System Concepts, edisi ke-7, Bab 18 (Concurrency Control).</p>
  </details>
  <details>
  <summary><h3>B. Strict 2PL dan Rigorous 2PL dalam RDBMS Nyata</h3></summary>
  <p><strong>Catatan:</strong> Mengenal varian 2PL yang mencegah cascading abort.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan alasan kunci eksklusif ditahan hingga <code>COMMIT</code> atau <code>ROLLBACK</code>.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li><em>Strict 2PL</em> menahan seluruh kunci eksklusif (write lock) sampai transaksi benar-benar komit atau batal.</li>
    <li><em>Rigorous 2PL</em> menahan baik kunci bersama maupun kunci eksklusif sampai akhir transaksi.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Dampak: jika <code>T1</code> gagal dan rollback, tidak ada transaksi <code>T2</code> yang sempat membaca atau menimpa data kotor milik <code>T1</code>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Rancang transaksi agar singkat sehingga masa penahanan kunci di Strict 2PL minimal. 2) Hindari transaksi terbuka menunggu input pengguna di layar.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: <code>T1</code> mengubah baris X dan menahan kunci X sampai <code>COMMIT</code>. Jika <code>T1</code> tiba-tiba rollback, tidak ada transaksi lain yang ikut batal berantai (0 cascading abort). Latihan: Manakah yang lebih lama menahan kunci bersama (read lock): Strict 2PL atau Rigorous 2PL? Jawaban: Rigorous 2PL.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pemulihan log WAL (Bab 15).</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan teori buku teks dengan perilaku <code>FOR UPDATE</code> (Bab 10).</p>
  <h4>Kesalahan umum</h4>
  <p>Menahan transaksi tetap terbuka saat menunggu balasan webhook eksternal berdurasi puluhan detik.</p>
  <p><strong>Sumber:</strong> Silberschatz, Korth, dan Sudarshan (2020), Database System Concepts, edisi ke-7, Bab 18 (Concurrency Control).</p>
  </details>
  <details>
  <summary><h3>C. Lock Escalation: Dari Kunci Baris ke Kunci Tabel</h3></summary>
  <p><strong>Catatan:</strong> Memahami risiko kehabisan memori kunci saat operasi massal berjalan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mencegah eskalasi kunci yang melumpuhkan konkurensi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Sebagian RDBMS (seperti SQL Server) menaikkan ribuan kunci baris menjadi satu kunci tabel saat ambang memori terlampaui.</li>
    <li>PostgreSQL dan MySQL InnoDB umumnya tidak melakukan eskalasi kunci baris menjadi kunci tabel penuh.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Dampak eskalasi: operasi <code>UPDATE</code> pada 10.000 baris bisa memblokir pembaca atau penulis lain di seluruh tabel.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Pecah pembaruan massal (mis. 500.000 baris) menjadi batch kecil berisi 1.000-5.000 baris per transaksi. 2) Beri jeda singkat antar batch agar lalu lintas OLTP tetap lancar.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Menghapus 200.000 log lama sekaligus menahan kunci lama dan membengkakkan log WAL. Memecahnya menjadi batch 2.000 baris menghasilkan <code>200.000 / 2.000 = 100</code> transaksi pendek dengan waktu kunci hanya beberapa milidetik per batch. Latihan: Berapa banyak transaksi pendek yang dibutuhkan untuk memproses 50.000 baris dengan ukuran batch 2.500? Jawaban: 20 transaksi.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas partisi tabel untuk penghapusan cepat via <code>DROP PARTITION</code> (Buku 10-12).</p>
  <h4>Keterkaitan</h4>
  <p>Berkaitan dengan batas lock_timeout dan pengelolaan bloat MVCC (Bab 9 dan Bab 10).</p>
  <h4>Kesalahan umum</h4>
  <p>Menjalankan satu perintah <code>DELETE FROM logs WHERE tanggal < ...</code> pada jutaan baris saat jam sibuk.</p>
  <p><strong>Sumber:</strong> Silberschatz, Korth, dan Sudarshan (2020), Database System Concepts, edisi ke-7, Bab 18 (Concurrency Control). PostgreSQL Documentation (current / v17+), Bab 13 (Concurrency Control), https://www.postgresql.org/docs/current/mvcc.html.</p>
  </details>
  <details>
  <summary><h3>D. Granularitas Kunci: Database, Tabel, Halaman, dan Baris</h3></summary>
  <p><strong>Catatan:</strong> Menilai kompromi antara overhead manajemen memori kunci dan tingkat paralelisme.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih granularitas kunci sesuai cakupan operasi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kunci kasar (tabel) memiliki overhead kecil tetapi paralelisme rendah.</li>
    <li>Kunci halus (baris) memberikan paralelisme tinggi tetapi membutuhkan memori pelacakan kunci lebih besar.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Trade-off: makin halus granularitas, makin banyak transaksi paralel yang bisa berjalan bersamaan pada bagian tabel berbeda.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Gunakan kunci baris untuk OLTP harian. 2) Gunakan kunci tabel eksplisit hanya untuk operasi administratif atau sinkronisasi skema terencana. 3) Pantau penggunaan tabel kunci pada metrik RDBMS.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika ada 50 pekerja memperbarui masing-masing 10 baris berbeda di satu tabel, kunci baris mengizinkan paralelisme 50x dibanding kunci tabel (1x). Latihan: Operasi manakah yang paling wajar memakai kunci tabel singkat? Jawaban: Perubahan struktur skema (DDL) atau pemuatan ulang seluruh tabel referensi kecil.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas penguncian memori OS/kernel.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi konsep Intention Locks InnoDB (Bab 11).</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai <code>LOCK TABLE</code> untuk menggantikan desain transaksi baris yang baik.</p>
  <p><strong>Sumber:</strong> Silberschatz, Korth, dan Sudarshan (2020), Database System Concepts, edisi ke-7, Bab 18 (Concurrency Control).</p>
  </details>
  <details>
  <summary><h3>E. Advisory Locks: Kunci Aplikasi Tanpa Mengunci Baris Tabel</h3></summary>
  <p><strong>Catatan:</strong> Memanfaatkan kunci berbasis angka/hash di RDBMS untuk koordinasi tugas lintas proses.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan <code>pg_advisory_xact_lock</code> untuk mencegah eksekusi cron atau penarikan ganda.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Advisory lock dikelola penuh oleh RDBMS namun maknanya ditentukan sepenuhnya oleh aplikasi.</li>
    <li><code>pg_advisory_xact_lock(key)</code> di PostgreSQL otomatis dilepas saat transaksi selesai sehingga lebih aman daripada kunci level sesi.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kunci idempoten: gunakan hash integer 64-bit dari identitas bisnis (mis. <code>hashtext('rekap_harian_20261217')</code>).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Pilih advisory lock level transaksi bila koordinasi hanya berlangsung selama satu blok <code>BEGIN..COMMIT</code>. 2) Gunakan varian <code>try</code> (<code>pg_try_advisory_xact_lock</code>) agar proses kedua langsung dilewati jika proses pertama masih berjalan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dua instance server menjalankan cron tutup buku pada pukul 00.00. Instance A memanggil <code>pg_try_advisory_xact_lock(991001)</code> dan mendapat <code>true</code> (menjalankan tutup buku). Instance B mendapat <code>false</code> dan langsung berhenti tanpa memproses ganda. Latihan: Mengapa varian <code>xact</code> lebih aman daripada level sesi pada connection pooler (mis. PgBouncer)? Jawaban: Karena kunci otomatis dilepas di akhir transaksi dan tidak nyangkut saat koneksi dipakai ulang klien lain.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas distributed lock berbasis Redis/ZooKeeper (Buku 13-17).</p>
  <h4>Keterkaitan</h4>
  <p>Alternatif ringan untuk koordinasi proses aplikasi selain <code>SKIP LOCKED</code> (Bab 10).</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan kunci advisory level sesi tanpa memanggil unlock eksplisit pada aplikasi yang memakai connection pool.</p>
  <p><strong>Sumber:</strong> PostgreSQL Documentation (current / v17+), Bab 13 (Concurrency Control), https://www.postgresql.org/docs/current/mvcc.html.</p>
  </details>
  <details>
  <summary><h3>F. Anti-Pattern Penguncian: Kunci Terlalu Lebar dan Koneksi Idle</h3></summary>
  <p><strong>Catatan:</strong> Mengidentifikasi kesalahan desain penguncian paling sering di lingkungan produksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengaudit kode transaksi dan menghilangkan kebiasaan penahanan kunci berbahaya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Menyimpan transaksi terbuka selama memanggil API pembayaran, mengirim email, atau menunggu input pengguna.</li>
    <li>Mengambil kunci pada baris agregat tunggal (hot counter) oleh seluruh permintaan secara bersamaan.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Dampak: satu baris hot counter dapat membatasi throughput seluruh sistem menjadi <code>1 / durasi_transaksi</code> TPS.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Audit setiap blok transaksi dari <code>BEGIN</code> hingga <code>COMMIT</code> dan hapus seluruh I/O eksternal di dalamnya. 2) Pecah hot counter menjadi beberapa bucket (sharded counter) bila kontensi tinggi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika satu transaksi memegang kunci baris kas pusat selama 50 ms, throughput maksimum baris itu hanya <code>1.000 ms / 50 ms = 20</code> TPS. Jika durasi diturunkan ke 5 ms dengan mengeluarkan panggilan eksternal, throughput naik menjadi <code>200</code> TPS (10x lebih cepat). Latihan: Jika ada 4 bucket counter paralel dengan waktu tahan 5 ms per bucket, berapa estimasi kapasitas maksimum gabungannya? Jawaban: <code>4 x 200 = 800</code> TPS.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas replikasi multi-primary untuk menulis lintas region (Buku 13-17).</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan prinsip kebersihan kode sebelum masuk ke topik deadlock (Bab 13).</p>
  <h4>Kesalahan umum</h4>
  <p>Menempatkan fungsi upload file atau pengiriman webhook di tengah transaksi basis data.</p>
  <p><strong>Sumber:</strong> PostgreSQL Documentation (current / v17+), Bab 13 (Concurrency Control), https://www.postgresql.org/docs/current/mvcc.html. Kleppmann, M. (2017), Designing Data-Intensive Applications, Bab 7 (Transactions).</p>
  </details>
</details>
<details>
<summary><h2>Bab 13: Deadlock: Penyebab, Wait-for Graph, Deteksi, dan Pencegahan</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas kondisi kebuntuan saling tunggu antar transaksi serta cara mendeteksi dan memutus siklusnya.</p>
  <details>
  <summary><h3>A. Empat Kondisi Terjadinya Deadlock pada Transaksi</h3></summary>
  <p><strong>Catatan:</strong> Mengenali pola klasik yang memicu dua atau lebih transaksi macet saling menunggu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengidentifikasi sumber deadlock pada urutan penguncian antar dua transaksi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kondisi umum: <em>mutual exclusion</em>, <em>hold and wait</em>, <em>no preemption</em>, dan <em>circular wait</em>.</li>
    <li>Skenario tersering: <code>T1</code> mengunci baris A lalu meminta baris B, sementara <code>T2</code> mengunci baris B lalu meminta baris A.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Aturan pemutusan: cukup hilangkan salah satu dari empat kondisi (biasanya <em>circular wait</em>) agar deadlock mustahil terjadi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Cari semua transaksi yang memodifikasi lebih dari satu baris atau tabel. 2) Periksa apakah urutan penguncian selalu konsisten. 3) Susun urutan kanonis (mis. ID menaik).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Transfer 1 mengunci Rekening #10 lalu #20; Transfer 2 mengunci Rekening #20 lalu #10. Keduanya saling menunggu tanpa batas waktu alami (circular wait). Dengan mewajibkan penguncian selalu <code>min(a,b)</code> lalu <code>max(a,b)</code>, Transfer 2 ikut meminta #10 terlebih dahulu sehingga 0 deadlock. Latihan: Jika ada 3 rekening {#5, #12, #8} yang terlibat dalam satu transaksi, urutan penguncian aman yang wajib dipakai adalah? Jawaban: #5, lalu #8, lalu #12.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas deadlock di level sistem operasi/thread memori aplikasi.</p>
  <h4>Keterkaitan</h4>
  <p>Meneruskan skenario gap lock dan insert intention lock InnoDB dari Bab 11.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap deadlock hanya bisa terjadi pada dua transaksi yang mengunci dua tabel berbeda (padahal bisa pada dua baris di satu tabel).</p>
  <p><strong>Sumber:</strong> Silberschatz, Korth, dan Sudarshan (2020), Database System Concepts, edisi ke-7, Bab 18-19 (Concurrency & Recovery). MySQL 8.4 Reference Manual, Bagian 17.7.5 (Deadlocks in InnoDB), https://dev.mysql.com/doc/refman/8.4/en/innodb-deadlocks.html.</p>
  </details>
  <details>
  <summary><h3>B. Wait-for Graph dan Mekanisme Deteksi Otomatis RDBMS</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan bagaimana PostgreSQL dan MySQL InnoDB mengenali siklus kebuntuan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membaca graf tunggu (wait-for graph) dan memahami pemilihan korban (victim).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li><em>Wait-for graph</em> menggambar panah <code>T1 -> T2</code> bila <code>T1</code> menunggu kunci yang sedang dipegang <code>T2</code>.</li>
    <li>PostgreSQL menunggu sebesar <code>deadlock_timeout</code> (default 1 detik) sebelum menjalankan pendeteksian siklus, lalu membatalkan satu transaksi dengan error <code>40P01</code>.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pemilihan korban: RDBMS membatalkan transaksi yang memiliki biaya rollback paling kecil (mis. paling sedikit baris termodifikasi di InnoDB).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Cek log RDBMS untuk daftar <code>PROCESS</code>/<code>LATEST DETECTED DEADLOCK</code>. 2) Petakan urutan pernyataan SQL yang membentuk siklus. 3) Pastikan aplikasi menangani error deadlock (PostgreSQL <code>40P01</code> / MySQL <code>1213</code>) dengan retry penuh.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Ditemukan <code>T1 -> T2</code> (menunggu baris 2), <code>T2 -> T3</code> (menunggu baris 3), dan <code>T3 -> T1</code> (menunggu baris 1). Ada 1 siklus panjang 3; InnoDB memilih transaksi dengan perubahan paling sedikit (mis. <code>T3</code> yang baru mengubah 1 baris vs <code>T1</code> 50 baris) sebagai korban rollback. Latihan: Mengapa PostgreSQL tidak langsung mengecek deadlock pada milidetik ke-0? Jawaban: Karena pemeriksaan graf mahal sehingga hanya dijalankan bila transaksi menunggu melewati <code>deadlock_timeout</code>.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas alat APM eksternal (Buku 10-12).</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi dasar pemahaman pesan error pada audit konkurensi Bab 19.</p>
  <h4>Kesalahan umum</h4>
  <p>Menaikkan <code>deadlock_timeout</code> terlalu besar sehingga transaksi macet berlama-lama menahan koneksi.</p>
  <p><strong>Sumber:</strong> PostgreSQL Documentation (current / v17+), Bab 13.3 (Explicit Locking & Deadlocks), https://www.postgresql.org/docs/current/explicit-locking.html. MySQL 8.4 Reference Manual, Bagian 17.7.5 (Deadlocks in InnoDB), https://dev.mysql.com/doc/refman/8.4/en/innodb-deadlocks.html.</p>
  </details>
  <details>
  <summary><h3>C. Pencegahan Circular Wait dengan Lock Ordering Deterministik</h3></summary>
  <p><strong>Catatan:</strong> Teknik paling efektif dan murah untuk menghapus deadlock dari akar kode.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memodifikasi kueri transfer atau pembaruan batch agar selalu konsisten urutannya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Urutkan ID entitas di kode aplikasi atau klausa <code>ORDER BY</code> sebelum menjalankan <code>UPDATE</code> atau <code>SELECT ... FOR UPDATE</code>.</li>
    <li>Pada transaksi lintas tabel, tetapkan urutan tabel tetap di seluruh kode (mis. selalu kunci <code>orders</code> sebelum <code>order_items</code>).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Fungsi urutan aman: <code>lock_ids = sorted(set(target_ids))</code> lalu iterasi atau <code>WHERE id = ANY(:lock_ids) ORDER BY id FOR UPDATE</code>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Audit transaksi yang menyentuh >= 2 baris. 2) Terapkan pengurutan ID menaik. 3) Terapkan konvensi urutan tabel lintas tim.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sebuah checkout memperbarui stok untuk SKU <code>[50, 12, 33]</code>. Sebelum pengurutan, urutan acak dari keranjang pengguna memicu deadlock 15 kali/jam. Setelah memakai <code>sorted([50, 12, 33]) = [12, 33, 50]</code>, insiden deadlock turun menjadi 0 kali/jam. Latihan: Jika checkout A membeli SKU [7, 2] dan checkout B membeli SKU [2, 7], urutan penguncian apa yang dipakai keduanya setelah lock ordering? Jawaban: Keduanya mengunci SKU 2 terlebih dahulu, lalu SKU 7.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menjamin bebas deadlock pada indeks sekunder InnoDB bila dua transaksi menempuh jalur indeks berbeda.</p>
  <h4>Keterkaitan</h4>
  <p>Terhubung langsung dengan pola transaksi perbankan pada Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengurutkan ID di <code>SELECT</code> awal tetapi memperbarui baris dalam urutan acak dari hash map/dictionary.</p>
  <p><strong>Sumber:</strong> PostgreSQL Documentation (current / v17+), Bab 13.3 (Explicit Locking & Deadlocks), https://www.postgresql.org/docs/current/explicit-locking.html. MySQL 8.4 Reference Manual, Bagian 17.7.5 (Deadlocks in InnoDB), https://dev.mysql.com/doc/refman/8.4/en/innodb-deadlocks.html.</p>
  </details>
  <details>
  <summary><h3>D. Membaca Log Deadlock PostgreSQL dan SHOW ENGINE INNODB STATUS</h3></summary>
  <p><strong>Catatan:</strong> Panduan praktis membedah jejak kebuntuan di produksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menemukan kueri, baris, dan jenis kunci penyebab deadlock dari log sistem.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Di PostgreSQL, aktifkan <code>log_lock_waits = on</code> dan periksa baris <code>DETAIL: Process X waits for ShareLock...</code>.</li>
    <li>Di MySQL InnoDB, jalankan <code>SHOW ENGINE INNODB STATUS</code> dan baca bagian <code>LATEST DETECTED DEADLOCK</code>.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Empat elemen wajib saat membaca log deadlock: (1) identitas transaksi, (2) kunci yang sedang dipegang, (3) kunci yang diminta, dan (4) pernyataan SQL terakhir.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Salin kedua blok transaksi dari log deadlock. 2) Tandai tabel, indeks, dan nilai kunci yang beririsan. 3) Tentukan apakah penyebabnya urutan kunci terbalik, ketiadaan indeks, atau gap lock InnoDB.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Log InnoDB menampilkan Transaksi (1) memegang <code>lock mode X locks gap before rec</code> pada indeks email, lalu meminta insert intention; Transaksi (2) memegang gap lock yang sama dan juga meminta insert intention. Jumlah kunci konflik = 2 pasang pada indeks yang sama. Latihan: Bagian mana di <code>SHOW ENGINE INNODB STATUS</code> yang mencatat kejadian deadlock terakhir? Jawaban: <code>LATEST DETECTED DEADLOCK</code>.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pengumpulan log terpusat lintas server (Buku 10-12).</p>
  <h4>Keterkaitan</h4>
  <p>Digunakan kembali pada daftar periksa uji beban paralel Bab 19.</p>
  <h4>Kesalahan umum</h4>
  <p>Melihat error deadlock lalu langsung menaikkan retry tanpa pernah memperbaiki akar urutan penguncian.</p>
  <p><strong>Sumber:</strong> PostgreSQL Documentation (current / v17+), Bab 13.3 (Explicit Locking & Deadlocks), https://www.postgresql.org/docs/current/explicit-locking.html. MySQL 8.4 Reference Manual, Bagian 17.7.5 (Deadlocks in InnoDB), https://dev.mysql.com/doc/refman/8.4/en/innodb-deadlocks.html.</p>
  </details>
  <details>
  <summary><h3>E. Strategi Wound-Wait dan Wait-Die dalam Teori Pencegahan</h3></summary>
  <p><strong>Catatan:</strong> Mengenal skema pencegahan deadlock berbasis stempel waktu (timestamp).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan perilaku pembatalan pada skema non-preemptive (Wait-Die) dan preemptive (Wound-Wait).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li><em>Wait-Die</em> (non-preemptive): transaksi lebih tua boleh menunggu transaksi lebih muda; transaksi lebih muda yang meminta kunci milik lebih tua langsung batal (die).</li>
    <li><em>Wound-Wait</em> (preemptive): transaksi lebih tua memaksa transaksi lebih muda batal (wound); transaksi lebih muda menunggu transaksi lebih tua.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Aturan timestamp: <code>TS(T_lama) < TS(T_baru)</code>; transaksi yang dibatalkan dan diulang tetap memakai timestamp aslinya agar tidak mengalami kelaparan (<em>starvation</em>).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Bandingkan timestamp peminta kunci dan pemegang kunci. 2) Terapkan aturan Wait-Die atau Wound-Wait. 3) Pertahankan timestamp awal saat retry.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Transaksi <code>T1</code> memiliki <code>TS = 10</code> (lebih tua) dan <code>T2</code> memiliki <code>TS = 20</code> (lebih muda). Jika <code>T2</code> meminta kunci milik <code>T1</code>: pada Wait-Die, <code>T2</code> langsung batal (die); pada Wound-Wait, <code>T2</code> menunggu. Latihan: Jika <code>T1</code> (TS=10) meminta kunci milik <code>T2</code> (TS=20), apa yang terjadi pada Wound-Wait? Jawaban: <code>T2</code> dibatalkan (wound) dan <code>T1</code> mengambil kunci.</p>
  <h4>Batas Cakupan</h4>
  <p>RDBMS modern umumnya memilih deteksi siklus wait-for graph karena lebih jarang membatalkan transaksi secara tidak perlu.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi pemahaman teoritis pencegahan deadlock sebelum masuk ke perbandingan OCC vs PCC di Bab 14.</p>
  <h4>Kesalahan umum</h4>
  <p>Memberikan timestamp baru saat transaksi korban diulang sehingga transaksi tersebut terus kalah (starvation).</p>
  <p><strong>Sumber:</strong> Silberschatz, Korth, dan Sudarshan (2020), Database System Concepts, edisi ke-7, Bab 18-19 (Concurrency & Recovery).</p>
  </details>
</details>
<details>
<summary><h2>Bab 14: Optimistic vs Pessimistic Concurrency Control dan Pola Retry</h2></summary>
<p><strong>Catatan:</strong> Bab ini membandingkan dua paradigma pengelolaan konflik beserta cara menulis mekanisme ulang yang tangguh.</p>
  <details>
  <summary><h3>A. Pessimistic Concurrency Control (PCC): Kunci Sebelum Mengubah</h3></summary>
  <p><strong>Catatan:</strong> Mengasumsikan konflik sering terjadi sehingga data dikunci sejak awal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menilai kapan pendekatan pesimistik lebih unggul daripada optimistik.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>PCC menggunakan penguncian eksplisit (<code>FOR UPDATE</code>, <code>FOR SHARE</code>) sejak pembacaan awal.</li>
    <li>Mencegah kerja sia-sia saat banyak transaksi berebut baris panas yang sama (hot row).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Cocok untuk: transaksi singkat, konflik tinggi (> 20%), dan kasus yang tidak boleh sering di-retry (mis. pemotongan stok flash sale).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Kunci baris target dengan urutan deterministik. 2) Lakukan validasi dan mutasi singkat. 3) Segera <code>COMMIT</code> untuk melepas kunci.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Flash sale 100 voucher diserbu 2.000 permintaan konkuren. Dengan PCC (<code>UPDATE ... WHERE stok > 0</code> atau <code>FOR UPDATE</code>), setiap permintaan diproses berurutan tanpa badai pembatalan optimistik. Latihan: Apa risiko utama PCC bila transaksi memegang kunci selama proses lambat? Jawaban: Antrean koneksi menumpuk dan latensi melonjak.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas distributed lock lintas layanan (Buku 13-17).</p>
  <h4>Keterkaitan</h4>
  <p>Berpasangan langsung dengan pembahasan Optimistic Concurrency Control di subbab B.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai PCC pada formulir web yang menunggu pengguna mengetik data selama 10 menit.</p>
  <p><strong>Sumber:</strong> Silberschatz, Korth, dan Sudarshan (2020), Database System Concepts, edisi ke-7, Bab 18-19 (Concurrency & Recovery). Kleppmann, M. (2017), Designing Data-Intensive Applications, Bab 7 (Transactions).</p>
  </details>
  <details>
  <summary><h3>B. Optimistic Concurrency Control (OCC) dengan Kolom Versi</h3></summary>
  <p><strong>Catatan:</strong> Membiarkan transaksi membaca dan mengedit tanpa kunci lalu memverifikasi konflik saat komit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengimplementasikan pola kolom <code>version</code> (compare-and-swap) pada SQL.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>OCC menambahkan kolom <code>version INT</code> atau timestamp pembaruan pada baris.</li>
    <li>Saat menyimpan, klausa <code>WHERE</code> mencocokkan versi awal yang dibaca; bila <code>rowcount == 0</code>, artinya pengguna lain sudah mengubah baris.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pola SQL: <code>UPDATE dokumen SET isi = :isi, version = version + 1 WHERE id = :id AND version = :versi_lama;</code>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Kirim nilai <code>version</code> saat pengguna membuka data. 2) Saat simpan, jalankan <code>UPDATE</code> bersyarat versi. 3) Jika 0 baris terubah, tolak atau minta pengguna menyegarkan data.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Admin A dan Admin B sama-sama membuka produk #99 (<code>version = 4</code>). Admin A menyimpan lebih dulu sehingga <code>version</code> naik menjadi 5 (<code>rowcount = 1</code>). Saat Admin B menyimpan dengan syarat <code>version = 4</code>, hasilnya <code>rowcount = 0</code> (konflik terdeteksi, 0 data tertimpa). Latihan: Berapa nilai <code>version</code> akhir jika Admin B memuat ulang lalu menyimpan perubahannya? Jawaban: 6.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas CRDT untuk kolaborasi real-time tanpa server pusat (Buku 13-17).</p>
  <h4>Keterkaitan</h4>
  <p>Sangat ideal untuk formulir multi-langkah dan mencegah Lost Update tanpa menahan koneksi basis data.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengambil <code>version</code> dari sisi server tepat sebelum <code>UPDATE</code> alih-alih memakai versi awal yang dibaca pengguna.</p>
  <p><strong>Sumber:</strong> Silberschatz, Korth, dan Sudarshan (2020), Database System Concepts, edisi ke-7, Bab 18-19 (Concurrency & Recovery). Kleppmann, M. (2017), Designing Data-Intensive Applications, Bab 7 (Transactions).</p>
  </details>
  <details>
  <summary><h3>C. Pola Exponential Backoff dengan Full Jitter</h3></summary>
  <p><strong>Catatan:</strong> Menghindari tabrakan ulang serentak (thundering herd) saat banyak transaksi melakukan retry.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung rentang waktu tunggu retry yang sehat.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Retry instan tanpa jeda memperparah kontensi dan membuat throughput jatuh.</li>
    <li>Menambahkan jitter acak menyebarkan waktu percobaan ulang sehingga transaksi tidak kembali bertabrakan pada milidetik yang sama.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Rumus Full Jitter: <code>delay = random(0, min(cap_ms, base_ms * 2^attempt))</code>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Tentukan <code>base_ms</code> (mis. 20 ms), <code>cap_ms</code> (mis. 500 ms), dan <code>max_attempts</code> (mis. 5). 2) Hanya retry error sementara (<code>40001</code>, <code>40P01</code>, <code>1213</code>). 3) Catat jumlah retry ke metrik observability.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dengan <code>base_ms = 20</code> dan <code>cap_ms = 500</code>, batas atas jeda pada attempt 0, 1, 2, 3, 4 masing-masing adalah 20 ms, 40 ms, 80 ms, 160 ms, dan 320 ms. Total batas atas terburuk = <code>620 ms</code> (rata-rata ekspektasi ~310 ms dengan full jitter). Latihan: Jika ada 100 transaksi gagal serentak lalu semua memakai jeda tetap 50 ms tanpa jitter, apa yang terjadi pada t = 50 ms? Jawaban: Seluruh 100 transaksi kembali menyerbu dan bertabrakan lagi secara serentak.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas retry pada level HTTP load balancer (Buku 17).</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi potongan kode retry transaksi <code>SERIALIZABLE</code> dari Bab 8.</p>
  <h4>Kesalahan umum</h4>
  <p>Melakukan retry tak terbatas (infinite loop) tanpa batas maksimum percobaan.</p>
  <p><strong>Sumber:</strong> PostgreSQL Documentation (current / v17+), Bab 13.3 (Explicit Locking & Deadlocks), https://www.postgresql.org/docs/current/explicit-locking.html. Kleppmann, M. (2017), Designing Data-Intensive Applications, Bab 7 (Transactions).</p>
  </details>
  <details>
  <summary><h3>D. Idempotency Key untuk Menjaga Keamanan Retry Klien</h3></summary>
  <p><strong>Catatan:</strong> Memastikan permintaan yang terkirim dua kali akibat timeout jaringan tidak dieksekusi ganda.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu merancang tabel <code>idempotency_keys</code> yang atomik di dalam transaksi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Klien mengirim header unik (mis. <code>Idempotency-Key</code> berbasis UUID) pada operasi mutasi penting seperti pembayaran.</li>
    <li>Server menyimpan kunci tersebut dengan constraint <code>UNIQUE</code> di dalam transaksi yang sama dengan pemotongan saldo.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Prinsip atomik: insert kunci idempotensi + mutasi bisnis + simpan respons dalam 1 transaksi; bila kunci sudah ada, kembalikan respons tersimpan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Buat tabel <code>idempotency_keys(key PRIMARY KEY, status, response_json, created_at)</code>. 2) Sisipkan kunci di awal transaksi. 3) Bila terjadi pelanggaran <code>UNIQUE</code>, baca dan kembalikan hasil sebelumnya tanpa memotong saldo lagi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Klien mengirim permintaan bayar Rp150.000 dengan kunci <code>pay-9a1b</code>. Basis data berhasil memotong saldo dan komit, tetapi jaringan terputus sebelum respons sampai. Klien mengulang permintaan dengan kunci <code>pay-9a1b</code>. Server mendeteksi kunci sudah ada dan mengembalikan status sukses lama; total pemotongan saldo = Rp150.000 (bukan Rp300.000). Latihan: Mengapa pemeriksaan kunci tidak boleh dilakukan di luar transaksi (hanya memakai cache terpisah)? Jawaban: Karena rentan race condition saat dua request paralel datang bersamaan.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas masa retensi jangka panjang gudang data (Buku 15-17).</p>
  <h4>Keterkaitan</h4>
  <p>Wajib digunakan pada studi kasus pembayaran Indonesia (QRIS/BI-FAST) di Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghasilkan idempotency key baru di server setiap kali request masuk alih-alih menerimanya dari klien.</p>
  <p><strong>Sumber:</strong> Kleppmann, M. (2017), Designing Data-Intensive Applications, Bab 7 (Transactions).</p>
  </details>
  <details>
  <summary><h3>E. Matriks Pemilihan Strategi Konkurensi</h3></summary>
  <p><strong>Catatan:</strong> Panduan ringkas memilih antara pembaruan atomik, OCC, PCC, dan SSI.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memetakan skenario aplikasi nyata ke mekanisme konkurensi yang paling efisien.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Gunakan pembaruan atomik untuk 1 baris sederhana (stok, saldo).</li>
    <li>Gunakan OCC untuk interaksi pengguna berdurasi lama (edit form/dokumen).</li>
    <li>Gunakan PCC (<code>FOR UPDATE</code>) untuk baris panas dengan kontensi tinggi.</li>
    <li>Gunakan SSI (<code>SERIALIZABLE</code>) untuk invarian kompleks multi-baris dengan konflik jarang.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Prinsip pemilihan: pilih mekanisme paling sederhana yang tetap memenuhi invarian kebenaran bisnis.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Identifikasi jumlah baris dan tabel yang terlibat. 2) Estimasi durasi transaksi dan tingkat kontensi. 3) Pilih strategi dari matriks dan buktikan dengan uji paralel.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sistem memiliki 4 fitur: (a) suka/like postingan (atomik), (b) edit profil pengguna (OCC), (c) penjatahan 10 tiket terakhir (PCC), dan (d) aturan minimal 1 admin aktif (SSI). Latihan: Jika fitur edit profil memakai <code>FOR UPDATE</code> selama pengguna membaca layar 5 menit, apa dampaknya? Jawaban: Koneksi pool terkuras dan pengguna lain ikut terblokir.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas model aktor atau event sourcing skala penuh.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi rangkuman praktis Bab 6 hingga Bab 14 sebelum masuk ke internal ketahanan log (Bab 15).</p>
  <h4>Kesalahan umum</h4>
  <p>Memaksakan satu strategi konkurensi seragam untuk seluruh fitur dalam aplikasi besar.</p>
  <p><strong>Sumber:</strong> Kleppmann, M. (2017), Designing Data-Intensive Applications, Bab 7 (Transactions). PostgreSQL Documentation (current / v17+), Bab 13.3 (Explicit Locking & Deadlocks), https://www.postgresql.org/docs/current/explicit-locking.html.</p>
  </details>
</details>
<details>
<summary><h2>Bab 15: Write-Ahead Logging (WAL), Redo Log, dan Undo Log</h2></summary>
<p><strong>Catatan:</strong> Bab ini menjelaskan cara RDBMS memastikan transaksi yang sudah komit tetap selamat dan transaksi gagal bisa dibatalkan meski listrik padam.</p>
  <details>
  <summary><h3>A. Prinsip Write-Ahead Logging (WAL)</h3></summary>
  <p><strong>Catatan:</strong> Memahami aturan emas ketahanan data sebelum halaman tabel ditulis ke disk.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan mengapa penulisan log berurutan (sequential I/O) lebih cepat dan aman dibanding random I/O.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Aturan WAL: setiap catatan perubahan wajib ditulis dan di-flush ke log di penyimpanan stabil sebelum halaman data terkait boleh ditulis ke disk utama.</li>
    <li>Menulis log secara berurutan (append-only) jauh lebih cepat daripada memperbarui halaman B-Tree secara acak di disk.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Invarian WAL: saat <code>COMMIT</code> dikembalikan ke aplikasi, catatan komit beserta seluruh perubahan sebelumnya sudah aman di log.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Saat transaksi memodifikasi data, tulis record log ke buffer WAL terlebih dahulu. 2) Saat <code>COMMIT</code>, lakukan flush buffer WAL ke disk. 3) Halaman data kotor (dirty page) dapat ditulis belakangan secara asinkron.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Satu transaksi mengubah 5 baris yang tersebar di 5 halaman tabel berbeda (5 random write). Dengan WAL, saat komit sistem hanya perlu melakukan 1 sequential append flush ke log (mis. 1-2 ms), sedangkan 5 halaman data dibersihkan saat checkpoint. Latihan: Jika listrik mati sebelum 5 halaman data tertulis ke disk tetapi sesudah catatan komit aman di WAL, apakah data transaksi hilang? Jawaban: Tidak, akan diputar ulang saat restart.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas WAL shipping untuk replikasi streaming (Buku 13-17).</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi fondasi mekanisme Durability (ACID Bab 2) dan pemulihan ARIES (Bab 16).</p>
  <h4>Kesalahan umum</h4>
  <p>Menonaktifkan WAL atau flush saat komit untuk mengejar angka benchmark pada data keuangan.</p>
  <p><strong>Sumber:</strong> PostgreSQL Documentation (current / v17+), Bab 28 (Reliability and the Write-Ahead Log), https://www.postgresql.org/docs/current/wal.html. Silberschatz, Korth, dan Sudarshan (2020), Database System Concepts, edisi ke-7, Bab 18-19 (Concurrency & Recovery).</p>
  </details>
  <details>
  <summary><h3>B. Log Sequence Number (LSN) dan Rantai Catatan Log</h3></summary>
  <p><strong>Catatan:</strong> Mengenal penanda posisi monotonik untuk menyinkronkan log dengan halaman data.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan fungsi <code>pageLSN</code> saat menentukan apakah halaman perlu di-redo.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li><em>LSN</em> (Log Sequence Number) adalah alamat byte atau nomor urut yang selalu meningkat pada berkas log.</li>
    <li>Setiap halaman data menyimpan <code>pageLSN</code>, yaitu LSN dari perubahan terakhir yang sudah diterapkan ke halaman tersebut.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Aturan pemulihan: jika <code>record.LSN > page.pageLSN</code>, perubahan log belum ada di halaman disk sehingga harus di-redo.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Catat LSN pada setiap catatan perubahan transaksi. 2) Perbarui <code>pageLSN</code> di header halaman memori saat diubah. 3) Bandingkan keduanya saat pemulihan crash.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Halaman #12 di disk memiliki <code>pageLSN = 1.000</code>. Di WAL terdapat catatan perubahan untuk halaman #12 dengan LSN <code>1.040</code> dan <code>1.080</code> (dari transaksi yang sudah komit). Saat restart, kedua catatan di-redo karena > 1.000 sehingga halaman kembali mutakhir di LSN <code>1.080</code>. Latihan: Jika ada catatan di WAL dengan LSN <code>950</code>, apakah perlu di-redo? Jawaban: Tidak, karena <code>950 <= 1.000</code>.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas detail format biner halaman PostgreSQL secara mendalam.</p>
  <h4>Keterkaitan</h4>
  <p>Dipakai secara langsung dalam tiga fase pemulihan ARIES pada Bab 16.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira catatan log yang sudah pernah diterapkan akan diterapkan ganda bila restart terjadi berulang.</p>
  <p><strong>Sumber:</strong> Mohan, C. et al. (1992), ARIES: A Transaction Recovery Method Supporting Fine-Granularity Locking, ACM TODS. PostgreSQL Documentation (current / v17+), Bab 28 (Reliability and the Write-Ahead Log), https://www.postgresql.org/docs/current/wal.html.</p>
  </details>
  <details>
  <summary><h3>C. Redo Log vs Undo Log: Kebijakan Steal dan No-Force</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan kebijakan manajemen buffer pool dengan kebutuhan log undo dan redo.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan kombinasi kebijakan Steal/No-Force pada hampir semua RDBMS modern.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li><em>Steal</em>: buffer manager boleh menulis halaman kotor milik transaksi belum komit ke disk (membutuhkan <strong>undo log</strong> untuk membatalkan saat crash).</li>
    <li><em>No-Force</em>: halaman kotor tidak wajib ditulis ke disk saat komit (membutuhkan <strong>redo log</strong> untuk memulihkan saat crash).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kombinasi optimal industri: <strong>Steal + No-Force</strong> memberi kinerja OLTP tertinggi dengan dukungan penuh undo dan redo.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Redo memastikan durability transaksi <em>committed</em> (memutar maju). 2) Undo memastikan atomicity transaksi <em>uncommitted</em> (memutar mundur). 3) Di PostgreSQL, MVCC menangani fungsi undo melalui versi tuple lama tanpa rollback segment terpisah.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Transaksi <code>T1</code> (belum komit) memodifikasi halaman A lalu halaman A terlempar ke disk (steal); sementara <code>T2</code> (sudah komit) memodifikasi halaman B yang masih di RAM (no-force). Saat listrik padam, pemulihan memakai <strong>undo</strong> untuk mengembalikan halaman A ke nilai awal dan <strong>redo</strong> untuk menerapkan perubahan <code>T2</code> pada halaman B. Latihan: Kebijakan mana yang mengharuskan adanya redo log? Jawaban: No-Force.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas penyetelan rasio memori <code>shared_buffers</code> atau <code>innodb_buffer_pool_size</code> (Buku 10-12).</p>
  <h4>Keterkaitan</h4>
  <p>Menjelaskan perbedaan teknis antara undo log InnoDB dan MVCC PostgreSQL dari Bab 9.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira kebijakan No-Force berarti data tidak perlu di-flush sama sekali (padahal log WAL tetap wajib di-flush saat komit).</p>
  <p><strong>Sumber:</strong> Silberschatz, Korth, dan Sudarshan (2020), Database System Concepts, edisi ke-7, Bab 18-19 (Concurrency & Recovery). Mohan, C. et al. (1992), ARIES: A Transaction Recovery Method Supporting Fine-Granularity Locking, ACM TODS.</p>
  </details>
  <details>
  <summary><h3>D. Full Page Writes (FPW) dan Pencegahan Torn Page</h3></summary>
  <p><strong>Catatan:</strong> Memahami bahaya halaman data setengah tertulis saat listrik padam mendadak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan mengapa halaman 8 KB atau 16 KB bisa rusak sebagian (torn page) di disk.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Ukuran halaman RDBMS (8 KB di PostgreSQL, 16 KB di InnoDB) lebih besar daripada sektor atomik disk lama (512 B atau 4 KB).</li>
    <li>Jika listrik padam di tengah penulisan halaman, sebagian halaman berisi data baru dan sebagian berisi data lama.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Solusi: <em>Full Page Writes</em> (PostgreSQL) atau <em>Doublewrite Buffer</em> (InnoDB) menyimpan salinan penuh halaman pada modifikasi pertama setelah checkpoint.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Aktifkan <code>full_page_writes = on</code> (default PostgreSQL) agar aman dari torn page. 2) Pahami bahwa lonjakan ukuran WAL tepat setelah checkpoint merupakan hal normal akibat FPW.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika satu halaman PostgreSQL berukuran 8.192 byte dan disk menulis per sektor 4.096 byte, kegagalan daya di tengah penulisan meninggalkan 4 KB baru + 4 KB lama (rusak). Dengan FPW di WAL, seluruh 8.192 byte halaman yang utuh dipulihkan terlebih dahulu sebelum redo diterapkan. Latihan: Kapan biaya penyimpanan FPW paling tinggi? Jawaban: Tepat setelah checkpoint karena banyak halaman pertama kali dimodifikasi ulang.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas checksum filesystem ZFS/Btrfs atau konfigurasi RAID.</p>
  <h4>Keterkaitan</h4>
  <p>Menjelaskan mengapa ukuran WAL dapat berlipat sementara saat checkpoint berlangsung (Bab 16).</p>
  <h4>Kesalahan umum</h4>
  <p>Mematikan <code>full_page_writes</code> pada storage yang tidak menjamin penulisan halaman atomik 8 KB/16 KB.</p>
  <p><strong>Sumber:</strong> PostgreSQL Documentation (current / v17+), Bab 28 (Reliability and the Write-Ahead Log), https://www.postgresql.org/docs/current/wal.html.</p>
  </details>
  <details>
  <summary><h3>E. Group Commit untuk Meningkatkan Throughput Disk</h3></summary>
  <p><strong>Catatan:</strong> Menggabungkan beberapa permintaan komit konkuren dalam satu kali flush disk.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung peningkatan TPS dari teknik group commit.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Melakukan <code>fsync()</code> terpisah untuk setiap transaksi membatasi TPS pada kecepatan putaran/latensi penyimpanan.</li>
    <li><em>Group commit</em> menahan sebentar beberapa transaksi yang siap komit lalu menulis seluruh catatan komitnya dalam satu kali <code>fsync()</code>.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Rumus kapasitas tanpa group commit: <code>TPS = 1.000 ms / latensi_fsync_ms</code>. Dengan group commit ukuran batch <code>N</code>: <code>TPS ≈ N x (1.000 / latensi_fsync_ms)</code>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Aktifkan parameter bawaan (di PostgreSQL <code>commit_delay</code> opsional; di InnoDB group commit berjalan otomatis). 2) Ukur latensi disk p99 sebelum menyetel jeda manual.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Storage memiliki latensi <code>fsync = 2 ms</code>. Tanpa group commit, batas keras hanya <code>1.000 / 2 = 500</code> komit/detik. Jika rata-rata 8 transaksi digabung per satu <code>fsync</code>, throughput meningkat menjadi sekitar <code>4.000</code> komit/detik. Latihan: Berapa peningkatan throughput bila ukuran rata-rata batch naik dari 1 menjadi 5 transaksi per flush? Jawaban: Naik sekitar 5 kali lipat.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas tuning hardware NVMe atau RAID controller (Buku 10-12).</p>
  <h4>Keterkaitan</h4>
  <p>Menjembatani kinerja WAL ke pembahasan <code>fsync</code> dan checkpoint pada Bab 16.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyetel <code>commit_delay</code> terlalu tinggi pada beban transaksi ringan sehingga menambah latensi tanpa manfaat.</p>
  <p><strong>Sumber:</strong> PostgreSQL Documentation (current / v17+), Bab 28 (Reliability and the Write-Ahead Log), https://www.postgresql.org/docs/current/wal.html. Kleppmann, M. (2017), Designing Data-Intensive Applications, Bab 7 (Transactions).</p>
  </details>
</details>
<details>
<summary><h2>Bab 16: Pemulihan Crash (ARIES), Checkpoint, dan fsync</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas apa yang dilakukan RDBMS saat menyala kembali setelah kegagalan mendadak.</p>
  <details>
  <summary><h3>A. Tiga Fase Algoritma Pemulihan ARIES</h3></summary>
  <p><strong>Catatan:</strong> Mengenal cetak biru pemulihan crash modern yang dipakai oleh hampir seluruh RDBMS.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengurutkan fungsi fase Analysis, Redo, dan Undo.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li><strong>Analysis</strong>: memindai log maju dari checkpoint terakhir untuk mendata transaksi aktif dan halaman kotor saat crash.</li>
    <li><strong>Redo</strong>: mengulang seluruh perubahan dari titik awal halaman kotor tertua (repeating history), termasuk transaksi yang nantinya dibatalkan.</li>
    <li><strong>Undo</strong>: memindai log mundur untuk membatalkan semua transaksi yang belum komit saat crash.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Urutan wajib: <code>Analysis -> Redo -> Undo</code>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Mulai dari catatan checkpoint terakhir di log. 2) Bangun daftar <em>Active Transaction Table</em> (ATT) dan <em>Dirty Page Table</em> (DPT). 3) Redo maju ke akhir log, lalu Undo mundur hanya untuk transaksi di ATT.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Saat crash, tercatat 3 transaksi di ATT: <code>T1</code> (committed), <code>T2</code> (active/uncommitted), dan <code>T3</code> (committed). Setelah Analysis selesai, fase Redo memulihkan seluruh catatan log yang belum ada di disk. Pada fase Undo, hanya <code>T2</code> yang dibatalkan (<code>1</code> transaksi). Latihan: Mengapa ARIES tetap melakukan Redo pada transaksi yang nanti akan di-Undo? Jawaban: Untuk mengembalikan halaman persis ke kondisi saat crash (repeating history) sehingga undo log dapat bekerja konsisten.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pemulihan point-in-time recovery berbasis arsip backup (Buku 10-12).</p>
  <h4>Keterkaitan</h4>
  <p>Memanfaatkan struktur LSN dan catatan log dari Bab 15.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira database bisa langsung menerima koneksi sebelum ketiga fase pemulihan selesai.</p>
  <p><strong>Sumber:</strong> Mohan, C. et al. (1992), ARIES: A Transaction Recovery Method Supporting Fine-Granularity Locking, ACM TODS. Silberschatz, Korth, dan Sudarshan (2020), Database System Concepts, edisi ke-7, Bab 18-19 (Concurrency & Recovery).</p>
  </details>
  <details>
  <summary><h3>B. Checkpoint: Mempersingkat Waktu Pemulihan Setelah Crash</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan bagaimana titik sinkronisasi berkala mencegah pemindaian WAL dari awal sejarah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menimbang trade-off frekuensi checkpoint terhadap waktu pemulihan dan beban I/O.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li><em>Checkpoint</em> menyalin halaman kotor (dirty page) dari memori ke disk dan mencatat titik aman baru di log.</li>
    <li>Semakin sering checkpoint, semakin singkat waktu recovery setelah crash, tetapi semakin besar overhead I/O dan FPW.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Fuzzy/spread checkpoint (default PostgreSQL) menyebarkan penulisan halaman kotor selama jendela waktu tertentu (<code>checkpoint_completion_target</code>) agar tidak memicu lonjakan latensi mendadak.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Pantau jarak antar checkpoint pada log server. 2) Hindari checkpoint terlalu sering (mis. tiap beberapa detik). 3) Sesuaikan ukuran maksimum WAL (<code>max_wal_size</code>) agar checkpoint dipicu waktu, bukan karena log cepat penuh.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Tanpa checkpoint selama 60 menit pada laju WAL 50 MB/menit, RDBMS harus memproses <code>3.000 MB</code> log saat restart. Dengan checkpoint berkala tiap 10 menit, volume log maksimum yang perlu dipindai turun menjadi sekitar <code>500 MB</code> (6x lebih cepat). Latihan: Apa dampak negatif bila <code>max_wal_size</code> disetel terlalu kecil pada beban tulis tinggi? Jawaban: Checkpoint terjadi terlalu sering sehingga memicu lonjakan penulisan FPW dan I/O.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas backup fisik menggunakan <code>pg_basebackup</code> (Buku 10-12).</p>
  <h4>Keterkaitan</h4>
  <p>Berinteraksi langsung dengan biaya Full Page Writes di Bab 15.</p>
  <h4>Kesalahan umum</h4>
  <p>Menjalankan perintah <code>CHECKPOINT</code> manual berulang kali di jam sibuk produksi.</p>
  <p><strong>Sumber:</strong> PostgreSQL Documentation (current / v17+), Bab 28 (Reliability and the Write-Ahead Log), https://www.postgresql.org/docs/current/wal.html. Silberschatz, Korth, dan Sudarshan (2020), Database System Concepts, edisi ke-7, Bab 18-19 (Concurrency & Recovery).</p>
  </details>
  <details>
  <summary><h3>C. Peran fsync, OS Page Cache, dan Risiko Disk Write Cache</h3></summary>
  <p><strong>Catatan:</strong> Memastikan sistem operasi benar-benar menulis byte ke media penyimpanan non-volatil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan perbedaan <code>write()</code> biasa dan <code>fsync()</code>.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perintah <code>write()</code> hanya menyalin data ke cache RAM sistem operasi (page cache), belum ke SSD/HDD.</li>
    <li>Perintah <code>fsync()</code> memaksa kernel mengosongkan cache tersebut ke media fisik stabil.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Bahaya: konfigurasi <code>synchronous_commit = off</code> (PostgreSQL) atau <code>innodb_flush_log_at_trx_commit = 2</code> (MySQL) melewatkan flush per komit sehingga beberapa ratus milidetik transaksi terakhir dapat hilang saat OS mati mendadak.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Untuk data finansial/pesanan, wajib pakai flush penuh (<code>synchronous_commit = on</code> / InnoDB <code>= 1</code>). 2) Pastikan SSD enterprise memiliki proteksi daya (PLP) agar cache internal disk tidak hilang.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dengan laju 300 komit/detik dan <code>innodb_flush_log_at_trx_commit = 2</code> (flush tiap 1 detik), bila host server mengalami mati daya total sebelum flush berikutnya, hingga 300 transaksi yang sudah menerima balasan sukses berisiko hilang. Latihan: Nilai parameter InnoDB manakah yang memberi jaminan ACID Durability paling ketat? Jawaban: <code>innodb_flush_log_at_trx_commit = 1</code>.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas benchmark perangkat keras penyimpanan NVMe (Buku 10-12).</p>
  <h4>Keterkaitan</h4>
  <p>Menentukan keandalan nyata dari janji Durability pada Bab 2.</p>
  <h4>Kesalahan umum</h4>
  <p>Menurunkan pengaturan durability secara permanen demi menyamarkan bottleneck I/O storage.</p>
  <p><strong>Sumber:</strong> PostgreSQL Documentation (current / v17+), Bab 28 (Reliability and the Write-Ahead Log), https://www.postgresql.org/docs/current/wal.html. Kleppmann, M. (2017), Designing Data-Intensive Applications, Bab 7 (Transactions).</p>
  </details>
  <details>
  <summary><h3>D. Compensation Log Record (CLR) dan Ketahanan Saat Crash Berulang</h3></summary>
  <p><strong>Catatan:</strong> Memahami mengapa proses pemulihan tetap aman meski listrik padam lagi di tengah proses Undo.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan fungsi CLR dalam mencegah pengulangan kerja Undo tanpa akhir.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Saat membatalkan operasi dalam fase Undo, ARIES menulis catatan baru bertipe <em>CLR</em> (Compensation Log Record).</li>
    <li>CLR memiliki penunjuk <code>undoNextLSN</code> sehingga jika crash terjadi lagi saat recovery, operasi yang sudah dibatalkan tidak perlu dibatalkan ulang.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Sifat: CLR bersifat redo-only (perubahan pembatalan tidak pernah di-undo lagi).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Pahami bahwa ukuran log bisa sedikit bertambah saat rollback transaksi besar. 2) Jangan pernah menghapus berkas log WAL aktif secara manual karena berisi CLR dan riwayat transaksi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Transaksi <code>T1</code> memiliki 3 langkah (A, B, C) dan crash saat akan komit. Fase Undo membatalkan C (menulis CLR C) dan B (menulis CLR B), lalu crash terjadi lagi. Saat restart berikutnya, berkat CLR C dan B, sistem langsung melompat ke pembatalan A (menghemat 2 langkah ulang). Latihan: Mengapa tindakan menghapus berkas WAL secara manual untuk mengosongkan disk sangat berbahaya? Jawaban: Karena membuat basis data korup dan tidak dapat pulih konsisten.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas replikasi arsip log jarak jauh (Buku 13-17).</p>
  <h4>Keterkaitan</h4>
  <p>Menutup pembahasan teoritis ketahanan ARIES secara utuh.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghapus manual file di direktori <code>pg_wal</code> ketika kapasitas disk hampir penuh.</p>
  <p><strong>Sumber:</strong> Mohan, C. et al. (1992), ARIES: A Transaction Recovery Method Supporting Fine-Granularity Locking, ACM TODS.</p>
  </details>
  <details>
  <summary><h3>E. Ringkasan Pengaruh Pengaturan Durability terhadap Latensi</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan opsi konfigurasi durability untuk memilih tingkat keamanan sesuai jenis data.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memetakan kebutuhan bisnis ke parameter flush WAL/redo log yang sesuai.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Data kritis (saldo, pembayaran, pesanan): wajib durability penuh dengan <code>fsync</code> pada tiap komit.</li>
    <li>Data sementara (cache log analitik, sesi UI sementara): boleh mempertimbangkan flush tertunda hanya bila kehilangan < 1 detik dapat diterima secara bisnis.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Bandingkan selalu risiko kehilangan data (RPO > 0) terhadap penghematan latensi per komit (biasanya hanya 0,5-3 ms pada SSD modern).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Pisahkan penyimpanan log sementara dari database transaksi utama. 2) Dokumentasikan setiap penyimpangan dari default durability penuh dan minta persetujuan pemilik bisnis.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika SSD lokal memiliki latensi <code>fsync = 1 ms</code>, menonaktifkan flush per komit pada sistem pembayaran hanya menghemat 1 ms per transaksi tetapi membuka risiko kehilangan puluhan transaksi saat crash. Latihan: Untuk layanan log klik anonim yang mengizinkan kehilangan 1 detik data, apakah trade-off flush tiap detik masuk akal? Jawaban: Ya, selama risiko itu terdokumentasi dan disetujui.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas disaster recovery lintas pusat data (Buku 13-17).</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan dasar kehati-hatian sebelum membahas transaksi lintas layanan pada Bab 17.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengorbankan durability tabel buku besar demi menghemat beberapa milidetik latensi.</p>
  <p><strong>Sumber:</strong> PostgreSQL Documentation (current / v17+), Bab 28 (Reliability and the Write-Ahead Log), https://www.postgresql.org/docs/current/wal.html. Kleppmann, M. (2017), Designing Data-Intensive Applications, Bab 7 (Transactions).</p>
  </details>
</details>
<details>
<summary><h2>Bab 17: Pengantar Transaksi Lintas Layanan: 2PC dan Pola Outbox/Saga</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperkenalkan batas transaksi ACID lokal ketika bisnis melibatkan lebih dari satu layanan atau basis data.</p>
  <details>
  <summary><h3>A. Batas ACID Lokal Saat Melibatkan Layanan Eksternal</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa transaksi tunggal tidak bisa membungkus panggilan HTTP atau basis data berbeda.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan cakupan atomicity lokal vs koordinasi lintas layanan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>ACID hanya berlaku penuh di dalam satu instans RDBMS.</li>
    <li>Dual-write naif (tulis ke DB lalu kirim pesan ke broker) rawan tidak konsisten jika aplikasi mati di antara keduanya.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Dual-write problem: <code>COMMIT DB sukses</code> diikuti <code>kirim event gagal</code> meninggalkan dua sistem dalam keadaan berbeda.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Jangan menganggap blok <code>try/catch</code> aplikasi memberi jaminan atomicity lintas jaringan. 2) Pilih pola koordinasi: 2PC (ketat, lokal/cluster terbatas) atau Outbox/Saga (longgar, eventual).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Aplikasi menyimpan pesanan (berhasil) lalu gagal memanggil API notif kurir karena timeout. Dari 1.000 pesanan/hari, bila tingkat gagal jaringan 1%, maka 10 pesanan/hari tidak tercatat di kurir. Latihan: Mengapa membungkus panggilan HTTP kurir di dalam <code>BEGIN..COMMIT</code> tidak menyelesaikan masalah? Jawaban: Karena <code>ROLLBACK</code> DB tidak dapat membatalkan request HTTP yang sudah terlanjur dieksekusi server kurir.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas replikasi basis data lintas node atau konsensus Raft (Buku 13-17).</p>
  <h4>Keterkaitan</h4>
  <p>Menjembatani transaksi tunggal (Bab 1-16) menuju pola Outbox dan studi kasus Indonesia (Bab 18).</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis ke database dan mengirim pesan broker secara berurutan tanpa tabel outbox atau mekanisme rekonsiliasi.</p>
  <p><strong>Sumber:</strong> Kleppmann, M. (2017), Designing Data-Intensive Applications, Bab 7 & Bab 9 (Transactions & Consistency).</p>
  </details>
  <details>
  <summary><h3>B. Konsep Two-Phase Commit (2PC) dan Kelemahannya</h3></summary>
  <p><strong>Catatan:</strong> Mengenal protokol komit atomik dua fase: Prepare dan Commit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengurutkan fase 2PC dan menjelaskan risiko koordinator macet (blocking).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Fase 1 (<em>Prepare</em>): koordinator meminta semua peserta memastikan transaksi siap komit dan menulis log lokal.</li>
    <li>Fase 2 (<em>Commit/Abort</em>): jika seluruh peserta menjawab YES, koordinator mengirim perintah COMMIT; jika satu saja NO, semua ABORT.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kelemahan utama 2PC: bila koordinator mati tepat setelah peserta menjawab YES, peserta tertahan dalam status <em>in-doubt</em> sambil memegang kunci.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Pahami alur pesan Prepare -> Vote -> Commit. 2) Hindari 2PC untuk integrasi HTTP lintas pihak ketiga yang tidak terkendali.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 3 peserta (DB A, DB B, DB C) ikut 2PC. Pada fase Prepare, A=YES, B=YES, C=NO (saldo kurang). Koordinator wajib mengirim ABORT ke A, B, dan C (0 perubahan tersimpan). Latihan: Apa yang terjadi pada kunci baris peserta A jika koordinator mati saat A sudah menjawab YES? Jawaban: Kunci tetap tertahan hingga koordinator pulih atau admin intervensi.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya pengantar konseptual; implementasi XA terdistribusi dan replikasi dibahas di Buku 13-17.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi alasan banyak arsitektur modern memilih pola Outbox dan Saga.</p>
  <h4>Kesalahan umum</h4>
  <p>Menerapkan 2PC lintas API pembayaran eksternal yang tidak mendukung fase prepare.</p>
  <p><strong>Sumber:</strong> Silberschatz, Korth, dan Sudarshan (2020), Database System Concepts, edisi ke-7, Bab 23 (konsep 2PC). Kleppmann, M. (2017), Designing Data-Intensive Applications, Bab 7 & Bab 9 (Transactions & Consistency).</p>
  </details>
  <details>
  <summary><h3>C. Transactional Outbox Pattern Menggunakan Tabel Lokal</h3></summary>
  <p><strong>Catatan:</strong> Menjamin perubahan data dan catatan event tersimpan secara atomik dalam satu transaksi ACID.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu merancang tabel <code>outbox_events</code> yang aman dibaca worker.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Simpan perubahan bisnis dan baris event baru ke tabel <code>outbox_events</code> di dalam satu blok <code>BEGIN..COMMIT</code>.</li>
    <li>Worker terpisah membaca baris berstatus pending memakai <code>FOR UPDATE SKIP LOCKED</code> (Bab 10), mengirim ke layanan tujuan, lalu menandai <code>sent</code>.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jaminan: <em>at-least-once delivery</em> (event tidak hilang, tetapi penerima wajib idempoten).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Tambahkan <code>INSERT INTO outbox_events</code> sebelum <code>COMMIT</code>. 2) Jalankan worker polling dengan <code>SKIP LOCKED</code>. 3) Gunakan <code>event_id</code> unik agar penerima tidak memproses ganda.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Saat pesanan #500 dibuat, tabel <code>orders</code> dan <code>outbox_events</code> sama-sama berubah dalam 1 transaksi (0 risiko hilang). Bila pengiriman ke kurir sempat timeout, worker mencoba ulang hingga sukses. Latihan: Mengapa layanan penerima event wajib bersifat idempoten? Jawaban: Karena pengiriman bersifat at-least-once sehingga event yang sama bisa terkirim lebih dari sekali.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas CDC Debezium atau replikasi log biner (Buku 13-17).</p>
  <h4>Keterkaitan</h4>
  <p>Memanfaatkan kembali <code>SKIP LOCKED</code> dari Bab 10 dan idempotency key dari Bab 14.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghapus baris outbox sebelum konfirmasi sukses diterima dari layanan tujuan.</p>
  <p><strong>Sumber:</strong> Kleppmann, M. (2017), Designing Data-Intensive Applications, Bab 7 & Bab 9 (Transactions & Consistency).</p>
  </details>
  <details>
  <summary><h3>D. Pola Saga: Transaksi Kompensasi Berurutan</h3></summary>
  <p><strong>Catatan:</strong> Memecah transaksi bisnis panjang menjadi rangkaian transaksi lokal dengan aksi pembatalan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu merancang pasangan aksi maju dan aksi kompensasi pada alur pemesanan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Setiap langkah <code>T_i</code> adalah transaksi ACID lokal yang langsung komit.</li>
    <li>Jika langkah <code>T_k</code> gagal, jalankan aksi kompensasi <code>C_{k-1}, ..., C_1</code> secara terbalik.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Catatan penting: Saga tidak memiliki isolasi penuh seperti ACID sehingga status sementara (mis. <code>PENDING</code>) harus terlihat eksplisit oleh pengguna.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Urutkan langkah bisnis dari risiko gagal terendah ke tertinggi. 2) Tulis aksi kompensasi yang idempoten untuk setiap langkah. 3) Simpan mesin status pesanan yang jelas.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Alur tiket: <code>T1</code> reservasi kursi -> <code>T2</code> debit saldo -> <code>T3</code> terbitkan e-tiket. Bila <code>T3</code> gagal, jalankan <code>C2</code> (refund saldo) lalu <code>C1</code> (lepas kursi). Total langkah pemulihan = 2 kompensasi. Latihan: Apakah pembatalan pada Saga memakai <code>ROLLBACK</code> SQL tunggal? Jawaban: Tidak, melainkan transaksi kompensasi baru (mis. baris refund).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas orkestrator workflow terdistribusi berskala besar (Buku 17).</p>
  <h4>Keterkaitan</h4>
  <p>Mendasari penanganan kegagalan lintas pihak pada transaksi pembayaran Indonesia di Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Melupakan penanganan kasus ketika aksi kompensasi sendiri ikut gagal sementara.</p>
  <p><strong>Sumber:</strong> Kleppmann, M. (2017), Designing Data-Intensive Applications, Bab 7 & Bab 9 (Transactions & Consistency).</p>
  </details>
  <details>
  <summary><h3>E. Rekonsiliasi Berkala sebagai Jaring Pengaman Akhir</h3></summary>
  <p><strong>Catatan:</strong> Menyadari bahwa kegagalan teknis tetap membutuhkan pencocokan data berkala.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu merancang kueri rekonsiliasi selisih status antar dua tabel transaksi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Bandingkan total nominal dan daftar ID antara tabel buku besar internal dan tabel outbox/laporan mitra.</li>
    <li>Tandai transaksi yang menggantung (status <code>PENDING</code> melewati ambang waktu) untuk investigasi atau retry otomatis.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Rumus cek harian: <code>selisih = total_internal - total_settlement</code> (target = Rp0).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Jalankan rekonsiliasi memakai snapshot <code>REPEATABLE READ READ ONLY</code> (Bab 7). 2) Kelompokkan transaksi menggantung berdasarkan usia (> 15 menit, > 1 jam). 3) Catat setiap penyesuaian melalui jurnal koreksi baru, bukan <code>DELETE</code>.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada penutupan hari, total mutasi internal = Rp125.000.000 (500 transaksi), sedangkan laporan settlement mitra = Rp124.750.000 (499 transaksi). Ditemukan selisih Rp250.000 (1 transaksi tertahan). Latihan: Mengapa transaksi yang sudah komit tidak boleh dihapus saat koreksi? Jawaban: Karena jejak audit akuntansi wajib memakai entri pembalik/jurnal penyesuaian.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas rekonsiliasi data warehouse lintas klaster (Buku 15-17).</p>
  <h4>Keterkaitan</h4>
  <p>Digunakan kembali pada studi kasus perbankan dan e-commerce di Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya mengandalkan asumsi 0% error tanpa memiliki proses pencocokan harian.</p>
  <p><strong>Sumber:</strong> Kleppmann, M. (2017), Designing Data-Intensive Applications, Bab 7 & Bab 9 (Transactions & Consistency). Bank Indonesia, Informasi Resmi BI-FAST dan QRIS (konsep penyelesaian real-time & idempotensi pembayaran nasional).</p>
  </details>
</details>
<details>
<summary><h2>Bab 18: Studi Kasus Transaksi Perbankan, E-Commerce, dan Pembayaran di Indonesia</h2></summary>
<p><strong>Catatan:</strong> Bab ini menerapkan konsep ACID, isolation level, penguncian, dan idempotensi pada konteks operasional nyata di Indonesia.</p>
  <details>
  <summary><h3>A. Buku Besar Ganda (Double-Entry Ledger) untuk Perbankan dan Fintech</h3></summary>
  <p><strong>Catatan:</strong> Merancang transfer saldo yang selalu seimbang dan dapat diaudit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memodelkan transfer sebagai dua entri jurnal (debit dan kredit) dalam satu transaksi atomik.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Setiap mutasi wajib menulis pasangan baris jurnal (<code>debit</code> dan <code>kredit</code>) berjumlah nol secara bersih.</li>
    <li>Kunci kedua akun dengan urutan ID menaik (<code>ORDER BY id FOR UPDATE</code>) untuk mencegah deadlock.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Invarian akuntansi: <code>SUM(kredit) - SUM(debit) = 0</code> untuk setiap <code>tx_id</code>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Masukkan header transaksi unik. 2) Kunci akun asal dan tujuan berurutan. 3) Verifikasi saldo >= nominal transfer + biaya. 4) Sisipkan 2 baris jurnal dan perbarui saldo cached.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Transfer Rp250.000 ditambah biaya BI-FAST Rp2.500 mendebit nasabah Rp252.500, mengkredit penerima Rp250.000, dan mengkredit akun pendapatan biaya Rp2.500. Total kredit = Rp252.500, sama dengan debit. Latihan: Jika debit dan kredit dicatat di dua transaksi terpisah lalu listrik padam di antaranya, invarian mana yang rusak? Jawaban: Keseimbangan buku besar (jumlah debit tidak sama dengan kredit).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas regulasi pelaporan OJK secara hukum maupun replikasi antar pusat data.</p>
  <h4>Keterkaitan</h4>
  <p>Menggabungkan atomicity (Bab 1-2), lock ordering (Bab 13), dan cek saldo aman (Bab 6).</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya meng-update kolom <code>saldo</code> langsung tanpa menyimpan riwayat jurnal mutasi yang immutable.</p>
  <p><strong>Sumber:</strong> Bank Indonesia, Informasi Resmi BI-FAST dan QRIS (konsep penyelesaian real-time & idempotensi pembayaran nasional). PostgreSQL Documentation (current / v17+), Bab 13.2 (Transaction Isolation), https://www.postgresql.org/docs/current/transaction-iso.html.</p>
  </details>
  <details>
  <summary><h3>B. Penanganan Flash Sale E-Commerce Tanpa Oversell</h3></summary>
  <p><strong>Catatan:</strong> Menjaga stok barang tetap >= 0 saat ribuan pembeli menyerbu secara bersamaan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih kombinasi pembaruan atomik dan batas reservasi waktu.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Gunakan <code>UPDATE produk SET stok = stok - :qty WHERE id = :id AND stok >= :qty RETURNING stok</code>.</li>
    <li>Pisahkan status stok fisik dan stok reservasi sementara (mis. batas bayar 15 menit) agar barang batal otomatis kembali tersedia.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Syarat pencegahan oversell: pengecekan kecukupan stok dan pengurangan stok wajib berada di satu pernyataan atomik atau di bawah kunci baris.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Potong stok atomik saat checkout. 2) Bila gagal (0 baris terubah), langsung tolak dengan pesan stok habis. 3) Jadwalkan job pembersih reservasi kedaluwarsa memakai <code>SKIP LOCKED</code>.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Tersedia 50 unit ponsel promo dan 500 permintaan checkout datang dalam 2 detik. Dengan <code>UPDATE</code> atomik bersyarat, tepat 50 transaksi mengembalikan <code>rowcount = 1</code> (stok akhir = 0) dan 450 permintaan mendapat <code>rowcount = 0</code> (0 oversell). Latihan: Berapa stok akhir jika aplikasi memakai <code>SELECT stok</code> lalu <code>UPDATE</code> tanpa syarat <code>WHERE stok >= qty</code>? Jawaban: Berpotensi negatif (oversell).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas antrean Redis atau CDN di depan API (Buku 10-12).</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan pembaruan atomik (Bab 6) dan <code>SKIP LOCKED</code> (Bab 10).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengunci seluruh tabel produk saat flash sale sehingga transaksi kategori lain ikut lumpuh.</p>
  <p><strong>Sumber:</strong> PostgreSQL Documentation (current / v17+), Bab 13.2 (Transaction Isolation), https://www.postgresql.org/docs/current/transaction-iso.html. MySQL 8.4 Reference Manual, Bagian 17.7 (InnoDB Locking and Transaction Model).</p>
  </details>
  <details>
  <summary><h3>C. Transaksi Pembayaran QRIS dan Idempotency Callback</h3></summary>
  <p><strong>Catatan:</strong> Menangani notifikasi pembayaran (webhook) yang bisa datang ganda atau terlambat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memastikan pesanan hanya ditandai lunas sekali meskipun callback QRIS masuk berkali-kali.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penyedia pembayaran dapat mengirim ulang webhook sukses bila jaringan lambat.</li>
    <li>Gunakan constraint <code>UNIQUE(provider_ref)</code> dan transisi status bersyarat (<code>WHERE status = 'UNPAID'</code>).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pola aman: <code>UPDATE orders SET status = 'PAID' WHERE id = :id AND status = 'UNPAID' RETURNING id;</code>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Validasi tanda tangan webhook sebelum membuka transaksi. 2) Catat <code>provider_ref</code> unik ke tabel log pembayaran. 3) Ubah status pesanan hanya jika masih <code>UNPAID</code>. 4) Masukkan event pemenuhan pesanan ke tabel outbox.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: QRIS sebesar Rp75.000 berhasil dibayar, namun webhook masuk 3 kali karena timeout jaringan. Panggilan ke-1 mengubah status ke <code>PAID</code> (<code>rowcount = 1</code>) dan memicu pengiriman barang; panggilan ke-2 dan ke-3 mendapat <code>rowcount = 0</code> sehingga hanya membalas HTTP 200 OK tanpa mengirim barang ganda. Latihan: Mengapa panggilan webhook ke-2 tetap harus dibalas sukses (HTTP 200)? Jawaban: Agar gateway berhenti mengirim ulang notifikasi yang sebenarnya sudah diproses.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas spesifikasi enkripsi QRIS atau protokol jaringan payment gateway.</p>
  <h4>Keterkaitan</h4>
  <p>Menggabungkan idempotency key (Bab 14) dengan pola outbox (Bab 17).</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya mengecek <code>if order.status != 'PAID'</code> di kode aplikasi tanpa guard <code>WHERE status = 'UNPAID'</code> di SQL.</p>
  <p><strong>Sumber:</strong> Bank Indonesia, Informasi Resmi BI-FAST dan QRIS (konsep penyelesaian real-time & idempotensi pembayaran nasional). Kleppmann, M. (2017), Designing Data-Intensive Applications, Bab 7 & Bab 9 (Transactions & Consistency).</p>
  </details>
  <details>
  <summary><h3>D. Simulasi Transfer BI-FAST: Status Pending, Retry, dan Settlement</h3></summary>
  <p><strong>Catatan:</strong> Memodelkan transaksi lintas bank yang memiliki jeda konfirmasi jaringan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu merancang pemindahan dana dua tahap (hold lalu settle/release) agar saldo aman.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Tahap 1 (lokal, atomik): pindahkan dana dari <code>saldo_tersedia</code> ke <code>saldo_ditahan</code> (status <code>PENDING</code>).</li>
    <li>Tahap 2 (setelah konfirmasi bank tujuan): bila sukses, kurangi <code>saldo_ditahan</code> permanen (<code>SETTLED</code>); bila gagal pasti, kembalikan ke <code>saldo_tersedia</code> (<code>RELEASED</code>).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Invarian dana: <code>saldo_tersedia + saldo_ditahan = total_saldo_nasabah</code> selama transaksi berlangsung.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Jangan langsung menganggap timeout jaringan sebagai gagal pasti. 2) Tahan dana sementara dengan kunci idempotensi. 3) Lakukan cek status akhir atau rekonsiliasi sebelum mengembalikan dana.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Saldo awal Rp1.000.000, transfer BI-FAST Rp400.000 (+ biaya Rp2.500). Saat tahap 1 selesai, <code>saldo_tersedia = Rp597.500</code> dan <code>saldo_ditahan = Rp402.500</code> (jumlah tetap Rp1.000.000). Jika bank tujuan mengonfirmasi sukses, dana ditahan diselesaikan. Latihan: Apa risiko jika aplikasi langsung mengembalikan dana saat request HTTP timeout tanpa mengecek status di bank tujuan? Jawaban: Dana bisa terkirim ke penerima sementara saldo pengirim sudah dikembalikan (double spend).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas protokol ISO 20022 atau SLA operasional Bank Indonesia secara penuh.</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan prinsip status transaksi (Bab 1), Saga (Bab 17), dan rekonsiliasi (Bab 17).</p>
  <h4>Kesalahan umum</h4>
  <p>Menghapus catatan transfer <code>PENDING</code> saat terjadi timeout jaringan sementara.</p>
  <p><strong>Sumber:</strong> Bank Indonesia, Informasi Resmi BI-FAST dan QRIS (konsep penyelesaian real-time & idempotensi pembayaran nasional). Kleppmann, M. (2017), Designing Data-Intensive Applications, Bab 7 & Bab 9 (Transactions & Consistency).</p>
  </details>
  <details>
  <summary><h3>E. Audit Konsistensi Pajak PPN dan Pembulatan pada Faktur E-Commerce</h3></summary>
  <p><strong>Catatan:</strong> Menjaga ketepatan angka desimal dan pembulatan atomik dalam satu transaksi checkout.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghindari selisih pembulatan antara subtotal item dan total tagihan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Gunakan tipe numerik presisi pasti (<code>NUMERIC/DECIMAL</code>), bukan <code>FLOAT/DOUBLE</code>.</li>
    <li>Simpan seluruh item faktur, diskon, pajak, dan total akhir dalam satu transaksi agar faktur tidak pernah setengah terisi.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Aturan audit: <code>total_tagihan = SUM(subtotal_item) - diskon + pajak + ongkir</code>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Hitung seluruh komponen memakai tipe desimal tetap. 2) Terapkan aturan pembulatan yang konsisten di satu fungsi. 3) Simpan header dan detail faktur secara atomik dalam satu <code>BEGIN..COMMIT</code>.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pesanan berisi 3 item masing-masing Rp33.333,33. Jika dihitung memakai <code>NUMERIC(12,2)</code> dalam 1 transaksi, subtotal = Rp99.999,99 dan dapat diaudit presisi; dengan <code>FLOAT</code> bisa muncul artefak biner seperti <code>99999.98999999999</code>. Latihan: Mengapa header dan seluruh baris detail faktur wajib dibuat dalam satu transaksi? Jawaban: Agar tidak muncul faktur yatim tanpa detail item atau total tidak cocok saat crash.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas kebijakan tarif perpajakan nasional secara hukum.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup seluruh rangkaian studi kasus transaksi Indonesia sebelum bab pengujian dan audit.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpan nominal mata uang Rupiah atau pajak memakai tipe data floating point.</p>
  <p><strong>Sumber:</strong> PostgreSQL Documentation (current / v17+), Bab 13.2 (Transaction Isolation), https://www.postgresql.org/docs/current/transaction-iso.html. MySQL 8.4 Reference Manual, Bagian 17.7 (InnoDB Locking and Transaction Model).</p>
  </details>
</details>
<details>
<summary><h2>Bab 19: Audit Konkurensi, Pengujian Beban Paralel, dan Daftar Periksa Siap Produksi</h2></summary>
<p><strong>Catatan:</strong> Bab penutup ini menyajikan metodologi verifikasi nyata agar jaminan transaksi terbukti sebelum rilis produksi.</p>
  <details>
  <summary><h3>A. Pengujian Dua Sesi SQL Paralel untuk Mereproduksi Anomali</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan secara empiris perilaku isolation level pada RDBMS yang dipakai.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjalankan uji manual dua terminal (<code>Sesi A</code> dan <code>Sesi B</code>) untuk menguji anomali.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Gunakan dua koneksi psql/mysql terpisah dengan langkah interleaving bergantian.</li>
    <li>Uji skenario dirty read, non-repeatable read, phantom read, lost update, dan write skew.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Prinsip uji: tulis urutan waktu eksplisit (t1, t2, t3, t4) dan bandingkan nilai aktual vs nilai ekspektasi invarian.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Buka Sesi A dan Sesi B dengan <code>BEGIN ISOLATION LEVEL ...</code>. 2) Jalankan baca di A, ubah dan komit di B, lalu baca ulang di A. 3) Catat apakah muncul error <code>40001</code>, tunggu kunci, atau nilai berubah.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Menguji skenario dokter jaga (minimal 1 aktif) di dua sesi <code>REPEATABLE READ</code> PostgreSQL: t1 A baca 2, t2 B baca 2, t3 A matikan dokter 1, t4 B matikan dokter 2, t5 keduanya komit -> hasil akhir 0 dokter aktif (write skew terbukti). Mengulang dengan <code>SERIALIZABLE</code> menghasilkan 1 dokter aktif dan 1 error <code>40001</code>. Latihan: Jika ada 5 skenario anomali utama, berapa skenario yang wajib diuji ulang setiap kali pindah versi mayor atau ganti RDBMS? Jawaban: Seluruh 5 skenario.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas alat benchmark disk atau jaringan.</p>
  <h4>Keterkaitan</h4>
  <p>Memverifikasi secara langsung seluruh teori Bab 5 hingga Bab 8.</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya melakukan unit test tunggal (single-threaded) lalu mengasumsikan kode aman dari race condition.</p>
  <p><strong>Sumber:</strong> PostgreSQL Documentation (current / v17+), Bab 13.2 (Transaction Isolation), https://www.postgresql.org/docs/current/transaction-iso.html. MySQL 8.4 Reference Manual, Bagian 17.7 (InnoDB Locking and Transaction Model).</p>
  </details>
  <details>
  <summary><h3>B. Uji Beban Konkuren Otomatis dengan pgbench atau Skrip Paralel</h3></summary>
  <p><strong>Catatan:</strong> Menembak puluhan koneksi simultan pada baris panas untuk memancing race condition.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu merancang skrip uji paralel yang memverifikasi invarian total saldo setelah ribuan transaksi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Gunakan <code>pgbench</code> (PostgreSQL) atau thread pool paralel Python/Go untuk menjalankan ratusan transfer acak bersamaan.</li>
    <li>Setelah uji selesai, verifikasi <code>SUM(saldo)</code> akhir persis sama dengan <code>SUM(saldo)</code> awal.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Metrik wajib: throughput (TPS), latensi p95/p99, jumlah error <code>40001</code>/<code>40P01</code>, dan selisih invarian (harus 0).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Inisialisasi 100 akun dengan saldo masing-masing Rp1.000.000 (total Rp100.000.000). 2) Jalankan 10.000 transfer acak dengan 20 worker paralel. 3) Periksa total saldo akhir dan jumlah saldo negatif (harus 0).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dari 10.000 transfer acak paralel pada 20 worker, jika muncul 12 error <code>40P01</code> (deadlock) yang seluruhnya berhasil di-retry dan total saldo tetap Rp100.000.000 (0 akun negatif), integritas transaksi terbukti lulus. Latihan: Jika saldo akhir berubah menjadi Rp99.500.000 setelah uji beban, apa yang terindikasi? Jawaban: Terjadi anomali lost update atau transaksi tidak atomik.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pengujian beban penuh di lapisan CDN/load balancer.</p>
  <h4>Keterkaitan</h4>
  <p>Menguji ketangguhan lock ordering (Bab 13) dan logika retry (Bab 14).</p>
  <h4>Kesalahan umum</h4>
  <p>Menjalankan uji beban hanya untuk mengukur TPS tanpa memverifikasi kebenaran invarian data setelahnya.</p>
  <p><strong>Sumber:</strong> PostgreSQL Documentation (current / v17+), Bab 13.2 (Transaction Isolation), https://www.postgresql.org/docs/current/transaction-iso.html.</p>
  </details>
  <details>
  <summary><h3>C. Pemantauan Metrik Transaksi dan Penguncian di Produksi</h3></summary>
  <p><strong>Catatan:</strong> Mendeteksi potensi gangguan konkurensi sebelum berujung downtime.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan ambang batas peringatan (alert) untuk metrik transaksi utama.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>PostgreSQL: pantau <code>pg_stat_activity</code> (lama transaksi, <code>idle in transaction</code>), <code>pg_locks</code>, dead tuple, serta <code>age(datfrozenxid)</code>.</li>
    <li>MySQL InnoDB: pantau <code>INNODB_TRX</code>, <code>data_locks</code>, <code>Innodb_row_lock_waits</code>, dan history list length.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Indikator bahaya awal: jumlah transaksi <code>idle in transaction</code> > 5 menit, antrean lock wait meningkat tajam, atau abort rate <code>40001</code> melonjak > 5%.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Buat dasbor harian untuk metrik transaksi dan kunci. 2) Pasang peringatan otomatis untuk transaksi macet > 60 detik. 3) Aktifkan <code>log_lock_waits = on</code> untuk menangkap penyebab lambat.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika peringatan mendeteksi 1 transaksi <code>idle in transaction</code> berusia 18 menit menahan kunci baris di jam sibuk, tim dapat segera menelusuri endpoint aplikasi yang lupa menutup koneksi sebelum pool habis. Latihan: Mengapa lonjakan <code>history list length</code> di InnoDB atau <code>n_dead_tup</code> di PostgreSQL perlu dipantau? Jawaban: Karena menandakan transaksi lama menghambat pembersihan versi lama MVCC.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas arsitektur observabilitas seperti Prometheus/Grafana secara mendalam (Buku 10-12).</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan teori MVCC (Bab 9) dan log deadlock (Bab 13) dengan operasi harian.</p>
  <h4>Kesalahan umum</h4>
  <p>Baru memeriksa statistik kunci hanya setelah seluruh aplikasi mengalami timeout total.</p>
  <p><strong>Sumber:</strong> PostgreSQL Documentation (current / v17+), Bab 13.2 (Transaction Isolation), https://www.postgresql.org/docs/current/transaction-iso.html. MySQL 8.4 Reference Manual, Bagian 17.7 (InnoDB Locking and Transaction Model).</p>
  </details>
  <details>
  <summary><h3>D. Daftar Periksa (Checklist) Tinjauan Kode Transaksi</h3></summary>
  <p><strong>Catatan:</strong> Panduan ringkas bagi pengembang saat melakukan code review fitur berbasis transaksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengevaluasi keamanan kode transaksi secara sistematis sebelum digabung ke cabang utama.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pastikan tidak ada panggilan HTTP/email/upload file di dalam blok <code>BEGIN..COMMIT</code>.</li>
    <li>Pastikan setiap pola read-modify-write memakai pembaruan atomik, OCC versi, <code>FOR UPDATE</code>, atau <code>SERIALIZABLE</code>.</li>
    <li>Pastikan ID baris dikunci dalam urutan menaik dan aplikasi menangani retry error <code>40001</code>/<code>40P01</code>.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Target audit: 0 panggilan jaringan eksternal di dalam transaksi, 100% endpoint mutasi kritis memiliki idempotency key, dan 100% mutasi saldo memakai tipe <code>NUMERIC</code>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Periksa batas awal dan akhir transaksi. 2) Periksa isolation level eksplisit dan timeout kunci. 3) Verifikasi adanya pengujian skenario konkuren.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada review 10 endpoint baru, ditemukan 2 endpoint memanggil API pihak ketiga di dalam transaksi dan 1 endpoint belum memakai idempotency key (kepatuhan awal 70%). Setelah perbaikan, seluruh 10 endpoint memenuhi standar (100%). Latihan: Berapa panggilan API eksternal yang diizinkan di dalam blok transaksi SQL kritis? Jawaban: 0 panggilan.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menggantikan audit keamanan aplikasi menyeluruh (SQL injection dibahas di Buku 01).</p>
  <h4>Keterkaitan</h4>
  <p>Merangkum praktik terbaik dari Bab 1 sampai Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengandalkan asumsi default framework ORM tanpa melihat batas transaksi SQL yang benar-benar dibuka.</p>
  <p><strong>Sumber:</strong> PostgreSQL Documentation (current / v17+), Bab 13.2 (Transaction Isolation), https://www.postgresql.org/docs/current/transaction-iso.html. Kleppmann, M. (2017), Designing Data-Intensive Applications, Bab 7 & Bab 9 (Transactions & Consistency).</p>
  </details>
  <details>
  <summary><h3>E. Penutup dan Transisi Menuju Desain Skema &amp; Normalisasi (Buku 05)</h3></summary>
  <p><strong>Catatan:</strong> Menempatkan penguasaan transaksi dalam peta besar rumpun Basis Data Relasional dan SQL.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu merangkum fondasi transaksi yang telah dikuasai dan bersiap menuju normalisasi skema.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Buku 04 menuntaskan fondasi transaksi tunggal: ACID, isolation level, MVCC, penguncian, deadlock, WAL/ARIES, outbox/saga konseptual, dan studi kasus Indonesia.</li>
    <li>Langkah berikutnya pada rumpun ini adalah merancang struktur tabel yang minim anomali pembaruan melalui normalisasi dan ERD (Buku 05).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Prinsip sambungan: skema yang ter-normalisasi dengan baik memperkecil ukuran transaksi, menurunkan risiko kontensi baris, dan menyederhanakan penjagaan konsistensi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Simpan templat uji paralel dan checklist Bab 19 sebagai standar tim. 2) Lanjutkan ke Buku 05 untuk mempelajari dependensi fungsional, 1NF-BCNF, dan pemodelan relasional.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Setelah seluruh 19 bab dan 97 subbab dikuasai, tim dapat merancang transfer saldo atomik tanpa deadlock, menghitung throughput group commit, serta memvalidasi invarian pada 10.000 transaksi paralel. Latihan: Topik apa yang sengaja dikecualikan dari Buku 04 dan dibahas di Buku 13-17? Jawaban: Replikasi basis data lintas node.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas materi lanjutan Buku 05 (normalisasi/ERD), Buku 06 (view/trigger/stored procedure), maupun Buku 13-17 (replikasi).</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan akhir Buku 04 dengan awal Buku 05 dalam rumpun Basis Data Relasional dan SQL.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencampuradukkan masalah anomali normalisasi skema (redundansi data) dengan anomali isolasi konkurensi.</p>
  <p><strong>Sumber:</strong> Silberschatz, Korth, dan Sudarshan (2020), Database System Concepts, edisi ke-7, Bab 23 (konsep 2PC). Kleppmann, M. (2017), Designing Data-Intensive Applications, Bab 7 & Bab 9 (Transactions & Consistency).</p>
  </details>
</details>
