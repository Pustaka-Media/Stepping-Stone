<h1>DDL dan DML: CREATE, ALTER, INSERT</h1>

<h2>Daftar Bab Buku 02</h2>

<p><strong>Batas Cakupan:</strong> DDL (CREATE TABLE, ALTER, DROP, TRUNCATE; tipe data; constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT; sequence/identity; partisi deklaratif) dan DML (INSERT, UPDATE, DELETE, UPSERT, MERGE, RETURNING/OUTPUT, bulk load); aplikasi (desain skema, migrasi tanpa downtime, keamanan dan audit perubahan). TIDAK membahas SQL query (SELECT, JOIN, subquery, GROUP BY, Window Functions; dibahas di Buku 01), indeks dan tuning EXPLAIN (Buku 03), transaksi ACID dan isolasi (Buku 04), normalisasi/ERD (Buku 05), serta view, trigger, dan stored procedure (Buku 06).</p>


<details>
<summary><h2>Bab 1: Peta DDL dan DML dalam Standar ISO/IEC 9075</h2></summary>
<p><strong>Catatan:</strong> Bab ini memetakan kedudukan DDL dan DML dalam taksonomi subbahasa SQL tanpa membahas kueri pembacaan data.</p>
  <details>
  <summary><h3>A. Taksonomi Subbahasa SQL: DDL, DML, DCL, dan TCL</h3></summary>
  <p><strong>Catatan:</strong> Membedakan subbahasa SQL berdasarkan objek yang dimanipulasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengklasifikasikan perintah SQL ke dalam DDL, DML, DCL, atau TCL beserta implikasi perubahan katalognya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemisahan definisi skema (DDL) dan manipulasi baris (DML) dalam ISO/IEC 9075.</li>
    <li>Perbandingan dampak DDL terhadap metadata katalog sistem dibanding DML terhadap isi tabel.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>DDL (Data Definition Language): perintah pengubah struktur skema (<code>CREATE</code>, <code>ALTER</code>, <code>DROP</code>, <code>TRUNCATE</code>). DML (Data Manipulation Language): perintah pengubah baris (<code>INSERT</code>, <code>UPDATE</code>, <code>DELETE</code>, <code>MERGE</code>). Katalog sistem: repositori metadata internal.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Identifikasi objek target (skema/tabel vs baris). 2) Jika mengubah metadata/struktur, golongkan DDL; jika mengubah baris data, golongkan DML. 3) Cek apakah perintah mengelola hak akses (DCL) atau batas transaksi (TCL).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dari 10 perintah SQL (3 <code>CREATE</code>, 2 <code>ALTER</code>, 1 <code>DROP</code>, 2 <code>INSERT</code>, 1 <code>UPDATE</code>, 1 <code>DELETE</code>), terdapat 6 perintah DDL (60%) dan 4 perintah DML (40%). Latihan: Kelompokkan <code>TRUNCATE TABLE log_akses;</code> dan <code>DELETE FROM log_akses;</code> berdasarkan katalog vs baris. Jawaban: <code>TRUNCATE</code> adalah DDL karena mereset alokasi halaman penyimpanan tabel, sedangkan <code>DELETE</code> adalah DML karena menghapus baris satu per satu.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas perintah DCL (<code>GRANT/REVOKE</code>) secara rinci, tidak membahas kontrol transaksi (<code>COMMIT/ROLLBACK</code>, dibahas di Buku 04), serta tidak membahas kueri <code>SELECT</code> (Buku 01).</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi fondasi bagi seluruh bab DDL (Bab 2 hingga 10) dan DML (Bab 11 hingga 16) pada buku ini.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira <code>TRUNCATE</code> sama dengan <code>DELETE</code> tanpa klausa <code>WHERE</code>, padahal dampak katalog dan pemulihan lognya berbeda.</p>
  <p><strong>Sumber:</strong> ISO/IEC 9075-2:2023 (SQL/Foundation), Bagian 11 (Schema Definition) dan Bagian 14 (Data Manipulation).</p>
  </details>
  <details>
  <summary><h3>B. Siklus Hidup Objek dan Transaksi Implisit DDL</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan perilaku komit implisit DDL di berbagai mesin basis data.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan mesin basis data yang mendukung DDL transaksional dan yang memicu komit implisit.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbedaan DDL transaksional pada PostgreSQL dan SQL Server dibanding komit implisit pada MySQL InnoDB dan Oracle.</li>
    <li>Risiko kegagalan di tengah skrip migrasi multi-pernyataan pada mesin non-transaksional DDL.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Komit implisit (implicit commit): penyimpanan permanen otomatis atas transaksi aktif sebelum dan sesudah pernyataan DDL dijalankan. Atomisitas skema: kemampuan membatalkan perubahan struktur bila terjadi galat.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Cek dokumentasi RDBMS target terkait DDL transaksional. 2) Pada mesin dengan komit implisit, urutkan DDL secara idempoten (gunakan <code>IF EXISTS</code> / <code>IF NOT EXISTS</code>). 3) Rencanakan skrip kompensasi (rollback manual) untuk tiap langkah.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Skrip migrasi memiliki 4 langkah DDL berurutan; langkah ke-3 gagal. Pada PostgreSQL dalam blok transaksi, 0 dari 4 perubahan tersimpan (semua batal). Pada MySQL, langkah 1 dan 2 sudah terkomit permanen sehingga 2 perubahan tertinggal. Latihan: Jika skrip berisi 5 pernyataan DDL dan langkah ke-4 gagal di MySQL, berapa langkah yang sudah terkomit? Jawaban: 3 langkah pertama telah terkomit secara implisit.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas mekanisme penguncian ACID dan level isolasi transaksi secara mendalam (dibahas di Buku 04).</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan pembaca untuk Bab 9 (evolusi skema) dan Bab 17 (strategi migrasi produksi).</p>
  <p><strong>Sumber:</strong> MySQL 8.4 Reference Manual, Bab 15.1 (Data Definition Statements) dan Bab 15.2 (Data Manipulation Statements). PostgreSQL 19 Documentation, Bab 5 (Data Definition: 5.1-5.8) dan referensi CREATE/ALTER TABLE.</p>
  </details>
  <details>
  <summary><h3>C. Kepatuhan Standar ISO/IEC 9075:2023 dan Variasi Dialek</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan sintaks standar terhadap ekstensi vendor utama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali perbedaan portabilitas sintaks DDL/DML antara standar ISO dan implementasi PostgreSQL, MySQL, SQL Server, serta SQLite.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbedaan tipe identitas otomatis (<code>GENERATED AS IDENTITY</code>, <code>AUTO_INCREMENT</code>, <code>IDENTITY(1,1)</code>, <code>AUTOINCREMENT</code>).</li>
    <li>Variasi perilaku DDL untuk pengubahan kolom dan penanganan batasan pada dialek populer.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Portabilitas skema: tingkat keberhasilan menjalankan skrip DDL/DML yang sama di beberapa RDBMS tanpa modifikasi. Fitur opsional standar: klausa ISO/IEC 9075 yang tidak wajib diimplementasikan penuh oleh setiap vendor.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Gunakan sintaks standar ISO bila tersedia (misalnya <code>GENERATED BY DEFAULT AS IDENTITY</code>). 2) Dokumentasikan deviasi dialek pada berkas spesifikasi skema. 3) Hindari kata kunci khusus vendor pada lapisan inti model data.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dari 5 fitur (<code>CREATE TABLE</code>, <code>PRIMARY KEY</code>, <code>FOREIGN KEY</code>, <code>CHECK</code>, <code>MERGE</code>), SQLite tidak mendukung <code>MERGE</code> secara native sehingga portabilitasnya 4/5 (80%). Latihan: Identifikasi 2 perintah DML di MySQL yang tidak persis mengikuti sintaks ISO standar. Jawaban: <code>INSERT ... ON DUPLICATE KEY UPDATE</code> dan <code>INSERT IGNORE</code>.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membandingkan arsitektur penyimpanan internal mesin atau optimizer kueri (Buku 03).</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi acuan komparasi lintas dialek untuk seluruh contoh DDL/DML dari Bab 2 hingga Bab 16.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengasumsikan skrip DDL yang berjalan mulus di PostgreSQL akan langsung lolos di MySQL tanpa penyesuaian sintaks dan tipe data.</p>
  <p><strong>Sumber:</strong> ISO/IEC 9075-2:2023 (SQL/Foundation), Bagian 11 (Schema Definition) dan Bagian 14 (Data Manipulation). SQLite 3 Documentation (CREATE TABLE, ALTER TABLE, Foreign Key Support, Strict Tables).</p>
  </details>
  <details>
  <summary><h3>D. Peran Katalog Sistem dan Kamus Data</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan bagaimana RDBMS menyimpan definisi tabel dan batasan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan fungsi katalog sistem (<code>information_schema</code>) sebagai tempat pencatatan hasil DDL.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Struktur metadata inti: daftar tabel, definisi kolom, tipe data, dan batasan integritas.</li>
    <li>Hubungan antara perintah DDL dengan pembaruan otomatis pada tabel katalog.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kamus data (data dictionary): kumpulan metadata yang dikelola RDBMS tentang objek basis data. <code>information_schema</code>: skema baca-saja standar ISO/IEC 9075 yang memaparkan metadata secara portabel.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Setiap <code>CREATE/ALTER/DROP</code> memvalidasi hak akses dan aturan penamaan. 2) Mesin memperbarui baris metadata di katalog internal. 3) Perubahan langsung tercermin pada tampilan katalog <code>information_schema</code>.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Membuat 1 tabel dengan 6 kolom, 1 <code>PRIMARY KEY</code>, dan 2 <code>FOREIGN KEY</code> menambahkan 1 entri tabel, 6 entri kolom, dan 3 entri batasan (total 10 catatan metadata inti). Latihan: Berapa entri kolom dan batasan yang bertambah jika ditambah 1 kolom <code>UNIQUE</code>? Jawaban: 1 entri kolom dan 1 entri batasan baru (total menjadi 12 catatan).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas penulisan kueri <code>SELECT</code> kompleks ke <code>information_schema</code> (Buku 01) maupun tampilan kustom (Buku 06).</p>
  <h4>Keterkaitan</h4>
  <p>Mendukung pemahaman penghapusan berantai dan dependensi objek pada Bab 10.</p>
  <p><strong>Sumber:</strong> Silberschatz, Korth, dan Sudarshan (2020), Database System Concepts, edisi ke-7, Bab 3 (Introduction to SQL).</p>
  </details>
  <details>
  <summary><h3>E. Prinsip Desain Skema Berorientasi Integritas</h3></summary>
  <p><strong>Catatan:</strong> Menempatkan integritas data di lapisan basis data melalui DDL.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu merumuskan alasan penegakan aturan bisnis inti melalui batasan DDL daripada hanya di kode aplikasi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Konsep pertahanan berlapis antara validasi aplikasi dan batasan integritas basis data.</li>
    <li>Dampak biaya perbaikan data kotor jika integritas tidak dijaga sejak <code>CREATE TABLE</code>.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Integritas deklaratif: aturan validitas data yang dinyatakan langsung dalam skema (<code>NOT NULL</code>, <code>CHECK</code>, <code>UNIQUE</code>, <code>PRIMARY KEY</code>, <code>FOREIGN KEY</code>) dan ditegakkan otomatis oleh RDBMS.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Identifikasi aturan invarian data (harus selalu benar di semua aplikasi). 2) Terjemahkan menjadi batasan DDL. 3) Tangani kode galat pelanggaran batasan di lapisan aplikasi secara terstruktur.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika 3 layanan mikro menulis ke tabel <code>pesanan</code> dan 1 layanan lupa memvalidasi <code>total >= 0</code>, dengan laju 100 transaksi negatif/hari akan tercipta 3.000 baris rusak dalam 30 hari. Dengan batasan <code>CHECK (total >= 0)</code>, baris rusak menjadi 0. Latihan: Sebutkan 2 aturan yang cocok ditegakkan dengan DDL dibanding hanya di aplikasi. Jawaban: keunikan alamat email (<code>UNIQUE</code>) dan keberadaan ID pelanggan (<code>FOREIGN KEY</code>).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas normalisasi 1NF hingga BCNF atau diagram ERD (dibahas di Buku 05).</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan konsep awal Bab 1 dengan penerapan teknis batasan pada Bab 6, 7, dan 8.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyerahkan seluruh validasi integritas ke kode aplikasi dengan alasan fleksibilitas, padahal membuka celah inkonsistensi dari skrip perbaikan manual.</p>
  <p><strong>Sumber:</strong> C. J. Date (2004), An Introduction to Database Systems, edisi ke-8, Bagian II (Relational Model & Integrity).</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Pembuatan Database, Skema, dan Ruang Nama</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas hierarki katalog, pembuatan database, skema logis, penamaan pengenal, serta pengaturan collation.</p>
  <details>
  <summary><h3>A. Hierarki Katalog, Skema, dan Objek dalam SQL</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan struktur tiga tingkat <code>catalog.schema.table</code>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memetakan hierarki objek pada PostgreSQL, SQL Server, MySQL, dan SQLite.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbedaan konsep database dan schema antara PostgreSQL/SQL Server dengan MySQL (di mana <code>SCHEMA</code> setara <code>DATABASE</code>).</li>
    <li>Aturan resolusi nama objek melalui <code>search_path</code> atau skema bawaan.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Katalog (catalog): wadah tertinggi database. Skema (schema): ruang nama logis pengelompok tabel dan objek. Nama terualifikasi penuh: format <code>katalog.skema.objek</code>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Tentukan batas isolasi fisik (database terpisah) vs batas isolasi logis (skema terpisah). 2) Kelompokkan tabel per domain bisnis dalam skema. 3) Gunakan nama berkualifikasi skema pada skrip migrasi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sistem ERP memiliki 4 skema (<code>keuangan</code>, <code>sdm</code>, <code>gudang</code>, <code>penjualan</code>) dengan rata-rata 12 tabel per skema, menghasilkan 48 tabel terorganisasi tanpa benturan nama seperti <code>kategori</code>. Latihan: Jika tabel <code>pelanggan</code> ada di skema <code>penjualan</code> dan <code>arsip</code>, bagaimana cara menulis nama agar tidak ambigu? Jawaban: Gunakan <code>penjualan.pelanggan</code> dan <code>arsip.pelanggan</code>.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas manajemen hak akses lintas skema secara rinci (DCL) maupun federasi basis data terdistribusi.</p>
  <h4>Keterkaitan</h4>
  <p>Prasyarat bagi penempatan tabel yang rapi pada Bab 4.</p>
  <p><strong>Sumber:</strong> PostgreSQL 19 Documentation, Bab 5 (Data Definition: 5.1-5.8) dan referensi CREATE/ALTER TABLE.</p>
  </details>
  <details>
  <summary><h3>B. Sintaks CREATE DATABASE dan Parameter Dasar</h3></summary>
  <p><strong>Catatan:</strong> Membuat basis data baru dengan encoding dan locale yang tepat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu merancang perintah <code>CREATE DATABASE</code> dengan pengaturan karakter dan collation yang aman untuk Unicode.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemilihan encoding <code>UTF8</code> (PostgreSQL) atau <code>utf8mb4</code> (MySQL) guna mendukung karakter multibahasa dan emoji.</li>
    <li>Parameter template, pemilik (<code>OWNER</code>), dan batas koneksi awal.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Encoding: skema pemetaan karakter ke urutan bita. <code>utf8mb4</code>: implementasi UTF-8 penuh 4 bita di MySQL (berbeda dari <code>utf8mb3</code> yang hanya 3 bita).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Jalankan <code>CREATE DATABASE nama_db WITH ENCODING 'UTF8';</code> (PostgreSQL) atau <code>CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci</code> (MySQL). 2) Verifikasi nilai encoding setelah pembuatan. 3) Jangan ubah encoding pada database berisi data tanpa migrasi penuh.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 1 karakter emoji membutuhkan 4 bita pada <code>utf8mb4</code>; kolom <code>VARCHAR(10)</code> yang menyimpan 10 emoji memerlukan hingga 40 bita payload teks, sedangkan <code>utf8mb3</code> akan menolak karakter 4 bita tersebut. Latihan: Mengapa encoding harus ditetapkan sejak awal pembuatan database? Jawaban: Karena pengubahan encoding setelah tabel terisi memerlukan konversi ulang dan berisiko merusak urutan indeks serta pembandingan teks.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas tuning tablespace fisik atau konfigurasi server (Buku 03).</p>
  <h4>Keterkaitan</h4>
  <p>Menentukan aturan perbandingan string yang akan memengaruhi <code>UNIQUE</code> pada Bab 6.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai <code>utf8</code> lawas (3 bita) di MySQL yang diam-diam memotong atau menolak karakter Unicode 4 bita.</p>
  <p><strong>Sumber:</strong> MySQL 8.4 Reference Manual, Bab 15.1 (Data Definition Statements) dan Bab 15.2 (Data Manipulation Statements).</p>
  </details>
  <details>
  <summary><h3>C. Collation dan Dampaknya pada Keunikan serta Pengurutan</h3></summary>
  <p><strong>Catatan:</strong> Memahami aturan kepekaan huruf besar-kecil (case sensitivity) dan aksen.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memprediksi perilaku batasan <code>UNIQUE</code> dan pembandingan nilai pada collation case-sensitive vs case-insensitive.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbedaan suffix <code>_ci</code> (case-insensitive), <code>_cs</code> (case-sensitive), dan <code>_bin</code> (biner).</li>
    <li>Dampak collation terhadap penegakan keunikan alamat email dan kode referensi.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Collation: kumpulan aturan yang menentukan bagaimana karakter dibandingkan dan diurutkan. Case-insensitive (CI): menganggap <code>'A'</code> sama dengan <code>'a'</code> saat perbandingan dan pemeriksaan keunikan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Tetapkan collation sesuai kebutuhan domain (misal <code>_bin</code> atau deterministik untuk ID, <code>_ci</code> atau normalisasi huruf kecil untuk email). 2) Uji penyisipan dua nilai yang hanya berbeda kapitalisasi. 3) Hindari pencampuran collation berbeda antar kolom yang akan direlasikan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada kolom email dengan batasan <code>UNIQUE</code>, menyisipkan <code>'Budi@Mail.id'</code> dan <code>'budi@mail.id'</code> akan ditolak pada collation <code>utf8mb4_0900_ai_ci</code> (jumlah baris akhir = 1), tetapi keduanya diterima pada collation default PostgreSQL yang case-sensitive (jumlah baris akhir = 2). Latihan: Jika ada 5 kode produk <code>'ab1'</code>, <code>'AB1'</code>, <code>'Ab1'</code>, <code>'ab2'</code>, <code>'AB2'</code>, berapa nilai unik pada collation CI? Jawaban: 2 nilai unik (<code>ab1</code> dan <code>ab2</code>).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas fungsi pengurutan <code>ORDER BY</code> lanjutan pada kueri pembacaan (Buku 01).</p>
  <h4>Keterkaitan</h4>
  <p>Berkaitan langsung dengan desain batasan <code>UNIQUE</code> di Bab 6 dan <code>FOREIGN KEY</code> di Bab 8.</p>
  <p><strong>Sumber:</strong> MySQL 8.4 Reference Manual, Bab 15.1 (Data Definition Statements) dan Bab 15.2 (Data Manipulation Statements). PostgreSQL 19 Documentation, Bab 5 (Data Definition: 5.1-5.8) dan referensi CREATE/ALTER TABLE.</p>
  </details>
  <details>
  <summary><h3>D. Konvensi Penamaan dan Pengenal Dikutip (Delimited Identifiers)</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan aturan penamaan tabel/kolom yang konsisten dan aman.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun konvensi penamaan objek SQL yang bebas konflik kata kunci tercadang (reserved keywords).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penggunaan <code>snake_case</code> huruf kecil tanpa spasi dan panjang nama aman lintas RDBMS (maksimal 63 karakter di PostgreSQL).</li>
    <li>Risiko pengenal dikutip (<code>"NamaTabel"</code> di ISO/PostgreSQL vs <code>`NamaTabel`</code> di MySQL).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Reserved keyword: kata milik sintaks SQL seperti <code>order</code>, <code>user</code>, <code>select</code>, atau <code>table</code>. Delimited identifier: nama objek yang diapit tanda kutip sehingga peka kapitalisasi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Gunakan huruf kecil <code>snake_case</code>. 2) Hindari kata kunci tercadang (pakai <code>pesanan</code> atau <code>customer_order</code>, bukan <code>order</code>). 3) Hindari spasi dan simbol khusus agar nama tidak perlu dikutip di kueri.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: PostgreSQL memotong pengenal lebih dari 63 bita (<code>NAMEDATALEN - 1</code>). Jika nama batasan 72 karakter dibuat, 9 karakter terakhir dipotong otomatis dan dapat memicu tabrakan nama. Latihan: Mengapa menamai tabel <code>"User"</code> dengan tanda kutip ganda berisiko? Jawaban: Karena setiap rujukan selanjutnya wajib memakai tanda kutip dan huruf kapital yang persis sama, jika tidak akan muncul galat objek tidak ditemukan.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas standar penamaan variabel kode aplikasi ORM.</p>
  <h4>Keterkaitan</h4>
  <p>Menjaga kerapian definisi skema di Bab 4 dan penamaan batasan eksplisit di Bab 6 sampai 8.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan kata <code>user</code> atau <code>order</code> tanpa awalan sehingga memicu galat sintaks lintas dialek SQL.</p>
  <p><strong>Sumber:</strong> ISO/IEC 9075-2:2023 (SQL/Foundation), Bagian 11 (Schema Definition) dan Bagian 14 (Data Manipulation).</p>
  </details>
  <details>
  <summary><h3>E. Manajemen Skema dengan CREATE, ALTER, dan DROP SCHEMA</h3></summary>
  <p><strong>Catatan:</strong> Operasi siklus hidup ruang nama logis di dalam database.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membuat, mengganti nama, memindahkan tabel antar skema, dan menghapus skema kosong dengan aman.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Sintaks <code>CREATE SCHEMA IF NOT EXISTS</code> dan pemindahan objek via <code>ALTER TABLE ... SET SCHEMA</code>.</li>
    <li>Perilaku <code>DROP SCHEMA RESTRICT</code> (bawaan aman) dibanding <code>CASCADE</code>.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p><code>RESTRICT</code>: menolak penghapusan skema apabila masih berisi objek. <code>CASCADE</code>: menghapus skema beserta seluruh objek di dalamnya secara otomatis.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Buat skema dengan <code>CREATE SCHEMA inventori;</code>. 2) Pindahkan tabel jika perlu memakai <code>ALTER TABLE lama.stok SET SCHEMA inventori;</code>. 3) Gunakan <code>DROP SCHEMA inventori RESTRICT;</code> saat membersihkan lingkungan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Skema <code>staging</code> berisi 3 tabel sementara. Menjalankan <code>DROP SCHEMA staging RESTRICT;</code> menghasilkan galat dan mempertahankan 3 tabel tersebut; menjalankan <code>CASCADE</code> menghapus skema beserta 3 tabel (0 tersisa). Latihan: Manakah opsi yang lebih aman dalam skrip produksi? Jawaban: <code>RESTRICT</code>, karena mencegah penghapusan objek yang tidak sengaja masih terpakai.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan mendalam <code>DROP TABLE</code> dan dependensi lintas tabel dibahas pada Bab 10.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi struktur organisasi database sebelum memasuki pemilihan tipe data di Bab 3.</p>
  <p><strong>Sumber:</strong> PostgreSQL 19 Documentation, Bab 5 (Data Definition: 5.1-5.8) dan referensi CREATE/ALTER TABLE.</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Tipe Data Numerik, Karakter, Temporal, dan Khusus</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas pemilihan tipe data presisi untuk kolom tabel agar hemat ruang dan akurat secara matematis.</p>
  <details>
  <summary><h3>A. Tipe Bilangan Bulat: SMALLINT, INTEGER, dan BIGINT</h3></summary>
  <p><strong>Catatan:</strong> Menghitung rentang nilai dan alokasi bita bilangan bulat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih tipe bilangan bulat terkecil yang aman dari overflow untuk kebutuhan domain data.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Rentang bertanda 2-komplemen: <code>SMALLINT</code> (2 bita), <code>INTEGER</code> (4 bita), dan <code>BIGINT</code> (8 bita).</li>
    <li>Risiko integer overflow pada kunci utama berpertumbuhan tinggi.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Overflow bilangan bulat: kondisi saat nilai melampaui batas maksimum tipe, misalnya <code>2^31 - 1 = 2.147.483.647</code> untuk <code>INTEGER</code> bertanda.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Estimasi puncak jumlah baris 5-10 tahun. 2) Pilih tipe dengan batas atas minimal 10 kali estimasi. 3) Gunakan <code>BIGINT</code> untuk log transaksi dan kunci utama skala besar.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Tabel transaksi mencatat 2.000.000 baris per hari. Batas <code>INTEGER</code> bertanda (2.147.483.647) akan habis dalam <code>2.147.483.647 / 2.000.000 = 1.073,7</code> hari (sekitar 2,94 tahun). Penghematan 4 bita/baris dibanding <code>BIGINT</code> tidak sepadan dengan risiko migrasi darurat. Latihan: Hitung jumlah hari hingga <code>SMALLINT</code> bertanda (maksimum 32.767) habis jika laju masuk 50 baris/hari. Jawaban: <code>32.767 / 50 = 655,34</code> hari (habis pada hari ke-656).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas ekstensi unsigned non-standar secara mendalam kecuali perbandingan singkat dengan MySQL.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi dasar penetapan tipe kolom kunci identitas pada Bab 5 dan Bab 7.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan <code>INTEGER</code> untuk tabel event atau audit log bervolume jutaan baris per hari sehingga mengalami overflow di produksi.</p>
  <p><strong>Sumber:</strong> PostgreSQL 19 Documentation, Bab 5 (Data Definition: 5.1-5.8) dan referensi CREATE/ALTER TABLE.</p>
  </details>
  <details>
  <summary><h3>B. Bilangan Presisi Tetap (NUMERIC/DECIMAL) vs Titik Mengambang</h3></summary>
  <p><strong>Catatan:</strong> Menghindari galat pembulatan biner pada data keuangan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan presisi <code>p</code> dan skala <code>s</code> pada <code>NUMERIC(p, s)</code> serta membedakannya dari <code>FLOAT/DOUBLE</code>.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Representasi desimal eksak <code>NUMERIC(p, s)</code> vs biner IEEE 754 (<code>REAL</code>, <code>DOUBLE PRECISION</code>).</li>
    <li>Bahaya galat representasi <code>0,1 + 0,2</code> pada tipe floating-point untuk transaksi uang.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Presisi (<code>p</code>): total digit signifikan. Skala (<code>s</code>): jumlah digit di belakang koma desimal. Rentang maksimum: <code>10^(p-s) - 10^(-s)</code>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Untuk uang, harga, pajak, dan tarif pasti, wajib gunakan <code>NUMERIC(p, s)</code>. 2) Untuk besaran sains atau sensor dengan toleransi aproksimasi, gunakan <code>DOUBLE PRECISION</code>. 3) Verifikasi apakah nilai tertinggi pas di bawah <code>10^(p-s)</code>.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: <code>NUMERIC(10, 2)</code> memiliki <code>10 - 2 = 8</code> digit sebelum koma, sehingga nilai maksimum adalah <code>99.999.999,99</code>. Memasukkan <code>100.000.000,00</code> memicu galat numeric field overflow. Latihan: Tentukan nilai maksimum yang dapat disimpan oleh <code>NUMERIC(6, 3)</code>. Jawaban: <code>999,999</code> (3 digit bulat dan 3 digit desimal).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas operasi aritmetika agregasi <code>SUM/AVG</code> pada kueri analitik (Buku 01).</p>
  <h4>Keterkaitan</h4>
  <p>Menentukan aturan pengisian kolom transaksi pada DDL Bab 4 dan DML Bab 11.</p>
  <p><strong>Sumber:</strong> ISO/IEC 9075-2:2023 (SQL/Foundation), Bagian 11 (Schema Definition) dan Bagian 14 (Data Manipulation). Silberschatz, Korth, dan Sudarshan (2020), Database System Concepts, edisi ke-7, Bab 3 (Introduction to SQL).</p>
  </details>
  <details>
  <summary><h3>C. Tipe Karakter: CHAR(n), VARCHAR(n), dan TEXT</h3></summary>
  <p><strong>Catatan:</strong> Memilih tipe string berdasarkan panjang tetap vs variabel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih antara <code>CHAR</code>, <code>VARCHAR</code>, dan <code>TEXT</code> tanpa mengorbankan integritas atau ruang.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perilaku padding spasi pada <code>CHAR(n)</code> dibanding panjang dinamis pada <code>VARCHAR(n)</code> dan <code>TEXT</code>.</li>
    <li>Kesesuaian batas panjang untuk kode ISO (misal <code>CHAR(2)</code> kode negara) dibanding uraian bebas.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p><code>CHAR(n)</code>: string panjang tetap yang diisi spasi hingga <code>n</code> karakter. <code>VARCHAR(n)</code>: string panjang variabel dengan batas maksimum <code>n</code> karakter.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Gunakan <code>CHAR(n)</code> hanya untuk kode panjang pasti (kode mata uang ISO 4217 3 huruf). 2) Gunakan <code>VARCHAR(n)</code> untuk atribut berbatas bisnis (email, SKU). 3) Gunakan <code>TEXT</code> untuk konten panjang bervariasi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Kode negara ISO <code>'ID'</code> pada <code>CHAR(10)</code> memakan 10 karakter (ditambah 8 spasi padding), sedangkan <code>VARCHAR(10)</code> menyimpan tepat 2 karakter ditambah overhead panjang 1 bita (total 3 bita untuk teks pendek ASCII di PostgreSQL). Latihan: Jika ada 100.000 baris kode <code>'USD'</code>, berapa total karakter padding terbuang jika disimpan di <code>CHAR(10)</code>? Jawaban: <code>100.000 × (10 - 3) = 700.000</code> spasi.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas teknik kompresi TOAST secara fisik atau pencarian teks penuh (Buku 03).</p>
  <h4>Keterkaitan</h4>
  <p>Memengaruhi batasan panjang dan pencocokan kunci string pada Bab 6 dan Bab 8.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai <code>CHAR(255)</code> untuk nama orang sehingga membuang ruang dan memicu masalah perbandingan spasi ujung.</p>
  <p><strong>Sumber:</strong> PostgreSQL 19 Documentation, Bab 5 (Data Definition: 5.1-5.8) dan referensi CREATE/ALTER TABLE.</p>
  </details>
  <details>
  <summary><h3>D. Tipe Temporal: DATE, TIME, TIMESTAMP, dan Zona Waktu</h3></summary>
  <p><strong>Catatan:</strong> Menyimpan waktu kejadian secara akurat lintas zona waktu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan <code>TIMESTAMP WITHOUT TIME ZONE</code> dari <code>TIMESTAMPTZ</code> dan memilih tipe tanggal yang tepat.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbedaan penyimpanan absolut UTC pada <code>TIMESTAMPTZ</code> dibanding nilai jam dinding lokal pada <code>TIMESTAMP</code>.</li>
    <li>Pemisahan penggunaan <code>DATE</code> (tanggal lahir) vs <code>TIMESTAMPTZ</code> (waktu kejadian transaksi).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p><code>TIMESTAMPTZ</code>: timestamp yang menyimpan titik waktu absolut (di PostgreSQL dikonversi dan disimpan secara internal dalam UTC). <code>DATE</code>: komponen tahun-bulan-hari tanpa jam.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Simpan seluruh log kejadian dan waktu transaksi dengan <code>TIMESTAMPTZ</code>. 2) Simpan tanggal kalender murni (misal hari libur, tanggal lahir) dengan <code>DATE</code>. 3) Hindari menyimpan waktu sebagai string teks.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Transaksi terjadi pukul <code>2026-12-17 08:00:00+07</code> (WIB). Di dalam <code>TIMESTAMPTZ</code>, nilainya ekuivalen dengan <code>2026-12-17 01:00:00Z</code> (UTC). Ketika dibaca oleh sesi zona waktu WITA (<code>+08</code>), nilainya otomatis tampil sebagai <code>2026-12-17 09:00:00+08</code>. Latihan: Pukul berapa transaksi tersebut ditampilkan di zona waktu WIT (<code>+09</code>)? Jawaban: <code>2026-12-17 10:00:00+09</code>.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas fungsi aritmetika tanggal kompleks dalam kueri pelaporan (Buku 01).</p>
  <h4>Keterkaitan</h4>
  <p>Digunakan untuk kolom audit waktu (<code>dibuat_pada</code>, <code>diubah_pada</code>) pada Bab 5 dan Bab 12.</p>
  <p><strong>Sumber:</strong> PostgreSQL 19 Documentation, Bab 5 (Data Definition: 5.1-5.8) dan referensi CREATE/ALTER TABLE.</p>
  </details>
  <details>
  <summary><h3>E. Tipe Boolean, UUID, Enum, dan JSON/JSONB</h3></summary>
  <p><strong>Catatan:</strong> Mengenal tipe khusus untuk atribut semi-terstruktur dan pengenal unik global.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengevaluasi untung rugi penggunaan <code>UUID</code>, <code>ENUM</code>, <code>BOOLEAN</code>, dan <code>JSONB</code> pada DDL modern.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Ukuran bita <code>UUID</code> (16 bita biner vs 36 karakter string) dan dampaknya pada skema terdistribusi.</li>
    <li>Trade-off kaku tipe <code>ENUM</code> dibanding tabel referensi ber-<code>FOREIGN KEY</code>; peran <code>JSONB</code> untuk atribut opsional.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p><code>UUID</code>: pengenal unik universal 128-bit (16 bita). <code>JSONB</code>: format JSON biner terurai yang memungkinkan validasi sintaks pada saat <code>INSERT</code>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Gunakan <code>BOOLEAN</code> murni (bukan integer 0/1) bila didukung mesin. 2) Simpan UUID sebagai tipe biner asli (16 bita) bukan <code>VARCHAR(36)</code>. 3) Gunakan tabel referensi bila daftar status sering bertambah atau membutuhkan atribut tambahan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada 10.000.000 baris, menyimpan UUID sebagai <code>VARCHAR(36)</code> memakai sekitar <code>360 MB</code> data mentah, sedangkan tipe native <code>UUID</code> (16 bita) memakai <code>160 MB</code> (hemat <code>200 MB</code> atau 55,6% sebelum overhead indeks). Latihan: Berapa penghematan ruang mentah untuk 5.000.000 baris jika beralih dari <code>VARCHAR(36)</code> ke <code>UUID</code> 16 bita? Jawaban: <code>5.000.000 × (36 - 16) = 100.000.000</code> bita (sekitar 95,4 MiB / 100 MB desimal).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas indeks GIN pada JSONB (Buku 03) atau perancangan basis data dokumen murni seperti MongoDB (rumpun NoSQL).</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi opsi perancangan kolom identitas pada Bab 5 dan struktur tabel semi-terstruktur.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpan seluruh kolom relasional utama di dalam satu kolom <code>JSONB</code> sehingga kehilangan penegakan tipe dan batasan integritas.</p>
  <p><strong>Sumber:</strong> PostgreSQL 19 Documentation, Bab 5 (Data Definition: 5.1-5.8) dan referensi CREATE/ALTER TABLE. MySQL 8.4 Reference Manual, Bab 15.1 (Data Definition Statements) dan Bab 15.2 (Data Manipulation Statements).</p>
  </details>
  <details>
  <summary><h3>F. Strict Typing pada SQLite dan Konversi Tipe Implisit</h3></summary>
  <p><strong>Catatan:</strong> Menghindari kejutan sistem tipe dinamis dan pemaksaan tipe diam-diam.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan mode ketat (<code>STRICT</code> tabel di SQLite dan <code>STRICT_TRANS_TABLES</code> di MySQL) agar DDL menegakkan tipe data secara disiplin.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbedaan dynamic typing (type affinity) SQLite dibanding strict typing pada PostgreSQL dan tabel <code>STRICT</code> SQLite 3.37+.</li>
    <li>Dampak mode non-strict MySQL yang memotong string panjang atau mengubah string non-numerik menjadi 0.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Type affinity: kecenderungan SQLite menyimpan nilai sesuai tipe yang dideklarasikan tanpa menolak tipe berbeda, kecuali opsi <code>STRICT</code> ditambahkan. Strict SQL mode: konfigurasi MySQL yang menolak nilai di luar batas tipe.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Aktifkan <code>STRICT</code> saat membuat tabel di SQLite modern. 2) Pastikan mode <code>STRICT_TRANS_TABLES</code> aktif di MySQL 8.4. 3) Uji penyisipan tipe keliru untuk memastikan mesin mengembalikan galat, bukan konversi diam-diam.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Menyisipkan string <code>'seratus'</code> ke kolom <code>INTEGER</code> pada tabel SQLite biasa berhasil masuk sebagai teks (type mismatch diam-diam); pada tabel <code>STRICT</code>, penyisipan langsung ditolak dengan galat <code>cannot store TEXT value in INT column</code>. Latihan: Apa dampak jika <code>STRICT_TRANS_TABLES</code> mati dan string sepanjang 30 karakter masuk ke <code>VARCHAR(20)</code> di MySQL? Jawaban: String dipotong diam-diam menjadi 20 karakter (kehilangan 10 karakter akhir).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas optimasi konversi tipe dalam predikat kueri <code>WHERE</code> (Buku 01 dan Buku 03).</p>
  <h4>Keterkaitan</h4>
  <p>Melindungi keandalan proses <code>INSERT</code> dan <code>UPDATE</code> pada Bab 11 dan Bab 12.</p>
  <p><strong>Sumber:</strong> SQLite 3 Documentation (CREATE TABLE, ALTER TABLE, Foreign Key Support, Strict Tables). MySQL 8.4 Reference Manual, Bab 15.1 (Data Definition Statements) dan Bab 15.2 (Data Manipulation Statements).</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: CREATE TABLE dan Opsi Penyimpanan Tabel</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan anatomi penuh perintah CREATE TABLE beserta varian tabel sementara, turunan, dan partisi.</p>
  <details>
  <summary><h3>A. Anatomi Pernyataan CREATE TABLE dan Urutan Kolom</h3></summary>
  <p><strong>Catatan:</strong> Menyusun definisi tabel yang jelas, eksplisit, dan mudah dirawat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menulis pernyataan <code>CREATE TABLE</code> lengkap dengan deklarasi kolom, tipe data, batasan kolom, dan batasan tabel.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Sintaks dasar <code>CREATE TABLE IF NOT EXISTS</code> beserta pemisahan batasan kolom (column-level) dan batasan tabel (table-level).</li>
    <li>Aturan alignment memori fisik kolom tetap untuk menekan padding baris pada beberapa mesin.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Column-level constraint: batasan yang menempel pada satu definisi kolom. Table-level constraint: batasan di bagian akhir definisi tabel (wajib untuk kunci komposit).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Tentukan nama tabel dan skema. 2) Daftarkan kolom kunci utama, atribut wajib, atribut opsional, dan kolom audit. 3) Tambahkan batasan komposit dan kunci asing bernama eksplisit di bagian bawah.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada PostgreSQL, baris dengan tata letak <code>(SMALLINT, BIGINT, SMALLINT)</code> membutuhkan 2 + 6 padding + 8 + 2 + 6 padding = 24 bita data kolom (selain header tuple), sedangkan tata letak <code>(BIGINT, SMALLINT, SMALLINT)</code> hanya memakai 8 + 2 + 2 = 12 bita (hemat 12 bita atau 50% pada bagian tersebut). Latihan: Susun urutan optimal untuk kolom <code>(BOOLEAN, BIGINT, INTEGER)</code> agar minim padding 8-bita. Jawaban: <code>(BIGINT, INTEGER, BOOLEAN)</code> = 8 + 4 + 1 = 13 bita (dibulatkan ke kelipatan 8 menjadi 16 bita, bukan 24 bita).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pemilihan indeks pada kolom yang baru dibuat (Buku 03).</p>
  <h4>Keterkaitan</h4>
  <p>Mengintegrasikan pemilihan tipe data dari Bab 3 dengan batasan pada Bab 6 sampai 8.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengandalkan <code>CREATE TABLE IF NOT EXISTS</code> pada migrasi untuk memodifikasi struktur tabel yang ternyata sudah ada dengan skema lama.</p>
  <p><strong>Sumber:</strong> PostgreSQL 19 Documentation, Bab 5 (Data Definition: 5.1-5.8) dan referensi CREATE/ALTER TABLE.</p>
  </details>
  <details>
  <summary><h3>B. Tabel Sementara (TEMPORARY) dan Tabel UNLOGGED</h3></summary>
  <p><strong>Catatan:</strong> Memilih karakteristik durabilitas tabel sesuai kebutuhan proses ETL atau sesi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan kapan memakai tabel reguler, <code>TEMPORARY</code>, atau <code>UNLOGGED</code> untuk data antara.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Cakupan visibilitas tabel sementara per sesi dan penghapusan otomatis saat koneksi berakhir.</li>
    <li>Kecepatan penulisan tabel <code>UNLOGGED</code> (PostgreSQL) dengan konsekuensi data hilang setelah crash.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p><code>TEMPORARY TABLE</code>: tabel khusus sesi yang otomatis dihapus ketika sesi atau transaksi (<code>ON COMMIT DROP</code>) berakhir. <code>UNLOGGED TABLE</code>: tabel permanen yang tidak menulis ke Write-Ahead Log (WAL).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Gunakan <code>TEMPORARY</code> untuk hasil olahan per sesi pengguna. 2) Gunakan <code>UNLOGGED</code> hanya untuk cache atau tabel staging yang dapat dibangun ulang dari sumber utama. 3) Jangan pernah memakai <code>UNLOGGED</code> untuk data transaksi finansial.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Proses impor harian 1.000.000 baris ke tabel staging yang memakai <code>UNLOGGED</code> menghindari penulisan WAL penuh sehingga mempercepat laju pemuatan sementara, namun jika server padam mendadak, tabel tersebut otomatis dikosongkan (0 baris tersisa saat pulih). Latihan: Apakah tabel <code>UNLOGGED</code> cocok untuk menyimpan riwayat pembayaran? Jawaban: Tidak, karena tidak dicatat ke WAL sehingga data dapat hilang total saat pemulihan crash.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas detail mekanisme WAL dan pemulihan crash pada tingkat mesin (Buku 04).</p>
  <h4>Keterkaitan</h4>
  <p>Mendukung pemuatan data massal yang efisien pada Bab 16.</p>
  <p><strong>Sumber:</strong> PostgreSQL 19 Documentation, Bab 5 (Data Definition: 5.1-5.8) dan referensi CREATE/ALTER TABLE.</p>
  </details>
  <details>
  <summary><h3>C. Kolom Terhitung (Generated Columns): STORED vs VIRTUAL</h3></summary>
  <p><strong>Catatan:</strong> Mendeklarasikan kolom yang nilainya diturunkan otomatis dari kolom lain.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih antara kolom terhitung <code>STORED</code> dan <code>VIRTUAL</code> berdasarkan beban baca vs tulis.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perhitungan otomatis nilai kolom deterministik seperti <code>subtotal = qty * harga_satuan</code>.</li>
    <li>Perbedaan konsumsi ruang penyimpanan fisik antara <code>STORED</code> dan <code>VIRTUAL</code>.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Generated column: kolom tabel yang nilainya tidak diinput langsung melainkan dihitung dari ekspresi kolom lain dalam baris yang sama. <code>STORED</code>: dihitung saat tulis dan disimpan di disk. <code>VIRTUAL</code>: dihitung saat dibaca.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Pastikan ekspresi bersifat deterministik (tidak memanggil fungsi acak atau waktu sekarang). 2) Pilih <code>STORED</code> bila sering dibaca atau perlu dibatasi; pilih <code>VIRTUAL</code> bila ingin menghemat ruang disk. 3) Jangan memasukkan nilai manual ke kolom ini saat <code>INSERT</code>.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada 1.000.000 baris penjualan, menambah kolom terhitung <code>NUMERIC(12,2)</code> bertipe <code>VIRTUAL</code> menambah 0 bita penyimpanan data baris, sedangkan bertipe <code>STORED</code> menambah sekitar <code>8 MB</code> atau lebih (tergantung ukuran internal numerik RDBMS). Latihan: Mengapa fungsi <code>NOW()</code> ditolak di dalam ekspresi generated column? Jawaban: Karena tidak deterministik; nilainya berubah setiap saat sehingga tidak konsisten antar pembacaan atau penulisan.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas kolom hasil agregasi lintas baris atau <code>View</code> (Buku 06).</p>
  <h4>Keterkaitan</h4>
  <p>Memengaruhi sintaks <code>INSERT</code> dan <code>UPDATE</code> pada Bab 11 dan 12 (kolom terhitung harus dikecualikan dari daftar input).</p>
  <h4>Kesalahan umum</h4>
  <p>Mencoba menginput nilai eksplisit ke kolom <code>GENERATED ALWAYS AS (...) STORED</code> sehingga memicu galat penolakan DML.</p>
  <p><strong>Sumber:</strong> MySQL 8.4 Reference Manual, Bab 15.1 (Data Definition Statements) dan Bab 15.2 (Data Manipulation Statements). PostgreSQL 19 Documentation, Bab 5 (Data Definition: 5.1-5.8) dan referensi CREATE/ALTER TABLE.</p>
  </details>
  <details>
  <summary><h3>D. Menyalin Struktur Tabel: CREATE TABLE ... LIKE vs AS</h3></summary>
  <p><strong>Catatan:</strong> Membedakan penyalinan skema kosong dari kloning hasil kueri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menggunakan <code>LIKE</code> untuk menyalin struktur beserta batasan, serta memahami keterbatasan <code>CREATE TABLE AS</code> (CTAS).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Opsi <code>INCLUDING DEFAULTS</code>, <code>INCLUDING CONSTRAINTS</code> pada <code>CREATE TABLE ... LIKE</code>.</li>
    <li>Mengapa CTAS (<code>CREATE TABLE baru AS ...</code>) tidak otomatis menyalin kunci utama, nilai default, atau kunci asing.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>CTAS: pembuatan tabel baru langsung dari himpunan hasil kueri. <code>LIKE source_table</code>: kloning definisi struktur tabel tanpa menyalin baris datanya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Gunakan <code>CREATE TABLE cadangan (LIKE transaksi INCLUDING ALL);</code> bila memerlukan kloning skema lengkap. 2) Jika memakai CTAS untuk arsip cepat, tambahkan <code>PRIMARY KEY</code> dan batasan lain melalui <code>ALTER TABLE</code> sesudahnya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Tabel sumber <code>pelanggan</code> memiliki 1 <code>PRIMARY KEY</code>, 2 <code>UNIQUE</code>, 3 <code>CHECK</code>, dan 1 <code>DEFAULT</code> (7 metadata tambahan). Menjalankan CTAS menghasilkan 0 dari 7 metadata tersebut, sedangkan <code>LIKE ... INCLUDING ALL</code> menyalin batasan internal (selain FK yang perlu dideklarasikan ulang). Latihan: Perintah mana yang tepat untuk membuat tabel kosong identik sebelum rotasi data? Jawaban: <code>CREATE TABLE ... (LIKE ... INCLUDING ALL)</code>.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas sintaks <code>SELECT</code> di dalam CTAS secara mendalam (Buku 01).</p>
  <h4>Keterkaitan</h4>
  <p>Digunakan dalam prosedur pengarsipan dan strategi migrasi salin-tabel pada Bab 17.</p>
  <p><strong>Sumber:</strong> PostgreSQL 19 Documentation, Bab 5 (Data Definition: 5.1-5.8) dan referensi CREATE/ALTER TABLE.</p>
  </details>
  <details>
  <summary><h3>E. Pengantar Partisi Tabel Deklaratif pada DDL</h3></summary>
  <p><strong>Catatan:</strong> Merancang DDL untuk tabel berukuran sangat besar menggunakan partisi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih strategi partisi <code>RANGE</code>, <code>LIST</code>, atau <code>HASH</code> dalam pernyataan <code>CREATE TABLE</code>.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Sintaks <code>PARTITION BY RANGE (tanggal)</code>, <code>LIST (wilayah)</code>, dan <code>HASH (id_pelanggan)</code>.</li>
    <li>Syarat wajib bahwa kunci partisi harus menjadi bagian dari setiap <code>PRIMARY KEY</code> atau <code>UNIQUE</code> tabel induk.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Partisi deklaratif: pemecahan satu tabel logis besar menjadi beberapa sub-tabel fisik (partisi) berdasarkan nilai kolom kunci partisi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Pilih kolom partisi yang selaras dengan pola penghapusan arsip (misal bulan transaksi). 2) Buat tabel induk dengan klausa <code>PARTITION BY</code>. 3) Buat partisi anak dengan batas yang tidak tumpang tindih.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Log 36 bulan dengan 5.000.000 baris/bulan (total 180.000.000 baris) dipartisi <code>RANGE</code> bulanan menghasilkan 36 partisi. Menghapus data tertua cukup dengan melepaskan/menghapus 1 partisi (5.000.000 baris sekaligus) tanpa mengeksekusi <code>DELETE</code> massal. Latihan: Jika ada 4 wilayah tetap (<code>Jawa</code>, <code>Sumatera</code>, <code>Kalimantan</code>, <code>Lainnya</code>), strategi partisi apa yang sesuai? Jawaban: <code>PARTITION BY LIST (wilayah)</code>.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas penyetelan performa partition pruning dalam <code>EXPLAIN</code> (Buku 03).</p>
  <h4>Keterkaitan</h4>
  <p>Memperkenalkan konsep partisi untuk mendukung penghapusan data lama yang cepat pada Bab 10.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencoba membuat <code>PRIMARY KEY (id)</code> pada tabel yang dipartisi berdasarkan <code>(tanggal)</code> tanpa menyertakan kolom <code>tanggal</code>.</p>
  <p><strong>Sumber:</strong> PostgreSQL 19 Documentation, Bab 5 (Data Definition: 5.1-5.8) dan referensi CREATE/ALTER TABLE. MySQL 8.4 Reference Manual, Bab 15.1 (Data Definition Statements) dan Bab 15.2 (Data Manipulation Statements).</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Kolom Identitas, Sequence, dan Nilai Bawaan (DEFAULT)</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas pembuatan kunci otomatis dan pengisian nilai bawaan kolom secara aman pada INSERT.</p>
  <details>
  <summary><h3>A. Kolom Identitas Standar SQL: GENERATED AS IDENTITY</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan auto-increment sesuai standar ISO/IEC 9075.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan <code>GENERATED ALWAYS AS IDENTITY</code> dari <code>GENERATED BY DEFAULT AS IDENTITY</code>.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Alasan standar ISO menggantikan <code>SERIAL</code> klasik PostgreSQL dengan klausa <code>IDENTITY</code>.</li>
    <li>Perilaku penolakan input manual pada mode <code>ALWAYS</code> dibanding fleksibilitas pada mode <code>BY DEFAULT</code>.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kolom identitas: kolom bilangan bulat yang secara otomatis mengambil nilai unik berurutan dari objek sequence internal saat <code>INSERT</code>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Pilih <code>GENERATED ALWAYS AS IDENTITY</code> untuk kunci buatan murni agar tidak tertimpa nilai manual keliru. 2) Gunakan <code>BY DEFAULT</code> bila aplikasi migrasi sesekali perlu menyisipkan ID eksplisit. 3) Tambahkan <code>OVERRIDING SYSTEM VALUE</code> jika terpaksa mengisi manual di mode <code>ALWAYS</code>.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika tabel dibuat dengan <code>id BIGINT GENERATED ALWAYS AS IDENTITY</code>, menjalankan <code>INSERT INTO item (id, nama) VALUES (99, 'Buku');</code> akan ditolak. Namun jika memakai <code>BY DEFAULT</code>, baris dengan <code>id = 99</code> berhasil masuk, meskipun pemanggilan otomatis berikutnya dapat bertabrakan jika sequence tidak disinkronkan. Latihan: Mengapa celah nomor (gap) 1, 2, 4 dapat terjadi? Jawaban: Karena alokasi sequence tidak di-rollback meskipun transaksi <code>INSERT</code> ke-3 dibatalkan.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas isolasi transaksi tingkat lanjut atau strategi distributed ID seperti Snowflake.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi fondasi pembuatan surrogate key pada Bab 7.</p>
  <p><strong>Sumber:</strong> ISO/IEC 9075-2:2023 (SQL/Foundation), Bagian 11 (Schema Definition) dan Bagian 14 (Data Manipulation). PostgreSQL 19 Documentation, Bab 5 (Data Definition: 5.1-5.8) dan referensi CREATE/ALTER TABLE.</p>
  </details>
  <details>
  <summary><h3>B. Objek Sequence: INCREMENT, CACHE, dan CYCLE</h3></summary>
  <p><strong>Catatan:</strong> Mengelola generator angka unik mandiri di luar definisi tabel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengonfigurasi parameter sequence serta menghitung risiko kehilangan angka akibat <code>CACHE</code> saat crash.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Parameter <code>START WITH</code>, <code>INCREMENT BY</code>, <code>MINVALUE</code>, <code>MAXVALUE</code>, <code>CACHE</code>, dan <code>NO CYCLE</code>.</li>
    <li>Penggunaan satu sequence lintas dua tabel untuk pengenal dokumen terpusat.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Sequence: objek basis data penghasil deret bilangan bulat monoton. <code>CACHE n</code>: jumlah nilai yang dipesan di memori per sesi untuk mengurangi I/O.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Definisikan <code>CREATE SEQUENCE seq_faktur START WITH 1000 INCREMENT BY 1 CACHE 20 NO CYCLE;</code>. 2) Atur <code>NO CYCLE</code> untuk kunci utama agar angka tidak berputar dan bertabrakan. 3) Sinkronkan ulang sequence setelah impor ID manual.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sequence memakai <code>CACHE 50</code> dan server baru mengambil nilai 1 sampai 50 ke memori. Baru 12 baris tersimpan ketika server mati mendadak. Saat pulih, sequence melanjutkan dari nilai 51 sehingga terjadi celah <code>50 - 12 = 38</code> nomor yang tidak terpakai. Latihan: Berapa maksimal nomor yang hilang jika crash terjadi tepat setelah pemesanan blok baru pada <code>CACHE 100</code> dan baru 1 baris dipakai? Jawaban: <code>100 - 1 = 99</code> nomor.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas replikasi sequence multi-master pada klaster aktif-aktif.</p>
  <h4>Keterkaitan</h4>
  <p>Menyokong pemuatan data massal dan sinkronisasi pasca-migrasi pada Bab 16.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengaktifkan opsi <code>CYCLE</code> pada sequence kunci utama sehingga memicu galat duplikasi saat batas atas tercapai.</p>
  <p><strong>Sumber:</strong> PostgreSQL 19 Documentation, Bab 5 (Data Definition: 5.1-5.8) dan referensi CREATE/ALTER TABLE.</p>
  </details>
  <details>
  <summary><h3>C. Nilai Bawaan (DEFAULT) untuk Kolom Statis dan Dinamis</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan nilai otomatis ketika kolom tidak disebut dalam perintah INSERT.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu merancang ekspresi <code>DEFAULT</code> konstan maupun ekspresi runtime seperti <code>CURRENT_TIMESTAMP</code>.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbedaan nilai bawaan literal (misal <code>DEFAULT 'draft'</code>, <code>DEFAULT 0</code>) dengan ekspresi fungsi (<code>CURRENT_TIMESTAMP</code>, <code>gen_random_uuid()</code>).</li>
    <li>Perbedaan antara menghilangkan kolom pada <code>INSERT</code> dibanding menyisipkan nilai <code>NULL</code> eksplisit.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p><code>DEFAULT</code>: ekspresi yang dievaluasi ketika pernyataan <code>INSERT</code> tidak menyertakan kolom terkait atau menyebut kata kunci <code>DEFAULT</code> secara eksplisit.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Tetapkan <code>DEFAULT</code> untuk status awal, penanda aktif, dan stempel waktu pembuatan. 2) Hindari memasukkan <code>NULL</code> eksplisit bila ingin memicu nilai bawaan. 3) Pastikan nilai bawaan memenuhi batasan <code>CHECK</code> kolom tersebut.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Kolom <code>status VARCHAR(20) NOT NULL DEFAULT 'baru'</code>. Pernyataan <code>INSERT INTO tiket (judul) VALUES ('Galat');</code> mengisi <code>status = 'baru'</code>. Sebaliknya, <code>INSERT INTO tiket (judul, status) VALUES ('Galat', NULL);</code> ditolak oleh <code>NOT NULL</code> karena nilai eksplisit mengesampingkan <code>DEFAULT</code>. Latihan: Apa isi kolom <code>status</code> jika dijalankan <code>INSERT INTO tiket (judul, status) VALUES ('Galat', DEFAULT);</code>? Jawaban: <code>'baru'</code>.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pengisian otomatis <code>diubah_pada</code> melalui <code>Trigger</code> (dibahas di Buku 06).</p>
  <h4>Keterkaitan</h4>
  <p>Berkaitan dengan perilaku penyisipan parsial pada Bab 11.</p>
  <p><strong>Sumber:</strong> PostgreSQL 19 Documentation, Bab 5 (Data Definition: 5.1-5.8) dan referensi CREATE/ALTER TABLE. MySQL 8.4 Reference Manual, Bab 15.1 (Data Definition Statements) dan Bab 15.2 (Data Manipulation Statements).</p>
  </details>
  <details>
  <summary><h3>D. Perbandingan AUTO_INCREMENT (MySQL) dan IDENTITY (SQL Server)</h3></summary>
  <p><strong>Catatan:</strong> Menyelaraskan konsep pengenal otomatis lintas tiga mesin populer.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memetakan sintaks dan perilaku khusus <code>AUTO_INCREMENT</code> di MySQL 8.4 serta <code>IDENTITY(seed, increment)</code> di SQL Server.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Batas hanya satu kolom <code>AUTO_INCREMENT</code> per tabel di MySQL dan syarat harus berindeks.</li>
    <li>Dukungan <code>SET IDENTITY_INSERT tbl ON</code> di SQL Server saat memulihkan ID lama.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p><code>AUTO_INCREMENT</code>: atribut kolom MySQL untuk penomoran otomatis. <code>IDENTITY(s, i)</code>: sintaks T-SQL dengan nilai awal <code>s</code> dan loncatan <code>i</code>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Di MySQL, definisikan <code>id BIGINT AUTO_INCREMENT PRIMARY KEY</code>. 2) Di SQL Server, gunakan <code>id BIGINT IDENTITY(1,1) PRIMARY KEY</code>. 3) Saat impor ID historis di SQL Server, aktifkan <code>IDENTITY_INSERT</code> sementara lalu matikan kembali.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada MySQL, setelah menyisipkan baris manual dengan <code>id = 500</code> ke tabel ber-<code>AUTO_INCREMENT</code> (nilai sebelumnya 100), penghitung otomatis melompat ke <code>501</code>. Pada PostgreSQL dengan sequence, penghitung tetap berada di <code>101</code> sehingga rawan bentrok pada penyisipan ke-500 berikutnya jika tidak di-reset. Latihan: Jika tabel PostgreSQL berisi ID maksimum 500 tetapi sequence masih di 101, berapa banyak penyisipan otomatis berisiko sukses sebelum bertabrakan? Jawaban: 399 penyisipan (ID 101 sampai 499), lalu gagal pada ID 500.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas penyetelan lock mode <code>innodb_autoinc_lock_mode</code> secara mendalam (Buku 03/04).</p>
  <h4>Keterkaitan</h4>
  <p>Membantu migrasi DDL lintas dialek pada Bab 17.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa menyinkronkan ulang sequence di PostgreSQL setelah memuat data dari backup MySQL yang berisi ID eksplisit.</p>
  <p><strong>Sumber:</strong> MySQL 8.4 Reference Manual, Bab 15.1 (Data Definition Statements) dan Bab 15.2 (Data Manipulation Statements). Microsoft Learn, SQL Server T-SQL Reference (CREATE TABLE, ALTER TABLE, INSERT, UPDATE, DELETE, MERGE).</p>
  </details>
  <details>
  <summary><h3>E. Penghapusan Celah dan Desain Nomor Dokumen Bisnis</h3></summary>
  <p><strong>Catatan:</strong> Memisahkan kunci teknis internal dari nomor urut bisnis resmi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu merancang pola dua kolom: kunci utama internal (dengan celah diperbolehkan) dan nomor faktur resmi berurutan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Mengapa nomor faktur pajak/keuangan yang wajib tanpa celah tidak boleh memakai sequence mentah.</li>
    <li>Pendekatan tabel penghitung transaksi terpisah yang dikelola eksplisit saat dokumen disahkan.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Nomor dokumen gapless: urutan angka yang dijamin tidak melompat, biasanya hanya dihasilkan pada tahap finalisasi dokumen.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Pakai <code>BIGINT IDENTITY</code> atau <code>UUID</code> sebagai <code>PRIMARY KEY</code> teknis. 2) Simpan kolom terpisah <code>nomor_faktur VARCHAR(30) UNIQUE</code> yang bernilai <code>NULL</code> saat masih draf. 3) Berikan nomor urut resmi saat transaksi final dikomit.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dari 100 pembuatan draf faktur, 18 dibatalkan dan 82 disahkan. Dengan memisahkan kunci utama internal dan nomor faktur resmi, kunci internal boleh meloncat (1 sampai 100), sedangkan nomor faktur yang disahkan tetap rapat <code>INV-001</code> sampai <code>INV-082</code> (0 celah). Latihan: Mengapa memberi nomor resmi pada tahap draf bermasalah? Jawaban: Karena draf yang dibatalkan atau dihapus meninggalkan celah yang melanggar ketentuan audit keuangan.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas implementasi penguncian baris pesimistis untuk tabel penghitung (dibahas di Buku 04).</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan konsep sequence pada Bab 5 dengan batasan <code>UNIQUE</code> pada Bab 6.</p>
  <p><strong>Sumber:</strong> PostgreSQL 19 Documentation, Bab 5 (Data Definition: 5.1-5.8) dan referensi CREATE/ALTER TABLE.</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Batasan Integritas Kolom: NOT NULL, CHECK, dan UNIQUE</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas penegakan aturan validitas domain dan keunikan di tingkat DDL tanpa membahas indeks fisik.</p>
  <details>
  <summary><h3>A. Batasan NOT NULL dan Implikasi Logika Tiga Nilai</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan kolom wajib isi untuk mencegah ketidakhadiran data yang tidak diinginkan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan kolom mana yang wajib <code>NOT NULL</code> serta memahami dampaknya pada penyisipan dan validasi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Konsep <code>NULL</code> sebagai ketiadaan nilai atau nilai tidak diketahui, berbeda dari string kosong <code>''</code> atau angka <code>0</code>.</li>
    <li>Keuntungan keamanan skema saat kolom wajib dikunci <code>NOT NULL</code> sejak pembuatan tabel.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p><code>NOT NULL</code>: batasan kolom yang menolak penyisipan atau pembaruan menjadi nilai <code>NULL</code>. Di SQL:2023 dan PostgreSQL 18+, <code>NOT NULL</code> dapat memiliki nama eksplisit.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Jadikan setiap kolom default <code>NOT NULL</code> terlebih dahulu. 2) Izinkan <code>NULL</code> hanya bila ketiadaan nilai memiliki makna bisnis yang jelas (misal <code>tanggal_batal</code>). 3) Pastikan kolom yang dijadikan <code>NOT NULL</code> memiliki <code>DEFAULT</code> atau diisi aplikasi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada tabel <code>pelanggan</code> dengan 10.000 baris, jika kolom <code>diskon NUMERIC(5,2)</code> mengizinkan <code>NULL</code> dan ada 250 baris berisi <code>NULL</code>, ekspresi aplikasi <code>harga - diskon</code> menghasilkan <code>NULL</code> untuk 250 baris tersebut (2,5%). Mengubah default ke <code>0.00 NOT NULL</code> menghilangkan 250 kasus ambigu. Latihan: Apakah string kosong <code>''</code> ditolak oleh <code>NOT NULL</code> di PostgreSQL? Jawaban: Tidak, <code>''</code> adalah nilai valid sepanjang 0 karakter, bukan <code>NULL</code>.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas fungsi penanganan <code>NULL</code> dalam kueri <code>SELECT</code> seperti <code>COALESCE</code> (Buku 01).</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi komponen pembentuk kunci utama pada Bab 7.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan <code>NULL</code> sebagai pengganti nilai nol pada kolom kuantitas atau saldo.</p>
  <p><strong>Sumber:</strong> PostgreSQL 19 Documentation, Bab 5.4 (Constraints) dan CREATE TABLE.</p>
  </details>
  <details>
  <summary><h3>B. Batasan CHECK untuk Validasi Domain dan Lintas Kolom</h3></summary>
  <p><strong>Catatan:</strong> Menegakkan ekspresi logika boolean pada setiap baris saat INSERT atau UPDATE.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menulis <code>CHECK</code> tingkat kolom dan tingkat tabel yang mematuhi semantik tiga nilai SQL.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Aturan bahwa <code>CHECK</code> hanya menolak baris bila ekspresi bernilai <code>FALSE</code> (nilai <code>UNKNOWN</code> akibat <code>NULL</code> tetap diterima).</li>
    <li>Contoh validasi rentang angka, daftar kode statis, dan konsistensi dua kolom (<code>tanggal_selesai >= tanggal_mulai</code>).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p><code>CHECK (predikat)</code>: batasan tabel yang mengevaluasi kondisi boolean per baris pada saat penulisan. Semantik <code>UNKNOWN</code>: hasil perbandingan apa pun terhadap <code>NULL</code> dianggap lolos <code>CHECK</code>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Tulis predikat deterministik tanpa subkueri. 2) Beri nama eksplisit <code>CONSTRAINT ck_nama_aturan CHECK (...)</code>. 3) Gabungkan dengan <code>NOT NULL</code> pada kolom yang tidak boleh melewati uji akibat <code>NULL</code>.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Tabel memiliki <code>CHECK (harga >= 0 AND harga_diskon <= harga)</code>. Baris <code>(1000, 1200)</code> menghasilkan <code>FALSE</code> dan ditolak; baris <code>(1000, NULL)</code> menghasilkan <code>UNKNOWN</code> dan diterima. Latihan: Jika ada 4 baris uji <code>(500, 400)</code>, <code>(500, 600)</code>, <code>(-10, 0)</code>, <code>(500, NULL)</code>, berapa baris yang lolos <code>CHECK</code>? Jawaban: 2 baris (<code>(500, 400)</code> dan <code>(500, NULL)</code>).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas aturan lintas tabel yang membutuhkan subkueri atau <code>Trigger</code> (Buku 06).</p>
  <h4>Keterkaitan</h4>
  <p>Digunakan bersama <code>DEFAULT</code> (Bab 5) dan dimodifikasi dengan <code>NOT VALID</code> pada Bab 9.</p>
  <p><strong>Sumber:</strong> ISO/IEC 9075-2:2023 (SQL/Foundation), Bagian 11 (Table Constraints dan Referential Integrity). PostgreSQL 19 Documentation, Bab 5.4 (Constraints) dan CREATE TABLE.</p>
  </details>
  <details>
  <summary><h3>C. Batasan UNIQUE Kolom Tunggal dan Komposit</h3></summary>
  <p><strong>Catatan:</strong> Mencegah duplikasi nilai kandidat kunci non-utama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu merancang <code>UNIQUE</code> kolom tunggal maupun kombinasi beberapa kolom beserta nama batasannya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penerapan <code>UNIQUE (tenant_id, kode_barang)</code> untuk keunikan per penyewa pada aplikasi multi-tenant.</li>
    <li>Perilaku penulisan ulang batasan ketika dua kolom bernilai sama pada pasangan komposit.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p><code>UNIQUE</code>: batasan yang menjamin tidak ada dua baris berbeda dalam tabel yang memiliki kombinasi nilai identik pada kolom yang dicakup.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Identifikasi atribut bisnis unik selain kunci utama (email, NIK, SKU per tenant). 2) Tulis sebagai batasan tabel bernama <code>CONSTRAINT uq_tabel_kolom UNIQUE (...)</code>. 3) Gunakan <code>UNIQUE</code> komposit untuk relasi pasangan unik.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada <code>UNIQUE (tenant_id, sku)</code>, pasangan <code>(1, 'A01')</code> dan <code>(2, 'A01')</code> diterima karena berbeda tenant; pasangan kedua <code>(1, 'A01')</code> ditolak. Latihan: Jika terdapat 3 tenant yang masing-masing memiliki 400 SKU unik, berapa total baris valid yang dapat disimpan? Jawaban: <code>3 × 400 = 1.200</code> baris.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas struktur fisik B-tree indeks unik pendukung (dibahas di Buku 03).</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi syarat agar kolom target dapat dirujuk oleh <code>FOREIGN KEY</code> pada Bab 8.</p>
  <h4>Kesalahan umum</h4>
  <p>Membuat dua batasan <code>UNIQUE</code> terpisah pada <code>tenant_id</code> dan <code>sku</code> padahal yang dibutuhkan adalah satu <code>UNIQUE (tenant_id, sku)</code>.</p>
  <p><strong>Sumber:</strong> Silberschatz, Korth, dan Sudarshan (2020), Database System Concepts, edisi ke-7, Bab 3 & Bab 4.</p>
  </details>
  <details>
  <summary><h3>D. Perlakuan NULL dalam UNIQUE: NULLS DISTINCT vs NOT DISTINCT</h3></summary>
  <p><strong>Catatan:</strong> Membedakan perilaku duplikasi nilai NULL pada standar SQL modern.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memprediksi apakah dua baris dengan nilai <code>NULL</code> diizinkan oleh batasan <code>UNIQUE</code> di PostgreSQL, MySQL, dan SQL Server.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perilaku default standar ISO, PostgreSQL, dan MySQL (membolehkan banyak <code>NULL</code> karena <code>NULL != NULL</code>).</li>
    <li>Perilaku SQL Server (hanya membolehkan satu <code>NULL</code>) dan fitur <code>UNIQUE NULLS NOT DISTINCT</code> (SQL:2023 / PostgreSQL 15+).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p><code>NULLS DISTINCT</code>: mode bawaan di mana dua baris yang memuat <code>NULL</code> dianggap berbeda sehingga keduanya lolos. <code>NULLS NOT DISTINCT</code>: memperlakukan dua <code>NULL</code> sebagai sama sehingga duplikat ditolak.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Cek kebutuhan bisnis: bolehkah ada lebih dari satu baris kosong untuk kolom unik ini? 2) Jika tidak boleh, gunakan <code>UNIQUE NULLS NOT DISTINCT (kolom)</code> di PostgreSQL 15+. 3) Pada mesin lain, pertimbangkan nilai sentinel terstandar atau mekanisme unik bersyarat.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Kolom <code>kode_kupon UNIQUE</code> disisipi 3 baris bernilai <code>NULL</code>. Pada mode default (<code>NULLS DISTINCT</code>), 3 baris masuk; pada <code>NULLS NOT DISTINCT</code>, hanya 1 baris masuk dan 2 baris berikutnya ditolak. Latihan: Berapa baris yang diterima SQL Server pada <code>UNIQUE</code> default untuk 4 baris berisi <code>NULL</code>? Jawaban: 1 baris.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas indeks unik parsial sebagai alternatif pada PostgreSQL (Buku 03).</p>
  <h4>Keterkaitan</h4>
  <p>Menentukan perilaku <code>ON CONFLICT</code> saat melakukan <code>UPSERT</code> pada Bab 14.</p>
  <p><strong>Sumber:</strong> ISO/IEC 9075-2:2023 (SQL/Foundation), Bagian 11 (Table Constraints dan Referential Integrity). PostgreSQL 19 Documentation, Bab 5.4 (Constraints) dan CREATE TABLE.</p>
  </details>
  <details>
  <summary><h3>E. Penamaan Eksplisit Batasan dan Diagnosis Galat</h3></summary>
  <p><strong>Catatan:</strong> Menamai seluruh constraint secara konsisten agar pesan galat mudah dipetakan aplikasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun konvensi penamaan batasan (<code>pk_</code>, <code>fk_</code>, <code>uq_</code>, <code>ck_</code>) yang seragam.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Mengapa nama otomatis buatan RDBMS menyulitkan skrip migrasi <code>ALTER TABLE DROP CONSTRAINT</code> lintas lingkungan.</li>
    <li>Pemetaan kode galat SQLSTATE standar (misal <code>23505</code> untuk unique violation, <code>23503</code> untuk foreign key, <code>23514</code> untuk check).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>SQLSTATE: kode status galat 5 karakter standar ISO/IEC 9075. Kelas <code>23</code> menandai pelanggaran batasan integritas (Integrity Constraint Violation).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Terapkan pola <code>pk_&lt;tabel&gt;</code>, <code>fk_&lt;tabel&gt;_&lt;ref&gt;</code>, <code>uq_&lt;tabel&gt;_&lt;kolom&gt;</code>, <code>ck_&lt;tabel&gt;_&lt;aturan&gt;</code>. 2) Catat panjang nama di bawah 63 karakter. 3) Tangkap SQLSTATE kelas <code>23</code> di lapisan layanan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Aplikasi menerima galat <code>SQLSTATE 23505</code> pada <code>uq_pengguna_email</code> dan langsung mengembalikan HTTP 409 Conflict dengan pesan spesifik email sudah terdaftar. Jika nama batasan dibuat otomatis, pemetaan antar lingkungan dev/staging/prod dapat berbeda. Latihan: Kelas SQLSTATE apa yang digunakan untuk pelanggaran integritas? Jawaban: Kelas <code>23</code>.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas penanganan pengecualian prosedural dalam Stored Procedure (Buku 06).</p>
  <h4>Keterkaitan</h4>
  <p>Mempermudah operasi <code>ALTER TABLE DROP CONSTRAINT</code> pada Bab 9.</p>
  <h4>Kesalahan umum</h4>
  <p>Menangkap semua galat basis data sebagai HTTP 500 tanpa membedakan pelanggaran unik dari kegagalan koneksi.</p>
  <p><strong>Sumber:</strong> PostgreSQL 19 Documentation, Bab 5.4 (Constraints) dan CREATE TABLE.</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Kunci Utama (PRIMARY KEY) dan Kunci Pengganti vs Alami</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas perancangan identitas unik baris pada tabel relasional beserta konsekuensi kunci komposit.</p>
  <details>
  <summary><h3>A. Sifat Formal PRIMARY KEY: Keunikan dan Non-Nullability</h3></summary>
  <p><strong>Catatan:</strong> Menegaskan bahwa PRIMARY KEY adalah gabungan UNIQUE dan NOT NULL.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mendeklarasikan satu kunci utama yang tepat pada setiap tabel relasional.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Alasan setiap tabel entitas dan relasi wajib memiliki tepat satu <code>PRIMARY KEY</code>.</li>
    <li>Hubungan kunci kandidat (candidate key), kunci utama (primary key), dan kunci alternatif (alternate key).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p><code>PRIMARY KEY</code>: satu atau lebih kolom yang secara unik mengidentifikasi setiap tuple dalam relasi dan tidak pernah mengizinkan nilai <code>NULL</code>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Daftarkan seluruh kandidat kunci. 2) Pilih satu kandidat paling stabil dan ringkas sebagai <code>PRIMARY KEY</code>. 3) Tandai kandidat lain sebagai <code>UNIQUE NOT NULL</code>.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Tabel <code>karyawan</code> memiliki 3 kandidat: <code>id_karyawan</code>, <code>nik_ktp</code>, dan <code>email_kantor</code>. Jika <code>id_karyawan</code> dipilih sebagai <code>PRIMARY KEY</code>, maka 2 sisanya menjadi kunci alternatif (<code>UNIQUE</code>). Latihan: Mengapa satu tabel tidak boleh memiliki dua klausa <code>PRIMARY KEY</code> terpisah? Jawaban: Karena standar SQL hanya mengizinkan tepat satu kunci utama per tabel (walaupun dapat terdiri atas beberapa kolom komposit).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas teori ketergantungan fungsional atau dekomposisi normalisasi (dibahas di Buku 05).</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi target rujukan wajib dari <code>FOREIGN KEY</code> pada Bab 8.</p>
  <p><strong>Sumber:</strong> C. J. Date (2004), An Introduction to Database Systems, edisi ke-8, Bagian II (Integrity).</p>
  </details>
  <details>
  <summary><h3>B. Kunci Alami (Natural Key) vs Kunci Pengganti (Surrogate Key)</h3></summary>
  <p><strong>Catatan:</strong> Menimbang stabilitas bisnis dan efisiensi penyimpanan dalam memilih PK.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membandingkan kelebihan serta risiko kunci alami dan kunci pengganti pada skenario dunia nyata.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Risiko perubahan atribut bisnis pada kunci alami (misal perubahan email atau kode departemen) yang memicu pembaruan berantai.</li>
    <li>Efisiensi ruang dan kestabilan referensi pada kunci pengganti (<code>BIGINT IDENTITY</code> atau <code>UUID</code>).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Natural key: atribut yang berasal dari domain bisnis nyata (misal ISBN, kode negara ISO). Surrogate key: pengenal buatan tanpa makna bisnis.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Gunakan natural key bila nilai dijamin permanen dan ringkas (contoh: kode mata uang <code>CHAR(3)</code>). 2) Gunakan surrogate key untuk entitas yang atributnya mungkin berubah (pelanggan, produk). 3) Tetap pasang <code>UNIQUE</code> pada atribut alami penting.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Kode negara ISO <code>'ID'</code> (2 bita) tidak pernah berubah dan langsung bermakna; cocok sebagai natural key. Sebaliknya, nomor telepon (15 bita) sering berganti kepemilikan; jika dipakai sebagai PK pada tabel 100.000 baris dengan 5 tabel anak, perubahan 1 nomor memaksa pembaruan di 6 tabel. Latihan: Jika tabel transaksi memiliki 1.000.000 baris, berapa bita ruang kunci yang dihemat per 1 kolom FK saat memakai <code>BIGINT</code> (8 bita) vs <code>VARCHAR(36)</code> UUID? Jawaban: <code>1.000.000 × (36 - 8) = 28.000.000</code> bita (28 MB desimal).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas kinerja fragmentasi B-tree akibat UUIDv4 acak secara mendalam (Buku 03).</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan keputusan tipe data Bab 3 dan kolom identitas Bab 5 ke struktur tabel.</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih surrogate key tetapi lupa memasang batasan <code>UNIQUE</code> pada kunci alami sehingga tercipta entitas ganda dengan ID berbeda.</p>
  <p><strong>Sumber:</strong> C. J. Date (2004), An Introduction to Database Systems, edisi ke-8, Bagian II (Integrity). Silberschatz, Korth, dan Sudarshan (2020), Database System Concepts, edisi ke-7, Bab 3 & Bab 4.</p>
  </details>
  <details>
  <summary><h3>C. Kunci Utama Komposit (Composite Primary Key)</h3></summary>
  <p><strong>Catatan:</strong> Merancang identitas unik gabungan pada tabel penghubung (junction table).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mendeklarasikan <code>PRIMARY KEY (kolom_a, kolom_b)</code> untuk relasi banyak-ke-banyak.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pencegahan baris ganda pada tabel relasi seperti <code>peserta_kelas (id_siswa, id_kelas)</code>.</li>
    <li>Kapan mengganti kunci komposit 3+ kolom dengan surrogate key plus batasan <code>UNIQUE</code>.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Composite primary key: kunci utama yang terbentuk dari gabungan dua kolom atau lebih sebagai satu kesatuan unik.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Pastikan tidak ada kolom anggota yang boleh bernilai <code>NULL</code>. 2) Tempatkan batasan di level tabel: <code>CONSTRAINT pk_nama PRIMARY KEY (kol_a, kol_b)</code>. 3) Urutkan kolom sesuai kebutuhan akses utama.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Tabel <code>peserta_kelas</code> memiliki <code>PRIMARY KEY (id_siswa, id_kelas)</code>. Pasangan <code>(10, 1)</code> dan <code>(10, 2)</code> sah; <code>(10, 1)</code> kedua ditolak. Jika ada 200 siswa masing-masing mengambil 5 kelas, terdapat <code>200 × 5 = 1.000</code> baris unik. Latihan: Jika tabel relasi tersebut harus dirujuk oleh 4 tabel anak lain, opsi mana yang lebih ringkas? Jawaban: Tambahkan surrogate key <code>id BIGINT</code> sebagai PK dan pasang <code>UNIQUE (id_siswa, id_kelas)</code>.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas desain kardinalitas ERD konseptual (Buku 05).</p>
  <h4>Keterkaitan</h4>
  <p>Berperan penting dalam pencegahan duplikasi pada <code>INSERT ... ON CONFLICT</code> di Bab 14.</p>
  <p><strong>Sumber:</strong> PostgreSQL 19 Documentation, Bab 5.4 (Constraints) dan CREATE TABLE.</p>
  </details>
  <details>
  <summary><h3>D. Strategi UUIDv4 vs UUIDv7 untuk Kunci Utama Terdistribusi</h3></summary>
  <p><strong>Catatan:</strong> Memilih varian UUID yang ramah urutan penyimpanan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan sifat acak UUIDv4 dari urutan waktu monoton UUIDv7 (RFC 9562) pada DDL modern.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Keunggulan UUIDv7 yang menyisipkan stempel waktu 48-bit di bagian awal untuk mengurangi penyebaran tulis acak.</li>
    <li>Kesesuaian UUID untuk aplikasi offline-first atau microservices yang menghasilkan ID sebelum <code>INSERT</code>.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>UUIDv7: standar RFC 9562 berformat 128-bit yang diawali Unix timestamp milidetik (48-bit) diikuti bit acak, sehingga nilainya terurut secara kronologis.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Gunakan <code>BIGINT IDENTITY</code> bila seluruh penulisan terpusat di satu database. 2) Pilih UUIDv7 (disimpan dalam tipe <code>UUID</code> biner 16 bita) bila butuh pengenal global dari klien. 3) Hindari UUIDv4 acak pada tabel sangat besar bila alternatif monoton tersedia.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sebanyak 100.000 ID UUIDv7 yang dibuat berurutan per milidetik memiliki awalan 48-bit yang selalu naik, sehingga posisi penyisipan baru cenderung terkumpul di ujung kanan struktur penyimpanan dibanding UUIDv4 yang tersebar acak di seluruh rentang 128-bit. Latihan: Berapa bit sisa untuk versi, varian, dan keacakan dalam UUIDv7 128-bit setelah 48-bit timestamp? Jawaban: <code>128 - 48 = 80</code> bit.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas algoritma internal pemisahan halaman B-tree (Buku 03).</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan tipe <code>UUID</code> di Bab 3 dengan praktik penyisipan massal Bab 16.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpan UUIDv7 sebagai string huruf besar 36 karakter alih-alih tipe biner 16 bita.</p>
  <p><strong>Sumber:</strong> PostgreSQL 19 Documentation, Bab 5.4 (Constraints) dan CREATE TABLE.</p>
  </details>
  <details>
  <summary><h3>E. Dampak Imutabilitas PK terhadap Migrasi dan Integritas</h3></summary>
  <p><strong>Catatan:</strong> Menjaga stabilitas kunci utama selama siklus hidup sistem.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan biaya perubahan nilai <code>PRIMARY KEY</code> dan menyusun alternatif aman jika terpaksa mengganti skema PK.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Dampak pembaruan nilai PK terhadap tabel anak, cache aplikasi, dan tautan URL eksternal.</li>
    <li>Perbedaan antara mengubah tipe PK (misal <code>INTEGER</code> ke <code>BIGINT</code>) vs mengubah nilai semantiknya.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Imutabilitas kunci: prinsip bahwa setelah satu baris dibuat, nilai <code>PRIMARY KEY</code>-nya tidak pernah diubah sepanjang hidup baris tersebut.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Jangan ekspos ID internal berurutan jika memicu kebocoran volume bisnis (pakai kolom <code>kode_publik</code> terpisah). 2) Jangan pernah memakai kolom yang dapat disunting pengguna sebagai PK. 3) Jika harus memperbesar tipe PK dari <code>INT</code> ke <code>BIGINT</code>, rencanakan migrasi bertahap.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sebuah tabel <code>artikel</code> dirujuk oleh 3 tabel anak (<code>komentar</code> 50.000 baris, <code>suka</code> 200.000 baris, <code>tag</code> 15.000 baris). Mengubah 1% PK artikel yang rata-rata terkait proporsional akan menyentuh sekitar <code>0,01 × (50.000 + 200.000 + 15.000) = 2.650</code> baris anak. Latihan: Mengapa lebih aman memisahkan <code>id</code> internal dan <code>slug</code> URL? Jawaban: Karena <code>slug</code> dapat berubah saat judul artikel disunting tanpa mengganggu relasi tabel anak.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas prosedur migrasi fisik zero-downtime terperinci sebelum Bab 17.</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan pembaca untuk aturan aksi referensial <code>ON UPDATE</code> pada Bab 8.</p>
  <p><strong>Sumber:</strong> C. J. Date (2004), An Introduction to Database Systems, edisi ke-8, Bagian II (Integrity).</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Kunci Asing (FOREIGN KEY) dan Aksi Referensial</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan penerapan integritas referensial antar tabel induk dan tabel anak melalui DDL.</p>
  <details>
  <summary><h3>A. Anatomi FOREIGN KEY dan Syarat Tabel Referensi</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan kolom anak ke kunci unik atau utama di tabel induk.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mendeklarasikan batasan <code>FOREIGN KEY</code> tunggal dan komposit dengan tipe data yang cocok.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Syarat wajib bahwa kolom target di tabel induk memiliki <code>PRIMARY KEY</code> atau <code>UNIQUE</code>.</li>
    <li>Kesesuaian tipe data dan collation antara kolom anak (referencing) dan induk (referenced).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Integritas referensial: jaminan bahwa setiap nilai bukan-<code>NULL</code> pada kolom FK tabel anak selalu memiliki pasangan yang cocok di tabel induk.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Buat tabel induk terlebih dahulu. 2) Pastikan tipe kolom FK identik (misal keduanya <code>BIGINT</code>). 3) Deklarasikan <code>CONSTRAINT fk_anak_induk FOREIGN KEY (id_induk) REFERENCES induk(id)</code>.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Tabel <code>pesanan</code> memiliki FK <code>id_pelanggan</code> ke <code>pelanggan(id)</code> yang berisi ID 1 sampai 50. Mencoba menyisipkan pesanan dengan <code>id_pelanggan = 99</code> ditolak dengan galat foreign key violation (<code>SQLSTATE 23503</code>). Latihan: Jika tabel <code>pelanggan</code> memakai <code>BIGINT</code>, apakah aman membuat kolom FK bertipe <code>INTEGER</code>? Jawaban: Tidak, karena saat nilai pelanggan melampaui 2.147.483.647, penyisipan pesanan baru akan gagal.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas join relasional <code>INNER/LEFT JOIN</code> untuk membaca gabungan tabel (Buku 01).</p>
  <h4>Keterkaitan</h4>
  <p>Mengandalkan keberadaan kunci utama/unik dari Bab 6 dan 7.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa mengaktifkan <code>PRAGMA foreign_keys = ON;</code> pada setiap koneksi SQLite sehingga batasan FK diabaikan diam-diam.</p>
  <p><strong>Sumber:</strong> PostgreSQL 19 Documentation, Bab 5.4 (Constraints) dan CREATE TABLE. Silberschatz, Korth, dan Sudarshan (2020), Database System Concepts, edisi ke-7, Bab 3 & Bab 4.</p>
  </details>
  <details>
  <summary><h3>B. Aksi ON DELETE: RESTRICT, NO ACTION, CASCADE, SET NULL, SET DEFAULT</h3></summary>
  <p><strong>Catatan:</strong> Mengendalikan efek penghapusan baris induk terhadap baris anak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih aksi <code>ON DELETE</code> yang paling aman untuk setiap jenis relasi bisnis.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbedaan halus <code>NO ACTION</code> (memungkinkan pengecekan ditunda) vs <code>RESTRICT</code> (penolakan seketika).</li>
    <li>Risiko kehilangan data tak sengaja pada <code>ON DELETE CASCADE</code> untuk tabel finansial.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p><code>CASCADE</code>: otomatis menghapus baris anak saat induk dihapus. <code>SET NULL</code>: mengubah nilai FK anak menjadi <code>NULL</code>. <code>RESTRICT</code>: menolak penghapusan induk jika masih ada anak.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Gunakan <code>RESTRICT</code> atau <code>NO ACTION</code> untuk entitas transaksi/keuangan (faktur, pembayaran). 2) Gunakan <code>CASCADE</code> hanya untuk detail turunan murni (misal item keranjang sementara). 3) Gunakan <code>SET NULL</code> bila baris anak tetap valid tanpa induk (misal kategori dihapus).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pelanggan #7 memiliki 12 pesanan dan 3 item keranjang. Jika <code>pesanan</code> memakai <code>ON DELETE RESTRICT</code> dan <code>keranjang</code> memakai <code>CASCADE</code>, penghapusan Pelanggan #7 ditolak dan seluruh 12 pesanan serta 3 item keranjang tetap utuh. Latihan: Berapa baris anak yang hilang jika 1 baris induk dengan 45 detail item dihapus pada relasi <code>ON DELETE CASCADE</code>? Jawaban: 45 baris detail (plus 1 baris induk = 46 baris total).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas implementasi soft delete pada tingkat aplikasi (dibahas di Bab 13).</p>
  <h4>Keterkaitan</h4>
  <p>Berinteraksi langsung dengan perintah <code>DELETE</code> pada Bab 13 dan <code>DROP</code> pada Bab 10.</p>
  <p><strong>Sumber:</strong> PostgreSQL 19 Documentation, Bab 5.4 (Constraints) dan CREATE TABLE.</p>
  </details>
  <details>
  <summary><h3>C. Aksi ON UPDATE dan Batasan Relasi Sirkular</h3></summary>
  <p><strong>Catatan:</strong> Menangani pembaruan kunci induk serta ketergantungan melingkar antar dua tabel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan kebijakan <code>ON UPDATE</code> dan memecahkan kebuntuan pembuatan dua tabel yang saling merujuk.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Alasan <code>ON UPDATE RESTRICT</code> lebih dianjurkan bila memakai surrogate key imutabel.</li>
    <li>Cara membuat dua tabel saling merujuk dengan <code>CREATE TABLE</code> lalu menambahkan FK kedua via <code>ALTER TABLE</code>.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Relasi sirkular: kondisi ketika Tabel A merujuk ke Tabel B dan Tabel B juga merujuk ke Tabel A (contoh: <code>departemen.id_kepala -> karyawan.id</code> dan <code>karyawan.id_dept -> departemen.id</code>).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Buat Tabel A tanpa FK ke B. 2) Buat Tabel B dengan FK ke A. 3) Gunakan <code>ALTER TABLE A ADD CONSTRAINT ... FOREIGN KEY (...) REFERENCES B(...)</code>. 4) Jadikan minimal satu FK bernilai nullable agar baris pertama dapat disisipkan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk memasukkan departemen pertama (<code>id=1</code>) dan kepala pertamanya (<code>id=10</code>) secara melingkar, sisipkan departemen dengan <code>id_kepala = NULL</code>, sisipkan karyawan 10 dengan <code>id_dept = 1</code>, lalu perbarui <code>id_kepala = 10</code> (total 3 pernyataan DML). Latihan: Mengapa penyisipan pertama gagal jika kedua kolom FK disetel <code>NOT NULL</code> tanpa deferrable? Jawaban: Karena kedua tabel saling menunggu keberadaan baris di tabel pasangannya (circular dependency deadlock).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas isolasi transaksi tingkat lanjut (Buku 04).</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan pemahaman batasan tertunda (deferrable) pada subbab 8E dan <code>ALTER TABLE</code> pada Bab 9.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencoba menjalankan dua pernyataan <code>CREATE TABLE</code> saling merujuk dalam satu urutan linear sehingga tabel pertama gagal dibuat.</p>
  <p><strong>Sumber:</strong> PostgreSQL 19 Documentation, Bab 5.4 (Constraints) dan CREATE TABLE. MySQL 8.4 Reference Manual, Bab 15.1.20 (CREATE TABLE and Constraints).</p>
  </details>
  <details>
  <summary><h3>D. FOREIGN KEY Komposit dan Perilaku MATCH SIMPLE vs MATCH FULL</h3></summary>
  <p><strong>Catatan:</strong> Mengelola kunci asing multi-kolom yang dapat mengandung NULL.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memprediksi perilaku validasi ketika sebagian kolom pada FK komposit bernilai <code>NULL</code>.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Default standar <code>MATCH SIMPLE</code>: bila salah satu kolom FK bernilai <code>NULL</code>, baris lolos tanpa pemeriksaan tabel induk.</li>
    <li>Aturan ketat <code>MATCH FULL</code>: seluruh kolom FK harus terisi semua atau <code>NULL</code> semua.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p><code>MATCH SIMPLE</code>: membiarkan kombinasi parsial seperti <code>(10, NULL)</code> lolos validasi. <code>MATCH FULL</code>: menolak kombinasi parsial <code>(10, NULL)</code>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Periksa apakah kolom-kolom FK komposit boleh bernilai <code>NULL</code> sebagian. 2) Jika tidak boleh, tambahkan <code>MATCH FULL</code> pada deklarasi FK (atau jadikan semua kolom <code>NOT NULL</code>). 3) Uji dengan baris uji parsial-NULL.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Tabel memiliki <code>FOREIGN KEY (kode_wilayah, kode_cabang) REFERENCES cabang(kode_wilayah, kode_cabang)</code>. Dengan <code>MATCH SIMPLE</code>, baris <code>('99', NULL)</code> lolos masuk meskipun wilayah <code>'99'</code> tidak ada. Dengan <code>MATCH FULL</code>, baris tersebut ditolak. Latihan: Baris manakah yang lolos pada <code>MATCH FULL</code> antara <code>('JKT', '01')</code> (valid), <code>('JKT', NULL)</code>, dan <code>(NULL, NULL)</code>? Jawaban: <code>('JKT', '01')</code> dan <code>(NULL, NULL)</code> lolos; <code>('JKT', NULL)</code> ditolak.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas <code>MATCH PARTIAL</code> yang belum didukung penuh pada mayoritas RDBMS.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi pemahaman batasan komposit dari Bab 7C.</p>
  <p><strong>Sumber:</strong> ISO/IEC 9075-2:2023 (SQL/Foundation), Bagian 11 (Table Constraints dan Referential Integrity). PostgreSQL 19 Documentation, Bab 5.4 (Constraints) dan CREATE TABLE.</p>
  </details>
  <details>
  <summary><h3>E. Batasan DEFERRABLE dan INITIALLY DEFERRED</h3></summary>
  <p><strong>Catatan:</strong> Menunda pemeriksaan integritas hingga akhir transaksi untuk pembaruan bertukar nilai.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menggunakan <code>DEFERRABLE INITIALLY DEFERRED</code> untuk kasus penyisipan sirkular atau penukaran nilai unik.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbedaan <code>INITIALLY IMMEDIATE</code> (dicek tiap pernyataan) dibanding <code>INITIALLY DEFERRED</code> (dicek saat <code>COMMIT</code>).</li>
    <li>Catatan bahwa <code>CHECK</code> dan <code>NOT NULL</code> di PostgreSQL tidak dapat dijadikan deferrable.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Deferrable constraint: batasan integritas (PK, UNIQUE, FK) yang pemeriksaannya dapat ditunda hingga transaksi selesai dikomit.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Deklarasikan batasan dengan <code>DEFERRABLE INITIALLY DEFERRED</code> (atau panggil <code>SET CONSTRAINTS ... DEFERRED</code> dalam transaksi). 2) Lakukan perubahan sementara yang melanggar batas di tengah transaksi. 3) Pastikan keadaan akhir valid sebelum <code>COMMIT</code>.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dua baris memiliki urutan <code>(A, pos=1)</code> dan <code>(B, pos=2)</code> pada kolom <code>UNIQUE</code>. Menukar posisi langsung menjadi <code>A=2</code> memicu bentrok di mode immediate. Dengan <code>DEFERRABLE INITIALLY DEFERRED</code>, dua perintah <code>UPDATE</code> (<code>A->2</code>, <code>B->1</code>) berjalan sukses dan tervalidasi sah saat <code>COMMIT</code>. Latihan: Kapan galat akan dilempar jika kita lupa menjalankan <code>UPDATE B SET pos = 1</code>? Jawaban: Tepat saat perintah <code>COMMIT</code> dijalankan, bukan pada pernyataan <code>UPDATE A</code>.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas kontrol transaksi dan titik simpan <code>SAVEPOINT</code> secara mendalam (Buku 04).</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan kasus relasi sirkular 8C dengan aturan keamanan DDL di Bab 17.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap seluruh jenis batasan termasuk <code>NOT NULL</code> dapat ditunda hingga akhir transaksi.</p>
  <p><strong>Sumber:</strong> PostgreSQL 19 Documentation, Bab 5.4 (Constraints) dan CREATE TABLE.</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: ALTER TABLE dan Evolusi Skema Tabel</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas pengubahan struktur tabel hidup secara aman dengan meminimalkan kunci dan penulisan ulang tabel.</p>
  <details>
  <summary><h3>A. Menambah Kolom Baru (ADD COLUMN) dan Dampak Nilai Bawaan</h3></summary>
  <p><strong>Catatan:</strong> Menambahkan atribut baru tanpa memblokir tabel raksasa terlalu lama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih cara menambahkan kolom nullable, default konstan, atau default volatil pada tabel besar.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Optimalisasi metadata-only di PostgreSQL 11+ untuk <code>ADD COLUMN ... DEFAULT konstan</code>.</li>
    <li>Risiko penulisan ulang seluruh tabel (table rewrite) ketika memakai nilai bawaan volatil seperti <code>clock_timestamp()</code>.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Table rewrite: operasi DDL yang menyalin dan menulis ulang seluruh baris fisik tabel di disk sambil menahan kunci eksklusif.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Tambahkan kolom sebagai nullable atau dengan <code>DEFAULT</code> konstan. 2) Hindari default fungsi volatil saat menambah kolom pada tabel jutaan baris. 3) Isi nilai historis bertahap dengan <code>UPDATE</code> batch bila perlu.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Menambah kolom <code>status VARCHAR(16) DEFAULT 'aktif'</code> pada tabel 10.000.000 baris di PostgreSQL 11+ hanya memperbarui metadata katalog (selesai dalam hitungan milidetik). Sebaliknya, menambah kolom dengan default volatil memaksa pembaruan 10.000.000 baris sekaligus. Latihan: Mengapa lebih aman menambah kolom tanpa <code>NOT NULL</code> terlebih dahulu pada tabel produksi? Jawaban: Agar kolom dapat diisi bertahap dan batasan <code>NOT NULL</code> ditambahkan kemudian tanpa gagal akibat baris lama.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pengaturan lock timeout dan pola expand-contract penuh (dibahas di Bab 17).</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan konsep tipe data Bab 3 dan <code>DEFAULT</code> Bab 5 pada tabel eksisting.</p>
  <p><strong>Sumber:</strong> PostgreSQL 19 Documentation, Bab 5.8 (Modifying Tables) dan referensi ALTER/DROP TABLE.</p>
  </details>
  <details>
  <summary><h3>B. Menghapus Kolom (DROP COLUMN) dan Kolom Tersembunyi</h3></summary>
  <p><strong>Catatan:</strong> Menghilangkan atribut usang dengan memperhatikan ketergantungan objek.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghapus kolom secara aman tanpa mematahkan aplikasi aktif maupun objek dependen.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perilaku PostgreSQL yang menandai kolom terhapus di katalog (tanpa langsung memangkas ruang disk).</li>
    <li>Penolakan default <code>DROP COLUMN</code> bila kolom dirujuk oleh batasan FK atau objek lain.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Logical column drop: penghapusan definisi kolom dari katalog sehingga tidak terlihat kueri, sementara ruang fisik baru dibebaskan saat pembersihan/rewrite.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Hentikan seluruh pembacaan dan penulisan aplikasi ke kolom target. 2) Verifikasi tidak ada FK atau objek dependen. 3) Jalankan <code>ALTER TABLE tbl DROP COLUMN nama_kolom;</code> (tanpa <code>CASCADE</code> otomatis).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Tabel memiliki 1.000.000 baris dengan kolom <code>catatan_lama</code> rata-rata 50 bita (sekitar 50 MB). Setelah <code>DROP COLUMN</code> di PostgreSQL, ukuran file tabel di disk tetap sama hingga terjadi rewrite atau pemeliharaan fisik; kolom baru yang ditambahkan nanti tidak lagi bentrok dengan nama lama. Latihan: Bagaimana cara memaksa penghapusan bila kolom dirujuk oleh FK? Jawaban: Hapus FK terlebih dahulu secara eksplisit agar dampak ke tabel lain terkendali, alih-alih memakai <code>CASCADE</code> membabi buta.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas perintah pemeliharaan fisik <code>VACUUM FULL</code> secara rinci (Buku 03).</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi siklus perubahan kolom bersama migrasi aman pada Bab 17.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghapus kolom saat versi aplikasi lama masih mengirim <code>INSERT</code> ke kolom tersebut sehingga menyebabkan galat produksi.</p>
  <p><strong>Sumber:</strong> PostgreSQL 19 Documentation, Bab 5.8 (Modifying Tables) dan referensi ALTER/DROP TABLE.</p>
  </details>
  <details>
  <summary><h3>C. Mengubah Tipe Data Kolom dan Klausa USING</h3></summary>
  <p><strong>Catatan:</strong> Mengonversi tipe data kolom beserta aturan transformasi nilainya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memperlebar atau mengonversi tipe kolom secara aman dengan klausa <code>USING</code>.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbedaan pelebaran metadata-only (<code>VARCHAR(50)</code> ke <code>VARCHAR(100)</code>) vs perubahan yang memicu rewrite (<code>INTEGER</code> ke <code>BIGINT</code>).</li>
    <li>Transformasi nilai eksplisit memakai <code>ALTER COLUMN ... TYPE ... USING ekspresi</code> di PostgreSQL.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Klausa <code>USING</code>: ekspresi SQL di PostgreSQL untuk menentukan cara mengubah nilai lama menjadi nilai baru saat tipe data tidak dapat dikonversi otomatis.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Cek apakah konversi bersifat memperlebar atau mempersempit. 2) Lakukan backup atau uji di staging. 3) Gunakan <code>USING</code> bila diperlukan konversi format (misal string angka ke <code>NUMERIC</code>).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Mengubah <code>VARCHAR(30)</code> menjadi <code>VARCHAR(120)</code> di PostgreSQL tidak menulis ulang baris tabel. Sebaliknya, mengubah <code>INTEGER</code> ke <code>BIGINT</code> pada 5.000.000 baris menulis ulang seluruh 5.000.000 baris karena ukuran setiap field berubah dari 4 bita menjadi 8 bita. Latihan: Apa yang terjadi jika mempersempit <code>VARCHAR(100)</code> ke <code>VARCHAR(20)</code> saat ada 1 baris berisi 25 karakter? Jawaban: Perintah <code>ALTER TABLE</code> gagal dan seluruh perubahan dibatalkan.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pemrosesan konversi tipe di dalam kueri pelaporan <code>CAST</code> (Buku 01).</p>
  <h4>Keterkaitan</h4>
  <p>Menyokong pencegahan integer overflow yang telah dihitung pada Bab 3A.</p>
  <p><strong>Sumber:</strong> PostgreSQL 19 Documentation, Bab 5.8 (Modifying Tables) dan referensi ALTER/DROP TABLE. MySQL 8.4 Reference Manual, Bab 15.1.9 (ALTER TABLE) dan Bab 15.2.7 (INSERT).</p>
  </details>
  <details>
  <summary><h3>D. Menambah dan Memvalidasi Batasan: NOT VALID dan VALIDATE CONSTRAINT</h3></summary>
  <p><strong>Catatan:</strong> Menegakkan batasan baru pada tabel besar tanpa memblokir penulisan lama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membagi penambahan batasan <code>CHECK</code> atau <code>FOREIGN KEY</code> menjadi dua tahap minim kunci.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Tahap 1: <code>ADD CONSTRAINT ... NOT VALID</code> (kunci eksklusif singkat, langsung melindungi data baru).</li>
    <li>Tahap 2: <code>VALIDATE CONSTRAINT</code> (memeriksa data lama tanpa memblokir operasi <code>INSERT/UPDATE</code> biasa).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p><code>NOT VALID</code>: opsi DDL PostgreSQL yang menunda pemindaian baris lama saat batasan baru ditambahkan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Tambahkan batasan dengan <code>NOT VALID</code>. 2) Perbaiki baris lama yang melanggar aturan secara bertahap. 3) Jalankan <code>ALTER TABLE tbl VALIDATE CONSTRAINT nama;</code>.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Tabel transaksi 20.000.000 baris perlu ditambah <code>CHECK (jumlah > 0)</code>. Menambahnya langsung memindai 20.000.000 baris sambil memblokir seluruh penulisan. Dengan dua tahap <code>NOT VALID</code> lalu <code>VALIDATE CONSTRAINT</code>, penguncian penulisan hanya berlangsung saat modifikasi katalog, sedangkan pemindaian 20.000.000 baris berjalan paralel dengan <code>INSERT</code> baru. Latihan: Apakah baris baru yang melanggar aturan setelah <code>NOT VALID</code> tetap ditolak? Jawaban: Ya, <code>NOT VALID</code> langsung berlaku untuk semua penulisan baru.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas teknik <code>ADD CONSTRAINT ... USING INDEX</code> untuk indeks unik konkuren (Buku 03).</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi praktik terbaik penerapan batasan Bab 6 dan 8 pada sistem produksi aktif.</p>
  <h4>Kesalahan umum</h4>
  <p>Menjalankan <code>ADD CONSTRAINT</code> normal pada jam sibuk sehingga antrean kunci menghentikan layanan aplikasi.</p>
  <p><strong>Sumber:</strong> PostgreSQL 19 Documentation, Bab 5.8 (Modifying Tables) dan referensi ALTER/DROP TABLE.</p>
  </details>
  <details>
  <summary><h3>E. Mengganti Nama Tabel dan Kolom (RENAME)</h3></summary>
  <p><strong>Catatan:</strong> Memahami dampak pemindahan nama objek terhadap kode klien dan dependensi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjalankan <code>RENAME TO</code> dan <code>RENAME COLUMN</code> sambil menjaga kompatibilitas mundur.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penggantian nama kolom yang hanya mengubah metadata katalog (tidak menulis ulang data).</li>
    <li>Risiko memutus kueri SQL mentah, ORM, dan skrip ETL yang merujuk nama lama.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p><code>RENAME</code>: perintah DDL pengubah label pengenal tabel atau kolom tanpa mengubah isi baris atau nilai kunci.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Hindari mengganti nama langsung di produksi pada sistem multi-layanan. 2) Bila wajib, lakukan secara terkoordinasi atau gunakan pola tambah-kolom-baru lalu salin (Bab 17). 3) Perbarui seluruh skrip migrasi dan dokumentasi skema.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Mengganti nama kolom <code>tgl_lahir</code> menjadi <code>tanggal_lahir</code> memakan waktu kurang dari 5 milidetik di katalog, namun jika 4 layanan mikro masih menulis ke <code>tgl_lahir</code>, seluruh 4 layanan tersebut akan mengalami galat <code>column does not exist</code> sampai di-deploy ulang. Latihan: Berapa baris data yang disalin ulang saat menjalankan <code>ALTER TABLE produk RENAME TO barang;</code>? Jawaban: 0 baris (murni perubahan metadata).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas penggunaan <code>View</code> sebagai lapisan alias kompatibilitas mundur (Buku 06).</p>
  <h4>Keterkaitan</h4>
  <p>Mengarahkan pembaca ke pola migrasi zero-downtime pada Bab 17.</p>
  <p><strong>Sumber:</strong> PostgreSQL 19 Documentation, Bab 5.8 (Modifying Tables) dan referensi ALTER/DROP TABLE.</p>
  </details>
  <details>
  <summary><h3>F. Keterbatasan ALTER TABLE di SQLite dan Strategi Rebuild</h3></summary>
  <p><strong>Catatan:</strong> Menangani mesin yang tidak mendukung seluruh sub-perintah ALTER TABLE.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu melakukan perubahan skema kompleks di SQLite dengan prosedur 12 langkah resmi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Keterbatasan SQLite yang tidak mendukung penambahan/penghapusan batasan <code>CHECK/FK</code> atau perubahan tipe kolom langsung via <code>ALTER TABLE</code>.</li>
    <li>Pola aman: buat tabel baru, salin data, hapus tabel lama, ganti nama tabel baru dalam satu transaksi.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Table rebuild pattern: prosedur standar SQLite untuk memodifikasi skema tabel secara penuh ketika <code>ALTER TABLE</code> tidak mencukupi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Matikan sementara <code>PRAGMA foreign_keys = OFF;</code>. 2) Mulai transaksi. 3) Buat <code>tabel_baru</code> dengan skema final. 4) Salin data via <code>INSERT INTO tabel_baru SELECT ... FROM tabel_lama;</code>. 5) <code>DROP TABLE tabel_lama;</code> dan <code>RENAME</code>. 6) Jalankan <code>PRAGMA foreign_key_check;</code> lalu aktifkan FK kembali dan komit.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Mengubah kolom <code>harga</code> dari <code>TEXT</code> ke <code>INTEGER</code> di SQLite pada tabel 50.000 baris mengharuskan pembuatan tabel baru dan penyalinan seluruh 50.000 baris. Verifikasi pasca-salin dengan <code>PRAGMA foreign_key_check;</code> memastikan 0 pelanggaran referensi. Latihan: Mengapa <code>PRAGMA foreign_keys</code> harus dimatikan sementara saat rebuild di SQLite? Jawaban: Agar perintah <code>DROP TABLE tabel_lama</code> tidak memicu kesalahan referensi atau penghapusan berantai pada tabel anak.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas mekanisme replikasi SQLite seperti Litestream.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan perbedaan dialek Bab 1C dengan praktik migrasi SQLite.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa menyalakan kembali <code>PRAGMA foreign_keys = ON</code> atau lupa memeriksa <code>foreign_key_check</code> setelah rebuild tabel.</p>
  <p><strong>Sumber:</strong> SQLite 3 Documentation (ALTER TABLE Limitations).</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: DROP, TRUNCATE, dan Ketergantungan Objek (CASCADE/RESTRICT)</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas penghapusan struktur tabel serta pengosongan tabel secara aman dengan kesadaran dependensi.</p>
  <details>
  <summary><h3>A. DROP TABLE IF EXISTS dan Risiko Permanen Penghapusan</h3></summary>
  <p><strong>Catatan:</strong> Menghapus objek tabel beserta seluruh metadata dan datanya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menulis perintah <code>DROP TABLE</code> yang aman dan idempoten untuk skrip pembersihan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penggunaan <code>IF EXISTS</code> untuk mencegah galat pada skrip teardown yang dijalankan ulang.</li>
    <li>Peringatan bahwa <code>DROP TABLE</code> tidak dapat dibatalkan pada mesin ber-komit implisit.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p><code>DROP TABLE</code>: perintah DDL yang menghapus definisi tabel, seluruh baris data, batasan, dan indeks terkait dari katalog.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Pastikan target bukan tabel aktif dengan memeriksa katalog dan nama skema lengkap. 2) Ambil cadangan sebelum penghapusan di produksi. 3) Gunakan <code>DROP TABLE IF EXISTS skema.tabel RESTRICT;</code>.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Skrip pengujian membuat 3 tabel sementara. Menjalankan <code>DROP TABLE IF EXISTS ... RESTRICT</code> sebanyak 2 kali berturut-turut tidak memunculkan galat pada putaran ke-2 (idempoten). Latihan: Apa perbedaan antara mengosongkan tabel dan menjalankan <code>DROP TABLE</code>? Jawaban: Mengosongkan tabel mempertahankan struktur kolom dan batasan (0 baris), sedangkan <code>DROP TABLE</code> menghapus struktur tabel sekaligus datanya.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pemulihan point-in-time recovery (PITR) berbasis backup fisik.</p>
  <h4>Keterkaitan</h4>
  <p>Berpasangan dengan strategi penghapusan baris DML pada Bab 13.</p>
  <p><strong>Sumber:</strong> PostgreSQL 19 Documentation, Bab 5.8 (Modifying Tables) dan referensi ALTER/DROP TABLE. MySQL 8.4 Reference Manual, Bab 15.1.9 (ALTER TABLE) dan Bab 15.2.7 (INSERT).</p>
  </details>
  <details>
  <summary><h3>B. DROP dengan RESTRICT vs CASCADE pada Graf Dependensi</h3></summary>
  <p><strong>Catatan:</strong> Mengendalikan efek domino ketika tabel atau batasan dihapus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memetakan dependensi keluar sebelum memilih opsi <code>RESTRICT</code> atau <code>CASCADE</code>.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Sifat <code>RESTRICT</code> (default aman) yang memblokir penghapusan jika masih ada FK atau objek dependen.</li>
    <li>Bahaya <code>CASCADE</code> yang dapat diam-diam menghapus batasan FK di tabel lain atau objek turunan.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Graf dependensi: jaringan keterkaitan antar objek database (tabel anak merujuk tabel induk, tampilan merujuk tabel).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Identifikasi semua tabel anak yang merujuk tabel target. 2) Hapus atau putuskan FK secara eksplisit terlebih dahulu. 3) Gunakan <code>RESTRICT</code> pada seluruh skrip produksi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Tabel <code>kategori</code> dirujuk oleh <code>produk</code> dan <code>diskon</code> (2 FK dependen). Menjalankan <code>DROP TABLE kategori RESTRICT;</code> gagal dan menjaga integritas kedua tabel. Menjalankan <code>DROP TABLE kategori CASCADE;</code> di PostgreSQL menghapus tabel <code>kategori</code> sekaligus menghapus kedua batasan FK pada <code>produk</code> dan <code>diskon</code> (tabel anaknya tetap ada tetapi kehilangan integritas referensial). Latihan: Apa risiko tersembunyi setelah <code>CASCADE</code> menghapus FK di tabel anak? Jawaban: Baris anak kini dapat menerima ID kategori fiktif (orphan rows) karena FK-nya hilang.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas dependensi terhadap <code>View</code> dan <code>Stored Procedure</code> secara mendalam (Buku 06).</p>
  <h4>Keterkaitan</h4>
  <p>Berkaitan langsung dengan pemetaan katalog sistem di Bab 1D.</p>
  <h4>Kesalahan umum</h4>
  <p>Menambahkan <code>CASCADE</code> secara otomatis tiap kali <code>DROP TABLE</code> gagal karena ketergantungan.</p>
  <p><strong>Sumber:</strong> PostgreSQL 19 Documentation, Bab 5.8 (Modifying Tables) dan referensi ALTER/DROP TABLE.</p>
  </details>
  <details>
  <summary><h3>C. TRUNCATE TABLE: Cara Kerja, Kecepatan, dan Batasan FK</h3></summary>
  <p><strong>Catatan:</strong> Mengosongkan seluruh isi tabel tanpa memindai baris satu per satu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan kapan <code>TRUNCATE TABLE</code> boleh digunakan serta konsekuensinya terhadap identity/sequence.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Mengapa <code>TRUNCATE</code> jauh lebih cepat daripada <code>DELETE</code> tanpa <code>WHERE</code> pada tabel jutaan baris.</li>
    <li>Opsi <code>RESTART IDENTITY</code> vs <code>CONTINUE IDENTITY</code> (PostgreSQL) serta penolakan jika tabel dirujuk FK aktif.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p><code>TRUNCATE TABLE</code>: perintah DDL yang langsung melepaskan seluruh halaman alokasi data tabel sehingga menghasilkan 0 baris dengan overhead log minimal.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Pastikan tidak ada tabel anak ber-FK yang masih merujuk tabel target (kecuali dikosongkan bersama). 2) Pilih <code>RESTART IDENTITY</code> bila ingin mereset penomoran kembali ke awal. 3) Jalankan hanya pada tabel staging, log uji, atau saat reset penuh yang disetujui.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Mengosongkan tabel log berisi 5.000.000 baris memakai <code>DELETE</code> mencatat jutaan penghapusan baris; memakai <code>TRUNCATE TABLE log_uji RESTART IDENTITY;</code> melepaskan halaman penyimpanan seketika dan mereset penghitung ID kembali ke 1. Latihan: Di PostgreSQL, apa hasil pada tabel anak jika <code>TRUNCATE induk CASCADE;</code> dijalankan ketika tabel anak memiliki 200 baris? Jawaban: Seluruh 200 baris di tabel anak ikut dikosongkan menjadi 0 baris.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas dampak <code>TRUNCATE</code> pada pemicu per-baris (<code>BEFORE/AFTER DELETE</code>, dibahas di Buku 06).</p>
  <h4>Keterkaitan</h4>
  <p>Akan dibandingkan secara sistematis dengan <code>DELETE</code> pada Bab 13B.</p>
  <p><strong>Sumber:</strong> PostgreSQL 19 Documentation, Bab 5.8 (Modifying Tables) dan referensi ALTER/DROP TABLE. Microsoft Learn, SQL Server T-SQL Reference (ALTER TABLE, TRUNCATE TABLE, INSERT).</p>
  </details>
  <details>
  <summary><h3>D. Melepas dan Menghapus Partisi Lama (DETACH vs DROP)</h3></summary>
  <p><strong>Catatan:</strong> Membuang data historis dalam jumlah masif tanpa membebani mesin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengarsipkan data tahunan dari tabel berpartisi dengan <code>DETACH PARTITION</code>.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbedaan <code>DETACH PARTITION</code> (menyimpan data sebagai tabel mandiri untuk arsip) dibanding <code>DROP TABLE partisi</code> (hapus permanen).</li>
    <li>Manfaat performa saat merotasi data bulanan dibandingkan menjalankan <code>DELETE</code> jutaan baris.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p><code>DETACH PARTITION</code>: perintah DDL yang memisahkan satu partisi anak dari tabel induk berpartisi tanpa menghapus baris datanya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Pastikan tidak ada proses aktif menulis ke partisi tertua. 2) Jalankan <code>ALTER TABLE log_event DETACH PARTITION log_event_2024_01;</code> (tambahkan <code>CONCURRENTLY</code> di PostgreSQL 14+ bila perlu). 3) Cadangkan tabel hasil lepas lalu <code>DROP TABLE</code> jika masa retensi habis.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Tabel induk memiliki 24 partisi bulanan (masing-masing 4.000.000 baris; total 96.000.000 baris). Melepas 1 partisi tertua mengurangi isi tabel induk menjadi 92.000.000 baris secara instan tanpa membuat fragmentasi baris mati. Latihan: Jika retensi wajib 12 bulan, berapa partisi yang dipertahankan aktif setelah tahun ke-2 selesai? Jawaban: 12 partisi terbaru (12 partisi terlama dilepas/diarsipkan).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas konfigurasi backup eksternal ke object storage.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan konsep partisi deklaratif dari Bab 4E.</p>
  <h4>Kesalahan umum</h4>
  <p>Menjalankan <code>DELETE</code> 10.000.000 baris sekaligus pada tabel berpartisi alih-alih melepas partisi bulan terkait.</p>
  <p><strong>Sumber:</strong> PostgreSQL 19 Documentation, Bab 5.8 (Modifying Tables) dan referensi ALTER/DROP TABLE.</p>
  </details>
  <details>
  <summary><h3>E. Pola Deprekasi Tabel Aman (Rename-Hold-Drop)</h3></summary>
  <p><strong>Catatan:</strong> Mencegah penghapusan permanen yang fatal dengan masa karantina tabel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan siklus hidup penghentian tabel secara disiplin di lingkungan produksi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Tahap 1: Ubah nama tabel ke prefiks <code>_deprecated_YYYYMMDD_</code> dan cabut hak tulis aplikasi.</li>
    <li>Tahap 2: Tahan selama periode observasi (misal 14-30 hari) sebelum mengeksekusi <code>DROP TABLE</code> permanen.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Masa karantina skema: jeda waktu antara penonaktifan tabel dan penghapusan permanennya guna memastikan tidak ada proses batch tersembunyi yang masih bergantung.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Verifikasi log akses kueri menunjukkan 0 akses dalam 30 hari terakhir. 2) Ubah nama tabel dan arsipkan dump DDL+data. 3) Setelah masa karantina tanpa keluhan, jalankan <code>DROP TABLE</code>.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sebuah tabel laporan bulanan hanya diakses 1 kali setiap tanggal 1 (interval 30 hari). Jika tabel langsung di-drop setelah 7 hari tanpa akses, proses penutupan akhir bulan akan gagal. Dengan masa karantina 35 hari, siklus bulanan sempat terdeteksi aman sebelum penghapusan. Latihan: Mengapa pencabutan hak akses sebelum penghapusan penting? Jawaban: Untuk segera menangkap aplikasi tak terdokumentasi dengan galat izin akses sementara data aslinya masih utuh.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas kebijakan retensi hukum atau regulasi privasi data spesifik.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi tata kelola migrasi produksi pada Bab 17.</p>
  <p><strong>Sumber:</strong> PostgreSQL 19 Documentation, Bab 5.8 (Modifying Tables) dan referensi ALTER/DROP TABLE.</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: INSERT Tunggal, Multi-Baris, dan INSERT ... SELECT</h2></summary>
