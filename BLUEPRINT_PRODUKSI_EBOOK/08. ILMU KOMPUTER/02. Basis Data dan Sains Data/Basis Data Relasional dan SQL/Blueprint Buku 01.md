<h1>SQL: SELECT, JOIN, dan Subquery</h1>

<h2>Daftar Bab Buku 01</h2>

<p><strong>Batas Cakupan:</strong> SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery, GROUP BY, HAVING, ORDER BY); aplikasi (analisis data, aplikasi database). TIDAK membahas DDL (dibahas di Buku 02)</p>

<details>
<summary><h2>Bab 1: Fondasi Model Relasional, Aljabar Relasional, dan Anatomi Kueri SQL</h2></summary>
<p><strong>Catatan:</strong> Bab ini membangun landasan teoretis model relasional Codd (1970), pemetaan operator aljabar relasional ke SQL, serta urutan eksekusi logis klausa SELECT sesuai standar ISO/IEC 9075.</p>
<details>
<summary><h3>A. Model Relasional Codd (1970): Relasi, Tupel, Atribut, dan Independensi Data</h3></summary>
<p><strong>Catatan:</strong> Fokus pada konsep matematis relasi, tupel, dan independensi data logis sebagai dasar bahasa kueri deklaratif SQL.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu menjelaskan hubungan antara relasi matematis, tabel SQL, tupel, dan alasan SQL bersifat deklaratif.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Definisi formal relasi R sebagai himpunan bagian dari produk Kartesius D_1 x D_2 x ... x D_n pada n domain.</li>
<li>Pemetaan istilah teoretis ke SQL: Relasi = Tabel, Tupel = Baris, Atribut = Kolom, Derajat (degree) = jumlah kolom, Kardinalitas = jumlah baris.</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>R subset (D_1 x D_2 x ... x D_n); Derajat k = |atribut|; Kardinalitas N = |tupel|.</p>
<h4>Rumus &amp; prosedur</h4><p>1) Identifikasi domain setiap kolom pada tabel target. 2) Tentukan derajat (jumlah atribut) dan kardinalitas (jumlah baris). 3) Rumuskan kueri deklaratif tanpa bergantung pada urutan penyimpanan fisik baris di disk.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Tabel Pelanggan memiliki 4 kolom (id, nama, kota, saldo) dan 1.250 baris -&gt; derajat = 4, kardinalitas = 1.250. Latihan: Jika tabel Pesanan berderajat 5 dikalikan Kartesius dengan Pelanggan berderajat 4, berapa derajat dan kardinalitas maksimal jika Pesanan punya 200 baris? Jawaban: Derajat = 5 + 4 = 9 kolom; kardinalitas maksimal = 1.250 x 200 = 250.000 baris.</p>
<h4>Batas Cakupan</h4><p>Membahas konsep model relasional dari sudut pembacaan kueri; perancangan skema dan normalisasi dibahas di Buku 05.</p>
<h4>Keterkaitan</h4><p>Menjadi fondasi bagi operator aljabar relasional (Bab 1B) dan seluruh klausa SELECT.</p>
<p><strong>Sumber:</strong> E. F. Codd (1970), A Relational Model of Data for Large Shared Data Banks, Communications of the ACM 13(6)</p>
</details>
<details>
<summary><h3>B. Operator Aljabar Relasional Dasar dan Padanannya di SQL</h3></summary>
<p><strong>Catatan:</strong> Fokus pada pemetaan tiga operator dasar aljabar relasional (seleksi sigma, proyeksi pi, dan produk silang) ke sintaksis SELECT.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu menerjemahkan ekspresi aljabar relasional dasar menjadi kueri SQL SELECT dan memprediksi ukuran keluarannya.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Operator Seleksi sigma_p(R) untuk menyaring baris berdasarkan predikat p -&gt; klausa WHERE.</li>
<li>Operator Proyeksi pi_{A1,...,Ak}(R) untuk memilih subset atribut -&gt; daftar kolom di klausa SELECT (dengan DISTINCT untuk semantik himpunan).</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>sigma_p(R) = {t in R | p(t) = true}; pi_L(R) = proyeksi atribut L; |sigma_p(R)| &lt;= |R|.</p>
<h4>Rumus &amp; prosedur</h4><p>1) Evaluasi bagian terdalam (FROM / produk silang atau join). 2) Terapkan predikat seleksi sigma pada WHERE. 3) Terapkan proyeksi pi pada kolom di SELECT.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Diketahui R(id, divisi, gaji) berisi 100 baris dengan 25 baris berdivisi 'IT'. Ekspresi pi_{id, gaji}(sigma_{divisi='IT'}(R)) menghasilkan 25 baris dan 2 kolom. Latihan: Jika tabel A (50 baris, 3 kolom) dan B (20 baris, 4 kolom) diproyeksikan 2 kolom setelah seleksi yang meloloskan 10% baris A x B, berapa baris dan kolom hasil? Jawaban: |A x B| = 50 x 20 = 1.000 baris; 10% lolos = 100 baris dan 2 kolom.</p>
<h4>Batas Cakupan</h4><p>Membahas aljabar relasional untuk kueri baca; aljabar relasional untuk modifikasi data tidak dibahas.</p>
<h4>Keterkaitan</h4><p>Menghubungkan teori himpunan Bab 1A ke urutan eksekusi SQL Bab 1C dan operasi himpunan Bab 9.</p>
<h4>Kesalahan umum</h4><p>Mengira operator SELECT dalam SQL setara dengan seleksi sigma padahal SELECT adalah proyeksi pi, sedangkan seleksi sigma adalah WHERE.</p>
<p><strong>Sumber:</strong> Silberschatz, Korth &amp; Sudarshan (2020), Database System Concepts (7th ed.), Bab 2: Relational Algebra</p>
</details>
<details>
<summary><h3>C. Urutan Eksekusi Logis vs Urutan Penulisan Sintaksis SELECT (ISO/IEC 9075)</h3></summary>
<p><strong>Catatan:</strong> Fokus pada perbedaan urutan penulisan SQL (SELECT...FROM...WHERE) dengan urutan evaluasi logis mesin database.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu melacak urutan evaluasi logis kueri SQL untuk mendiagnosis error alias kolom pada klausa WHERE atau HAVING.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Urutan penulisan sintaksis: SELECT -&gt; FROM/JOIN -&gt; WHERE -&gt; GROUP BY -&gt; HAVING -&gt; WINDOW -&gt; ORDER BY -&gt; LIMIT/FETCH.</li>
<li>Urutan evaluasi logis ISO/IEC 9075: (1) FROM &amp; JOIN, (2) WHERE, (3) GROUP BY, (4) HAVING, (5) WINDOW, (6) SELECT, (7) DISTINCT, (8) UNION/INTERSECT/EXCEPT, (9) ORDER BY, (10) OFFSET/LIMIT.</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Logical Query Processing Order (ISO/IEC 9075); Scope Alias = visibilitas nama alias kolom hanya pada tahap setelah SELECT.</p>
<h4>Rumus &amp; prosedur</h4><p>1) Daftar seluruh klausa kueri. 2) Simulasikan aliran dataset mulai dari FROM/JOIN. 3) Periksa apakah ada alias SELECT yang dipakai di WHERE atau HAVING (kecuali ekstensi dialek tertentu seperti MySQL HAVING).</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Kueri 'SELECT harga * 1.1 AS total FROM produk WHERE total &gt; 100000' gagal di PostgreSQL karena WHERE dievaluasi pada langkah 2 sebelum alias 'total' dihitung pada langkah 6. Latihan: Jika tabel memiliki 1.000 baris, WHERE meloloskan 40%, GROUP BY membentuk 8 grup, dan HAVING meloloskan 5 grup, berapa baris yang masuk ke tahap SELECT? Jawaban: 5 baris (satu per grup yang lolos HAVING).</p>
<h4>Batas Cakupan</h4><p>Fokus pada urutan evaluasi logis standar; rencana eksekusi fisik (execution plan) dibahas di Buku 03.</p>
<h4>Keterkaitan</h4><p>Menjadi acuan utama saat mempelajari WHERE (Bab 2), GROUP BY/HAVING (Bab 5), dan Window Functions (Bab 13).</p>
<h4>Kesalahan umum</h4><p>Menulis alias ekspresi aritmetika di SELECT lalu memakainya langsung di klausa WHERE tanpa membungkusnya dalam CTE atau subquery.</p>
<p><strong>Sumber:</strong> ISO/IEC 9075 SQL Standard; PostgreSQL 17 Documentation: SELECT Command (postgresql.org/docs/current/sql-select.html)</p>
</details>
<details>
<summary><h3>D. Anatomi Klausa SELECT: Proyeksi Kolom, Ekspresi Aritmetika, dan Alias</h3></summary>
<p><strong>Catatan:</strong> Fokus pada pemilihan kolom eksplisit, perhitungan aritmetika baris, serta penamaan alias yang aman dan portabel.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu menulis proyeksi kolom eksplisit yang efisien, menghitung kolom turunan, dan menghindari bahaya SELECT *.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Bahaya SELECT * di aplikasi produksi: pemborosan I/O jaringan, kerusakan kontrak skema saat kolom baru ditambah, dan kegagalan index-only scan.</li>
<li>Penulisan ekspresi aritmetika (+, -, *, /, %) dan penggabungan string langsung di daftar SELECT.</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Projection List = daftar ekspresi pada klausa SELECT; Derived Column = kolom hasil perhitungan ekspresi tanpa mengubah data tersimpan.</p>
<h4>Rumus &amp; prosedur</h4><p>1) Sebutkan nama kolom secara eksplisit. 2) Beri alias deskriptif menggunakan snake_case (tanpa spasi agar tidak perlu tanda kutip ganda). 3) Pastikan pembagi pada ekspresi rasio tidak bernilai nol.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Dari harga_satuan = 25000, qty = 4, dan diskon = 0.10, ekspresi '(harga_satuan * qty) * (1 - diskon) AS subtotal' menghasilkan 25000 * 4 * 0.90 = 90000. Latihan: Jika tabel berisi 20 kolom (masing-masing rata-rata 50 byte) dan aplikasi hanya butuh 3 kolom (total 30 byte) untuk 10.000 baris, berapa penghematan payload? Jawaban: 10.000 x (1.000 - 30) = 9.700.000 byte (9,7 MB, hemat 97%).</p>
<h4>Batas Cakupan</h4><p>Fokus pada proyeksi kolom baca; pengubahan struktur tabel (ALTER/ADD COLUMN) dibahas di Buku 02.</p>
<h4>Keterkaitan</h4><p>Melanjutkan tahap proyeksi Bab 1B dan digunakan pada seluruh perhitungan skalar Bab 4.</p>
<h4>Kesalahan umum</h4><p>Menggunakan SELECT * pada kueri produksi yang dibaca oleh ORM atau API publik.</p>
<p><strong>Sumber:</strong> PostgreSQL Documentation: SELECT List; Markus Winand, SQL Performance Explained</p>
</details>
<details>
<summary><h3>E. Semantik DISTINCT, ALL, dan Penanganan Duplikat (Bag vs Set)</h3></summary>
<p><strong>Catatan:</strong> Fokus pada perbedaan model multiset (bag) SQL dengan himpunan murni (set) serta biaya deduplikasi menggunakan DISTINCT.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu memilih kapan DISTINCT atau DISTINCT ON diperlukan dan membedakannya dari kebutuhan memperbaiki kondisi JOIN yang bocor.</p>
<h4>Poin bahasan</h4>
<ul>
<li>SQL secara default menggunakan semantik multiset (ALL): baris duplikat dipertahankan kecuali diminta lain.</li>
<li>Mekanisme DISTINCT pada satu kolom maupun kombinasi multi-kolom (menghapus baris yang identik di seluruh kolom proyeksi).</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Multiset (Bag) = koleksi yang mengizinkan elemen berulang; DISTINCT = operator penghapus duplikat yang membutuhkan operasi sort atau hash aggregate.</p>
<h4>Rumus &amp; prosedur</h4><p>1) Cek apakah duplikat berasal dari data alami (mis. daftar kota unik pelanggan) atau dari kesalahan JOIN 1:N. 2) Jika alami, terapkan SELECT DISTINCT kolom. 3) Untuk mengambil baris terbaru per entitas di PostgreSQL, padukan DISTINCT ON (id) dengan ORDER BY id, tanggal DESC.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Tabel transaksi berisi 5.000 baris yang tersebar di 38 kota unik; SELECT DISTINCT kota mengembalikan 38 baris (reduksi 99,24%). Latihan: Jika tabel nilai (nama, mapel, skor) memiliki baris ('Ani','Mat',90), ('Ani','Fis',85), ('Budi','Mat',90), berapa baris hasil SELECT DISTINCT nama dan SELECT DISTINCT nama, skor? Jawaban: DISTINCT nama = 2 baris ('Ani','Budi'); DISTINCT nama, skor = 3 baris karena (Ani,90), (Ani,85), dan (Budi,90) berbeda.</p>
<h4>Batas Cakupan</h4><p>Fokus pada DISTINCT pada klausa SELECT; deduplikasi menggunakan Window Function ROW_NUMBER() dibahas di Bab 15C.</p>
<h4>Keterkaitan</h4><p>Menghubungkan konsep himpunan Bab 1A dengan agregasi COUNT(DISTINCT ...) pada Bab 5A.</p>
<h4>Kesalahan umum</h4><p>Menambahkan SELECT DISTINCT secara refleks untuk menutupi duplikasi akibat lupa menuliskan kondisi JOIN yang lengkap.</p>
<p><strong>Sumber:</strong> PostgreSQL Documentation: DISTINCT Clause; Silberschatz et al. (2020), Bab 3.3</p>
</details>
</details>
<details>
<summary><h2>Bab 2: Penyaringan Baris dengan WHERE dan Logika Tiga Nilai (Three-Valued Logic)</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas penyaringan baris pada level tupel menggunakan operator logika, penanganan nilai NULL dalam Three-Valued Logic (3VL), pencocokan rentang dan pola teks, serta prinsip sargability.</p>
<details>
<summary><h3>A. Operator Perbandingan, Prioritas Logika (AND, OR, NOT), dan Kurung Eksplisit</h3></summary>
<p><strong>Catatan:</strong> Fokus pada presedensi operator logika SQL agar predikat penyaringan majemuk tidak menghasilkan baris keliru.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu menyusun ekspresi kondisi majemuk pada klausa WHERE dengan urutan prioritas operator yang tepat.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Operator perbandingan standar (=, &lt;&gt; atau !=, &lt;, &lt;=, &gt;, &gt;=) dan perbedaannya antar-tipe data.</li>
<li>Hirarki presedensi standar SQL: tanda kurung () -&gt; NOT -&gt; AND -&gt; OR.</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Operator Precedence: NOT &gt; AND &gt; OR; Hukum De Morgan: NOT (A AND B) &lt;=&gt; (NOT A) OR (NOT B).</p>
<h4>Rumus &amp; prosedur</h4><p>1) Identifikasi kondisi wajib dan kondisi alternatif. 2) Kelompokkan seluruh kondisi OR di dalam tanda kurung (). 3) Uji ekspresi pada kasus batas (boundary values).</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Terdapat 100 produk: 20 produk elektronik berharga &gt; 1jt, 30 produk pakaian berharga &gt; 1jt, dan 10 pakaian &lt;= 1jt. Kueri 'WHERE kategori = 'Elektronik' OR kategori = 'Pakaian' AND harga &gt; 1000000' dievaluasi sebagai Elektronik OR (Pakaian AND harga &gt; 1jt), meloloskan 20 + 30 = 50 baris (termasuk elektronik murah jika ada). Dengan kurung '(Elektronik OR Pakaian) AND harga &gt; 1jt', hanya kondisi tepat yang lolos. Latihan: Evaluasi NOT (TRUE AND FALSE) OR FALSE. Jawaban: NOT (FALSE) OR FALSE = TRUE OR FALSE = TRUE.</p>
<h4>Batas Cakupan</h4><p>Fokus pada predikat boolean di WHERE; penyaringan grup di HAVING dibahas di Bab 5D.</p>
<h4>Keterkaitan</h4><p>Menjadi dasar seluruh filter baris sebelum masuk ke penggabungan tabel Bab 7 dan 8.</p>
<p><strong>Sumber:</strong> ISO/IEC 9075 Boolean Expressions; MySQL 8.4 Reference Manual: Operator Precedence</p>
</details>
<details>
<summary><h3>B. Logika Tiga Nilai (TRUE, FALSE, UNKNOWN) pada NULL dan Uji IS [NOT] NULL</h3></summary>
<p><strong>Catatan:</strong> Fokus pada aturan Three-Valued Logic (3VL) saat nilai NULL terlibat dalam perbandingan SQL.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu memprediksi hasil evaluasi ekspresi logika yang mengandung NULL dan menggunakan IS NULL serta IS DISTINCT FROM dengan benar.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Makna NULL sebagai nilai tidak diketahui/tidak ada (bukan nol dan bukan string kosong ''), serta fakta bahwa NULL = NULL menghasilkan UNKNOWN.</li>
<li>Tabel kebenaran 3VL untuk AND, OR, dan NOT (mis. TRUE OR UNKNOWN = TRUE, tetapi TRUE AND UNKNOWN = UNKNOWN, NOT UNKNOWN = UNKNOWN).</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Three-Valued Logic (3VL) in {TRUE, FALSE, UNKNOWN}; WHERE meloloskan iff eval(P) = TRUE.</p>
<h4>Rumus &amp; prosedur</h4><p>1) Jangan pernah menulis kolom = NULL atau kolom &lt;&gt; NULL. 2) Gunakan kolom IS NULL / kolom IS NOT NULL untuk menguji ketiadaan nilai. 3) Gunakan kolom1 IS DISTINCT FROM kolom2 bila membandingkan dua kolom yang mungkin sama-sama NULL.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Dari 1.000 pelanggan, 700 berstatus 'AKTIF', 200 'NONAKTIF', dan 100 bernilai NULL. Kueri 'WHERE status &lt;&gt; 'AKTIF'' hanya mengembalikan 200 baris ('NONAKTIF') karena 100 baris NULL menghasilkan UNKNOWN dan dibuang. Untuk menyertakan NULL, tulis 'WHERE status &lt;&gt; 'AKTIF' OR status IS NULL' (hasil 300 baris). Latihan: Hitung nilai dari (FALSE AND UNKNOWN) OR (TRUE AND UNKNOWN). Jawaban: FALSE OR UNKNOWN = UNKNOWN.</p>
<h4>Batas Cakupan</h4><p>Fokus pada 3VL di klausa WHERE; pengaruh NULL pada fungsi agregat dan JOIN dibahas di Bab 5A dan 16A.</p>
<h4>Keterkaitan</h4><p>Merupakan prasyarat krusial sebelum membahas jebakan NOT IN pada Bab 2C dan 11C.</p>
<h4>Kesalahan umum</h4><p>Menulis WHERE diskon != 10 dengan anggapan baris berdiskon NULL (belum diisi) akan ikut tampil.</p>
<p><strong>Sumber:</strong> PostgreSQL Documentation: Comparison Functions &amp; IS DISTINCT FROM; C. J. Date, SQL and Relational Theory</p>
</details>
<details>
<summary><h3>C. Rentang dan Himpunan: BETWEEN, IN, serta Jebakan NOT IN terhadap NULL</h3></summary>
<p><strong>Catatan:</strong> Fokus pada penulisan filter rentang dan daftar nilai yang ringkas serta pencegahan bug senyap akibat NULL di dalam NOT IN.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu memilih BETWEEN atau operator &gt;=/&lt; secara tepat dan menghindari kegagalan total akibat NULL pada klausa NOT IN.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Semantik inklusif BETWEEN a AND b (setara a &lt;= x AND x &lt;= b) dan risikonya pada kolom bertipe TIMESTAMP.</li>
<li>Penggunaan IN (v1, v2, ...) sebagai singkatan dari rangkaian OR yang setara.</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>x BETWEEN a AND b &lt;=&gt; (x &gt;= a) AND (x &lt;= b); x NOT IN (S) &lt;=&gt; forall y in S: (x &lt;&gt; y).</p>
<h4>Rumus &amp; prosedur</h4><p>1) Untuk kolom tanggal/waktu bertipe TIMESTAMP, ganti BETWEEN dengan x &gt;= awal AND x &lt; hari_berikutnya. 2) Untuk daftar statis kecil, gunakan IN. 3) Jika daftar berasal dari subquery atau berpotensi mengandung NULL, hindari NOT IN dan gunakan NOT EXISTS (Bab 11C).</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Ekspresi 5 NOT IN (1, 2, NULL) dievaluasi menjadi (5&lt;&gt;1) AND (5&lt;&gt;2) AND (5&lt;&gt;NULL) = TRUE AND TRUE AND UNKNOWN = UNKNOWN, sehingga kueri mengembalikan 0 baris dari 10.000 data. Latihan: Tabel transaksi memiliki data pukul '2026-05-01 23:59:59.500'. Apakah lolos filter 'BETWEEN 2026-05-01 00:00:00 AND 2026-05-01 23:59:59'? Jawaban: Tidak lolos karena 23:59:59.500 &gt; 23:59:59; gunakan &gt;= '2026-05-01' AND &lt; '2026-05-02'.</p>
<h4>Batas Cakupan</h4><p>Fokus pada operator BETWEEN dan IN/NOT IN pada daftar nilai atau subquery sederhana; perbandingan lengkap NOT EXISTS dibahas di Bab 11C.</p>
<h4>Keterkaitan</h4><p>Mengaplikasikan logika 3VL Bab 2B secara langsung ke predikat himpunan dan rentang waktu Bab 16C.</p>
<h4>Kesalahan umum</h4><p>Memakai BETWEEN '2026-01-01' AND '2026-01-31' pada kolom TIMESTAMP sehingga seluruh transaksi tanggal 31 Januari di atas pukul 00:00:00 terlewat.</p>
<p><strong>Sumber:</strong> MySQL 8.4 Reference Manual: Comparison Operators; PostgreSQL Documentation: Row and Array Comparisons</p>
</details>
<details>
<summary><h3>D. Pencocokan Pola String: LIKE, ILIKE, Wildcard, dan Pola Reguler Ringkas</h3></summary>
<p><strong>Catatan:</strong> Fokus pada teknik penyaringan teks menggunakan wildcard SQL standar serta konsekuensi performanya.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu menulis pola pencarian teks dengan LIKE, menangani karakter escape, dan memahami perbedaan perilaku case-sensitivity.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Wildcard standar LIKE: '%' (nol atau lebih karakter) dan '_' (tepat satu karakter), serta klausa ESCAPE untuk mencari karakter literal '%' atau '_'.</li>
<li>Perbedaan LIKE (case-sensitive di PostgreSQL/SQLite, tergantung collation di MySQL) dengan ILIKE (ekstensi PostgreSQL case-insensitive).</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>LIKE 'prefix%' (pencarian awalan); LIKE '%substr%' (pencarian substring); ESCAPE '\' untuk karakter literal.</p>
<h4>Rumus &amp; prosedur</h4><p>1) Gunakan pola awalan 'kata%' jika hanya mencocokkan awal string. 2) Gunakan ESCAPE '\' saat mencari tanda persen literal seperti '10\%'. 3) Untuk pencarian teks panjang dan ranking relevansi, gunakan mesin full-text (Buku 11), bukan LIKE '%...%'.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Pola 'INV_2026%' cocok dengan 'INV-2026-01' dan 'INV/2026A', tetapi tidak cocok dengan 'INV2026' karena '_' mewajibkan tepat 1 karakter. Latihan: Tulis pola LIKE untuk mencari kode promo yang mengandung teks literal '50%' di akhir string menggunakan escape '!'. Jawaban: LIKE '%50!%' ESCAPE '!'.</p>
<h4>Batas Cakupan</h4><p>Fokus pada pencocokan pola string di SQL dasar; pencarian full-text skala besar dibahas di rumpun NoSQL (Buku 11).</p>
<h4>Keterkaitan</h4><p>Berhubungan dengan pembahasan Collation Bab 16D dan Sargability Bab 2E.</p>
<h4>Kesalahan umum</h4><p>Menggunakan WHERE LOWER(email) LIKE '%@gmail.com' pada tabel jutaan baris tanpa memahami hilangnya kemampuan memakai indeks awalan.</p>
<p><strong>Sumber:</strong> PostgreSQL Documentation: Pattern Matching (LIKE, SIMILAR TO, POSIX Regular Expressions)</p>
</details>
<details>
<summary><h3>E. Prinsip Sargability pada Klausa WHERE (Menghindari Fungsi pada Kolom)</h3></summary>
<p><strong>Catatan:</strong> Fokus pada kaidah penulisan predikat WHERE yang ramah indeks (Search ARGument-able) dari sisi sintaksis kueri SQL.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu menulis ulang predikat WHERE non-sargable yang membungkus kolom dengan fungsi menjadi bentuk sargable yang setara secara matematis.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Definisi Sargable (Search Argument-able): predikat di mana kolom berdiri sendiri di satu sisi operator perbandingan tanpa dibungkus fungsi atau operasi aritmetika.</li>
<li>Pola non-sargable umum: YEAR(tgl) = 2026, LOWER(kode) = 'abc', atau harga * 1.1 &gt; 100000.</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Sargable Predicate: kolom &lt;op&gt; konstanta; Non-Sargable: f(kolom) &lt;op&gt; konstanta.</p>
<h4>Rumus &amp; prosedur</h4><p>1) Periksa sisi kiri operator di WHERE: pastikan tidak ada fungsi pembungkus kolom. 2) Pindahkan operasi aritmetika ke sisi konstanta (mis. harga &gt; 100000 / 1.1). 3) Ubah YEAR(tgl) = 2026 menjadi tgl &gt;= '2026-01-01' AND tgl &lt; '2027-01-01'.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Pada tabel berisi 10.000.000 baris transaksi, kueri 'WHERE EXTRACT(YEAR FROM created_at) = 2026' memaksa pemindaian seluruh 10 juta baris, sedangkan 'WHERE created_at &gt;= '2026-01-01' AND created_at &lt; '2027-01-01'' hanya memindai rentang 2026 (mis. 850.000 baris, reduksi 91,5%). Latihan: Ubah 'WHERE gaji + 500000 &gt;= 10000000' menjadi bentuk sargable. Jawaban: WHERE gaji &gt;= 9500000.</p>
<h4>Batas Cakupan</h4><p>Membahas aturan penulisan predikat sargable dari sisi SQL SELECT; struktur internal B-Tree dan EXPLAIN dibahas di Buku 03.</p>
<h4>Keterkaitan</h4><p>Melengkapi teknik filter Bab 2A–2D dan menjadi kaidah penulisan kueri produksi di Bab 17B.</p>
<h4>Kesalahan umum</h4><p>Membungkus kolom tanggal dengan DATE(created_at) = '2026-12-17' demi kepraktisan penulisan.</p>
<p><strong>Sumber:</strong> Markus Winand, SQL Performance Explained: The Where Clause; PostgreSQL Documentation</p>
</details>
</details>
<details>
<summary><h2>Bab 3: Pengurutan (ORDER BY), Paginasi (LIMIT/OFFSET), dan Keyset Pagination</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas pengendalian urutan keluaran kueri SQL, posisi nilai NULL saat pengurutan, pembatasan baris standar, serta perbandingan biaya paginasi OFFSET dengan Keyset Pagination.</p>
<details>
<summary><h3>A. Pengurutan Tunggal, Multi-Kolom (ASC/DESC), dan Posisi NULLS FIRST/LAST</h3></summary>
<p><strong>Catatan:</strong> Fokus pada pengurutan hasil kueri secara deterministik pada satu atau beberapa kolom sekaligus.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu mengurutkan hasil kueri dengan kombinasi arah ASC/DESC yang berbeda dan mengendalikan posisi nilai NULL lintas dialek SQL.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Arah pengurutan ASC (menaik, default) dan DESC (menurun) serta evaluasi berjenjang dari kiri ke kanan pada multi-kolom.</li>
<li>Perbedaan perilaku default posisi NULL antar-RDBMS: PostgreSQL &amp; Oracle menempatkan NULL terbesar (akhir saat ASC, awal saat DESC), sedangkan MySQL &amp; SQL Server menempatkan NULL terkecil.</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>ORDER BY k1 [ASC|DESC] [NULLS FIRST|LAST], k2 [ASC|DESC]; Urutan leksikografis berjenjang.</p>
<h4>Rumus &amp; prosedur</h4><p>1) Tentukan kolom pengurutan utama dan tie-breaker unik (mis. id) agar hasil selalu deterministik. 2) Nyatakan NULLS LAST secara eksplisit bila tidak ingin baris bernilai kosong tampil paling atas saat DESC.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Pengurutan skor ujian tertinggi: 'ORDER BY nilai DESC NULLS LAST, id ASC'. Jika ada 5 siswa dengan nilai [95, NULL, 95, 80, NULL] dan id [1..5], urutan hasilnya adalah (id=1, 95), (id=3, 95), (id=4, 80), (id=2, NULL), (id=5, NULL). Latihan: Tulis ekspresi portabel MySQL untuk meniru 'ORDER BY tanggal_bayar DESC NULLS LAST'. Jawaban: ORDER BY (tanggal_bayar IS NULL) ASC, tanggal_bayar DESC.</p>
<h4>Batas Cakupan</h4><p>Fokus pada klausa ORDER BY pada hasil akhir SELECT; pengurutan di dalam partisi Window Function dibahas di Bab 13B.</p>
<h4>Keterkaitan</h4><p>Menjadi syarat mutlak bagi paginasi yang konsisten pada Bab 3B–3D.</p>
<p><strong>Sumber:</strong> ISO/IEC 9075 ORDER BY Clause; PostgreSQL Documentation: Sorting Rows</p>
</details>
<details>
<summary><h3>B. Pembatasan Baris Standar SQL (FETCH FIRST ... ROWS ONLY) vs LIMIT</h3></summary>
<p><strong>Catatan:</strong> Fokus pada variasi sintaksis pembatasan jumlah baris keluaran antara standar ISO SQL dan dialek populer.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu memilih sintaksis pembatasan baris yang tepat sesuai RDBMS target (PostgreSQL, MySQL, SQL Server, Oracle).</p>
<h4>Poin bahasan</h4>
<ul>
<li>Sintaksis standar SQL:2008+: OFFSET m ROWS FETCH FIRST n ROWS ONLY (didukung PostgreSQL, Oracle 12c+, SQL Server 2012+).</li>
<li>Sintaksis populer non-standar: LIMIT n OFFSET m (PostgreSQL, MySQL, SQLite) dan SELECT TOP n (SQL Server).</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>OFFSET m ROWS FETCH NEXT n ROWS ONLY &lt;=&gt; LIMIT n OFFSET m.</p>
<h4>Rumus &amp; prosedur</h4><p>1) Selalu pasangkan pembatasan baris dengan ORDER BY deterministik. 2) Gunakan FETCH FIRST n ROWS ONLY untuk portabilitas standar modern atau LIMIT n untuk MySQL/SQLite.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Mengambil halaman ke-3 dengan ukuran 20 baris per halaman memerlukan offset m = (3 - 1) x 20 = 40 baris, sehingga sintaksnya 'OFFSET 40 ROWS FETCH NEXT 20 ROWS ONLY'. Latihan: Berapa nilai LIMIT dan OFFSET untuk halaman ke-12 dengan 25 baris/halaman? Jawaban: LIMIT 25 OFFSET (12 - 1) x 25 = 275.</p>
<h4>Batas Cakupan</h4><p>Fokus pada sintaksis pembatasan baris di akhir SELECT; pembatasan baris per grup dibahas di Bab 11E dan 13C.</p>
<h4>Keterkaitan</h4><p>Menjadi dasar analisis performa paginasi pada Bab 3C.</p>
<h4>Kesalahan umum</h4><p>Menggunakan OFFSET tanpa tie-breaker unik pada ORDER BY sehingga satu baris muncul di halaman 1 sekaligus hilang atau muncul lagi di halaman 2.</p>
<p><strong>Sumber:</strong> ISO/IEC 9075:2008 Result Offset and Fetch First Clauses; PostgreSQL Documentation: LIMIT and OFFSET</p>
</details>
<details>
<summary><h3>C. Analisis Biaya OFFSET Besar dan Solusi Keyset (Cursor) Pagination</h3></summary>
<p><strong>Catatan:</strong> Fokus pada kompleksitas pemindaian O(offset + limit) pada paginasi berbasis halaman dan cara mengatasinya dengan Keyset Pagination.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu mengidentifikasi penurunan performa pada OFFSET besar dan mengimplementasikan Keyset Pagination dengan tuple comparison.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Mekanisme internal OFFSET m LIMIT n: database tetap harus memindai/mengurutkan (m + n) baris lalu membuang m baris pertama.</li>
<li>Masalah Data Drift: baris baru yang disisipkan saat pengguna menggulir halaman menggeser posisi OFFSET dan menyebabkan duplikasi tampilan.</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Biaya OFFSET = O(m + n); Biaya Keyset Seek = O(log N + n) dengan kondisi tuple (a, b) &lt; (x, y) &lt;=&gt; a &lt; x OR (a = x AND b &lt; y).</p>
<h4>Rumus &amp; prosedur</h4><p>1) Tentukan kunci pengurutan unik (mis. created_at, id). 2) Pada halaman pertama ambil LIMIT n tanpa filter cursor. 3) Simpan nilai (created_at, id) dari baris terakhir. 4) Halaman berikutnya kirim predikat WHERE (created_at, id) &lt; (:last_ts, :last_id).</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Pada 1.000.000 baris dengan ukuran halaman 20, membuka halaman ke-10.000 (OFFSET 199.980) memaksa database membaca 199.980 + 20 = 200.000 baris (membuang 199.980 baris), sedangkan Keyset Pagination langsung melompat ke posisi kunci dan hanya membaca 20 baris (reduksi baris dibaca 99,99%). Latihan: Jabarkan ekspresi tuple (tgl, id) &gt; ('2026-12-01', 500) tanpa sintaks row-value. Jawaban: tgl &gt; '2026-12-01' OR (tgl = '2026-12-01' AND id &gt; 500).</p>
<h4>Batas Cakupan</h4><p>Fokus pada pola penulisan kueri Keyset Pagination; pembuatan composite index pendukung dibahas di Buku 03.</p>
<h4>Keterkaitan</h4><p>Menggunakan operator perbandingan Bab 2A dan menjadi standar API feed/scroll aplikasi pada Bab 18.</p>
<h4>Kesalahan umum</h4><p>Memakai Keyset hanya pada kolom timestamp non-unik (tanpa tie-breaker id), yang menyebabkan baris dengan timestamp kembar terlewati.</p>
<p><strong>Sumber:</strong> Markus Winand, Use The Index, Luke: No Offset / Keyset Pagination; PostgreSQL Row Constructor Comparison</p>
</details>
<details>
<summary><h3>D. Pengambilan Top-N Deterministik dan Penanganan Seri (WITH TIES)</h3></summary>
<p><strong>Catatan:</strong> Fokus pada pengambilan N peringkat teratas ketika terdapat nilai seri (tie) pada kolom pengurutan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu memilih antara pemotongan kaku (ROWS ONLY) dan penyertaan nilai seri (WITH TIES) sesuai kebutuhan analisis.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Perbedaan FETCH FIRST n ROWS ONLY (tepat maksimal n baris) dengan FETCH FIRST n ROWS WITH TIES (menyertakan seluruh baris di posisi ke-n yang nilainya sama).</li>
<li>Dukungan WITH TIES pada PostgreSQL 13+, Oracle, dan SQL Server (TOP n WITH TIES).</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>WITH TIES = inklusi seluruh baris t dengan nilai ORDER BY sama dengan baris ke-n.</p>
<h4>Rumus &amp; prosedur</h4><p>1) Tentukan apakah aturan bisnis mengizinkan jumlah baris &gt; N jika ada nilai sama di peringkat ke-N. 2) Jika ya, gunakan FETCH FIRST N ROWS WITH TIES ORDER BY skor DESC. 3) Jika tidak, tambahkan kolom unik sebagai tie-breaker kedua.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Lima produk memiliki total terjual [500, 420, 350, 350, 200]. Kueri 'ORDER BY terjual DESC FETCH FIRST 3 ROWS ONLY' mengembalikan 3 baris ([500, 420, 350]), sedangkan 'WITH TIES' mengembalikan 4 baris ([500, 420, 350, 350]). Latihan: Jika ada 6 pelamar dengan skor [90, 90, 88, 85, 85, 80] dan diambil 4 besar WITH TIES, berapa baris yang keluar? Jawaban: 5 baris (skor 90, 90, 88, 85, 85).</p>
<h4>Batas Cakupan</h4><p>Fokus pada Top-N global pada satu tabel hasil; Top-N per grup dibahas di Bab 11E dan 13C.</p>
<h4>Keterkaitan</h4><p>Menghubungkan klausa ORDER BY Bab 3A dengan fungsi peringkat Window Function Bab 13C.</p>
<h4>Kesalahan umum</h4><p>Menggunakan WITH TIES tetapi menyertakan kolom id unik di dalam ORDER BY, sehingga seri tidak pernah terjadi dan WITH TIES menjadi tidak berguna.</p>
<p><strong>Sumber:</strong> PostgreSQL 13+ Documentation: FETCH FIRST WITH TIES; ISO/IEC 9075</p>
</details>
<details>
<summary><h3>E. Pengaruh Urutan Proyeksi dan Eksekusi terhadap Alias di ORDER BY</h3></summary>
<p><strong>Catatan:</strong> Fokus pada aturan referensi alias kolom, posisi ordinal, dan konflik penamaan di klausa ORDER BY.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu menghindari ambiguitas referensi kolom vs alias di ORDER BY, terutama saat dikombinasikan dengan DISTINCT dan UNION.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Mengapa ORDER BY dapat mengakses alias kolom SELECT (karena dievaluasi sesudah SELECT), namun ekspresi kompleks tetap harus berhati-hati bila nama alias sama dengan nama kolom asli tabel.</li>
<li>Bahaya menggunakan nomor posisi kolom (ORDER BY 1, 2) karena rapuh ketika daftar kolom SELECT diubah.</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Ambiguity Resolution: jika nama X muncul di tabel asal dan sebagai alias di SELECT, ORDER BY X merujuk alias (pada standar SQL) atau menimbulkan error jika ada di dalam ekspresi.</p>
<h4>Rumus &amp; prosedur</h4><p>1) Hindari menamai alias sama persis dengan nama kolom sumber jika keduanya berbeda nilai. 2) Hindari ORDER BY 1, 2 di kode produksi; selalu tulis nama kolom/alias eksplisit. 3) Untuk SELECT DISTINCT, sertakan seluruh kolom pengurutan di daftar SELECT.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Kueri 'SELECT DISTINCT kota FROM pelanggan ORDER BY nama' gagal di SQL standar karena setelah DISTINCT menghilangkan duplikat kota, tidak ada satu nilai 'nama' tunggal per kota. Latihan: Jika tabel punya kolom 'harga' = 10000 dan kita menulis 'SELECT harga * 0.9 AS harga FROM item ORDER BY harga DESC', nilai mana yang dipakai mengurutkan? Jawaban: Di PostgreSQL/MySQL, 'ORDER BY harga' menggunakan alias (9000), tetapi ekspresi 'ORDER BY harga + 0' merujuk kolom asli tabel (10000)—sebaiknya ganti nama alias menjadi 'harga_diskon'.</p>
<h4>Batas Cakupan</h4><p>Fokus pada resolusi nama di ORDER BY; resolusi pada UNION dibahas di Bab 9E.</p>
<h4>Keterkaitan</h4><p>Menguatkan konsep urutan eksekusi logis Bab 1C dan DISTINCT Bab 1E.</p>
<h4>Kesalahan umum</h4><p>Menggunakan angka posisi ordinal seperti ORDER BY 3 di kueri laporan yang sering ditambah kolom baru di tengah daftar SELECT.</p>
<p><strong>Sumber:</strong> PostgreSQL Documentation: Sorting Rows &amp; SELECT Distinct Order By Rules</p>
</details>
</details>
<details>
<summary><h2>Bab 4: Fungsi Skalar, Ekspresi Kondisional (CASE), dan Tipe Data dalam Kueri</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas manipulasi nilai pada tingkat baris di dalam kueri SELECT menggunakan CASE WHEN, COALESCE, fungsi teks, numerik, tanggal/waktu, konversi tipe, dan penghindaran error aritmetika.</p>
<details>
<summary><h3>A. Ekspresi Kondisional CASE WHEN (Simple vs Searched) dan COALESCE/NULLIF</h3></summary>
<p><strong>Catatan:</strong> Fokus pada percabangan logika di dalam ekspresi SQL dan penanganan nilai fallback terhadap NULL.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu menulis ekspresi CASE WHEN yang berurutan tepat serta memakai COALESCE dan NULLIF secara ringkas.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Perbedaan Simple CASE (CASE col WHEN val1 THEN ...) vs Searched CASE (CASE WHEN cond1 THEN ...), dan fakta bahwa Simple CASE tidak bisa mencocokkan NULL (WHEN NULL selalu salah).</li>
<li>Evaluasi hubung-singkat (short-circuit) CASE WHEN dari atas ke bawah: urutan syarat rentang nilai sangat menentukan.</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>CASE WHEN p_1 THEN r_1 ... ELSE r_d END; COALESCE(x_1, ..., x_k) = x_i non-NULL pertama.</p>
<h4>Rumus &amp; prosedur</h4><p>1) Untuk membandingkan NULL atau rentang pertidaksamaan, wajib pakai Searched CASE. 2) Susun cabang kondisi dari paling spesifik/ekstrem ke paling umum. 3) Selalu sertakan klausa ELSE agar tidak diam-diam menghasilkan NULL.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Pengelompokan nilai (skor = 85): jika menulis 'WHEN skor &gt;= 60 THEN C WHEN skor &gt;= 80 THEN A', nilai 85 salah masuk ke 'C' karena berhenti di syarat pertama. Urutan benar: 'WHEN skor &gt;= 80 THEN A WHEN skor &gt;= 60 THEN C ELSE D'. Latihan: Hitung hasil COALESCE(NULLIF(0, 0), 100, 200). Jawaban: NULLIF(0, 0) = NULL, sehingga COALESCE mengembalikan 100.</p>
<h4>Batas Cakupan</h4><p>Membahas ekspresi kondisional skalar di SELECT/WHERE; penggunaannya dalam agregasi kondisional dibahas di Bab 5E.</p>
<h4>Keterkaitan</h4><p>Menjadi dasar penanganan NULL lanjutan pada Bab 4F dan Bab 16A.</p>
<p><strong>Sumber:</strong> PostgreSQL Documentation: Conditional Expressions (CASE, COALESCE, NULLIF)</p>
</details>
<details>
<summary><h3>B. Fungsi String: Pemotongan (SUBSTRING, TRIM), Penggabungan, dan Panjang Teks</h3></summary>
<p><strong>Catatan:</strong> Fokus pada fungsi manipulasi karakter standar SQL untuk pembersihan dan pemformatan teks di kueri.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu membersihkan spasi tepi, mengekstrak kode terstruktur, dan menggabungkan kolom teks secara aman terhadap NULL.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Penggabungan string: operator standar || (PostgreSQL/SQLite/Oracle) vs CONCAT() (MySQL/SQL Server/PostgreSQL); perilaku berbeda saat salah satu argumen bernilai NULL.</li>
<li>Pemangkasan dan ekstraksi: TRIM([LEADING|TRAILING|BOTH] FROM s), SUBSTRING(s FROM pos FOR len), LEFT/RIGHT, dan LENGTH/CHAR_LENGTH.</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>s1 || NULL -&gt; NULL (standar SQL); CONCAT(s1, NULL) -&gt; s1 (di PostgreSQL/MySQL); Indeks SUBSTRING SQL berbasis 1 (1-based).</p>
<h4>Rumus &amp; prosedur</h4><p>1) Gunakan CONCAT() atau COALESCE(col, '') saat menggabungkan kolom opsional seperti nama_tengah agar seluruh nama tidak hilang menjadi NULL. 2) Ingat bahwa indeks awal SUBSTRING di SQL adalah 1, bukan 0.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Kode faktur 'INV-2026-00421' memiliki panjang 14 karakter. Ekspresi SUBSTRING('INV-2026-00421' FROM 5 FOR 4) mengambil mulai karakter ke-5 sepanjang 4 karakter -&gt; '2026'. Latihan: Jika nama_depan = 'Budi', nama_tengah = NULL, nama_belakang = 'Santoso', bandingkan hasil (nama_depan || ' ' || nama_tengah || ' ' || nama_belakang) dengan CONCAT_WS(' ', nama_depan, nama_tengah, nama_belakang). Jawaban: Operator || menghasilkan NULL; CONCAT_WS(' ', ...) mengabaikan NULL dan menghasilkan 'Budi Santoso'.</p>
<h4>Batas Cakupan</h4><p>Fokus pada manipulasi string pada hasil kueri; pencocokan pola teks dibahas di Bab 2D.</p>
<h4>Keterkaitan</h4><p>Digunakan bersama konversi tipe Bab 4E saat memformat ID atau nomor dokumen di laporan.</p>
<h4>Kesalahan umum</h4><p>Menganggap indeks SUBSTRING dimulai dari 0 seperti Python/JavaScript, sehingga karakter pertama ikut terpotong atau bergeser.</p>
<p><strong>Sumber:</strong> ISO/IEC 9075 String Functions; PostgreSQL Documentation: String Functions and Operators</p>
</details>
<details>
<summary><h3>C. Fungsi Numerik, Pembulatan (ROUND, FLOOR, CEIL), dan Pembagian Integer</h3></summary>
<p><strong>Catatan:</strong> Fokus pada ketepatan perhitungan angka, perbedaan perilaku pembagian bilangan bulat antar-dialek, dan pembulatan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu mencegah pemotongan desimal (integer truncation) dan memilih fungsi pembulatan sesuai aturan finansial.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Integer Division Trap: di PostgreSQL, SQL Server, dan SQLite, 5 / 2 menghasilkan 2 (bukan 2.5), sedangkan di MySQL 5 / 2 menghasilkan 2.5000.</li>
<li>Fungsi pembulatan: ROUND(x, d) (half-away-from-zero pada NUMERIC vs round-half-to-even pada FLOAT IEEE 754), FLOOR(x), CEIL(x), TRUNC(x, d).</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Integer Division: floor(a/b) saat a, b bertipe INT; Pembagian desimal aman: (a * 1.0) / b atau CAST(a AS NUMERIC) / b.</p>
<h4>Rumus &amp; prosedur</h4><p>1) Selalu konversi minimal satu operan ke NUMERIC/DECIMAL sebelum membagi dua kolom bertipe INTEGER. 2) Gunakan tipe NUMERIC (bukan DOUBLE PRECISION) sebelum memanggil ROUND untuk angka mata uang.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Menghitung rasio konversi 45 pembelian dari 200 kunjungan: '45 / 200 * 100' di PostgreSQL menghasilkan 0 karena 45 / 200 = 0! Penulisan benar: 'ROUND((45::NUMERIC / 200) * 100, 2)' menghasilkan 22.50. Latihan: Hitung CEIL(-3.2) dan FLOOR(-3.2). Jawaban: CEIL(-3.2) = -3 (bilangan bulat terkecil &gt;= -3.2) dan FLOOR(-3.2) = -4 (bilangan bulat terbesar &lt;= -3.2).</p>
<h4>Batas Cakupan</h4><p>Fokus pada aritmetika baris SQL; presisi tipe data keuangan skala besar dibahas lebih dalam di Bab 16B.</p>
<h4>Keterkaitan</h4><p>Menjadi prasyarat perhitungan rasio pada Bab 4F dan agregasi rata-rata Bab 5A.</p>
<h4>Kesalahan umum</h4><p>Menulis COUNT(sukses) / COUNT(*) * 100 tanpa casting ke desimal sehingga persentase laporan selalu bernilai 0.</p>
<p><strong>Sumber:</strong> PostgreSQL Documentation: Mathematical Functions and Operators; IEEE 754 Floating-Point Rounding</p>
</details>
<details>
<summary><h3>D. Aritmetika Tanggal dan Waktu (DATE_TRUNC, EXTRACT, INTERVAL) dalam Laporan</h3></summary>
<p><strong>Catatan:</strong> Fokus pada pemotongan periode waktu, ekstraksi komponen kalender, dan perhitungan selisih waktu di SELECT.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu mengelompokkan transaksi ke bucket mingguan/bulanan dengan DATE_TRUNC dan menghitung durasi menggunakan INTERVAL.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Pemotongan granularitas waktu dengan DATE_TRUNC('month', tgl) / DATE_FORMAT untuk keperluan GROUP BY periode.</li>
<li>Ekstraksi bagian waktu: EXTRACT(YEAR/MONTH/DOW FROM tgl) dan perbedaan penomoran hari dalam minggu antar-RDBMS.</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>DATE_TRUNC('unit', ts) -&gt; awal periode unit; Selisih dua TIMESTAMP = INTERVAL; Selisih dua DATE di PostgreSQL = INTEGER (hari).</p>
<h4>Rumus &amp; prosedur</h4><p>1) Gunakan DATE_TRUNC('month', created_at) saat membuat ringkasan bulanan agar urutan kronologis lintas tahun tetap akurat. 2) Hindari EXTRACT di sisi kolom pada klausa WHERE (gunakan perbandingan rentang sargable dari Bab 2E).</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Transaksi terjadi pada '2026-08-19 14:35:20'. DATE_TRUNC('month', tgl) menghasilkan '2026-08-01 00:00:00', sedangkan EXTRACT(QUARTER FROM tgl) menghasilkan 3. Latihan: Hitung selisih hari antara '2026-03-01'::DATE dan '2026-02-26'::DATE (tahun 2026 bukan kabisat). Jawaban: 3 hari.</p>
<h4>Batas Cakupan</h4><p>Fokus pada fungsi tanggal/waktu di proyeksi SELECT dan GROUP BY; masalah zona waktu TIMESTAMPTZ dibahas di Bab 16C.</p>
<h4>Keterkaitan</h4><p>Banyak dipakai pada pengelompokan laporan Bab 5, ROLLUP Bab 6C, dan studi kasus Bab 18.</p>
<h4>Kesalahan umum</h4><p>Mengelompokkan laporan multi-tahun dengan GROUP BY EXTRACT(MONTH FROM tgl) tanpa menyertakan tahun, sehingga Januari 2025 tercampur dengan Januari 2026.</p>
<p><strong>Sumber:</strong> PostgreSQL Documentation: Date/Time Functions and Operators</p>
</details>
<details>
<summary><h3>E. Konversi Tipe Eksplisit (CAST / ::) dan Pencegahan Konversi Implisit</h3></summary>
<p><strong>Catatan:</strong> Fokus pada pengendalian tipe data melalui CAST standar agar hasil kueri portabel dan terhindar dari konversi otomatis yang merusak performa.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu menggunakan CAST(expr AS type) secara tepat dan mendeteksi bahaya implicit type conversion pada kondisi WHERE/JOIN.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Sintaksis standar ANSI CAST(x AS tipe) dan shorthand PostgreSQL x::tipe.</li>
<li>Bahaya Implicit Type Conversion: membandingkan kolom VARCHAR dengan angka (WHERE kode_pos = 12345) memaksa database mengonversi setiap baris kolom ke angka (menghilangkan sargability dan rawan error jika ada karakter huruf).</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>CAST(expr AS target_type); Implicit Coercion = konversi tipe otomatis oleh mesin saat dua operan berbeda tipe.</p>
<h4>Rumus &amp; prosedur</h4><p>1) Selalu samakan tipe literal atau parameter dengan tipe kolom tabel (mis. gunakan string '12345' untuk kolom VARCHAR). 2) Gunakan CAST eksplisit saat memformat angka atau tanggal untuk kebutuhan JOIN lintas tabel bertipe berbeda.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Kolom user_id di tabel A bertipe BIGINT dan di tabel B bertipe VARCHAR(20). Menulis 'ON a.user_id = b.user_id' memicu konversi implisit; pada 100.000 baris jika ada satu nilai 'USR-01' di tabel B, kueri gagal total dengan error konversi. Solusi aman: 'ON CAST(a.user_id AS VARCHAR) = b.user_id'. Latihan: Berapa panjang string hasil CAST(20261217 AS CHAR(6)) jika terjadi pemotongan atau error di SQL? Jawaban: Di PostgreSQL cast INTEGER ke CHAR(6) memicu error 'value too long for type character(6)' karena 8 digit melebihi kapasitas 6.</p>
<h4>Batas Cakupan</h4><p>Fokus pada konversi tipe di kueri baca; pemilihan tipe kolom saat mendesain skema dibahas di Buku 02 dan 05.</p>
<h4>Keterkaitan</h4><p>Menghubungkan prinsip sargability Bab 2E dengan syarat kompatibilitas tipe operasi himpunan Bab 9A.</p>
<h4>Kesalahan umum</h4><p>Membandingkan kolom string kode pelanggan dengan literal integer tanpa tanda kutip.</p>
<p><strong>Sumber:</strong> PostgreSQL Documentation: Type Conversion; MySQL 8.4 Type Conversion in Expression Evaluation</p>
</details>
<details>
<summary><h3>F. Ekspresi Terhitung dan Penghindaran Pembagian Nol (NULLIF) pada Rasio Bisnis</h3></summary>
<p><strong>Catatan:</strong> Fokus pada pola penulisan rumus rasio keuangan dan KPI di SELECT agar aman dari error division by zero dan nilai NULL.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu merancang rumus rasio bisnis (margin, pertumbuhan MoM, CTR) yang tidak pernah crash akibat penyebut nol.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Risiko Division by Zero saat menghitung KPI (mis. pendapatan / jumlah_klik atau (bulan_ini - bulan_lalu) / bulan_lalu) ketika periode awal atau segmen bernilai 0.</li>
<li>Pola standar SQL: pembilang / NULLIF(penyebut, 0) untuk mengubah penyebut 0 menjadi NULL sehingga hasil rasio menjadi NULL (bukan error runtime).</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Rasio Aman = pembilang / NULLIF(penyebut, 0); Pertumbuhan (%) = ((V_t - V_{t-1}) / NULLIF(V_{t-1}, 0)) * 100.</p>
<h4>Rumus &amp; prosedur</h4><p>1) Identifikasi seluruh operasi pembagian pada kueri laporan. 2) Bungkus penyebut dengan NULLIF(penyebut, 0). 3) Tentukan bersama pemangku kepentingan apakah hasil saat penyebut 0 ditampilkan sebagai NULL (tidak terdefinisi) atau 0 melalui COALESCE.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Klik iklan = 0 dan tayangan = 500 -&gt; CTR dengan 'klik::NUMERIC / NULLIF(tayangan, 0)' aman; jika tayangan = 0, '50 / NULLIF(0, 0)' menghasilkan NULL tanpa menghentikan seluruh laporan 10.000 kampanye. Latihan: Hitung persentase pertumbuhan jika penjualan bulan lalu = 0 dan bulan ini = 1.500.000 menggunakan rumus ((V_t - V_{t-1})::NUMERIC / NULLIF(V_{t-1}, 0)) * 100. Jawaban: NULL (karena pertumbuhan dari basis nol tidak terdefinisi secara persentase).</p>
<h4>Batas Cakupan</h4><p>Fokus pada keamanan aritmetika rasio tingkat baris/agregat; error overflow tipe besar dibahas di Bab 16E.</p>
<h4>Keterkaitan</h4><p>Menggabungkan CASE/NULLIF (Bab 4A) dan pembagian desimal (Bab 4C) untuk kebutuhan agregasi Bab 5 dan 18.</p>
<p><strong>Sumber:</strong> PostgreSQL Documentation: NULLIF; Kimball &amp; Ross, The Data Warehouse Toolkit (Ratio Metrics)</p>
</details>
</details>
<details>
<summary><h2>Bab 5: Agregasi Data dengan GROUP BY dan Penyaringan Grup HAVING</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas fungsi agregat SQL, mekanisme pengelompokan baris dengan GROUP BY, aturan dependensi fungsional, perbedaan WHERE vs HAVING, serta agregasi kondisional.</p>
<details>
<summary><h3>A. Fungsi Agregat Inti (COUNT, SUM, AVG, MIN, MAX) dan Perilaku NULL</h3></summary>
<p><strong>Catatan:</strong> Fokus pada perbedaan cara setiap fungsi agregat memperlakukan nilai NULL dan tabel kosong.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu menghitung ringkasan statistik dengan tepat termasuk membedakan COUNT(*) dengan COUNT(kolom).</p>
<h4>Poin bahasan</h4>
<ul>
<li>Perbedaan mendasar COUNT(*) (menghitung seluruh baris termasuk yang bernilai NULL) vs COUNT(kolom) (hanya menghitung nilai non-NULL) vs COUNT(DISTINCT kolom).</li>
<li>Perilaku SUM, AVG, MIN, MAX yang mengabaikan NULL: AVG(x) = SUM(x) / COUNT(x), BUKAN SUM(x) / COUNT(*).</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>AVG(x) = (sum x_i non-NULL) / COUNT(x); COUNT(*) &gt;= COUNT(x) &gt;= COUNT(DISTINCT x).</p>
<h4>Rumus &amp; prosedur</h4><p>1) Gunakan COUNT(*) untuk menghitung jumlah transaksi/entitas. 2) Gunakan COUNT(kolom) hanya jika ingin menghitung berapa baris yang kolomnya terisi. 3) Bungkus AVG(COALESCE(x, 0)) hanya jika NULL memang bermakna nilai nol (mis. komisi kosong = 0).</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Tabel gaji punya 4 baris: [5.000.000, 7.000.000, 9.000.000, NULL]. COUNT(*) = 4, COUNT(gaji) = 3, SUM(gaji) = 21.000.000, dan AVG(gaji) = 21.000.000 / 3 = 7.000.000 (bukan 21jt/4 = 5.250.000). Latihan: Jika ada 5 baris dengan skor [10, 20, NULL, 10, NULL], hitung COUNT(*), COUNT(skor), COUNT(DISTINCT skor), dan AVG(COALESCE(skor, 0)). Jawaban: COUNT(*)=5, COUNT(skor)=3, COUNT(DISTINCT skor)=2, AVG(COALESCE(skor,0)) = 40/5 = 8.</p>
<h4>Batas Cakupan</h4><p>Fokus pada agregat standar SQL; agregat sebagai Window Function dibahas di Bab 13.</p>
<h4>Keterkaitan</h4><p>Menjadi komponen dasar seluruh pengelompokan GROUP BY (Bab 5B–5E) dan audit kontrol Bab 19B.</p>
<h4>Kesalahan umum</h4><p>Menulis AVG(diskon) tanpa sadar bahwa 80% baris bernilai NULL, sehingga rata-rata diskon hanya dihitung dari 20% transaksi yang mendapat diskon.</p>
<p><strong>Sumber:</strong> ISO/IEC 9075 Set Functions; PostgreSQL Documentation: Aggregate Functions</p>
</details>
<details>
<summary><h3>B. Mekanisme Pengelompokan GROUP BY Satu Kolom dan Multi-Kolom</h3></summary>
<p><strong>Catatan:</strong> Fokus pada cara GROUP BY melipat himpunan baris menjadi satu baris ringkasan per kombinasi kunci unik.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu merancang pengelompokan satu dimensi maupun multi-dimensi dan memprediksi jumlah baris keluaran.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Cara kerja logis GROUP BY k1, k2: seluruh baris dengan pasangan nilai (k1, k2) yang identik digabungkan ke satu partisi grup.</li>
<li>Perlakuan NULL di GROUP BY: berbeda dengan operator '=' di WHERE, GROUP BY menganggap seluruh nilai NULL dalam satu kolom berada pada grup yang sama.</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Jumlah baris keluaran GROUP BY = |{(k1, k2) unik}| &lt;= N; seluruh NULL pada kunci pengelompokan berkumpul menjadi 1 grup.</p>
<h4>Rumus &amp; prosedur</h4><p>1) Tentukan granularitas baris keluaran yang diinginkan (mis. per kota per bulan). 2) Masukkan seluruh kolom penentu granularitas ke dalam klausa GROUP BY. 3) Hitung metrik agregat di daftar SELECT.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Tabel penjualan berisi 12.000 baris yang mencakup 3 cabang dan 4 kategori produk (semua kombinasi terisi). GROUP BY cabang, kategori menghasilkan maksimal 3 x 4 = 12 baris ringkasan. Latihan: Jika tabel berisi 50 baris dengan kolom status berisi 20 'LUNAS', 25 'PENDING', dan 5 NULL, berapa baris yang dihasilkan oleh SELECT status, COUNT(*) FROM tabel GROUP BY status? Jawaban: 3 baris ('LUNAS': 20, 'PENDING': 25, NULL: 5).</p>
<h4>Batas Cakupan</h4><p>Fokus pada GROUP BY datar standar; pengelompokan subtotal hierarkis (ROLLUP/CUBE) dibahas di Bab 6.</p>
<h4>Keterkaitan</h4><p>Melanjutkan logika agregat Bab 5A dan menjadi dasar penyaringan HAVING Bab 5D.</p>
<h4>Kesalahan umum</h4><p>Melakukan GROUP BY pada kolom dengan nama kategori saja padahal dua kota di provinsi berbeda memiliki nama kecamatan yang sama.</p>
<p><strong>Sumber:</strong> PostgreSQL Documentation: Table Expressions (GROUP BY Clause)</p>
</details>
<details>
<summary><h3>C. Aturan Dependensi Fungsional Kolom SELECT terhadap GROUP BY</h3></summary>
<p><strong>Catatan:</strong> Fokus pada alasan SQL menolak kolom non-agregat di SELECT yang tidak tercantum di GROUP BY dan pengecualian berbasis Primary Key.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu mematuhi aturan ketat SQL99+ / ONLY_FULL_GROUP_BY dan menghindari hasil nilai acak akibat melonggarkan aturan grup.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Aturan SQL-92: setiap kolom di SELECT (di luar fungsi agregat) wajib ada di GROUP BY agar nilai per grup tidak ambigu.</li>
<li>Pengecualian SQL:1999+ (Functional Dependency): jika GROUP BY menyertakan Primary Key suatu tabel, kolom lain dari tabel yang sama bergantung secara fungsional sehingga boleh muncul di SELECT (didukung PostgreSQL dan MySQL 5.7+).</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Functional Dependency: K -&gt; A (jika K unik menentukan satu nilai A, maka GROUP BY K mengizinkan SELECT A).</p>
<h4>Rumus &amp; prosedur</h4><p>1) Pastikan setiap kolom non-agregat di SELECT ada di GROUP BY atau bergantung fungsional pada Primary Key di GROUP BY. 2) Jika ingin menampilkan nilai kolom non-kunci (mis. nama_produk termahal), gunakan agregat atau Window Function (Bab 13C), jangan matikan ONLY_FULL_GROUP_BY.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Tabel pelanggan(id PK, nama, kota) digabung dengan pesanan(id, pelanggan_id, total). Menulis 'SELECT p.id, p.nama, SUM(o.total) ... GROUP BY p.id' valid di PostgreSQL &amp; MySQL 8.4 karena p.id adalah Primary Key yang menentukan p.nama secara tunggal. Latihan: Mengapa 'SELECT kategori, nama_produk, MAX(harga) FROM produk GROUP BY kategori' ditolak oleh PostgreSQL? Jawaban: Karena satu kategori memiliki banyak nama_produk; database tidak tahu nama_produk mana yang harus ditampilkan.</p>
<h4>Batas Cakupan</h4><p>Fokus pada validitas sintaksis dan semantik kolom di SELECT/GROUP BY; teori normalisasi dependensi fungsional dibahas di Buku 05.</p>
<h4>Keterkaitan</h4><p>Menghubungkan aturan urutan evaluasi Bab 1C dengan praktik pemeringkatan Bab 13C.</p>
<h4>Kesalahan umum</h4><p>Menambahkan kolom detail ke SELECT lalu menonaktifkan ONLY_FULL_GROUP_BY di MySQL sehingga laporan menampilkan nama produk yang tidak cocok dengan nilai MAX(harga).</p>
<p><strong>Sumber:</strong> MySQL 8.4 Reference Manual: MySQL Handling of GROUP BY (ONLY_FULL_GROUP_BY); ISO/IEC 9075 Functional Dependencies</p>
</details>
<details>
<summary><h3>D. Perbedaan Fundamental WHERE (Pra-Agregasi) vs HAVING (Pasca-Agregasi)</h3></summary>
<p><strong>Catatan:</strong> Fokus pada penempatan syarat penyaringan yang tepat antara level baris individu (WHERE) dan level grup agregat (HAVING).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu memisahkan kondisi filter ke WHERE dan HAVING secara benar untuk menjamin akurasi hasil serta efisiensi komputasi.</p>
<h4>Poin bahasan</h4>
<ul>
<li>WHERE menyaring baris mentah sebelum dikelompokkan oleh GROUP BY (mengurangi jumlah baris yang harus diagregasi).</li>
<li>HAVING menyaring grup setelah fungsi agregat (COUNT, SUM, AVG) selesai dihitung.</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Urutan: FROM -&gt; WHERE (baris) -&gt; GROUP BY -&gt; HAVING (grup); |Hasil| &lt;= |Grup| &lt;= |Baris lolos WHERE|.</p>
<h4>Rumus &amp; prosedur</h4><p>1) Cek apakah syarat mengandung fungsi agregat (SUM, COUNT, dll.). 2) Jika tidak mengandung agregat, letakkan di WHERE. 3) Jika mengandung agregat (mis. SUM(total) &gt; 1000000), letakkan di HAVING.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Mencari pelanggan dari 'Jakarta' yang total belanjanya &gt; 5.000.000 pada 2026. 'WHERE kota = 'Jakarta' AND tgl &gt;= '2026-01-01'' menyaring 100.000 baris menjadi 12.000 baris lebih dulu, lalu GROUP BY membentuk 2.000 grup pelanggan, dan 'HAVING SUM(total) &gt; 5000000' menyisakan 140 pelanggan VIP. Latihan: Apa akibat jika syarat 'status = 'BATAL'' ditaruh di HAVING tanpa ada di GROUP BY? Jawaban: Error sintaksis (di SQL standar) karena kolom status bukan kolom grup maupun agregat; selain itu tidak menyaring baris sebelum agregasi.</p>
<h4>Batas Cakupan</h4><p>Fokus pada interaksi WHERE dan HAVING; penyaringan hasil Window Function (QUALIFY/subquery) dibahas di Bab 13B.</p>
<h4>Keterkaitan</h4><p>Mengoperasionalkan tahapan 2, 3, dan 4 dari urutan eksekusi logis Bab 1C.</p>
<h4>Kesalahan umum</h4><p>Menulis 'WHERE COUNT(*) &gt; 5' yang langsung gagal karena fungsi agregat belum dihitung saat fase WHERE berjalan.</p>
<p><strong>Sumber:</strong> PostgreSQL Documentation: SELECT GROUP BY and HAVING Clauses</p>
</details>
<details>
<summary><h3>E. Agregasi Kondisional (SUM(CASE WHEN ...) dan FILTER (WHERE ...))</h3></summary>
<p><strong>Catatan:</strong> Fokus pada teknik menghitung beberapa metrik tersegmen sekaligus dalam satu kali pemindaian tabel tanpa banyak subquery.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu menulis agregasi kondisional yang bersih memakai FILTER (WHERE ...) (standar SQL:2003) maupun pola portabel CASE WHEN.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Pola portabel lintas RDBMS: COUNT(CASE WHEN cond THEN 1 END) atau SUM(CASE WHEN cond THEN nilai ELSE 0 END).</li>
<li>Sintaksis standar SQL:2003+ FILTER (WHERE cond): COUNT(*) FILTER (WHERE status = 'LUNAS') pada PostgreSQL dan SQLite.</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>COUNT(CASE WHEN P THEN 1 END) &lt;=&gt; COUNT(*) FILTER (WHERE P); Jangan menulis ELSE 0 di dalam COUNT(CASE...) karena COUNT(0) = 1!</p>
<h4>Rumus &amp; prosedur</h4><p>1) Tentukan segmen kondisi yang ingin dihitung dalam kolom terpisah. 2) Untuk SUM, gunakan ELSE 0; untuk COUNT, hilangkan klausa ELSE agar baris tidak cocok bernilai NULL dan diabaikan COUNT. 3) Gunakan klausa FILTER (WHERE ...) jika memakai PostgreSQL/SQLite untuk keterbacaan optimal.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Dari 1.000 transaksi harian: 850 'LUNAS' (total 85jt), 100 'PENDING' (total 12jt), 50 'GAGAL'. Ekspresi 'SUM(CASE WHEN status = 'LUNAS' THEN nominal ELSE 0 END)' = 85jt dan 'COUNT(CASE WHEN status = 'GAGAL' THEN 1 END)' = 50 dalam 1 kali scan. Latihan: Apa hasil dari COUNT(CASE WHEN status = 'GAGAL' THEN 1 ELSE 0 END) pada 1.000 baris di atas? Jawaban: 1.000 (salah!), karena nilai 0 bukan NULL sehingga tetap ikut terhitung oleh COUNT.</p>
<h4>Batas Cakupan</h4><p>Fokus pada agregasi kondisional satu dimensi; transformasi matriks penuh ke banyak kolom dibahas di Bab 15A (Pivoting).</p>
<h4>Keterkaitan</h4><p>Menghubungkan ekspresi CASE WHEN (Bab 4A) dan perilaku NULL di agregat (Bab 5A) ke teknik Pivoting Bab 15A.</p>
<p><strong>Sumber:</strong> PostgreSQL Documentation: Aggregate Expressions (FILTER Clause); Markus Winand, Modern SQL: FILTER</p>
</details>
</details>
<details>
<summary><h2>Bab 6: Pengelompokan Multi-Dimensi (ROLLUP, CUBE, GROUPING SETS)</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas ekstensi GROUP BY standar SQL untuk menghasilkan laporan ringkasan multi-tingkat, subtotal hierarkis, dan tabel kontingensi penuh dalam satu kueri.</p>
<details>
<summary><h3>A. Kebutuhan Laporan Hierarkis dan Keterbatasan GROUP BY Tunggal</h3></summary>
<p><strong>Catatan:</strong> Fokus pada masalah pengulangan pemindaian tabel ketika laporan bisnis membutuhkan detail sekaligus subtotal dan grand total.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu mengidentifikasi kapan laporan membutuhkan GROUPING SETS alih-alih menggabungkan banyak kueri GROUP BY dengan UNION ALL.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Keterbatasan GROUP BY standar: hanya menghasilkan satu tingkat granularitas (mis. per tahun-bulan) tanpa baris subtotal tahunan maupun grand total.</li>
<li>Pendekatan naif dengan UNION ALL dari kueri-kueri terpisah: memaksa database memindai tabel yang sama N kali dan kode menjadi panjang.</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Jumlah kueri terpisah yang digantikan oleh GROUPING SETS = k tingkat granularitas -&gt; menjadi 1 kueri.</p>
<h4>Rumus &amp; prosedur</h4><p>1) Daftar seluruh tingkat ringkasan yang diminta laporan (mis. per cabang-kategori, per cabang, dan total nasional). 2) Petakan apakah tingkat tersebut bersifat hierarkis (ROLLUP), kombinasi penuh (CUBE), atau kustom (GROUPING SETS).</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Laporan penjualan membutuhkan total per (tahun, bulan), subtotal per (tahun), dan grand total. Dengan UNION ALL dibutuhkan 3 kali scan tabel 5 juta baris (total 15 juta baris dipindai), sedangkan dengan satu kueri ROLLUP cukup 1 kali scan (5 juta baris, hemat 66,7% I/O baca). Latihan: Jika laporan butuh agregasi per (provinsi), per (kategori), dan grand total, berapa kueri UNION ALL yang digantikan oleh 1 GROUPING SETS? Jawaban: 3 kueri digantikan oleh 1 kueri.</p>
<h4>Batas Cakupan</h4><p>Fokus pada ekstensi agregasi di SQL standar; pembangunan data warehouse dan OLAP eksternal dibahas di rumpun Rekayasa Data.</p>
<h4>Keterkaitan</h4><p>Memperluas konsep GROUP BY Bab 5B dan menghindari pengulangan kueri UNION ALL Bab 9B.</p>
<h4>Kesalahan umum</h4><p>Menulis 4 blok SELECT ... GROUP BY yang digabung UNION ALL hanya untuk menampilkan subtotal dan grand total.</p>
<p><strong>Sumber:</strong> PostgreSQL Documentation: GROUPING SETS, CUBE, and ROLLUP; ISO/IEC 9075 Feature T431</p>
</details>
<details>
<summary><h3>B. GROUPING SETS: Menggabungkan Beberapa Granularitas dalam Satu Pemindaian</h3></summary>
<p><strong>Catatan:</strong> Fokus pada sintaksis fleksibel GROUPING SETS untuk menentukan secara persis kombinasi kolom pengelompokan yang diinginkan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu menyusun klausa GROUP BY GROUPING SETS ((...), (...), ()) sesuai kebutuhan laporan kustom.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Sintaksis GROUP BY GROUPING SETS ((a, b), (a), ()) di mana () melambangkan grand total seluruh baris.</li>
<li>Kolom yang tidak termasuk dalam suatu grouping set otomatis diisi nilai NULL pada baris keluaran set tersebut.</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Jumlah baris keluaran GROUPING SETS = sum_{S in sets} |kelompok unik S| (dengan |()| = 1 jika ada baris masukan).</p>
<h4>Rumus &amp; prosedur</h4><p>1) Tulis daftar himpunan tuple di dalam GROUPING SETS (...). 2) Sertakan () jika membutuhkan grand total. 3) Gunakan tanda kurung ganda bila satu set berisi beberapa kolom.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Tabel berisi 2 wilayah ('Barat', 'Timur') dan 3 kategori ('A', 'B', 'C'). GROUPING SETS ((wilayah), (kategori), ()) menghasilkan 2 baris wilayah + 3 baris kategori + 1 baris grand total = 6 baris. Latihan: Berapa maksimal baris yang dihasilkan oleh GROUPING SETS ((provinsi, kota), ()) jika ada 34 provinsi dan total 514 kabupaten/kota? Jawaban: 514 + 1 = 515 baris.</p>
<h4>Batas Cakupan</h4><p>Fokus pada GROUPING SETS di PostgreSQL, SQL Server, Oracle (MySQL mendukung WITH ROLLUP sebagai alternatif utama).</p>
<h4>Keterkaitan</h4><p>Menjadi bentuk umum yang mendasari pola khusus ROLLUP (Bab 6C) dan CUBE (Bab 6D).</p>
<h4>Kesalahan umum</h4><p>Lupa menuliskan pasangan kurung kosong () sehingga grand total tidak muncul pada hasil kueri.</p>
<p><strong>Sumber:</strong> PostgreSQL Documentation: GROUPING SETS; Oracle SQL Language Reference</p>
</details>
<details>
<summary><h3>C. ROLLUP untuk Subtotal Hierarkis (Tahun -&gt; Kuartal -&gt; Bulan)</h3></summary>
<p><strong>Catatan:</strong> Fokus pada penggunaan ROLLUP(a, b, c) untuk menghasilkan agregasi berjenjang dari paling detail hingga grand total.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu memprediksi urutan tingkat subtotal ROLLUP dan memanfaatkannya untuk laporan berhierarki waktu atau organisasi.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Ekuivalensi matematis ROLLUP(a, b, c) dengan GROUPING SETS ((a, b, c), (a, b), (a), ()).</li>
<li>Sifat tidak komutatif: ROLLUP(tahun, bulan) berbeda maknanya dengan ROLLUP(bulan, tahun) karena penghilangan kolom berjalan dari kanan ke kiri.</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>ROLLUP pada k kolom menghasilkan k + 1 tingkat agregasi: (k), (k-1), ..., (1), (). </p>
<h4>Rumus &amp; prosedur</h4><p>1) Urutkan kolom di dalam ROLLUP dari level tertinggi (terkasar) ke level terendah (terdetail), mis. ROLLUP(tahun, kuartal, bulan). 2) Gunakan composite grouping ROLLUP((tahun, kuartal), bulan) jika ingin melewati satu tingkat subtotal.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Terdapat 2 tahun (2025, 2026) dengan masing-masing 12 bulan (semua ada transaksi). GROUP BY ROLLUP(tahun, bulan) menghasilkan: 24 baris (tahun, bulan) + 2 baris subtotal (tahun) + 1 baris grand total = 27 baris. Latihan: Untuk ROLLUP(divisi, tim, pegawai) dengan 4 divisi, 12 tim, dan 60 pegawai, berapa total baris keluaran? Jawaban: 60 + 12 + 4 + 1 = 77 baris.</p>
<h4>Batas Cakupan</h4><p>Fokus pada agregasi hierarkis ROLLUP; pemformatan visual tabel laporan dilakukan di lapisan aplikasi.</p>
<h4>Keterkaitan</h4><p>Menggunakan fungsi DATE_TRUNC/EXTRACT dari Bab 4D sebagai kolom masukan hierarki waktu pada ROLLUP.</p>
<h4>Kesalahan umum</h4><p>Menulis ROLLUP(bulan, tahun) sehingga subtotal dihitung per nama bulan lintas tahun alih-alih subtotal per tahun.</p>
<p><strong>Sumber:</strong> PostgreSQL Documentation: ROLLUP; MySQL 8.4 Reference Manual: GROUP BY Modifiers (WITH ROLLUP)</p>
</details>
<details>
<summary><h3>D. CUBE untuk Matriks Kombinasi Penuh dan Ledakan Kombinasi 2^k</h3></summary>
<p><strong>Catatan:</strong> Fokus pada operator CUBE untuk menghitung seluruh 2^k kombinasi agregasi dari k dimensi sekaligus.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu menghitung jumlah tingkat agregasi CUBE(k) dan membatasi dimensi agar tidak terjadi ledakan baris maupun komputasi.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Ekuivalensi CUBE(a, b) dengan GROUPING SETS ((a, b), (a), (b), ()) dan generalisasi ke 2^k himpunan bagian untuk k dimensi.</li>
<li>Perbedaan CUBE vs ROLLUP: CUBE bersifat simetris (menghitung subtotal dari setiap sisi dimensi, cocok untuk cross-tab/pivot).</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Jumlah grouping sets pada CUBE(d_1, ..., d_k) = 2^k.</p>
<h4>Rumus &amp; prosedur</h4><p>1) Gunakan CUBE hanya pada dimensi kategorikal berjumlah kecil (umumnya k &lt;= 4). 2) Jika k &gt; 4 dan tidak semua kombinasi dibutuhkan, ganti dengan GROUPING SETS eksplisit.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Analisis penjualan berdasarkan CUBE(wilayah, kanal) dengan 3 wilayah ('Jawa', 'Sumatra', 'Lainnya') dan 2 kanal ('Web', 'App'). Jumlah set = 2^2 = 4 set: (wilayah, kanal) = 6 baris, (wilayah) = 3 baris, (kanal) = 2 baris, () = 1 baris -&gt; total 12 baris. Latihan: Jika CUBE diterapkan pada 5 dimensi yang masing-masing punya 2 nilai unik (tanpa data kosong), berapa jumlah set dan total baris keluaran? Jawaban: Jumlah set = 2^5 = 32 set; total baris = (2 + 1)^5 = 3^5 = 243 baris.</p>
<h4>Batas Cakupan</h4><p>Fokus pada CUBE pada kueri analitik SQL; tidak membahas pembuatan kubus OLAP terkelola (MDX/SSAS).</p>
<h4>Keterkaitan</h4><p>Berhubungan erat dengan GROUPING() Bab 6E untuk memberi label baris subtotal CUBE yang jumlahnya banyak.</p>
<h4>Kesalahan umum</h4><p>Memasukkan 7 atau 8 kolom ke dalam CUBE(...) pada tabel jutaan baris sehingga menghasilkan 128–256 kali agregasi dan membekukan server.</p>
<p><strong>Sumber:</strong> PostgreSQL Documentation: CUBE; ISO/IEC 9075 Feature T431</p>
</details>
<details>
<summary><h3>E. Fungsi GROUPING() untuk Membedakan NULL Asli Data dari NULL Subtotal</h3></summary>
<p><strong>Catatan:</strong> Fokus pada penggunaan fungsi penanda GROUPING(col) agar aplikasi tidak salah mengira baris subtotal sebagai data berkategori NULL.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu memakai fungsi GROUPING() untuk melabeli baris subtotal/grand total secara akurat dan menyaring tingkat agregasi tertentu.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Ambiguitas NULL pada keluaran ROLLUP/CUBE: kolom kategori yang bernilai NULL bisa berarti 'data kategori belum diisi' ATAU 'baris ini adalah subtotal'.</li>
<li>Mekanisme GROUPING(col): mengembalikan 0 jika kolom sedang aktif dikelompokkan, dan 1 jika kolom diagregasikan (diisi NULL sintetis oleh ROLLUP/CUBE).</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>GROUPING(c) in {0, 1}; GROUPING(c_1, ..., c_m) = sum_{i=1}^m 2^{m-i} * GROUPING(c_i).</p>
<h4>Rumus &amp; prosedur</h4><p>1) Tambahkan GROUPING(col) pada daftar SELECT atau di dalam CASE WHEN. 2) Tulis CASE WHEN GROUPING(kategori) = 1 THEN 'SEMUA KATEGORI' ELSE COALESCE(kategori, 'Tanpa Kategori') END. 3) Gunakan nilai bitmask GROUPING(c1, c2) untuk mengurutkan baris total di bagian paling bawah.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Pada ROLLUP(kota, kategori), baris data kota='Bandung', kategori=NULL (data asli kosong) memiliki GROUPING(kota, kategori) = 0b00 = 0. Baris subtotal kota='Bandung' memiliki GROUPING = 0b01 = 1. Baris grand total memiliki GROUPING = 0b11 = 3. Latihan: Apa nilai bitmask GROUPING(a, b, c) jika hanya kolom b yang menjadi bagian dari grouping set saat ini (a dan c diagregasikan)? Jawaban: a=1, b=0, c=1 -&gt; biner 101 = desimal 5.</p>
<h4>Batas Cakupan</h4><p>Fokus pada disambiguasi NULL hasil ROLLUP/CUBE/GROUPING SETS.</p>
<h4>Keterkaitan</h4><p>Menghubungkan penanganan NULL (Bab 2B &amp; 4A) dengan hasil agregasi multi-dimensi (Bab 6B–6D).</p>
<p><strong>Sumber:</strong> PostgreSQL Documentation: Grouping Operations (GROUPING function); SQL:2003 Standard</p>
</details>
</details>
<details>
<summary><h2>Bab 7: Penggabungan Tabel Dasar: CROSS JOIN dan INNER JOIN</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas penggabungan data antar-tabel secara eksplisit melalui CROSS JOIN dan INNER JOIN (equi-join, non-equi join, multi-table join) serta risiko fan-out dan NATURAL JOIN.</p>
<details>
<summary><h3>A. Produk Kartesius (CROSS JOIN) dan Penggunaan Terkendali untuk Kalender/Matriks</h3></summary>
<p><strong>Catatan:</strong> Fokus pada perkalian himpunan dua tabel secara penuh serta kasus penggunaan sah dan bahaya ledakan barisnya.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu menghitung kardinalitas CROSS JOIN dan memanfaatkannya secara terkendali untuk menghasilkan matriks kombinasi atau deret tanggal-cabang.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Definisi CROSS JOIN: memasangkan setiap baris tabel A dengan seluruh baris tabel B tanpa kondisi ON.</li>
<li>Penggunaan sah dalam analitik: membangun matriks lengkap (mis. 10 cabang x 12 bulan = 120 sel laporan) sebelum di-LEFT JOIN dengan transaksi agar bulan kosong tetap tampil.</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>|A CROSS JOIN B| = |A| x |B|.</p>
<h4>Rumus &amp; prosedur</h4><p>1) Selalu tulis kata kunci eksplisit CROSS JOIN (hindari tanda koma FROM A, B) agar rekan tim tahu perkalian penuh memang disengaja. 2) Pastikan ukuran |A| dan |B| kecil sebelum melakukan CROSS JOIN.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Tabel Cabang (15 baris) di-CROSS JOIN dengan tabel Kalender_Bulan (12 baris) menghasilkan 15 x 12 = 180 sel laporan cabang-bulan. Latihan: Jika seseorang tidak sengaja melakukan CROSS JOIN antara tabel User (50.000 baris) dan tabel Log (200.000 baris), berapa ukuran hasil antara yang terbentuk? Jawaban: 50.000 x 200.000 = 10.000.000.000 (10 miliar) baris!</p>
<h4>Batas Cakupan</h4><p>Fokus pada CROSS JOIN dalam SELECT; pembuatan tabel dimensi permanen dibahas di Buku 02/05.</p>
<h4>Keterkaitan</h4><p>Menghubungkan produk silang aljabar relasional (Bab 1B) dengan penyusunan laporan matriks bersama LEFT JOIN (Bab 8A).</p>
<h4>Kesalahan umum</h4><p>Menggunakan sintaksis koma lama (FROM t1, t2) lalu lupa menulis kondisi penyambung di WHERE sehingga memicu ledakan Kartesius.</p>
<p><strong>Sumber:</strong> Silberschatz et al. (2020), Database System Concepts, Bab 4.1: Join Expressions</p>
</details>
<details>
<summary><h3>B. Semantik INNER JOIN (Equi-Join) dan Predikat ON vs Sintaksis Lama WHERE</h3></summary>
<p><strong>Catatan:</strong> Fokus pada standar ANSI-92 INNER JOIN dengan klausa ON untuk mencocokkan pasangan baris yang memenuhi relasi kunci.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu menulis INNER JOIN eksplisit antar-tabel serta menjelaskan keunggulan kejelasan klausa ON dibanding sintaksis koma ANSI-89.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Mekanisme INNER JOIN: hanya mengembalikan pasangan baris dari kedua tabel yang kondisi ON-nya bernilai TRUE (baris tak berpasangan dan NULL pada kunci dibuang).</li>
<li>Perbandingan sintaksis eksplisit JOIN ... ON (ANSI-92) vs sintaksis implisit FROM A, B WHERE A.id = B.a_id (ANSI-89).</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>A INNER JOIN B ON p(A, B) = sigma_{p(A, B)}(A x B); Jika kunci NULL di kedua tabel, NULL = NULL -&gt; UNKNOWN (tidak cocok).</p>
<h4>Rumus &amp; prosedur</h4><p>1) Selalu tulis INNER JOIN ... ON secara eksplisit dengan alias tabel singkat (mis. o untuk orders, c untuk customers). 2) Kualifikasikan seluruh nama kolom (o.id, c.nama) untuk mencegah error ambiguous column.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Tabel Pelanggan punya 5 baris (id: 1..5) dan Pesanan punya 8 baris (pelanggan_id: 1,1,2,3,3,3,NULL,99). INNER JOIN pada p.id = o.pelanggan_id mengembalikan 2 + 1 + 3 = 6 baris (baris id 4,5, NULL, dan 99 tidak lolos). Latihan: Jika ada 2 baris bernilai NULL di tabel kiri dan 3 baris bernilai NULL di tabel kanan pada kolom join, berapa baris hasil INNER JOIN ON k.x = d.x? Jawaban: 0 baris, karena NULL = NULL bernilai UNKNOWN.</p>
<h4>Batas Cakupan</h4><p>Fokus pada INNER JOIN kesamaan kunci; relasi Foreign Key saat pembuatan tabel dibahas di Buku 02.</p>
<h4>Keterkaitan</h4><p>Menjadi dasar sebelum mempelajari Non-Equi Join (Bab 7C) dan Outer Join (Bab 8).</p>
<h4>Kesalahan umum</h4><p>Menulis nama kolom tanpa awalan alias tabel pada kueri JOIN sehingga gagal dengan error 'column reference is ambiguous' ketika tabel lain menambah kolom bernama sama.</p>
<p><strong>Sumber:</strong> ISO/IEC 9075 Joined Table; PostgreSQL Documentation: Joined Tables</p>
</details>
<details>
<summary><h3>C. Non-Equi Join (Rentang Tanggal, Tarif Bertingkat, dan Pertidaksamaan)</h3></summary>
<p><strong>Catatan:</strong> Fokus pada penggabungan tabel menggunakan operator pertidaksamaan (&lt;, &lt;=, &gt;, &gt;=, BETWEEN) di klausa ON.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu menyelesaikan kasus pencocokan tarif pajak/ongkir bertingkat dan pencocokan event dalam rentang waktu menggunakan Non-Equi Join.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Definisi Non-Equi Join: kondisi ON memakai operator selain '=' (seperti BETWEEN, &gt;=, &lt;, &lt;&gt;).</li>
<li>Pola klasik 1: Tabel Transaksi di-JOIN dengan Tabel Tier_Diskon berdasarkan (total_belanja &gt;= min_belanja AND total_belanja &lt; max_belanja).</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Non-Equi Join: A JOIN B ON A.val &gt;= B.low AND A.val &lt; B.high; Jumlah pasangan unik dari N item = N*(N-1)/2.</p>
<h4>Rumus &amp; prosedur</h4><p>1) Pastikan tabel referensi rentang tidak memiliki celah (gap) maupun tumpang tindih (overlap) batas antar-tier. 2) Gunakan batas inklusif di bawah (&gt;=) dan eksklusif di atas (&lt;) agar tidak ada angka batas yang cocok ganda.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Tarif pajak progresif: Tier 1 [0, 60jt) -&gt; 5%, Tier 2 [60jt, 250jt) -&gt; 15%. Penghasilan = 60.000.000 dicocokkan dengan 'penghasilan &gt;= min_val AND penghasilan &lt; max_val' tepat masuk ke Tier 2 (15%). Latihan: Jika ada 5 tim sepak bola dan ingin membuat seluruh jadwal pertandingan satu putaran menggunakan self non-equi join (t1.id &lt; t2.id), berapa baris pasangan yang dihasilkan? Jawaban: 5 x 4 / 2 = 10 pertandingan.</p>
<h4>Batas Cakupan</h4><p>Fokus pada penulisan Non-Equi Join di SQL; optimasi interval index khusus dibahas di Buku 03.</p>
<h4>Keterkaitan</h4><p>Mengaplikasikan rentang aman Bab 2C/16C ke kondisi ON pada JOIN.</p>
<h4>Kesalahan umum</h4><p>Memakai BETWEEN pada tabel tier bertingkat dengan batas bulat yang sama (mis. 0–100 dan 100–200), sehingga nilai tepat 100 cocok dengan dua baris sekaligus dan menggandakan baris transaksi.</p>
<p><strong>Sumber:</strong> Silberschatz et al. (2020), Database System Concepts, Bab 4.1; Joe Celko, SQL for Smarties</p>
</details>
<details>
<summary><h3>D. Multi-Table Join (3+ Tabel): Kardinalitas 1:1, 1:N, dan Risiko Fan-Out</h3></summary>
<p><strong>Catatan:</strong> Fokus pada penggabungan berantai banyak tabel dan pencegahan kesalahan angka agregasi akibat Fan-Out (Chasm Trap).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu memprediksi kardinalitas hasil gabungan 3+ tabel dan mencegah pembengkakan nilai SUM/COUNT akibat join dua tabel anak (1:N) sekaligus.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Penelusuran relasi berantai: Pelanggan (1) -&gt; Pesanan (N) -&gt; Item_Pesanan (M) -&gt; Produk (1).</li>
<li>Masalah Fan-Out / Chasm Trap: menggabungkan satu tabel induk dengan dua tabel anak independen (mis. Pesanan -&gt; Pembayaran dan Pesanan -&gt; Pengiriman) secara langsung menghasilkan perkalian Kartesius lokal antar-anak.</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Fan-out pada Induk P dengan k baris Anak_1 dan m baris Anak_2 menghasilkan k x m baris per P (SUM nilai P ikut terduplikasi k x m kali).</p>
<h4>Rumus &amp; prosedur</h4><p>1) Gambar arah kardinalitas (1:1, 1:N, N:1) untuk setiap panah JOIN. 2) Jika dua cabang 1:N bertemu pada satu induk yang sama, agregasi masing-masing cabang di CTE terpisah terlebih dahulu. 3) Verifikasi total kontrol SUM sebelum dan sesudah JOIN.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: 1 Pesanan (total_tagihan = 300.000) memiliki 2 baris Pembayaran (150.000 + 150.000) dan 3 baris Item_Pesanan. Jika ketiganya langsung di-JOIN tanpa pre-agregasi, terbentuk 2 x 3 = 6 baris, sehingga SUM(total_tagihan) melonjak menjadi 6 x 300.000 = 1.800.000 (salah 6x lipat) dan SUM(pembayaran) menjadi 3 x 300.000 = 900.000! Latihan: Jika 1 Kampanye punya 4 Iklan dan 5 Pengeluaran Harian yang langsung di-JOIN ke Kampanye, berapa kali nilai anggaran Kampanye terhitung oleh SUM? Jawaban: 4 x 5 = 20 kali.</p>
<h4>Batas Cakupan</h4><p>Fokus pada penanganan kardinalitas dan Chasm Trap di kueri SELECT; desain relasi M:N dibahas di Buku 05.</p>
<h4>Keterkaitan</h4><p>Menjadi pengantar penting sebelum menggunakan CTE modular (Bab 12) dan validasi kontrol total (Bab 19B).</p>
<h4>Kesalahan umum</h4><p>Menggabungkan 4–5 tabel sekaligus lalu langsung memanggil SUM() pada kolom tabel induk tanpa mengecek apakah terjadi perkalian baris 1:N x 1:M.</p>
<p><strong>Sumber:</strong> Ralph Kimball, The Data Warehouse Toolkit (Fan Trap &amp; Chasm Trap); PostgreSQL Documentation</p>
</details>
<details>
<summary><h3>E. NATURAL JOIN vs JOIN ... USING vs JOIN ... ON: Risiko Perubahan Skema</h3></summary>
<p><strong>Catatan:</strong> Fokus pada perbedaan tiga bentuk penulisan kondisi join dan alasan NATURAL JOIN dihindari di sistem produksi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu membandingkan keamanan skema antara NATURAL JOIN, USING, dan ON serta memilih bentuk paling aman untuk aplikasi jangka panjang.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Cara kerja NATURAL JOIN: otomatis mencocokkan seluruh kolom dengan nama yang sama di kedua tabel tanpa menuliskan kondisi.</li>
<li>Cara kerja JOIN ... USING (kolom): secara eksplisit menyebut nama kolom penyambung yang identik di kedua tabel dan menggabungkannya menjadi satu kolom output.</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>NATURAL JOIN = equi-join implisit pada irisan nama kolom (Schema(A) intersect Schema(B)).</p>
<h4>Rumus &amp; prosedur</h4><p>1) Larang penggunaan NATURAL JOIN di seluruh kode produksi. 2) Gunakan JOIN ... ON a.id = b.a_id sebagai standar utama karena tahan perubahan nama kolom dan jelas untuk Self-Join. 3) Gunakan USING (id) hanya untuk skrip ad-hoc cepat bila nama kolom memang identik.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Tabel Pelanggan(id, nama, updated_at) dan Pesanan(pesanan_id, id, total, updated_at). NATURAL JOIN mencocokkan (id AND updated_at). Jika pelanggan diperbarui tanggal 10 dan pesanan dibuat tanggal 12, kueri mengembalikan 0 baris meski id cocok! Latihan: Jika tabel A(id, nama) dan B(id, kota) digabung dengan A JOIN B USING (id), berapa kolom yang dihasilkan oleh SELECT *? Jawaban: 3 kolom (id, nama, kota), bukan 4 kolom.</p>
<h4>Batas Cakupan</h4><p>Fokus pada pemilihan sintaksis kondisi JOIN di SELECT.</p>
<h4>Keterkaitan</h4><p>Melengkapi pembahasan klausa ON pada Bab 7B.</p>
<p><strong>Sumber:</strong> Silberschatz et al. (2020), Database System Concepts, Bab 4.1; PostgreSQL Documentation: FROM Clause</p>
</details>
</details>
<details>
<summary><h2>Bab 8: Penggabungan Luar (LEFT, RIGHT, FULL OUTER JOIN) dan SELF JOIN</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas pelestarian baris tak berpasangan melalui berbagai varian OUTER JOIN, penempatan filter ON vs WHERE, rekonsiliasi data, relasi hierarkis SELF JOIN, dan pola Anti-Join.</p>
<details>
<summary><h3>A. LEFT OUTER JOIN: Mempertahankan Baris Kiri dan Mendeteksi Data Tanpa Pasangan</h3></summary>
<p><strong>Catatan:</strong> Fokus pada semantik LEFT JOIN untuk menjaga keutuhan himpunan utama di sisi kiri serta mengisi kolom kanan yang tidak cocok dengan NULL.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu memakai LEFT JOIN agar entitas tanpa transaksi tetap masuk dalam laporan dan menghitung agregasinya secara akurat.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Mekanisme LEFT [OUTER] JOIN: seluruh baris tabel kiri dipertahankan; baris kiri yang cocok dengan N baris kanan muncul N kali, sedangkan yang tidak cocok muncul 1 kali dengan seluruh kolom kanan bernilai NULL.</li>
<li>Penggunaan COUNT(kanan.id) vs COUNT(*) setelah LEFT JOIN: COUNT(*) akan mengembalikan 1 untuk baris kiri tanpa pasangan, sedangkan COUNT(kanan.id) mengembalikan 0 dengan benar.</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>|A| &lt;= |A LEFT JOIN B| &lt;= |A| x |B|; COUNT(B.pk) = 0 untuk baris A tanpa pasangan.</p>
<h4>Rumus &amp; prosedur</h4><p>1) Letakkan tabel entitas utama (mis. daftar seluruh produk atau pelanggan) di sisi kiri LEFT JOIN. 2) Gunakan COUNT(b.id) atau COALESCE(SUM(b.qty), 0) pada agregasi kolom tabel kanan agar entitas tanpa transaksi tampil sebagai 0, bukan 1 atau NULL.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Terdapat 4 produk (P1..P4). Hanya P1 (2 pesanan) dan P2 (1 pesanan) yang terjual; P3 dan P4 belum pernah terjual. Setelah 'Produk LEFT JOIN Pesanan', terbentuk 2 + 1 + 1 + 1 = 5 baris. Dengan 'COUNT(o.id)', hasilnya P1=2, P2=1, P3=0, P4=0. Jika salah memakai 'COUNT(*)', P3 dan P4 akan tercatat 1! Latihan: Jika tabel Kiri punya 10 baris (6 punya 1 pasangan di Kanan, 4 tidak punya pasangan), berapa baris hasil Kiri LEFT JOIN Kanan? Jawaban: 6 + 4 = 10 baris.</p>
<h4>Batas Cakupan</h4><p>Fokus pada LEFT JOIN standar ANSI; filter kondisi pada tabel kanan dibahas di Bab 8B.</p>
<h4>Keterkaitan</h4><p>Menjadi dasar untuk pola Anti-Join (Bab 8F) dan laporan matriks (Bab 7A).</p>
<h4>Kesalahan umum</h4><p>Menggunakan COUNT(*) pada hasil LEFT JOIN sehingga pelanggan yang belum pernah berbelanja tercatat memiliki 1 pesanan.</p>
<p><strong>Sumber:</strong> PostgreSQL Documentation: Joined Tables (OUTER JOIN); Silberschatz et al. (2020), Bab 4.1</p>
</details>
<details>
<summary><h3>B. Perbedaan Kritis Penempatan Kondisi di Klausa ON vs Klausa WHERE pada LEFT JOIN</h3></summary>
<p><strong>Catatan:</strong> Fokus pada kesalahan paling umum di SQL: memfilter kolom tabel kanan di WHERE sehingga diam-diam mengubah LEFT JOIN menjadi INNER JOIN.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu menempatkan predikat filter tabel kanan pada klausa ON (jika ingin mempertahankan seluruh baris kiri) vs WHERE (jika ingin menyaring hasil akhir).</p>
<h4>Poin bahasan</h4>
<ul>
<li>Evaluasi klausa ON terjadi saat pencocokan pasangan: jika syarat tabel kanan di ON gagal, baris kiri TETAP dipertahankan dengan kolom kanan NULL.</li>
<li>Evaluasi klausa WHERE terjadi setelah JOIN selesai: jika syarat 'kanan.status = 'LUNAS'' ditaruh di WHERE, baris kiri tak berpasangan (yang kolom kanannya NULL) gagal uji NULL = 'LUNAS' dan ikut terbuang!</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>LEFT JOIN B ON A.id = B.a_id AND B.tahun = 2026 (pertahankan semua A); LEFT JOIN B ON ... WHERE B.tahun = 2026 &lt;=&gt; INNER JOIN!</p>
<h4>Rumus &amp; prosedur</h4><p>1) Cek setiap syarat pada klausa WHERE dalam kueri yang memakai LEFT JOIN. 2) Jika syarat menyebut kolom tabel kanan (kecuali 'kolom IS NULL' untuk Anti-Join), pindahkan syarat tersebut ke klausa ON.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Ada 100 pelanggan, 30 belanja di 2026, 20 hanya belanja di 2025, 50 belum pernah belanja. Kueri 'LEFT JOIN o ON c.id = o.c_id AND o.tahun = 2026' mengembalikan semua 100 pelanggan (70 di antaranya bernilai pesanan NULL). Jika 'o.tahun = 2026' dipindah ke WHERE, hasil menyusut drastis menjadi hanya 30 pelanggan! Latihan: Apa yang terjadi jika syarat 'c.kota = 'Bandung'' (tabel kiri) ditaruh di klausa ON pada LEFT JOIN? Jawaban: Salah logika! Pelanggan non-Bandung tetap dipertahankan di hasil dengan kolom kanan NULL karena LEFT JOIN selalu mempertahankan seluruh baris kiri.</p>
<h4>Batas Cakupan</h4><p>Fokus pada interaksi ON vs WHERE pada LEFT JOIN.</p>
<h4>Keterkaitan</h4><p>Mengaplikasikan urutan evaluasi logis Bab 1C dan 3VL Bab 2B pada Outer Join.</p>
<h4>Kesalahan umum</h4><p>Menaruh filter tanggal atau status tabel kanan di klausa WHERE lalu heran mengapa pelanggan yang tidak bertransaksi di bulan tersebut menghilang dari laporan.</p>
<p><strong>Sumber:</strong> PostgreSQL Documentation: WHERE vs ON in Outer Joins; Markus Winand, Modern SQL</p>
</details>
<details>
<summary><h3>C. RIGHT OUTER JOIN dan Konversi Standar ke LEFT JOIN demi Keterbacaan</h3></summary>
<p><strong>Catatan:</strong> Fokus pada simetri aljabar antara RIGHT JOIN dan LEFT JOIN serta konvensi standar tim untuk menghindari pencampuran keduanya.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu membaca kueri RIGHT JOIN yang ada dan menulis ulang ke bentuk LEFT JOIN yang ekuivalen agar alur pembacaan konsisten.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Semantik RIGHT OUTER JOIN: kebalikan persis dari LEFT JOIN (seluruh baris tabel kanan dipertahankan).</li>
<li>Ekuivalensi: A RIGHT JOIN B ON p(A, B) identik hasilnya dengan B LEFT JOIN A ON p(A, B).</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>A RIGHT JOIN B ON c &lt;=&gt; B LEFT JOIN A ON c.</p>
<h4>Rumus &amp; prosedur</h4><p>1) Susun urutan tabel dari kiri ke kanan dimulai dari entitas induk yang barisnya wajib dipertahankan. 2) Gunakan LEFT JOIN secara konsisten dan konversi RIGHT JOIN peninggalan sistem lama ke LEFT JOIN.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Kueri 'Pesanan o RIGHT JOIN Pelanggan c ON o.pelanggan_id = c.id' identik hasilnya dengan 'Pelanggan c LEFT JOIN Pesanan o ON o.pelanggan_id = c.id' (mempertahankan seluruh baris Pelanggan). Latihan: Jika ada 50 Pesanan (semua punya pelanggan valid) dan 80 Pelanggan, berapa minimal baris hasil Pesanan RIGHT JOIN Pelanggan? Jawaban: Minimal 80 baris ( seluruh 80 pelanggan dipertahankan, 30 di antaranya berpasangan dengan NULL pesanan).</p>
<h4>Batas Cakupan</h4><p>Fokus pada konversi dan konvensi keterbacaan RIGHT vs LEFT JOIN.</p>
<h4>Keterkaitan</h4><p>Melengkapi pemahaman Outer Join dari Bab 8A.</p>
<h4>Kesalahan umum</h4><p>Merangkai A LEFT JOIN B RIGHT JOIN C dalam satu kueri sehingga pembaca kesulitan melacak tabel mana yang boleh NULL.</p>
<p><strong>Sumber:</strong> Silberschatz et al. (2020), Database System Concepts, Bab 4.1; SQL Style Guide (Simon Holywell)</p>
</details>
<details>
<summary><h3>D. FULL OUTER JOIN dan Rekonsiliasi Dua Sumber Data (Data Reconciliation)</h3></summary>
<p><strong>Catatan:</strong> Fokus pada penggunaan FULL OUTER JOIN untuk mempertahankan baris tak berpasangan dari kedua sisi sekaligus dalam audit data.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu membangun kueri rekonsiliasi antara dua tabel sumber (mis. mutasi bank vs catatan sistem internal) menggunakan FULL OUTER JOIN dan COALESCE.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Semantik FULL [OUTER] JOIN: gabungan dari LEFT JOIN dan RIGHT JOIN—mempertahankan seluruh baris kiri dan kanan, mengisi NULL pada sisi yang tidak memiliki pasangan.</li>
<li>Penggunaan COALESCE(a.id, b.id) untuk menyatukan kunci identitas dari kedua sumber setelah FULL JOIN.</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>|A FULL JOIN B| = |A INNER JOIN B| + |A \ B| + |B \ A|.</p>
<h4>Rumus &amp; prosedur</h4><p>1) Hubungkan dua tabel sumber dengan FULL OUTER JOIN ON a.ref_id = b.ref_id. 2) Klasifikasikan status kecocokan memakai CASE WHEN: cocok di keduanya, hanya di A, atau hanya di B. 3) Gunakan COALESCE(a.nominal, 0) - COALESCE(b.nominal, 0) untuk menghitung selisih.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Tabel Sistem (100 transaksi) dan Mutasi Bank (98 transaksi): 95 transaksi cocok di kedua tabel, 5 hanya ada di Sistem, 3 hanya ada di Bank. FULL OUTER JOIN menghasilkan 95 + 5 + 3 = 103 baris rekonsiliasi (dengan 8 baris selisih terdeteksi). Latihan: Jika tabel A punya kunci {1, 2, 3} dan B punya {2, 3, 4, 5}, berapa baris hasil A FULL OUTER JOIN B ON A.id = B.id? Jawaban: 5 baris (kunci 1, 2, 3, 4, 5).</p>
<h4>Batas Cakupan</h4><p>Fokus pada FULL OUTER JOIN di kueri SELECT untuk rekonsiliasi; operasi sinkronisasi tulis MERGE dibahas di Buku 02.</p>
<h4>Keterkaitan</h4><p>Melengkapi studi kasus rekonsiliasi fintech pada Bab 18B dan perbandingan dengan EXCEPT pada Bab 9D.</p>
<h4>Kesalahan umum</h4><p>Menulis FULL OUTER JOIN di MySQL tanpa menyadari bahwa MySQL belum mendukung sintaksis FULL OUTER JOIN secara langsung.</p>
<p><strong>Sumber:</strong> PostgreSQL Documentation: FULL OUTER JOIN; MySQL 8.4 Reference Manual: JOIN Clause</p>
</details>
<details>
<summary><h3>E. SELF JOIN: Relasi Hierarkis Karyawan-Manajer dan Perbandingan Antar-Baris</h3></summary>
<p><strong>Catatan:</strong> Fokus pada penggabungan suatu tabel dengan dirinya sendiri menggunakan dua alias berbeda untuk menelusuri relasi internal.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu menulis SELF JOIN untuk memetakan struktur atasan-bawahan satu tingkat dan membandingkan pasangan baris dalam satu tabel.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Mekanisme SELF JOIN: menyebut tabel yang sama dua kali di FROM dengan alias wajib berbeda (mis. karyawan k LEFT JOIN karyawan m ON k.manager_id = m.id).</li>
<li>Penggunaan LEFT JOIN (bukan INNER JOIN) pada hierarki karyawan agar pimpinan tertinggi (CEO dengan manager_id IS NULL) tetap muncul.</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Self-Join: T AS a JOIN T AS b ON p(a, b); Batas kedalaman: 1 self-join menelusuri 1 tingkat lompatan (hop).</p>
<h4>Rumus &amp; prosedur</h4><p>1) Berikan dua alias jelas sesuai peran (mis. k untuk karyawan, m untuk manajer). 2) Gunakan LEFT JOIN jika entitas akar memiliki kunci induk NULL. 3) Untuk kedalaman hierarki yang tidak diketahui jumlah tingkatnya, beralihlah ke WITH RECURSIVE (Bab 12D).</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Tabel Karyawan berisi 50 orang termasuk 1 Direktur Utama (manager_id = NULL) dan 49 staf. Dengan 'k LEFT JOIN m ON k.manager_id = m.id', seluruh 50 karyawan tampil (Direktur Utama memiliki kolom nama_manajer = NULL). Jika memakai INNER JOIN, Direktur Utama hilang (hanya 49 baris). Latihan: Untuk menelusuri kakek-cucu (2 tingkat ke atas) dalam satu kueri tanpa rekursi, berapa kali tabel harus muncul? Jawaban: 3 kali (anak LEFT JOIN orang_tua LEFT JOIN kakek).</p>
<h4>Batas Cakupan</h4><p>Fokus pada self-join kedalaman tetap; hierarki kedalaman dinamis dibahas di Bab 12D–12E.</p>
<h4>Keterkaitan</h4><p>Menghubungkan Non-Equi Self Join (Bab 7C) dengan hierarki rekursif (Bab 12D) dan perbandingan baris LAG/LEAD (Bab 14A).</p>
<p><strong>Sumber:</strong> PostgreSQL Tutorial / Silberschatz et al. (2020), Bab 3.3: Tuple Variables (Self-Join)</p>
</details>
<details>
<summary><h3>F. Pola Anti-Join (LEFT JOIN ... WHERE key IS NULL vs NOT EXISTS) untuk Integritas Data</h3></summary>
<p><strong>Catatan:</strong> Fokus pada teknik menemukan baris di tabel A yang tidak memiliki pasangan di tabel B untuk audit data yatim atau pelanggan tidak aktif.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu memilih dan menulis pola Anti-Join yang bebas bug NULL menggunakan LEFT JOIN / IS NULL maupun NOT EXISTS.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Pola 1 (LEFT Anti-Join): SELECT a.* FROM A a LEFT JOIN B b ON a.id = b.a_id WHERE b.a_id IS NULL.</li>
<li>Pola 2 (NOT EXISTS Anti-Join): SELECT a.* FROM A a WHERE NOT EXISTS (SELECT 1 FROM B b WHERE b.a_id = a.id).</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Anti-Join (A |&gt; B) = {t in A | not exists s in B: p(t, s)}; Pada LEFT Anti-Join wajib menguji kolom kunci non-nullable B (seperti B.pk IS NULL).</p>
<h4>Rumus &amp; prosedur</h4><p>1) Pilih NOT EXISTS untuk kejelasan niat bisnis dan keamanan jika tidak ada kolom dari B yang perlu ditampilkan. 2) Jika memakai LEFT JOIN ... WHERE b.id IS NULL, pastikan kolom yang diuji IS NULL adalah Primary Key atau kolom penghubung non-NULL dari tabel B.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Dari 10.000 pelanggan, 8.200 punya minimal satu pesanan di tabel Orders. Baik 'LEFT JOIN Orders o ON c.id = o.c_id WHERE o.id IS NULL' maupun 'WHERE NOT EXISTS (SELECT 1 FROM Orders o WHERE o.c_id = c.id)' sama-sama mengembalikan 1.800 pelanggan tanpa pesanan. Latihan: Mengapa menguji 'WHERE b.catatan IS NULL' (kolom opsional, bukan PK) pada LEFT Anti-Join berbahaya? Jawaban: Karena baris A yang PUNYA pasangan di B tetapi kolom b.catatan-nya memang NULL akan ikut lolos secara keliru.</p>
<h4>Batas Cakupan</h4><p>Fokus pada Anti-Join untuk pembacaan dan audit; operasi penghapusan baris yatim dibahas di Buku 02.</p>
<h4>Keterkaitan</h4><p>Menjadi variasi ke-6 pada Bab 8 sekaligus jembatan langsung menuju Bab 11C (NOT EXISTS vs NOT IN).</p>
<h4>Kesalahan umum</h4><p>Menguji IS NULL pada kolom opsional tabel kanan alih-alih Primary Key tabel kanan saat menerapkan pola LEFT Anti-Join.</p>
<p><strong>Sumber:</strong> PostgreSQL Documentation: Subquery Expressions; Markus Winand, Modern SQL: Anti-Join</p>
</details>
</details>
<details>
<summary><h2>Bab 9: Operasi Himpunan (UNION, INTERSECT, EXCEPT)</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas penggabungan hasil beberapa blok SELECT secara vertikal melalui operasi himpunan SQL: UNION, UNION ALL, INTERSECT, dan EXCEPT.</p>
<details>
<summary><h3>A. Syarat Kompatibilitas Tipe dan Jumlah Kolom pada Operasi Himpunan SQL</h3></summary>
<p><strong>Catatan:</strong> Fokus pada aturan struktural Union-Compatibility agar dua atau lebih kueri SELECT dapat digabungkan secara vertikal.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu menyelaraskan jumlah kolom, kompatibilitas tipe data, dan penamaan header kolom pada kueri operasi himpunan.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Dua syarat wajib Union-Compatibility: (1) jumlah kolom pada setiap cabang SELECT harus sama persis, dan (2) tipe data kolom pada posisi bersesuaian harus kompatibel (dapat dikonversi).</li>
<li>Penentuan nama kolom keluaran akhir: selalu diambil dari daftar SELECT cabang pertama (atas).</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Union-Compatible: |Schema(Q1)| = |Schema(Q2)| = k dan forall i in [1..k], compatible(type(Q1_i), type(Q2_i)).</p>
<h4>Rumus &amp; prosedur</h4><p>1) Hitung jumlah kolom di tiap cabang SELECT dan samakan urutannya. 2) Tambahkan literal konstanta atau CAST(NULL AS tipe) jika salah satu tabel kekurangan kolom. 3) Berikan alias kolom hanya pada SELECT pertama.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Tabel Cabang_A punya (id, nama, kota) dan Arsip_B punya (id, nama). Agar bisa digabung, tulis 'SELECT id, nama, kota FROM Cabang_A UNION ALL SELECT id, nama, 'ARSIP' AS kota FROM Arsip_B'. Latihan: Jika SELECT 1 mengembalikan (id INT, nama VARCHAR) dan SELECT 2 mengembalikan (nama VARCHAR, id INT), apakah valid digabung? Jawaban: Gagal di PostgreSQL/standar SQL karena posisi kolom ke-1 (INT vs VARCHAR) tidak kompatibel.</p>
<h4>Batas Cakupan</h4><p>Fokus pada penggabungan vertikal hasil SELECT; penggabungan horizontal dibahas di Bab 7 dan 8.</p>
<h4>Keterkaitan</h4><p>Memanfaatkan konversi tipe eksplisit Bab 4E untuk menyamakan skema cabang.</p>
<h4>Kesalahan umum</h4><p>Memberi alias kolom pada SELECT kedua lalu bingung mengapa hasil kueri tetap memakai nama kolom dari SELECT pertama.</p>
<p><strong>Sumber:</strong> ISO/IEC 9075 Query Expressions (UNION/INTERSECT/EXCEPT); Silberschatz et al. (2020), Bab 3.5</p>
</details>
<details>
<summary><h3>B. UNION (Deduplikasi) vs UNION ALL (Penggabungan Tanpa Sortir)</h3></summary>
<p><strong>Catatan:</strong> Fokus pada perbedaan semantik himpunan vs multiset dan dampak performa antara UNION dan UNION ALL.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu memilih UNION ALL secara default ketika himpunan sudah saling lepas dan hanya memakai UNION saat deduplikasi lintas cabang benar-benar diperlukan.</p>
<h4>Poin bahasan</h4>
<ul>
<li>UNION (implisit UNION DISTINCT): menggabungkan hasil lalu melakukan sort/hash untuk membuang baris duplikat (termasuk duplikat internal di dalam satu cabang!).</li>
<li>UNION ALL: menempelkan hasil cabang kedua langsung di bawah cabang pertama tanpa proses deduplikasi dan tanpa biaya sort/hash.</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>|Q1 UNION ALL Q2| = |Q1| + |Q2|; |Q1 UNION Q2| &lt;= |Q1| + |Q2| (menghapus semua tupel identik).</p>
<h4>Rumus &amp; prosedur</h4><p>1) Analisis apakah dua cabang SELECT mungkin menghasilkan baris identik yang harus dibuang. 2) Jika dua cabang saling lepas (mis. tabel 2025 dan tabel 2026, atau ditandai kolom sumber berbeda), wajib pakai UNION ALL.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Tabel Penjualan_Jan memiliki 2 baris identik (pelanggan=10, produk='A', qty=1 -&gt; dibeli 2 kali terpisah) dan Penjualan_Feb punya 1 baris yang sama. UNION ALL mempertahankan seluruh 3 transaksi (SUM qty = 3), sedangkan UNION membuang duplikat sehingga hanya tersisa 1 baris (SUM qty salah menjadi 1!). Latihan: Jika Q1 mengembalikan 500.000 baris dan Q2 mengembalikan 300.000 baris yang 100% saling lepas, berapa baris hasil UNION ALL? Jawaban: 800.000 baris tanpa proses sort/hash deduplikasi.</p>
<h4>Batas Cakupan</h4><p>Fokus pada UNION dan UNION ALL untuk penggabungan hasil kueri; penggunaan UNION ALL di dalam rekursi dibahas di Bab 12D.</p>
<h4>Keterkaitan</h4><p>Menghubungkan semantik Bag vs Set Bab 1E dengan rekursi Bab 12D.</p>
<h4>Kesalahan umum</h4><p>Memakai UNION biasa alih-alih UNION ALL saat menggabungkan dua tabel partisi tahunan, yang selain lambat juga diam-diam menghapus transaksi bernilai identik.</p>
<p><strong>Sumber:</strong> PostgreSQL Documentation: Combining Queries (UNION, INTERSECT, EXCEPT)</p>
</details>
<details>
<summary><h3>C. INTERSECT dan INTERSECT ALL: Menemukan Irisan Dua Hasil Kueri</h3></summary>
<p><strong>Catatan:</strong> Fokus pada operator INTERSECT untuk mencari baris yang muncul di kedua himpunan hasil kueri secara bersamaan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu memakai INTERSECT dan INTERSECT ALL serta memahami perbedaannya dengan INNER JOIN atau IN.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Mekanisme INTERSECT: mengembalikan baris unik yang ada di Q1 DAN juga ada di Q2 (semantik himpunan).</li>
<li>Perbedaan perlakuan NULL: berbeda dengan INNER JOIN, INTERSECT menganggap NULL = NULL sebagai nilai yang cocok dan beririsan.</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Q1 INTERSECT Q2 = {t | t in Q1 and t in Q2}; Multiset INTERSECT ALL memiliki multiplisitas min(m, n).</p>
<h4>Rumus &amp; prosedur</h4><p>1) Gunakan INTERSECT saat ingin mencari irisan seluruh kolom proyeksi antara dua populasi (mis. pelanggan yang belanja di 2025 sekaligus 2026). 2) Jika butuh membawa kolom tambahan dari salah satu tabel, gunakan EXISTS (Bab 11B) alih-alih INTERSECT.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Q1 (pembeli produk A) = {101, 102, 102, 103, NULL}; Q2 (pembeli produk B) = {102, 102, 102, 104, NULL}. Q1 INTERSECT Q2 menghasilkan {102, NULL} (2 baris). Q1 INTERSECT ALL Q2 menghasilkan {102, 102, NULL} karena min(2,3)=2 dan min(1,1)=1. Latihan: Jika ada 40 mahasiswa mengambil Mat dan 35 mengambil Fis dengan 12 mengambil keduanya, berapa baris hasil INTERSECT pada kolom nim? Jawaban: 12 baris.</p>
<h4>Batas Cakupan</h4><p>Fokus pada operator INTERSECT; implementasi irisan berbasis JOIN/EXISTS dibahas di Bab 7 dan 11.</p>
<h4>Keterkaitan</h4><p>Melengkapi operator himpunan Bab 9B dan menjadi padanan aljabar irisan himpunan.</p>
<h4>Kesalahan umum</h4><p>Menulis INTERSECT di MySQL versi lama sebelum MySQL 8.0.31 yang belum mendukung INTERSECT/EXCEPT secara native.</p>
<p><strong>Sumber:</strong> PostgreSQL Documentation: INTERSECT; MySQL 8.0.31+ INTERSECT and EXCEPT Support</p>
</details>
<details>
<summary><h3>D. EXCEPT (MINUS) untuk Selisih Himpunan dan Audit Perubahan Data</h3></summary>
<p><strong>Catatan:</strong> Fokus pada operator EXCEPT (dikenal sebagai MINUS di Oracle) untuk mencari selisih himpunan dua kueri.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu memakai EXCEPT untuk audit perbedaan antar-snapshot tabel atau membandingkan dua daftar hasil.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Mekanisme EXCEPT (tidak komutatif): Q1 EXCEPT Q2 mengembalikan baris yang ada di Q1 tetapi TIDAK ada di Q2.</li>
<li>EXCEPT ALL: jika baris muncul m kali di Q1 dan n kali di Q2, muncul sebanyak max(0, m - n) kali.</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Q1 EXCEPT Q2 = Q1 \ Q2; Multiplisitas EXCEPT ALL = max(0, m - n).</p>
<h4>Rumus &amp; prosedur</h4><p>1) Gunakan EXCEPT untuk verifikasi kesamaan output dua kueri (mis. membandingkan kueri lama dan kueri hasil refactor: jika A EXCEPT B dan B EXCEPT A keduanya kosong, maka kedua kueri ekuivalen). 2) Ingat bahwa NULL cocok dengan NULL pada EXCEPT.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Q1 = {1, 2, 2, 3} dan Q2 = {2, 4}. Q1 EXCEPT Q2 menghasilkan {1, 3} (2 baris). Q1 EXCEPT ALL Q2 menghasilkan {1, 2, 3} (karena angka 2 muncul 2 - 1 = 1 kali). Latihan: Kueri lama mengembalikan 500 baris (dengan id 1..500) dan kueri baru mengembalikan 498 baris (id 1..498). Apa hasil (Kueri_Lama EXCEPT Kueri_Baru) dan (Kueri_Baru EXCEPT Kueri_Lama)? Jawaban: Lama EXCEPT Baru = {499, 500}; Baru EXCEPT Lama = himpunan kosong (0 baris).</p>
<h4>Batas Cakupan</h4><p>Fokus pada selisih himpunan EXCEPT untuk kueri baca; penghapusan data selisih tidak dibahas.</p>
<h4>Keterkaitan</h4><p>Menjadi alat verifikasi utama saat melakukan refactoring kueri di Bab 19A.</p>
<p><strong>Sumber:</strong> PostgreSQL Documentation: EXCEPT; Oracle MINUS Operator</p>
</details>
<details>
<summary><h3>E. Prioritas Operator Himpunan dan Pengurutan Akhir Hasil Gabungan</h3></summary>
<p><strong>Catatan:</strong> Fokus pada aturan urutan evaluasi ketika UNION, INTERSECT, dan EXCEPT dicampur, serta penempatan ORDER BY dan LIMIT.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu mengendalikan prioritas evaluasi antar-operator himpunan dengan tanda kurung dan mengurutkan hasil gabungan dengan benar.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Presedensi standar SQL: INTERSECT memiliki prioritas lebih tinggi daripada UNION dan EXCEPT (yang dievaluasi kiri ke kanan), sehingga A UNION B INTERSECT C dibaca sebagai A UNION (B INTERSECT C).</li>
<li>Penempatan ORDER BY dan LIMIT: berlaku untuk keseluruhan hasil akhir operasi himpunan (ditaruh di paling bawah kueri).</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Precedence: () &gt; INTERSECT &gt; (UNION = EXCEPT, kiri-ke-kanan).</p>
<h4>Rumus &amp; prosedur</h4><p>1) Selalu bungkus sub-ekspresi dengan tanda kurung jika mencampur INTERSECT dengan UNION/EXCEPT. 2) Letakkan ORDER BY dan LIMIT hanya sekali di paling akhir untuk mengurutkan total hasil. 3) Bungkus cabang dengan tanda kurung jika cabang itu sendiri memakai ORDER BY/LIMIT.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: A = {1, 2}, B = {2, 3}, C = {3, 4}. Ekspresi 'A UNION B INTERSECT C' dievaluasi sebagai A UNION (B INTERSECT C) = {1, 2} UNION {3} = {1, 2, 3}. Jika diberi kurung '(A UNION B) INTERSECT C', hasilnya = {1, 2, 3} INTERSECT {3, 4} = {3}. Latihan: Bagaimana menulis Top-3 produk termahal UNION ALL Top-3 produk termurah? Jawaban: (SELECT ... ORDER BY harga DESC LIMIT 3) UNION ALL (SELECT ... ORDER BY harga ASC LIMIT 3).</p>
<h4>Batas Cakupan</h4><p>Fokus pada prioritas dan pengurutan di operasi himpunan SQL.</p>
<h4>Keterkaitan</h4><p>Menghubungkan aturan ORDER BY Bab 3 dengan seluruh operator Bab 9A–9D.</p>
<h4>Kesalahan umum</h4><p>Menulis LIMIT 5 pada cabang pertama UNION ALL tanpa tanda kurung, yang langsung ditolak sebagai error sintaksis oleh parser SQL.</p>
<p><strong>Sumber:</strong> ISO/IEC 9075 Query Expression Precedence; PostgreSQL Documentation: Combining Queries</p>
</details>
</details>
<details>
<summary><h2>Bab 10: Subquery Skalar, Baris, dan Tabel pada WHERE dan SELECT</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas klasifikasi subquery non-korelasi berdasarkan dimensi keluarannya serta penggunaannya pada daftar SELECT, predikat WHERE (IN, ANY, ALL), dan Derived Table di FROM.</p>
<details>
<summary><h3>A. Taksonomi Subquery: Skalar (1x1), Kolom (Nx1), Baris (1xM), dan Tabel (NxM)</h3></summary>
<p><strong>Catatan:</strong> Fokus pada pengelompokan subquery menurut bentuk dimensi baris-kolom keluarannya dan lokasi sahnya di dalam kueri utama.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu mengklasifikasikan bentuk keluaran subquery dan memetakan di klausa mana masing-masing bentuk sah digunakan.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Subquery Skalar (1 baris, 1 kolom): dapat dipakai di mana saja nilai tunggal diterima (SELECT list, WHERE, HAVING, CASE).</li>
<li>Subquery Kolom (N baris, 1 kolom): dipakai bersama operator himpunan IN, ANY/SOME, ALL.</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Dimensi Subquery: Skalar (1x1), Kolom (Nx1), Baris (1xM), Tabel (NxM).</p>
<h4>Rumus &amp; prosedur</h4><p>1) Tentukan bentuk keluaran yang dibutuhkan oleh klausa induk (1x1 untuk '=', Nx1 untuk IN, NxM untuk FROM). 2) Pastikan subquery mengembalikan jumlah kolom dan baris sesuai ekspektasi operator.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Membandingkan gaji tiap pegawai dengan rata-rata seluruh perusahaan memakai '(SELECT AVG(gaji) FROM pegawai)' yang selalu menghasilkan tepat 1 baris dan 1 kolom (1x1). Latihan: Jika subquery '(SELECT kota, kode_pos FROM cabang WHERE id = 1)' mengembalikan 1 baris x 2 kolom, di operator mana ia sah digunakan? Jawaban: Pada perbandingan tuple baris seperti 'WHERE (kota, kode_pos) = (SELECT ...)' atau sebagai Derived Table di FROM.</p>
<h4>Batas Cakupan</h4><p>Fokus pada subquery non-korelasi (mandiri); subquery berkorelasi dibahas di Bab 11.</p>
<h4>Keterkaitan</h4><p>Menjadi jembatan dari kueri datar Bab 1–9 menuju komposisi bertingkat dan CTE (Bab 12).</p>
<h4>Kesalahan umum</h4><p>Menempatkan subquery berdimensi Nx1 setelah operator '=' di WHERE.</p>
<p><strong>Sumber:</strong> MySQL 8.4 Reference Manual: Subqueries (Scalar, Row, and Derived Tables); PostgreSQL Subquery Expressions</p>
</details>
<details>
<summary><h3>B. Subquery pada SELECT List dan Risiko Error More Than One Row Returned</h3></summary>
<p><strong>Catatan:</strong> Fokus pada penyematan subquery skalar di dalam daftar proyeksi SELECT dan cara mencegah kegagalan runtime saat baris bertambah.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu menulis subquery skalar yang terjamin mengembalikan maksimal 1 baris dan mengetahui kapan harus menggantinya dengan LEFT JOIN.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Subquery skalar di SELECT list dievaluasi (secara logis) untuk menghasilkan 1 nilai per baris output; jika tidak ada hasil, mengembalikan NULL.</li>
<li>Error runtime fatal: 'more than one row returned by a subquery used as an expression' jika subquery mengembalikan &gt;= 2 baris.</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Kardinalitas keluaran Subquery Skalar wajib in {0, 1}; Jika &gt;= 2 -&gt; Runtime Error.</p>
<h4>Rumus &amp; prosedur</h4><p>1) Pastikan kondisi WHERE di dalam subquery skalar memakai kunci unik atau fungsi agregat tanpa GROUP BY, atau batasi dengan LIMIT 1 / ORDER BY. 2) Untuk mengambil beberapa kolom sekaligus dari tabel relasi, ganti dengan LEFT JOIN atau LATERAL JOIN.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: 'SELECT p.nama, (SELECT MAX(o.tgl) FROM pesanan o WHERE o.p_id = p.id) AS tgl_terakhir FROM pelanggan p' aman karena MAX() tanpa GROUP BY selalu mengembalikan tepat 1 baris. Jika MAX(o.tgl) diganti 'o.tgl' tanpa LIMIT 1, pelanggan dengan 2 pesanan langsung memicu error! Latihan: Jika tabel pesanan punya 0 baris untuk pelanggan ID 99, apa hasil dari subquery MAX(o.tgl) di atas? Jawaban: NULL.</p>
<h4>Batas Cakupan</h4><p>Fokus pada subquery skalar di SELECT; alternatif LATERAL JOIN dibahas di Bab 11E.</p>
<h4>Keterkaitan</h4><p>Menghubungkan aturan agregat Bab 5A dengan korelasi Bab 11A.</p>
<h4>Kesalahan umum</h4><p>Menulis 3 subquery skalar terpisah ke tabel yang sama di dalam satu SELECT list alih-alih melakukan satu kali LEFT JOIN atau agregasi.</p>
<p><strong>Sumber:</strong> PostgreSQL Documentation: Value Expressions (Scalar Subqueries)</p>
</details>
<details>
<summary><h3>C. Subquery dengan Operator IN, ANY/SOME, dan ALL pada Klausa WHERE</h3></summary>
<p><strong>Catatan:</strong> Fokus pada pembandingan nilai terhadap hasil subquery satu kolom menggunakan IN, ANY/SOME, dan ALL.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu membedakan semantik &gt; ANY (lebih besar dari minimal satu nilai) dengan &gt; ALL (lebih besar dari semua nilai) termasuk saat ada NULL.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Ekuivalensi: x = ANY (Q) identik dengan x IN (Q); x &lt;&gt; ALL (Q) identik dengan x NOT IN (Q).</li>
<li>Semantik &gt; ANY (lebih besar dari nilai terkecil di Q) vs &gt; ALL (lebih besar dari nilai terbesar di Q).</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>x &gt; ANY(S) &lt;=&gt; x &gt; min(S) (jika S non-empty &amp; non-NULL); x &gt; ALL(S) &lt;=&gt; x &gt; max(S).</p>
<h4>Rumus &amp; prosedur</h4><p>1) Untuk kejelasan yang lebih baik, ganti '&gt; ANY (SELECT x ...)' dengan '&gt; (SELECT MIN(x) ...)' dan '&gt; ALL (SELECT x ...)' dengan '&gt; (SELECT MAX(x) ...)' setelah menyaring NULL. 2) Hindari '&lt;&gt; ALL' jika subquery berpotensi mengandung NULL.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Himpunan S = {10, 20, 30}. Nilai x = 15: '15 &gt; ANY(S)' adalah TRUE (karena 15 &gt; 10), sedangkan '15 &gt; ALL(S)' adalah FALSE (karena 15 tidak &gt; 30). Jika S = {10, 20, NULL}, maka '25 &gt; ALL(S)' bernilai UNKNOWN (25 &gt; 10 AND 25 &gt; 20 AND 25 &gt; NULL). Latihan: Jika S himpunan kosong (0 baris), apa hasil evaluasi '100 &gt; ALL(S)' dan '100 IN (S)'? Jawaban: '100 &gt; ALL(S)' = TRUE; '100 IN (S)' = FALSE.</p>
<h4>Batas Cakupan</h4><p>Fokus pada operator kuantifikasi subquery IN/ANY/ALL.</p>
<h4>Keterkaitan</h4><p>Memperluas pembahasan NULL dan NOT IN dari Bab 2C menuju NOT EXISTS di Bab 11C.</p>
<h4>Kesalahan umum</h4><p>Menggunakan '&gt; ALL (SELECT harga FROM ...)' tanpa menyaring harga IS NOT NULL di dalam subquery sehingga kueri mengembalikan 0 baris.</p>
<p><strong>Sumber:</strong> PostgreSQL Documentation: Subquery Expressions (IN, ANY, SOME, ALL)</p>
</details>
<details>
<summary><h3>D. Derived Table (Subquery di Klausa FROM) dan Wajibnya Penamaan Alias</h3></summary>
<p><strong>Catatan:</strong> Fokus pada penggunaan hasil kueri sebagai tabel virtual sementara di dalam klausa FROM atau JOIN.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu membungkus hasil agregasi atau Window Function di Derived Table untuk disaring atau diagregasi pada tingkat kedua.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Derived Table (Inline View): kueri SELECT di dalam tanda kurung pada klausa FROM yang wajib diberi alias (mis. FROM (SELECT ...) AS sub).</li>
<li>Dua penggunaan utama: (1) melakukan agregasi dua tahap (mis. AVG dari SUM per pelanggan), dan (2) menyaring kolom hasil Window Function yang tidak boleh muncul di WHERE.</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>SELECT ... FROM (SELECT ...) AS alias_tabel WHERE ...; Agregasi bertingkat: f_luar(f_dalam(x)).</p>
<h4>Rumus &amp; prosedur</h4><p>1) Bungkus kueri tahap pertama di dalam FROM (... ) AS t. 2) Selalu beri nama alias pada setiap kolom ekspresi di dalam subquery agar dapat diakses oleh kueri luar. 3) Untuk kueri dengan &gt; 1 derived table bersarang, pertimbangkan beralih ke CTE (Bab 12).</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Menghitung rata-rata total belanja per pelanggan dari 10.000 pesanan (milik 2.000 pelanggan): tahap 1 menghitung 'SUM(total) AS total_pelanggan GROUP BY c_id' (2.000 baris), lalu kueri luar menghitung 'AVG(total_pelanggan)' (1 baris). Latihan: Mengapa kita tidak boleh langsung menulis AVG(SUM(total)) FROM pesanan GROUP BY c_id? Jawaban: SQL melarang penumpukan dua fungsi agregat langsung (aggregate function calls cannot be nested) di satu tingkat SELECT; harus dipisah memakai Derived Table atau CTE.</p>
<h4>Batas Cakupan</h4><p>Fokus pada Derived Table di FROM; materialisasi dan CTE dibahas di Bab 12.</p>
<h4>Keterkaitan</h4><p>Menjadi solusi untuk keterbatasan urutan eksekusi Bab 1C dan pembuka jalan menuju CTE Bab 12A.</p>
<p><strong>Sumber:</strong> MySQL 8.4 Reference Manual: Derived Tables; PostgreSQL Documentation: FROM Clause</p>
</details>
<details>
<summary><h3>E. Keterbacaan dan Batas Bersarangnya Subquery (Nested Subquery Depth)</h3></summary>
<p><strong>Catatan:</strong> Fokus pada prinsip rekayasa perangkat lunak untuk menjaga keterbacaan kueri bertingkat dan kapan harus melakukan refactoring ke CTE atau JOIN.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu mengidentifikasi kueri 'nested subquery' yang sulit dipelihara dan merefaktornya menjadi struktur datar yang lebih mudah diuji.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Pola 'Inside-Out Reading': subquery bersarang 3–4 tingkat memaksa pengembang membaca dari blok terdalam ke luar, bertentangan dengan alur logika bisnis.</li>
<li>Aturan praktis kedalaman (nesting depth): maksimal 1–2 tingkat subquery sederhana; di atas itu, gunakan CTE berantai (Bab 12B).</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Nesting Depth D; Rekomendasi keterbacaan: D &lt;= 2 untuk inline subquery.</p>
<h4>Rumus &amp; prosedur</h4><p>1) Hitung kedalaman tanda kurung bersarang pada kueri. 2) Ekstrak subquery terdalam menjadi blok CTE (WITH step_1 AS (...)) di bagian atas kueri. 3) Verifikasi ekuivalensi hasil sebelum dan sesudah refactoring menggunakan EXCEPT (Bab 9D).</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Kueri dengan 3 tingkat nested subquery di WHERE untuk mencari produk kategori terlaris diubah menjadi 2 langkah CTE linear (top_kategori -&gt; produk_terpilih), memangkas panjang indentasi dari 24 spasi menjadi 4 spasi dan memudahkan pengujian per langkah. Latihan: Kapan subquery di WHERE lebih tepat dipertahankan daripada diubah menjadi INNER JOIN? Jawaban: Ketika kita hanya ingin memeriksa keberadaan (EXISTS/IN) tanpa menyebabkan duplikasi/fan-out baris dari tabel kanan yang kardinalitasnya 1:N.</p>
<h4>Batas Cakupan</h4><p>Fokus pada keterbacaan dan refactoring kueri; pengujian langkah demi langkah dibahas di Bab 19A.</p>
<h4>Keterkaitan</h4><p>Menghubungkan seluruh materi Bab 10 ke modularisasi CTE pada Bab 12.</p>
<h4>Kesalahan umum</h4><p>Menumpuk 4 tingkat subquery bersarang di klausa WHERE dengan alias t1, t2, t3, t4 yang tidak deskriptif.</p>
<p><strong>Sumber:</strong> SQL Style Guide; Markus Winand, Modern SQL: Readability &amp; CTE Refactoring</p>
</details>
</details>
<details>
<summary><h2>Bab 11: Correlated Subquery, EXISTS, NOT EXISTS, dan LATERAL JOIN</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas subquery yang merujuk kolom kueri luar (correlated subquery), uji keberadaan EXISTS/NOT EXISTS yang aman terhadap NULL, serta LATERAL JOIN untuk Top-N per grup.</p>
<details>
<summary><h3>A. Mekanisme Eksekusi Correlated Subquery (Evaluasi Baris-per-Baris Logis)</h3></summary>
<p><strong>Catatan:</strong> Fokus pada cara kerja subquery berkorelasi yang bergantung pada nilai baris saat ini dari kueri luar.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu membedakan correlated vs non-correlated subquery dan menelusuri hasil evaluasinya baris demi baris.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Perbedaan mendasar: non-correlated subquery dieksekusi satu kali secara mandiri, sedangkan correlated subquery merujuk alias tabel luar dan secara logis dievaluasi untuk setiap baris luar.</li>
<li>Contoh klasik: mencari pegawai yang gajinya di atas rata-rata divisinya sendiri (AVG(gaji) WHERE div_id = p.div_id).</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Correlated Subquery Q(t_outer): hasil bergantung pada atribut t_outer; Kompleksitas logis naif O(|Outer| x |Inner|).</p>
<h4>Rumus &amp; prosedur</h4><p>1) Beri alias berbeda pada tabel luar dan tabel dalam agar referensi kolom jelas. 2) Uji subquery untuk satu baris sampel luar secara manual. 3) Jika performa lambat karena tidak ter-decorrelate, tulis ulang memakai CTE/JOIN atau Window Function.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Tabel Pegawai berisi Divisi A (gaji: 8jt, 12jt -&gt; rata-rata 10jt) dan Divisi B (gaji: 6jt, 10jt -&gt; rata-rata 8jt). Kueri 'WHERE gaji &gt; (SELECT AVG(gaji) FROM pegawai p2 WHERE p2.div = p1.div)' meloloskan pegawai 12jt (Div A) dan 10jt (Div B) -&gt; total 2 dari 4 pegawai. Latihan: Jika ada 1 divisi hanya punya 1 pegawai bergaji 15jt, apakah pegawai itu lolos syarat '&gt;' rata-rata divisinya? Jawaban: Tidak, karena 15jt &gt; 15jt bernilai FALSE.</p>
<h4>Batas Cakupan</h4><p>Fokus pada semantik korelasi di SELECT/WHERE; mekanisme fisik Nested Loop/Hash Semi-Join dibahas di Buku 03.</p>
<h4>Keterkaitan</h4><p>Melanjutkan Bab 10 menuju EXISTS (Bab 11B) dan Window Function (Bab 13).</p>
<h4>Kesalahan umum</h4><p>Lupa memberi alias berbeda antara tabel luar dan dalam pada self-correlated subquery sehingga referensi kolom selalu merujuk ke tabel dalam.</p>
<p><strong>Sumber:</strong> Silberschatz et al. (2020), Database System Concepts, Bab 3.8: Nested Subqueries</p>
</details>
<details>
<summary><h3>B. Uji Eksistensi EXISTS (Short-Circuiting) dan Keamanannya terhadap NULL</h3></summary>
<p><strong>Catatan:</strong> Fokus pada operator EXISTS sebagai semi-join deklaratif yang berhenti begitu satu baris cocok ditemukan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu menulis EXISTS secara efisien untuk menguji relasi keberadaan tanpa menduplikasi baris induk.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Cara kerja EXISTS: mengembalikan TRUE jika subquery menghasilkan minimal 1 baris, dan FALSE jika 0 baris (tidak pernah mengembalikan UNKNOWN!).</li>
<li>Short-circuiting: mesin database berhenti memindai subquery begitu menemukan kecocokan pertama.</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>EXISTS(Q) in {TRUE, FALSE}; Semi-Join (A |&gt;&lt; B) mempertahankan maksimal 1 salinan tiap baris A.</p>
<h4>Rumus &amp; prosedur</h4><p>1) Gunakan EXISTS saat hanya ingin memfilter tabel utama berdasarkan keberadaan data di tabel relasi 1:N tanpa menggandakan baris utama. 2) Tulis kondisi korelasi di WHERE dalam subquery (SELECT 1 FROM child c WHERE c.parent_id = p.id).</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Pelanggan #1 punya 50 pesanan. Jika memakai INNER JOIN ke Pesanan lalu lupa DISTINCT, pelanggan #1 muncul 50 kali. Dengan 'WHERE EXISTS (SELECT 1 FROM pesanan o WHERE o.p_id = p.id)', pelanggan #1 tepat muncul 1 kali dan berhenti memeriksa setelah pesanan ke-1 ditemukan (hemat 49 langkah). Latihan: Apa hasil EXISTS (SELECT NULL FROM tabel_isi_5_baris)? Jawaban: TRUE! Karena tabel mengembalikan 5 baris (meski nilai kolomnya NULL, barisnya tetap ada).</p>
<h4>Batas Cakupan</h4><p>Fokus pada EXISTS di kueri SELECT.</p>
<h4>Keterkaitan</h4><p>Menjadi pasangan dari pola Anti-Join NOT EXISTS pada Bab 11C.</p>
<h4>Kesalahan umum</h4><p>Menulis SELECT * atau DISTINCT di dalam EXISTS dengan anggapan hal itu memengaruhi hasil atau performa.</p>
<p><strong>Sumber:</strong> PostgreSQL Documentation: EXISTS; MySQL 8.4 Reference Manual: Subqueries with EXISTS</p>
</details>
<details>
<summary><h3>C. NOT EXISTS vs NOT IN: Solusi Aman Pencarian Anti-Join</h3></summary>
<p><strong>Catatan:</strong> Fokus pada perbandingan kritis antara NOT EXISTS dan NOT IN ketika kolom subquery bisa bernilai NULL.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu membuktikan mengapa NOT IN gagal total saat ada NULL dan menggantinya dengan NOT EXISTS secara konsisten.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Jebakan NOT IN: jika subquery mengembalikan satu saja nilai NULL, seluruh predikat 'x NOT IN (...)' menjadi UNKNOWN dan kueri mengembalikan 0 baris.</li>
<li>Keamanan NOT EXISTS: kondisi korelasi 'b.a_id = a.id' bernilai UNKNOWN untuk baris NULL di b, sehingga baris NULL tersebut tidak dihitung cocok dan NOT EXISTS tetap mengembalikan TRUE.</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>x NOT IN {1, NULL} =&gt; UNKNOWN (0 baris); NOT EXISTS (SELECT 1 FROM B WHERE B.id = x) =&gt; TRUE jika x tidak ada di B.</p>
<h4>Rumus &amp; prosedur</h4><p>1) Ganti seluruh pola 'WHERE id NOT IN (SELECT fk FROM ...)' dengan 'WHERE NOT EXISTS (SELECT 1 FROM ... WHERE fk = main.id)'. 2) Pastikan kolom kunci korelasi diuji dengan '='.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Tabel Pelanggan punya id {1, 2, 3}. Tabel Pesanan punya p_id {1, NULL}. Kueri 'WHERE id NOT IN (SELECT p_id FROM pesanan)' mengembalikan 0 baris (salah!), sedangkan 'WHERE NOT EXISTS (SELECT 1 FROM pesanan o WHERE o.p_id = p.id)' tepat mengembalikan pelanggan {2, 3} (2 baris). Latihan: Jika ada 500 karyawan dan tabel Proyek punya 50 baris (10 di antaranya manager_id IS NULL, dan 30 karyawan unik terdaftar), berapa baris hasil NOT EXISTS untuk mencari karyawan bukan manajer proyek? Jawaban: 500 - 30 = 470 karyawan.</p>
<h4>Batas Cakupan</h4><p>Fokus pada perbandingan NOT EXISTS vs NOT IN.</p>
<h4>Keterkaitan</h4><p>Menyempurnakan pembahasan 3VL Bab 2C dan Anti-Join Bab 8F.</p>
<h4>Kesalahan umum</h4><p>Memakai NOT IN pada kolom nullable tanpa menambahkan 'WHERE fk IS NOT NULL' di dalam subquery.</p>
<p><strong>Sumber:</strong> PostgreSQL Documentation: Subquery Expressions; C. J. Date, SQL and Relational Theory</p>
</details>
<details>
<summary><h3>D. Correlated Subquery untuk Nilai Ekstrem per Grup (Alternatif Sebelum Window Function)</h3></summary>
<p><strong>Catatan:</strong> Fokus pada pola klasik SQL portabel untuk mengambil baris yang memegang nilai maksimum/minimum di tiap kelompok.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu memahami dan menerapkan pola correlated MAX/MIN serta mengenali keterbatasannya saat ada nilai seri.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Pola klasik: mengambil transaksi terbaru per pelanggan dengan 'WHERE t.tgl = (SELECT MAX(t2.tgl) FROM trx t2 WHERE t2.c_id = t.c_id)'.</li>
<li>Perilaku saat seri (tie): jika pelanggan punya 2 transaksi pada tanggal maksimum yang sama, kedua baris ikut keluar.</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Baris Ekstrem: t in T | t.val = max{s.val | s.grp = t.grp}.</p>
<h4>Rumus &amp; prosedur</h4><p>1) Gunakan pola ini jika target mesin sangat lama atau memang ingin menyertakan seluruh baris seri. 2) Untuk mesin modern dan kontrol seri deterministik, utamakan ROW_NUMBER() atau LATERAL.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Tabel Harga memiliki riwayat (produk='A', tgl='2026-01-01', hrg=50000) dan (produk='A', tgl='2026-06-01', hrg=55000). Correlated MAX(tgl) mengembalikan 1 baris (55000). Latihan: Jika produk 'B' punya dua entri dengan tanggal maksimum sama ('2026-06-01'), berapa baris yang keluar untuk produk 'B'? Jawaban: 2 baris (keduanya lolos karena sama-sama bernilai MAX(tgl)).</p>
<h4>Batas Cakupan</h4><p>Fokus pada pola correlated subquery untuk ekstrem per grup; Top-N &gt; 1 dibahas di Bab 11E dan 13C.</p>
<h4>Keterkaitan</h4><p>Menjadi jembatan historis menuju LATERAL JOIN (Bab 11E) dan Window Functions (Bab 13).</p>
<p><strong>Sumber:</strong> Molinaro (2020), SQL Cookbook (2nd ed., O'Reilly)</p>
</details>
<details>
<summary><h3>E. LATERAL JOIN (CROSS APPLY / OUTER APPLY) untuk Top-N per Grup</h3></summary>
<p><strong>Catatan:</strong> Fokus pada penggabungan lateral yang mengizinkan subquery di klausa FROM merujuk kolom tabel sebelumnya.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu memakai CROSS JOIN LATERAL dan LEFT JOIN LATERAL untuk mengambil Top-N baris per induk secara ringkas.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Konsep LATERAL (standar SQL:1999+, PostgreSQL 9.3+, MySQL 8.0.14+): seperti for-each di klausa FROM—subquery kanan boleh merujuk kolom tabel kiri.</li>
<li>Padanan di SQL Server / Oracle: CROSS APPLY (= INNER JOIN LATERAL) dan OUTER APPLY (= LEFT JOIN LATERAL ... ON true).</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>A LEFT JOIN LATERAL (SELECT ... WHERE B.a_id = A.id ORDER BY ... LIMIT k) sub ON true.</p>
<h4>Rumus &amp; prosedur</h4><p>1) Letakkan tabel induk (mis. Pelanggan) di sisi kiri. 2) Tulis LEFT JOIN LATERAL (...) sub ON true agar pelanggan tanpa transaksi tetap muncul. 3) Gunakan ORDER BY + LIMIT k di dalam blok lateral.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Terdapat 100 pelanggan; 80 pelanggan punya &gt;= 5 pesanan dan 20 pelanggan belum punya pesanan. Dengan 'Pelanggan p LEFT JOIN LATERAL (SELECT * FROM pesanan o WHERE o.p_id = p.id ORDER BY o.tgl DESC LIMIT 3) sub ON true', jumlah baris hasil = (80 x 3) + (20 x 1) = 260 baris. Jika memakai CROSS JOIN LATERAL, 20 pelanggan kosong hilang sehingga hanya keluar 240 baris. Latihan: Mengapa X RIGHT JOIN LATERAL Y dilarang di PostgreSQL jika Y merujuk X? Jawaban: Karena secara urutan evaluasi kiri-ke-kanan, Y tidak dapat bergantung pada tabel yang ada di sisi luar/kanannya saat X boleh bernilai NULL.</p>
<h4>Batas Cakupan</h4><p>Fokus pada LATERAL JOIN di PostgreSQL dan MySQL 8.0.14+.</p>
<h4>Keterkaitan</h4><p>Melengkapi teknik Top-N Bab 3D dan menjadi alternatif Window Function Bab 13C.</p>
<h4>Kesalahan umum</h4><p>Lupa menulis 'ON true' setelah LEFT JOIN LATERAL (...) alias di PostgreSQL sehingga ditolak oleh parser.</p>
<p><strong>Sumber:</strong> PostgreSQL Documentation: LATERAL Subqueries; MySQL 8.4 Reference Manual: Lateral Derived Tables</p>
</details>
</details>
<details>
<summary><h2>Bab 12: Common Table Expressions (WITH / CTE) dan Kueri Rekursif</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas penggunaan Common Table Expressions (WITH) untuk modularisasi kueri bertahap, perilaku materialisasi, serta WITH RECURSIVE untuk menelusuri data hierarkis dan graf.</p>
<details>
<summary><h3>A. Anatomi CTE (WITH) sebagai Modularisasi Kueri Analitik Bertahap</h3></summary>
<p><strong>Catatan:</strong> Fokus pada sintaksis klausa WITH untuk memberi nama pada himpunan hasil sementara dan menyederhanakan kueri kompleks.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu memecah kueri panjang menjadi blok CTE yang terbaca dari atas ke bawah.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Sintaksis dasar: WITH nama_cte AS (SELECT ...) SELECT ... FROM nama_cte.</li>
<li>Keuntungan dibanding Derived Table: dapat dibaca secara top-down (alur narasi jelas) dan satu CTE dapat dirujuk berkali-kali di kueri utama.</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>WITH C_1 AS (Q_1) SELECT ... FROM C_1; Ruang lingkup nama C_1 hanya satu kueri.</p>
<h4>Rumus &amp; prosedur</h4><p>1) Identifikasi blok logika utama (mis. filter transaksi valid, lalu agregasi per pengguna). 2) Bungkus tahap awal ke dalam WITH valid_trx AS (...). 3) Rujuk valid_trx di SELECT utama.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Kueri menghitung pelanggan di atas rata-rata: CTE 'belanja_user' meringkas 100.000 transaksi menjadi 4.000 pelanggan, lalu kueri utama membandingkan setiap baris dengan '(SELECT AVG(total) FROM belanja_user)'. CTE 'belanja_user' dirujuk 2 kali tanpa mengetik ulang subquery. Latihan: Berapa kali blok CTE harus didefinisikan jika dirujuk di 3 tempat pada kueri utama? Jawaban: Cukup 1 kali di klausa WITH.</p>
<h4>Batas Cakupan</h4><p>Fokus pada CTE di SELECT; penyimpanan View permanen dibahas di Buku 06.</p>
<h4>Keterkaitan</h4><p>Menggantikan nested subquery dalam Bab 10E menjadi struktur modular.</p>
<h4>Kesalahan umum</h4><p>Menuliskan titik koma (;) setelah kurung tutup CTE sebelum SELECT utama, yang memicu syntax error.</p>
<p><strong>Sumber:</strong> PostgreSQL Documentation: WITH Queries (Common Table Expressions); ISO/IEC 9075 Feature T121</p>
</details>
<details>
<summary><h3>B. Multi-CTE Berantai (Chained CTE) untuk Transformasi Data Bersih</h3></summary>
<p><strong>Catatan:</strong> Fokus pada penyusunan beberapa CTE berurutan di mana CTE ke-i dapat membaca hasil CTE ke-(i-1).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu merancang pipeline transformasi analitik multi-tahap (Extract-Filter-Aggregate-Rank) dalam satu kueri SQL.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Sintaksis Multi-CTE: hanya satu kata kunci WITH di paling atas, dipisahkan tanda koma antar-CTE: WITH step1 AS (...), step2 AS (SELECT ... FROM step1) SELECT ... FROM step2.</li>
<li>Aturan dependensi asiklik: CTE hanya boleh merujuk CTE yang didefinisikan sebelumnya (di atasnya), kecuali pada kueri rekursif.</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>WITH C_1 AS (...), C_2 AS (FROM C_1 ...), ..., C_k AS (FROM C_{k-1} ...) SELECT ... FROM C_k.</p>
<h4>Rumus &amp; prosedur</h4><p>1) Pisahkan setiap tahap tanggung jawab menjadi satu CTE bernilai deskriptif (hindari nama temp1, temp2). 2) Pastikan setiap CTE mengurangi jumlah baris atau menambah kolom turunan yang jelas. 3) Gunakan pola ini untuk menghindari Chasm Trap saat menggabungkan dua cabang 1:N (Bab 7D).</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Pipeline 3 CTE: (1) trx_2026 menyaring 1.000.000 baris menjadi 250.000 baris valid; (2) per_toko meringkas menjadi 1.500 baris; (3) top_toko memilih 10 toko terbaik. Setiap tahap dapat diuji langsung dengan mengganti SELECT akhir menjadi SELECT * FROM nama_cte. Latihan: Jika ada 3 CTE berantai (C1, C2, C3), bolehkah C1 membaca C2? Jawaban: Tidak boleh (kecuali dalam konteks saling-rujuk tertentu yang tidak didukung standar SQL); ketergantungan wajib mengalir dari atas ke bawah.</p>
<h4>Batas Cakupan</h4><p>Fokus pada penyusunan Chained CTE untuk analisis data.</p>
<h4>Keterkaitan</h4><p>Memfasilitasi debugging langkah demi langkah pada Bab 19A.</p>
<h4>Kesalahan umum</h4><p>Menulis kata kunci WITH berulang kali di depan setiap CTE kedua dan ketiga alih-alih memisahkannya dengan tanda koma.</p>
<p><strong>Sumber:</strong> PostgreSQL Documentation: WITH Queries; Simon Holywell, SQL Style Guide</p>
</details>
<details>
<summary><h3>C. Materialisasi CTE (MATERIALIZED vs NOT MATERIALIZED / Inline Folding)</h3></summary>
<p><strong>Catatan:</strong> Fokus pada perbedaan perilaku optimizer terhadap CTE (dieksekusi sebagai pagar optimasi atau digabung langsung ke kueri utama).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu mengendalikan materialisasi CTE di PostgreSQL 12+ agar predikat WHERE dari luar tetap bisa didorong masuk (predicate pushdown).</p>
<h4>Poin bahasan</h4>
<ul>
<li>Sejarah optimization fence: pada PostgreSQL &lt; 12, seluruh CTE selalu dimaterialisasi (dihitung penuh lebih dulu ke buffer memori/temp), menghalangi predicate pushdown dari kueri luar.</li>
<li>Perilaku PostgreSQL 12+: CTE yang tidak rekursif dan hanya dirujuk 1 kali otomatis di-inline (NOT MATERIALIZED) oleh optimizer.</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Inline Folding (NOT MATERIALIZED): predikat WHERE luar didorong ke dalam definisi CTE; MATERIALIZED: CTE dievaluasi penuh sekali.</p>
<h4>Rumus &amp; prosedur</h4><p>1) Biarkan default optimizer bekerja untuk CTE standar. 2) Tambahkan MATERIALIZED hanya jika CTE sangat mahal dan dirujuk &gt;= 2 kali di kueri utama. 3) Tambahkan NOT MATERIALIZED jika CTE dirujuk beberapa kali namun tiap pemanggil hanya butuh subset kecil baris via filter.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: CTE 'semua_trx' membaca 5.000.000 baris, lalu kueri luar memfilter 'WHERE user_id = 42' (hanya 15 baris). Jika dimaterialisasi paksa, database memproses 5.000.000 baris sebelum menyaring; jika NOT MATERIALIZED (inline), filter user_id = 42 didorong ke dalam dan hanya membaca 15 baris (penghematan 99,9997%). Latihan: Kapan kata kunci MATERIALIZED justru menguntungkan? Jawaban: Ketika CTE melakukan agregasi berat menghasilkan 100 baris dan dirujuk 4 kali di kueri luar, sehingga cukup dihitung 1 kali.</p>
<h4>Batas Cakupan</h4><p>Fokus pada semantik materialisasi CTE di PostgreSQL 12+ dan MySQL 8.0+.</p>
<h4>Keterkaitan</h4><p>Menghubungkan desain CTE Bab 12A–12B dengan prinsip sargability Bab 17B.</p>
<h4>Kesalahan umum</h4><p>Menganggap CTE selalu lebih cepat atau selalu lebih lambat daripada subquery tanpa memahami apakah optimizer melakukan inline atau materialisasi.</p>
<p><strong>Sumber:</strong> PostgreSQL 12+ Documentation: CTE Materialization (WITH ... AS [NOT] MATERIALIZED)</p>
</details>
<details>
<summary><h3>D. WITH RECURSIVE: Anchor Member, Recursive Member, dan UNION ALL</h3></summary>
<p><strong>Catatan:</strong> Fokus pada struktur CTE rekursif untuk membangkitkan deret angka/tanggal maupun menelusuri relasi pohon bertingkat.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu menulis kueri WITH RECURSIVE yang memiliki kondisi terminasi jelas menggunakan Anchor Member dan Recursive Member.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Struktur wajib: WITH RECURSIVE r AS (Anchor_Query UNION [ALL] Recursive_Query) SELECT * FROM r.</li>
<li>Mekanisme Working Table: (1) jalankan Anchor, simpan ke working table dan hasil; (2) jalankan Recursive terhadap working table; (3) ulangi hingga working table kosong.</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>R_0 = Anchor; R_{k+1} = Recursive(R_k); Hasil = union_{k=0}^m R_k hingga R_{m+1} = empty.</p>
<h4>Rumus &amp; prosedur</h4><p>1) Tulis Anchor Member sebagai titik awal (mis. n = 1 atau node akar parent_id IS NULL). 2) Tulis UNION ALL lalu Recursive Member yang merujuk nama CTE dan mengubah nilai menuju kondisi berhenti (mis. WHERE n &lt; 10). 3) Selalu uji batas terminasi pada dataset kecil.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Membangkitkan deret angka 1 s.d. 5: Anchor 'SELECT 1 AS n' UNION ALL 'SELECT n + 1 FROM deret WHERE n &lt; 5'. Iterasi: R0={1}, R1={2}, R2={3}, R3={4}, R4={5}, R5=kosong -&gt; berhenti (5 baris). Latihan: Jika Anchor menghasilkan 1 baris tanggal '2026-12-01' dan Recursive menambah 1 hari dengan syarat 'WHERE tgl &lt; '2026-12-07'', berapa total baris yang dihasilkan? Jawaban: 7 baris (tanggal 1 s.d. 7 Desember 2026).</p>
<h4>Batas Cakupan</h4><p>Fokus pada WITH RECURSIVE di SQL standar; algoritma graf skala besar di luar relasional dibahas di Buku 10 (Neo4j).</p>
<h4>Keterkaitan</h4><p>Memperluas SELF JOIN kedalaman tetap Bab 8E ke kedalaman dinamis.</p>
<p><strong>Sumber:</strong> PostgreSQL Documentation: Recursive Queries; ISO/IEC 9075 Feature T131</p>
</details>
<details>
<summary><h3>E. Traversing Struktur Pohon/BOM dan Pencegahan Siklus Tak Terbatas</h3></summary>
<p><strong>Catatan:</strong> Fokus pada aplikasi nyata WITH RECURSIVE pada bagan organisasi atau Bill of Materials (BOM) beserta pengaman anti-siklus.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu menelusuri struktur pohon multi-level, menghitung jalur hierarki (path), serta mencegah infinite loop pada data yang mengandung siklus.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Pola Tree Traversal: melacak level kedalaman (depth + 1) dan jalur breadcrumb (path || ' -&gt; ' || nama) dari akar hingga daun.</li>
<li>Perhitungan agregasi berjenjang (mis. total biaya komponen pada Bill of Materials dengan mengalikan kuantitas induk x anak).</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Deteksi Siklus: is_cycle = (next_id in visited_path_array); Terminasi paksa: depth &lt;= D_max.</p>
<h4>Rumus &amp; prosedur</h4><p>1) Simpan array atau string ID yang sudah dikunjungi (ARRAY[id] AS path) di Anchor. 2) Di bagian rekursif, tambahkan syarat 'AND NOT (anak.id = ANY(induk.path))' dan 'AND induk.depth &lt; 15'. 3) Urutkan hasil berdasarkan kolom path agar tampilan berstruktur seperti pohon.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Bagan organisasi kedalaman 4 tingkat dengan 1 CEO, 3 VP, 9 Manajer, dan 27 Staf. WITH RECURSIVE mulai dari CEO (depth=1) menelusuri seluruh 1 + 3 + 9 + 27 = 40 karyawan dalam 4 iterasi. Jika ada data rusak di mana staf menunjuk CEO sebagai bawahannya, syarat 'NOT (id = ANY(path))' menghentikan putaran pada iterasi ke-5. Latihan: Jika 1 Sepeda butuh 2 Roda dan 1 Roda butuh 36 Jari-jari, berapa total Jari-jari untuk 5 Sepeda yang dihitung rekursif? Jawaban: 5 x 2 x 36 = 360 Jari-jari.</p>
<h4>Batas Cakupan</h4><p>Fokus pada traversal pohon/BOM di SQL relasional; untuk graf jejaring kompleks jutaan node gunakan Graph DB (Buku 10).</p>
<h4>Keterkaitan</h4><p>Digunakan langsung pada studi kasus HRIS Bab 18C.</p>
<h4>Kesalahan umum</h4><p>Menulis WITH RECURSIVE pada data relasi berpotensi siklus tanpa pelacak path maupun batas kedalaman.</p>
<p><strong>Sumber:</strong> PostgreSQL 14+ Documentation: SEARCH and CYCLE Clauses in Recursive Queries</p>
</details>
</details>
<details>
<summary><h2>Bab 13: Window Functions Dasar: OVER, PARTITION BY, dan Pemeringkatan</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas fungsi analitik jendela (Window Functions) yang melakukan komputasi lintas baris tanpa melipat baris asli, mulai dari OVER(), PARTITION BY, hingga fungsi pemeringkatan dan kuantil.</p>
<details>
<summary><h3>A. Perbedaan Fundamental GROUP BY (Melipat Baris) vs Window Function (Mempertahankan Baris)</h3></summary>
<p><strong>Catatan:</strong> Fokus pada perubahan paradigma dari agregasi per kelompok yang menyusutkan jumlah baris ke perhitungan jendela yang mempertahankan detail setiap baris.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu memilih antara GROUP BY dan Window Function serta memahami mengapa keduanya dapat dipakai bersamaan dalam satu kueri.</p>
<h4>Poin bahasan</h4>
<ul>
<li>GROUP BY mengubah N baris menjadi G baris (1 baris per grup), menghilangkan akses langsung ke detail transaksi individu.</li>
<li>Window Function (fungsi(...) OVER (...)) menghitung nilai agregat atau peringkat di atas sekelompok baris terkait sambil TETAP mempertahankan seluruh N baris asli.</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>|Hasil GROUP BY| = G &lt;= N; |Hasil Window Function| = N (kecuali ada GROUP BY pada kueri yang sama).</p>
<h4>Rumus &amp; prosedur</h4><p>1) Tanyakan: apakah output laporan butuh 1 baris per kategori (GROUP BY) atau tetap menampilkan tiap transaksi beserta total kategorinya (Window Function)? 2) Jika butuh keduanya, kelompokkan lebih dulu dengan GROUP BY lalu bungkus agregat dengan OVER().</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Tabel berisi 4 transaksi penjualan di 2 kategori (Elektronik: 2jt, 3jt; Pakaian: 1jt, 4jt). GROUP BY kategori menghasilkan 2 baris (5jt, 5jt). Sebaliknya, 'SELECT id, kategori, nilai, SUM(nilai) OVER (PARTITION BY kategori) FROM trx' tetap mengembalikan 4 baris dengan kolom total kategori (5jt) menempel di setiap baris. Latihan: Berapa baris keluaran jika tabel punya 1.000 baris dan kita menjalankan SELECT id, AVG(harga) OVER () FROM produk? Jawaban: Tetap 1.000 baris.</p>
<h4>Batas Cakupan</h4><p>Fokus pada konsep dasar Window Function; framing jendela dan LAG/LEAD dibahas di Bab 14.</p>
<h4>Keterkaitan</h4><p>Menghubungkan agregasi Bab 5 dan urutan evaluasi Bab 1C ke seluruh analisis Bab 13–15.</p>
<h4>Kesalahan umum</h4><p>Membuat CTE terpisah hanya untuk menghitung total keseluruhan lalu melakukan CROSS JOIN ke tabel asli padahal cukup menulis SUM(x) OVER ().</p>
<p><strong>Sumber:</strong> PostgreSQL Documentation: 3.5. Window Functions; ISO/IEC 9075 Feature T611</p>
</details>
<details>
<summary><h3>B. Klausa OVER (PARTITION BY ... ORDER BY ...) dan Urutan Evaluasinya setelah HAVING</h3></summary>
<p><strong>Catatan:</strong> Fokus pada anatomi klausa OVER() dan aturan bahwa Window Function hanya boleh muncul di SELECT atau ORDER BY.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu mengonfigurasi partisi serta urutan internal OVER() dan membungkusnya di CTE/subquery saat ingin menyaring hasilnya.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Tiga komponen OVER: PARTITION BY (membagi baris menjadi kelompok tanpa melipatnya), ORDER BY (mengurutkan baris di dalam tiap partisi), dan Frame Clause (Bab 14B).</li>
<li>OVER () kosong berarti seluruh baris hasil kueri dianggap sebagai satu partisi tunggal.</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Urutan: WHERE -&gt; GROUP BY -&gt; HAVING -&gt; WINDOW -&gt; SELECT -&gt; ORDER BY.</p>
<h4>Rumus &amp; prosedur</h4><p>1) Tentukan kolom pengelompokan jendela pada PARTITION BY. 2) Tambahkan ORDER BY jika fungsi membutuhkan urutan (seperti RANK atau running sum). 3) Untuk menyaring hasil Window Function (mis. rn &lt;= 3), bungkus di CTE lalu saring di SELECT luar.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Kueri 'SELECT nama, divisi, gaji, RANK() OVER (PARTITION BY divisi ORDER BY gaji DESC) AS rnk FROM pegawai' gagal jika ditambah 'WHERE rnk = 1' di blok yang sama. Solusinya bungkus di CTE 'WITH ranked AS (...)' lalu tulis 'SELECT * FROM ranked WHERE rnk = 1'. Latihan: Jika ada 50 baris yang tersebar di 5 kota (masing-masing 10 baris), berapa partisi yang dibentuk oleh OVER (PARTITION BY kota) dan berapa jumlah total baris hasilnya? Jawaban: 5 partisi, total output tetap 50 baris.</p>
<h4>Batas Cakupan</h4><p>Fokus pada OVER() dan cakupan klausa; fitur QUALIFY dibahas ringkas pada dialek Bab 15C/17D.</p>
<h4>Keterkaitan</h4><p>Menjadi dasar seluruh fungsi Bab 13C–13E dan Bab 14.</p>
<h4>Kesalahan umum</h4><p>Mencoba memfilter hasil ROW_NUMBER() atau RANK() langsung di klausa WHERE atau HAVING pada tingkat SELECT yang sama.</p>
<p><strong>Sumber:</strong> PostgreSQL Documentation: Window Function Calls; DuckDB/Snowflake QUALIFY Clause</p>
</details>
<details>
<summary><h3>C. Fungsi Peringkat: ROW_NUMBER(), RANK(), dan DENSE_RANK()</h3></summary>
<p><strong>Catatan:</strong> Fokus pada perbedaan perilaku tiga fungsi pemeringkatan standar SQL ketika menghadapi nilai yang sama (tie).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu memilih antara ROW_NUMBER, RANK, dan DENSE_RANK sesuai aturan bisnis kompetisi, gaji, atau deduplikasi.</p>
<h4>Poin bahasan</h4>
<ul>
<li>ROW_NUMBER(): selalu memberi nomor unik berurutan (1, 2, 3, 4) tanpa peduli adanya nilai seri (butuh tie-breaker unik di ORDER BY agar deterministik).</li>
<li>RANK(): memberi nomor sama pada nilai seri dan MELOMPATI angka berikutnya (1, 2, 2, 4 — seperti peringkat Olimpiade).</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Untuk nilai seri ke-2 &amp; ke-3: ROW_NUMBER -&gt; (1,2,3,4); RANK -&gt; (1,2,2,4); DENSE_RANK -&gt; (1,2,2,3).</p>
<h4>Rumus &amp; prosedur</h4><p>1) Gunakan ROW_NUMBER() untuk paginasi, nomor urut baris, atau deduplikasi (mengambil tepat 1 baris per grup). 2) Gunakan DENSE_RANK() untuk mencari 'Top-N nilai unik terbesar' per kategori. 3) Gunakan RANK() untuk peringkat kompetisi resmi.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Empat siswa mendapat nilai [95, 90, 90, 85]. Hasilnya: ROW_NUMBER = [1, 2, 3, 4]; RANK = [1, 2, 2, 4]; DENSE_RANK = [1, 2, 2, 3]. Latihan: Jika ada 5 produk dengan penjualan [100, 100, 80, 80, 60] dan kita memfilter WHERE d_rank &lt;= 2 menggunakan DENSE_RANK(), berapa baris produk yang keluar? Jawaban: 4 produk (dua produk bernilai 100 di peringkat 1, dan dua produk bernilai 80 di peringkat 2).</p>
<h4>Batas Cakupan</h4><p>Fokus pada fungsi pemeringkatan Window Function; perbandingan dengan WITH TIES dibahas di Bab 3D.</p>
<h4>Keterkaitan</h4><p>Digunakan langsung pada pola deduplikasi Bab 15C dan analitik e-commerce Bab 18A.</p>
<h4>Kesalahan umum</h4><p>Memakai ROW_NUMBER() tanpa kolom tie-breaker unik di ORDER BY untuk mengambil pemenang kategori, sehingga hasil bisa berubah acak.</p>
<p><strong>Sumber:</strong> PostgreSQL Documentation: General-Purpose Window Functions (ROW_NUMBER, RANK, DENSE_RANK)</p>
</details>
<details>
<summary><h3>D. Distribusi Kuantil dengan NTILE(n) dan Persentil (PERCENT_RANK, CUME_DIST)</h3></summary>
<p><strong>Catatan:</strong> Fokus pada pembagian data ke dalam ember berukuran seimbang (kuartil/desil) serta perhitungan posisi relatif persentil.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu mengelompokkan pelanggan ke dalam segmen kuartil/desil (RFM analysis) menggunakan NTILE dan membaca skor persentil.</p>
<h4>Poin bahasan</h4>
<ul>
<li>NTILE(n): membagi partisi terurut menjadi n bucket bernomor 1..n sedekat mungkin sama besar; sisa pembagian didistribusikan 1 per bucket mulai dari bucket 1.</li>
<li>PERCENT_RANK(): peringkat relatif dari 0 hingga 1 dengan rumus (rank - 1) / (total_rows - 1) (baris pertama = 0).</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>NTILE(n) untuk N baris: q = floor(N/n), r = N mod n -&gt; r bucket pertama berisi (q+1) baris, sisanya q baris; PERCENT_RANK = (r - 1)/(N - 1).</p>
<h4>Rumus &amp; prosedur</h4><p>1) Urutkan metrik terlebih dahulu di dalam OVER (ORDER BY total_belanja DESC). 2) Panggil NTILE(4) untuk kuartil atau NTILE(5) untuk skor RFM 1–5. 3) Hati-hati pada nilai seri: NTILE dapat memisahkan dua baris bernilai sama ke bucket berbeda.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Terdapat N = 10 pelanggan dibagi dengan NTILE(4). Karena 10 / 4 = 2 sisa 2, maka bucket 1 berisi 3 baris, bucket 2 berisi 3 baris, bucket 3 berisi 2 baris, dan bucket 4 berisi 2 baris. Latihan: Hitung PERCENT_RANK dan CUME_DIST untuk baris peringkat ke-3 (tanpa seri) dari N = 5 baris. Jawaban: PERCENT_RANK = (3 - 1) / (5 - 1) = 2 / 4 = 0,50; CUME_DIST = 3 / 5 = 0,60.</p>
<h4>Batas Cakupan</h4><p>Fokus pada fungsi distribusi jendela SQL; fungsi agregat persentil diskrit PERCENTILE_CONT dibahas sekilas sesuai kebutuhan.</p>
<h4>Keterkaitan</h4><p>Mendukung segmentasi pelanggan pada aplikasi bisnis Bab 18.</p>
<p><strong>Sumber:</strong> PostgreSQL Documentation: Window Functions (NTILE, PERCENT_RANK, CUME_DIST)</p>
</details>
<details>
<summary><h3>E. Klausa WINDOW w AS (...) untuk Menghindari Pengulangan Definisi Partisi</h3></summary>
<p><strong>Catatan:</strong> Fokus pada penyederhanaan sintaksis ketika beberapa fungsi jendela berbagi partisi dan pengurutan yang sama.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu memakai klausa WINDOW bernama untuk menjaga kebersihan kode dan mengurangi risiko inkonsistensi definisi jendela.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Masalah pengulangan: menulis 'OVER (PARTITION BY divisi ORDER BY tgl)' sebanyak 5 kali pada 5 kolom di SELECT sangat rentan salah ketik saat diedit.</li>
<li>Sintaksis standar SQL: mendefinisikan WINDOW w AS (PARTITION BY divisi ORDER BY tgl) setelah HAVING dan memanggilnya dengan OVER w.</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>SELECT f1() OVER w, f2() OVER w FROM tbl ... WINDOW w AS (PARTITION BY p ORDER BY o);</p>
<h4>Rumus &amp; prosedur</h4><p>1) Cek apakah ada &gt;= 2 fungsi jendela dengan klausa OVER(...) identik di satu SELECT. 2) Ekstrak definisi ke klausa WINDOW w AS (...) di bawah WHERE/HAVING. 3) Ganti semua OVER(...) berulang menjadi OVER w.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Kueri menampilkan total_kumulatif, rata_rata_berjalan, dan peringkat per cabang. Dengan 'WINDOW w AS (PARTITION BY cabang ORDER BY bulan)', ketiga fungsi cukup ditulis 'SUM(omzet) OVER w, AVG(omzet) OVER w, ROW_NUMBER() OVER w' (menghemat ~120 karakter duplikasi dan menjamin konsistensi partisi). Latihan: Di mana posisi sah klausa WINDOW w AS (...) dalam urutan penulisan SQL? Jawaban: Setelah klausa HAVING (atau WHERE/FROM jika tidak ada GROUP BY) dan sebelum ORDER BY.</p>
<h4>Batas Cakupan</h4><p>Fokus pada fitur penamaan WINDOW di PostgreSQL, MySQL 8.0+, dan SQLite 3.25+.</p>
<h4>Keterkaitan</h4><p>Melengkapi penulisan seluruh fungsi Bab 13 dan Bab 14 secara lebih rapi.</p>
<h4>Kesalahan umum</h4><p>Menulis klausa WINDOW w AS (...) di bawah ORDER BY sehingga ditolak oleh parser SQL.</p>
<p><strong>Sumber:</strong> PostgreSQL Documentation: 3.5. Window Functions (WINDOW Clause); ISO/IEC 9075</p>
</details>
</details>
<details>
<summary><h2>Bab 14: Window Functions Lanjutan: LAG, LEAD, dan Window Frame</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas navigasi antar-baris (LAG/LEAD/FIRST_VALUE/LAST_VALUE), kendali batas bingkai (ROWS vs RANGE vs GROUPS), perhitungan running total dan moving average, serta analisis sesi.</p>
<details>
<summary><h3>A. Navigasi Antar-Baris dengan LAG(), LEAD(), FIRST_VALUE(), dan LAST_VALUE()</h3></summary>
<p><strong>Catatan:</strong> Fokus pada pembacaan nilai dari baris sebelumnya/berikutnya tanpa perlu melakukan SELF JOIN yang mahal.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu menghitung selisih antar-periode (MoM/YoY) dan durasi antar-event menggunakan LAG dan LEAD.</p>
<h4>Poin bahasan</h4>
<ul>
<li>LAG(col, offset, default) untuk membaca nilai k baris sebelum baris saat ini; LEAD(col, offset, default) untuk k baris sesudahnya.</li>
<li>Parameter ketiga (default): mengisi nilai fallback (mis. 0 atau col) saat berada di baris pertama (LAG) atau terakhir (LEAD) agar tidak menjadi NULL.</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>LAG(x, 1) pada baris i membaca x_{i-1}; Pertumbuhan = (x_i - LAG(x_i, 1)) / NULLIF(LAG(x_i, 1), 0).</p>
<h4>Rumus &amp; prosedur</h4><p>1) Pastikan ORDER BY di dalam OVER(...) unik dan kronologis. 2) Gunakan LAG(nilai, 1) untuk membandingkan baris kini dengan baris sebelumnya. 3) Gunakan LEAD(waktu, 1) untuk melihat waktu kejadian berikutnya pada sesi pengguna.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Pendapatan bulanan Jan=100jt, Feb=125jt, Mar=150jt. 'LAG(pendapatan, 1) OVER (ORDER BY bulan)' menghasilkan [NULL, 100jt, 125jt], sehingga selisih bulan Feb = 125 - 100 = +25jt (+25%) dan Mar = 150 - 125 = +25jt (+20%). Latihan: Jika ada 3 baris bernilai [10, 20, 30], apa hasil ekspresi 'LEAD(nilai, 2, -1) OVER (ORDER BY nilai)'? Jawaban: [30, -1, -1] (baris ke-1 melihat 2 langkah ke depan = 30; baris ke-2 dan ke-3 melampaui batas sehingga kembali ke default -1).</p>
<h4>Batas Cakupan</h4><p>Fokus pada fungsi navigasi nilai jendela; jebakan default frame pada LAST_VALUE dibahas khusus di Bab 14D.</p>
<h4>Keterkaitan</h4><p>Menggantikan pola SELF JOIN perbandingan baris Bab 8E secara jauh lebih efisien (1 kali scan).</p>
<h4>Kesalahan umum</h4><p>Lupa menyertakan PARTITION BY user_id saat menghitung LAG(timestamp), sehingga event pertama User B dibandingkan dengan event terakhir User A.</p>
<p><strong>Sumber:</strong> PostgreSQL Documentation: Window Functions (LAG, LEAD, FIRST_VALUE, LAST_VALUE)</p>
</details>
<details>
<summary><h3>B. Anatomi Window Frame: ROWS vs RANGE vs GROUPS</h3></summary>
<p><strong>Catatan:</strong> Fokus pada perbedaan tiga mode bingkai jendela (ROWS, RANGE, GROUPS) dalam menentukan baris mana saja yang masuk ke perhitungan agregat.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu memilih mode frame yang tepat untuk rata-rata bergerak berbasis jumlah baris (ROWS) vs berbasis rentang waktu/nilai (RANGE).</p>
<h4>Poin bahasan</h4>
<ul>
<li>ROWS BETWEEN ... AND ...: menghitung batas berdasarkan posisi fisik baris (mis. 6 baris sebelumnya hingga baris saat ini).</li>
<li>RANGE BETWEEN ... AND ...: menghitung batas berdasarkan nilai kolom ORDER BY (mis. semua baris dalam rentang 7 hari terakhir, atau menyatukan seluruh baris dengan nilai ORDER BY kembar).</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Frame Syntax: {ROWS | RANGE | GROUPS} BETWEEN frame_start AND frame_end; Nilai batas: UNBOUNDED PRECEDING, N PRECEDING, CURRENT ROW, N FOLLOWING, UNBOUNDED FOLLOWING.</p>
<h4>Rumus &amp; prosedur</h4><p>1) Gunakan ROWS untuk moving average jumlah titik tetap (mis. 7 baris). 2) Gunakan RANGE BETWEEN INTERVAL '6 days' PRECEDING AND CURRENT ROW ketika ada hari kosong tanpa transaksi pada deret waktu. 3) Pahami bahwa default saat ORDER BY ada adalah RANGE BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Terdapat 4 baris dengan (tgl, nilai): (1 Des, 10), (2 Des, 20), (2 Des, 30), (3 Des, 40). Dengan 'ROWS BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW', baris kedua (2 Des, 20) berjumlah 10+20=30 dan baris ketiga (2 Des, 30) berjumlah 10+20+30=60. Dengan 'RANGE' (default), kedua baris 2 Des dianggap setara sehingga keduanya menghasilkan 60! Latihan: Jika sebuah deret punya tanggal 1, 2, 5 Des (tanggal 3 &amp; 4 kosong), berapa baris yang masuk ke window tanggal 5 Des dengan ROWS 2 PRECEDING vs RANGE INTERVAL '2 days' PRECEDING? Jawaban: ROWS 2 PRECEDING mengambil 3 baris (1, 2, 5 Des); RANGE 2 days hanya mengambil 1 baris (5 Des) karena 1 dan 2 Des lebih dari 2 hari sebelumnya.</p>
<h4>Batas Cakupan</h4><p>Fokus pada spesifikasi frame Window Function.</p>
<h4>Keterkaitan</h4><p>Menjadi kunci memahami running total (Bab 14C) dan jebakan LAST_VALUE (Bab 14D).</p>
<h4>Kesalahan umum</h4><p>Menggunakan default frame (RANGE) pada running total padahal ada tanggal kembar tanpa tie-breaker unik, sehingga dua transaksi di hari yang sama menampilkan total berjalan identik.</p>
<p><strong>Sumber:</strong> PostgreSQL Documentation: 4.2.8. Window Function Calls (Frame Specification)</p>
</details>
<details>
<summary><h3>C. Perhitungan Running Total dan Moving Average</h3></summary>
<p><strong>Catatan:</strong> Fokus pada implementasi total kumulatif (running total) dan rata-rata bergerak (moving average) pada data deret waktu.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu menulis kueri running total yang deterministik serta moving average 7-hari/30-hari yang akurat.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Running Total standar: SUM(nominal) OVER (PARTITION BY akun ORDER BY tgl, id ROWS BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW).</li>
<li>Moving Average N titik: AVG(nilai) OVER (ORDER BY tgl ROWS BETWEEN 6 PRECEDING AND CURRENT ROW) untuk jendela 7 titik termasuk hari ini.</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>7-Day Moving Avg (inklusif hari ini) = ROWS BETWEEN 6 PRECEDING AND CURRENT ROW (total 1 + 6 = 7 baris).</p>
<h4>Rumus &amp; prosedur</h4><p>1) Tambahkan tie-breaker unik (id) di ORDER BY lalu pakai ROWS BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW untuk running total. 2) Untuk rata-rata bergerak N periode, pakai (N - 1) PRECEDING AND CURRENT ROW.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Saldo awal = 0 dengan mutasi harian [+100, +250, -50, +400]. Running total menghasilkan [100, 350, 300, 700]. Moving average 3-hari (ROWS BETWEEN 2 PRECEDING AND CURRENT ROW) pada hari ke-3 = (100 + 250 - 50) / 3 = 100, dan hari ke-4 = (250 - 50 + 400) / 3 = 200. Latihan: Untuk menghitung rata-rata bergerak 30 titik termasuk hari ini, berapa angka PRECEDING yang harus ditulis? Jawaban: 29 PRECEDING AND CURRENT ROW.</p>
<h4>Batas Cakupan</h4><p>Fokus pada running total &amp; moving average di SQL.</p>
<h4>Keterkaitan</h4><p>Mengaplikasikan spesifikasi frame Bab 14B untuk studi kasus mutasi saldo fintech di Bab 18B.</p>
<h4>Kesalahan umum</h4><p>Menulis ROWS BETWEEN 7 PRECEDING AND CURRENT ROW untuk rata-rata 7 hari, yang sebenarnya menghitung 8 hari (hari ini + 7 hari sebelumnya).</p>
<p><strong>Sumber:</strong> PostgreSQL Documentation: Window Functions; Molinaro (2020), SQL Cookbook</p>
</details>
<details>
<summary><h3>D. Jebakan Default Frame pada LAST_VALUE() dan NTH_VALUE()</h3></summary>
<p><strong>Catatan:</strong> Fokus pada penyebab utama hasil LAST_VALUE() sering keliru (hanya mengembalikan nilai baris saat ini) dan cara memperbaikinya.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu mendiagnosis perilaku default frame RANGE BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW dan menggantinya dengan UNBOUNDED FOLLOWING.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Fakta mengejutkan bagi pemula: ketika ORDER BY ditulis di dalam OVER(...), frame default berakhir di CURRENT ROW, bukan di akhir partisi!</li>
<li>Akibatnya, LAST_VALUE(x) OVER (PARTITION BY p ORDER BY t) hanya mengembalikan x pada baris saat ini (identik dengan x itu sendiri!).</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Default saat ORDER BY ada = RANGE BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW; Perbaikan = ROWS BETWEEN UNBOUNDED PRECEDING AND UNBOUNDED FOLLOWING.</p>
<h4>Rumus &amp; prosedur</h4><p>1) Setiap kali memanggil LAST_VALUE() atau NTH_VALUE() disertai ORDER BY, selalu tuliskan batas akhir UNBOUNDED FOLLOWING secara eksplisit. 2) Pertimbangkan membalik arah ORDER BY dan memakai FIRST_VALUE() agar lebih ringkas.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Gaji di Divisi IT berurutan [5jt, 8jt, 12jt]. Tanpa frame eksplisit, 'LAST_VALUE(gaji) OVER (ORDER BY gaji)' mengembalikan [5jt, 8jt, 12jt] (salah!). Dengan 'ROWS BETWEEN UNBOUNDED PRECEDING AND UNBOUNDED FOLLOWING', hasilnya tepat [12jt, 12jt, 12jt]. Latihan: Bagaimana mendapatkan nilai gaji kedua tertinggi (NTH_VALUE ke-2) untuk seluruh baris di divisi? Jawaban: NTH_VALUE(gaji, 2) OVER (PARTITION BY div ORDER BY gaji DESC ROWS BETWEEN UNBOUNDED PRECEDING AND UNBOUNDED FOLLOWING).</p>
<h4>Batas Cakupan</h4><p>Fokus pada batas frame pada LAST_VALUE() dan NTH_VALUE().</p>
<h4>Keterkaitan</h4><p>Memperjelas konsekuensi praktis dari aturan frame Bab 14B.</p>
<p><strong>Sumber:</strong> PostgreSQL Documentation: Window Functions (FIRST_VALUE / LAST_VALUE Frame Caveat)</p>
</details>
<details>
<summary><h3>E. Analisis Kohort, Retensi, dan Selisih Waktu Antar-Event (Sessionization)</h3></summary>
<p><strong>Catatan:</strong> Fokus pada pola analitik berbasis waktu untuk mengelompokkan rangkaian klik pengguna menjadi sesi terpisah menggunakan LAG dan SUM() OVER.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu merancang kueri sessionization (batas timeout 30 menit) dan menghitung indeks minggu retensi kohort.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Algoritma Sessionization SQL (3 langkah): (1) hitung selisih waktu dari event sebelumnya memakai LAG(ts); (2) beri tanda 1 jika selisih &gt; 30 menit (atau NULL) dan 0 jika &lt;= 30 menit; (3) lakukan SUM(flag) OVER (PARTITION BY user_id ORDER BY ts) untuk membentuk session_id.</li>
<li>Perhitungan Cohort Retention: menentukan cohort_month = MIN(DATE_TRUNC('month', tgl)) OVER (PARTITION BY user_id) lalu menghitung selisih bulan aktivitas.</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>is_new_session = CASE WHEN ts - LAG(ts) &gt; INTERVAL '30 min' OR LAG(ts) IS NULL THEN 1 ELSE 0 END; session_id = SUM(is_new_session) OVER (...).</p>
<h4>Rumus &amp; prosedur</h4><p>1) Hitung gap waktu antar-event per pengguna dengan LAG. 2) Tetapkan threshold timeout sesi (mis. 30 menit). 3) Jumlahkan bendera sesi baru secara kumulatif dengan SUM() OVER untuk melabeli setiap event dengan nomor sesi.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Pengguna U1 memiliki log klik pada [10:00, 10:12, 10:25, 11:10, 11:20]. Gap ke-1..5 adalah [NULL, 12m, 13m, 45m, 10m]. Flag sesi baru (&gt;30m) = [1, 0, 0, 1, 0]. Running SUM(flag) memberi session_id = [1, 1, 1, 2, 2] -&gt; terbentuk 2 sesi! Latihan: Jika ambang batas sesi diubah menjadi 15 menit pada log di atas, berapa sesi yang terbentuk? Jawaban: Tetap 2 sesi (karena 12m &lt;= 15m, 13m &lt;= 15m, 45m &gt; 15m, 10m &lt;= 15m).</p>
<h4>Batas Cakupan</h4><p>Fokus pada logika sessionization dan kohort dalam SQL SELECT.</p>
<h4>Keterkaitan</h4><p>Menggabungkan LAG (Bab 14A) dan Running Total (Bab 14C) serta dipakai pada studi kasus Bab 18E.</p>
<h4>Kesalahan umum</h4><p>Mengelompokkan sesi berdasarkan jam kalender (DATE_TRUNC('hour', ts)) yang memotong sesi aktif pukul 10:55–11:05 menjadi dua sesi terpisah.</p>
<p><strong>Sumber:</strong> Mode Analytics / PostgreSQL Sessionization &amp; Cohort Analysis Patterns</p>
</details>
</details>
<details>
<summary><h2>Bab 15: Pola Kueri Analitik: Pivoting, Deduplikasi, dan Gaps-and-Islands</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas lima pola klasik SQL tingkat menengah-lanjut: mengubah baris ke kolom (pivoting), kolom ke baris (unpivoting), deduplikasi deterministik, deteksi celah/rentang berurutan, dan analisis Pareto 80/20.</p>
<details>
<summary><h3>A. Pivoting Baris-ke-Kolom (Cross-Tab) Portabel dengan Agregasi Kondisional</h3></summary>
<p><strong>Catatan:</strong> Fokus pada transformasi data panjang (long format) menjadi tabel lebar (wide cross-tab) secara portabel di seluruh RDBMS.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu membuat laporan matriks bulanan atau per kategori menggunakan agregasi kondisional tanpa bergantung pada sintaks PIVOT proprietary.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Keterbatasan sintaksis PIVOT (hanya di SQL Server/Oracle) dan crosstab() (ekstensi tablefunc PostgreSQL).</li>
<li>Pola portabel universal: GROUP BY dimensi_baris + SUM(CASE WHEN dimensi_kolom = 'Nilai' THEN metrik ELSE 0 END) AS Nilai.</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Wide_Cell(r, c) = sum_{t: row=r and col=c} t.val.</p>
<h4>Rumus &amp; prosedur</h4><p>1) Tetapkan kolom yang menjadi baris (mis. nama_produk) di GROUP BY. 2) Untuk setiap nilai kolom pivot yang diinginkan (mis. Q1..Q4), buat satu ekspresi SUM(CASE WHEN kuartal = 'Q1' THEN omzet ELSE 0 END). 3) Tambahkan total baris di kolom paling kanan.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: 6 baris transaksi produk A dan B selama Q1–Q2 (A-Q1=10jt, A-Q2=15jt, B-Q1=8jt, B-Q2=12jt) dipivot menjadi 2 baris x 4 kolom: Produk A (Q1=10jt, Q2=15jt, Total=25jt) dan Produk B (Q1=8jt, Q2=12jt, Total=20jt). Latihan: Jika ada 12 bulan (Jan–Des) dan 500 produk, berapa sel yang dihasilkan tabel pivot? Jawaban: 500 baris x 12 kolom bulan = 6.000 sel.</p>
<h4>Batas Cakupan</h4><p>Fokus pada pivot statis portabel di SQL; pivot dinamis tanpa batas kolom dilakukan di lapisan BI/aplikasi.</p>
<h4>Keterkaitan</h4><p>Mengoperasionalkan agregasi kondisional Bab 5E untuk penyajian laporan.</p>
<h4>Kesalahan umum</h4><p>Menulis 12 LEFT JOIN terpisah (satu per bulan) hanya untuk membuat tabel 12 kolom bulanan, yang jauh lebih lambat dari 1 kali GROUP BY + CASE WHEN.</p>
<p><strong>Sumber:</strong> Markus Winand, Modern SQL: Pivoting; PostgreSQL Documentation</p>
</details>
<details>
<summary><h3>B. Unpivoting Kolom-ke-Baris dengan UNION ALL atau CROSS JOIN LATERAL (VALUES ...)</h3></summary>
<p><strong>Catatan:</strong> Fokus pada kebalikan pivoting: menormalkan tabel lebar (mis. kolom jan, feb, mar) menjadi format baris panjang (bulan, nilai).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu melakukan unpivoting secara efisien dalam satu kali pemindaian tabel menggunakan CROSS JOIN LATERAL (VALUES ...) atau CROSS APPLY.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Pendekatan dasar UNION ALL: satu SELECT per kolom (mudah dibaca, tetapi memindai tabel sumber k kali jika ada k kolom).</li>
<li>Pendekatan modern 1-scan (PostgreSQL/SQLite/SQL Server): CROSS JOIN LATERAL (VALUES ('Jan', t.jan), ('Feb', t.feb), ('Mar', t.mar)) AS u(bulan, nilai).</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>|Hasil Unpivot| = N_baris x k_kolom (dikurangi sel NULL jika disaring).</p>
<h4>Rumus &amp; prosedur</h4><p>1) Daftar pasangan ('label', nama_kolom) untuk seluruh kolom yang ingin diturunkan menjadi baris. 2) Gunakan CROSS JOIN LATERAL (VALUES ...) di PostgreSQL atau UNION ALL di MySQL versi lama. 3) Tambahkan WHERE u.nilai IS NOT NULL bila nilai kosong tidak perlu disimpan.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Tabel survei berisi 1.000 responden dengan 5 kolom jawaban skor (q1..q5). Dengan CROSS JOIN LATERAL (VALUES ('q1', q1), ..., ('q5', q5)), tabel dibaca hanya 1 kali dan menghasilkan 1.000 x 5 = 5.000 baris (dibanding 5 kali scan pada UNION ALL, hemat 80% I/O baca). Latihan: Jika 20% dari 5.000 sel jawaban bernilai NULL dan kita tambah 'WHERE v.skor IS NOT NULL', berapa baris yang keluar? Jawaban: 5.000 x 80% = 4.000 baris.</p>
<h4>Batas Cakupan</h4><p>Fokus pada unpivoting kueri baca.</p>
<h4>Keterkaitan</h4><p>Melengkapi Bab 15A dan menggunakan teknik LATERAL dari Bab 11E.</p>
<h4>Kesalahan umum</h4><p>Lupa menyaring NULL setelah unpivot saat ingin menghitung rata-rata per kategori, atau tidak memperhatikan bahwa UNION ALL membaca tabel berulang kali.</p>
<p><strong>Sumber:</strong> PostgreSQL Documentation: VALUES Lists &amp; LATERAL; SQL Server UNPIVOT / CROSS APPLY</p>
</details>
<details>
<summary><h3>C. Deduplikasi Data Menggunakan ROW_NUMBER() dan QUALIFY / CTE</h3></summary>
<p><strong>Catatan:</strong> Fokus pada pola standar memilih tepat satu baris pemenang per entitas ketika terdapat catatan duplikat.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu menghapus duplikat secara deterministik di hasil kueri dengan mempertahankan baris terbaru atau paling lengkap.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Pola utama: WITH ranked AS (SELECT *, ROW_NUMBER() OVER (PARTITION BY kunci_unik ORDER BY updated_at DESC, id DESC) AS rn FROM tbl) SELECT * FROM ranked WHERE rn = 1.</li>
<li>Pentingnya tie-breaker deterministik (mis. id DESC) agar jika dua duplikat memiliki timestamp sama, pilihan tetap konsisten.</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Deduplikasi: Pertahankan tupel dengan rn = 1 pada partisi kunci_unik.</p>
<h4>Rumus &amp; prosedur</h4><p>1) Tentukan kolom penentu keunikan entitas untuk PARTITION BY (mis. email atau nomor_ktp). 2) Tentukan aturan pemenang di ORDER BY (mis. terbaru atau status='TERVERIFIKASI' lebih dulu). 3) Saring rn = 1 di CTE luar.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Tabel impor kontak berisi 10.000 baris dengan 1.250 email muncul ganda (rata-rata 2-3 kali). Dengan PARTITION BY LOWER(email) ORDER BY updated_at DESC, id DESC dan filter rn = 1, jumlah baris menyusut menjadi tepat 8.750 baris unik (1.250 baris duplikat tersaring). Latihan: Mengapa memakai DENSE_RANK() = 1 berbahaya untuk deduplikasi? Jawaban: Karena jika dua baris duplikat memiliki updated_at dan nilai urutan sama persis, DENSE_RANK() memberi nilai 1 pada keduanya sehingga duplikat tidak hilang!</p>
<h4>Batas Cakupan</h4><p>Fokus pada deduplikasi saat membaca data dengan SELECT; penghapusan fisik baris duplikat dibahas di Buku 02.</p>
<h4>Keterkaitan</h4><p>Mengaplikasikan ROW_NUMBER() dari Bab 13C dan CTE Bab 12A.</p>
<h4>Kesalahan umum</h4><p>Menggunakan GROUP BY dengan MAX(updated_at) lalu lupa bahwa kolom lain tidak bisa ikut diambil tanpa join ulang, atau memakai RANK() alih-alih ROW_NUMBER().</p>
<p><strong>Sumber:</strong> PostgreSQL Documentation: Window Functions; Molinaro (2020), SQL Cookbook</p>
</details>
<details>
<summary><h3>D. Masalah Gaps and Islands (Menemukan Rentang Berurutan dan Celah Nomor/Tanggal)</h3></summary>
<p><strong>Catatan:</strong> Fokus pada pola klasik SQL untuk mengelompokkan deret tanggal/angka berurutan menjadi interval (Islands) dan mendeteksi nomor urut yang hilang (Gaps).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu memecahkan masalah rentang tanggal login berturut-turut (streak) dan celah nomor faktur hilang dengan metode selisih ROW_NUMBER.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Trik matematis Islands: pada deret terurut berjarak tetap (mis. harian atau integer berurutan), nilai (nilai_atau_tanggal - ROW_NUMBER() OVER (ORDER BY nilai)) bernilai KONSTAN sepanjang satu pulau berurutan!</li>
<li>Mengelompokkan hasil berdasarkan kunci konstan tersebut dengan GROUP BY untuk mendapatkan MIN(tgl) AS mulai, MAX(tgl) AS akhir, dan COUNT(*) AS durasi_hari.</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Kunci Island (integer) = n - ROW_NUMBER() OVER (ORDER BY n); Kunci Island (tanggal) = tgl - (ROW_NUMBER() OVER (ORDER BY tgl) * INTERVAL '1 day').</p>
<h4>Rumus &amp; prosedur</h4><p>1) Pastikan tidak ada duplikat tanggal/angka per pengguna (gunakan DISTINCT atau DENSE_RANK() jika ada duplikat). 2) Hitung kunci grup: tgl - ROW_NUMBER() * 1 hari. 3) GROUP BY user_id, kunci_grup lalu ambil MIN, MAX, dan COUNT(*).</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Pengguna login pada tanggal [1, 2, 3, 6, 7, 10] Desember. ROW_NUMBER = [1, 2, 3, 4, 5, 6]. Selisih (hari - rn) = [0, 0, 0, 2, 2, 4]. Terbentuk 3 pulau streak: (1–3 Des = 3 hari), (6–7 Des = 2 hari), dan (10 Des = 1 hari). Latihan: Pada daftar nomor faktur [101, 102, 105, 106, 110], temukan seluruh celah (gaps) memakai LEAD(). Jawaban: Baris 102 punya LEAD=105 (celah 103–104); baris 106 punya LEAD=110 (celah 107–109).</p>
<h4>Batas Cakupan</h4><p>Fokus pada pola analitik Gaps &amp; Islands di SQL.</p>
<h4>Keterkaitan</h4><p>Menggabungkan ROW_NUMBER (Bab 13C), aritmetika tanggal (Bab 4D), dan LEAD (Bab 14A).</p>
<p><strong>Sumber:</strong> Itzik Ben-Gan, T-SQL Querying: Gaps and Islands; Joe Celko, SQL for Smarties</p>
</details>
<details>
<summary><h3>E. Perhitungan Kontribusi Persentase dan Analisis Pareto 80/20</h3></summary>
<p><strong>Catatan:</strong> Fokus pada penggabungan agregat GROUP BY dengan Window Function untuk menghitung kontribusi bagian terhadap keseluruhan dan kurva kumulatif Pareto.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu menyusun laporan kontribusi persentase dan mengidentifikasi 20% produk penyumbang 80% pendapatan.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Kombinasi GROUP BY + Window Function: SUM(omzet) / SUM(SUM(omzet)) OVER () * 100 untuk menghitung persentase dalam 1 blok kueri.</li>
<li>Persentase Kumulatif Pareto: SUM(SUM(omzet)) OVER (ORDER BY SUM(omzet) DESC ROWS BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW) / SUM(SUM(omzet)) OVER ().</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Share_i = S_i / sum_j S_j; CumShare_i = (sum_{j=1}^i S_j) / sum_{j=1}^M S_j (dengan S_1 &gt;= S_2 &gt;= ...).</p>
<h4>Rumus &amp; prosedur</h4><p>1) Agregasi metrik per item memakai GROUP BY (atau di CTE pertama). 2) Hitung total global dengan SUM(S_i) OVER () dan total kumulatif menurun dengan SUM(S_i) OVER (ORDER BY S_i DESC ROWS UNBOUNDED PRECEDING). 3) Bagi keduanya (pakai NULLIF) untuk mendapat rasio kumulatif.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Lima produk memiliki omzet terurut [50jt, 30jt, 10jt, 6jt, 4jt] (total = 100jt). Kontribusi masing-masing = [50%, 30%, 10%, 6%, 4%] dan kumulatifnya = [50%, 80%, 90%, 96%, 100%]. Dua produk teratas (40% item) menyumbang 80% omzet (Kelas A). Latihan: Jika total omzet 10 kategori = 250jt dan kategori X menyumbang 37,5jt, berapa persentase kontribusinya? Jawaban: (37,5 / 250) x 100% = 15,0%.</p>
<h4>Batas Cakupan</h4><p>Fokus pada perhitungan analitik Pareto di SQL.</p>
<h4>Keterkaitan</h4><p>Menggabungkan materi Bab 4F (NULLIF), Bab 5 (GROUP BY), dan Bab 14C (Running Total).</p>
<h4>Kesalahan umum</h4><p>Menulis SUM(omzet) OVER () tanpa membungkus SUM(omzet) di dalam GROUP BY terlebih dahulu, atau lupa menyertakan ROWS UNBOUNDED PRECEDING saat ada nilai omzet kembar.</p>
<p><strong>Sumber:</strong> PostgreSQL Documentation: Window Functions; Kimball &amp; Ross, The Data Warehouse Toolkit</p>
</details>
</details>
<details>
<summary><h2>Bab 16: Integritas Data dalam Kueri: NULL, Karakter, Waktu, dan Aritmetika</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas jebakan halus tipe data saat menulis SELECT: ringkasan perilaku NULL lintas klausa, presisi NUMERIC vs FLOAT, zona waktu TIMESTAMPTZ, collation teks, dan overflow agregat.</p>
<details>
<summary><h3>A. Penanganan NULL Menyeluruh pada Agregat, JOIN, ORDER BY, dan Operator Logika</h3></summary>
<p><strong>Catatan:</strong> Fokus pada konsistensi semantik NULL di seluruh klausa kueri agar tidak terjadi inkonsistensi angka laporan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu mengaudit satu kueri kompleks dan memprediksi dengan tepat bagaimana NULL diperlakukan pada setiap klausanya.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Peta dua kepribadian NULL di SQL: dalam perbandingan nilai (WHERE, ON, IN, HAVING kondisi) NULL != NULL (UNKNOWN), sedangkan dalam pengelompokan/himpunan (GROUP BY, DISTINCT, UNION, INTERSECT, EXCEPT) seluruh NULL dianggap setara!</li>
<li>Perbedaan dampak NULL di fungsi string (|| vs CONCAT) dan fungsi agregat (COUNT(*) vs COUNT(col), AVG).</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Perbandingan (=, &lt;&gt;, IN): NULL menghasilkan UNKNOWN; Pengelompokan/Himpunan (GROUP BY, DISTINCT, UNION): NULL dianggap sama.</p>
<h4>Rumus &amp; prosedur</h4><p>1) Audit setiap kolom nullable yang dipakai di WHERE, JOIN, GROUP BY, dan SELECT. 2) Jangan pernah meletakkan COALESCE pada kolom kunci di WHERE/JOIN karena merusak sargability (kecuali ekspresi indeks khusus). 3) Gunakan IS DISTINCT FROM bila dua NULL harus dianggap sama saat perbandingan.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Tabel berisi 10 baris: 4 nilai 'A', 3 nilai 'B', dan 3 nilai NULL. 'SELECT DISTINCT kategori' menghasilkan 3 baris ('A', 'B', NULL), 'GROUP BY kategori' menghasilkan 3 grup, 'WHERE kategori &lt;&gt; 'A'' menghasilkan 3 baris ('B'), dan 'COUNT(kategori)' menghasilkan 7. Latihan: Jika ada 2 NULL di Q1 dan 2 NULL di Q2, berapa NULL yang muncul di hasil Q1 UNION Q2 vs Q1 UNION ALL Q2? Jawaban: Q1 UNION Q2 = 1 NULL; Q1 UNION ALL Q2 = 4 NULL.</p>
<h4>Batas Cakupan</h4><p>Merupakan sintesis perilaku NULL lintas seluruh bab Buku 01.</p>
<h4>Keterkaitan</h4><p>Menyatukan materi Bab 2B, 3A, 4A, 5A, 8A, 9C, dan 11C.</p>
<h4>Kesalahan umum</h4><p>Mengubah seluruh NULL menjadi string kosong '' atau angka 0 sebelum agregasi AVG(), sehingga rata-rata nilai survei turun drastis oleh responden yang tidak mengisi.</p>
<p><strong>Sumber:</strong> ISO/IEC 9075 Null Value Semantics; PostgreSQL Documentation</p>
</details>
<details>
<summary><h3>B. Presisi Numerik (NUMERIC/DECIMAL vs FLOAT) pada Perhitungan Keuangan di SELECT</h3></summary>
<p><strong>Catatan:</strong> Fokus pada pencegahan galat pembulatan biner IEEE 754 saat melakukan penjumlahan atau perkalian mata uang di dalam kueri.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu memilih tipe CAST AS NUMERIC/DECIMAL yang tepat untuk perhitungan akuntansi dan menghindari akumulasi galat floating-point.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Mengapa FLOAT / DOUBLE PRECISION (IEEE 754 biner) tidak dapat merepresentasikan angka desimal seperti 0.1 atau 0.2 secara eksak (0.1 + 0.2 = 0.30000000000000004).</li>
<li>Keunggulan NUMERIC(p, s) / DECIMAL(p, s) yang menyimpan digit basis-10 secara eksak.</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>NUMERIC(p, s): p = total digit signifikan (precision), s = digit di belakang koma (scale).</p>
<h4>Rumus &amp; prosedur</h4><p>1) Gunakan tipe NUMERIC/DECIMAL untuk seluruh kolom dan hasil CAST uang/pajak/bunga. 2) Pada perhitungan persentase berantai, pertahankan presisi tinggi di tengah perhitungan dan lakukan ROUND(..., 2) hanya pada tahap akhir.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Menjumlahkan 1.000.000 kali nilai 0.1 dalam DOUBLE PRECISION menghasilkan 100000.00000133288 (melenceng 0.00000133), sedangkan dalam NUMERIC(12,2) menghasilkan tepat 100000.00. Latihan: Jika pajak 11% dari Rp12.345 dihitung sebagai 12345 * 0.11 = 1357.95, berapa hasil CAST(12345 * 0.11 AS NUMERIC(10,0)) di PostgreSQL? Jawaban: 1358 (pembulatan ke bilangan bulat terdekat).</p>
<h4>Batas Cakupan</h4><p>Fokus pada ketepatan tipe numerik saat evaluasi ekspresi SELECT; perancangan skema tabel dibahas di Buku 02.</p>
<h4>Keterkaitan</h4><p>Melengkapi pembahasan fungsi numerik dan pembulatan pada Bab 4C.</p>
<h4>Kesalahan umum</h4><p>Melakukan CAST(harga AS FLOAT) sebelum menghitung SUM atau rasio pajak di kueri laporan keuangan.</p>
<p><strong>Sumber:</strong> PostgreSQL Documentation: Numeric Types (Arbitrary Precision Numbers); IEEE 754 Standard</p>
</details>
<details>
<summary><h3>C. Zona Waktu (TIMESTAMPTZ vs TIMESTAMP) dan Batas Rentang Tanggal Inklusif-Eksklusif</h3></summary>
<p><strong>Catatan:</strong> Fokus pada ketepatan penyaringan laporan harian/bulanan lintas zona waktu (WIB/WITA/WIT vs UTC) dan batas tengah malam.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu mengonversi waktu UTC ke zona lokal (AT TIME ZONE 'Asia/Jakarta') serta menulis filter rentang tanggal tanpa kehilangan data detik terakhir.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Perbedaan TIMESTAMP WITHOUT TIME ZONE vs TIMESTAMPTZ (disimpan dalam UTC dan ditampilkan sesuai zona waktu sesi).</li>
<li>Konversi eksplisit untuk laporan lokal Indonesia: created_at AT TIME ZONE 'Asia/Jakarta' sebelum memanggil DATE_TRUNC('day', ...).</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Half-Open Interval: [t_start, t_end) &lt;=&gt; (ts &gt;= t_start) AND (ts &lt; t_end).</p>
<h4>Rumus &amp; prosedur</h4><p>1) Pastikan filter tanggal laporan mencantumkan offset zona waktu target atau memakai konversi AT TIME ZONE yang tepat. 2) Jangan memanggil AT TIME ZONE pada kolom di sisi kiri WHERE (non-sargable); ubah batas konstanta di sisi kanan ke UTC/TIMESTAMPTZ! 3) Gunakan pola &gt;= awal AND &lt; akhir.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Transaksi terjadi pukul 02:00 WIB tanggal 17 Des 2026 (= 16 Des 19:00 UTC). Jika laporan harian Jakarta salah memotong DATE_TRUNC('day', created_at) dalam sesi UTC, transaksi masuk ke tanggal 16 Des! Dengan 'DATE_TRUNC('day', created_at AT TIME ZONE 'Asia/Jakarta')', transaksi tepat tercatat 17 Des. Latihan: Ubah filter 'tgl_utc BETWEEN 2026-12-17 00:00:00 WIB dan 2026-12-17 23:59:59 WIB' menjadi rentang sargable dalam UTC (WIB = UTC+7). Jawaban: tgl_utc &gt;= '2026-12-16 17:00:00+00' AND tgl_utc &lt; '2026-12-17 17:00:00+00'.</p>
<h4>Batas Cakupan</h4><p>Fokus pada penanganan zona waktu pada kueri SELECT; konfigurasi server database di luar cakupan.</p>
<h4>Keterkaitan</h4><p>Menyempurnakan pembahasan DATE_TRUNC (Bab 4D) dan sargability (Bab 2E).</p>
<h4>Kesalahan umum</h4><p>Menulis WHERE DATE(created_at) = '2026-12-17' di zona waktu server UTC untuk laporan bisnis di Jakarta, sehingga transaksi pukul 00:00–06:59 WIB bergeser ke hari kemarin.</p>
<p><strong>Sumber:</strong> PostgreSQL Documentation: Date/Time Types &amp; AT TIME ZONE; IANA Time Zone Database</p>
</details>
<details>
<summary><h3>D. Collation, Case-Sensitivity, dan Spasi Kosong (CHAR vs VARCHAR)</h3></summary>
<p><strong>Catatan:</strong> Fokus pada perbedaan aturan pembandingan teks antar-RDBMS (case-sensitive vs case-insensitive) dan dampak spasi ekor pada tipe CHAR(n).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu menulis filter dan pengurutan string yang konsisten meskipun dipindahkan antara PostgreSQL, MySQL, dan SQLite.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Perbedaan default: PostgreSQL &amp; SQLite membedakan huruf besar/kecil ('Jakarta' &lt;&gt; 'jakarta'), sedangkan MySQL default collation (utf8mb4_0900_ai_ci) tidak membedakan huruf besar/kecil maupun aksen.</li>
<li>Pengaruh Collation pada ORDER BY: urutan 'C'/'POSIX' (berdasarkan kode byte ASCII: semua huruf kapital Z sebelum huruf kecil a) vs urutan kamus lokal (a, A, b, B).</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Collation = aturan pengurutan dan kesetaraan karakter; 'a' = 'A' bernilai TRUE pada collation *_ci (case-insensitive) dan FALSE pada *_cs / C.</p>
<h4>Rumus &amp; prosedur</h4><p>1) Ketahui collation default database target sebelum menulis filter email atau kode. 2) Untuk pencarian email yang konsisten di PostgreSQL/MySQL, normalkan input atau gunakan kolom/ekspresi huruf kecil terstandar. 3) Hindari membandingkan CHAR(n) dengan string tanpa memperhatikan spasi ekor.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Pada urutan ASCII ('C' collation), urutan dari ['apel', 'Zebra', 'anggur'] adalah ['Zebra', 'anggur', 'apel'] karena kode ASCII 'Z'=90 &lt; 'a'=97! Pada collation kamus bahasa (en_US/id_ID), urutannya ['anggur', 'apel', 'Zebra']. Latihan: Jika ada 2 baris email ('Budi@mail.com' dan 'budi@mail.com'), berapa baris hasil SELECT DISTINCT email di PostgreSQL (default case-sensitive) vs MySQL (default _ci)? Jawaban: PostgreSQL = 2 baris; MySQL = 1 baris.</p>
<h4>Batas Cakupan</h4><p>Fokus pada perilaku perbandingan dan pengurutan string di kueri SELECT.</p>
<h4>Keterkaitan</h4><p>Melengkapi pembahasan LIKE/ILIKE (Bab 2D) dan portabilitas dialek (Bab 17D).</p>
<p><strong>Sumber:</strong> PostgreSQL Documentation: Collation Support; MySQL 8.4 Reference Manual: Character Sets and Collations</p>
</details>
<details>
<summary><h3>E. Pencegahan Division-by-Zero dan Overflow pada Agregasi Skala Besar</h3></summary>
<p><strong>Catatan:</strong> Fokus pada perlindungan terhadap arithmetic overflow ketika menjumlahkan jutaan baris bilangan bulat 32-bit atau menghitung rasio.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu mendeteksi risiko integer overflow pada SUM/COUNT dan melakukan casting ke BIGINT/NUMERIC sebelum agregasi berjalan.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Risiko Integer Overflow: di beberapa RDBMS (seperti SQL Server), SUM(kolom_int_32bit) tetap mengembalikan tipe INT (maks 2.147.483.647) sehingga menjumlahkan 1.000 transaksi bernilai 3.000.000 langsung memicu 'Arithmetic overflow error'!</li>
<li>Perilaku PostgreSQL: SUM(integer) otomatis dipromosikan menjadi BIGINT, dan SUM(bigint) dipromosikan menjadi NUMERIC.</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Batas INT 32-bit bertanda = 2^31 - 1 = 2.147.483.647 (~2,14 miliar); Batas BIGINT 64-bit = 9,22 x 10^18.</p>
<h4>Rumus &amp; prosedur</h4><p>1) Cek tipe kolom yang akan dijumlahkan oleh SUM() atau dihitung oleh COUNT() (di SQL Server pakai COUNT_BIG untuk &gt; 2,14 miliar baris). 2) Di dalam SUM(x), lakukan CAST(x AS BIGINT) atau NUMERIC jika target dialek tidak melakukan promosi otomatis. 3) Pertahankan NULLIF pada seluruh pembagian.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Di Indonesia, harga 1 unit barang Rp15.000.000 disimpan sebagai INT32 (aman). Ketika 200 unit dijumlahkan dengan SUM(harga), totalnya Rp3.000.000.000 &gt; 2.147.483.647 -&gt; overflow di SQL Server jika tidak ditulis SUM(CAST(harga AS BIGINT))! Latihan: Hitung jumlah maksimum transaksi bernilai Rp500.000 yang bisa dijumlahkan sebelum melampaui batas INT32 (2.147.483.647). Jawaban: floor(2.147.483.647 / 500.000) = 4.294 transaksi (transaksi ke-4.295 memicu overflow).</p>
<h4>Batas Cakupan</h4><p>Fokus pada pencegahan overflow dan division-by-zero dalam ekspresi SELECT.</p>
<h4>Keterkaitan</h4><p>Melengkapi pembahasan Bab 4F dan 16B untuk ketahanan kueri produksi.</p>
<h4>Kesalahan umum</h4><p>Menyimpan nominal Rupiah di kolom INT32 dan memanggil SUM(nominal) tanpa promosi ke BIGINT/NUMERIC.</p>
<p><strong>Sumber:</strong> SQL Server Documentation: SUM (Arithmetic Overflow); PostgreSQL Documentation: Aggregate Functions</p>
</details>
</details>
<details>
<summary><h2>Bab 17: Keamanan Kueri (SQL Injection), Sargability, dan Portabilitas Dialek</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas perlindungan kueri SELECT dari serangan SQL Injection, kaidah penulisan kueri yang ramah indeks serta bebas ledakan baris, perbandingan dialek SQL utama, dan standar dokumentasi.</p>
<details>
<summary><h3>A. Mekanisme SQL Injection pada Kueri SELECT/WHERE Dinamis dan Parameterized Query</h3></summary>
<p><strong>Catatan:</strong> Fokus pada cara serangan SQL Injection memanipulasi struktur klausa WHERE/UNION SELECT dan pencegahannya melalui parameterisasi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu menjelaskan anatomi serangan UNION-based / boolean SQL injection dan menerapkan parameterized query serta whitelist identifier.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Anatomi serangan pada SELECT: penggabungan string langsung ('... WHERE nama = ' + input) memungkinkan penyerang menyuntikkan payload ' OR '1'='1' atau ' UNION SELECT password FROM users --'.</li>
<li>Pertahanan utama (Parameterized Queries / Prepared Statements): memisahkan kode SQL dari data nilai parameter sehingga input selalu diperlakukan sebagai literal.</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Prepared Statement: Kompilasi AST SQL (SELECT ... WHERE id = $1) -&gt; Pengikatan nilai $1 sebagai literal murni.</p>
<h4>Rumus &amp; prosedur</h4><p>1) Dilarang keras menggabungkan input pengguna ke string SQL dengan '+' atau f-string untuk nilai di WHERE/LIMIT. 2) Gunakan placeholder parameter ($1, ?, :param). 3) Untuk pengurutan dinamis dari API (sort_by, sort_dir), petakan input ke kamus allowlist yang tetap.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Kueri 'SELECT id, nama FROM produk WHERE kategori = &lt;input&gt;' jika dirangkai secara string concatenation dan diberi input `' UNION SELECT id, hash_sandi FROM admin --` mengembalikan seluruh sandi admin! Dengan prepared statement 'WHERE kategori = $1', input tersebut hanya dicari sebagai teks literal kategori dan mengembalikan 0 baris. Latihan: Mengapa prepared statement saja tidak bisa melindungi 'ORDER BY ' + sort_col? Jawaban: Karena placeholder parameter hanya berlaku untuk nilai data (literal), bukan nama kolom atau kata kunci SQL; sort_col harus disaring lewat allowlist.</p>
<h4>Batas Cakupan</h4><p>Fokus pada keamanan penulisan kueri SELECT di aplikasi; manajemen hak akses role database dibahas di Buku 02/06.</p>
<h4>Keterkaitan</h4><p>Menghubungkan penyusunan klausa WHERE (Bab 2), ORDER BY (Bab 3), dan UNION (Bab 9) dengan praktik aplikasi aman.</p>
<h4>Kesalahan umum</h4><p>Mengandalkan validasi blacklist sederhana (seperti menghapus kata 'SELECT' atau '--') yang mudah diakali, alih-alih menggunakan parameterized query.</p>
<p><strong>Sumber:</strong> OWASP SQL Injection Prevention Cheat Sheet; PostgreSQL Documentation: PREPARE</p>
</details>
<details>
<summary><h3>B. Aturan Penulisan WHERE dan JOIN yang Ramah Indeks (Sargability Tanpa Membahas Internal B-Tree)</h3></summary>
<p><strong>Catatan:</strong> Fokus pada daftar praktis aturan penulisan kueri SELECT agar tidak menghalangi perencana kueri menggunakan jalur akses cepat.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu mengaudit dan menulis ulang kueri SELECT agar seluruh predikat WHERE dan ON memenuhi syarat sargability.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Checklist Sargability penulisan kueri: (1) jangan bungkus kolom dengan fungsi (Bab 2E); (2) hindari wildcard di depan '%kata'; (3) samakan tipe data agar tidak terjadi implicit cast (Bab 4E).</li>
<li>Masalah klausa OR lintas tabel atau kolom berbeda yang sering memicu full scan: kapan memecah OR menjadi dua cabang UNION ALL yang terpisah.</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Sargable: col = val, col &gt;= a AND col &lt; b, col LIKE 'abc%'; Non-Sargable: f(col) = val, col LIKE '%abc', col + 1 = val.</p>
<h4>Rumus &amp; prosedur</h4><p>1) Periksa seluruh predikat di WHERE dan JOIN ON. 2) Ubah fungsi pada kolom (LOWER, YEAR, COALESCE) ke bentuk rentang atau ekspresi pada sisi nilai konstanta. 3) Hindari kondisi 'WHERE (:param IS NULL OR col = :param)' pada tabel raksasa jika engine tidak mampu menghasilkan rencana dinamis.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Kueri opsional 'WHERE (:kota IS NULL OR kota = :kota)' pada 5.000.000 baris sering memaksa database memilih scan penuh untuk aman bagi kedua kasus. Memisahkan kueri di aplikasi atau menggunakan dua cabang terpisah saat :kota terisi memangkas baris yang dipindai dari 5.000.000 menjadi mis. 120.000 baris (hemat 97,6%). Latihan: Ubah 'WHERE SUBSTRING(kode, 1, 3) = 'JKT'' menjadi bentuk sargable. Jawaban: WHERE kode LIKE 'JKT%'.</p>
<h4>Batas Cakupan</h4><p>Membahas kaidah penulisan sintaksis SQL dari sisi pembuat kueri; arsitektur B-Tree, Hash Index, dan EXPLAIN ANALYZE dibahas lengkap di Buku 03.</p>
<h4>Keterkaitan</h4><p>Merangkum teknik Bab 2D, 2E, 4E, dan 16C menjadi panduan penulisan kueri yang terukur.</p>
<h4>Kesalahan umum</h4><p>Menulis 'WHERE COALESCE(deleted_at, '9999-12-31') &gt; NOW()' alih-alih 'WHERE deleted_at IS NULL OR deleted_at &gt; NOW()'.</p>
<p><strong>Sumber:</strong> Markus Winand, SQL Performance Explained (Sargable Predicates &amp; Catch-All Queries)</p>
</details>
<details>
<summary><h3>C. Menghindari Fan-Out dan Cartesian Explosion Akibat Join Tanpa Kunci Unik</h3></summary>
<p><strong>Catatan:</strong> Fokus pada pencegahan pembengkakan baris dan kesalahan hitung ketika melakukan JOIN berantai di kueri analitik.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu mendeteksi gejala fan-out dari rasio jumlah baris sebelum vs sesudah JOIN dan menerapkan pre-agregasi CTE.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Gejala Fan-Out: jumlah baris setelah JOIN jauh lebih besar dari jumlah baris tabel fakta utama yang seharusnya (atau total SUM melonjak berlipat ganda).</li>
<li>Penyebab umum: melakukan JOIN pada kolom non-unik (mis. JOIN berdasarkan tanggal saja tanpa id cabang) atau menggabungkan dua relasi 1:N sekaligus.</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Rasio Ekspansi Join R_exp = |Hasil JOIN| / |Tabel Fakta Utama|; Untuk relasi N:1 yang benar, wajib R_exp &lt;= 1.</p>
<h4>Rumus &amp; prosedur</h4><p>1) Catat jumlah baris tabel utama (N_base) sebelum menambah JOIN baru. 2) Setelah menambah JOIN dimensi (N:1), verifikasi bahwa jumlah baris tidak melebihi N_base. 3) Jika melebihi N_base, berarti tabel kanan memiliki duplikat pada kunci join atau berelasi 1:N—lakukan deduplikasi/agregasi di CTE lebih dulu.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Tabel Penjualan memiliki 10.000 baris dengan total omzet Rp500.000.000. Setelah di-JOIN ke tabel Promo berdasarkan tanggal transaksi (ternyata ada 2 promo aktif per hari), jumlah baris melonjak menjadi 20.000 (R_exp = 2,0) dan SUM(omzet) salah menjadi Rp1.000.000.000! Solusinya: pilih 1 promo atau agregasi promo di CTE per (id_transaksi). Latihan: Jika tabel Induk punya 1.000 baris dan setelah di-LEFT JOIN ke tabel Dimensi menjadi 1.045 baris, apa artinya? Jawaban: Ada beberapa baris pada tabel Dimensi yang memiliki kunci join ganda (duplikat), menyebabkan 45 baris tambahan akibat fan-out.</p>
<h4>Batas Cakupan</h4><p>Fokus pada pengendalian kardinalitas di kueri SELECT.</p>
<h4>Keterkaitan</h4><p>Menghubungkan materi Multi-Table Join (Bab 7D) dengan teknik validasi hasil Bab 19B.</p>
<h4>Kesalahan umum</h4><p>Melakukan JOIN ke tabel kurs mata uang berdasarkan tanggal saja tanpa memfilter mata uang tujuan, sehingga 1 transaksi berpasangan dengan puluhan baris kurs berbeda.</p>
<p><strong>Sumber:</strong> Ralph Kimball, The Data Warehouse Toolkit; PostgreSQL Documentation</p>
</details>
<details>
<summary><h3>D. Perbedaan Dialek SQL Utama (PostgreSQL, MySQL, SQL Server, SQLite, Oracle) pada SELECT</h3></summary>
<p><strong>Catatan:</strong> Fokus pada peta perbedaan sintaksis dan semantik paling krusial saat memindahkan kueri SELECT antar-RDBMS.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu menerjemahkan kueri SELECT antar-lima RDBMS utama tanpa terjebak perbedaan tipe, paginasi, atau operator string.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Paginasi &amp; Top-N: LIMIT/OFFSET (PostgreSQL/MySQL/SQLite) vs TOP/OFFSET-FETCH (SQL Server) vs FETCH FIRST (standar modern / Oracle 12c+).</li>
<li>Penggabungan string &amp; kutip: || adalah concat di PostgreSQL/Oracle/SQLite, tetapi di MySQL default-nya berarti OR logika (kecuali mode PIPES_AS_CONCAT)! Kutip identifier: "kolom" (standar/PostgreSQL) vs `kolom` (MySQL) vs [kolom] (SQL Server).</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Portabilitas Dialek: SQL Standar ISO/IEC 9075 (CAST, CASE, COALESCE, FETCH FIRST, CTE, Window) vs ekstensi lokal.</p>
<h4>Rumus &amp; prosedur</h4><p>1) Utamakan sintaksis ANSI SQL (CAST, CASE, COALESCE, JOIN ON, CTE) agar kueri mudah dimigrasi. 2) Hindari || untuk string jika kode harus berjalan di MySQL default—gunakan CONCAT(). 3) Catat dialek target di bagian atas skrip kueri.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Kueri 'SELECT a || b FROM tbl' di PostgreSQL menggabungkan string 'hello' dan 'world' menjadi 'helloworld'. Di MySQL tanpa mode ANSI, ekspresi yang sama dievaluasi sebagai boolean OR ('hello' OR 'world') dan mengembalikan angka 0! Solusi portabel: CONCAT(a, b). Latihan: Ubah 'SELECT TOP 5 nama FROM siswa ORDER BY nilai DESC' (SQL Server) ke bentuk standar ISO SQL:2008+ yang berjalan di PostgreSQL dan Oracle. Jawaban: SELECT nama FROM siswa ORDER BY nilai DESC FETCH FIRST 5 ROWS ONLY.</p>
<h4>Batas Cakupan</h4><p>Fokus pada perbedaan sintaksis kueri baca (SELECT); perbedaan DDL/administrasi dibahas di buku terkait.</p>
<h4>Keterkaitan</h4><p>Menghubungkan seluruh catatan dialek dari Bab 2–16 menjadi satu matriks referensi.</p>
<p><strong>Sumber:</strong> ISO/IEC 9075; PostgreSQL 17, MySQL 8.4, SQLite 3, SQL Server, &amp; Oracle Documentation</p>
</details>
<details>
<summary><h3>E. Keterbacaan, Konvensi Penamaan, dan Dokumentasi Kueri Produksi</h3></summary>
<p><strong>Catatan:</strong> Fokus pada standar gaya penulisan kode SQL profesional (SQL Style Guide) agar kueri mudah diaudit dan dipelihara tim.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu memformat kueri SQL kompleks dengan indentasi konsisten, alias bermakna, dan komentar alasan bisnis.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Konvensi format: kata kunci SQL huruf kapital (SELECT, FROM, WHERE), nama tabel/kolom snake_case huruf kecil, dan satu klausa utama per baris.</li>
<li>Pemilihan alias bermakna: hindari alias satu huruf acak (a, b, c) pada kueri 6 tabel—gunakan singkatan jelas (ord, cust, inv).</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Konvensi Gaya: UPPERCASE keywords, lowercase snake_case identifiers, river alignment / consistent indentation.</p>
<h4>Rumus &amp; prosedur</h4><p>1) Susun struktur kueri secara vertikal dengan indentasi 2–4 spasi untuk sub-klausa. 2) Beri komentar di atas CTE untuk menjelaskan kontrak output tiap tahap. 3) Gunakan linter/formatter SQL (seperti SQLFluff) pada repositori tim.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Memformat kueri 40 baris yang semula ditulis dalam 1 baris memanjang menjadi 3 blok CTE terstruktur menurunkan waktu pemahaman rekan tim dari 15 menit menjadi &lt; 2 menit saat insiden produksi. Latihan: Mengapa alias 'o' dan 'oi' lebih baik daripada 't1' dan 't2' untuk tabel orders dan order_items? Jawaban: Karena 'o' dan 'oi' langsung mencerminkan entitas domainnya sehingga mencegah tertukar saat menulis kondisi ON atau kolom SELECT.</p>
<h4>Batas Cakupan</h4><p>Fokus pada gaya penulisan dan keterbacaan kueri SQL.</p>
<h4>Keterkaitan</h4><p>Menjadi standar kualitas kode yang diterapkan pada studi kasus Bab 18 dan checklist Bab 19C.</p>
<h4>Kesalahan umum</h4><p>Menulis kueri analitik 100 baris tanpa indentasi dan memakai alias t1, t2, t3, x, y.</p>
<p><strong>Sumber:</strong> Simon Holywell, SQL Style Guide (sqlstyle.guide); SQLFluff Documentation</p>
</details>
</details>
<details>
<summary><h2>Bab 18: Studi Kasus Aplikasi Industri: E-Commerce, Fintech, dan SaaS Indonesia</h2></summary>
<p><strong>Catatan:</strong> Bab ini menerapkan seluruh konsep SELECT, JOIN, Subquery, CTE, dan Window Functions pada lima skenario nyata industri teknologi Indonesia.</p>
<details>
<summary><h3>A. Analitik E-Commerce: GMV Harian, Produk Terlaris per Kategori, dan Keranjang Terbengkalai</h3></summary>
<p><strong>Catatan:</strong> Fokus pada kueri analitik marketplace untuk menghitung Gross Merchandise Value (GMV), Top-3 produk per kategori, dan deteksi keranjang belum checkout.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu merangkai JOIN, agregasi kondisional, DENSE_RANK, dan Anti-Join untuk menjawab tiga metrik inti e-commerce.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Perhitungan GMV Harian &amp; Net Revenue: membedakan pesanan berstatus 'SELESAI'/'DIKIRIM' dari 'DIBATALKAN' dengan agregasi kondisional dan zona waktu WIB.</li>
<li>Top-3 Produk Terlaris per Kategori: CTE agregasi qty per (kategori_id, produk_id) + DENSE_RANK() OVER (PARTITION BY kategori_id ORDER BY total_qty DESC).</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>GMV = sum(harga * qty) untuk status pesanan valid; Net Conversion = count(checkout) / NULLIF(count(cart), 0).</p>
<h4>Rumus &amp; prosedur</h4><p>1) Saring transaksi uji dan pesanan batal pada CTE dasar. 2) Agregasi penjualan di CTE tingkat kedua sebelum melakukan pemeringkatan per kategori. 3) Gunakan NOT EXISTS untuk memfilter keranjang yang belum berujung pada pesanan.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Dari 50.000 item keranjang minggu ini, 12.500 sudah memiliki record di tabel pesanan (EXISTS), sehingga NOT EXISTS mengekstrak tepat 37.500 baris keranjang terbengkalai; tingkat konversi keranjang = (12.500 / 50.000) x 100% = 25,0%. Latihan: Jika dalam kategori 'Elektronik' ada 4 produk terjual [500, 450, 450, 300] unit dan dipilih Top-3 memakai ROW_NUMBER vs DENSE_RANK, berapa produk yang keluar di masing-masing cara? Jawaban: ROW_NUMBER = 3 produk (500, 450, 450); DENSE_RANK = 4 produk (karena 300 berada di peringkat ke-3).</p>
<h4>Batas Cakupan</h4><p>Fokus pada kueri analitik e-commerce di sisi baca; pemrosesan transaksi pembayaran dibahas di Buku 04.</p>
<h4>Keterkaitan</h4><p>Mengintegrasikan Bab 5E, Bab 11C, Bab 13C, dan Bab 16C dalam konteks marketplace Indonesia.</p>
<h4>Kesalahan umum</h4><p>Menghitung GMV dari jumlah baris pesanan sebelum mengecualikan status 'CANCELLED' dan 'REFUNDED'.</p>
<p><strong>Sumber:</strong> Kimball &amp; Ross, The Data Warehouse Toolkit (E-Commerce Sales Schema); PostgreSQL Documentation</p>
</details>
<details>
<summary><h3>B. Pelaporan Fintech dan Perbankan: Rekonsiliasi Mutasi, Saldo Berjalan, dan Deteksi Anomali</h3></summary>
<p><strong>Catatan:</strong> Fokus pada ketepatan aritmetika NUMERIC, running balance, rekonsiliasi FULL OUTER JOIN, dan deteksi lonjakan transaksi berulang.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu menyusun kueri rekening koran (running balance), rekonsiliasi gateway pembayaran, dan deteksi transaksi ganda dalam jendela waktu singkat.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Rekening Koran / Running Balance: SUM(CASE WHEN tipe = 'KREDIT' THEN nominal ELSE -nominal END) OVER (PARTITION BY akun_id ORDER BY created_at, id ROWS UNBOUNDED PRECEDING) bertipe NUMERIC.</li>
<li>Rekonsiliasi Settlement Bank vs Ledger Internal: memakai FULL OUTER JOIN ON ref_id untuk mengisolasi selisih nominal maupun transaksi hilang.</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Saldo_t = Saldo_0 + sum_{i=1}^t (Kredit_i - Debit_i); Selisih Rekonsiliasi = COALESCE(Ledger, 0) - COALESCE(Bank, 0).</p>
<h4>Rumus &amp; prosedur</h4><p>1) Pastikan seluruh nominal memakai NUMERIC(18,2). 2) Gunakan urutan unik (created_at, id) untuk running balance agar saldo tidak bergetar pada transaksi di detik sama. 3) Gunakan FULL OUTER JOIN + CASE WHEN status kecocokan untuk laporan rekonsiliasi harian.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Akun dengan saldo awal Rp0 mengalami mutasi [+1.000.000, -250.000, -150.000, +500.000]. Running balance berturut-turut = [1.000.000, 750.000, 600.000, 1.100.000]. Pada audit rekonsiliasi, 10.000 catatan ledger dan 9.997 catatan bank memiliki 9.995 kecocokan; FULL OUTER JOIN mengembalikan 9.995 + 5 + 2 = 10.002 baris dengan 7 item selisih yang langsung terdeteksi. Latihan: Hitung selisih waktu jika transaksi A pukul 14:05:10 dan transaksi B ke penerima sama pukul 14:06:35. Jawaban: 85 detik (&lt; 120 detik -&gt; terpicu sebagai kandidat duplikat/anomali).</p>
<h4>Batas Cakupan</h4><p>Fokus pada kueri pelaporan dan audit baca; jaminan atomicity/isolation level mutasi saldo dibahas di Buku 04.</p>
<h4>Keterkaitan</h4><p>Mengaplikasikan Bab 8D (FULL JOIN), Bab 14A (LAG), Bab 14C (Running Total), dan Bab 16B (NUMERIC).</p>
<h4>Kesalahan umum</h4><p>Menggunakan tipe FLOAT untuk saldo berjalan yang menyebabkan selisih 0,01 pada pencocokan akhir bulan.</p>
<p><strong>Sumber:</strong> PostgreSQL Documentation: Numeric Types &amp; Window Functions; Patterns for Financial Ledgers</p>
</details>
<details>
<summary><h3>C. Sistem HRIS dan Penggajian: Hierarki Organisasi Rekursif dan Rekap Kehadiran Bulanan</h3></summary>
<p><strong>Catatan:</strong> Fokus pada penelusuran struktur pelaporan karyawan menggunakan WITH RECURSIVE dan agregasi absensi/lembur dengan proteksi pembagian nol.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu membangun laporan rentang kendali (span of control) manajer dan rekap kehadiran bulanan seluruh karyawan termasuk yang belum pernah absen.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Bagan Organisasi Dinamis: WITH RECURSIVE dari direksi (atasan_id IS NULL) untuk menghitung kedalaman level jabatan dan jumlah bawahan tidak langsung.</li>
<li>Rekap Kehadiran Lengkap: tabel Karyawan di-LEFT JOIN dengan tabel Absensi (filter bulan ditaruh di klausa ON, bukan WHERE!) agar karyawan cuti sebulan penuh tetap tampil dengan 0 hari hadir.</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Tingkat Kehadiran (%) = (COUNT(DISTINCT tgl_hadir) / NULLIF(total_hari_kerja, 0)) * 100.</p>
<h4>Rumus &amp; prosedur</h4><p>1) Gunakan LEFT JOIN antara Karyawan (kiri) dan Absensi (kanan) dengan syarat bulan pada klausa ON. 2) Gunakan COUNT(DISTINCT tanggal) agar tap absen masuk+pulang dalam hari yang sama tetap dihitung 1 hari hadir. 3) Gunakan WITH RECURSIVE untuk menggulung jumlah bawahan tiap manajer.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Dari 200 karyawan aktif di Desember 2026 (22 hari kerja), 1 karyawan cuti melahirkan sepanjang bulan (0 tap absen) dan 199 karyawan punya 2 tap/hari (masuk &amp; pulang). Dengan LEFT JOIN ON bulan=Des dan COUNT(DISTINCT tgl), seluruh 200 karyawan tampil dan karyawan cuti tercatat 0/22 = 0,00%. Jika salah memakai COUNT(*), karyawan yang tap 2x sehari tercatat hadir 44 hari! Latihan: Jika manajer A membawahi langsung 3 supervisor dan tiap supervisor membawahi 6 staf, berapa total bawahan (langsung + tak langsung) Manajer A dari traversal rekursif? Jawaban: 3 + (3 x 6) = 21 bawahan.</p>
<h4>Batas Cakupan</h4><p>Fokus pada kueri analitik HRIS.</p>
<h4>Keterkaitan</h4><p>Mengaplikasikan Bab 8B (filter ON vs WHERE), Bab 12E (Recursive Tree), dan Bab 4F (NULLIF).</p>
<h4>Kesalahan umum</h4><p>Menaruh 'WHERE EXTRACT(MONTH FROM absen.tgl) = 12' pada kueri LEFT JOIN sehingga karyawan yang cuti penuh menghilang dari daftar penggajian.</p>
<p><strong>Sumber:</strong> PostgreSQL Documentation: Recursive Queries &amp; Joined Tables</p>
</details>
<details>
<summary><h3>D. Aplikasi SaaS Multi-Tenant: Isolasi Filter tenant_id dan Laporan Penggunaan Kuota</h3></summary>
<p><strong>Catatan:</strong> Fokus pada keamanan isolasi data antar-penyewa (tenant) pada kueri SELECT serta perhitungan penggunaan kuota terhadap batas paket.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu memastikan seluruh kueri dan subquery/CTE menyertakan predikat tenant_id serta menghitung rasio pemakaian kuota secara aman.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Aturan wajib multi-tenant di sisi kueri: setiap tabel dan CTE/subquery yang diakses wajib membawa filter tenant_id = :current_tenant (termasuk di dalam JOIN/EXISTS).</li>
<li>Perhitungan utilisasi kuota: menggabungkan tabel Paket_Langganan (batas kuota) dengan agregasi Penggunaan_Bulanan memakai LEFT JOIN dan menghitung persentase pemakaian.</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Utilisasi (%) = (COALESCE(pemakaian, 0)::NUMERIC / NULLIF(batas_kuota, 0)) * 100.</p>
<h4>Rumus &amp; prosedur</h4><p>1) Verifikasi keberadaan filter tenant_id pada setiap blok SELECT, CTE, dan subquery berkorelasi. 2) Gunakan LEFT JOIN dari tabel Tenant ke tabel Penggunaan agar tenant yang pemakaiannya 0 tetap mendapat laporan 0%. 3) Gunakan NULLIF pada batas_kuota untuk mencegah error jika paket 'unlimited' ditandai 0 atau NULL.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Tenant T-12 memiliki batas 10.000 API call/bulan dan baru memakai 8.450 call -&gt; utilisasi = (8.450 / 10.000) x 100% = 84,5% (masuk kategori peringatan &gt;= 80%). Tenant T-15 belum ada log pemakaian -&gt; COALESCE(0, 0) menghasilkan 0,0%. Latihan: Apa risiko jika filter tenant_id hanya dipasang pada tabel luar tetapi lupa dipasang pada subquery non-korelasi pencarian kategori? Jawaban: Kueri bisa membocorkan nama/ID kategori milik tenant lain atau memicu tabrakan agregasi.</p>
<h4>Batas Cakupan</h4><p>Fokus pada disiplin penulisan kueri multi-tenant di SELECT; Row-Level Security (RLS) dan kebijakan DDL dibahas di Buku 02/06.</p>
<h4>Keterkaitan</h4><p>Mengaplikasikan Bab 2A, 4F, 8A, dan 17A dalam arsitektur SaaS.</p>
<p><strong>Sumber:</strong> PostgreSQL Documentation: Row Security &amp; Multi-Tenant Query Patterns</p>
</details>
<details>
<summary><h3>E. Dashboard Eksekutif dan Cohort Retention: Menyiapkan Dataset Analitik Siap Visualisasi</h3></summary>
<p><strong>Catatan:</strong> Fokus pada penyusunan satu dataset bersih siap grafik (tanpa celah tanggal kosong) untuk konsumsi alat BI dan dashboard eksekutif.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu mengisi kekosongan tanggal pada grafik tren harian menggunakan generate_series() + LEFT JOIN dan menyusun matriks kohort bulanan.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Masalah grafik putus-putus: GROUP BY tanggal hanya mengembalikan hari yang memiliki transaksi, sehingga hari libur dengan 0 transaksi hilang dari sumbu X.</li>
<li>Solusi seri kontinu: membangkitkan deret tanggal lengkap (generate_series di PostgreSQL atau WITH RECURSIVE di MySQL/SQLite) lalu di-LEFT JOIN dengan hasil agregasi transaksi.</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Retention(c, m) = (Active_Users(c, c + m) / NULLIF(Active_Users(c, c), 0)) * 100.</p>
<h4>Rumus &amp; prosedur</h4><p>1) Bangkitkan deret tanggal kontinu untuk rentang dashboard. 2) Agregasi transaksi di CTE terpisah (jangan langsung LEFT JOIN ke jutaan baris mentah sebelum diagregasi jika tidak perlu). 3) Gabungkan deret tanggal LEFT JOIN agregasi_harian dengan COALESCE(total, 0).</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Dashboard menampilkan tren 30 hari (1–30 Nov). Hanya 24 hari yang memiliki penjualan. Dengan 'generate_series('2026-11-01'::date, '2026-11-30'::date, '1 day') AS d LEFT JOIN harian h ON d.tgl = h.tgl', dashboard selalu menerima tepat 30 baris dengan 6 hari bernilai 0 (bukan 24 baris yang melompati tanggal). Latihan: Jika kohort Januari memiliki 400 pengguna baru (bulan ke-0) dan 112 di antaranya aktif kembali di bulan ke-3, berapa persentase retensi bulan ke-3? Jawaban: (112 / 400) x 100% = 28,0%.</p>
<h4>Batas Cakupan</h4><p>Fokus pada penyiapan dataset SQL untuk dashboard; desain visualisasi grafik dibahas di cabang Visualisasi Data &amp; BI (Buku 24–27).</p>
<h4>Keterkaitan</h4><p>Menghubungkan Bab 12D (deret rekursif), Bab 14E (kohort), dan Bab 15A (pivoting).</p>
<h4>Kesalahan umum</h4><p>Membiarkan alat visualisasi menggambar garis lurus langsung melompati hari dengan 0 penjualan sehingga eksekutif mengira penjualan stabil padahal nol.</p>
<p><strong>Sumber:</strong> PostgreSQL Documentation: Set Returning Functions (generate_series)</p>
</details>
</details>
<details>
<summary><h2>Bab 19: Pengujian Kueri, Debugging Logika, dan Sintesis Rumpun Relasional</h2></summary>
<p><strong>Catatan:</strong> Bab penutup ini menyajikan metodologi debugging kueri kompleks, rekonsiliasi total kontrol, checklist kesiapan produksi, ringkasan anti-pattern, serta peta transisi ke Buku 02–06.</p>
<details>
<summary><h3>A. Strategi Debugging Kueri Kompleks: Membedah CTE Satu per Satu dan Uji Kardinalitas</h3></summary>
<p><strong>Catatan:</strong> Fokus pada teknik sistematis mengisolasi bagian mana dalam kueri 100 baris yang menghasilkan angka janggal atau 0 baris.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu men-debug kueri multi-CTE dan multi-JOIN secara terisolasi tanpa menebak-nebak secara acak.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Teknik Binary Search / Step-by-Step Inspection pada CTE: mengganti SELECT akhir untuk memeriksa output CTE ke-1, ke-2, dst., lengkap dengan COUNT(*) tiap tahap.</li>
<li>Audit baris sampel (1 ID entitas bermasalah): menambahkan filter WHERE id = :sampel di tahap awal untuk melacak di mana baris tersebut hilang atau berlipat ganda.</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Trace Kardinalitas: N_0 (sumber) -&gt; N_1 (CTE_1) -&gt; N_2 (CTE_2) -&gt; N_final; Anomali = lonjakan atau penyusutan tak wajar antar-tahap.</p>
<h4>Rumus &amp; prosedur</h4><p>1) Catat jumlah baris ekspektasi di tiap CTE. 2) Jika hasil kosong, nonaktifkan klausa WHERE/JOIN satu per satu (atau inspeksi CTE sebelumnya) hingga menemukan predikat penyebab. 3) Jika angka membengkak, cek kardinalitas setiap JOIN untuk menemukan fan-out.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Kueri 4 tahap CTE mengembalikan 0 baris. Pemeriksaan per tahap menunjukkan: CTE_1 = 50.000 baris, CTE_2 = 12.000 baris, CTE_3 = 0 baris -&gt; bug langsung terisolasi pada syarat JOIN atau WHERE di CTE_3 tanpa perlu memeriksa CTE_1 dan CTE_2. Latihan: Saat merefaktor kueri lama Q_old menjadi Q_new, bagaimana membuktikan keduanya identik pada data uji? Jawaban: Jalankan '(Q_old EXCEPT ALL Q_new) UNION ALL (Q_new EXCEPT ALL Q_old)' dan pastikan hasilnya 0 baris.</p>
<h4>Batas Cakupan</h4><p>Fokus pada debugging logika dan kebenaran hasil kueri; analisis rencana eksekusi fisik dibahas di Buku 03.</p>
<h4>Keterkaitan</h4><p>Menggunakan modularitas CTE Bab 12B dan EXCEPT Bab 9D sebagai alat uji.</p>
<h4>Kesalahan umum</h4><p>Mengubah 4 bagian kueri sekaligus saat debugging sehingga tidak diketahui perubahan mana yang memperbaiki atau justru merusak logika lain.</p>
<p><strong>Sumber:</strong> PostgreSQL Documentation: Combining Queries (EXCEPT); SQL Debugging Best Practices</p>
</details>
<details>
<summary><h3>B. Validasi Hasil Agregasi dan Rekonsiliasi Total Kontrol (Control Total Check)</h3></summary>
<p><strong>Catatan:</strong> Fokus pada verifikasi silang angka laporan kompleks terhadap total kontrol sederhana sebelum kueri dirilis ke pengguna.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu melakukan Control Total Check untuk memastikan tidak ada angka rupiah yang hilang atau terhitung ganda akibat JOIN/filter.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Prinsip Control Total Check: total agregat dari laporan yang dipecah per kategori/wilayah/bulan wajib sama persis dengan total agregat sederhana langsung dari tabel transaksi mentah (untuk filter periode yang sama).</li>
<li>Penyebab paling sering selisih total kontrol: (1) baris ber-kategori NULL terbuang oleh INNER JOIN ke tabel kategori (seharusnya LEFT JOIN); (2) fan-out menggandakan nilai (Bab 7D/17C); (3) pembulatan di tengah jalan.</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Delta = sum_{laporan} Nilai - sum_{tabel_utama, filter_sama} Nilai; Wajib Delta = 0.</p>
<h4>Rumus &amp; prosedur</h4><p>1) Hitung Total Kontrol langsung dari 1 tabel fakta dengan filter periode saja. 2) Hitung Total Laporan dari kueri analitik lengkap (dengan semua JOIN dan CTE). 3) Jika Delta != 0, gunakan EXCEPT/LEFT JOIN untuk menemukan ID transaksi yang hilang atau terhitung ganda.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Total Kontrol penjualan Desember langsung dari tabel Pesanan = Rp1.250.000.000 (10.000 pesanan). Kueri laporan per kategori mengembalikan total Rp1.235.000.000 (selisih -Rp15.000.000). Investigasi menemukan 120 pesanan belum punya kategori_id (NULL) dan terbuang oleh INNER JOIN ke tabel Kategori; menggantinya ke LEFT JOIN + COALESCE(k.nama, 'Lainnya') membuat Delta = 0! Latihan: Jika Total Kontrol = Rp500jt dan Total Laporan = Rp750jt, kondisi apa yang paling mungkin terjadi? Jawaban: Terjadi Fan-Out (duplikasi baris akibat relasi 1:N pada salah satu JOIN).</p>
<h4>Batas Cakupan</h4><p>Fokus pada validasi angka laporan SQL sebelum rilis.</p>
<h4>Keterkaitan</h4><p>Melengkapi pencegahan Fan-Out (Bab 17C) dan perilaku LEFT JOIN (Bab 8A).</p>
<h4>Kesalahan umum</h4><p>Langsung mengirimkan hasil kueri laporan ke tim keuangan tanpa membandingkan grand total-nya dengan tabel sumber utama.</p>
<p><strong>Sumber:</strong> Ralph Kimball, The Data Warehouse Toolkit (Audit &amp; Control Totals)</p>
</details>
<details>
<summary><h3>C. Daftar Periksa Kesiapan Kueri Produksi (Correctness, Edge Cases, Null Safety)</h3></summary>
<p><strong>Catatan:</strong> Fokus pada daftar periksa ringkas yang wajib dilalui setiap kueri SELECT sebelum digabungkan ke basis kode aplikasi atau dashboard.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu mengaudit kueri SQL buatan sendiri maupun rekan tim menggunakan checklist terstruktur 8 poin.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Checklist Kebenaran &amp; Keamanan: (1) tidak ada SELECT *; (2) seluruh input nilai memakai parameterized query; (3) seluruh pembagian dibungkus NULLIF(..., 0).</li>
<li>Checklist Edge Case &amp; NULL: (4) tidak ada NOT IN pada kolom nullable; (5) filter tabel kanan LEFT JOIN ada di klausa ON; (6) rentang tanggal memakai &gt;= dan &lt; dengan zona waktu jelas; (7) ORDER BY pada paginasi punya tie-breaker unik.</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>8-Point Production SQL Gate: No SELECT *, Parameterized, NULLIF, No Nullable NOT IN, ON vs WHERE, Half-Open Dates, Unique Tie-Breaker, Sargable.</p>
<h4>Rumus &amp; prosedur</h4><p>1) Jalankan checklist 8 poin pada setiap PR yang memuat kueri SQL baru. 2) Uji kueri pada tiga skenario ekstrem: tabel kosong (0 baris), nilai NULL pada kolom opsional, dan data dengan angka kembar/seri.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Audit 1 kueri laporan 50 baris menemukan 2 cacat: (a) pembagian 'sukses / total' tanpa NULLIF dan (b) 'WHERE tgl BETWEEN' pada TIMESTAMP. Keduanya diperbaiki sebelum deploy sehingga mencegah crash saat hari libur dan kehilangan transaksi 23:59. Latihan: Jika suatu tabel referensi kosong (0 baris), apakah kueri 'SELECT SUM(x), COUNT(*) FROM tbl' aman? Jawaban: COUNT(*) mengembalikan 0, sedangkan SUM(x) mengembalikan NULL—gunakan COALESCE(SUM(x), 0) bila aplikasi mewajibkan angka 0.</p>
<h4>Batas Cakupan</h4><p>Fokus pada checklist kualitas penulisan kueri SELECT.</p>
<h4>Keterkaitan</h4><p>Merangkum seluruh kaidah penting dari Bab 1 hingga Bab 18.</p>
<h4>Kesalahan umum</h4><p>Menguji kueri hanya pada data sampel ideal di lokal yang tidak memiliki nilai NULL, tidak ada angka 0, dan tidak ada duplikat.</p>
<p><strong>Sumber:</strong> ISO/IEC 9075; OWASP SQL Injection Cheat Sheet; Markus Winand, SQL Performance Explained</p>
</details>
<details>
<summary><h3>D. Anti-Pattern Umum Penulisan SELECT, JOIN, dan Subquery serta Solusinya</h3></summary>
<p><strong>Catatan:</strong> Fokus pada katalog anti-pattern yang paling sering dijumpai di dunia nyata beserta pola perbaikannya secara langsung.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu mengenali dan merefaktor enam anti-pattern SQL klasik menjadi bentuk yang benar, aman, dan efisien.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Anti-pattern 1–3: (1) 'SELECT * + DISTINCT' untuk menutupi JOIN bocor -&gt; perbaiki kunci JOIN atau pakai EXISTS; (2) 'NOT IN (subquery nullable)' -&gt; ganti NOT EXISTS; (3) 'Filter tabel kanan LEFT JOIN di WHERE' -&gt; pindahkan ke klausa ON.</li>
<li>Anti-pattern 4–6: (4) 'Fungsi pada kolom di WHERE (YEAR(tgl)=2026)' -&gt; ubah ke rentang &gt;= dan &lt;; (5) 'Loop N+1 kueri di kode aplikasi' -&gt; gabungkan dengan JOIN/IN/CTE di 1 kueri; (6) 'OFFSET 100000 pada tabel besar' -&gt; ganti Keyset Pagination.</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Pola Refactoring: Anti-Pattern -&gt; Dampak (Bug / O(N^2) / 0 Baris) -&gt; Solusi Standar.</p>
<h4>Rumus &amp; prosedur</h4><p>1) Pindai kode SQL terhadap daftar 6 anti-pattern ini. 2) Ganti setiap pola bermasalah dengan solusi pasangannya. 3) Verifikasi hasil dengan Control Total Check (Bab 19B) dan uji EXCEPT (Bab 19A).</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Aplikasi web menjalankan 1 kueri daftar 500 pelanggan lalu me-loop 500 kueri terpisah di Python/Node untuk menghitung total belanja tiap pelanggan (501 round-trip jaringan, total ~1.500 ms). Diganti 1 kueri LEFT JOIN + GROUP BY hanya butuh 1 round-trip (~12 ms, lebih cepat 125x!). Latihan: Apa dampak dari Anti-pattern #1 (menutup fan-out JOIN dengan SELECT DISTINCT) saat menghitung SUM(nominal)? Jawaban: Jika dua transaksi punya nominal dan kolom proyeksi sama, DISTINCT membuang salah satunya sehingga SUM menjadi lebih kecil dari seharusnya.</p>
<h4>Batas Cakupan</h4><p>Fokus pada anti-pattern kueri SELECT/JOIN/Subquery.</p>
<h4>Keterkaitan</h4><p>Menghubungkan seluruh bagian 'Kesalahan umum' dari Bab 1–18 menjadi satu referensi cepat.</p>
<p><strong>Sumber:</strong> Bill Karwin, SQL Antipatterns: Avoiding the Pitfalls of Database Programming (Pragmatic Bookshelf)</p>
</details>
<details>
<summary><h3>E. Peta Transisi ke Buku 02–06 (DDL/DML, Index, Transaksi, Normalisasi, dan View/Procedure)</h3></summary>
<p><strong>Catatan:</strong> Fokus pada penempatan posisi Buku 01 di dalam rumpun Basis Data Relasional dan SQL serta jalur kelanjutan ke lima buku berikutnya.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu memetakan masalah database mana yang diselesaikan di level kueri SELECT (Buku 01) dan mana yang menuntut DDL/DML, Indeks, Transaksi, Normalisasi, atau View/Procedure.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Transisi ke Buku 02 (DDL dan DML): setelah mahir membaca data dengan SELECT, langkah berikutnya adalah merancang tabel, constraint PK/FK/CHECK, serta menulis INSERT/UPDATE/DELETE secara aman.</li>
<li>Transisi ke Buku 03 (Index &amp; Query Optimization): memahami B-Tree, Composite/Covering Index, dan membaca EXPLAIN ANALYZE untuk menala kueri sargable yang sudah ditulis di Buku 01.</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Peta Rumpun Relasional (Buku 01–06): 01 Baca/Analitik -&gt; 02 Struktur/Tulis -&gt; 03 Indeks/Tuning -&gt; 04 ACID -&gt; 05 Desain/Normalisasi -&gt; 06 Otomasi/View.</p>
<h4>Rumus &amp; prosedur</h4><p>1) Gunakan checklist diagnostik: jika hasil salah -&gt; periksa logika SELECT/JOIN (Buku 01); jika kueri sargable masih lambat -&gt; periksa indeks/EXPLAIN (Buku 03); jika terjadi race condition saat update -&gt; periksa transaksi/isolasi (Buku 04); jika kueri analitik sama ditulis berulang di banyak aplikasi -&gt; bungkus di View/Materialized View (Buku 06).</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Tim memiliki kueri dashboard 80 baris (CTE + Window Function) dari Buku 01 yang berjalan benar (Delta kontrol = 0), tetapi lambat (4 detik) pada 20 juta baris. Solusi lintas buku: terapkan composite/covering index dari Buku 03 atau Materialized View terjadwal dari Buku 06 untuk memangkas latensi menjadi &lt; 10 ms. Latihan: Buku mana yang harus dirujuk jika ingin mencegah dua transaksi bersamaan membaca saldo sama dan menarik dana ganda? Jawaban: Buku 04 (Transaksi: ACID dan Isolation Level).</p>
<h4>Batas Cakupan</h4><p>Merupakan penutup konseptual Buku 01 yang menjaga batas cakupan ketat terhadap Buku 02–06.</p>
<h4>Keterkaitan</h4><p>Menutup seluruh rangkaian Bab 1–19 Buku 01 dan membuka estafet menuju Buku 02.</p>
<h4>Kesalahan umum</h4><p>Mencoba menyelesaikan masalah desain tabel yang tidak ternormalisasi atau ketiadaan indeks hanya dengan mengakali sintaksis SELECT.</p>
<p><strong>Sumber:</strong> Silberschatz, Korth &amp; Sudarshan (2020), Database System Concepts (7th ed.); PostgreSQL Official Documentation</p>
</details>
</details>