<p><strong>Catatan:</strong> Bab ini memasuki ranah DML untuk menambahkan baris baru ke tabel secara akurat, atomik, dan efisien.</p>
  <details>
  <summary><h3>A. Anatomi INSERT INTO dengan Daftar Kolom Eksplisit</h3></summary>
  <p><strong>Catatan:</strong> Menulis pernyataan penyisipan yang tahan terhadap perubahan skema masa depan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menulis <code>INSERT INTO tbl (kol1, kol2) VALUES (...)</code> dengan pemetaan tipe data yang tepat.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Alasan selalu menyebut daftar kolom secara eksplisit (menghindari kerusakan saat kolom baru ditambahkan).</li>
    <li>Perlakuan kolom tidak disebut (mengambil <code>DEFAULT</code> atau <code>NULL</code>) dan penulisan kata kunci <code>DEFAULT</code>.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p><code>INSERT</code>: perintah DML untuk menambahkan satu atau lebih tuple baru ke dalam tabel relasional yang telah ada.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Selalu tulis daftar kolom eksplisit setelah nama tabel. 2) Pastikan jumlah dan urutan nilai di <code>VALUES</code> cocok 1-ke-1 dengan daftar kolom. 3) Kecualikan kolom <code>GENERATED ALWAYS</code> dari daftar input.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Tabel memiliki 4 kolom <code>(id, nama, aktif, dibuat_pada)</code>. Menulis <code>INSERT INTO produk (nama) VALUES ('Kabel USB');</code> berhasil selama <code>id</code> adalah identity dan <code>aktif/dibuat_pada</code> punya nilai default. Jika menulis tanpa daftar kolom <code>INSERT INTO produk VALUES ('Kabel USB');</code>, perintah gagal karena jumlah kolom tidak cocok (1 vs 4). Latihan: Berapa nilai yang harus dicantumkan di <code>VALUES</code> jika ada 5 kolom dan 2 di antaranya punya <code>DEFAULT</code> serta kita tidak menyebutkannya dalam daftar kolom eksplisit? Jawaban: 3 nilai sesuai 3 kolom yang disebut.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas <code>INSERT ... ON CONFLICT</code> (Bab 14) atau pemuatan file CSV (Bab 16).</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan pengetahuan kolom identitas dan <code>DEFAULT</code> dari Bab 5.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan daftar kolom eksplisit dalam kode aplikasi sehingga penambahan 1 kolom opsional merusak seluruh perintah <code>INSERT</code> yang ada.</p>
  <p><strong>Sumber:</strong> ISO/IEC 9075-2:2023 (SQL/Foundation), Bagian 11.10-11.20 dan Bagian 14.11 (INSERT). PostgreSQL 19 Documentation, Bab 6.1 (Inserting Data).</p>
  </details>
  <details>
  <summary><h3>B. Penyisipan Multi-Baris (Batch VALUES) dan Efisiensi Jaringan</h3></summary>
  <p><strong>Catatan:</strong> Mengurangi round-trip jaringan dengan menyisipkan banyak baris dalam satu pernyataan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menggabungkan puluhan hingga ratusan baris ke dalam satu perintah <code>INSERT</code> multi-baris.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Sintaks standar <code>VALUES (...), (...), (...);</code> serta sifat atomiknya (satu gagal, seluruh batch dalam pernyataan itu gagal).</li>
    <li>Menentukan ukuran batch optimal (misal 100-1.000 baris) agar tidak melampaui batas jumlah parameter prepared statement.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Multi-row INSERT: satu pernyataan DML yang memuat beberapa daftar nilai dipisahkan koma untuk mengurangi biaya parsing dan latensi jaringan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Tentukan batas maksimum parameter driver (misal 65.535 di PostgreSQL wire protocol). 2) Hitung <code>batch_maks = floor(batas_param / jumlah_kolom)</code>. 3) Kirim batch dalam ukuran aman (misal 500 baris).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Menyisipkan 10.000 baris satu per satu pada latensi jaringan 1 ms/round-trip membutuhkan sekitar <code>10.000 ms = 10 detik</code> hanya untuk perjalanan jaringan. Dengan batch 500 baris per pernyataan, jumlah round-trip turun menjadi <code>10.000 / 500 = 20</code> kali (sekitar <code>20 ms</code> latensi jaringan). Latihan: Jika tabel memiliki 10 kolom dan batas parameter adalah 65.535, berapa batas teoretis baris per satu pernyataan <code>INSERT</code>? Jawaban: <code>floor(65.535 / 10) = 6.553</code> baris.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas utilitas pemuatan massal streaming seperti <code>COPY</code> (dibahas di Bab 16).</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi teknik dasar sebelum mengoptimalkan pemuatan massal Bab 16.</p>
  <p><strong>Sumber:</strong> MySQL 8.4 Reference Manual, Bab 15.1.9 (ALTER TABLE) dan Bab 15.2.7 (INSERT). PostgreSQL 19 Documentation, Bab 6.1 (Inserting Data).</p>
  </details>
  <details>
  <summary><h3>C. INSERT ... SELECT untuk Menyalin dan Mentransformasi Data</h3></summary>
  <p><strong>Catatan:</strong> Memasukkan himpunan baris hasil kueri langsung ke tabel tujuan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memindahkan data antar tabel secara atomik tanpa menarik baris ke memori aplikasi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kesesuaian posisi, jumlah, dan kompatibilitas tipe antara kolom target dan kolom keluaran <code>SELECT</code>.</li>
    <li>Pencegahan duplikasi dan penanganan penyalinan massal ke tabel arsip atau staging.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p><code>INSERT INTO target (kol...) SELECT ... FROM sumber ...</code>: penyisipan berbasis himpunan (set-based) yang dieksekusi sepenuhnya di dalam server basis data.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Pastikan daftar kolom target ditulis eksplisit. 2) Verifikasi kecocokan tipe data setiap posisi kolom. 3) Uji ekspresi sumber terlebih dahulu agar tidak melanggar <code>NOT NULL</code> atau <code>CHECK</code> di tabel tujuan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Menyalin 250.000 baris pesanan selesai dari tahun 2025 ke <code>arsip_pesanan</code> dilakukan dalam 1 pernyataan server-side tanpa mengirim 250.000 baris bolak-balik lewat jaringan ke aplikasi. Latihan: Jika tabel tujuan punya <code>UNIQUE (email)</code> dan hasil sumber berisi 1.000 baris dengan 3 email sudah ada di tujuan, apa yang terjadi pada <code>INSERT ... SELECT</code> biasa? Jawaban: Seluruh penyisipan 1.000 baris gagal dan dibatalkan (0 baris masuk), kecuali ditangani dengan <code>ON CONFLICT</code> atau penyaringan.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas sintaks kompleks <code>JOIN/GROUP BY</code> di dalam bagian <code>SELECT</code> (Buku 01).</p>
  <h4>Keterkaitan</h4>
  <p>Digunakan dalam prosedur rebuild SQLite (Bab 9F) dan backfill migrasi skema (Bab 17).</p>
  <h4>Kesalahan umum</h4>
  <p>Menyisipkan ke tabel yang sama (self-insert) tanpa syarat pengecualian yang jelas sehingga menggandakan seluruh isi tabel.</p>
  <p><strong>Sumber:</strong> PostgreSQL 19 Documentation, Bab 6.1 (Inserting Data).</p>
  </details>
  <details>
  <summary><h3>D. Menyisipkan Data dengan Nilai Literal Khusus dan Escaping</h3></summary>
  <p><strong>Catatan:</strong> Menulis string, tanggal ISO, biner, dan JSON dengan benar pada DML.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghindari kesalahan sintaks dan salah tafsir format tanggal atau tanda kutip tunggal.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penggandaan tanda kutip tunggal (<code>'Jum''at'</code>) sesuai standar SQL (bukan backslash sebagai default ISO).</li>
    <li>Format tanggal tak ambigu ISO-8601 (<code>'2026-12-17'</code>) untuk menghindari tertukarnya hari dan bulan.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Literal ISO-8601: representasi tanggal <code>YYYY-MM-DD</code> dan stempel waktu <code>YYYY-MM-DDTHH:MM:SSZ</code> yang bebas ambiguitas lokal.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Gunakan parameter terikat (bind parameters) di aplikasi; jangan rangkai literal langsung. 2) Untuk skrip SQL statis, apit string dengan kutip tunggal dan gandakan kutip tunggal di dalam teks. 3) Tulis semua tanggal dalam format ISO-8601.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Format <code>'05/06/2026'</code> berarti 5 Juni di Indonesia (DMY) tetapi 6 Mei di Amerika Serikat (MDY). Memakai <code>'2026-06-05'</code> menjamin hasil identik di semua locale. Latihan: Bagaimana menulis nama <code>O'Brien</code> sebagai literal string standar SQL? Jawaban: <code>'O''Brien'</code>.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas serangan SQL injection secara mendalam sebelum Bab 18.</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan disiplin penulisan kueri aman yang diperdalam di Bab 18.</p>
  <p><strong>Sumber:</strong> ISO/IEC 9075-2:2023 (SQL/Foundation), Bagian 11.10-11.20 dan Bagian 14.11 (INSERT).</p>
  </details>
  <details>
  <summary><h3>E. Dampak Penolakan Batasan dan Penanganan Baris Bermasalah</h3></summary>
  <p><strong>Catatan:</strong> Memahami atomisitas kegagalan saat satu baris melanggar constraint dalam batch.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih strategi antara gagal-seluruh-batch (default atomik) atau melewati baris konflik.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perilaku default bahwa 1 pelanggaran di baris ke-99 membatalkan seluruh 100 baris dalam 1 pernyataan <code>INSERT</code>.</li>
    <li>Catatan perbedaan <code>INSERT IGNORE</code> (MySQL, diam-diam mengabaikan galat lain) dibanding <code>ON CONFLICT DO NOTHING</code> (PostgreSQL).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Atomisitas pernyataan: jaminan bahwa satu perintah DML berhasil menyeluruh atau gagal menyeluruh tanpa menyisakan perubahan parsial.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Evaluasi apakah kegagalan 1 baris harus menggagalkan seluruh batch (transaksi keuangan) atau boleh dilewati (impor log duplikat). 2) Gunakan <code>ON CONFLICT DO NOTHING</code> untuk mengabaikan konflik unik secara terarah. 3) Catat baris yang gagal ke tabel karantina error bila diperlukan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Batch berisi 50 baris akan disisipkan; baris ke-48 melanggar <code>CHECK (harga > 0)</code>. Pada <code>INSERT</code> standar, 0 dari 50 baris masuk ke tabel. Jika <code>INSERT IGNORE</code> dipakai di MySQL tanpa pengecekan peringatan, baris cacat dapat diubah diam-diam atau dilewati tanpa jejak. Latihan: Manakah yang lebih aman untuk melewati duplikasi kunci unik saja tanpa menelan galat tipe data? Jawaban: <code>ON CONFLICT DO NOTHING</code> pada PostgreSQL.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan penuh varian <code>UPSERT</code> dan <code>MERGE</code> diulas pada Bab 14.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan penanganan galat SQLSTATE Bab 6E dengan operasi mutasi baris.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai <code>INSERT IGNORE</code> di MySQL untuk impor finansial sehingga data terpotong atau tidak valid masuk tanpa menghentikan proses.</p>
  <p><strong>Sumber:</strong> MySQL 8.4 Reference Manual, Bab 15.1.9 (ALTER TABLE) dan Bab 15.2.7 (INSERT). PostgreSQL 19 Documentation, Bab 6.1 (Inserting Data).</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: UPDATE Terarah, Pengubahan Multi-Kolom, dan Penanganan NULL</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas pengubahan nilai baris yang ada secara presisi, aman dari pembaruan massal tak sengaja.</p>
  <details>
  <summary><h3>A. Anatomi UPDATE dan Pencegahan Pembaruan Tanpa WHERE</h3></summary>
  <p><strong>Catatan:</strong> Menulis perintah pengubahan baris dengan predikat penapis yang tegas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menulis perintah <code>UPDATE</code> yang aman beserta langkah validasi jumlah baris terdampak.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Bahaya fatal menjalankan <code>UPDATE</code> tanpa klausa <code>WHERE</code> yang menimpa seluruh tabel.</li>
    <li>Kebiasaan memeriksa baris sasaran terlebih dahulu memakai predikat yang identik sebelum mengeksekusi mutasi.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p><code>UPDATE</code>: pernyataan DML yang memodifikasi nilai satu atau lebih kolom pada setiap baris yang memenuhi kondisi <code>WHERE</code>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Pastikan klausa <code>WHERE</code> ditulis spesifik (idealnya berdasarkan <code>PRIMARY KEY</code>). 2) Verifikasi jumlah baris yang cocok sebelum menjalankan mutasi massal. 3) Gunakan transaksi eksplisit bila RDBMS mendukung agar dapat dibatalkan bila jumlah baris terdampak melenceng.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada tabel <code>pengguna</code> berisi 50.000 baris, admin ingin menonaktifkan 1 akun (<code>id = 421</code>), tetapi lupa menulis <code>WHERE id = 421</code> sehingga 50.000 akun berubah nonaktif (selisih kesalahan 49.999 baris). Latihan: Sebutkan 1 cara mencegah kecelakaan tersebut di PostgreSQL/MySQL CLI. Jawaban: Jalankan di dalam blok transaksi, periksa keluaran jumlah baris (rowcount), lalu <code>ROLLBACK</code> bila tidak sesuai ekspektasi (atau aktifkan <code>sql_safe_updates</code> di MySQL).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas optimasi indeks untuk mempercepat pencarian baris pada <code>WHERE</code> (Buku 03).</p>
  <h4>Keterkaitan</h4>
  <p>Memperkenalkan dasar sebelum pembaruan multi-kolom dan batching.</p>
  <p><strong>Sumber:</strong> PostgreSQL 19 Documentation, Bab 6.2-6.3 (Updating & Deleting Data) dan referensi UPDATE/DELETE/MERGE. MySQL 8.4 Reference Manual, Bab 15.2 (UPDATE, DELETE, INSERT ... ON DUPLICATE KEY UPDATE).</p>
  </details>
  <details>
  <summary><h3>B. Evaluasi Simultan SET Multi-Kolom</h3></summary>
  <p><strong>Catatan:</strong> Memahami urutan evaluasi sisi kanan saat mengubah beberapa kolom sekaligus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memprediksi hasil <code>SET a = b, b = a</code> menurut standar ISO SQL dan perbedaan dialek MySQL.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perilaku standar ISO dan PostgreSQL: seluruh ekspresi sisi kanan dibaca dari nilai lama baris sebelum penulisan.</li>
    <li>Perilaku khusus MySQL: penetapan pada klausa <code>SET</code> dievaluasi berurutan dari kiri ke kanan.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Evaluasi simultan: semantik ISO SQL di mana semua ekspresi setelah tanda <code>=</code> mengacu pada keadaan baris sebelum perintah <code>UPDATE</code> dimulai.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Di PostgreSQL/SQL Server/SQLite, Anda dapat menukar nilai langsung dengan <code>SET a = b, b = a</code>. 2) Di MySQL, hindari bergantung pada urutan kiri-ke-kanan bila ingin kode portabel. 3) Uji ekspresi berantai pada baris sampel.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sebuah baris memiliki <code>(a=10, b=20)</code>. Menjalankan <code>UPDATE t SET a = b, b = a;</code> di PostgreSQL menghasilkan <code>(a=20, b=10)</code> karena kedua ekspresi membaca nilai awal. Di MySQL, <code>a</code> diubah menjadi <code>20</code> terlebih dahulu, lalu <code>b = a</code> membaca nilai baru <code>20</code> sehingga hasil akhirnya <code>(a=20, b=20)</code>. Latihan: Jika <code>(harga=100, diskon=10)</code> dan dijalankan <code>SET harga = harga - diskon, diskon = harga * 0.1</code> di PostgreSQL, berapa nilai baru <code>diskon</code>? Jawaban: <code>10</code> (dibaca dari <code>harga</code> awal 100, bukan 90).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pembaruan nilai lintas tabel menggunakan <code>Trigger</code> (Buku 06).</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi pemahaman portabilitas dialek SQL dari Bab 1C.</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis <code>SET a = b, b = a</code> di MySQL dengan asumsi nilainya akan bertukar seperti di PostgreSQL.</p>
  <p><strong>Sumber:</strong> ISO/IEC 9075-2:2023 (SQL/Foundation), Bagian 14.12 (MERGE), 14.13 (UPDATE), dan 14.8 (DELETE). MySQL 8.4 Reference Manual, Bab 15.2 (UPDATE, DELETE, INSERT ... ON DUPLICATE KEY UPDATE).</p>
  </details>
  <details>
  <summary><h3>C. UPDATE Berdasarkan Tabel Lain (UPDATE ... FROM / JOIN)</h3></summary>
  <p><strong>Catatan:</strong> Memperbarui kolom tabel target berdasarkan nilai yang berasal dari tabel referensi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menggunakan sintaks <code>UPDATE ... FROM</code> (PostgreSQL/SQL Server) dan <code>UPDATE ... JOIN</code> (MySQL).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbedaan sintaks antar dialek untuk pengubahan lintas tabel.</li>
    <li>Bahaya ambiguitas (non-deterministic update) apabila satu baris target cocok dengan lebih dari satu baris sumber.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Non-deterministic UPDATE: kondisi ketika beberapa baris sumber memenuhi kondisi join ke satu baris target sehingga hasil akhirnya tidak pasti.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Pastikan kunci penghubung ke tabel sumber bersifat unik (1-ke-1 atau N-ke-1 ke sumber). 2) Di PostgreSQL, tulis <code>UPDATE target SET x = s.x FROM sumber s WHERE target.id = s.id;</code>. 3) Jangan ulang nama tabel target di dalam klausa <code>FROM</code> (akan memicu self-join tak sengaja).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Tabel <code>produk</code> (1.000 baris) diperbarui harganya dari tabel <code>daftar_harga_baru</code> (150 baris unik per SKU). Hanya 150 baris produk yang berubah dan 850 baris sisanya tetap utuh. Jika <code>daftar_harga_baru</code> berisi 2 harga berbeda untuk 1 SKU, hasil pembaruan menjadi tidak deterministik. Latihan: Berapa baris yang terpengaruh jika tabel sumber kosong (0 baris)? Jawaban: 0 baris.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas perancangan kueri <code>JOIN</code> analitik lanjutan (Buku 01).</p>
  <h4>Keterkaitan</h4>
  <p>Digunakan dalam proses backfill kolom baru pada migrasi skema Bab 17.</p>
  <p><strong>Sumber:</strong> PostgreSQL 19 Documentation, Bab 6.2-6.3 (Updating & Deleting Data) dan referensi UPDATE/DELETE/MERGE. MySQL 8.4 Reference Manual, Bab 15.2 (UPDATE, DELETE, INSERT ... ON DUPLICATE KEY UPDATE).</p>
  </details>
  <details>
  <summary><h3>D. UPDATE Bersyarat dengan Ekspresi CASE dan NULL</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan beberapa aturan perubahan nilai berbeda dalam satu pemindaian tabel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memakai <code>CASE WHEN ... THEN ... ELSE ... END</code> di dalam <code>UPDATE</code> tanpa kehilangan data yang tidak cocok.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Menyertakan cabang <code>ELSE nama_kolom</code> agar baris yang tidak memenuhi kondisi tidak tertimpa <code>NULL</code>.</li>
    <li>Memakai <code>IS NULL</code> (bukan <code>= NULL</code>) pada klausa <code>WHERE</code> untuk mengisi data kosong.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p><code>ELSE nama_kolom</code>: pengaman di dalam ekspresi <code>CASE</code> agar nilai asli tetap dipertahankan ketika tidak ada kondisi <code>WHEN</code> yang bernilai benar.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Gunakan <code>IS NULL</code> atau <code>IS NOT NULL</code> saat memeriksa ketiadaan nilai. 2) Pada <code>UPDATE ... SET x = CASE ...</code>, batasi <code>WHERE</code> hanya ke baris yang relevan agar tidak menulis ulang baris yang nilainya tidak berubah. 3) Selalu tulis cabang <code>ELSE x</code>.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Tabel <code>anggota</code> punya 1.000 baris; 200 baris bertipe <code>'vip'</code>, 300 <code>'reguler'</code>, dan 500 <code>'baru'</code>. Jika menjalankan <code>SET poin = CASE WHEN tipe='vip' THEN poin+50 END</code> tanpa <code>ELSE poin</code>, sebanyak 800 baris (300 reguler + 500 baru) akan tertimpa menjadi <code>NULL</code>. Latihan: Bagaimana cara benar memeriksa kolom <code>email</code> yang kosong (tidak diketahui) pada <code>WHERE</code>? Jawaban: <code>WHERE email IS NULL</code>, bukan <code>WHERE email = NULL</code>.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas fungsi ekspresi kondisional kompleks pada laporan <code>SELECT</code> (Buku 01).</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan logika tiga nilai dari Bab 6A ke pembaruan data.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa menulis <code>ELSE kolom</code> pada <code>UPDATE ... CASE</code> sehingga menghapus ratusan data eksisting menjadi <code>NULL</code>.</p>
  <p><strong>Sumber:</strong> PostgreSQL 19 Documentation, Bab 6.2-6.3 (Updating & Deleting Data) dan referensi UPDATE/DELETE/MERGE.</p>
  </details>
  <details>
  <summary><h3>E. Pembaruan Massal Bertahap (Batch UPDATE) untuk Minimasi Kunci</h3></summary>
  <p><strong>Catatan:</strong> Memecah pembaruan jutaan baris menjadi potongan kecil agar database tetap responsif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu merancang prosedur <code>UPDATE</code> batch berbasis rentang kunci utama untuk backfill data produksi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Risiko bloat tabel, penumpukan WAL/log transaksi, dan kunci panjang bila memperbarui jutaan baris dalam satu perintah.</li>
    <li>Menambahkan jeda singkat antar batch agar replikasi tidak tertinggal (replication lag).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Batch UPDATE: teknik membagi satu operasi backfill besar menjadi banyak transaksi kecil berbatas ukuran tetap (misal 5.000 baris/batch).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Bagi rentang <code>id</code> menjadi interval tetap (misal 1 sampai 5.000, lalu 5.001 sampai 10.000). 2) Filter hanya baris yang benar-benar perlu diubah (<code>AND kolom IS NULL</code>) agar skrip idempoten. 3) Pantau latensi replika dan ruang disk di antara batch.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Backfill 2.000.000 baris dengan ukuran batch 10.000 baris membagi beban menjadi <code>2.000.000 / 10.000 = 200</code> transaksi kecil. Jika tiap transaksi selesai dalam 50 ms dengan jeda 10 ms, proses tuntas dalam sekitar 12 detik tanpa menahan kunci panjang. Latihan: Jika ada 500.000 baris dan ukuran batch 2.500 baris, berapa jumlah iterasi batch yang dibutuhkan? Jawaban: <code>500.000 / 2.500 = 200</code> iterasi.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas penyetelan autovacuum atau ukuran segmen WAL (Buku 03/04).</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi praktik wajib dalam tahap backfill strategi migrasi Bab 17.</p>
  <p><strong>Sumber:</strong> PostgreSQL 19 Documentation, Bab 6.2-6.3 (Updating & Deleting Data) dan referensi UPDATE/DELETE/MERGE.</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: DELETE, Perbedaan dengan TRUNCATE, dan Strategi Penghapusan</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas penghapusan baris DML secara aman, termasuk perbandingan soft delete dan hard delete.</p>
  <details>
  <summary><h3>A. Anatomi DELETE FROM dan Validasi Pra-Hapus</h3></summary>
  <p><strong>Catatan:</strong> Menghapus baris tertentu secara tepat sasaran tanpa melampaui cakupan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menulis perintah <code>DELETE</code> dengan kondisi <code>WHERE</code> yang teruji serta memahami perilaku pengunciannya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Sifat permanen setelah <code>COMMIT</code> dan pentingnya uji predikat sebelum mengeksekusi penghapusan.</li>
    <li>Interaksi <code>DELETE</code> dengan aturan <code>FOREIGN KEY ON DELETE</code> (Bab 8B).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p><code>DELETE</code>: pernyataan DML yang menghapus baris yang cocok dengan predikat <code>WHERE</code> secara baris-per-baris dan mencatat setiap penghapusan ke log transaksi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Pastikan klausa <code>WHERE</code> eksplisit dan teruji. 2) Periksa apakah baris target dirujuk tabel anak dengan <code>RESTRICT</code> atau <code>CASCADE</code>. 3) Bungkus dalam transaksi untuk verifikasi jumlah baris terhapus sebelum <code>COMMIT</code>.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Menghapus 15 baris pesanan uji bertanda <code>status = 'test'</code> di dalam transaksi mengembalikan status <code>DELETE 15</code>. Jika angka yang keluar adalah <code>1500</code>, segera jalankan <code>ROLLBACK</code>. Latihan: Apa yang terjadi jika mencoba menghapus 1 baris induk yang dirujuk 2 baris anak dengan <code>ON DELETE RESTRICT</code>? Jawaban: Perintah gagal total (0 baris terhapus) dan muncul galat foreign key violation.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pemicu otomatis <code>ON DELETE</code> (Buku 06).</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan aturan integritas referensial dari Bab 8B.</p>
  <h4>Kesalahan umum</h4>
  <p>Menjalankan <code>DELETE</code> massal saat tabel anak memiliki <code>ON DELETE CASCADE</code> tanpa memperkirakan jumlah baris turunan yang ikut hilang.</p>
  <p><strong>Sumber:</strong> PostgreSQL 19 Documentation, Bab 6.2-6.3 (Updating & Deleting Data) dan referensi UPDATE/DELETE/MERGE.</p>
  </details>
  <details>
  <summary><h3>B. Perbandingan Operasional DELETE vs TRUNCATE vs DROP</h3></summary>
  <p><strong>Catatan:</strong> Memilih perintah penghapusan yang paling tepat menurut kebutuhan teknis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan ketiganya berdasarkan kategori (DML/DDL), kecepatan, filter <code>WHERE</code>, log, dan struktur tabel.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kemampuan <code>DELETE</code> memakai <code>WHERE</code> vs pengosongan menyeluruh oleh <code>TRUNCATE</code> vs penghapusan skema oleh <code>DROP</code>.</li>
    <li>Implikasi penggunaan ruang disk, reset sequence, dan perilaku rollback antar RDBMS.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Matriks keputusan hapus: pemilihan antara <code>DELETE</code> (sebagian baris, DML), <code>TRUNCATE</code> (seluruh baris, DDL, struktur tetap), dan <code>DROP</code> (struktur dan baris hilang, DDL).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Butuh hapus sebagian baris? Pilih <code>DELETE</code>. 2) Butuh kosongkan semua baris cepat dan struktur tetap? Pilih <code>TRUNCATE</code>. 3) Butuh hapus tabel dari katalog? Pilih <code>DROP</code>.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada tabel 1.000.000 baris, menghapus 50 baris lama wajib memakai <code>DELETE</code>. Mereset tabel staging berisi 1.000.000 baris tepat memakai <code>TRUNCATE</code> (halaman langsung dilepas). Membuang tabel eksperimen usang memakai <code>DROP TABLE</code>. Latihan: Perintah mana yang dapat mempertahankan struktur kolom sekaligus mereset auto-increment ke 1? Jawaban: <code>TRUNCATE TABLE ... RESTART IDENTITY</code> (atau default <code>TRUNCATE</code> di MySQL).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas mekanisme pembersihan fisik MVCC dead tuples (Buku 03).</p>
  <h4>Keterkaitan</h4>
  <p>Menyandingkan konsep DDL Bab 10C dengan DML Bab 13A.</p>
  <p><strong>Sumber:</strong> PostgreSQL 19 Documentation, Bab 6.2-6.3 (Updating & Deleting Data) dan referensi UPDATE/DELETE/MERGE. MySQL 8.4 Reference Manual, Bab 15.2 (UPDATE, DELETE, INSERT ... ON DUPLICATE KEY UPDATE).</p>
  </details>
  <details>
  <summary><h3>C. Soft Delete vs Hard Delete: Desain dan Konsekuensi</h3></summary>
  <p><strong>Catatan:</strong> Menimbang penyimpanan penanda penghapusan dibanding menghapus baris fisik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengevaluasi dampak <code>deleted_at TIMESTAMPTZ</code> terhadap batasan <code>UNIQUE</code> dan integritas referensi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kelebihan soft delete untuk pemulihan cepat dan jejak audit; kekurangan berupa pertumbuhan ukuran tabel dan kerumitan batasan <code>UNIQUE</code>.</li>
    <li>Interaksi soft delete dengan email unik ketika pengguna menghapus akun lalu mendaftar ulang.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Soft delete: menandai baris sebagai terhapus lewat kolom status atau <code>deleted_at</code> tanpa menghapusnya dari disk. Hard delete: menghapus baris secara fisik memakai <code>DELETE</code>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Untuk data bisnis yang harus dapat dipulihkan, tambahkan <code>deleted_at TIMESTAMPTZ NULL</code>. 2) Perhatikan masalah <code>UNIQUE (email)</code> bila akun lama yang terhapus masih menahan nilai email tersebut. 3) Untuk data sementara atau permintaan hapus permanen regulasi privasi, gunakan hard delete.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pengguna mendaftar dengan <code>a@mail.id</code>, lalu dihapus secara soft delete (<code>deleted_at</code> terisi). Jika ada <code>UNIQUE (email)</code> biasa, pendaftaran ulang dengan <code>a@mail.id</code> akan ditolak. Solusinya meliputi tabel arsip terpisah atau <code>UNIQUE (email, deleted_at)</code> yang cermat (hati-hati perilaku <code>NULL</code> di Bab 6D). Latihan: Sebutkan 1 keunggulan tabel arsip terpisah dibanding kolom <code>deleted_at</code> pada tabel aktif. Jawaban: Tabel aktif tetap ramping dan tidak memerlukan penyaringan <code>deleted_at IS NULL</code> di setiap kueri serta <code>UNIQUE</code> tetap sederhana.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas indeks parsial <code>WHERE deleted_at IS NULL</code> (Buku 03).</p>
  <h4>Keterkaitan</h4>
  <p>Berkaitan dengan desain batasan unik Bab 6C dan 6D.</p>
  <h4>Kesalahan umum</h4>
  <p>Menambahkan <code>deleted_at</code> di semua tabel secara otomatis tanpa memikirkan dampaknya terhadap <code>UNIQUE</code> dan <code>FOREIGN KEY</code>.</p>
  <p><strong>Sumber:</strong> PostgreSQL 19 Documentation, Bab 6.2-6.3 (Updating & Deleting Data) dan referensi UPDATE/DELETE/MERGE.</p>
  </details>
  <details>
  <summary><h3>D. DELETE Bertahap (Chunked Delete) untuk Retensi Data Besar</h3></summary>
  <p><strong>Catatan:</strong> Menghapus jutaan baris lama tanpa mengganggu ketersediaan layanan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan pola penghapusan berkala berukuran kecil guna menjaga log transaksi dan replika tetap stabil.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Menghindari penguncian ribuan halaman dan lonjakan replication lag akibat 1 pernyataan <code>DELETE</code> masif.</li>
    <li>Membandingkan chunked delete dengan pelepasan partisi (Bab 10D) untuk tabel retensi.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Chunked delete: penghapusan data lama dalam beberapa siklus kecil (misal 1.000 sampai 5.000 baris per eksekusi) hingga tidak ada lagi baris kedaluwarsa.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Jika tabel sudah dipartisi berdasarkan waktu, prioritaskan <code>DETACH/DROP PARTITION</code>. 2) Jika belum, hapus bertahap berdasarkan <code>PRIMARY KEY</code> dalam loop terbatas. 3) Berikan jeda singkat antar putaran dan pantau ruang disk.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Membersihkan 1.200.000 log kedaluwarsa dengan ukuran potongan 5.000 baris membutuhkan <code>1.200.000 / 5.000 = 240</code> kali eksekusi bertahap. Setiap eksekusi hanya mengunci beberapa ribu baris alih-alih 1.200.000 baris sekaligus. Latihan: Jika laju hapus aman adalah 10.000 baris/detik, berapa lama perkiraan membersihkan 600.000 baris? Jawaban: <code>600.000 / 10.000 = 60</code> detik (1 menit).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pemadatan ulang file disk setelah penghapusan besar (Buku 03).</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi pola batching pembaruan pada Bab 12E.</p>
  <p><strong>Sumber:</strong> PostgreSQL 19 Documentation, Bab 6.2-6.3 (Updating & Deleting Data) dan referensi UPDATE/DELETE/MERGE.</p>
  </details>
  <details>
  <summary><h3>E. Penghapusan Bersih Data Uji dan Kebijakan Anonimisasi</h3></summary>
  <p><strong>Catatan:</strong> Menangani permintaan penghapusan data pribadi sambil menjaga integritas transaksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu merancang pola anonimisasi (pseudonymization) ketika baris tidak dapat dihapus fisik karena terkait faktur.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Konflik antara kewajiban retensi catatan transaksi keuangan dan permintaan hapus data identitas pribadi.</li>
    <li>Penggunaan <code>UPDATE</code> untuk mengosongkan kolom PII (nama, email, telepon) tanpa memutus FK pada tabel transaksi.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Anonimisasi baris: teknik mengganti atribut pengenal pribadi dengan nilai acak atau placeholder tetap sambil mempertahankan ID kunci utama untuk keutuhan relasi historis.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Identifikasi semua kolom PII pada baris target. 2) Jika baris dirujuk faktur yang wajib disimpan, jalankan <code>UPDATE</code> penggantian PII (misal <code>email = 'deleted_' || id || '@invalid.local'</code>). 3) Catat stempel waktu pemenuhan permintaan tanpa menyimpan ulang PII lama di log audit.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pelanggan #88 memiliki 14 faktur resmi yang wajib disimpan 10 tahun. Hard delete ditolak oleh FK <code>ON DELETE RESTRICT</code>. Anonimisasi mengubah nama, alamat, dan email Pelanggan #88 sambil menjaga 14 faktur tetap valid dan nominal total penjualan tidak berubah (0 selisih pembukuan). Latihan: Mengapa alamat email pengganti anonim sebaiknya menyertakan <code>id</code>? Jawaban: Agar tidak melanggar batasan <code>UNIQUE (email)</code> ketika banyak pengguna dianonimkan.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak memberikan nasihat kepatuhan hukum regulasi privasi spesifik suatu yurisdiksi.</p>
  <h4>Keterkaitan</h4>
  <p>Menjembatani penghapusan DML dengan kepatuhan keamanan pada Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganonimkan email menjadi string tetap yang sama (<code>'deleted@example.com'</code>) sehingga pengguna ke-2 gagal karena melanggar <code>UNIQUE</code>.</p>
  <p><strong>Sumber:</strong> PostgreSQL 19 Documentation, Bab 6.2-6.3 (Updating & Deleting Data) dan referensi UPDATE/DELETE/MERGE.</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Operasi UPSERT dan Pernyataan Standar MERGE</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas penyisipan-atau-pembaruan atomik untuk mencegah kondisi balapan (race condition) pada DML.</p>
  <details>
  <summary><h3>A. Konsep UPSERT dan Pencegahan Race Condition</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa pola SELECT-lalu-INSERT di aplikasi rawan duplikasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan keunggulan operasi atomik <code>UPSERT</code> dibanding dua kueri terpisah.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Masalah Time-of-Check to Time-of-Use (TOCTOU) saat dua proses bersamaan mengecek baris belum ada lalu keduanya mencoba <code>INSERT</code>.</li>
    <li>Jaminan atomisitas ketika logika cek-dan-tulis dipindahkan ke satu perintah DML di RDBMS.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>UPSERT (UPDATE or INSERT): operasi atomik yang menyisipkan baris baru jika kunci belum ada, atau memperbarui baris yang ada bila terjadi konflik unik.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Pastikan ada batasan <code>PRIMARY KEY</code> atau <code>UNIQUE</code> pada kolom penentu konflik. 2) Ganti pola <code>SELECT</code> lalu <code>INSERT/UPDATE</code> di aplikasi dengan sintaks UPSERT native mesin. 3) Verifikasi perilaku saat dua sesi konkuren berjalan bersamaan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dua permintaan HTTP datang serentak membawa <code>email = 'ani@mail.id'</code>. Pola cek-lalu-sisip membuat keduanya melihat 0 baris lalu permintaan kedua gagal dengan <code>SQLSTATE 23505</code>. Dengan UPSERT atomik, tepat 1 baris tercipta dan permintaan kedua memperbarui data sesuai aturan tanpa galat. Latihan: Apa prasyarat mutlak pada skema tabel agar UPSERT dapat mendeteksi konflik? Jawaban: Keberadaan <code>PRIMARY KEY</code> atau <code>UNIQUE</code> pada kolom target konflik.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas penanganan deadlock konkuren tingkat lanjut (Buku 04).</p>
  <h4>Keterkaitan</h4>
  <p>Mengandalkan batasan unik dari Bab 6C dan 7A.</p>
  <p><strong>Sumber:</strong> PostgreSQL 19 Documentation, Bab 6.2-6.3 (Updating & Deleting Data) dan referensi UPDATE/DELETE/MERGE.</p>
  </details>
  <details>
  <summary><h3>B. PostgreSQL: INSERT ... ON CONFLICT DO UPDATE dan DO NOTHING</h3></summary>
  <p><strong>Catatan:</strong> Menguasai sintaks UPSERT PostgreSQL beserta objek pseudo-tabel EXCLUDED.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menulis <code>ON CONFLICT</code> dengan pembaruan bersyarat dan menghindari pembaruan sia-sia.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penggunaan <code>DO NOTHING</code> untuk idempotensi impor dan <code>DO UPDATE SET ...</code> memakai nilai <code>EXCLUDED.kolom</code>.</li>
    <li>Penambahan klausa <code>WHERE</code> pada <code>DO UPDATE</code> agar hanya memperbarui jika nilai baru benar-benar berbeda atau lebih baru.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p><code>EXCLUDED</code>: tabel virtual sementara di PostgreSQL yang mewakili nilai baris usulan yang gagal disisipkan karena benturan kunci.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Sebutkan kolom target konflik secara eksplisit: <code>ON CONFLICT (sku)</code>. 2) Gunakan <code>EXCLUDED.harga</code> untuk merujuk nilai baru. 3) Tambahkan <code>WHERE target.diubah_pada &lt; EXCLUDED.diubah_pada</code> agar data lama tidak menimpa data baru.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Tabel <code>stok</code> punya baris <code>('SKU1', qty=10)</code>. Perintah <code>INSERT INTO stok VALUES ('SKU1', 5) ON CONFLICT (sku) DO UPDATE SET qty = stok.qty + EXCLUDED.qty;</code> menghasilkan <code>qty = 15</code>. Latihan: Berapa nilai <code>qty</code> akhir jika kita memakai <code>DO NOTHING</code> pada perintah yang sama? Jawaban: Tetap <code>10</code> (nilai usulan 5 diabaikan).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas sintaks konflik berdasarkan indeks ekspresi parsial (Buku 03).</p>
  <h4>Keterkaitan</h4>
  <p>Sering dipadukan dengan klausa <code>RETURNING</code> pada Bab 15.</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis <code>DO UPDATE</code> tanpa klausa <code>WHERE</code> perubahan sehingga selalu memicu penulisan ulang tuple walau nilainya identik.</p>
  <p><strong>Sumber:</strong> PostgreSQL 19 Documentation, Bab 6.2-6.3 (Updating & Deleting Data) dan referensi UPDATE/DELETE/MERGE.</p>
  </details>
  <details>
  <summary><h3>C. MySQL: ON DUPLICATE KEY UPDATE dan Alias Baris Baru</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan sintaks UPSERT modern pada MySQL 8.4 tanpa fungsi usang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengganti fungsi <code>VALUES(kol)</code> yang terdeprekasi dengan sintaks <code>AS new_row</code> di MySQL 8.4.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Sintaks MySQL 8.0.19+/8.4: <code>INSERT INTO t (...) VALUES (...) AS baru ON DUPLICATE KEY UPDATE kol = baru.kol</code>.</li>
    <li>Peringatan bahwa <code>ON DUPLICATE KEY</code> terpicu oleh pelanggaran kunci unik mana pun di tabel (bukan hanya satu kolom target).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Row alias (<code>AS baru</code>): penamaan ulang baris usulan di MySQL 8.4 untuk menggantikan fungsi lama <code>VALUES(kol)</code> yang sudah deprecated.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Tulis alias baris setelah blok <code>VALUES</code>. 2) Perbarui kolom dengan <code>baru.nama_kolom</code>. 3) Pastikan hanya satu kunci unik yang mungkin konflik agar tidak menimpa baris tak terduga.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Tabel <code>produk</code> memiliki <code>id PRIMARY KEY</code> dan <code>sku UNIQUE</code>. Baris A memiliki <code>(1, 'S1')</code> dan Baris B <code>(2, 'S2')</code>. Menyisipkan <code>(1, 'S2')</code> berbenturan pada dua baris sekaligus sehingga berisiko menimpa baris yang salah. Latihan: Mengapa lebih baik memakai <code>AS baru</code> dibanding <code>VALUES(kol)</code> di MySQL 8.4? Jawaban: Karena <code>VALUES(kol)</code> dalam klausa update sudah berstatus deprecated di MySQL 8.4.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas perilaku nilai balik <code>affected_rows</code> (1 untuk insert, 2 untuk update, 0 untuk no-op) pada driver spesifik secara mendalam.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi perbandingan dialek UPSERT bersama PostgreSQL 14B.</p>
  <p><strong>Sumber:</strong> MySQL 8.4 Reference Manual, Bab 15.2 (UPDATE, DELETE, INSERT ... ON DUPLICATE KEY UPDATE).</p>
  </details>
  <details>
  <summary><h3>D. Pernyataan Standar SQL: MERGE INTO</h3></summary>
  <p><strong>Catatan:</strong> Menyatukan INSERT, UPDATE, dan DELETE sinkronisasi dalam satu pernyataan ISO.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu merancang pernyataan <code>MERGE</code> untuk menyinkronkan tabel staging ke tabel produksi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Struktur tiga cabang: <code>WHEN MATCHED</code> (update/delete), <code>WHEN NOT MATCHED</code> (insert), dan <code>WHEN NOT MATCHED BY SOURCE</code> (SQL Server / PostgreSQL 17+).</li>
    <li>Aturan bahwa satu baris target tidak boleh cocok dengan lebih dari satu baris sumber dalam satu <code>MERGE</code>.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p><code>MERGE</code>: pernyataan DML standar ISO/IEC 9075 untuk sinkronisasi kondisional dua tabel (target dan source) dalam satu operasi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Pastikan kunci join di tabel sumber unik agar tidak memicu galat kardinalitas. 2) Definisikan aksi saat cocok (<code>UPDATE</code>/<code>DELETE</code>) dan saat belum ada (<code>INSERT</code>). 3) Gunakan <code>MERGE</code> pada sinkronisasi ETL atau data warehouse.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Tabel <code>target</code> berisi 100 produk. Tabel <code>staging</code> berisi 20 baris: 12 SKU sudah ada (8 berubah harga, 4 sama) dan 8 SKU baru. Dengan <code>MERGE</code> yang menyaring perbedaan harga, hasilnya 8 baris di-update, 8 baris di-insert, dan 4 baris dilewati (total tabel akhir 108 baris). Latihan: Apa syarat agar <code>MERGE</code> tidak melempar galat saat mencocokkan baris? Jawaban: Setiap baris target paling banyak boleh cocok dengan satu baris di sumber.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas kasus kueri analitik di dalam klausa <code>USING (SELECT ...)</code> secara mendalam (Buku 01).</p>
  <h4>Keterkaitan</h4>
  <p>Digunakan secara luas pada alur pemuatan data staging Bab 16.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira <code>MERGE</code> di SQL Server secara otomatis kebal race condition tanpa memahami aturan penguncian transaksi.</p>
  <p><strong>Sumber:</strong> ISO/IEC 9075-2:2023 (SQL/Foundation), Bagian 14.12 (MERGE), 14.13 (UPDATE), dan 14.8 (DELETE). Microsoft Learn, SQL Server T-SQL Reference (UPDATE, DELETE, MERGE).</p>
  </details>
  <details>
  <summary><h3>E. Penanganan Sequence Bump pada UPSERT</h3></summary>
  <p><strong>Catatan:</strong> Mencegah kehabisan angka sequence akibat konflik yang batal menyisipkan baris.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung efek samping lonjakan ID otomatis pada <code>ON CONFLICT</code> bervolume tinggi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Alasan nilai <code>IDENTITY/AUTO_INCREMENT</code> tetap bertambah di PostgreSQL/MySQL meskipun <code>UPSERT</code> akhirnya menjalankan cabang update atau do-nothing.</li>
    <li>Risiko menghabiskan batas <code>INTEGER</code> jauh lebih cepat daripada jumlah baris aktual di tabel.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Sequence burn: pengurangan ruang angka kunci identitas akibat alokasi nilai baru yang langsung dibuang ketika terjadi benturan unik pada <code>UPSERT</code>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Gunakan <code>BIGINT</code> (rentang 9,2 × 10^18) untuk tabel yang menerima UPSERT berfrekuensi tinggi. 2) Jika sebagian besar data adalah duplikat, pisahkan baris baru via staging atau periksa apakah nilai benar-benar berubah sebelum <code>UPSERT</code>.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Tabel <code>sensor_terakhir</code> hanya menyimpan 100 baris unik tetapi menerima 1.000.000 UPSERT per hari. Karena tiap konflik mengambil 1 nilai sequence baru, dalam 1 tahun akan terbakar <code>365.000.000</code> nilai sequence (dan habis jika memakai <code>INTEGER</code> dalam ~5,88 tahun meskipun isi tabel hanya 100 baris). Latihan: Jika laju UPSERT 10.000.000/hari dan tabel memakai <code>INTEGER</code> (maks 2.147.483.647), berapa hari hingga sequence habis? Jawaban: <code>2.147.483.647 / 10.000.000 = 214,7</code> hari (sekitar 7 bulan).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas strategi UUID sebagai alternatif tanpa sequence.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan perhitungan kapasitas integer Bab 3A dan sequence Bab 5A ke operasi UPSERT.</p>
  <p><strong>Sumber:</strong> PostgreSQL 19 Documentation, Bab 6.2-6.3 (Updating & Deleting Data) dan referensi UPDATE/DELETE/MERGE.</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Klausa RETURNING dan OUTPUT untuk Konfirmasi Mutasi</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas pengambilan nilai hasil INSERT, UPDATE, dan DELETE dalam satu perjalanan jaringan.</p>
  <details>
  <summary><h3>A. RETURNING pada PostgreSQL dan SQLite untuk INSERT</h3></summary>
  <p><strong>Catatan:</strong> Mengambil ID otomatis dan nilai default tepat saat baris disisipkan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menggunakan <code>INSERT ... RETURNING</code> guna menghindari kueri pembacaan kedua.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Mengembalikan kunci utama hasil <code>IDENTITY</code>/<code>UUID</code> dan stempel waktu <code>DEFAULT</code> dalam 1 round-trip.</li>
    <li>Keunggulan <code>RETURNING</code> dibanding <code>LAST_INSERT_ID()</code> ketika menyisipkan multi-baris.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p><code>RETURNING</code>: klausa ekstensi PostgreSQL (dan SQLite 3.35+) yang mengembalikan himpunan baris yang baru dimodifikasi oleh pernyataan DML.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Tambahkan <code>RETURNING id, dibuat_pada;</code> di akhir <code>INSERT</code>. 2) Pada aplikasi, baca langsung hasil baris seperti kueri biasa. 3) Hindari memanggil kueri <code>SELECT MAX(id)</code> sesudah <code>INSERT</code>.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Menyisipkan 3 baris sekaligus dengan <code>INSERT INTO item (nama) VALUES ('A'),('B'),('C') RETURNING id, nama;</code> langsung mengembalikan 3 pasangan <code>(id, nama)</code> dalam 1 round-trip. Jika memakai pola <code>INSERT</code> lalu <code>SELECT</code> terpisah, dibutuhkan 2 round-trip (peningkatan latensi 2×). Latihan: Sebutkan 1 bahaya memakai <code>SELECT MAX(id)</code> di aplikasi multi-pengguna untuk mengetahui ID baris yang baru dibuat. Jawaban: Berisiko mengambil ID milik sesi pengguna lain yang menyisipkan baris sesaat kemudian (race condition).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas fungsi agregasi tambahan atas keluaran <code>RETURNING</code>.</p>
  <h4>Keterkaitan</h4>
  <p>Menghemat round-trip pada penyisipan batch Bab 11B.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencoba memakai <code>RETURNING</code> pada MySQL 8.4 yang belum mendukung klausa tersebut secara native.</p>
  <p><strong>Sumber:</strong> PostgreSQL 19 Documentation, Bab 6.4 (Returning Data from Modified Rows) dan perintah COPY. SQLite 3 Documentation (RETURNING Clause).</p>
  </details>
  <details>
  <summary><h3>B. RETURNING pada UPDATE dan DELETE untuk Jejak Audit</h3></summary>
  <p><strong>Catatan:</strong> Menangkap nilai yang diubah atau dihapus secara atomik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengembalikan kolom dari baris yang terpengaruh <code>UPDATE</code> atau <code>DELETE</code> untuk log audit atau antrean.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Mengetahui nilai akhir setelah <code>UPDATE</code> (misal saldo baru) tanpa race condition pembacaan susulan.</li>
    <li>Dukungan referensi <code>OLD</code> dan <code>NEW</code> pada PostgreSQL 18+ di dalam klausa <code>RETURNING</code>.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Atomik read-modify-return: mekanisme memperoleh snapshot pasti dari baris yang baru saja diubah/dihapus dalam satu pernyataan yang sama.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Tambahkan <code>RETURNING id, saldo</code> pada <code>UPDATE akun SET saldo = saldo - 50000 WHERE id = 7 AND saldo >= 50000</code>. 2) Cek apakah ada 1 baris kembali (berhasil) atau 0 baris (saldo kurang). 3) Pada <code>DELETE</code>, kembalikan baris untuk pencatatan arsip.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika <code>UPDATE</code> mengurangi saldo bersyarat <code>saldo >= 50000</code> mengembalikan 0 baris, aplikasi langsung tahu dana tidak cukup tanpa perlu menjalankan <code>SELECT</code> awal yang rentan race condition. Latihan: Berapa baris yang dikembalikan oleh <code>DELETE FROM sesi WHERE kedaluwarsa &lt; NOW() RETURNING id;</code> jika 12 sesi telah kedaluwarsa? Jawaban: 12 baris ID sesi yang dihapus.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pembuatan tabel log otomatis memakai <code>Trigger</code> (Buku 06).</p>
  <h4>Keterkaitan</h4>
  <p>Meningkatkan keamanan mutasi data pada Bab 12 dan 13.</p>
  <p><strong>Sumber:</strong> PostgreSQL 19 Documentation, Bab 6.4 (Returning Data from Modified Rows) dan perintah COPY.</p>
  </details>
  <details>
  <summary><h3>C. Klausa OUTPUT pada SQL Server: inserted dan deleted</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan mekanisme kembalian hasil DML di ekosistem T-SQL.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memanfaatkan pseudo-tabel <code>inserted</code> dan <code>deleted</code> di klausa <code>OUTPUT</code> SQL Server.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Menangkap nilai lama (<code>deleted.harga</code>) sekaligus nilai baru (<code>inserted.harga</code>) dalam satu <code>UPDATE</code>.</li>
    <li>Mengalirkan hasil <code>OUTPUT ... INTO tabel_audit</code> langsung ke tabel log tanpa keluar ke aplikasi.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p><code>inserted</code> / <code>deleted</code>: dua tabel virtual pada SQL Server yang menyimpan citra baris sesudah dan sebelum operasi DML.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Tempatkan klausa <code>OUTPUT</code> sebelum <code>VALUES</code> atau <code>FROM/WHERE</code> pada T-SQL. 2) Gunakan <code>deleted.kol</code> untuk nilai lama dan <code>inserted.kol</code> untuk nilai baru. 3) Tambahkan <code>INTO tbl_log</code> bila ingin langsung menyimpan perubahan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Perintah <code>UPDATE produk SET harga = 12000 OUTPUT deleted.id, deleted.harga, inserted.harga WHERE id = 5;</code> mengembalikan satu baris <code>(5, 10000, 12000)</code> sehingga selisih kenaikan <code>+2000</code> langsung tercatat. Latihan: Pseudo-tabel mana yang berisi data pada pernyataan <code>DELETE ... OUTPUT</code> di SQL Server? Jawaban: <code>deleted</code> (karena tidak ada nilai baru yang disisipkan).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas batasan <code>OUTPUT</code> ketika tabel target memiliki trigger aktif secara mendalam (Buku 06).</p>
  <h4>Keterkaitan</h4>
  <p>Menyandingkan konsep <code>RETURNING</code> PostgreSQL (15A–B) dengan T-SQL.</p>
  <h4>Kesalahan umum</h4>
  <p>Menempatkan klausa <code>OUTPUT</code> di akhir pernyataan seperti <code>RETURNING</code> PostgreSQL sehingga memicu galat sintaks T-SQL.</p>
  <p><strong>Sumber:</strong> Microsoft Learn, SQL Server T-SQL Reference (OUTPUT Clause).</p>
  </details>
  <details>
  <summary><h3>D. Pola Antrean Pekerjaan Atomik dengan RETURNING</h3></summary>
  <p><strong>Catatan:</strong> Mengambil tugas dari tabel antrean tanpa pemrosesan ganda antar worker.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu merancang pola ambil-dan-kunci tugas menggunakan <code>UPDATE ... RETURNING</code>.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Menggabungkan penentuan status <code>'diproses'</code> dengan pengambilan ID tugas secara atomik.</li>
    <li>Menghindari kondisi dua worker mengambil baris tugas yang sama pada waktu bersamaan.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Atomic claim pattern: teknik menandai kepemilikan baris pekerjaan oleh satu worker dalam satu langkah <code>UPDATE ... RETURNING</code>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Simpan tugas dengan <code>status = 'antre'</code>. 2) Worker mengambil satu tugas memakai pembaruan atomik ke <code>status = 'diproses'</code> dengan <code>RETURNING id, payload</code>. 3) Pastikan timeout pemulihan ada bila worker gagal sebelum selesai.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Terdapat 5 tugas di antrean dan 3 worker meminta tugas secara serentak. Masing-masing worker menerima tepat 1 tugas unik melalui <code>UPDATE ... RETURNING</code>, menyisakan 2 tugas berstatus <code>'antre'</code> (0 tugas terambil ganda). Latihan: Jika worker ke-2 mati di tengah jalan, apa status tugasnya tanpa mekanisme timeout? Jawaban: Terjebak pada status <code>'diproses'</code>.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas detail klausa <code>FOR UPDATE SKIP LOCKED</code> pada kontrol konkurensi (Buku 04).</p>
  <h4>Keterkaitan</h4>
  <p>Menunjukkan penerapan praktis <code>RETURNING</code> di sistem produksi.</p>
  <p><strong>Sumber:</strong> PostgreSQL 19 Documentation, Bab 6.4 (Returning Data from Modified Rows) dan perintah COPY.</p>
  </details>
  <details>
  <summary><h3>E. Membedakan Hasil INSERT vs UPDATE pada UPSERT dengan RETURNING</h3></summary>
  <p><strong>Catatan:</strong> Mengetahui apakah baris hasil UPSERT baru dibuat atau hanya diperbarui.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menguji kolom sistem (misal <code>xmax = 0</code> di PostgreSQL) bersama <code>RETURNING</code> untuk membedakan aksi yang terjadi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Mengapa <code>RETURNING</code> standar mengembalikan baris baik saat insert maupun update terjadi.</li>
    <li>Trik PostgreSQL <code>RETURNING (xmax = 0) AS inserted_baru</code> untuk memisahkan penghitung baris baru vs diperbarui.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p><code>xmax</code>: kolom sistem internal PostgreSQL (ID transaksi penghapus/pengubah); bernilai <code>0</code> untuk baris yang baru saja disisipkan pada transaksi saat ini.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Tambahkan <code>RETURNING id, (xmax = 0) AS is_new</code> pada <code>INSERT ... ON CONFLICT DO UPDATE</code>. 2) Hitung jumlah <code>is_new = true</code> untuk statistik insert dan <code>false</code> untuk statistik update. 3) Catat bahwa ini ekstensi spesifik PostgreSQL.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sebuah batch UPSERT 100 baris mengembalikan 73 baris dengan <code>is_new = true</code> dan 27 baris dengan <code>is_new = false</code> (total 100). Aplikasi dapat langsung melaporkan 73 data baru dan 27 data diperbarui. Latihan: Apakah nilai <code>is_new</code> bersifat portabel ke SQLite atau SQL Server? Jawaban: Tidak, <code>xmax</code> adalah kolom sistem internal khusus PostgreSQL.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas mekanisme internal tuple header MVCC (Buku 03).</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan Bab 14B (UPSERT PostgreSQL) dengan kebutuhan pelaporan mutasi.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira seluruh baris yang kembali dari <code>UPSERT ... RETURNING</code> adalah baris yang baru disisipkan.</p>
  <p><strong>Sumber:</strong> PostgreSQL 19 Documentation, Bab 6.4 (Returning Data from Modified Rows) dan perintah COPY.</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Pemuatan Data Massal (Bulk Load, COPY, dan LOAD DATA)</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas teknik memasukkan ratusan ribu hingga jutaan baris secara cepat dan tervalidasi.</p>
  <details>
  <summary><h3>A. PostgreSQL COPY: Protokol Streaming dan Perbandingan dengan INSERT</h3></summary>
  <p><strong>Catatan:</strong> Memanfaatkan jalur pemuatan biner/teks berkecepatan tinggi di PostgreSQL.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih antara <code>COPY FROM</code> (server-side) dan <code>\copy</code> (client-side psql) untuk memuat file CSV.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Alasan <code>COPY</code> jauh lebih cepat daripada ribuan perintah <code>INSERT</code> (parsing protokol minimal, satu transaksi besar).</li>
    <li>Perbedaan hak akses file server pada <code>COPY</code> dibanding pembacaan file lokal pada <code>\copy</code>.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p><code>COPY</code>: perintah PostgreSQL berorientasi streaming untuk memindahkan data massal antara file/stream dan tabel.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Gunakan <code>\copy tabel (kol...) FROM 'data.csv' WITH (FORMAT csv, HEADER true);</code> untuk file lokal klien. 2) Pastikan daftar kolom cocok dengan urutan kolom file CSV. 3) Arahkan impor awal ke tabel staging sebelum masuk tabel inti.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Memuat file CSV berisi 500.000 baris dengan <code>INSERT</code> satu-per-satu memakan 500.000 siklus parse dan eksekusi. Dengan <code>COPY</code>, seluruh 500.000 baris masuk melalui satu aliran protokol tunggal (parsing pernyataan = 1 kali). Latihan: Mengapa pengguna aplikasi biasa sering ditolak saat menjalankan <code>COPY tbl FROM '/home/user/data.csv'</code>? Jawaban: Karena <code>COPY</code> membaca dari filesystem server oleh superuser; gunakan <code>\copy</code> atau <code>COPY FROM STDIN</code> dari aplikasi.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas tuning <code>maintenance_work_mem</code> atau checkpoint server (Buku 03).</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi solusi cepat saat ukuran data melampaui efisiensi batch <code>INSERT</code> (Bab 11B).</p>
  <p><strong>Sumber:</strong> PostgreSQL 19 Documentation, Bab 6.4 (Returning Data from Modified Rows) dan perintah COPY.</p>
  </details>
  <details>
  <summary><h3>B. MySQL LOAD DATA INFILE dan Keamanan LOCAL</h3></summary>
  <p><strong>Catatan:</strong> Memuat berkas teks terstruktur secara efisien pada MySQL 8.4.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menulis pernyataan <code>LOAD DATA</code> beserta pemetaan delimiter, enclosure, dan penanganan baris header.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Opsi <code>FIELDS TERMINATED BY ','</code>, <code>ENCLOSED BY '"'</code>, <code>LINES TERMINATED BY '\n'</code>, dan <code>IGNORE 1 LINES</code>.</li>
    <li>Risiko keamanan dan konfigurasi <code>local_infile</code> yang dimatikan secara default di MySQL 8.4.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p><code>LOAD DATA</code>: pernyataan DML cepat di MySQL untuk membaca berkas teks terstruktur langsung ke dalam tabel.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Validasi delimiter dan escaping kutip pada file sumber. 2) Gunakan <code>IGNORE 1 LINES</code> bila baris pertama berisi header. 3) Muat ke tabel staging bertipe longgar jika data sumber belum bersih.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: File CSV menggunakan pemisah titik koma (<code>;</code>) dengan 1 baris header dan 250.000 baris data. Menjalankan <code>LOAD DATA</code> tanpa <code>IGNORE 1 LINES</code> dan dengan pemisah koma default akan gagal parsing pada baris pertama. Latihan: Berapa baris yang dilewati oleh opsi <code>IGNORE 2 LINES</code>? Jawaban: 2 baris teratas file.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas parameter server <code>secure_file_priv</code> tingkat administrasi jaringan.</p>
  <h4>Keterkaitan</h4>
  <p>Menyandingkan fasilitas bulk load MySQL dengan <code>COPY</code> PostgreSQL (16A).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengaktifkan <code>local_infile = ON</code> secara global untuk semua klien tak tepercaya sehingga membuka celah pembacaan file klien.</p>
  <p><strong>Sumber:</strong> MySQL 8.4 Reference Manual, Bab 15.2.9 (LOAD DATA Statement).</p>
  </details>
  <details>
  <summary><h3>C. Pola Tabel Staging untuk Validasi dan Pembersihan Data</h3></summary>
  <p><strong>Catatan:</strong> Mencegah data kotor menghentikan pemuatan massal di baris terakhir.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu merancang alur dua tahap: muat mentah ke staging, bersihkan/validasi, lalu pindahkan ke tabel produksi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Mengapa memuat langsung CSV eksternal ke tabel produksi berisiko gagal total pada 1 baris cacat di urutan ke-990.000.</li>
    <li>Transformasi dan penyaringan data kotor memakai <code>INSERT ... SELECT</code> atau <code>MERGE</code> dari staging ke target.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Tabel staging: tabel perantara sementara (sering kali <code>UNLOGGED</code> atau <code>TEMPORARY</code>) dengan tipe kolom longgar (misal <code>TEXT</code>) untuk menampung data mentah sebelum divalidasi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Buat tabel staging semua kolom bertipe <code>TEXT</code>. 2) Muat CSV penuh via <code>COPY</code> / <code>LOAD DATA</code>. 3) Pisahkan baris valid (masukkan ke tabel produksi dengan <code>INSERT ... SELECT</code> atau <code>MERGE</code>) dan baris cacat (catat ke tabel error).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dari 100.000 baris CSV kiriman vendor, 99.850 baris valid dan 150 baris memiliki tanggal tidak sah. Dengan tabel staging, 99.850 baris (99,85%) tetap berhasil masuk ke produksi dan 150 baris (0,15%) diisolasi untuk diperbaiki vendor. Latihan: Mengapa kolom tabel staging sebaiknya tidak memakai <code>FOREIGN KEY</code> ketat? Jawaban: Agar seluruh baris mentah masuk dulu sehingga validasi dan pelaporan baris yatim dapat dilakukan sekaligus.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas orkestrasi pipeline ETL seperti Airflow atau dbt.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan tabel sementara/unlogged (Bab 4B) dengan <code>INSERT ... SELECT</code> (Bab 11C) dan <code>MERGE</code> (Bab 14D).</p>
  <p><strong>Sumber:</strong> PostgreSQL 19 Documentation, Bab 6.4 (Returning Data from Modified Rows) dan perintah COPY.</p>
  </details>
  <details>
  <summary><h3>D. Menjaga Urutan dan Sinkronisasi Sequence Pasca Bulk Load</h3></summary>
  <p><strong>Catatan:</strong> Memulihkan penghitung ID otomatis setelah mengimpor data historis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memeriksa dan menyelaraskan ulang nilai sequence/identity agar INSERT baru tidak bertabrakan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kewajiban menjalankan <code>setval()</code> di PostgreSQL atau memastikan <code>AUTO_INCREMENT</code> di MySQL setelah memuat ID eksplisit.</li>
    <li>Penanganan kasus tabel hasil impor masih kosong (0 baris) agar tidak mengatur sequence ke <code>NULL</code>.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Sequence resynchronization: penyesuaian nilai counter generator ID otomatis agar bernilai lebih besar daripada nilai maksimum aktual di kolom <code>id</code>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Periksa nilai maksimum aktual di tabel setelah impor selesai. 2) Di PostgreSQL, jalankan <code>setval(pg_get_serial_sequence('tabel','id'), COALESCE((SELECT MAX(id) FROM tabel), 1), MAX(id) IS NOT NULL);</code>. 3) Uji dengan 1 <code>INSERT</code> percobaan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: File CSV memuat 5.000 baris dengan ID 1 sampai 5.000 ke tabel PostgreSQL yang sequence-nya masih berada di angka 1. Tanpa sinkronisasi, <code>INSERT</code> berikutnya meminta ID 1 dan langsung gagal dengan <code>SQLSTATE 23505</code>. Setelah disinkronkan, ID berikutnya adalah 5.001. Latihan: Berapa nilai <code>INSERT</code> berikutnya jika tabel berisi ID maksimum 8.420 setelah sequence disetel ulang? Jawaban: <code>8.421</code>.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas replikasi urutan lintas datacenter.</p>
  <h4>Keterkaitan</h4>
  <p>Menindaklanjuti sifat sequence yang dipelajari pada Bab 5B dan 5D.</p>
  <h4>Kesalahan umum</h4>
  <p>Menjalankan migrasi impor ID manual tanpa menyinkronkan ulang sequence sehingga aplikasi gagal saat menerima data baru pertama kali.</p>
  <p><strong>Sumber:</strong> PostgreSQL 19 Documentation, Bab 6.4 (Returning Data from Modified Rows) dan perintah COPY.</p>
  </details>
  <details>
  <summary><h3>E. Penanganan Kesalahan Baris Parsial (ON_ERROR) dan Audit Impor</h3></summary>
  <p><strong>Catatan:</strong> Mencatat dan merekonsiliasi jumlah baris sebelum, saat, dan sesudah impor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menggunakan opsi toleransi kesalahan terbaru (seperti <code>ON_ERROR ignore</code> di PostgreSQL 17+) dan verifikasi rekonsiliasi jumlah baris.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Fitur PostgreSQL 17+ <code>COPY ... WITH (ON_ERROR ignore)</code> untuk melewati galat konversi tipe tanpa menggagalkan seluruh file.</li>
    <li>Rumus rekonsiliasi wajib: <code>total_sumber = jumlah_diterima + jumlah_duplikat + jumlah_ditolak</code>.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Rekonsiliasi impor: pembuktian matematis bahwa tidak ada baris yang hilang secara diam-diam selama proses pemuatan data massal.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Hitung jumlah baris data di file sumber (kurangi baris header). 2) Jalankan pemuatan ke staging atau dengan <code>ON_ERROR</code> terkontrol. 3) Pastikan selisih rekonsiliasi bernilai tepat 0 sebelum menghapus file sementara.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: File sumber memiliki 50.001 baris (1 header + 50.000 data). Setelah impor, 49.200 baris masuk ke tabel utama, 650 baris duplikat dilewati, dan 150 baris ditolak karena format tanggal rusak. Rekonsiliasi: <code>49.200 + 650 + 150 = 50.000</code> (selisih = 0). Latihan: Jika masuk 48.000, duplikat 500, dan ditolak 200 dari 50.000 baris sumber, berapa baris yang belum terhitung? Jawaban: <code>50.000 - (48.000 + 500 + 200) = 1.300</code> baris hilang dan wajib diinvestigasi.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas verifikasi checksum bita file jaringan.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup siklus operasional pemuatan data sebelum masuk ke topik migrasi skema Bab 17.</p>
  <p><strong>Sumber:</strong> PostgreSQL 19 Documentation, Bab 6.4 (Returning Data from Modified Rows) dan perintah COPY.</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Strategi Migrasi Skema dan Pola Expand-Contract</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas evolusi skema basis data pada sistem hidup tanpa downtime (zero-downtime deployment).</p>
  <details>
  <summary><h3>A. Migrasi Berversi (Forward-Only) dan Riwayat Skema</h3></summary>
  <p><strong>Catatan:</strong> Mengelola seluruh perubahan DDL sebagai kode yang terlacak di kontrol versi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan penamaan skrip migrasi berurutan dan tabel pencatat riwayat versi skema.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Konsep migrasi berbasis versi (misal <code>V001__buat_tabel_pengguna.sql</code>) beserta catatan checksum.</li>
    <li>Mengapa file migrasi yang sudah dijalankan di produksi tidak boleh disunting ulang.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Schema migration tool: perangkat lunak (misal Flyway, Liquibase, Goose) yang mencatat file DDL mana saja yang telah dieksekusi di sebuah database.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Simpan setiap perubahan DDL dalam file bernomor urut/timestamp unik. 2) Jangan pernah mengubah skrip yang sudah dirilis; buat file migrasi baru untuk koreksi. 3) Jalankan migrasi otomatis dalam pipeline CI/CD setelah uji di staging.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sebuah repositori memiliki 12 file migrasi (<code>V001</code>–<code>V012</code>). Pengembang mengedit <code>V005</code> di cabang lokal; alat migrasi mendeteksi ketidakcocokan checksum pada produksi dan menolak menjalankan rilis sehingga mencegah perbedaan skema antar lingkungan (schema drift). Latihan: Apa yang terjadi bila 2 pengembang sama-sama membuat file <code>V013</code> pada hari yang sama? Jawaban: Terjadi bentrok nomor versi; gunakan awalan timestamp <code>YYYYMMDDHHMMSS_deskripsi.sql</code> untuk menghindarinya.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas fitur spesifik satu vendor CI/CD secara mendalam.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi tata kelola atas seluruh perintah DDL dari Bab 2 hingga Bab 10.</p>
  <h4>Kesalahan umum</h4>
  <p>Menjalankan <code>ALTER TABLE</code> manual di konsol produksi tanpa mencatatnya ke repositori migrasi.</p>
  <p><strong>Sumber:</strong> Martin Kleppmann (2017), Designing Data-Intensive Applications, Bab 4 (Schema Evolution).</p>
  </details>
  <details>
  <summary><h3>B. Pola Expand-Contract untuk Perubahan Skema Tanpa Downtime</h3></summary>
  <p><strong>Catatan:</strong> Menghindari ketidaksinkronan antara skema baru dan aplikasi versi lama saat rolling deploy.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memecah perubahan destruktif (seperti mengganti nama kolom) menjadi fase expand, backfill, switch, dan contract.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Mengapa rilis aplikasi tidak bersifat instan saat server berjalan paralel (versi lama dan baru hidup bersamaan).</li>
    <li>Urutan aman 4 fase: (1) Expand tambah kolom baru nullable, (2) Dual-write & backfill, (3) Switch baca ke kolom baru, (4) Contract hapus kolom lama.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Expand-Contract (Parallel Change): pola evolusi skema multi-rilis yang mempertahankan kompatibilitas mundur dan maju di setiap tahap deploy.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Rilis 1 (Expand): tambah kolom baru nullable tanpa menghapus kolom lama. 2) Rilis 2 (Dual-write & Backfill): aplikasi menulis ke kedua kolom, jalankan batch <code>UPDATE</code> untuk baris historis. 3) Rilis 3 (Switch): ubah seluruh pembacaan ke kolom baru. 4) Rilis 4 (Contract): hentikan tulis ke kolom lama lalu jalankan <code>DROP COLUMN</code>.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Mengganti nama kolom <code>nama_lengkap</code> menjadi <code>nama</code> secara langsung memutus 100% node aplikasi lama saat rolling deploy. Dengan pola Expand-Contract (4 tahap terpisah), jumlah galat schema mismatch selama deploy tetap 0. Latihan: Pada tahap mana batasan <code>NOT NULL</code> pada kolom baru aman ditegakkan? Jawaban: Setelah backfill selesai 100% dan seluruh node aplikasi lama sudah berhenti menulis hanya ke kolom lama.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas mekanisme canary deployment di orkestrator kontainer.</p>
  <h4>Keterkaitan</h4>
  <p>Mengintegrasikan <code>ADD COLUMN</code> (Bab 9A), batch <code>UPDATE</code> (Bab 12E), dan <code>DROP COLUMN</code> (Bab 9B).</p>
  <p><strong>Sumber:</strong> Martin Kleppmann (2017), Designing Data-Intensive Applications, Bab 4 (Schema Evolution).</p>
  </details>
  <details>
  <summary><h3>C. Manajemen Lock Timeout pada DDL Produksi</h3></summary>
  <p><strong>Catatan:</strong> Mencegah satu perintah ALTER TABLE membekukan seluruh antrean kueri aplikasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyetel <code>lock_timeout</code> dan <code>statement_timeout</code> sebelum menjalankan DDL pada tabel sibuk.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Bahaya efek antrean kunci (lock queue starvation): <code>ALTER TABLE</code> yang menunggu kunci eksklusif memblokir semua kueri baca baru di belakangnya.</li>
    <li>Pola retry otomatis dengan <code>SET lock_timeout = '2s';</code> bila tabel sedang padat.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Lock queue starvation: kondisi ketika satu permintaan kunci eksklusif DDL yang sedang menunggu menahan seluruh permintaan baca dan tulis yang datang sesudahnya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Selalu awali skrip migrasi produksi dengan <code>SET lock_timeout = '2s';</code> dan <code>SET statement_timeout = '30s';</code>. 2) Jika DDL gagal akibat timeout, batalkan otomatis lalu ulangi beberapa saat kemudian. 3) Hindari menunggu tanpa batas waktu di tabel aktif.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Kueri laporan berjalan 60 detik menahan kunci baca. <code>ALTER TABLE</code> tanpa timeout masuk antrean di belakangnya dan membekukan 1.000 kueri aplikasi/detik selama 60 detik (60.000 permintaan tertahan). Dengan <code>lock_timeout = '2s'</code>, migrasi gagal aman dalam 2 detik sehingga 58 detik sisanya layanan tetap normal. Latihan: Berapa batas maksimum waktu antrean jika <code>lock_timeout</code> disetel 3 detik? Jawaban: 3 detik sebelum pernyataan DDL dibatalkan otomatis.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas level penguncian MVCC secara teoritis (Buku 04).</p>
  <h4>Keterkaitan</h4>
  <p>Melindungi stabilitas eksekusi <code>ALTER TABLE</code> dari Bab 9.</p>
  <h4>Kesalahan umum</h4>
  <p>Menjalankan <code>ALTER TABLE</code> di produksi tanpa <code>lock_timeout</code> sambil berharap perintahnya selesai dalam milidetik.</p>
  <p><strong>Sumber:</strong> PostgreSQL 19 Documentation, Bab 5.8 (Modifying Tables) dan referensi ALTER/DROP TABLE.</p>
  </details>
  <details>
  <summary><h3>D. Dual-Write dan Backfill Idempoten</h3></summary>
  <p><strong>Catatan:</strong> Menjaga konsistensi dua versi kolom selama masa transisi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun skrip backfill yang aman dijalankan ulang jika terputus di tengah jalan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penulisan ganda di aplikasi untuk baris baru saat backfill masih berjalan untuk baris lama.</li>
    <li>Syarat idempotensi: kondisi <code>WHERE kolom_baru IS NULL</code> mencegah penimpaan nilai terbaru oleh nilai historis.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Backfill idempoten: proses pengisian kolom baru secara bertahap yang menghasilkan keadaan akhir sama persis walaupun dijalankan berulang kali.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Aktifkan dual-write di kode aplikasi terlebih dahulu agar baris baru tidak tertinggal kosong. 2) Jalankan batch backfill hanya untuk baris <code>WHERE kolom_baru IS NULL</code>. 3) Lakukan verifikasi jumlah baris tersisa <code>= 0</code> sebelum beralih baca.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Tabel memiliki 1.000.000 baris. Sebelum dual-write aktif, 995.000 baris sudah di-backfill dan 5.000 baris baru masuk tanpa kolom baru. Karena kondisi backfill memakai <code>WHERE kolom_baru IS NULL</code>, menjalankan ulang skrip hanya memproses 5.000 baris sisa tersebut tanpa mengganggu 995.000 baris yang sudah benar. Latihan: Mengapa dual-write harus aktif sebelum backfill terakhir selesai? Jawaban: Agar tidak ada baris baru yang masuk di antara akhir backfill dan saat aplikasi mulai membaca kolom baru.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas sinkronisasi dual-write memakai Change Data Capture (CDC).</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi teknik batch <code>UPDATE</code> Bab 12E.</p>
  <p><strong>Sumber:</strong> Martin Kleppmann (2017), Designing Data-Intensive Applications, Bab 4 (Schema Evolution).</p>
  </details>
  <details>
  <summary><h3>E. Strategi Rollback Skema dan Pengujian Pra-Rilis</h3></summary>
  <p><strong>Catatan:</strong> Menyiapkan rencana pemulihan ketika migrasi menimbulkan regresi produksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan migrasi reversibel dari irreversibel serta merancang uji coba berbasis salinan data.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Mengapa skrip rollback (<code>down migration</code>) tidak dapat memulihkan data yang sudah terhapus oleh <code>DROP COLUMN</code>.</li>
    <li>Prosedur roll-forward yang lebih aman dibanding rollback destruktif.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Roll-forward: strategi memperbaiki kesalahan skema dengan menambahkan migrasi maju baru alih-alih menjalankan <code>down migration</code> yang berisiko menghapus data baru.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Selalu uji skrip migrasi terhadap salinan data berukuran representatif di staging. 2) Catat perubahan yang tidak reversibel (<code>DROP COLUMN</code>, penyempitan tipe). 3) Pastikan aplikasi versi sebelum dan sesudah rilis sama-sama kompatibel dengan skema saat masa transisi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Setelah 2 jam migrasi kolom baru <code>telepon_e164</code> dirilis, ditemukan bug pemformatan pada 500 baris. Alih-alih menjalankan <code>DROP COLUMN</code> yang menghapus hasil input 2 jam terakhir, tim melakukan roll-forward dengan memperbaiki kode dan memperbarui 500 baris bermasalah tersebut. Latihan: Kapan backup fisik tetap wajib sebelum migrasi? Jawaban: Sebelum setiap migrasi destruktif (seperti <code>DROP TABLE</code>, <code>DROP COLUMN</code>, atau perubahan tipe data yang memotong nilai).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas prosedur pengujian beban penuh dengan tool eksternal.</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan pembaca ke aspek keamanan dan audit DDL/DML pada Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengandalkan <code>down migration</code> otomatis yang tidak pernah diuji di staging untuk menyelamatkan produksi saat terjadi insiden.</p>
  <p><strong>Sumber:</strong> Martin Kleppmann (2017), Designing Data-Intensive Applications, Bab 4 (Schema Evolution).</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Keamanan DDL/DML, Audit Perubahan, dan Kueri Berparameter</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas pertahanan keamanan penulisan data dan pemisahan hak akses DDL vs DML di produksi.</p>
  <details>
  <summary><h3>A. Mencegah SQL Injection pada INSERT, UPDATE, dan DELETE</h3></summary>
  <p><strong>Catatan:</strong> Melindungi pernyataan mutasi data dari injeksi kode berbahaya melalui input pengguna.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengganti penggabungan string mentah dengan kueri berparameter (prepared statements).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Mengapa serangan SQL injection pada <code>UPDATE</code> atau <code>DELETE</code> dapat menghapus seluruh tabel sekaligus.</li>
    <li>Pemisahan tegas antara struktur perintah SQL dan nilai parameter masukan pengguna.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Prepared statement (parameterized query): pernyataan SQL yang dikompilasi terpisah dari nilai input (<code>$1</code>, <code>?</code>) sehingga data pengguna tidak pernah diurai sebagai sintaks SQL.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Jangan pernah merangkai string input pengguna ke dalam <code>INSERT/UPDATE/DELETE</code>. 2) Kirim seluruh nilai melalui parameter terikat (bind parameters). 3) Untuk nama tabel/kolom dinamis pada DDL, wajib terapkan allowlist ketat.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Input <code>' OR '1'='1</code> pada penggabungan string <code>DELETE FROM sesi WHERE token = '...'</code> berubah menjadi penghapusan seluruh baris tabel sesi. Dengan kueri berparameter <code>WHERE token = $1</code>, mesin mencari token literal <code>' OR '1'='1</code> dan menghapus 0 baris. Latihan: Apakah bind parameter dapat digunakan untuk menggantikan nama kolom atau tabel? Jawaban: Tidak, bind parameter hanya untuk nilai data; pengenal objek wajib divalidasi lewat allowlist statis.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas eksploitasi injeksi berbasis kueri pembacaan <code>SELECT</code> (Buku 01).</p>
  <h4>Keterkaitan</h4>
  <p>Memperdalam aturan literal dan escaping dari Bab 11D.</p>
  <p><strong>Sumber:</strong> OWASP Foundation (2024), SQL Injection Prevention Cheat Sheet.</p>
  </details>
  <details>
  <summary><h3>B. Prinsip Hak Istimewa Minimum: Memisahkan Akun DDL dan DML</h3></summary>
  <p><strong>Catatan:</strong> Membatasi dampak kerusakan akibat kompromi aplikasi atau kesalahan manusia.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu merancang dua profil akses berbeda: akun migrasi (DDL) dan akun aplikasi runtime (DML).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Mengapa akun runtime aplikasi tidak boleh memiliki izin <code>CREATE</code>, <code>ALTER</code>, <code>DROP</code>, atau <code>TRUNCATE</code>.</li>
    <li>Isolasi risiko sehingga kompromi kredensial aplikasi tidak dapat menghancurkan skema tabel.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Least privilege (hak istimewa minimum): prinsip keamanan yang hanya memberikan hak operasi yang benar-benar dibutuhkan oleh suatu akun atau layanan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Buat akun <code>db_migrator</code> untuk menjalankan skrip DDL di pipeline CI/CD. 2) Buat akun <code>app_runtime</code> yang hanya diizinkan melakukan operasi DML (<code>INSERT/UPDATE/DELETE</code>) pada tabel yang perlu. 3) Cabut hak <code>DROP/TRUNCATE</code> dari akun runtime.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sebuah aplikasi web memiliki 15 tabel. Akun <code>app_runtime</code> hanya diberi hak tulis pada 12 tabel operasional dan baca-saja pada 3 tabel referensi, dengan 0 hak DDL. Jika celah aplikasi dieksploitasi, penyerang tidak dapat menjalankan <code>DROP TABLE</code> maupun mengubah batasan integritas. Latihan: Kapan akun <code>db_migrator</code> sebaiknya dipakai? Jawaban: Hanya saat tahap eksekusi migrasi skema terkendali, bukan oleh proses layanan web harian.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas sintaks penuh DCL <code>GRANT/REVOKE</code> atau Role-Based Access Control lanjutan.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi tata kelola migrasi CI/CD pada Bab 17A.</p>
  <h4>Kesalahan umum</h4>
  <p>Menjalankan layanan produksi memakai akun superuser (<code>postgres</code> atau <code>root</code>).</p>
  <p><strong>Sumber:</strong> PostgreSQL 19 Documentation, Bab 5 (Data Definition), Bab 6 (Data Manipulation), dan log_statement. OWASP Foundation (2024), SQL Injection Prevention Cheat Sheet.</p>
  </details>
  <details>
  <summary><h3>C. Pencatatan Audit Perubahan DDL dan DML (log_statement)</h3></summary>
  <p><strong>Catatan:</strong> Menjaga jejak forensik atas siapa yang mengubah struktur atau data.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengonfigurasi tingkat pencatatan audit DDL dan DML secara proporsional.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbedaan tingkat <code>log_statement = 'ddl'</code> (mencatat <code>CREATE/ALTER/DROP</code>) dan <code>'mod'</code> (ditambah <code>INSERT/UPDATE/DELETE</code>) di PostgreSQL.</li>
    <li>Keseimbangan antara keterlacakan forensik dan beban disk/privasi agar password tidak ikut tercatat di log teks.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p><code>log_statement</code>: parameter PostgreSQL pengendali kategori pernyataan SQL yang dicatat ke berkas log server untuk audit perubahan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Aktifkan minimal <code>log_statement = 'ddl'</code> di produksi untuk melacak semua perubahan struktur skema. 2) Jika memerlukan jejak baris sebelum/sesudah (nilai data), gunakan tabel audit aplikasi atau solusi CDC khusus. 3) Batasi akses baca berkas log audit.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sistem memproses 500 perubahan DML/detik dan hanya 2 perubahan DDL/minggu. Menyalakan mode <code>'ddl'</code> hanya menghasilkan 2 entri log skema/minggu (overhead sangat rendah), sedangkan mode <code>'all'</code> mencatat jutaan baris dan berisiko memenuhi disk serta merekam PII mentah. Latihan: Level <code>log_statement</code> mana yang mencatat perintah <code>ALTER TABLE</code> tetapi tidak mencatat <code>SELECT</code> biasa? Jawaban: <code>'ddl'</code> (atau <code>'mod'</code> jika ingin sekaligus mencatat DML).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas implementasi audit otomatis memakai <code>Trigger</code> (Buku 06).</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan kebijakan operasional penghapusan Bab 13E dengan tata kelola audit.</p>
  <p><strong>Sumber:</strong> PostgreSQL 19 Documentation, Bab 5 (Data Definition), Bab 6 (Data Manipulation), dan log_statement.</p>
  </details>
  <details>
  <summary><h3>D. Perlindungan Kolom Sensitif Saat INSERT dan UPDATE</h3></summary>
  <p><strong>Catatan:</strong> Mencegah penyimpanan nilai rahasia dalam bentuk teks polos di tabel relasional.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan penyimpanan hash kata sandi yang aman serta memisahkan kolom PII dari tabel log.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Aturan bahwa kata sandi wajib di-hash dengan algoritma lambat tahan brute-force (Argon2id/bcrypt) di aplikasi sebelum <code>INSERT</code>.</li>
    <li>Alasan tidak menaruh data sensitif (nomor kartu, KTP mentah) di kolom catatan bebas atau tabel staging terbuka.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Hash kata sandi satu arah: transformasi kriptografis ber-salt yang dilakukan sebelum DML <code>INSERT/UPDATE</code> sehingga nilai asli tidak pernah tersimpan di database.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Hitung hash kata sandi (Argon2id/bcrypt) di lapisan aplikasi. 2) Simpan hash tersebut pada kolom <code>password_hash VARCHAR(255) NOT NULL</code>. 3) Jangan pernah mencatat nilai kata sandi mentah pada log error DML.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Kolom <code>password_hash</code> memiliki panjang tetap untuk output bcrypt (60 karakter) atau bervariasi hingga ~100+ karakter untuk Argon2id; memakai <code>VARCHAR(255)</code> memberi ruang aman untuk migrasi algoritma masa depan tanpa <code>ALTER TABLE</code>. Latihan: Mengapa menyimpan kata sandi di kolom <code>VARCHAR(32)</code> bermasalah? Jawaban: Panjang tersebut terlalu pendek untuk hash modern seperti bcrypt (60 karakter) atau Argon2id, sehingga mendorong pemakaian hash usang atau pemotongan string.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas desain kriptografi internal algoritma Argon2id atau manajemen kunci KMS.</p>
  <h4>Keterkaitan</h4>
  <p>Mengaitkan pemilihan panjang kolom string (Bab 3C) dengan kebutuhan keamanan aplikasi.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai fungsi hash cepat tanpa salt (seperti MD5) atau memotong panjang kolom sehingga merusak verifikasi login.</p>
  <p><strong>Sumber:</strong> OWASP Foundation (2024), SQL Injection Prevention Cheat Sheet.</p>
  </details>
  <details>
  <summary><h3>E. Validasi Integritas Pasca-Insiden dan Daftar Periksa Skema Aman</h3></summary>
  <p><strong>Catatan:</strong> Memastikan skema produksi tetap utuh dan sesuai standar setelah insiden atau perubahan darurat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjalankan audit daftar periksa DDL/DML pasca-rilis untuk mendeteksi pelanggaran atau anomali skema.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Verifikasi tidak ada tabel tanpa <code>PRIMARY KEY</code>, batasan <code>NOT VALID</code> yang lupa divalidasi, atau FK yang hilang.</li>
    <li>Dokumentasi deviasi skema darurat (hotfix) agar segera disinkronkan kembali ke repositori migrasi.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Schema drift: perbedaan antara struktur skema aktual di produksi dengan definisi skema resmi yang tersimpan di repositori kontrol versi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Periksa daftar batasan berstatus belum tervalidasi (<code>convalidated = false</code> di PostgreSQL). 2) Pastikan setiap tabel baru memiliki <code>PRIMARY KEY</code> dan aturan <code>ON DELETE</code> eksplisit. 3) Rekonsiliasi semua hotfix manual kembali ke skrip migrasi berversi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dari 40 tabel di produksi, audit menemukan 2 tabel tanpa <code>PRIMARY KEY</code>, 1 batasan <code>CHECK</code> masih <code>NOT VALID</code>, dan 1 kolom uang bertipe <code>DOUBLE PRECISION</code> (total 4 temuan kritis). Memperbaiki keempatnya menaikkan kepatuhan skema dari <code>36/40 = 90%</code> menjadi <code>40/40 = 100%</code>. Latihan: Risiko apa yang muncul jika batasan <code>CHECK</code> dibiarkan <code>NOT VALID</code> tanpa pernah divalidasi? Jawaban: Data lama yang rusak tidak pernah terdeteksi sehingga integritas tabel hanya berlaku untuk baris baru.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas audit performa indeks atau konfigurasi jaringan server (Buku 03).</p>
  <h4>Keterkaitan</h4>
  <p>Menutup aspek keamanan sebelum studi kasus menyeluruh di Bab 19.</p>
  <p><strong>Sumber:</strong> PostgreSQL 19 Documentation, Bab 5 (Data Definition), Bab 6 (Data Manipulation), dan log_statement.</p>
  </details>
</details>

<details>
<summary><h2>Bab 19: Studi Kasus Arsitektur Skema dan Migrasi Produksi</h2></summary>
<p><strong>Catatan:</strong> Bab penutup ini merangkai seluruh konsep DDL dan DML dalam skenario aplikasi nyata lintas industri.</p>
  <details>
  <summary><h3>A. Studi Kasus 1: Skema Sistem E-Commerce (Katalog, Pesanan, Item)</h3></summary>
  <p><strong>Catatan:</strong> Merancang DDL inti toko daring yang tahan perubahan harga dan penghapusan produk.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan tipe data presisi, PK, FK, <code>CHECK</code>, dan snapshot harga historis pada domain e-commerce.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Mengapa tabel <code>item_pesanan</code> wajib menyimpan salinan <code>harga_satuan NUMERIC(12,2)</code> saat transaksi terjadi (bukan hanya merujuk harga aktif di tabel produk).</li>
    <li>Kombinasi <code>ON DELETE RESTRICT</code> pada produk yang sudah dibeli dan <code>CHECK (qty > 0)</code>.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Snapshot harga transaksi: penyimpanan nilai harga aktual pada saat pembelian ke tabel detail transaksi sehingga perubahan harga katalog di masa depan tidak mengubah sejarah faktur.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Buat tabel <code>pelanggan</code>, <code>produk</code>, <code>pesanan</code>, dan <code>item_pesanan</code> berurutan sesuai ketergantungan FK. 2) Tetapkan <code>UNIQUE (id_pesanan, id_produk)</code> untuk mencegah duplikasi baris item. 3) Gunakan <code>NUMERIC(12,2)</code> untuk nominal uang dan <code>TIMESTAMPTZ</code> untuk waktu transaksi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Produk A dibeli pada Januari seharga Rp100.000 sebanyak 2 unit (<code>subtotal = 200.000</code>). Pada Maret harga katalog naik menjadi Rp125.000. Karena <code>item_pesanan</code> menyimpan snapshot Rp100.000, nilai faktur Januari tetap tepat Rp200.000 (bukan berubah menjadi Rp250.000). Latihan: Aksi <code>ON DELETE</code> apa yang tepat untuk FK <code>item_pesanan.id_produk -> produk.id</code>? Jawaban: <code>RESTRICT</code> agar produk yang pernah tercatat di faktur tidak dapat dihapus fisik.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas kueri pelaporan omzet atau analisis kohort e-commerce (Buku 01).</p>
  <h4>Keterkaitan</h4>
  <p>Mengintegrasikan Bab 3 (tipe data), Bab 6 (<code>CHECK/UNIQUE</code>), Bab 7 (PK), dan Bab 8 (FK).</p>
  <h4>Kesalahan umum</h4>
  <p>Menghapus kolom harga dari <code>item_pesanan</code> dengan alasan menghindari duplikasi sehingga seluruh laporan penjualan lama ikut berubah tiap kali harga produk diperbarui.</p>
  <p><strong>Sumber:</strong> ISO/IEC 9075-2:2023 (SQL/Foundation). PostgreSQL 19 Documentation, Bab 5 (Data Definition), Bab 6 (Data Manipulation), dan log_statement.</p>
  </details>
  <details>
  <summary><h3>B. Studi Kasus 2: Migrasi Kunci Utama INTEGER ke BIGINT Tanpa Downtime</h3></summary>
  <p><strong>Catatan:</strong> Menangani krisis kapasitas PK mendekati batas 2,14 miliar baris.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun urutan migrasi aman untuk memperbesar tipe kolom kunci utama dan seluruh FK anaknya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Mengapa mengubah <code>INTEGER</code> ke <code>BIGINT</code> langsung via <code>ALTER COLUMN TYPE</code> memicu rewrite panjang dan downtime.</li>
    <li>Tahapan migrasi memakai kolom bayangan <code>id_baru BIGINT</code>, dual-write, backfill bertahap, validasi, lalu penukaran nama.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Shadow column migration: strategi menambah kolom baru bertipe lebih besar, menyinkronkannya secara bertahap, lalu mengalihkan PK/FK dalam jendela kunci singkat.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Tambahkan kolom <code>id_baru BIGINT</code> (nullable) pada tabel induk dan FK bayangan pada tabel anak. 2) Aktifkan dual-write di aplikasi untuk baris baru. 3) Jalankan batch backfill untuk baris lama. 4) Bangun batasan unik dan validasi via <code>NOT VALID</code> -> <code>VALIDATE</code>. 5) Alihkan PK/FK dan bersihkan kolom lama.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sebuah tabel mencatat 3.000.000 baris/hari dengan <code>INTEGER</code> (batas 2.147.483.647) yang saat ini berisi 1.800.000.000 baris. Sisa kapasitas tinggal <code>2.147.483.647 - 1.800.000.000 = 347.483.647</code> baris (sekitar <code>115,8</code> hari sebelum gagal tulis total). Migrasi bayangan bertahap mencegah pemadaman berjam-jam. Latihan: Jika tabel anak juga memiliki 1 kolom FK <code>INTEGER</code>, apakah FK tersebut wajib ikut diubah ke <code>BIGINT</code>? Jawaban: Ya, agar nilai ID di atas 2.147.483.647 tetap dapat direferensikan tanpa galat overflow.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas konfigurasi replikasi logis antar-cluster untuk penukaran tabel.</p>
  <h4>Keterkaitan</h4>
  <p>Menggabungkan perhitungan Bab 3A, <code>NOT VALID</code> Bab 9D, dan Expand-Contract Bab 17B.</p>
  <p><strong>Sumber:</strong> PostgreSQL 19 Documentation, Bab 5 (Data Definition), Bab 6 (Data Manipulation), dan log_statement. Martin Kleppmann (2017), Designing Data-Intensive Applications, Bab 4.</p>
  </details>
  <details>
  <summary><h3>C. Studi Kasus 3: Pipeline Impor dan Sinkronisasi Katalog Pemasok</h3></summary>
  <p><strong>Catatan:</strong> Merancang alur harian pemuatan CSV ratusan ribu produk dengan rekonsiliasi penuh.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memadukan <code>COPY</code>, tabel staging, validasi, <code>UPSERT/MERGE</code>, dan pelaporan selisih dalam satu alur rapi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemisahan tahap muat mentah, penyaringan data cacat, sinkronisasi harga/stok, dan verifikasi jumlah baris.</li>
    <li>Pencegahan penimpaan stok aktual akibat berkas pemasok yang tidak terurut waktunya.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Idempotent ingestion pipeline: alur pemuatan data harian yang menghasilkan keadaan tabel target yang sama walau dijalankan ulang untuk berkas yang sama.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Kosongkan tabel staging dengan <code>TRUNCATE</code>. 2) Muat CSV via <code>COPY</code>. 3) Validasi format numerik dan tanggal; pisahkan baris rusak ke tabel log error. 4) Sinkronkan baris valid ke tabel katalog via <code>MERGE</code> atau <code>ON CONFLICT DO UPDATE</code> dengan cek timestamp. 5) Rekonsiliasi total baris.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Berkas pemasok berisi 40.000 baris data (header tidak dihitung). Sebanyak 39.500 baris valid (1.200 SKU baru, 8.300 harga berubah, 30.000 tidak berubah) dan 500 baris ditolak karena harga negatif. Hasil akhir: 1.200 di-insert, 8.300 di-update, 30.000 dilewati, 500 dicatat ke tabel error. Total terhitung = <code>1.200 + 8.300 + 30.000 + 500 = 40.000</code> (selisih 0). Latihan: Jika file yang sama dijalankan ulang sekali lagi, berapa baris yang seharusnya di-insert atau di-update? Jawaban: 0 insert dan 0 update (bersifat idempoten).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas penjadwalan cron atau pemantauan alerting pipeline eksternal.</p>
  <h4>Keterkaitan</h4>
  <p>Menyatukan <code>TRUNCATE</code> (Bab 10C), <code>UPSERT/MERGE</code> (Bab 14), <code>COPY</code> (Bab 16A), dan rekonsiliasi (Bab 16E).</p>
  <h4>Kesalahan umum</h4>
  <p>Langsung memuat file pemasok ke tabel produksi sehingga 1 harga negatif di tengah file menggagalkan seluruh pembaruan 39.999 baris lain.</p>
  <p><strong>Sumber:</strong> PostgreSQL 19 Documentation, Bab 5 (Data Definition), Bab 6 (Data Manipulation), dan log_statement.</p>
  </details>
  <details>
  <summary><h3>D. Studi Kasus 4: Pemodelan Multi-Tenant dengan Isolasi Kunci Komposit</h3></summary>
  <p><strong>Catatan:</strong> Menjamin keunikan dan integritas data antar penyewa dalam satu database bersama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu merancang batasan <code>UNIQUE (tenant_id, ...)</code> dan <code>FOREIGN KEY</code> komposit guna mencegah kebocoran referensi lintas tenant.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pencegahan referensi silang di mana pesanan milik Tenant A tidak sengaja menunjuk pelanggan milik Tenant B.</li>
    <li>Penerapan <code>UNIQUE (tenant_id, id)</code> pada tabel induk agar dapat dirujuk FK komposit oleh tabel anak.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Composite tenant FK: deklarasi <code>FOREIGN KEY (tenant_id, id_pelanggan) REFERENCES pelanggan(tenant_id, id)</code> yang menjamin baris induk dan anak selalu berasal dari tenant yang sama.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Sertakan <code>tenant_id BIGINT NOT NULL</code> pada seluruh tabel operasional. 2) Tambahkan batasan unik pasangan <code>UNIQUE (tenant_id, id)</code> pada tabel induk. 3) Pasang FK komposit pada tabel anak. 4) Uji upaya penyisipan referensi silang lintas tenant.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Tenant 1 memiliki Pelanggan #10; Tenant 2 memiliki Pesanan #500. Upaya menyisipkan <code>(tenant_id=2, id_pelanggan=10)</code> ke tabel pesanan ditolak oleh FK komposit karena pasangan <code>(2, 10)</code> tidak ada di tabel <code>pelanggan</code>, meskipun Pelanggan #10 sendiri ada di Tenant 1. Latihan: Berapa baris lintas-tenant yang dapat menyusup jika FK hanya dipasang pada kolom <code>id_pelanggan</code> tanpa <code>tenant_id</code>? Jawaban: Potensial tak terbatas setiap kali ada bug filter tenant di kode aplikasi.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas fitur Row-Level Security (RLS) secara mendalam.</p>
  <h4>Keterkaitan</h4>
  <p>Memanfaatkan kunci komposit Bab 6C, 7C, dan 8D untuk keamanan arsitektur aplikasi SaaS.</p>
  <p><strong>Sumber:</strong> PostgreSQL 19 Documentation, Bab 5 (Data Definition), Bab 6 (Data Manipulation), dan log_statement.</p>
  </details>
  <details>
  <summary><h3>E. Daftar Periksa Kesiapan DDL/DML Lintas Dialek Sebelum Rilis</h3></summary>
  <p><strong>Catatan:</strong> Rangkuman praktis untuk memvalidasi setiap skrip skema dan mutasi data sebelum naik produksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu melakukan tinjauan teknis menyeluruh terhadap skrip DDL/DML menggunakan parameter kualitas terukur.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Verifikasi tipe data (uang = <code>NUMERIC</code>, waktu = <code>TIMESTAMPTZ</code>, PK berpertumbuhan tinggi = <code>BIGINT</code>/UUIDv7).</li>
    <li>Verifikasi keamanan eksekusi (<code>WHERE</code> spesifik, kueri berparameter, <code>lock_timeout</code>, <code>NOT VALID</code> untuk batasan baru, dan uji staging).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>DDL/DML Readiness Checklist: daftar uji terstruktur yang harus lulus seluruhnya sebelum skrip perubahan skema atau backfill dijalankan di produksi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Cek 100% tabel baru memiliki PK eksplisit dan nama batasan standar. 2) Cek 0 kolom uang memakai <code>FLOAT/DOUBLE</code>. 3) Cek 0 pernyataan <code>UPDATE/DELETE</code> massal tanpa <code>WHERE</code> atau tanpa batching. 4) Pastikan strategi rollback/roll-forward dan backup sudah siap.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dari 8 butir audit skrip rilis, 7 butir lulus tetapi 1 butir gagal (belum menyetel <code>lock_timeout</code> pada <code>ALTER TABLE</code> tabel 15.000.000 baris). Rilis ditahan sementara hingga 1 baris <code>SET lock_timeout = '2s';</code> ditambahkan sehingga kepatuhan menjadi 8/8 (100%). Latihan: Mengapa buku ini tidak membahas <code>SELECT</code>, <code>JOIN</code>, indeks fisik, dan transaksi ACID secara mendalam? Jawaban: Karena topik tersebut memiliki cakupan tersendiri pada Buku 01 (kueri SQL), Buku 03 (indeks dan optimasi), Buku 04 (transaksi ACID), Buku 05 (normalisasi/ERD), dan Buku 06 (view, trigger, dan procedure).</p>
  <h4>Batas Cakupan</h4>
  <p>Penutup buku yang memetakan batas tegas antara Buku 02 dengan buku tetangga 01 serta 03 sampai 06.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan seluruh materi Buku 02 (Bab 1 hingga 18) ke gerbang kesiapan operasional produksi.</p>
  <h4>Kesalahan umum</h4>
  <p>Melompati uji staging pada skrip migrasi karena perubahan terlihat sederhana di lingkungan lokal berdata kecil.</p>
  <p><strong>Sumber:</strong> ISO/IEC 9075-2:2023 (SQL/Foundation). PostgreSQL 19 Documentation, Bab 5 (Data Definition), Bab 6 (Data Manipulation), dan log_statement. MySQL 8.4 Reference Manual, Bab 15.1-15.2.</p>
  </details>
</details>
