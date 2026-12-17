<h1>Desain Database: Normalisasi hingga 3NF</h1>

<h2>Daftar Bab Buku 05</h2>

<p><strong>Batas Cakupan:</strong> Desain database (normalisasi: 1NF, 2NF, 3NF, BCNF, serta sekilas 4NF/5NF; denormalisasi terkendali dan Star Schema; ERD/EER dan pemetaan relasional; dependensi fungsional dan dekomposisi lossless; surrogate key dan pola skema modern); aplikasi (desain aplikasi, data warehouse, studi kasus Indonesia). TIDAK membahas SQL syntax (dibahas di Buku 01), DDL/DML umum (Buku 02), indeks dan EXPLAIN (Buku 03), transaksi ACID dan isolasi (Buku 04), serta view, trigger, dan stored procedure (Buku 06).</p>


<details>
<summary><h2>Bab 1: Fondasi Pemodelan Data dan Model Relasional</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperkenalkan struktur dasar model relasional Codd sebagai landasan semua proses desain tabel.</p>
<details>
<summary><h3>A. Relasi, Tuple, Atribut, dan Domain dalam Model Codd</h3></summary>
<p><strong>Catatan:</strong> Pahami istilah formal model relasional beserta padanannya di sistem basis data nyata.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu memetakan istilah akademis relasi ke istilah praktis tabel di RDBMS.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Relasi (<em>relation</em>) setara dengan tabel; <em>tuple</em> setara dengan baris; <em>atribut</em> setara dengan kolom.</li>
<li><em>Domain</em> adalah himpunan nilai atomik yang sah bagi suatu atribut.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Skema relasi: <code>R(A1, A2, ..., An)</code> di mana setiap nilai baris <code>t[Ai]</code> berasal dari <code>dom(Ai)</code>.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Identifikasi entitas bisnis. 2) Tentukan atribut beserta domain tipe dan rentang sahnya. 3) Susun skema relasi sebelum membuat tabel fisik.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Relasi <code>Produk(id, nama, harga)</code> punya 3 atribut dan berisi 120 tuple. Jika <code>dom(harga)</code> dibatasi bilangan bulat >= 0, nilai -5.000 ditolak. Latihan: Jika tabel <code>Pelanggan</code> punya 6 kolom dan 450 baris, berapa jumlah atribut dan tuple-nya? Jawaban: 6 atribut dan 450 tuple.</p>
<h4>Batas Cakupan</h4>
<p>Di luar cakupan: sintaks SQL query (Buku 01) maupun perintah DDL (Buku 02).</p>
<h4>Keterkaitan</h4>
<p>Menjadi bahasa dasar untuk kunci relasional (Bab 3) dan dependensi fungsional (Bab 8).</p>
<h4>Kesalahan umum</h4>
<p>Menyamakan urutan fisik baris di disk dengan urutan logis relasi (relasi matematis adalah himpunan tak berurutan).</p>
<p><strong>Sumber:</strong> Silberschatz et al. (2020), Database System Concepts, Bab 2 (Introduction to the Relational Model).</p>
</details>
<details>
<summary><h3>B. Sifat Himpunan Relasi: Tanpa Duplikat dan Independensi Urutan</h3></summary>
<p><strong>Catatan:</strong> Jelaskan konsekuensi bahwa sebuah relasi yang sah tak boleh memuat baris identik.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menjelaskan alasan setiap tabel wajib punya pengidentifikasi unik.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Dalam model relasional murni, tiada dua tuple yang bernilai sama persis pada semua atributnya.</li>
<li>Urutan baris maupun urutan kolom matematis tidak mengubah makna relasi.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Invarian relasi: untuk setiap dua baris lain <code>t1 != t2</code> dalam tabel, ada minimal satu atribut pembeda (dijamin oleh primary key).</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Pastikan setiap tabel punya kunci unik. 2) Jangan mengandalkan urutan baris fisik tanpa pengurutan eksplisit saat membaca data.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Dua transaksi kasir mencatat barang sama pada menit berbeda; jika tabel hanya menyimpan <code>(nama_barang, qty)</code> tanpa ID transaksi atau waktu, dua baris identik <code>('Kopi', 1)</code> bertabrakan secara makna. Menambah atribut <code>id_transaksi</code> membedakan keduanya. Latihan: Berapa baris unik tersisa jika dua baris identik digabung dalam himpunan murni? Jawaban: 1 baris.</p>
<h4>Batas Cakupan</h4>
<p>Di luar cakupan: klausa <code>ORDER BY</code> SQL (Buku 01).</p>
<h4>Keterkaitan</h4>
<p>Mendasari kewajiban pemilihan primary key pada Bab 3.</p>
<h4>Kesalahan umum</h4>
<p>Merancang tabel tanpa primary key hingga muncul baris duplikat yang sulit dihapus bertahap.</p>
<p><strong>Sumber:</strong> Elmasri & Navathe (2016), Fundamentals of Database Systems, Bab 5 (The Relational Data Model and Relational Database Constraints).</p>
</details>
<details>
<summary><h3>C. Makna Nilai NULL dalam Desain Skema: Tidak Diketahui vs Tidak Berlaku</h3></summary>
<p><strong>Catatan:</strong> Menangani kolom opsional tanpa merusak integritas logika dan agregasi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu membedakan kapan kolom boleh bernilai <code>NULL</code> dan kapan sebaiknya dipecah.</p>
<h4>Poin bahasan</h4>
<ul>
<li><code>NULL</code> bisa bermakna nilai belum diketahui, tidak berlaku bagi entitas itu, atau sengaja disembunyikan.</li>
<li>Terlalu banyak kolom <code>NULL</code> pada satu tabel menandakan adanya sub-tipe entitas yang tercampur.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Rasio kepadatan: <code>kepadatan = (sel_terisi / (jumlah_baris x jumlah_kolom)) x 100%</code>.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Tandai atribut wajib dengan aturan <code>NOT NULL</code>. 2) Jika suatu kelompok kolom hanya terisi untuk kategori tertentu (mis. > 60% NULL), pertimbangkan pemecahan tabel.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Tabel <code>Karyawan</code> berisi 1.000 baris dan 10 kolom, dengan 4 kolom khusus sales hanya terisi pada 200 karyawan sales. Sel kosong khusus sales = <code>800 x 4 = 3.200</code> sel NULL (80% kosong pada 4 kolom tersebut). Memecah atribut sales ke tabel terpisah menghilangkan 3.200 sel NULL. Latihan: Berapa persen sel terisi pada 4 kolom sales di tabel awal? Jawaban: <code>200 / 1.000 = 20%</code>.</p>
<h4>Batas Cakupan</h4>
<p>Di luar cakupan: perilaku operator <code>IS NULL</code> dalam query SQL (Buku 01).</p>
<h4>Keterkaitan</h4>
<p>Berkaitan langsung dengan pola pemodelan sub-tipe di Bab 17 dan eliminasi NULL di Bab 10.</p>
<h4>Kesalahan umum</h4>
<p>Memakai nilai ajaib seperti <code>0</code>, <code>-1</code>, atau string kosong <code>''</code> untuk menggantikan <code>NULL</code> pada angka/tanggal.</p>
<p><strong>Sumber:</strong> Elmasri & Navathe (2016), Fundamentals of Database Systems, Bab 14.1 (Informal Design Guidelines for Relation Schemas).</p>
</details>
<details>
<summary><h3>D. Perbedaan Model Konseptual, Logis, dan Fisik</h3></summary>
<p><strong>Catatan:</strong> Memetakan tiga tahapan perancangan basis data dari kebutuhan bisnis hingga implementasi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu membedakan keluaran tahap konseptual (ERD), logis (skema ternormalisasi), dan fisik (tipe data/storage).</p>
<h4>Poin bahasan</h4>
<ul>
<li><strong>Model konseptual</strong>: fokus pada entitas, atribut, dan relasi bisnis (ERD) tanpa terikat vendor RDBMS.</li>
<li><strong>Model logis</strong>: daftar tabel, primary/foreign key, dan bentuk normal (1NF-BCNF).</li>
<li><strong>Model fisik</strong>: pemilihan tipe data spesifik, partisi, dan penyimpanan di RDBMS target.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Alur desain: <code>Kebutuhan Bisnis -> Model Konseptual (ERD) -> Model Logis (Normalisasi) -> Model Fisik</code>.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Kumpulkan aturan bisnis dulu. 2) Gambar ERD konseptual bersama pemangku kepentingan. 3) Terjemahkan menjadi skema logis dan uji hingga 3NF/BCNF sebelum masuk ke fisik.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Satu proyek sistem akademik punya 8 entitas konseptual. Setelah pemetaan M:N dan normalisasi logis, jumlah tabel bertambah menjadi 12 tabel relasional. Latihan: Pada tahap mana normalisasi 1NF-3NF dilakukan? Jawaban: Tahap pemodelan logis.</p>
<h4>Batas Cakupan</h4>
<p>Di luar cakupan: tuning indeks atau penyimpanan fisik (Buku 03 dan Buku 10-12).</p>
<h4>Keterkaitan</h4>
<p>Menjadi peta jalan keseluruhan buku dari ERD (Bab 6-7) menuju normalisasi (Bab 10-13).</p>
<h4>Kesalahan umum</h4>
<p>Langsung membuat tabel fisik di produksi tanpa memvalidasi relasi dan aturan kunci di model logis.</p>
<p><strong>Sumber:</strong> Elmasri & Navathe (2016), Fundamentals of Database Systems, Bab 5 (The Relational Data Model and Relational Database Constraints).</p>
</details>
<details>
<summary><h3>E. Empat Pedoman Desain Informal Menurut Elmasri dan Navathe</h3></summary>
<p><strong>Catatan:</strong> Kenali kriteria kualitatif awal untuk menilai apakah sebuah skema tabel sudah rapi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu mengaudit skema tabel memakai empat pedoman informal sebelum masuk ke pembuktian matematis.</p>
<h4>Poin bahasan</h4>
<ul>
<li>1) Semantik atribut harus jelas (jangan mencampur dua entitas dalam satu tabel).</li>
<li>2) Minimalkan redundansi nilai dan pemborosan ruang penyimpanan.</li>
<li>3) Minimalkan nilai <code>NULL</code> pada tuple.</li>
<li>4) Cegah terbentuknya <em>spurious tuple</em> (baris palsu) saat tabel digabung kembali.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Prinsip inti: satu tabel sebaiknya merepresentasikan tepat satu konsep entitas atau satu hubungan antar entitas.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Baca nama setiap kolom dan tanyakan apakah kolom itu benar-benar milik kunci tabel. 2) Tandai kolom yang nilainya berulang identik di banyak baris. 3) Tandai kolom yang sering bernilai NULL.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Tabel <code>KaryawanProyek(nik, nama_karyawan, id_proyek, nama_proyek)</code> mencampur 2 entitas (Karyawan dan Proyek) sekaligus dalam 1 relasi. Memecahnya menjadi 3 tabel (<code>Karyawan</code>, <code>Proyek</code>, <code>Penugasan</code>) memulihkan kejelasan semantik. Latihan: Pedoman mana yang dilanggar jika penggabungan dua tabel menghasilkan baris kombinasi fiktif yang tak pernah ada di data asli? Jawaban: Pedoman ke-4 (pencegahan spurious tuple).</p>
<h4>Batas Cakupan</h4>
<p>Di luar cakupan: rumus dekomposisi lossless formal (dibahas di Bab 14).</p>
<h4>Keterkaitan</h4>
<p>Menjembatani pemahaman intuitif ke analisis anomali formal pada Bab 2.</p>
<h4>Kesalahan umum</h4>
<p>Menggabungkan data master (seperti alamat pemasok) langsung ke tabel transaksi harian.</p>
<p><strong>Sumber:</strong> Elmasri & Navathe (2016), Fundamentals of Database Systems, Bab 14.1 (Informal Design Guidelines for Relation Schemas).</p>
</details>
</details>
<details>
<summary><h2>Bab 2: Anomali Data (Insert, Update, Delete) dan Redundansi</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedah dampak nyata desain tabel yang buruk atas kebenaran data operasional.</p>
<details>
<summary><h3>A. Redundansi Data: Akar Masalah Inkonsistensi dan Pemborosan</h3></summary>
<p><strong>Catatan:</strong> Hitung dampak penyimpanan berulang ketika atribut entitas induk disimpan di tabel anak.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu mengukur tingkat redundansi di skema belum ternormalisasi.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Redundansi terjadi saat fakta sama disimpan berulang pada banyak baris.</li>
<li>Selain memboroskan ruang, redundansi menciptakan peluang nilai fakta sama saling bertentangan.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Rasio pengulangan: <code>faktor_duplikasi = jumlah_baris_anak / jumlah_entitas_induk</code>.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Hitung berapa kali atribut deskriptif (mis. nama departemen, alamat cabang) diulang. 2) Pisahkan atribut deskriptif itu ke tabel referensi tersendiri.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Sebuah universitas punya 5.000 mahasiswa yang tersebar di 10 program studi. Jika <code>nama_kaprodi</code> dan <code>gedung_prodi</code> (total 80 byte) disimpan di setiap baris mahasiswa, data itu diulang rata-rata <code>5.000 / 10 = 500</code> kali per prodi, memakan <code>5.000 x 80 = 400.000</code> byte dibanding hanya <code>10 x 80 = 800</code> byte jika dipisah (hemat 99,8%). Latihan: Berapa kali fakta gedung prodi diulang jika 1 prodi punya 350 mahasiswa di skema belum ternormalisasi? Jawaban: 350 kali.</p>
<h4>Batas Cakupan</h4>
<p>Di luar cakupan: kompresi penyimpanan tingkat disk.</p>
<h4>Keterkaitan</h4>
<p>Jelaskan motivasi utama di balik semua proses normalisasi (Bab 10-13).</p>
<h4>Kesalahan umum</h4>
<p>Menganggap kapasitas disk murah hingga redundansi di tabel OLTP tak perlu dipedulikan.</p>
<p><strong>Sumber:</strong> Silberschatz et al. (2020), Database System Concepts, Bab 7.1-7.2 (Features of Good Relational Designs).</p>
</details>
<details>
<summary><h3>B. Insertion Anomaly (Anomali Penyisipan)</h3></summary>
<p><strong>Catatan:</strong> Pahami kondisi saat fakta baru tidak bisa dimasukkan karena ketergantungan pada entitas lain.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu mendeteksi skenario di mana data baru tertahan akibat skema gabungan.</p>
<h4>Poin bahasan</h4>
<ul>
<li><em>Insertion anomaly</em> terjadi ketika kita tak bisa mencatat entitas A sebelum entitas B ada.</li>
<li>Sering terjadi jika data master digabungkan ke tabel transaksi atau penugasan.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Ciri khas: menyisipkan fakta master memaksa pengisian nilai <code>NULL</code> pada kolom kunci lain (yang ditolak oleh aturan primary key).</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Uji skenario: bisakah kita menambah program studi baru yang belum punya satu pun mahasiswa? 2) Jika tidak bisa tanpa kolom fiktif/NULL pada primary key, skema mengalami insertion anomaly.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Pada tabel gabungan <code>Kuliah(nim, nama_mhs, kode_mk, nama_mk)</code> dengan primary key <code>(nim, kode_mk)</code>, kampus membuka mata kuliah baru <code>IF401</code> yang belum punya pendaftar. Karena <code>nim</code> tak boleh <code>NULL</code>, mata kuliah <code>IF401</code> gagal disimpan (0 baris bisa dimasukkan). Latihan: Bagaimana cara menghilangkan insertion anomaly ini? Jawaban: Pisahkan tabel <code>MataKuliah(kode_mk, nama_mk)</code> tersendiri.</p>
<h4>Batas Cakupan</h4>
<p>Di luar cakupan: validasi input di kode aplikasi.</p>
<h4>Keterkaitan</h4>
<p>Menjadi alasan pemisahan dependensi parsial pada 2NF (Bab 11).</p>
<h4>Kesalahan umum</h4>
<p>Membuat baris dummy seperti <code>nim = 'DUMMY'</code> hanya agar mata kuliah baru bisa masuk ke tabel gabungan.</p>
<p><strong>Sumber:</strong> Elmasri & Navathe (2016), Fundamentals of Database Systems, Bab 14.1 (Informal Design Guidelines for Relation Schemas).</p>
</details>
<details>
<summary><h3>C. Update Anomaly (Anomali Pembaruan)</h3></summary>
<p><strong>Catatan:</strong> Mengukur risiko data bercabang ketika fakta berulang diubah tidak menyeluruh.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menghitung jumlah baris terdampak pembaruan di tabel belum ternormalisasi.</p>
<h4>Poin bahasan</h4>
<ul>
<li><em>Update anomaly</em> muncul jika mengubah satu fakta bisnis mewajibkan pembaruan banyak baris sekaligus.</li>
<li>Jika ada satu baris saja yang terlewat, basis data menjadi tidak konsisten (punya dua kebenaran berbeda).</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Beban pembaruan: di skema ter-normalisasi, mengubah 1 fakta master cukup menyentuh <code>1 baris</code>; di skema redundan, menyentuh <code>k baris</code>.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Cari atribut yang nilainya berulang di tabel transaksi. 2) Cek berapa baris harus diubah saat nilai atribut itu berubah. 3) Pindahkan atribut ke tabel induknya.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Jika kepala departemen Teknik diganti dan nama departemen beserta nama kepala disimpan di tabel <code>Karyawan</code> (berisi 400 staf Teknik), sistem harus memperbarui 400 baris. Jika aplikasi hanya mengubah 399 baris dan 1 baris gagal, muncul 2 nama kepala departemen berbeda. Latihan: Berapa baris yang perlu diperbarui jika informasi kepala departemen dipisah ke tabel <code>Departemen</code>? Jawaban: Hanya 1 baris.</p>
<h4>Batas Cakupan</h4>
<p>Di luar cakupan: penguncian baris saat UPDATE berlangsung (Buku 04).</p>
<h4>Keterkaitan</h4>
<p>Menjadi masalah utama yang diselesaikan oleh 2NF (Bab 11) dan 3NF (Bab 12).</p>
<h4>Kesalahan umum</h4>
<p>Mengandalkan skrip sinkronisasi berkala untuk menambal data master yang terduplikasi di banyak tabel.</p>
<p><strong>Sumber:</strong> Elmasri & Navathe (2016), Fundamentals of Database Systems, Bab 14.1 (Informal Design Guidelines for Relation Schemas).</p>
</details>
<details>
<summary><h3>D. Deletion Anomaly (Anomali Penghapusan)</h3></summary>
<p><strong>Catatan:</strong> Pahami risiko hilangnya informasi berharga lain secara tidak sengaja saat menghapus baris.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu mengenali situasi di mana penghapusan satu data ikut melenyapkan fakta entitas lain.</p>
<h4>Poin bahasan</h4>
<ul>
<li><em>Deletion anomaly</em> terjadi bila menghapus baris terakhir yang memuat entitas A turut menghapus semua informasi tentang entitas B.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Uji cepat: jika mahasiswa terakhir pada suatu mata kuliah mengundurkan diri dan barisnya dihapus, apakah info mata kuliah itu ikut hilang?</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Simulasikan penghapusan semua baris transaksi atau pendaftaran pada satu kelompok. 2) Periksa apakah fakta master ikut lenyap. 3) Pisahkan entitas master dari relasi.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Tabel gabungan <code>Pendaftaran(nim, kode_mk, nama_mk, sks)</code> hanya punya 1 mahasiswa terdaftar di mata kuliah <code>IF305</code> (3 SKS). Saat mahasiswa itu batal mengambil kelas dan barisnya dihapus, data bahwa <code>IF305</code> bernilai 3 SKS ikut hilang total dari basis data. Latihan: Jika tabel <code>MataKuliah</code> dipisah, berapa baris fakta mata kuliah yang tersisa setelah mahasiswa itu menghapus pendaftarannya? Jawaban: Tetap 1 baris di tabel <code>MataKuliah</code>.</p>
<h4>Batas Cakupan</h4>
<p>Di luar cakupan: fitur soft delete atau arsip historis (dibahas di Bab 18).</p>
<h4>Keterkaitan</h4>
<p>Lengkapi tiga serangkai anomali klasik (Insert, Update, Delete) yang menjadi target normalisasi.</p>
<h4>Kesalahan umum</h4>
<p>Menghapus baris di tabel gabungan tanpa menyadari hilangnya data referensi.</p>
<p><strong>Sumber:</strong> Elmasri & Navathe (2016), Fundamentals of Database Systems, Bab 14.1 (Informal Design Guidelines for Relation Schemas).</p>
</details>
<details>
<summary><h3>E. Dampak Bisnis Anomali Skema pada Aplikasi dan Pelaporan</h3></summary>
<p><strong>Catatan:</strong> Hubungkan cacat skema teknis dengan kerugian operasional di dunia nyata.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menerjemahkan anomali skema menjadi risiko akuntansi, stok, dan kepatuhan.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Inkonsistensi akibat update anomaly menyebabkan laporan manajerial menampilkan angka lain untuk entitas sama.</li>
<li>Insertion dan deletion anomaly menghambat peluncuran produk baru atau menghapus riwayat tarif.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Prinsip audit: biaya memperbaiki data kotor di produksi jauh lebih mahal daripada biaya menormalisasi skema sejak awal.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Petakan setiap tabel inti aplikasi. 2) Hitung skor risiko tiga anomali (Insert, Update, Delete). 3) Prioritaskan refactoring di tabel finansial dan master pelanggan.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Sebuah toko online menyimpan <code>nama_kategori</code> langsung di 100.000 baris produk. Saat kategori "Elektronik Rumah" diganti menjadi "Peralatan Rumah", 2.500 baris produk terlewat diperbarui hingga laporan penjualan terpecah menjadi dua kategori lain dengan selisih omzet Rp150.000.000. Latihan: Anomali jenis apa yang menyebabkan laporan terpecah tersebut? Jawaban: Update anomaly.</p>
<h4>Batas Cakupan</h4>
<p>Di luar cakupan: aturan transaksi perbankan atau pajak (Buku 04).</p>
<h4>Keterkaitan</h4>
<p>Menjadi alasan bisnis untuk mempelajari semua konsep kunci di Bab 3.</p>
<h4>Kesalahan umum</h4>
<p>Menunda perbaikan skema yang sudah terbukti redundan hingga jumlah baris mencapai jutaan.</p>
<p><strong>Sumber:</strong> Silberschatz et al. (2020), Database System Concepts, Bab 7.1-7.2 (Features of Good Relational Designs).</p>
</details>
</details>
<details>
<summary><h2>Bab 3: Kunci Relasional: Superkey, Candidate Key, Primary Key, dan Alternate Key</h2></summary>
<p><strong>Catatan:</strong> Bab ini memformalkan jenis-jenis kunci yang menjamin identitas unik setiap baris dalam tabel.</p>
<details>
<summary><h3>A. Superkey: Himpunan Atribut Penentu Unik</h3></summary>
<p><strong>Catatan:</strong> Pahami definisi paling umum dari pengidentifikasi baris.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menentukan apakah suatu kombinasi kolom adalah superkey yang sah.</p>
<h4>Poin bahasan</h4>
<ul>
<li><em>Superkey</em> adalah himpunan satu atau lebih atribut yang nilainya secara unik mengidentifikasi setiap tuple dalam relasi.</li>
<li>Menambahkan atribut apa pun ke sebuah superkey tetap menghasilkan superkey baru.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Jika <code>K</code> adalah superkey relasi <code>R</code>, maka untuk dua baris lain <code>t1 != t2</code>, pasti berlaku <code>t1[K] != t2[K]</code>.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Daftar atribut penentu unik minimal. 2) Kombinasikan dengan atribut lain untuk memahami ruang superkey. 3) Jangan langsung memakai superkey gemuk sebagai kunci utama.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Pada relasi <code>Pegawai(nip, ktp, nama, divisi)</code> dengan <code>nip</code> dan <code>ktp</code> tiap unik, maka <code>{nip}</code>, <code>{ktp}</code>, <code>{nip, nama}</code>, dan <code>{nip, ktp, divisi}</code> semuanya adalah superkey. Jika tabel punya 4 atribut dan hanya <code>nip</code> unik (abaikan <code>ktp</code>), banyaknya superkey yang mengandung <code>nip</code> adalah <code>2^3 = 8</code> himpunan. Latihan: Apakah <code>{nama, divisi}</code> termasuk superkey jika dua pegawai bernama sama bisa berada di divisi yang sama? Jawaban: Bukan superkey.</p>
<h4>Batas Cakupan</h4>
<p>Di luar cakupan: struktur indeks fisik B-Tree pada kunci (Buku 03).</p>
<h4>Keterkaitan</h4>
<p>Dasar penyaringan menuju candidate key di subbab lanjut.</p>
<h4>Kesalahan umum</h4>
<p>Memilih gabungan kolom berlebihan (seperti <code>(nip, nama, alamat)</code>) sebagai kunci tabel padahal <code>nip</code> saja sudah unik.</p>
<p><strong>Sumber:</strong> Silberschatz et al. (2020), Database System Concepts, Bab 2 (Introduction to the Relational Model).</p>
</details>
<details>
<summary><h3>B. Candidate Key: Superkey Minimal Tanpa Atribut Berlebih</h3></summary>
<p><strong>Catatan:</strong> Menyaring superkey hingga hanya menyisakan atribut yang benar-benar diperlukan untuk keunikan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu mengidentifikasi semua candidate key dari sebuah relasi.</p>
<h4>Poin bahasan</h4>
<ul>
<li><em>Candidate key</em> adalah superkey minimal: jika satu atribut saja dibuang darinya, ia bukan lagi superkey.</li>
<li>Satu relasi bisa punya lebih dari satu candidate key.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Uji minimalitas: <code>K</code> adalah candidate key bila <code>K</code> superkey dan tiada himpunan bagian sejati <code>K' ⊂ K</code> yang adalah superkey.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Mulai dari superkey yang diketahui. 2) Uji membuang tiap atribut bertahap. 3) Jika keunikan tetap terjaga, atribut itu tak perlu dan himpunan awal bukan candidate key.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Pada <code>Mahasiswa(nim, nik_ktp, email_kampus, nama)</code> di mana ketiganya (<code>nim</code>, <code>nik_ktp</code>, <code>email_kampus</code>) unik secara individual, ada tepat 3 candidate key: <code>{nim}</code>, <code>{nik_ktp}</code>, dan <code>{email_kampus}</code>. Sementara <code>{nim, nama}</code> bukan candidate key karena membuang <code>nama</code> masih menyisakan superkey <code>{nim}</code>. Latihan: Jika sebuah tabel detail pesanan unik oleh kombinasi <code>(id_pesanan, id_produk)</code> dan tidak unik jika salah satu dibuang, apakah <code>{id_pesanan, id_produk}</code> adalah candidate key? Jawaban: Ya.</p>
<h4>Batas Cakupan</h4>
<p>Di luar cakupan: cara menghitung candidate key otomatis dari dependensi fungsional (dibahas di Bab 9).</p>
<h4>Keterkaitan</h4>
<p>Menjadi syarat mutlak penentuan kunci pada 2NF, 3NF, dan BCNF (Bab 11-13).</p>
<h4>Kesalahan umum</h4>
<p>Mengira satu tabel hanya boleh punya tepat satu candidate key.</p>
<p><strong>Sumber:</strong> Elmasri & Navathe (2016), Fundamentals of Database Systems, Bab 5 (The Relational Data Model and Relational Database Constraints).</p>
</details>
<details>
<summary><h3>C. Primary Key dan Kriteria Pemilihan Terbaik</h3></summary>
<p><strong>Catatan:</strong> Memilih satu candidate key terbaik untuk dijadikan pengidentifikasi utama tabel.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu mengevaluasi candidate key berdasar stabilitas, kesederhanaan, dan privasi.</p>
<h4>Poin bahasan</h4>
<ul>
<li><em>Primary key</em> (PK) adalah satu candidate key yang dipilih desainer sebagai kunci utama tabel.</li>
<li>Kriteria PK ideal: <strong>Unik</strong>, <strong>NOT NULL</strong>, <strong>Stabil</strong> (tak pernah berubah), dan <strong>Ringkas</strong>.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Aturan stabilitas: hindari kolom yang berpotensi berubah (mis. email, nomor telepon) atau sensitif (mis. NIK KTP) sebagai PK yang dirujuk banyak tabel anak.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Bandingkan semua candidate key. 2) Singkirkan atribut yang bisa berubah oleh pengguna atau regulasi privasi. 3) Pilih kandidat paling stabil dan ringkas sebagai PK.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Tersedia 3 kandidat untuk tabel <code>Pelanggan</code>: <code>id_pelanggan</code> (stabil, 8 byte), <code>email</code> (bisa diganti pengguna, rata-rata 28 byte), dan <code>nik</code> (data sensitif). <code>id_pelanggan</code> dipilih sebagai PK karena paling stabil dan hemat ruang saat direferensikan di 1.000.000 baris transaksi (hemat <code>20 byte x 1.000.000 = 20 MB</code> di tabel anak saja). Latihan: Mengapa alamat email sebaiknya tidak dijadikan primary key tabel pengguna? Jawaban: Karena pengguna bisa mengubah alamat emailnya hingga memicu pembaruan massal di semua tabel anak.</p>
<h4>Batas Cakupan</h4>
<p>Di luar cakupan: sintaks <code>PRIMARY KEY</code> DDL (Buku 02).</p>
<h4>Keterkaitan</h4>
<p>Berlanjut langsung ke pembahasan Alternate Key dan perbandingan Surrogate Key (Bab 5).</p>
<h4>Kesalahan umum</h4>
<p>Memakai nomor KTP atau email sebagai PK lalu kesulitan saat pengguna mengganti kontak atau saat audit privasi.</p>
<p><strong>Sumber:</strong> Elmasri & Navathe (2016), Fundamentals of Database Systems, Bab 5 (The Relational Data Model and Relational Database Constraints).</p>
</details>
<details>
<summary><h3>D. Alternate Key (Secondary Unique Key)</h3></summary>
<p><strong>Catatan:</strong> Memanfaatkan candidate key lain yang tidak terpilih sebagai primary key.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menerapkan aturan keunikan pada alternate key untuk menjaga integritas bisnis.</p>
<h4>Poin bahasan</h4>
<ul>
<li><em>Alternate key</em> adalah semua candidate key yang tidak dipilih sebagai primary key.</li>
<li>Wajib diberi constraint <code>UNIQUE</code> di tingkat basis data agar tetap bebas duplikat.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Relasi kunci: <code>Jumlah Alternate Key = Jumlah Candidate Key - 1</code>.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Setelah memilih 1 PK, daftarkan sisa candidate key. 2) Tambahkan aturan <code>UNIQUE</code> pada tiap alternate key. 3) Tetapkan <code>NOT NULL</code> bila wajib ada.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Jika tabel <code>Karyawan</code> punya 3 candidate key (<code>id_karyawan</code>, <code>nip</code>, <code>email_kantor</code>) dan <code>id_karyawan</code> dipilih sebagai PK, maka ada <code>3 - 1 = 2</code> alternate key (<code>nip</code> dan <code>email_kantor</code>) yang wajib diberi aturan unik. Latihan: Jika tabel hanya punya 1 candidate key, berapa jumlah alternate key-nya? Jawaban: 0.</p>
<h4>Batas Cakupan</h4>
<p>Di luar cakupan: implementasi indeks unik internal (Buku 03).</p>
<h4>Keterkaitan</h4>
<p>Lengkapi pengelolaan semua candidate key sebelum masuk ke Foreign Key di Bab 4.</p>
<h4>Kesalahan umum</h4>
<p>Melupakan constraint <code>UNIQUE</code> pada kolom seperti <code>kode_sku</code> atau <code>email</code> karena mengira aplikasi sudah mengeceknya.</p>
<p><strong>Sumber:</strong> Elmasri & Navathe (2016), Fundamentals of Database Systems, Bab 5 (The Relational Data Model and Relational Database Constraints).</p>
</details>
<details>
<summary><h3>E. Composite Key (Kunci Gabungan): Kapan Dipakai dan Kapan Dihindari</h3></summary>
<p><strong>Catatan:</strong> Pahami penggunaan dua atau lebih kolom sebagai satu kunci utama.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menilai kecocokan composite key di tabel penghubung M:N vs tabel induk.</p>
<h4>Poin bahasan</h4>
<ul>
<li><em>Composite key</em> adalah kunci yang terdiri atas 2 atribut atau lebih, mis. <code>(id_pesanan, id_produk)</code>.</li>
<li>Sangat alami di tabel jembatan (junction table) relasi many-to-many jika kombinasi keduanya memang hanya muncul sekali.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Trade-off: composite key mencegah duplikasi pasangan otomatis tanpa indeks tambahan, tetapi membuat rujukan foreign key dari tabel cucu menjadi lebih lebar.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Gunakan composite PK di tabel jembatan M:N yang tidak dirujuk tabel lain dan tidak mengizinkan entri duplikat. 2) Pertimbangkan surrogate key bila baris itu punya entitas anak lagi atau boleh berulang.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Tabel <code>PeranPengguna(id_pengguna, id_peran)</code> punya 2 kolom tiap 8 byte (total 16 byte). Tabel ini tidak punya tabel anak, hingga composite PK <code>(id_pengguna, id_peran)</code> langsung mencegah satu pengguna mendapat peran sama dua kali. Latihan: Kapan sebuah composite PK <code>(id_pesanan, id_produk)</code> tidak cocok dipakai? Jawaban: Jika satu pesanan boleh punya dua baris terpisah untuk produk sama (mis. varian catatan berbeda).</p>
<h4>Batas Cakupan</h4>
<p>Di luar cakupan: tata letak indeks composite (Buku 03).</p>
<h4>Keterkaitan</h4>
<p>Dasar utama untuk memahami dependensi parsial 2NF di Bab 11.</p>
<h4>Kesalahan umum</h4>
<p>Memakai composite key 4-5 kolom sebagai PK lalu merujuk kelima kolom itu ke tiga tingkat tabel anak.</p>
<p><strong>Sumber:</strong> Silberschatz et al. (2020), Database System Concepts, Bab 2 (Introduction to the Relational Model).</p>
</details>
</details>
<details>
<summary><h2>Bab 4: Foreign Key, Integritas Referensial, dan Kardinalitas Relasi</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas penghubung antar tabel agar relasi data tak pernah yatim atau putus.</p>
<details>
<summary><h3>A. Konsep Foreign Key dan Integritas Referensial</h3></summary>
<p><strong>Catatan:</strong> Pahami peran kunci tamu dalam menjaga tautan sah antar tabel.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu mendefinisikan syarat integritas referensial antara tabel anak dan tabel induk.</p>
<h4>Poin bahasan</h4>
<ul>
<li><em>Foreign key</em> (FK) adalah atribut pada relasi anak yang merujuk ke candidate key (umumnya PK) pada relasi induk.</li>
<li><em>Integritas referensial</em> menjamin setiap nilai FK non-NULL harus cocok dengan nilai kunci yang benar-benar ada di tabel induk.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Invarian FK: <code>π_FK(R_anak) - {NULL} ⊆ π_PK(R_induk)</code>.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Pastikan tipe data FK persis sama dengan PK yang dirujuk. 2) Tentukan apakah FK boleh <code>NULL</code> (hubungan opsional) atau wajib <code>NOT NULL</code> (hubungan wajib).</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Tabel <code>Pesanan(id_pesanan, id_pelanggan)</code> merujuk ke <code>Pelanggan(id_pelanggan)</code> yang berisi ID <code>{1, 2, 3}</code>. Percobaan menyisipkan pesanan dengan <code>id_pelanggan = 99</code> ditolak karena 99 tiada di himpunan induk. Latihan: Bolehkah kolom FK bernilai <code>NULL</code> pada desain skema opsional (mis. <code>id_voucher</code> pada pesanan)? Jawaban: Ya, saat hubungan bersifat opsional dan kolom tidak disetel <code>NOT NULL</code>.</p>
<h4>Batas Cakupan</h4>
<p>Di luar cakupan: sintaks DDL <code>REFERENCES</code> secara mendalam (Buku 02).</p>
<h4>Keterkaitan</h4>
<p>Menjadi penopang hubungan 1:1, 1:N, dan M:N pada pemetaan ERD Bab 7.</p>
<h4>Kesalahan umum</h4>
<p>Menghapus constraint FK di basis data produksi dengan alasan performa tanpa strategi pembersihan baris yatim.</p>
<p><strong>Sumber:</strong> PostgreSQL Docs (current), Bab 5.5 (Constraints), https://www.postgresql.org/docs/current/ddl-constraints.html.</p>
</details>
<details>
<summary><h3>B. Aksi Referensial Saat Induk Diubah atau Dihapus (RESTRICT, CASCADE, SET NULL)</h3></summary>
<p><strong>Catatan:</strong> Memilih perilaku paling aman ketika baris induk dihapus atau kuncinya diperbarui.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu memilih opsi aksi referensial sesuai risiko bisnis tiap tabel.</p>
<h4>Poin bahasan</h4>
<ul>
<li><code>RESTRICT / NO ACTION</code>: menolak penghapusan baris induk jika masih ada baris anak yang merujuknya.</li>
<li><code>CASCADE</code>: otomatis ikut menghapus (atau memperbarui) semua baris anak terkait.</li>
<li><code>SET NULL</code>: mengubah nilai FK di tabel anak menjadi <code>NULL</code> saat induk dihapus.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Aturan keselamatan: jangan pernah memakai <code>ON DELETE CASCADE</code> pada data finansial atau transaksi (faktur, pembayaran) karena satu penghapusan induk bisa melenyapkan semua riwayat audit.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Gunakan <code>RESTRICT</code> secara default untuk entitas utama (Pelanggan -> Pesanan). 2) Gunakan <code>CASCADE</code> hanya pada detail komposisi yang memang tidak bermakna tanpa induk (mis. item keranjang sementara). 3) Gunakan <code>SET NULL</code> untuk referensi opsional.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Pelanggan #10 punya 25 baris di <code>Pesanan</code> dan 40 baris di <code>Pembayaran</code>. Jika memakai <code>ON DELETE CASCADE</code> dan admin tidak sengaja menghapus Pelanggan #10, total <code>1 + 25 + 40 = 66</code> baris hilang seketika. Dengan <code>RESTRICT</code>, penghapusan diblokir sebelum 1 baris pun hilang. Latihan: Opsi mana yang paling tepat untuk relasi <code>Pesanan -> KodePromo</code> bila promo lama dihapus tetapi pesanan harus tetap utuh? Jawaban: <code>RESTRICT</code> atau <code>SET NULL</code> (jika riwayat promo sudah disalin ke faktur).</p>
<h4>Batas Cakupan</h4>
<p>Di luar cakupan: penundaan pengecekan constraint <code>DEFERRABLE</code> pada transaksi (Buku 04).</p>
<h4>Keterkaitan</h4>
<p>Berkaitan dengan desain soft delete pada Bab 18.</p>
<h4>Kesalahan umum</h4>
<p>Memasang <code>ON DELETE CASCADE</code> pada semua FK otomatis lewat generator ORM.</p>
<p><strong>Sumber:</strong> PostgreSQL Docs (current), Bab 5.5 (Constraints), https://www.postgresql.org/docs/current/ddl-constraints.html.</p>
</details>
<details>
<summary><h3>C. Kardinalitas Relasi: 1:1, 1:N, dan M:N</h3></summary>
<p><strong>Catatan:</strong> Memetakan batasan jumlah entitas yang boleh berpasangan dalam sebuah hubungan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menentukan rasio kardinalitas maksimum antar dua entitas bisnis.</p>
<h4>Poin bahasan</h4>
<ul>
<li><strong>1:1 (One-to-One)</strong>: satu baris A berpasangan dengan maksimal satu baris B, dan sebaliknya.</li>
<li><strong>1:N (One-to-Many)</strong>: satu baris A bisa terhubung ke banyak baris B, tetapi satu baris B hanya milik satu A.</li>
<li><strong>M:N (Many-to-Many)</strong>: banyak baris A bisa terhubung ke banyak baris B melalui tabel perantara.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Penempatan FK: pada 1:N, FK selalu diletakkan di sisi <strong>N (banyak)</strong>; pada M:N, dibuat tabel baru dengan dua FK.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Ajukan dua pertanyaan arah: "Satu A maksimal punya berapa B?" dan "Satu B maksimal milik berapa A?". 2) Ambil nilai maksimum tiap arah untuk menentukan 1:1, 1:N, atau M:N.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Satu kategori punya banyak produk (1 -> N), dan satu produk hanya masuk satu kategori utama (1 <- 1), hingga kardinalitasnya 1:N dan <code>id_kategori</code> ditaruh di tabel <code>Produk</code>. Jika 1 produk boleh masuk 3 kategori sekaligus, kardinalitas berubah menjadi M:N. Latihan: Jika 1 pesanan memuat hingga 20 produk dan 1 produk bisa muncul di 5.000 pesanan, apa kardinalitas relasi Pesanan dan Produk? Jawaban: M:N.</p>
<h4>Batas Cakupan</h4>
<p>Di luar cakupan: notasi grafik ERD secara rinci (dibahas pada Bab 6).</p>
<h4>Keterkaitan</h4>
<p>Dasar aturan pemetaan ERD ke tabel pada Bab 7.</p>
<h4>Kesalahan umum</h4>
<p>Menaruh kolom daftar ID dipisah koma (mis. <code>kategori_ids = '1,4,7'</code>) untuk menghindari pembuatan tabel jembatan M:N.</p>
<p><strong>Sumber:</strong> Elmasri & Navathe (2016), Fundamentals of Database Systems, Bab 5 (The Relational Data Model and Relational Database Constraints).</p>
</details>
<details>
<summary><h3>D. Partisipasi Total (Wajib) vs Partisipasi Parsial (Opsional)</h3></summary>
<p><strong>Catatan:</strong> Membedakan kardinalitas minimum (0 vs 1) pada setiap sisi relasi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menerjemahkan kewajiban keberadaan hubungan ke aturan <code>NOT NULL</code>.</p>
<h4>Poin bahasan</h4>
<ul>
<li><em>Partisipasi parsial</em> (minimum 0): entitas boleh berdiri sendiri tanpa pasangan relasi.</li>
<li><em>Partisipasi total</em> (minimum 1): setiap entitas wajib terhubung ke minimal satu pasangan relasi.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Pemetaan fisik sisi-1 wajib: sisi dengan partisipasi total atas entitas lain menerapkan constraint <code>NOT NULL</code> pada kolom FK-nya.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Tentukan nilai minimum (0 atau 1) selain maksimum (1 atau N). 2) Jika sisi anak wajib punya induk, setel FK menjadi <code>NOT NULL</code>.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Setiap baris <code>ItemPesanan</code> wajib milik tepat satu <code>Pesanan</code> (partisipasi total, FK <code>NOT NULL</code>), sedang seorang <code>Pelanggan</code> boleh mendaftar tanpa pernah berbelanja (partisipasi parsial, 0 pesanan). Latihan: Jika tabel <code>Karyawan</code> punya kolom <code>id_mentor</code> yang merujuk ke karyawan lain dan tidak semua karyawan punya mentor, apa jenis partisipasinya? Jawaban: Partisipasi parsial (FK boleh <code>NULL</code>).</p>
<h4>Batas Cakupan</h4>
<p>Di luar cakupan: constraint lintas tabel kompleks via trigger (Buku 06).</p>
<h4>Keterkaitan</h4>
<p>Digunakan langsung saat membaca notasi gagak (crow's foot) pada Bab 6.</p>
<h4>Kesalahan umum</h4>
<p>Menjadikan semua FK boleh <code>NULL</code> hingga baris anak bisa tercipta tanpa induk yang jelas.</p>
<p><strong>Sumber:</strong> Elmasri & Navathe (2016), Fundamentals of Database Systems, Bab 5 (The Relational Data Model and Relational Database Constraints).</p>
</details>
<details>
<summary><h3>E. Relasi Rekursif (Self-Referencing) untuk Struktur Hierarki</h3></summary>
<p><strong>Catatan:</strong> Memodelkan entitas yang berhubungan dengan entitas lain di tabel yang sama.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu merancang FK yang merujuk ke PK tabelnya sendiri (adjacency list).</p>
<h4>Poin bahasan</h4>
<ul>
<li><em>Self-referencing FK</em> menghubungkan baris anak ke baris induk dalam satu tabel, seperti struktur manajer-bawahan atau kategori bertingkat.</li>
<li>Baris akar (root) punya nilai FK = <code>NULL</code>.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Skema dasar: <code>Kategori(id PK, nama, parent_id FK REFERENCES Kategori(id))</code>.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Tambahkan kolom <code>parent_id</code> bertipe sama dengan PK. 2) Izinkan <code>NULL</code> khusus untuk simpul akar. 3) Tambahkan constraint <code>CHECK (id <> parent_id)</code> agar baris tidak menunjuk dirinya sendiri.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Sebuah pohon kategori terdiri atas 1 akar (Elektronik, <code>parent_id = NULL</code>), 3 subkategori level-1, dan 12 subkategori level-2. Total ada 16 baris dalam 1 tabel dan 15 nilai <code>parent_id</code> non-NULL. Latihan: Berapa jumlah baris akar (<code>parent_id IS NULL</code>) jika semua produk berada di bawah satu akar utama? Jawaban: 1 baris.</p>
<h4>Batas Cakupan</h4>
<p>Di luar cakupan: kueri <code>WITH RECURSIVE</code> SQL (Buku 01).</p>
<h4>Keterkaitan</h4>
<p>Menjadi opsi pertama sebelum membandingkan pola hierarki lain di Bab 17.</p>
<h4>Kesalahan umum</h4>
<p>Lupa menambahkan pengecekan siklus agar A tidak menunjuk B sedang B menunjuk A.</p>
<p><strong>Sumber:</strong> Silberschatz et al. (2020), Database System Concepts, Bab 2 (Introduction to the Relational Model).</p>
</details>
</details>
<details>
<summary><h2>Bab 5: Natural Key vs Surrogate Key (Auto-Increment, UUIDv4, UUIDv7)</h2></summary>
<p><strong>Catatan:</strong> Bab ini membandingkan pemilihan kunci alami bisnis atas kunci buatan sistem beserta konsekuensi skalabilitasnya.</p>
<details>
<summary><h3>A. Definisi Natural Key vs Surrogate Key</h3></summary>
<p><strong>Catatan:</strong> Pahami perbedaan kunci yang berasal dari domain bisnis dengan kunci buatan basis data.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu mengklasifikasikan apakah suatu PK termasuk natural atau surrogate key.</p>
<h4>Poin bahasan</h4>
<ul>
<li><em>Natural key</em>: atribut bisnis yang sudah punya arti di dunia nyata dan unik (mis. kode negara ISO, ISBN buku, kode bandara IATA).</li>
<li><em>Surrogate key</em>: pengidentifikasi buatan internal (seperti integer berurutan atau UUID) yang tidak punya makna bisnis.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Aturan praktis: gunakan natural key hanya jika dijamin tak pernah berubah dan ringkas; gunakan surrogate key bila atribut bisnis bisa berubah atau terlalu lebar.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Evaluasi stabilitas atribut bisnis saat 10 tahun ke depan. 2) Jika berisiko berubah (nama perusahaan, nomor induk lokal, email), pilih surrogate key sebagai PK dan jadikan atribut bisnis sebagai alternate key (<code>UNIQUE</code>).</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Tabel <code>Negara</code> memakai kode ISO-3166 <code>'ID'</code> (2 byte, stabil) sebagai natural PK. Sebaliknya, tabel <code>Pengguna</code> memakai <code>id BIGSERIAL</code> (8 byte) sebagai surrogate PK dan tetap memasang <code>UNIQUE</code> pada <code>email</code>. Latihan: Jika kode cabang ritel sering direorganisasi ulang tiap 2 tahun, kunci mana yang lebih aman menjadi PK yang dirujuk jutaan transaksi? Jawaban: Surrogate key.</p>
<h4>Batas Cakupan</h4>
<p>Di luar cakupan: tata cara pembuatan sequence DDL (Buku 02).</p>
<h4>Keterkaitan</h4>
<p>Melanjutkan kriteria pemilihan Primary Key dari Bab 3.</p>
<h4>Kesalahan umum</h4>
<p>Memakai surrogate key lalu lupa memberi constraint <code>UNIQUE</code> pada natural key bisnis hingga muncul duplikat entitas.</p>
<p><strong>Sumber:</strong> Elmasri & Navathe (2016), Fundamentals of Database Systems, Bab 5 (The Relational Data Model and Relational Database Constraints).</p>
</details>
<details>
<summary><h3>B. Surrogate Key Integer Berurutan: SMALLINT, INT, dan BIGINT</h3></summary>
<p><strong>Catatan:</strong> Memilih lebar tipe bilangan bulat agar kapasitas ID tidak habis di tengah jalan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menghitung kapasitas maksimum dan ukuran penyimpanan kunci integer.</p>
<h4>Poin bahasan</h4>
<ul>
<li><code>INT</code> (32-bit bertanda) menampung hingga ~2,14 miliar nilai positif; <code>BIGINT</code> (64-bit bertanda) hingga ~9,22 x 10^18.</li>
<li>Kelebihan: ukuran sangat kecil (4 atau 8 byte), berurutan (ramah atas penyisipan B-Tree), dan mudah dibaca saat debugging.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Rumus habisnya ID 32-bit: <code>hari_tersisa = 2.147.483.647 / (sisipan_per_detik x 86.400)</code>.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Gunakan <code>BIGINT</code> sebagai default untuk tabel transaksi, log, atau entitas yang tumbuh cepat. 2) Gunakan <code>INT</code>/<code>SMALLINT</code> hanya untuk tabel referensi statis kecil. 3) Hindari mempublikasikan ID berurutan mentah ke URL publik jika sensitif enumerasi.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Sebuah layanan mencatat 500 peristiwa/detik (<code>43.200.000</code> baris/hari). Jika memakai <code>INT</code> 32-bit, kapasitas 2,147 miliar habis dalam <code>2.147.483.647 / 43.200.000 ≈ 49,7</code> hari. Dengan <code>BIGINT</code> 64-bit, kapasitas bertahan jutaan tahun. Latihan: Berapa penghematan memori per 10 juta baris pada FK jika memilih <code>BIGINT</code> (8 byte) dibanding <code>UUID</code> (16 byte)? Jawaban: <code>8 byte x 10.000.000 = 80 MB</code> per kolom FK.</p>
<h4>Batas Cakupan</h4>
<p>Di luar cakupan: penyetelan fragmentasi indeks B-Tree secara rinci (Buku 03).</p>
<h4>Keterkaitan</h4>
<p>Menjadi pembanding langsung atas UUIDv4 dan UUIDv7 pada subbab lanjut.</p>
<h4>Kesalahan umum</h4>
<p>Memakai tipe <code>INT</code> 32-bit untuk tabel log transaksi besar hingga mengalami overflow di produksi.</p>
<p><strong>Sumber:</strong> PostgreSQL Docs (current), Bab 5.5 (Constraints), https://www.postgresql.org/docs/current/ddl-constraints.html.</p>
</details>
<details>
<summary><h3>C. UUIDv4 vs UUIDv7: Keacakan vs Urutan Waktu</h3></summary>
<p><strong>Catatan:</strong> Pahami dampak struktur bit UUID atas lokalitas penyimpanan dan ukuran tabel.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu membedakan keunggulan UUIDv7 yang terurut waktu dibanding UUIDv4 yang acak total.</p>
<h4>Poin bahasan</h4>
<ul>
<li><code>UUIDv4</code> (128-bit / 16 byte) punya 122 bit acak; sangat bagus untuk pembuatan ID di klien/offline tanpa koordinasi, tetapi penyisipan acak memperbesar fragmentasi halaman indeks.</li>
<li><code>UUIDv7</code> (RFC 9562) menaruh stempel waktu Unix milidetik (48 bit) di bagian depan hingga nilainya bertambah secara monotonik.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Ukuran standar: UUID biner = <code>16 byte</code> (bukan disimpan sebagai teks <code>VARCHAR(36)</code> yang memakan 36+ byte).</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Pilih <code>UUIDv7</code> (atau ULID) bila butuh ID 128-bit terdistribusi sekaligus ingin penyisipan tetap berurutan. 2) Simpan selalu dalam tipe biner native (<code>UUID</code> di PostgreSQL, <code>BINARY(16)</code> di MySQL).</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Menyimpan 10 juta baris dengan UUID sebagai string <code>CHAR(36)</code> memakan <code>360 MB</code> hanya untuk kolom ID, sedang tipe <code>UUID</code> biner 16 byte memakan <code>160 MB</code> (hemat 200 MB atau 55,6%). Latihan: Mengapa UUIDv7 lebih ramah atas cache halaman memori dibanding UUIDv4 saat menyisipkan jutaan baris? Jawaban: Karena baris baru selalu masuk ke ujung kanan indeks berdasar waktu, tidak tersebar acak ke semua halaman.</p>
<h4>Batas Cakupan</h4>
<p>Di luar cakupan: pembangkitan UUID di sisi replikasi multi-region (Buku 13-17).</p>
<h4>Keterkaitan</h4>
<p>Berkaitan erat dengan desain sistem multi-layanan dan keamanan enumerasi ID.</p>
<h4>Kesalahan umum</h4>
<p>Menyimpan UUID sebagai <code>VARCHAR(36)</code> ber-collation UTF-8 di MySQL lalu menggunakannya sebagai clustered primary key.</p>
<p><strong>Sumber:</strong> Kleppmann (2017), DDIA, Bab 2 (Data Models and Query Languages).</p>
</details>
<details>
<summary><h3>D. Risiko Eksposur Kunci Berurutan dan Strategi Dual-ID</h3></summary>
<p><strong>Catatan:</strong> Menggabungkan efisiensi surrogate key internal dengan keamanan identifier publik.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu merancang pola dual-ID (<code>id BIGINT</code> internal + <code>public_id UUID</code> eksternal).</p>
<h4>Poin bahasan</h4>
<ul>
<li>Mengekspos <code>id</code> integer berurutan di API publik membocorkan volume bisnis (jumlah pengguna/pesanan harian) dan memudahkan serangan enumerasi.</li>
<li>Pola dual-ID memakai <code>id BIGINT</code> untuk semua relasi FK internal (kecil & cepat) dan <code>public_id UUID UNIQUE</code> khusus untuk URL/API eksternal.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Trade-off: menambah 16 byte + 1 indeks unik di tabel induk, tetapi menjaga semua tabel anak tetap memakai FK 8 byte.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Gunakan <code>id BIGINT PK</code> sebagai acuan semua <code>FOREIGN KEY</code> internal. 2) Tambahkan kolom <code>public_id UUID UNIQUE NOT NULL</code> untuk dikembalikan ke klien/API. 3) Jangan pernah mengekspos PK internal pada endpoint publik.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Tabel <code>Pesanan</code> (10 juta baris) dirujuk oleh 50 juta baris <code>ItemPesanan</code>. Dengan dual-ID, <code>ItemPesanan</code> cukup menyimpan FK 8 byte (400 MB) alih-alih 16 byte UUID (800 MB), menghemat 400 MB di tabel anak sembari tetap menyembunyikan nomor urut pesanan dari publik. Latihan: Kolom mana yang dijadikan target <code>FOREIGN KEY</code> pada pola dual-ID? Jawaban: Kolom <code>id BIGINT</code> internal.</p>
<h4>Batas Cakupan</h4>
<p>Di luar cakupan: mekanisme otorisasi API (RBAC/JWT).</p>
<h4>Keterkaitan</h4>
<p>Lengkapi strategi pemilihan kunci pada studi kasus aplikasi Indonesia di Bab 19.</p>
<h4>Kesalahan umum</h4>
<p>Menjadikan <code>public_id</code> (teks/UUID) sebagai target semua FK hingga tabel anak ikut membengkak.</p>
<p><strong>Sumber:</strong> Kleppmann (2017), DDIA, Bab 2 (Data Models and Query Languages).</p>
</details>
<details>
<summary><h3>E. Ringkasan Matriks Pemilihan Kunci Utama</h3></summary>
<p><strong>Catatan:</strong> Menyusun pedoman cepat memilih PK untuk setiap jenis tabel dalam proyek.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu memutuskan jenis PK yang tepat dalam hitungan menit berdasar karakteristik tabel.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Tabel lookup statis kecil (< 1.000 baris): natural key singkat (kode ISO) atau <code>SMALLINT/INT</code>.</li>
<li>Tabel transaksi inti berelasi padat: <code>BIGINT</code> (plus <code>public_id UUID</code> jika terekspos API).</li>
<li>Tabel jembatan M:N murni tanpa tabel anak: composite PK <code>(fk1, fk2)</code>.</li>
<li>Tabel dibuat terdesentralisasi dari banyak perangkat/klien: <code>UUIDv7</code> biner.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Aturan tunggal: kunci utama harus stabil selamanya, ringkas, dan unik mutlak.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Klasifikasikan tabel ke dalam salah satu dari 4 kategori di atas. 2) Validasi bahwa natural key bisnis tetap dijaga dengan constraint <code>UNIQUE</code>.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Sebuah aplikasi e-commerce punya 15 tabel: 3 tabel kode referensi (natural/SMALLINT), 4 tabel jembatan M:N (composite PK), dan 8 tabel entitas/transaksi utama (<code>BIGINT</code> + dual-ID pada 3 tabel publik). Latihan: Jika ada tabel log aktivitas yang ditulis oleh 200 perangkat IoT saat offline sebelum sinkronisasi, jenis PK mana yang paling tepat? Jawaban: <code>UUIDv7</code> (atau UUIDv4) biner agar tidak terjadi tabrakan ID antar perangkat.</p>
<h4>Batas Cakupan</h4>
<p>Di luar cakupan: sharding lintas klaster (Buku 13-17).</p>
<h4>Keterkaitan</h4>
<p>Menutup bagian fondasi kunci sebelum memasuki pemodelan visual ERD pada Bab 6.</p>
<h4>Kesalahan umum</h4>
<p>Menggunakan satu jenis kunci secara kaku untuk semua tabel tanpa melihat fungsi tabelnya.</p>
<p><strong>Sumber:</strong> Elmasri & Navathe (2016), Fundamentals of Database Systems, Bab 5 (The Relational Data Model and Relational Database Constraints).</p>
</details>
</details>
<details>
<summary><h2>Bab 6: Entity-Relationship Diagram (ERD): Entitas, Atribut, dan Notasi</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas perancangan model konseptual berbasis ERD sebelum diterjemahkan menjadi tabel relasional.</p>
<details>
<summary><h3>A. Entitas Kuat, Entitas Lemah, dan Atribut Kunci</h3></summary>
<p><strong>Catatan:</strong> Membedakan objek bisnis yang berdiri sendiri dari objek yang eksistensinya bergantung pada induk.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu mengidentifikasi entitas lemah (weak entity) dan partial key-nya.</p>
<h4>Poin bahasan</h4>
<ul>
<li><em>Entitas kuat</em> punya kunci utama sendiri yang unik secara global dalam tabelnya.</li>
<li><em>Entitas lemah</em> tidak punya kunci lengkap sendiri dan bergantung pada <em>identifying owner</em> lewat relasi pengidentifikasi, hanya punya <em>partial key</em> (discriminator).</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Kunci penuh entitas lemah = <code>(PK_Entitas_Induk, Partial_Key_Entitas_Lemah)</code>.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Uji apakah objek bisa eksis tanpa induknya. 2) Jika tidak bisa dan nomor urutnya berulang per induk (mis. nomor cicilan ke-1, ke-2 per pinjaman), tandai sebagai entitas lemah.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Entitas <code>Pinjaman</code> (id=501, 502) punya entitas lemah <code>Cicilan</code> dengan <code>nomor_cicilan</code> (1, 2, 3). Nomor cicilan 1 muncul pada pinjaman 501 dan 502, hingga kunci penuhnya adalah <code>(id_pinjaman, nomor_cicilan)</code>. Latihan: Jika ada 100 pinjaman tiap 12 cicilan, berapa total baris cicilan yang tersimpan dan berapa nilai unik <code>nomor_cicilan</code> saja? Jawaban: 1.200 baris total dengan hanya 12 nilai unik <code>nomor_cicilan</code>.</p>
<h4>Batas Cakupan</h4>
<p>Di luar cakupan: pemetaan fisik SQL dari entitas lemah (dibahas di Bab 7).</p>
<h4>Keterkaitan</h4>
<p>Melanjutkan konsep model konseptual dari Bab 1D.</p>
<h4>Kesalahan umum</h4>
<p>Menjadikan <code>nomor_cicilan</code> sebagai primary key tunggal padahal berulang di setiap pinjaman.</p>
<p><strong>Sumber:</strong> Elmasri & Navathe (2016), Fundamentals of Database Systems, Bab 3 (Data Modeling Using the Entity-Relationship Model).</p>
</details>
<details>
<summary><h3>B. Klasifikasi Atribut: Simpel, Komposit, Multi-Nilai, dan Turunan</h3></summary>
<p><strong>Catatan:</strong> Mengenali empat jenis atribut pada ERD yang menentukan cara pemecahan kolom nantinya.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu membedakan atribut komposit, multi-nilai, dan turunan dari kebutuhan pengguna.</p>
<h4>Poin bahasan</h4>
<ul>
<li><em>Komposit</em>: bisa dipecah menjadi sub-bagian bermakna (mis. <code>alamat</code> -> jalan, kota, kode_pos).</li>
<li><em>Multi-nilai</em> (multi-valued): satu entitas bisa punya banyak nilai sekaligus (mis. beberapa nomor telepon).</li>
<li><em>Turunan</em> (derived): nilainya bisa dihitung dari atribut lain (mis. <code>umur</code> dari <code>tanggal_lahir</code>).</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Aturan desain: atribut multi-nilai tak boleh langsung menjadi satu kolom di 1NF; atribut turunan umumnya tidak disimpan permanen kecuali untuk optimasi baca terkendali.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Pecah atribut komposit jika aplikasi perlu menyaring/mengurutkan per komponen (mis. berdasar <code>kota</code>). 2) Tandai atribut multi-nilai untuk dipisah ke tabel baru. 3) Hindari menyimpan atribut turunan yang cepat basi.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Dari 6 atribut mahasiswa (<code>nim</code>, <code>nama_lengkap</code>, <code>alamat_lengkap</code>, <code>daftar_hobi</code>, <code>tanggal_lahir</code>, <code>usia</code>): 1 atribut komposit (<code>alamat_lengkap</code>), 1 multi-nilai (<code>daftar_hobi</code>), dan 1 turunan (<code>usia</code>). Latihan: Jika <code>usia</code> tetap disimpan sebagai kolom statis di tabel mahasiswa, masalah apa yang muncul setiap tahun? Jawaban: Nilai menjadi usang dan tidak akurat begitu hari ulang tahun terlewati.</p>
<h4>Batas Cakupan</h4>
<p>Di luar cakupan: generated columns SQL (Buku 02).</p>
<h4>Keterkaitan</h4>
<p>Menjadi masukan langsung bagi aturan atomisitas 1NF pada Bab 10.</p>
<h4>Kesalahan umum</h4>
<p>Menyimpan kolom <code>total_belanja</code> yang bisa dihitung dari detail tanpa mekanisme pembaruan atau kebutuhan denormalisasi yang jelas.</p>
<p><strong>Sumber:</strong> Elmasri & Navathe (2016), Fundamentals of Database Systems, Bab 3 (Data Modeling Using the Entity-Relationship Model).</p>
</details>
<details>
<summary><h3>C. Notasi ERD: Chen vs Crow&#x27;s Foot (Martin)</h3></summary>
<p><strong>Catatan:</strong> Baca dua notasi diagram paling populer di literatur akademis dan perangkat lunak industri.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menerjemahkan simbol kardinalitas pada notasi Chen dan Crow's Foot.</p>
<h4>Poin bahasan</h4>
<ul>
<li><strong>Notasi Chen</strong>: entitas berupa persegi panjang, atribut berupa oval, relasi berupa belah ketupat dengan angka/huruf (1, N, M).</li>
<li><strong>Notasi Crow's Foot</strong>: atribut ditulis dalam kotak entitas, kardinalitas dan partisipasi digambar di ujung garis (garis tunggal = 1, gagak tiga cabang = banyak, lingkaran = 0/opsional).</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Empat simbol ujung Crow's Foot: <code>||</code> (tepat satu / wajib 1), <code>o|</code> (nol atau satu), <code>|<</code> (satu atau lebih / wajib banyak), <code>o<</code> (nol atau banyak).</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Gunakan notasi Chen untuk merancang konsep awal atau presentasi akademis. 2) Gunakan Crow's Foot saat mendesain skema aplikasi karena lebih ringkas untuk puluhan tabel.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Garis antara <code>Departemen</code> dan <code>Pegawai</code> punya ujung <code>||</code> di sisi Departemen dan <code>o<</code> di sisi Pegawai. Artinya: satu departemen boleh punya 0 atau banyak pegawai, dan setiap pegawai wajib masuk tepat 1 departemen. Latihan: Apa arti simbol ujung <code>|<</code>? Jawaban: Wajib minimal satu atau banyak (partisipasi total sisi banyak).</p>
<h4>Batas Cakupan</h4>
<p>Di luar cakupan: alat menggambar diagram spesifik (mis. Mermaid atau dbdiagram).</p>
<h4>Keterkaitan</h4>
<p>Menyajikan simbol visual untuk kardinalitas dan partisipasi dari Bab 4C-4D.</p>
<h4>Kesalahan umum</h4>
<p>Membalik penempatan simbol ujung garis Crow's Foot hingga relasi 1:N terbaca terbalik.</p>
<p><strong>Sumber:</strong> Silberschatz et al. (2020), Database System Concepts, Bab 6 (Database Design Using the E-R Model).</p>
</details>
<details>
<summary><h3>D. Derajat Relasi: Unary, Binary, dan Ternary</h3></summary>
<p><strong>Catatan:</strong> Membedakan hubungan yang melibatkan satu, dua, atau tiga entitas sekaligus.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menentukan kapan sebuah skenario bisnis butuh relasi ternary alih-alih tiga relasi binary.</p>
<h4>Poin bahasan</h4>
<ul>
<li><em>Unary (derajat 1)</em>: entitas berhubungan dengan dirinya sendiri (mis. karyawan membawahi karyawan).</li>
<li><em>Binary (derajat 2)</em>: dua entitas berhubungan (paling umum).</li>
<li><em>Ternary (derajat 3)</em>: tiga entitas terikat dalam satu fakta bersamaan (mis. <code>Pemasok</code> memasok <code>Komponen</code> ke <code>Proyek</code>).</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Uji keutuhan ternary: apakah kombinasi <code>(A, B, C)</code> menyimpan informasi yang hilang jika dipecah menjadi tiga pasangan <code>(A,B)</code>, <code>(B,C)</code>, dan <code>(A,C)</code>?</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Periksa apakah relasi melibatkan 3 pihak sekaligus. 2) Uji apakah gabungan tiga relasi binary menghasilkan fakta palsu (connection trap). 3) Jika ya, pertahankan sebagai relasi ternary.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Pemasok S1 memasok Part P1 ke Proyek J1; Pemasok S1 juga memasok Part P2 ke Proyek J2. Jika dipecah menjadi tabel binary <code>(S,P)</code>, <code>(P,J)</code>, <code>(S,J)</code> lalu digabung ulang, akan muncul kombinasi palsu bahwa S1 memasok P2 ke J1 padahal tak pernah terjadi. Latihan: Berapa jumlah FK di tabel hasil pemetaan relasi ternary? Jawaban: 3 FK (satu ke tiap entitas).</p>
<h4>Batas Cakupan</h4>
<p>Di luar cakupan: aljabar relasional JOIN secara rinci (Buku 01).</p>
<h4>Keterkaitan</h4>
<p>Jelaskan kasus connection trap yang berkaitan dengan lossless-join pada Bab 14.</p>
<h4>Kesalahan umum</h4>
<p>Memecah relasi ternary <code>(Dokter, Pasien, Resep/Tanggal)</code> menjadi tiga tabel binary terpisah hingga konteks keterikatannya hilang.</p>
<p><strong>Sumber:</strong> Elmasri & Navathe (2016), Fundamentals of Database Systems, Bab 3 (Data Modeling Using the Entity-Relationship Model).</p>
</details>
<details>
<summary><h3>E. Enhanced ER (EER): Generalisasi dan Spesialisasi (Supertype/Subtype)</h3></summary>
<p><strong>Catatan:</strong> Memodelkan entitas yang punya atribut umum bersama serta atribut khusus per kategori.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menentukan batasan disjoint vs overlapping serta total vs partial pada hierarki entitas.</p>
<h4>Poin bahasan</h4>
<ul>
<li><em>Supertype</em> menyimpan atribut umum (mis. <code>AkunBank</code>: no_rek, saldo); <em>Subtype</em> menyimpan atribut khusus (mis. <code>Tabungan</code> vs <code>Giro</code>).</li>
<li>Batasan <em>Disjoint (d)</em>: satu baris hanya boleh masuk 1 subtype; <em>Overlapping (o)</em>: boleh masuk lebih dari 1 subtype.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Empat kombinasi EER: <code>{Disjoint, Total}</code>, <code>{Disjoint, Partial}</code>, <code>{Overlapping, Total}</code>, dan <code>{Overlapping, Partial}</code>.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Kumpulkan atribut untuk semua kategori ke supertype. 2) Kelompokkan atribut spesifik per sub-kategori. 3) Tentukan apakah satu entitas bisa punya dua peran sekaligus (mis. seseorang bisa menjadi Dosen sekaligus Mahasiswa -> Overlapping).</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Entitas <code>Pengguna</code> dibagi menjadi <code>Pembeli</code> dan <code>Penjual</code> di marketplace. Karena satu pengguna bisa membeli sekaligus berjualan, spesialisasi bersifat <code>Overlapping</code>. Latihan: Untuk spesialisasi <code>Kendaraan</code> menjadi <code>Motor</code> dan <code>Mobil</code>, batasan mana yang tepat? Jawaban: Disjoint (satu kendaraan tidak bisa sekaligus motor dan mobil).</p>
<h4>Batas Cakupan</h4>
<p>Di luar cakupan: pewarisan tabel SQL lanjutan secara sintaks DDL (Buku 02).</p>
<h4>Keterkaitan</h4>
<p>Dasar langsung bagi teknik pemetaan supertype/subtype di Bab 7F.</p>
<h4>Kesalahan umum</h4>
<p>Menumpuk 20 kolom khusus berbagai sub-tipe ke dalam satu tabel raksasa penuh nilai <code>NULL</code>.</p>
<p><strong>Sumber:</strong> Elmasri & Navathe (2016), Fundamentals of Database Systems, Bab 4 (The Enhanced Entity-Relationship Model).</p>
</details>
</details>
<details>
<summary><h2>Bab 7: Pemetaan ERD ke Skema Relasional (1:1, 1:N, M:N, Entitas Lemah)</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan algoritma langkah demi langkah mengubah diagram ERD/EER menjadi daftar tabel relasional.</p>
<details>
<summary><h3>A. Langkah 1-2: Pemetaan Entitas Kuat dan Entitas Lemah</h3></summary>
<p><strong>Catatan:</strong> Mengonversi kotak entitas utama beserta atribut komposit dan entitas bergantung.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu mengubah entitas kuat, atribut komposit, dan entitas lemah menjadi tabel dengan PK tepat.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Setiap entitas kuat menjadi 1 tabel; atribut komposit dipecah menjadi kolom-kolom komponennya (hanya komponen daun yang masuk tabel).</li>
<li>Setiap entitas lemah menjadi 1 tabel yang mewarisi PK pemiliknya sebagai FK, lalu membentuk PK gabungan <code>(PK_Pemilik, Partial_Key)</code>.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Aturan entitas lemah: FK ke pemilik wajib <code>NOT NULL</code> dan umumnya memakai <code>ON DELETE CASCADE</code> bila pemilik dihapus.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Buat tabel untuk semua entitas kuat dulu. 2) Buat tabel entitas lemah sambil menyertakan PK entitas induknya.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Entitas kuat <code>Pegawai(nip, nama(depan, belakang))</code> dipetakan menjadi <code>Pegawai(nip PK, nama_depan, nama_belakang)</code> (atribut komposit <code>nama</code> hilang diganti 2 kolom komponen). Entitas lemah <code>Tanggungan(nama_tanggungan, hubungan)</code> milik Pegawai menjadi <code>Tanggungan(nip FK, nama_tanggungan, hubungan, PK(nip, nama_tanggungan))</code>. Latihan: Jika entitas lemah punya partial key <code>no_urut</code>, kolom apa saja yang membentuk PK-nya? Jawaban: <code>(PK_induk, no_urut)</code>.</p>
<h4>Batas Cakupan</h4>
<p>Di luar cakupan: pemilihan surrogate key ekstra jika PK gabungan terlalu lebar (Bab 5E).</p>
<h4>Keterkaitan</h4>
<p>Menjadi dua langkah pembuka algoritma resmi pemetaan ER-to-Relational Elmasri & Navathe.</p>
<h4>Kesalahan umum</h4>
<p>Memasukkan nama atribut komposit sekaligus sub-komponennya hingga terjadi duplikasi data.</p>
<p><strong>Sumber:</strong> Elmasri & Navathe (2016), Fundamentals of Database Systems, Bab 9 (Relational Database Design by ER- and EER-to-Relational Mapping).</p>
</details>
<details>
<summary><h3>B. Langkah 3: Pemetaan Relasi Binary 1:1 (Tiga Opsi Penempatan)</h3></summary>
<p><strong>Catatan:</strong> Memilih strategi terbaik untuk hubungan satu-ke-satu berdasar partisipasi total atau parsial.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu memilih antara penggabungan tabel, penempatan FK di satu sisi, atau tabel terpisah.</p>
<h4>Poin bahasan</h4>
<ul>
<li><strong>Opsi 1 (FK di sisi partisipasi total)</strong>: jika salah satu sisi wajib berpasangan, taruh FK di sisi wajib itu dan beri constraint <code>UNIQUE</code>.</li>
<li><strong>Opsi 2 (Gabung 1 tabel)</strong>: jika kedua sisi wajib berpasangan (total-total), gabungkan menjadi satu tabel.</li>
<li><strong>Opsi 3 (Tabel relasi)</strong>: hanya jika kedua sisi sangat jarang berpasangan (keduanya parsial ekstrem).</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Syarat mutlak FK pada 1:1: kolom FK wajib diberi constraint <code>UNIQUE</code> agar satu induk tidak dirujuk oleh dua baris anak.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Cek apakah salah satu sisi punya partisipasi total. 2) Jika ya, taruh <code>FK UNIQUE NOT NULL</code> di sisi tersebut. 3) Jika kedua sisi total dan tiada alasan pemisahan akses/keamanan, gabung tabel.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Setiap <code>Departemen</code> (20 baris) wajib dipimpin tepat 1 <code>Manajer</code> dari 500 <code>Pegawai</code>. Sisi Departemen bersifat partisipasi total, sedang Pegawai parsial (hanya 20/500 = 4% menjadi manajer). Pilihan terbaik: taruh <code>nip_manajer UNIQUE NOT NULL</code> di tabel <code>Departemen</code> (0 sel NULL). Latihan: Mengapa menaruh <code>id_departemen</code> di tabel <code>Pegawai</code> pada kasus ini kurang efisien? Jawaban: Karena 480 dari 500 pegawai (96%) akan bernilai <code>NULL</code>.</p>
<h4>Batas Cakupan</h4>
<p>Di luar cakupan: pemecahan vertikal untuk performa I/O (Bab 16).</p>
<h4>Keterkaitan</h4>
<p>Terapkan konsep partisipasi total/parsial dari Bab 4D.</p>
<h4>Kesalahan umum</h4>
<p>Lupa menambahkan constraint <code>UNIQUE</code> pada FK relasi 1:1 hingga relasi diam-diam berubah menjadi 1:N.</p>
<p><strong>Sumber:</strong> Elmasri & Navathe (2016), Fundamentals of Database Systems, Bab 9 (Relational Database Design by ER- and EER-to-Relational Mapping).</p>
</details>
<details>
<summary><h3>C. Langkah 4: Pemetaan Relasi Binary 1:N</h3></summary>
<p><strong>Catatan:</strong> Tentukan sisi penempatan foreign key pada hubungan satu-ke-banyak yang paling sering dijumpai.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu memetakan relasi 1:N beserta atribut milik relasi tersebut.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Selalu masukkan PK dari sisi <strong>1</strong> sebagai FK di tabel sisi <strong>N</strong>.</li>
<li>Jika relasi punya atribut sendiri (mis. <code>tanggal_mulai</code>), atribut itu ikut diletakkan di tabel sisi N.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Aturan tunggal: FK di sisi N tak boleh diberi constraint <code>UNIQUE</code> (karena satu induk boleh muncul berkali-kali).</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Identifikasi tabel sisi-1 dan tabel sisi-N. 2) Salin PK sisi-1 ke sisi-N sebagai FK. 3) Setel <code>NOT NULL</code> jika sisi-N berpartisipasi total.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Relasi <code>1 Kategori</code> punya <code>N Produk</code>. Tabel <code>Produk</code> mendapat kolom <code>id_kategori FK</code>. Jika ada 15 kategori dan 3.000 produk, tabel <code>Kategori</code> tetap berukuran 15 baris tanpa pengulangan nama produk. Latihan: Di mana atribut <code>tanggal_gabung</code> diletakkan pada relasi 1 Departemen punya N Karyawan? Jawaban: Di tabel <code>Karyawan</code> (sisi N).</p>
<h4>Batas Cakupan</h4>
<p>Di luar cakupan: indeks pada kolom FK (Buku 03).</p>
<h4>Keterkaitan</h4>
<p>Menjadi pola relasi paling dominan di mayoritas skema OLTP.</p>
<h4>Kesalahan umum</h4>
<p>Menaruh daftar ID anak sebagai array atau teks di tabel sisi-1.</p>
<p><strong>Sumber:</strong> Elmasri & Navathe (2016), Fundamentals of Database Systems, Bab 9 (Relational Database Design by ER- and EER-to-Relational Mapping).</p>
</details>
<details>
<summary><h3>D. Langkah 5: Pemetaan Relasi Binary M:N (Tabel Jembatan)</h3></summary>
<p><strong>Catatan:</strong> Membentuk tabel penghubung untuk menampung pasangan hubungan banyak-ke-banyak.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu merancang junction table lengkap dengan PK dan atribut relasinya.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Buat tabel relasi baru yang berisi FK ke tabel A dan FK ke tabel B.</li>
<li>Primary key tabel baru umumnya berupa gabungan <code>(FK_A, FK_B)</code>, dan semua atribut relasi ditaruh di tabel ini.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Jika pasangan sama boleh muncul berkali-kali (mis. siswa mengambil mata kuliah sama ulang semester depan), tambahkan atribut pembeda (seperti <code>semester</code> atau surrogate PK) ke dalam kunci.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Buat tabel baru bernama gabungan bermakna (mis. <code>Pendaftaran</code> atau <code>ItemPesanan</code>). 2) Tambahkan dua kolom FK <code>NOT NULL</code>. 3) Tambahkan atribut relasi (mis. <code>nilai</code>, <code>qty</code>, <code>harga_satuan</code>).</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Relasi M:N antara <code>Mahasiswa</code> dan <code>MataKuliah</code> menghasilkan tabel <code>KRS(nim FK, kode_mk FK, semester, nilai_akhir)</code> dengan PK <code>(nim, kode_mk, semester)</code>. Jika 1.000 mahasiswa tiap mengambil 6 mata kuliah per semester, tabel <code>KRS</code> menampung <code>6.000</code> baris per semester. Latihan: Di mana atribut <code>jumlah_beli</code> dan <code>harga_saat_beli</code> pada relasi M:N <code>Pesanan</code>-<code>Produk</code> harus disimpan? Jawaban: Di tabel jembatan <code>ItemPesanan</code>.</p>
<h4>Batas Cakupan</h4>
<p>Di luar cakupan: sintaks JOIN tiga tabel (Buku 01).</p>
<h4>Keterkaitan</h4>
<p>Menghilangkan atribut multi-nilai dan repeating group sesuai syarat 1NF (Bab 10).</p>
<h4>Kesalahan umum</h4>
<p>Membuat kolom bernomor seperti <code>produk_1, produk_2, produk_3</code> di tabel <code>Pesanan</code> alih-alih membuat tabel M:N.</p>
<p><strong>Sumber:</strong> Elmasri & Navathe (2016), Fundamentals of Database Systems, Bab 9 (Relational Database Design by ER- and EER-to-Relational Mapping).</p>
</details>
<details>
<summary><h3>E. Langkah 6-7: Pemetaan Atribut Multi-Nilai dan Relasi N-ary (Ternary)</h3></summary>
<p><strong>Catatan:</strong> Mengubah daftar nilai berulang serta relasi tiga arah menjadi tabel relasional valid.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu memetakan atribut multi-nilai dan relasi ternary ke tabel ternormalisasi.</p>
<h4>Poin bahasan</h4>
<ul>
<li><em>Atribut multi-nilai</em> dipindah ke tabel baru berkolom <code>(FK_Entitas, nilai_atribut)</code> dengan PK gabungan keduanya.</li>
<li><em>Relasi N-ary (N >= 3)</em> dipetakan menjadi 1 tabel baru yang punya N kolom FK merujuk ke tiap entitas peserta.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>PK relasi ternary: kombinasi dari semua FK entitas peserta (kecuali ada batasan kardinalitas khusus yang membuat sebagian subset FK sudah unik).</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Untuk setiap atribut multi-nilai, buat tabel terpisah agar tidak melanggar 1NF. 2) Untuk relasi ternary, buat tabel penghubung ber-3 FK plus atribut relasinya (mis. <code>kuantitas</code>).</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Entitas <code>Karyawan</code> punya atribut multi-nilai <code>keahlian</code>. Dipetakan menjadi tabel <code>KeahlianKaryawan(id_karyawan FK, nama_keahlian)</code> dengan PK <code>(id_karyawan, nama_keahlian)</code>. Jika rata-rata karyawan punya 3 keahlian untuk 200 karyawan, tabel baru berisi 600 baris. Latihan: Berapa kolom kunci asing minimal di tabel hasil pemetaan relasi ternary <code>(Dokter, Pasien, Obat)</code>? Jawaban: 3 kolom FK.</p>
<h4>Batas Cakupan</h4>
<p>Di luar cakupan: tipe data array non-standar PostgreSQL untuk kasus khusus.</p>
<h4>Keterkaitan</h4>
<p>Berkaitan langsung dengan pencegahan pelanggaran 1NF di Bab 10.</p>
<h4>Kesalahan umum</h4>
<p>Menyimpan atribut multi-nilai sebagai string dipisah tanda koma dalam satu kolom teks.</p>
<p><strong>Sumber:</strong> Elmasri & Navathe (2016), Fundamentals of Database Systems, Bab 9 (Relational Database Design by ER- and EER-to-Relational Mapping).</p>
</details>

<details>
<summary><h3>F. Pemetaan Hierarki EER (Supertype/Subtype): Tiga Strategi Tabel</h3></summary>
<p><strong>Catatan:</strong> Memilih pola tabel fisik terbaik untuk generalisasi/spesialisasi pada RDBMS relasional.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu membandingkan strategi Single Table, Class Table (Joined), dan Concrete Table.</p>
<h4>Poin bahasan</h4>
<ul>
<li><strong>Strategi 1 (Single Table Inheritance)</strong>: 1 tabel gabungan untuk supertype + semua subtype plus kolom <code>tipe</code> (banyak NULL, 0 JOIN).</li>
<li><strong>Strategi 2 (Class Table / Joined)</strong>: 1 tabel supertype + 1 tabel per subtype yang berbagi PK yang sama (0 NULL, butuh JOIN).</li>
<li><strong>Strategi 3 (Concrete Table)</strong>: hanya tabel per subtype tanpa tabel induk (duplikasi atribut umum, sulit membuat FK ke seluruh supertype).</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Pilihan paling bersih secara normalisasi: <strong>Strategi 2 (Class Table)</strong> untuk subtype dengan banyak kolom spesifik atau kebutuhan FK terpusat ke induk.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Hitung jumlah kolom khusus tiap subtype. 2) Jika sedikit (<= 3 kolom) dan disjoint, Strategi 1 praktis. 3) Jika banyak kolom khusus atau bersifat overlapping, gunakan Strategi 2.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Supertype <code>Pembayaran</code> (id, tanggal, nominal) memiliki 3 subtype dengan masing-masing 5 atribut khusus (<code>TransferBank</code>, <code>KartuKredit</code>, <code>DompetDigital</code>). Memakai Strategi 2 menghasilkan 4 tabel tanpa sel NULL berlebih dan menjaga seluruh FK dari tabel <code>Faktur</code> tetap merujuk ke <code>Pembayaran(id)</code>. Latihan: Strategi mana yang paling sulit direferensikan oleh satu kolom <code>FOREIGN KEY</code> tunggal dari tabel lain? Jawaban: Strategi 3 (Concrete Table).</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas pola polimorfik ORM lebih lanjut (dibahas di Bab 17).</p>
<h4>Keterkaitan</h4>
<p>Menerjemahkan model konseptual EER Bab 6E ke skema logis relasional.</p>
<h4>Kesalahan umum</h4>
<p>Memakai Concrete Table padahal banyak tabel lain perlu merujuk ke entitas induk secara seragam.</p>
<p><strong>Sumber:</strong> Elmasri, R. dan Navathe, S. B. (2016), Fundamentals of Database Systems, edisi ke-7, Bab 9 (Relational Database Design by ER- and EER-to-Relational Mapping).</p>
</details>
</details>
<details>
<summary><h2>Bab 8: Dependensi Fungsional (Functional Dependency) dan Aksioma Armstrong</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperkenalkan alat ukur matematis utama di balik semua tingkat normalisasi.</p>
<details>
<summary><h3>A. Definisi Functional Dependency (X -&gt; Y) dari Aturan Bisnis</h3></summary>
<p><strong>Catatan:</strong> Pahami arti penentuan fungsional dan perbedaan antara contoh data sesaat dengan aturan bisnis.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menuliskan daftar dependensi fungsional dari deskripsi kasus bisnis.</p>
<h4>Poin bahasan</h4>
<ul>
<li><code>X -> Y</code> (X menentukan secara fungsional Y) berarti: jika dua baris punya nilai <code>X</code> yang sama, keduanya wajib punya nilai <code>Y</code> yang sama.</li>
<li>Dependensi fungsional berasal dari semantik/aturan bisnis, bukan sekadar kebetulan isi tabel saat ini.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Definisi formal: <code>∀ t1, t2 ∈ r: t1[X] = t2[X] => t1[Y] = t2[Y]</code>.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Baca aturan bisnis dengan teliti (mis. "Satu NIM hanya dimiliki satu mahasiswa"). 2) Tuliskan arah panah dari penentu (determinan) ke yang ditentukan (<code>nim -> nama, tanggal_lahir</code>). 3) Jangan menyimpulkan FD hanya dari 3 baris sampel data.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Pada data sampel 5 baris, kebetulan setiap kota hanya punya 1 pelanggan hingga tampak seolah <code>kota -> nama_pelanggan</code>. Namun menurut aturan bisnis, satu kota bisa dihuni ribuan pelanggan; maka <code>kota -> nama_pelanggan</code> tidak berlaku, melainkan <code>id_pelanggan -> nama_pelanggan, kota</code>. Latihan: Jika satu kode pos selalu berada di tepat satu kota, bagaimana penulisan FD-nya? Jawaban: <code>kode_pos -> kota</code>.</p>
<h4>Batas Cakupan</h4>
<p>Di luar cakupan: multi-valued dependency (dibahas sekilas di Bab 15).</p>
<h4>Keterkaitan</h4>
<p>Menjadi bahan bakar utama bagi definisi 2NF, 3NF, dan BCNF (Bab 11-13).</p>
<h4>Kesalahan umum</h4>
<p>Menyimpulkan aturan FD hanya dari sampel data kecil yang kebetulan unik.</p>
<p><strong>Sumber:</strong> Silberschatz et al. (2020), Database System Concepts, Bab 7.4-7.5 (Functional Dependencies & Normal Forms).</p>
</details>
<details>
<summary><h3>B. FD Trivial, Non-Trivial, dan Completely Non-Trivial</h3></summary>
<p><strong>Catatan:</strong> Memilah dependensi yang selalu benar secara logika dari dependensi yang membawa aturan bisnis nyata.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu mengidentifikasi FD trivial yang bisa diabaikan saat uji normalisasi.</p>
<h4>Poin bahasan</h4>
<ul>
<li><em>FD Trivial</em>: <code>X -> Y</code> di mana <code>Y ⊆ X</code> (selalu benar di tabel apa pun, mis. <code>{nim, nama} -> nim</code>).</li>
<li><em>FD Non-Trivial</em>: <code>Y</code> tidak sepenuhnya bagian dari <code>X</code>.</li>
<li><em>Completely Non-Trivial</em>: <code>X ∩ Y = ∅</code> (sisi kanan dan kiri tidak beririsan sama sekali).</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Aturan uji BCNF/3NF: hanya FD non-trivial yang perlu diperiksa atas syarat superkey.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Periksa setiap FD <code>X -> Y</code>. 2) Buang atribut sisi kanan yang sudah ada di sisi kiri (dekomposisi trivial). 3) Fokus pada FD yang completely non-trivial.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Dari <code>{A, B} -> {B, C}</code>, atribut <code>B</code> bersifat trivial karena sudah ada di kiri; bagian non-trivial murninya adalah <code>{A, B} -> C</code>. Latihan: Apakah <code>{id_pesanan, id_produk} -> id_pesanan</code> termasuk FD trivial? Jawaban: Ya, karena <code>id_pesanan</code> adalah subset dari sisi kiri.</p>
<h4>Batas Cakupan</h4>
<p>Di luar cakupan: aljabar himpunan secara abstrak di luar kebutuhan skema.</p>
<h4>Keterkaitan</h4>
<p>Menyederhanakan himpunan FD sebelum menghitung penutupan dan canonical cover di Bab 9.</p>
<h4>Kesalahan umum</h4>
<p>Panik saat melihat FD trivial seperti <code>(A, B) -> A</code> dan menganggapnya melanggar normalisasi.</p>
<p><strong>Sumber:</strong> Silberschatz et al. (2020), Database System Concepts, Bab 7.4-7.5 (Functional Dependencies & Normal Forms).</p>
</details>
<details>
<summary><h3>C. Tiga Aksioma Armstrong: Reflexivity, Augmentation, dan Transitivity</h3></summary>
<p><strong>Catatan:</strong> Kenali tiga aturan inferensi dasar yang lengkap dan sah untuk menurunkan semua FD tersirat.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menurunkan FD baru dari sekumpulan FD dasar memakai aksioma Armstrong.</p>
<h4>Poin bahasan</h4>
<ul>
<li><strong>Reflexivity</strong>: jika <code>Y ⊆ X</code>, maka <code>X -> Y</code>.</li>
<li><strong>Augmentation</strong>: jika <code>X -> Y</code>, maka <code>XZ -> YZ</code> untuk sembarang atribut <code>Z</code>.</li>
<li><strong>Transitivity</strong>: jika <code>X -> Y</code> dan <code>Y -> Z</code>, maka <code>X -> Z</code>.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Aksioma ini bersifat <em>sound</em> (selalu benar) dan <em>complete</em> (mampu menurunkan semua FD logis dalam penutupan <code>F+</code>).</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Mulai dari himpunan FD dasar <code>F</code>. 2) Terapkan transitivity untuk menyambung rantai penentu. 3) Terapkan augmentation jika perlu menambah atribut konteks ke kedua sisi.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Diketahui <code>nim -> id_prodi</code> dan <code>id_prodi -> nama_fakultas</code>. Dengan aturan Transitivity, bisa diturunkan FD baru <code>nim -> nama_fakultas</code>. Latihan: Jika diketahui <code>kode_pos -> kota</code>, FD apa yang sah menurut aturan Augmentation dengan atribut <code>negara</code>? Jawaban: <code>{kode_pos, negara} -> {kota, negara}</code>.</p>
<h4>Batas Cakupan</h4>
<p>Di luar cakupan: pembuktian formal kelengkapan aksioma di luar penerapan praktis.</p>
<h4>Keterkaitan</h4>
<p>Melahirkan aturan turunan praktis pada subbab D dan algoritma closure di Bab 9.</p>
<h4>Kesalahan umum</h4>
<p>Mengira bahwa jika <code>AB -> C</code> maka otomatis berlaku <code>A -> C</code> (ini salah dan tidak sah).</p>
<p><strong>Sumber:</strong> Silberschatz et al. (2020), Database System Concepts, Bab 7.4-7.5 (Functional Dependencies & Normal Forms).</p>
</details>
<details>
<summary><h3>D. Aturan Turunan: Union, Decomposition, dan Pseudotransitivity</h3></summary>
<p><strong>Catatan:</strong> Mempercepat manipulasi himpunan FD tanpa harus mengulang pembuktian dari awal.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu memecah sisi kanan FD dan menggabungkan dua FD bersisi kiri sama.</p>
<h4>Poin bahasan</h4>
<ul>
<li><strong>Union</strong>: jika <code>X -> Y</code> dan <code>X -> Z</code>, maka <code>X -> YZ</code>.</li>
<li><strong>Decomposition</strong>: jika <code>X -> YZ</code>, maka <code>X -> Y</code> dan <code>X -> Z</code>.</li>
<li><strong>Pseudotransitivity</strong>: jika <code>X -> Y</code> dan <code>WY -> Z</code>, maka <code>WX -> Z</code>.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Perhatian penting: sisi kanan boleh dipecah (Decomposition), tetapi sisi kiri <strong>tak pernah boleh</strong> dipecah sembarangan!</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Gunakan Decomposition untuk mengubah setiap FD menjadi ber-atribut tunggal di sisi kanan. 2) Gunakan Union untuk merapikan tabel sama sisi kirinya.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: FD <code>id_karyawan -> {nama, gaji, divisi}</code> dipecah menjadi 3 FD atomik di kanan: <code>id_karyawan -> nama</code>, <code>id_karyawan -> gaji</code>, dan <code>id_karyawan -> divisi</code>. Sebaliknya, dari <code>{id_pesanan, id_produk} -> qty</code> tak boleh diturunkan <code>id_pesanan -> qty</code>. Latihan: Jika diketahui <code>A -> B</code> dan <code>BC -> D</code>, FD baru apa yang didapat dengan Pseudotransitivity? Jawaban: <code>AC -> D</code>.</p>
<h4>Batas Cakupan</h4>
<p>Di luar cakupan: aturan inferensi non-FD.</p>
<h4>Keterkaitan</h4>
<p>Digunakan langsung dalam algoritma Canonical Cover (Bab 9).</p>
<h4>Kesalahan umum</h4>
<p>Memecah sisi kiri dari <code>(A, B) -> C</code> menjadi <code>A -> C</code> dan <code>B -> C</code> (kesalahan logika paling sering).</p>
<p><strong>Sumber:</strong> Silberschatz et al. (2020), Database System Concepts, Bab 7.4-7.5 (Functional Dependencies & Normal Forms).</p>
</details>
<details>
<summary><h3>E. Full Functional Dependency vs Partial &amp; Transitive Dependency</h3></summary>
<p><strong>Catatan:</strong> Mengklasifikasikan tiga bentuk ketergantungan yang menjadi penentu langsung 2NF dan 3NF.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu membedakan ketergantungan penuh, parsial, dan transitif pada sebuah skema.</p>
<h4>Poin bahasan</h4>
<ul>
<li><strong>Full FD</strong>: <code>X -> Y</code> tetap tidak berlaku jika salah satu atribut di <code>X</code> dibuang.</li>
<li><strong>Partial Dependency</strong>: <code>Y</code> bergantung hanya pada sebagian dari candidate key gabungan.</li>
<li><strong>Transitive Dependency</strong>: <code>X -> Y</code> dan <code>Y -> Z</code> di mana <code>Y</code> bukan candidate key dan <code>Z</code> bukan bagian kunci.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Peta normalisasi: <code>2NF</code> membasmi Partial Dependency; <code>3NF</code> membasmi Transitive Dependency.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Tentukan semua candidate key. 2) Periksa apakah ada atribut non-kunci yang hanya bergantung pada sebagian PK gabungan (Partial). 3) Periksa apakah ada atribut non-kunci yang menentukan atribut non-kunci lain (Transitive).</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Pada skema <code>Detail(id_order, id_produk, nama_produk, qty)</code> dengan PK <code>(id_order, id_produk)</code>: <code>(id_order, id_produk) -> qty</code> adalah Full FD, sedang <code>id_produk -> nama_produk</code> adalah Partial Dependency. Jika ada <code>id_order -> id_pelanggan -> nama_pelanggan</code>, maka <code>id_order -> nama_pelanggan</code> melalui <code>id_pelanggan</code> adalah Transitive Dependency. Latihan: Mungkinkah sebuah tabel dengan PK tunggal (1 kolom) punya Partial Dependency? Jawaban: Tidak mungkin, karena kunci 1 kolom tidak punya bagian sejati non-kosong.</p>
<h4>Batas Cakupan</h4>
<p>Di luar cakupan: detail algoritma pemecahan 2NF dan 3NF (dibahas di Bab 11 dan 12).</p>
<h4>Keterkaitan</h4>
<p>Menjembatani teori FD Bab 8 ke semua bab normalisasi (Bab 10-13).</p>
<h4>Kesalahan umum</h4>
<p>Menganggap tabel ber-PK tunggal masih perlu dicek atas 2NF (padahal tabel 1NF ber-PK tunggal tanpa candidate key gabungan lain otomatis sudah 2NF).</p>
<p><strong>Sumber:</strong> Elmasri & Navathe (2016), Fundamentals of Database Systems, Bab 14.3 (Normal Forms Based on Primary Keys).</p>
</details>
</details>
<details>
<summary><h2>Bab 9: Penutupan Atribut (Attribute Closure) dan Canonical Cover</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas metode algoritmis untuk menemukan kunci tabel dan menyederhanakan daftar dependensi fungsional.</p>
<details>
<summary><h3>A. Algoritma Penutupan Atribut (X+)</h3></summary>
<p><strong>Catatan:</strong> Hitung semua atribut yang bisa ditentukan langsung maupun tidak langsung oleh himpunan X.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menjalankan iterasi <code>X+</code> dengan tepat pada kertas kerja desain.</p>
<h4>Poin bahasan</h4>
<ul>
<li><em>Attribute closure</em> <code>X+</code> di bawah himpunan FD <code>F</code> adalah semua atribut yang ditentukan secara fungsional oleh <code>X</code>.</li>
<li>Digunakan untuk menguji apakah <code>X -> Y</code> berlaku (cukup cek apakah <code>Y ⊆ X+</code>) dan menguji apakah <code>X</code> adalah superkey.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Algoritma: <code>hasil = X; ulangi: untuk tiap (A -> B) dalam F: jika A ⊆ hasil maka hasil = hasil ∪ B; hingga tiada perubahan.</code></p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Inisialisasi <code>hasil</code> dengan atribut di <code>X</code>. 2) Pindai semua FD dan tambahkan sisi kanan bila semua sisi kiri sudah ada di <code>hasil</code>. 3) Ulangi hingga satu putaran penuh tidak menambah atribut baru.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Relasi <code>R(A, B, C, D, E)</code> dengan <code>F = {A -> B, BC -> D, D -> E}</code>. Hitung <code>{A, C}+</code>: awal <code>{A, C}</code>; lewat <code>A -> B</code> menjadi <code>{A, B, C}</code>; lewat <code>BC -> D</code> menjadi <code>{A, B, C, D}</code>; lewat <code>D -> E</code> menjadi <code>{A, B, C, D, E}</code>. Karena mencakup semua 5 atribut <code>R</code>, maka <code>{A, C}</code> adalah superkey! Latihan: Hitung <code>{B, C}+</code> pada himpunan <code>F</code> yang sama! Jawaban: <code>{B, C, D, E}</code> (bukan superkey karena tidak memuat A).</p>
<h4>Batas Cakupan</h4>
<p>Di luar cakupan: komputasi himpunan lengkap <code>F+</code> yang berukuran eksponensial.</p>
<h4>Keterkaitan</h4>
<p>Menjadi alat hitung inti untuk mencari candidate key pada subbab B dan uji BCNF di Bab 13.</p>
<h4>Kesalahan umum</h4>
<p>Berhenti melakukan iterasi setelah 1 kali lewat padahal atribut baru yang masuk memicu FD di baris atas.</p>
<p><strong>Sumber:</strong> Silberschatz et al. (2020), Database System Concepts, Bab 7.4-7.5 (Functional Dependencies & Normal Forms).</p>
</details>
<details>
<summary><h3>B. Menemukan Seluruh Candidate Key Secara Sistematis</h3></summary>
<p><strong>Catatan:</strong> Menghindari tebak-tebakan saat menentukan kunci tabel yang punya banyak dependensi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu mengklasifikasikan atribut kiri-saja, kanan-saja, dan kedua sisi untuk menemukan semua candidate key.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Atribut yang <strong>tak pernah muncul di sisi kanan</strong> FD mana pun wajib masuk ke setiap candidate key.</li>
<li>Atribut yang <strong>hanya muncul di sisi kanan</strong> dan bukan di sisi kiri tak pernah menjadi bagian candidate key.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Strategi cepat: bentuk inti <code>K_inti</code> dari atribut yang tak pernah ada di sisi kanan <code>F</code>, lalu hitung <code>K_inti+</code>. Jika sudah mencakup semua atribut <code>R</code>, maka <code>K_inti</code> adalah satu-satunya candidate key!</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Kelompokkan atribut menjadi L (kiri saja/tidak muncul di kanan), R (kanan saja), dan LR (muncul di kedua sisi). 2) Uji <code>L+</code>. 3) Jika belum mencakup semua atribut, tambahkan kombinasi dari kelompok LR bertahap dan cek minimalitasnya.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Relasi <code>R(A, B, C, D)</code> dengan <code>F = {A -> B, B -> C, C -> A}</code> dan <code>D</code> hanya di kiri (tidak muncul di kanan). Kelompok tanpa sisi kanan = <code>{D}</code>, LR = <code>{A, B, C}</code>. Karena <code>{D}+ = {D}</code> belum penuh, uji <code>{A, D}+ = {A, B, C, D}</code>, <code>{B, D}+ = {A, B, C, D}</code>, <code>{C, D}+ = {A, B, C, D}</code>. Terdapat tepat 3 candidate key: <code>{A,D}</code>, <code>{B,D}</code>, <code>{C,D}</code>. Latihan: Pada <code>R(A, B, C)</code> dengan <code>A -> B</code> dan <code>B -> C</code>, apa satu-satunya candidate key-nya? Jawaban: <code>{A}</code>.</p>
<h4>Batas Cakupan</h4>
<p>Di luar cakupan: kompleksitas NP-complete untuk kasus graf FD ekstrem dengan ratusan atribut.</p>
<h4>Keterkaitan</h4>
<p>Hubungkan definisi candidate key (Bab 3B) dengan perhitungan matematis yang presisi.</p>
<h4>Kesalahan umum</h4>
<p>Hanya menemukan 1 candidate key lalu melupakan candidate key lain yang bisa memengaruhi status 3NF/BCNF.</p>
<p><strong>Sumber:</strong> Silberschatz et al. (2020), Database System Concepts, Bab 7.4-7.5 (Functional Dependencies & Normal Forms).</p>
</details>
<details>
<summary><h3>C. Menguji Ekuivalensi Dua Himpunan FD (F dan G)</h3></summary>
<p><strong>Catatan:</strong> Memastikan daftar aturan setelah disederhanakan atau dipecah tetap bermakna persis sama.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu membuktikan apakah himpunan FD <code>F</code> dan <code>G</code> saling menutup saling.</p>
<h4>Poin bahasan</h4>
<ul>
<li><code>F</code> mencakup <code>G</code> jika setiap FD dalam <code>G</code> bisa diturunkan dari <code>F</code> (uji dengan closure di bawah <code>F</code>).</li>
<li><code>F</code> dan <code>G</code> ekuivalen (<code>F ≡ G</code>) jika dan hanya jika <code>F+ = G+</code>.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Uji praktis: cek tiap <code>X -> Y ∈ G</code> apakah <code>Y ⊆ X+_F</code>, dan sebaliknya cek tiap <code>U -> V ∈ F</code> apakah <code>V ⊆ U+_G</code>.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Lakukan uji penutupan satu arah dari F ke G. 2) Lakukan uji arah sebaliknya dari G ke F. 3) Jika kedua arah terpenuhi 100%, maka F dan G ekuivalen.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: <code>F = {A -> B, B -> C, A -> C}</code> dan <code>G = {A -> B, B -> C}</code>. Dari G, closure <code>A+_G = {A, B, C}</code> memuat <code>C</code>, hingga <code>A -> C</code> di F tercakup; semua aturan G sudah ada di F. Keduanya ekuivalen dengan 2 aturan saja di G (hemat 33,3% aturan). Latihan: Apakah <code>F = {A -> B, B -> C}</code> ekuivalen dengan <code>G = {A -> C}</code>? Jawaban: Tidak, karena <code>B</code> hilang dari <code>A+_G</code>.</p>
<h4>Batas Cakupan</h4>
<p>Di luar cakupan: ekuivalensi skema tabel sebelum dekomposisi.</p>
<h4>Keterkaitan</h4>
<p>Digunakan untuk membuktikan bahwa Canonical Cover (subbab D) tidak menghilangkan aturan apa pun.</p>
<h4>Kesalahan umum</h4>
<p>Menguji hanya satu arah (G tercakup di F) tanpa memeriksa arah sebaliknya (F tercakup di G).</p>
<p><strong>Sumber:</strong> Silberschatz et al. (2020), Database System Concepts, Bab 7.4-7.5 (Functional Dependencies & Normal Forms).</p>
</details>
<details>
<summary><h3>D. Hitung Canonical Cover (Minimal Cover) Fc</h3></summary>
<p><strong>Catatan:</strong> Menghilangkan atribut berlebih (extraneous) dan FD redundan sebelum menyusun tabel 3NF.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menyederhanakan himpunan FD menjadi bentuk minimal <code>Fc</code>.</p>
<h4>Poin bahasan</h4>
<ul>
<li><em>Canonical cover</em> <code>Fc</code> adalah himpunan FD minimal yang ekuivalen dengan <code>F</code>.</li>
<li>Syarat <code>Fc</code>: tiada FD redundan, tiada atribut extraneous di sisi kiri maupun kanan, dan setiap sisi kiri unik (digabung dengan Union).</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Tiga langkah utama: (1) Gabung FD bersisi kiri sama, (2) Buang atribut extraneous (uji via closure), (3) Hapus FD yang tetap bisa diturunkan oleh FD sisanya.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Cek atribut extraneous di sisi kanan <code>X -> A</code> dengan menguji apakah <code>A</code> masih bisa diturunkan dari <code>X+</code> tanpa <code>X -> A</code>. 2) Cek sisi kiri <code>XA -> B</code> dengan menguji apakah <code>B ∈ X+_F</code>. 3) Ulangi hingga tiada perubahan.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Diberikan <code>F = {A -> BC, B -> C, A -> B, AB -> C}</code>. Pertama, pada <code>AB -> C</code>, karena <code>A -> B</code> ada maka <code>B</code> di sisi kiri <code>AB -> C</code> bersifat extraneous (cukup <code>A -> C</code>). Lalu karena <code>A -> B</code> dan <code>B -> C</code> sudah menurunkan <code>A -> C</code>, maka <code>A -> C</code> dan <code>C</code> pada <code>A -> BC</code> dibuang. Hasil akhir <code>Fc = {A -> B, B -> C}</code> (hanya 2 FD dari awalnya 4 FD). Latihan: Jika ada <code>X -> Y</code> dan <code>X -> Z</code> di akhir proses, bagaimana penulisannya dalam canonical cover? Jawaban: Digabung menjadi <code>X -> YZ</code>.</p>
<h4>Batas Cakupan</h4>
<p>Di luar cakupan: algoritma sintesis 3NF secara lengkap (dibahas di Bab 12D).</p>
<h4>Keterkaitan</h4>
<p>Menjadi bahan masukan wajib bagi algoritma sintesis 3NF.</p>
<h4>Kesalahan umum</h4>
<p>Membuang atribut sisi kiri tanpa menguji closure atas himpunan FD yang ada.</p>
<p><strong>Sumber:</strong> Silberschatz et al. (2020), Database System Concepts, Bab 7.4-7.5 (Functional Dependencies & Normal Forms).</p>
</details>
<details>
<summary><h3>E. Contoh Studi Kasus Lengkap: Dari Deskripsi Bisnis ke Fc dan Kunci</h3></summary>
<p><strong>Catatan:</strong> Menyatukan alur analisis Bab 8 dan Bab 9 pada satu kasus skema pemesanan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu mengekstrak FD, mencari candidate key, dan menghitung canonical cover secara utuh.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Mengubah aturan bisnis tertulis menjadi skema formal siap normalisasi.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Alur kerja: <code>Aturan Bisnis -> Daftar FD (F) -> Hitung Fc -> Tentukan Seluruh Candidate Key</code>.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Daftar semua atribut. 2) Tulis semua FD bisnis. 3) Reduksi menjadi <code>Fc</code>. 4) Gunakan metode L/R/LR untuk menemukan semua candidate key.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Skema <code>Faktur(no_faktur, tgl, id_cust, nama_cust, kode_brg, nama_brg, qty)</code> punya 4 aturan: <code>no_faktur -> tgl, id_cust</code>; <code>id_cust -> nama_cust</code>; <code>kode_brg -> nama_brg</code>; <code>(no_faktur, kode_brg) -> qty</code>. Kelompok tak pernah di kanan = <code>{no_faktur, kode_brg}</code>. Hitung <code>{no_faktur, kode_brg}+</code> menghasilkan semua 7 atribut! Jadi satu-satunya candidate key = <code>{no_faktur, kode_brg}</code>. Latihan: Jika <code>no_faktur -> id_cust</code> dan <code>id_cust -> nama_cust</code>, jenis dependensi apakah <code>no_faktur -> nama_cust</code>? Jawaban: Dependensi transitif.</p>
<h4>Batas Cakupan</h4>
<p>Di luar cakupan: pemecahan tabel fisik (mulai dibahas di Bab 10-12).</p>
<h4>Keterkaitan</h4>
<p>Siapkan skema uji yang akan dinormalisasi bertahap dari 1NF hingga 3NF pada Bab 10-12.</p>
<h4>Kesalahan umum</h4>
<p>Melewatkan langkah penentuan candidate key sebelum mulai memecah tabel.</p>
<p><strong>Sumber:</strong> Silberschatz et al. (2020), Database System Concepts, Bab 7.4-7.5 (Functional Dependencies & Normal Forms).</p>
</details>
</details>
<details>
<summary><h2>Bab 10: First Normal Form (1NF): Atomisitas Domain dan Eliminasi Repeating Group</h2></summary>
<p><strong>Catatan:</strong> Bab ini memulai tahapan normalisasi resmi dengan memastikan setiap sel tabel hanya bernilai tunggal dan terstruktur.</p>
<details>
<summary><h3>A. Definisi Formal 1NF dan Konsep Domain Atomik</h3></summary>
<p><strong>Catatan:</strong> Pahami makna bahwa setiap perpotongan baris dan kolom hanya memuat satu nilai tak terbagi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menilai apakah suatu kolom sudah memenuhi syarat atomisitas 1NF.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Relasi berada pada <strong>1NF</strong> jika domain semua atributnya bersifat atomik (indivisible) dan setiap tuple tidak punya atribut multi-nilai atau relasi bersarang.</li>
<li>Keatomikan bergantung pada bagaimana aplikasi mengolah data (mis. kode pos atomik, sedang daftar 3 nomor telepon dipisah koma tidak atomik).</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Syarat 1NF: tiada nilai array/list berulang dalam satu sel dan tiada kelompok kolom berulang (repeating group).</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Periksa setiap kolom untuk menemukan pemisah koma, titik koma, atau JSON bersarang yang seharusnya relasional. 2) Periksa apakah ada kolom bernomor urut (<code>telp_1, telp_2, telp_3</code>). 3) Pastikan tabel punya kunci utama yang jelas.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Tabel <code>Siswa(nis, nama, no_telp)</code> dengan baris <code>(101, 'Budi', '0811.., 0812..')</code> melanggar 1NF karena 1 sel berisi 2 nomor telepon. Memecahnya ke tabel <code>TelpSiswa(nis, no_telp)</code> mengubah 1 baris ber-2 nilai menjadi 2 baris atomik. Latihan: Jika ada 500 siswa dan tiap punya rata-rata 2 nomor telepon, berapa baris di tabel <code>TelpSiswa</code>? Jawaban: 1.000 baris.</p>
<h4>Batas Cakupan</h4>
<p>Di luar cakupan: tipe JSONB untuk data semi-terstruktur khusus.</p>
<h4>Keterkaitan</h4>
<p>Menjadi prasyarat mutlak sebelum memeriksa 2NF pada Bab 11.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap tabel otomatis 1NF hanya karena dibuat di RDBMS modern.</p>
<p><strong>Sumber:</strong> Elmasri & Navathe (2016), Fundamentals of Database Systems, Bab 14.3 (Normal Forms Based on Primary Keys).</p>
</details>
<details>
<summary><h3>B. Menghilangkan Repeating Group (Kolom Bernomor Urut)</h3></summary>
<p><strong>Catatan:</strong> Mengubah kolom statis seperti <code>item_1, item_2, item_3</code> menjadi baris vertikal terpisah.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu merefaktor tabel berkolom berulang menjadi hubungan 1:N yang lentur.</p>
<h4>Poin bahasan</h4>
<ul>
<li><em>Repeating group</em> membatasi jumlah maksimum item (mis. maksimal 3 barang) dan memboroskan NULL saat item kurang dari batas.</li>
<li>Solusi: pindahkan kelompok berulang itu ke tabel anak dengan 1 baris per item.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Keuntungan pemecahan: kapasitas item tak lagi terbatas N kolom tetap, dan pencarian berdasar item menjadi mudah.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Identifikasi kelompok kolom berpola <code>_1, _2, ..., _N</code>. 2) Buat tabel anak berisi PK induk + indeks urut/ID item + atribut item. 3) Hapus kolom berulang dari tabel induk.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Tabel <code>Pesanan(id_order, brg_1, qty_1, brg_2, qty_2, brg_3, qty_3)</code> membatasi pesanan hanya 3 barang dan gagal bila pelanggan membeli barang ke-4. Jika rata-rata pesanan hanya membeli 1 barang, 4 kolom (<code>brg_2..qty_3</code>) selalu NULL (66,7% kolom item kosong). Memindahkannya ke <code>ItemPesanan(id_order, no_urut, id_brg, qty)</code> menghilangkan batas 3 barang dan 0 sel NULL. Latihan: Berapa kolom yang tersisa di tabel <code>Pesanan</code> setelah pemisahan? Jawaban: Hanya kolom header pesanan (seperti <code>id_order</code> dan info umum pesanan).</p>
<h4>Batas Cakupan</h4>
<p>Di luar cakupan: teknik pivot/unpivot saat pelaporan (Buku 01).</p>
<h4>Keterkaitan</h4>
<p>Menghilangkan NULL berlebih sebagaimana pedoman informal Bab 1E.</p>
<h4>Kesalahan umum</h4>
<p>Menambah kolom <code>brg_4, qty_4</code> di produksi tiap ada keluhan pelanggan butuh beli lebih banyak.</p>
<p><strong>Sumber:</strong> Elmasri & Navathe (2016), Fundamentals of Database Systems, Bab 14.3 (Normal Forms Based on Primary Keys).</p>
</details>
<details>
<summary><h3>C. Menangani Atribut Multi-Nilai dan Nilai Komposit</h3></summary>
<p><strong>Catatan:</strong> Memutuskan kapan nilai gabungan seperti alamat atau nama lengkap harus dipecah.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu membedakan pemecahan pragmatis vs pemecahan berlebihan pada atribut teks.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Atribut multi-nilai (seperti daftar tag atau keahlian) wajib dipisah ke tabel anak agar memenuhi 1NF.</li>
<li>Atribut komposit (seperti alamat) dipecah bila aplikasi butuh filter atau validasi per komponen (provinsi, kota, kode pos).</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Uji keatomikan pragmatis: jika aplikasi tak pernah memanipulasi sub-bagian nilai secara terpisah, kolom itu boleh dianggap atomik.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Pecah semua daftar nilai majemuk ke tabel terpisah. 2) Evaluasi apakah tanggal/alamat perlu dipecah ke komponennya berdasar kebutuhan filter dan pelaporan.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Aplikasi e-commerce perlu menghitung ongkos kirim per kota dan kode pos. Maka menyimpan alamat sebagai 1 kolom teks panjang membuat pengelompokan gagal; memecahnya menjadi 4 kolom (<code>jalan</code>, <code>kecamatan</code>, <code>kota</code>, <code>kode_pos</code>) memenuhi kebutuhan filter atomik. Latihan: Mengapa nomor KTP/NPWP tak perlu dipecah menjadi 16 kolom 1 digit? Jawaban: Karena aplikasi memperlakukannya sebagai satu identitas utuh yang tak pernah difilter per digit terpisah.</p>
<h4>Batas Cakupan</h4>
<p>Di luar cakupan: validasi regex alamat di aplikasi.</p>
<h4>Keterkaitan</h4>
<p>Terapkan klasifikasi atribut ERD Bab 6B ke bentuk fisik 1NF.</p>
<h4>Kesalahan umum</h4>
<p>Memecah nilai secara ekstrem (mis. memecah email menjadi user dan domain) padahal tak pernah dibutuhkan terpisah.</p>
<p><strong>Sumber:</strong> Silberschatz et al. (2020), Database System Concepts, Bab 7.4-7.5 (Functional Dependencies & Normal Forms).</p>
</details>
<details>
<summary><h3>D. Peran Primary Key Wajib pada Tabel 1NF</h3></summary>
<p><strong>Catatan:</strong> Memastikan setiap tabel hasil perataan 1NF punya identitas unik per baris.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menentukan primary key baru setelah meratakan struktur tabel bersarang.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Ketika data bersarang diratakan menjadi satu tabel datar, kunci induk saja tak lagi unik.</li>
<li>Kunci baru harus menggabungkan kunci induk dengan penentu unik dari kelompok yang diratakan.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Aturan kunci 1NF: <code>PK_baru = PK_induk ∪ PK_kelompok_berulang</code>.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Ratakan baris bersarang menjadi baris datar. 2) Uji apakah kunci induk masih unik. 3) Tambahkan kunci pembeda dari kelompok anak untuk membentuk PK gabungan sedang sebelum masuk ke 2NF.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Tabel awal <code>Faktur</code> punya 1 baris per faktur dengan daftar 3 barang bersarang. Setelah diratakan menjadi 1 baris per barang, <code>no_faktur</code> muncul 3 kali hingga tidak unik lagi. PK baru wajib menjadi <code>(no_faktur, kode_barang)</code>. Latihan: Jika satu faktur bisa punya barang sama dua kali pada baris lain (mis. bonus dan reguler), cukupkah <code>(no_faktur, kode_barang)</code> menjadi PK? Jawaban: Tidak, perlu ditambahkan nomor baris <code>no_baris</code> atau surrogate PK.</p>
<h4>Batas Cakupan</h4>
<p>Di luar cakupan: indeks clustered fisik (Buku 03).</p>
<h4>Keterkaitan</h4>
<p>Siapkan bentuk tabel datar 1NF ber-PK gabungan sebagai bahan masuk utama ke 2NF (Bab 11).</p>
<h4>Kesalahan umum</h4>
<p>Meratakan tabel bersarang lalu lupa memperbarui primary key hingga penyisipan item kedua gagal karena duplicate key.</p>
<p><strong>Sumber:</strong> Silberschatz et al. (2020), Database System Concepts, Bab 7.4-7.5 (Functional Dependencies & Normal Forms).</p>
</details>
<details>
<summary><h3>E. Contoh Langkah-demi-Langkah Konversi Unnormalized Form (UNF) ke 1NF</h3></summary>
<p><strong>Catatan:</strong> Menjalankan transformasi utuh dari dokumen faktur mentah menjadi tabel 1NF yang sah.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu mengubah contoh formulir bisnis nyata menjadi relasi 1NF.</p>
<h4>Poin bahasan</h4>
<ul>
<li>UNF sering muncul dalam bentuk formulir cetak atau file spreadsheet bertingkat.</li>
<li>Konversi ke 1NF menuntut pengisian semua nilai berulang atau pemecahan langsung ke dua tabel datar.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Dua cara sah menuju 1NF: (a) meratakan ke 1 tabel dengan PK gabungan (siap uji 2NF), atau (b) langsung memisah kelompok berulang ke tabel anak.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Ambil contoh dokumen cetak (faktur pembelian). 2) Daftarkan semua kolom header dan detail. 3) Hilangkan sel gabungan dan repeating group, lalu tetapkan PK.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Satu dokumen faktur <code>F001</code> memuat 4 item barang. Dalam UNF hanya tertulis 1 header + 4 baris menjorok. Dalam 1NF datar, terbentuk 4 baris lengkap dengan PK <code>(no_faktur, kode_brg)</code> dan total 8 kolom, di mana semua sel terisi nilai atomik. Latihan: Jika ada 10 faktur dengan rata-rata 5 item per faktur, berapa baris total di tabel 1NF datar tersebut? Jawaban: 50 baris.</p>
<h4>Batas Cakupan</h4>
<p>Di luar cakupan: import CSV/ETL (Buku 13-17).</p>
<h4>Keterkaitan</h4>
<p>Menjadi titik awal persis sebelum pemeriksaan dependensi parsial di Bab 11.</p>
<h4>Kesalahan umum</h4>
<p>Membiarkan sel kosong (merged cell ala Excel) saat memindahkan data faktur ke tabel basis data.</p>
<p><strong>Sumber:</strong> Elmasri & Navathe (2016), Fundamentals of Database Systems, Bab 14.3 (Normal Forms Based on Primary Keys).</p>
</details>
</details>
<details>
<summary><h2>Bab 11: Second Normal Form (2NF): Eliminasi Dependensi Parsial</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas penghapusan ketergantungan sebagian di tabel ber-kunci gabungan.</p>
<details>
<summary><h3>A. Definisi Formal 2NF: Atribut Prime vs Non-Prime</h3></summary>
<p><strong>Catatan:</strong> Pahami pembedaan antara atribut anggota candidate key dan atribut biasa sebelum menguji 2NF.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menentukan apakah sebuah relasi 1NF sudah memenuhi syarat 2NF.</p>
<h4>Poin bahasan</h4>
<ul>
<li><em>Prime attribute</em>: atribut yang adalah anggota dari minimal satu candidate key.</li>
<li><em>Non-prime attribute</em>: atribut yang tidak termasuk ke dalam candidate key mana pun.</li>
<li>Relasi berada pada <strong>2NF</strong> jika sudah 1NF dan setiap atribut non-prime bergantung fungsional penuh (tidak parsial) pada setiap candidate key.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Uji cepat: jika semua candidate key hanya terdiri atas 1 atribut, relasi 1NF otomatis memenuhi 2NF.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Pastikan tabel sudah 1NF. 2) Daftar semua candidate key. 3) Tandai atribut prime dan non-prime. 4) Uji apakah ada atribut non-prime yang ditentukan oleh subset sejati dari salah satu candidate key.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Tabel <code>KRS(nim, kode_mk, nama_mhs, sks, nilai)</code> dengan PK tunggal gabungan <code>(nim, kode_mk)</code>. Atribut prime = <code>{nim, kode_mk}</code>; non-prime = <code>{nama_mhs, sks, nilai}</code>. Karena <code>nim -> nama_mhs</code> dan <code>kode_mk -> sks</code> hanya memakai sebagian kunci, tabel gagal 2NF (2 pelanggaran parsial). Latihan: Jika tabel hanya punya 1 candidate key <code>{id_produk}</code>, bisakah tabel itu melanggar 2NF? Jawaban: Tidak bisa.</p>
<h4>Batas Cakupan</h4>
<p>Di luar cakupan: dependensi transitif antar atribut non-prime (dibahas pada 3NF Bab 12).</p>
<h4>Keterkaitan</h4>
<p>Menindaklanjuti definisi Partial Dependency dari Bab 8E.</p>
<h4>Kesalahan umum</h4>
<p>Mengira hanya primary key yang perlu dicek untuk 2NF, padahal semua candidate key gabungan wajib diperiksa.</p>
<p><strong>Sumber:</strong> Elmasri & Navathe (2016), Fundamentals of Database Systems, Bab 14.3-14.5 (2NF, 3NF, dan BCNF).</p>
</details>
<details>
<summary><h3>B. Mendeteksi Dependensi Parsial pada Kunci Gabungan</h3></summary>
<p><strong>Catatan:</strong> Mengenali pola pemborosan umum di tabel detail transaksi yang memuat data master.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menandai kolom mana saja yang harus dipindahkan keluar dari tabel detail.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Setiap kali atribut deskriptif milik salah satu entitas induk ikut masuk ke tabel jembatan M:N, muncul dependensi parsial.</li>
<li>Misalnya <code>nama_barang</code> atau <code>nama_pelanggan</code> yang ikut tersimpan di tabel <code>DetailFaktur</code>.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Pola deteksi: <code>PK = (K1, K2)</code>, tetapi ditemukan <code>K1 -> A</code> atau <code>K2 -> B</code>.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Tulis semua komponen kunci gabungan di sisi atas diagram panah. 2) Tarik panah dari tiap bagian kunci ke atribut non-prime. 3) Setiap atribut yang panahnya berasal dari sebagian kunci wajib dipindah.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Pada skema <code>Faktur(no_faktur, tgl, id_cust, nama_cust, kode_brg, nama_brg, qty)</code> dari Bab 9E dengan kunci <code>(no_faktur, kode_brg)</code>: atribut <code>(tgl, id_cust, nama_cust)</code> hanya bergantung pada <code>no_faktur</code>, dan <code>nama_brg</code> hanya bergantung pada <code>kode_brg</code>. Hanya <code>qty</code> yang bergantung penuh pada <code>(no_faktur, kode_brg)</code>. Latihan: Dari 5 atribut non-prime di skema Faktur itu, berapa atribut yang melanggar 2NF? Jawaban: 4 atribut (<code>tgl, id_cust, nama_cust, nama_brg</code>).</p>
<h4>Batas Cakupan</h4>
<p>Di luar cakupan: pelanggaran akibat harga historis yang sengaja dibekukan (dibahas di Bab 11E).</p>
<h4>Keterkaitan</h4>
<p>Siapkan dekomposisi resmi menuju 2NF pada subbab C.</p>
<h4>Kesalahan umum</h4>
<p>Mengabaikan atribut master di tabel detail karena mengira ruang penyimpanan murah.</p>
<p><strong>Sumber:</strong> Elmasri & Navathe (2016), Fundamentals of Database Systems, Bab 14.3-14.5 (2NF, 3NF, dan BCNF).</p>
</details>
<details>
<summary><h3>C. Algoritma Dekomposisi 1NF ke 2NF</h3></summary>
<p><strong>Catatan:</strong> Memecah tabel berdependensi parsial menjadi beberapa tabel yang bersih dan tetap terhubung.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu melakukan dekomposisi 2NF tanpa kehilangan satu pun fakta bisnis.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Untuk setiap himpunan bagian kunci <code>K_part</code> yang menentukan atribut non-prime <code>A</code>, buat tabel baru <code>(K_part, A)</code> dengan PK <code>K_part</code>.</li>
<li>Hapus <code>A</code> dari tabel asal, tetapi biarkan <code>K_part</code> tetap di tabel asal sebagai bagian PK dan FK.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Invarian dekomposisi: jumlah total baris informasi unik tidak hilang dan bisa digabung ulang secara lossless via <code>K_part</code>.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Kelompokkan atribut berdasar bagian kunci penentunya. 2) Buat tabel terpisah untuk setiap kelompok. 3) Pertahankan hanya atribut yang bergantung penuh pada semua kunci gabungan di tabel transaksi awal.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Skema <code>Faktur</code> 7 kolom dipecah menjadi 3 tabel 2NF: <code>HeaderFaktur(no_faktur PK, tgl, id_cust, nama_cust)</code>, <code>Barang(kode_brg PK, nama_brg)</code>, dan <code>DetailFaktur(no_faktur FK, kode_brg FK, qty, PK(no_faktur, kode_brg))</code>. Jika ada 1.000 faktur rata-rata 5 item (5.000 baris detail) dengan 200 jenis barang, pengulangan <code>nama_brg</code> turun dari 5.000 kali menjadi 200 baris (hemat 96%). Latihan: Di tabel mana atribut <code>nama_cust</code> berada setelah dekomposisi 2NF? Jawaban: Di tabel <code>HeaderFaktur</code> (dan baru dipisah lagi pada 3NF di Bab 12).</p>
<h4>Batas Cakupan</h4>
<p>Di luar cakupan: optimasi sintaks JOIN SQL (Buku 01).</p>
<h4>Keterkaitan</h4>
<p>Menghilangkan anomali penyisipan dan penghapusan data master barang yang dibahas di Bab 2.</p>
<h4>Kesalahan umum</h4>
<p>Menghapus kolom <code>kode_brg</code> dari tabel <code>DetailFaktur</code> saat memindahkannya ke tabel <code>Barang</code>.</p>
<p><strong>Sumber:</strong> Elmasri & Navathe (2016), Fundamentals of Database Systems, Bab 14.3-14.5 (2NF, 3NF, dan BCNF).</p>
</details>
<details>
<summary><h3>D. 2NF dengan Banyak Candidate Key Gabungan</h3></summary>
<p><strong>Catatan:</strong> Menangani kasus lebih rumit ketika sebuah tabel punya dua candidate key yang sebagian atributnya bertumpuk.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu membedakan atribut prime dari candidate key kedua agar tidak keliru memecah tabel.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Suatu atribut yang menjadi bagian dari candidate key kedua (meski bukan PK pilihan) adalah atribut <strong>prime</strong>.</li>
<li>Berdasarkan definisi umum 2NF, dependensi parsial ke atribut prime masih diizinkan di 2NF (namun bisa tertangkap di 3NF/BCNF).</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Hati-hati: jangan mengira 2NF melarang dependensi parsial pada semua atribut, melainkan pada atribut <em>non-prime</em>.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Temukan semua candidate key memakai metode Bab 9B. 2) Tandai semua atribut yang muncul di salah satu candidate key sebagai prime. 3) Uji dependensi parsial hanya atas atribut non-prime.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Tabel <code>R(A, B, C, D)</code> punya candidate key <code>{A, B}</code> dan <code>{B, C}</code>, serta FD <code>A -> C</code> dan <code>{A, B} -> D</code>. Prime = <code>{A, B, C}</code>; non-prime hanya <code>{D}</code>. Karena <code>D</code> bergantung penuh pada <code>{A, B}</code> dan tiada FD parsial menuju <code>D</code>, tabel ini secara teknis sudah 2NF. Latihan: Mengapa <code>A -> C</code> tidak melanggar syarat 2NF pada contoh ini? Jawaban: Karena <code>C</code> adalah atribut prime (anggota candidate key <code>{B, C}</code>).</p>
<h4>Batas Cakupan</h4>
<p>Di luar cakupan: pelanggaran BCNF pada kasus candidate key bertumpuk (dibahas di Bab 13).</p>
<h4>Keterkaitan</h4>
<p>Menegaskan pentingnya mencari semua candidate key dulu.</p>
<h4>Kesalahan umum</h4>
<p>Memecah tabel berdasar satu candidate key saja tanpa memeriksa candidate key alternatif.</p>
<p><strong>Sumber:</strong> Elmasri & Navathe (2016), Fundamentals of Database Systems, Bab 14.3-14.5 (2NF, 3NF, dan BCNF).</p>
</details>
<details>
<summary><h3>E. Pengecualian Bisnis: Snapshot Harga Saat Transaksi vs Harga Master</h3></summary>
<p><strong>Catatan:</strong> Membedakan redundansi palsu dengan snapshot historis yang wajib dibekukan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu memutuskan kapan atribut seperti <code>harga_satuan</code> harus tetap disimpan di tabel detail.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Harga barang di tabel <code>Produk</code> bisa berubah sewaktu-waktu, sedang harga yang dibayar pelanggan pada faktur lama tak boleh ikut berubah.</li>
<li>Karena itu, <code>harga_satuan_saat_beli</code> di <code>DetailFaktur</code> bergantung pada <code>(no_faktur, kode_brg)</code>, bukan pada <code>kode_brg</code> saja!</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Uji semantik FD: jika nilai boleh lain dari master seiring waktu, maka <code>kode_brg -> harga_saat_beli</code> adalah <strong>FALSE</strong>; yang benar adalah <code>(no_faktur, kode_brg) -> harga_saat_beli</code>.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Tanyakan ke pemilik bisnis: "Jika harga master diubah besok, apakah faktur bulan lalu harus ikut berubah?". 2) Jika jawabannya Tidak, simpan salinan nilai saat transaksi sebagai kolom snapshot di tabel detail.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Harga Kopi Susu naik dari Rp18.000 (Januari) menjadi Rp20.000 (Februari). Jika <code>DetailFaktur</code> tidak menyimpan <code>harga_saat_beli</code> dan hanya me-JOIN ke tabel master, laporan omzet Januari berubah keliru sebesar +Rp2.000 per gelas. Menyimpan <code>harga_saat_beli</code> di <code>DetailFaktur</code> tidak melanggar 2NF. Latihan: Sebutkan 2 atribut lain pada e-commerce yang wajib di-snapshot di tabel transaksi alih-alih sekadar dirujuk lewat FK! Jawaban: Alamat pengiriman tujuan dan tarif pajak/diskon saat checkout.</p>
<h4>Batas Cakupan</h4>
<p>Di luar cakupan: tabel histori harga lengkap (dibahas pada data temporal Bab 18).</p>
<h4>Keterkaitan</h4>
<p>Tunjukkan bahwa analisis FD harus selalu berakar pada aturan bisnis nyata (Bab 8A).</p>
<h4>Kesalahan umum</h4>
<p>Menghapus kolom <code>harga_saat_beli</code> dari tabel item pesanan atas nama normalisasi 2NF hingga riwayat faktur rusak saat harga naik.</p>
<p><strong>Sumber:</strong> Elmasri & Navathe (2016), Fundamentals of Database Systems, Bab 14.3-14.5 (2NF, 3NF, dan BCNF).</p>
</details>
</details>
<details>
<summary><h2>Bab 12: Third Normal Form (3NF): Eliminasi Dependensi Transitif</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas penghapusan ketergantungan tidak langsung antar atribut non-kunci agar setiap kolom hanya bergantung pada kunci.</p>
<details>
<summary><h3>A. Definisi Formal 3NF: Kunci, Keseluruhan Kunci, dan Hanya Kunci</h3></summary>
<p><strong>Catatan:</strong> Pahami aturan klasik 3NF beserta bentuk formalnya untuk menjamin bebas dependensi transitif.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu mengevaluasi apakah sebuah relasi 2NF memenuhi syarat 3NF.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Relasi berada pada <strong>3NF</strong> jika sudah 2NF dan untuk setiap FD non-trivial <code>X -> A</code>, berlaku minimal satu dari dua syarat: (1) <code>X</code> adalah superkey, ATAU (2) <code>A</code> adalah atribut prime.</li>
<li>Motto populer (Kent): setiap atribut non-prime bergantung pada <em>the key, the whole key, and nothing but the key</em>.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Pelanggaran 3NF klasik: ada <code>PK -> B -> C</code> di mana <code>B</code> bukan superkey dan <code>C</code> bukan atribut prime.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Pastikan tabel sudah 2NF. 2) Daftar semua FD non-trivial. 3) Cek setiap FD: jika sisi kiri bukan superkey dan sisi kanan bukan prime, maka tabel melanggar 3NF.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Dari Bab 11C tersisa tabel <code>HeaderFaktur(no_faktur PK, tgl, id_cust, nama_cust)</code>. Terdapat FD <code>no_faktur -> id_cust</code> dan <code>id_cust -> nama_cust</code>. Karena <code>id_cust</code> bukan superkey dan <code>nama_cust</code> bukan prime, tabel ini melanggar 3NF. Latihan: Jika tabel <code>HeaderFaktur</code> hanya berisi <code>(no_faktur, tgl, id_cust)</code> dan <code>id_cust</code> merujuk ke tabel <code>Pelanggan</code>, apakah tabel <code>HeaderFaktur</code> sudah 3NF? Jawaban: Ya.</p>
<h4>Batas Cakupan</h4>
<p>Di luar cakupan: kondisi langka ketika syarat (2) <code>A</code> prime memicu pelanggaran BCNF (Bab 13).</p>
<h4>Keterkaitan</h4>
<p>Melanjutkan langsung hasil dekomposisi 2NF dari Bab 11C.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap tabel sudah 3NF hanya karena sudah punya surrogate primary key <code>id</code>.</p>
<p><strong>Sumber:</strong> Silberschatz et al. (2020), Database System Concepts, Bab 7.3-7.6 (Normal Forms & Decomposition).</p>
</details>
<details>
<summary><h3>B. Mendeteksi Dependensi Transitif dan Atribut Non-Kunci Penentu</h3></summary>
<p><strong>Catatan:</strong> Mengenali pola tersembunyi di tabel master maupun transaksi saat satu kolom non-kunci menentukan kolom lain.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menemukan rantai ketergantungan transitif di skema tabel nyata.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Pola umum: kolom kode wilayah/kategori/pelanggan berada di tabel transaksi bersama nama/deskripsi wilayah/kategori/pelanggan.</li>
<li>Juga muncul di tabel induk tunggal: mis. <code>Pegawai(nip, nama, id_dept, nama_dept, lokasi_dept)</code>.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Ciri cepat: jika mengubah satu nilai di kolom B memaksa kita mengubah kolom C di banyak baris sekaligus, ada dependensi transitif <code>B -> C</code>.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Periksa pasangan kolom deskriptif yang selalu berubah bersamaan (mis. <code>kode_bank</code> dan <code>nama_bank</code>, <code>kode_pos</code> dan <code>kota</code>). 2) Uji apakah kolom pertama menentukan kolom kedua. 3) Jika ya, pisahkan.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Tabel <code>Karyawan(id, nama, kode_jabatan, nama_jabatan, tunjangan_jabatan)</code> berisi 2.000 karyawan untuk 15 jabatan. Kolom <code>kode_jabatan -> {nama_jabatan, tunjangan_jabatan}</code> membentuk dependensi transitif. Mengubah tunjangan 1 jabatan memaksa pembaruan rata-rata <code>2.000 / 15 ≈ 133</code> baris. Latihan: Sebutkan atribut yang harus dikeluarkan dari tabel <code>Karyawan</code> ke tabel <code>Jabatan</code>! Jawaban: <code>nama_jabatan</code> dan <code>tunjangan_jabatan</code> (dengan <code>kode_jabatan</code> sebagai PK <code>Jabatan</code> dan FK di <code>Karyawan</code>).</p>
<h4>Batas Cakupan</h4>
<p>Di luar cakupan: dependensi kalkulasi (atribut turunan dibahas di subbab E).</p>
<h4>Keterkaitan</h4>
<p>Menghilangkan update anomaly yang dibahas pada Bab 2C.</p>
<h4>Kesalahan umum</h4>
<p>Menyimpan <code>kode_pos</code>, <code>kelurahan</code>, <code>kecamatan</code>, dan <code>kota</code> berulang tanpa tabel referensi bila konsistensi wilayah ketat diwajibkan.</p>
<p><strong>Sumber:</strong> Elmasri & Navathe (2016), Fundamentals of Database Systems, Bab 14.3-14.5 (2NF, 3NF, dan BCNF).</p>
</details>
<details>
<summary><h3>C. Dekomposisi 2NF ke 3NF dan Penempatan Foreign Key</h3></summary>
<p><strong>Catatan:</strong> Memecah tabel berdependensi transitif menjadi tabel induk baru tanpa kehilangan tautan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu melakukan dekomposisi 3NF dengan rapi dan menetapkan FK yang tepat.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Untuk setiap rantai transitif <code>PK -> B -> C</code>, pindahkan <code>(B, C)</code> ke tabel baru dengan <code>B</code> sebagai PK.</li>
<li>Pertahankan <code>B</code> di tabel asal sebagai FK yang merujuk ke tabel baru.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Hasil pada contoh Faktur Bab 11C: <code>HeaderFaktur(no_faktur PK, tgl, id_cust FK)</code> dan <code>Pelanggan(id_cust PK, nama_cust)</code>.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Identifikasi determinan transitif <code>B</code>. 2) Buat tabel baru berisi <code>B</code> dan semua atribut yang ditentukannya. 3) Hapus atribut turunan <code>C</code> dari tabel asal dan jadikan <code>B</code> sebagai FK.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Skema <code>Faktur</code> 7 kolom dari Bab 9E akhirnya bersih menjadi 4 tabel 3NF: <code>Pelanggan(id_cust, nama_cust)</code>, <code>Barang(kode_brg, nama_brg)</code>, <code>HeaderFaktur(no_faktur, tgl, id_cust)</code>, dan <code>DetailFaktur(no_faktur, kode_brg, qty)</code>. Latihan: Berapa jumlah total tabel 3NF yang dihasilkan dari 1 tabel UNF Faktur awal? Jawaban: 4 tabel.</p>
<h4>Batas Cakupan</h4>
<p>Di luar cakupan: pemecahan lanjutan ke BCNF (Bab 13).</p>
<h4>Keterkaitan</h4>
<p>Menuntaskan transformasi 1NF -> 2NF -> 3NF secara berurutan.</p>
<h4>Kesalahan umum</h4>
<p>Memindahkan kolom <code>B</code> ke tabel baru lalu menghapus kolom <code>B</code> dari tabel asal hingga relasi terputus.</p>
<p><strong>Sumber:</strong> Elmasri & Navathe (2016), Fundamentals of Database Systems, Bab 14.3-14.5 (2NF, 3NF, dan BCNF).</p>
</details>
<details>
<summary><h3>D. Algoritma Sintesis 3NF dari Canonical Cover Fc</h3></summary>
<p><strong>Catatan:</strong> Menggunakan pendekatan top-down algoritmis yang dijamin lossless-join dan dependency-preserving.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu membangun skema 3NF langsung dari Canonical Cover <code>Fc</code>.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Berbeda dari pemecahan bertahap, algoritma sintesis langsung membentuk tabel dari setiap FD di <code>Fc</code>.</li>
<li>Jika tiada tabel yang memuat satu pun candidate key dari relasi asal <code>R</code>, tambahkan satu tabel berisi salah satu candidate key tersebut.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Langkah sintesis: (1) Hitung <code>Fc</code>, (2) Untuk tiap <code>X -> Y ∈ Fc</code> buat tabel <code>(X ∪ Y)</code>, (3) Hapus tabel yang adalah subset tabel lain, (4) Pastikan minimal 1 candidate key utuh ada di salah satu tabel.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Hitung <code>Fc</code> (Bab 9D). 2) Bentuk satu skema tabel per aturan di <code>Fc</code>. 3) Buang skema yang sudah tercakup penuh di skema lebih besar. 4) Cek keberadaan candidate key asal.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Relasi <code>R(A, B, C, D)</code> dengan <code>Fc = {A -> B, B -> C}</code> dan candidate key <code>{A, D}</code>. Langkah 2 membuat <code>R1(A, B)</code> dan <code>R2(B, C)</code>. Karena tiada yang memuat candidate key <code>{A, D}</code>, Langkah 4 menambahkan <code>R3(A, D)</code>. Terbentuk 3 tabel 3NF yang lossless dan menjaga semua FD! Latihan: Jika ada <code>R1(A, B)</code> dan <code>R2(A, B, C)</code>, tabel mana yang boleh dihapus pada langkah 3? Jawaban: <code>R1(A, B)</code> karena subset dari <code>R2</code>.</p>
<h4>Batas Cakupan</h4>
<p>Di luar cakupan: pembuktian matematis teorema sintesis Bernstein.</p>
<h4>Keterkaitan</h4>
<p>Hubungkan langsung perhitungan Canonical Cover (Bab 9) dengan hasil 3NF.</p>
<h4>Kesalahan umum</h4>
<p>Lupa menambahkan tabel candidate key asal (seperti <code>R3(A, D)</code>) hingga atribut <code>D</code> hilang dari skema.</p>
<p><strong>Sumber:</strong> Silberschatz et al. (2020), Database System Concepts, Bab 7.3-7.6 (Normal Forms & Decomposition).</p>
</details>
<details>
<summary><h3>E. Kolom Kalkulasi (Derived Attribute) sebagai Pelanggaran 3NF Tersamar</h3></summary>
<p><strong>Catatan:</strong> Kenali risiko menyimpan hasil penjumlahan atau perkalian antar kolom di baris yang sama.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu mengidentifikasi kolom turunan yang melanggar 3NF dan menentukan penanganannya.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Jika tabel menyimpan <code>qty</code>, <code>harga_satuan</code>, dan <code>subtotal</code> (<code>qty x harga_satuan</code>), maka <code>{qty, harga_satuan} -> subtotal</code> adalah dependensi antar atribut non-kunci.</li>
<li>Mengubah <code>qty</code> tanpa memperbarui <code>subtotal</code> memicu inkonsistensi laporan.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Aturan praktis: hilangkan kolom turunan di 3NF dan hitung saat kueri (atau gunakan generated column / denormalisasi terkendali di Bab 16).</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Cari kolom bernama <code>total_</code>, <code>subtotal_</code>, <code>jumlah_</code>, atau <code>umur</code>. 2) Uji apakah nilainya selalu fungsi deterministik dari kolom lain. 3) Jika ya dan bukan target optimasi khusus, hapus kolom tersebut.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Tabel <code>ItemPesanan(id_order, id_brg, qty, harga, subtotal)</code> punya 10.000 baris. Jika aplikasi memperbarui <code>qty</code> dari 2 menjadi 3 pada 50 baris tetapi lupa menghitung ulang <code>subtotal</code>, muncul selisih faktur di 50 baris tersebut. Menghapus <code>subtotal</code> memastikan kebenaran 100%. Latihan: Kapan kolom <code>total_bayar</code> di tabel header tetap layak disimpan meskipun bisa dihitung dari detail? Jawaban: Saat menjadi snapshot akhir setelah pembulatan/diskon atau bagian dari denormalisasi terkendali (Bab 16).</p>
<h4>Batas Cakupan</h4>
<p>Di luar cakupan: materialized view (Buku 06) atau trigger otomatis.</p>
<h4>Keterkaitan</h4>
<p>Siapkan diskusi trade-off antara 3NF murni dan denormalisasi pada Bab 16.</p>
<h4>Kesalahan umum</h4>
<p>Menyimpan <code>total_nilai</code> di dua tempat sekaligus tanpa menjaga sumber kebenaran tunggal.</p>
<p><strong>Sumber:</strong> Elmasri & Navathe (2016), Fundamentals of Database Systems, Bab 14.3-14.5 (2NF, 3NF, dan BCNF).</p>
</details>
</details>
<details>
<summary><h2>Bab 13: Boyce-Codd Normal Form (BCNF) dan Perbandingannya dengan 3NF</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas bentuk normal yang lebih ketat daripada 3NF ketika suatu tabel punya lebih dari satu candidate key yang saling bertumpuk.</p>
<details>
<summary><h3>A. Definisi Formal BCNF: Setiap Determinan Adalah Superkey</h3></summary>
<p><strong>Catatan:</strong> Pahami aturan BCNF yang sederhana namun lebih ketat daripada 3NF.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menguji apakah sebuah relasi memenuhi BCNF.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Relasi berada pada <strong>BCNF</strong> jika untuk setiap FD non-trivial <code>X -> Y</code> pada relasi tersebut, <code>X</code> wajib adalah <strong>superkey</strong>.</li>
<li>Tidak ada pengecualian bagi atribut prime sebagaimana pada 3NF.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Perbandingan syarat: <code>3NF</code> mengizinkan <code>X</code> bukan superkey asalkan <code>Y</code> atribut prime; <code>BCNF</code> melarangnya tanpa kompromi.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Daftar semua FD non-trivial (termasuk yang melibatkan atribut prime). 2) Hitung <code>X+</code> untuk setiap sisi kiri <code>X</code>. 3) Jika ada satu saja <code>X+</code> yang tidak mencakup semua atribut tabel, relasi bukan BCNF.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Relasi <code>R(A, B, C)</code> dengan <code>{A, B} -> C</code> dan <code>C -> B</code> punya dua candidate key: <code>{A, B}</code> dan <code>{A, C}</code>. Relasi ini lolos 3NF karena pada <code>C -> B</code>, <code>B</code> adalah atribut prime. Namun pada BCNF, <code>C+ = {B, C}</code> (tidak memuat A), hingga <code>C</code> bukan superkey dan relasi gagal BCNF. Latihan: Jika sebuah relasi lolos BCNF, apakah ia dijamin otomatis lolos 3NF? Jawaban: Ya, selalu.</p>
<h4>Batas Cakupan</h4>
<p>Di luar cakupan: 4NF dan 5NF (dibahas di Bab 15).</p>
<h4>Keterkaitan</h4>
<p>Menjadi penyempurnaan dari syarat 3NF di Bab 12.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap BCNF sama persis dengan 3NF di tabel yang punya lebih dari satu candidate key.</p>
<p><strong>Sumber:</strong> Silberschatz et al. (2020), Database System Concepts, Bab 7.3-7.6 (Normal Forms & Decomposition).</p>
</details>
<details>
<summary><h3>B. Kapan Tabel 3NF Gagal Memenuhi BCNF?</h3></summary>
<p><strong>Catatan:</strong> Mengenali tiga syarat persis munculnya celah antara 3NF dan BCNF.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu mendeteksi anomali tersisa di tabel 3NF yang punya kunci gabungan bertumpuk.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Sebuah tabel 3NF hanya bisa gagal BCNF bila memenuhi ketiga kondisi: (1) punya minimal <strong>2 candidate key</strong>, (2) candidate key itu bersifat <strong>gabungan</strong> (> 1 atribut), dan (3) keduanya saling <strong>bertumpuk</strong> (berbagi minimal 1 atribut).</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Contoh klasik: <code>Konsultasi(id_mhs, topik, id_dosen)</code> dengan aturan 1 topik hanya punya 1 dosen (<code>id_dosen -> topik</code>), dan 1 mhs hanya punya 1 dosen per topik (<code>{id_mhs, topik} -> id_dosen</code>).</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Periksa apakah tabel punya >= 2 candidate key gabungan yang berbagi atribut. 2) Cari FD dari atribut non-kunci tunggal menuju salah satu bagian kunci. 3) Simulasikan insertion/update anomaly yang masih tersisa.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Pada skema <code>Konsultasi(id_mhs, topik, id_dosen)</code>, candidate key-nya adalah <code>{id_mhs, topik}</code> dan <code>{id_mhs, id_dosen}</code> (bertumpuk di <code>id_mhs</code>). Karena <code>id_dosen -> topik</code>, fakta bahwa Dosen D01 mengajar topik Basis Data berulang di 40 baris mahasiswa, dan kita tidak bisa mencatat topik ajar D01 sebelum ada mahasiswa yang berkonsultasi (insertion anomaly). Latihan: Apakah tabel <code>Pegawai(id, email, nama)</code> dengan 2 candidate key tunggal (<code>{id}</code>, <code>{email}</code>) bisa lolos 3NF tapi gagal BCNF? Jawaban: Tidak mungkin, karena kedua kuncinya tunggal dan tidak bertumpuk.</p>
<h4>Batas Cakupan</h4>
<p>Di luar cakupan: kasus multi-valued dependency (Bab 15).</p>
<h4>Keterkaitan</h4>
<p>Tunjukkan bukti nyata mengapa BCNF kadang tetap diperlukan di atas 3NF.</p>
<h4>Kesalahan umum</h4>
<p>Mengabaikan anomali penyimpanan fakta dosen/topik hanya karena secara formal tabel sudah lulus 3NF.</p>
<p><strong>Sumber:</strong> Elmasri & Navathe (2016), Fundamentals of Database Systems, Bab 14.3-14.5 (2NF, 3NF, dan BCNF).</p>
</details>
<details>
<summary><h3>C. Algoritma Dekomposisi Menuju BCNF</h3></summary>
<p><strong>Catatan:</strong> Memecah tabel berdasar FD pelanggar BCNF hingga semua tabel pecahan memenuhi syarat superkey.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu melakukan algoritma dekomposisi BCNF hingga tuntas.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Jika ditemukan FD non-trivial <code>X -> Y</code> di tabel <code>R</code> di mana <code>X</code> bukan superkey, pecah <code>R</code> menjadi dua tabel: <code>R1 = (X ∪ Y)</code> dan <code>R2 = (R - (Y - X))</code>.</li>
<li>Ulangi secara rekursif pada <code>R1</code> dan <code>R2</code> hingga tiada lagi pelanggaran BCNF.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Hasil pada kasus <code>Konsultasi</code>: pecah berdasar <code>id_dosen -> topik</code> menjadi <code>DosenTopik(id_dosen PK, topik)</code> dan <code>MhsDosen(id_mhs, id_dosen, PK(id_mhs, id_dosen))</code>.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Temukan FD pelanggar <code>X -> Y</code> (pilih FD di mana <code>X</code> bukan superkey). 2) Bentuk tabel baru <code>(X ∪ Y)</code> dengan PK <code>X</code>. 3) Simpan sisa atribut beserta <code>X</code> di tabel kedua. 4) Uji ulang kedua tabel.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Tabel <code>R(A, B, C)</code> dengan <code>{A, B} -> C</code> dan <code>C -> B</code> dipecah memakai pelanggar <code>C -> B</code> menjadi <code>R1(C, B)</code> (PK <code>C</code>) dan <code>R2(A, C)</code> (PK <code>{A, C}</code>). Kedua tabel hasil kini hanya punya 2 atribut dengan FD trivial atau determinan superkey -> 100% BCNF, dan redundansi B hilang. Latihan: Berapa baris fakta <code>(id_dosen, topik)</code> di tabel <code>DosenTopik</code> jika D01 membimbing 40 mahasiswa? Jawaban: Hanya 1 baris (turun 97,5%).</p>
<h4>Batas Cakupan</h4>
<p>Di luar cakupan: teknik menjaga FD yang hilang di tingkat aplikasi/trigger (Buku 06).</p>
<h4>Keterkaitan</h4>
<p>Siapkan pembahasan trade-off dependency preservation pada subbab D dan Bab 14.</p>
<h4>Kesalahan umum</h4>
<p>Memecah relasi berdasar atribut yang bukan FD sah hingga menghasilkan spurious tuple.</p>
<p><strong>Sumber:</strong> Silberschatz et al. (2020), Database System Concepts, Bab 7.3-7.6 (Normal Forms & Decomposition).</p>
</details>
<details>
<summary><h3>D. Dilema BCNF vs 3NF: Kehilangan Dependency Preservation</h3></summary>
<p><strong>Catatan:</strong> Pahami harga matematis yang terkadang harus dibayar saat memaksakan BCNF.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu membuktikan mengapa dekomposisi BCNF tak selalu mempertahankan semua FD dalam satu tabel.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Setiap relasi selalu bisa dipecah menjadi BCNF yang <em>lossless-join</em>, namun tak selalu <em>dependency-preserving</em>.</li>
<li>Pada kasus <code>Konsultasi</code> setelah dipecah menjadi <code>(id_dosen, topik)</code> dan <code>(id_mhs, id_dosen)</code>, aturan <code>{id_mhs, topik} -> id_dosen</code> tak lagi berada dalam satu tabel yang sama!</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Trade-off fundamental: <strong>3NF</strong> selalu menjamin Lossless-Join + Dependency Preservation; <strong>BCNF</strong> selalu menjamin Lossless-Join + 0 Redundansi FD, namun kadang mengorbankan Dependency Preservation.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Periksa semua FD asal setelah dekomposisi BCNF selesai. 2) Cek apakah setiap FD masih bisa diuji hanya dari satu tabel hasil (atau closure gabungannya). 3) Jika ada FD utama hilang dan sulit dijaga aplikasi, pertimbangkan tetap di 3NF.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Pada hasil BCNF <code>R1(C, B)</code> dan <code>R2(A, C)</code> dari <code>{A, B} -> C</code> dan <code>C -> B</code>, jika dimasukkan baris <code>(C=c1, B=b1)</code> dan <code>(C=c2, B=b1)</code> di R1 serta <code>(A=a1, C=c1)</code> dan <code>(A=a1, C=c2)</code> di R2, tiap tabel sah secara lokal, namun saat di-JOIN muncul dua baris dengan <code>(A=a1, B=b1)</code> yang punya <code>C</code> lain (melanggar <code>AB -> C</code>). Latihan: Bentuk normal mana yang selalu menjamin lossless-join sekaligus dependency preservation? Jawaban: 3NF.</p>
<h4>Batas Cakupan</h4>
<p>Di luar cakupan: penegakan constraint lintas tabel memakai materialized view atau trigger (Buku 06).</p>
<h4>Keterkaitan</h4>
<p>Menjadi konsep inti yang diperdalam dengan algoritma uji pada Bab 14.</p>
<h4>Kesalahan umum</h4>
<p>Memaksakan BCNF secara buta lalu bingung saat aturan bisnis unik lintas dua kolom gagal dicegah oleh constraint <code>UNIQUE</code> tunggal.</p>
<p><strong>Sumber:</strong> Silberschatz et al. (2020), Database System Concepts, Bab 7.3-7.6 (Normal Forms & Decomposition).</p>
</details>
<details>
<summary><h3>E. Strategi Keputusan: Kapan Cukup 3NF vs Wajib BCNF</h3></summary>
<p><strong>Catatan:</strong> Tentukan standar praktis desain skema untuk tim rekayasa perangkat lunak.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu memilih sadar antara mempertahankan 3NF atau melangkah ke BCNF.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Untuk > 95% tabel aplikasi bisnis biasa (PK tunggal / tanpa candidate key bertumpuk), 3NF dan BCNF adalah <strong>identik</strong>.</li>
<li>Jika terjadi kasus langka candidate key bertumpuk: pilih BCNF bila pemeliharaan aturan lintas tabel mudah dijaga (atau jarang berubah); bertahan di 3NF bila penegakan constraint tunggal jauh lebih kritis.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Aturan praktis industri: targetkan <strong>BCNF sebagai default</strong> saat tidak memutus dependency preservation yang krusial.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Normalkan hingga 3NF dulu. 2) Cek apakah tabel 3NF itu sudah otomatis BCNF (cek determinan bukan superkey). 3) Jika belum BCNF, evaluasi apakah FD yang hilang saat dipecah ke BCNF utama ditegakkan langsung oleh <code>UNIQUE</code> DB.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Dari 25 tabel dalam sebuah sistem ERP, 24 tabel sudah otomatis BCNF begitu mencapai 3NF (96%), dan hanya 1 tabel jadwal ruangan-dosen-waktu yang punya candidate key bertumpuk. Tim memilih tetap di 3NF untuk 1 tabel itu agar bentrok jadwal bisa dicegah lewat constraint <code>UNIQUE</code> tunggal. Latihan: Berapa persen tabel di sistem ERP itu yang memenuhi BCNF sekaligus? Jawaban: 24/25 = 96%.</p>
<h4>Batas Cakupan</h4>
<p>Di luar cakupan: denormalisasi analitik (Bab 16).</p>
<h4>Keterkaitan</h4>
<p>Menutup perbandingan 3NF vs BCNF secara aplikatif.</p>
<h4>Kesalahan umum</h4>
<p>Menghabiskan waktu berhari-hari memperdebatkan perbedaan 3NF vs BCNF di tabel yang tidak punya candidate key ganda.</p>
<p><strong>Sumber:</strong> Silberschatz et al. (2020), Database System Concepts, Bab 7.3-7.6 (Normal Forms & Decomposition).</p>
</details>
</details>
<details>
<summary><h2>Bab 14: Dekomposisi Lossless-Join dan Dependency Preservation</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas dua syarat matematis wajib agar pemecahan tabel tak pernah merusak data maupun aturan.</p>
<details>
<summary><h3>A. Masalah Spurious Tuple (Baris Palsu) Akibat Dekomposisi Buruk</h3></summary>
<p><strong>Catatan:</strong> Pahami bahaya utama memecah tabel tanpa atribut penghubung yang bersifat kunci.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu membuktikan munculnya baris palsu ketika tabel pecahan digabung kembali.</p>
<h4>Poin bahasan</h4>
<ul>
<li><em>Lossy decomposition</em> menghasilkan baris ekstra yang tak pernah ada di tabel asli saat dilakukan Natural Join (spurious tuple).</li>
<li>Penyebab klasik: memotong tabel memakai kolom non-unik (mis. nama atau kota) sebagai irisan.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Invarian Lossless-Join: <code>r = π_R1(r) ⋈ π_R2(r)</code> wajib selalu sama persis dengan <code>r</code> (tak boleh lebih banyak baris).</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Ambil tabel sampel kecil (2-3 baris). 2) Pecah menjadi <code>R1</code> dan <code>R2</code>. 3) Lakukan Natural Join pada kolom irisan dan hitung jumlah baris hasilnya.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Tabel <code>Karyawan(nama, kota, divisi)</code> berisi 2 baris: <code>('Andi', 'Bandung', 'IT')</code> dan <code>('Budi', 'Bandung', 'HR')</code>. Jika dipecah buruk menjadi <code>R1(nama, kota)</code> dan <code>R2(kota, divisi)</code> lalu digabung lewat <code>kota = 'Bandung'</code>, hasilnya membengkak menjadi <code>2 x 2 = 4</code> baris (muncul 2 baris palsu: Andi di HR dan Budi di IT). Latihan: Berapa persen baris palsu pada hasil join 4 baris tersebut? Jawaban: 2/4 = 50% baris palsu.</p>
<h4>Batas Cakupan</h4>
<p>Di luar cakupan: operator JOIN fisik (Buku 01).</p>
<h4>Keterkaitan</h4>
<p>Menjawab pedoman informal ke-4 Elmasri & Navathe dari Bab 1E matematis.</p>
<h4>Kesalahan umum</h4>
<p>Memecah tabel raksasa secara asal memakai kolom kategori atau kota tanpa menguji aturan irisan kunci.</p>
<p><strong>Sumber:</strong> Elmasri & Navathe (2016), Fundamentals of Database Systems, Bab 15.1-15.2 (Relational Database Design Algorithms & Lossless Join).</p>
</details>
<details>
<summary><h3>B. Syarat Cukup Lossless-Join untuk Dekomposisi Biner (R1, R2)</h3></summary>
<p><strong>Catatan:</strong> Menguji secara instan apakah pemecahan satu tabel menjadi dua tabel aman dari spurious tuple.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu memakai uji irisan closure <code>(R1 ∩ R2)+</code> untuk memvalidasi pemecahan biner.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Dekomposisi <code>R</code> menjadi <code>R1</code> dan <code>R2</code> bersifat <strong>lossless-join</strong> jika irisan atributnya (<code>R1 ∩ R2</code>) adalah superkey bagi minimal salah satu dari <code>R1</code> atau <code>R2</code>.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Syarat formal: <code>(R1 ∩ R2) -> R1 ∈ F+</code> ATAU <code>(R1 ∩ R2) -> R2 ∈ F+</code>.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Tentukan himpunan atribut irisan <code>I = R1 ∩ R2</code>. 2) Hitung closure <code>I+</code> di bawah <code>F</code>. 3) Periksa apakah <code>R1 ⊆ I+</code> atau <code>R2 ⊆ I+</code>.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: <code>R(A, B, C)</code> dengan <code>F = {A -> B}</code> dipecah menjadi <code>R1(A, B)</code> dan <code>R2(A, C)</code>. Irisan <code>I = R1 ∩ R2 = {A}</code>. Karena <code>A+ = {A, B}</code> mencakup semua atribut <code>R1(A, B)</code>, maka <code>A</code> adalah superkey di <code>R1</code> -> dijamin 100% lossless! Latihan: Jika dipecah menjadi <code>R1(A, B)</code> dan <code>R2(B, C)</code> dengan <code>F = {A -> B}</code>, apakah lossless? Jawaban: Tidak (lossy), karena irisan <code>{B}</code> menghasilkan <code>B+ = {B}</code> yang tidak mencakup <code>R1</code> maupun <code>R2</code>.</p>
<h4>Batas Cakupan</h4>
<p>Khusus untuk pemecahan dua arah; pemecahan multi-tabel memakai algoritma Chase (subbab C).</p>
<h4>Keterkaitan</h4>
<p>Menjamin semua pemecahan 2NF, 3NF, dan BCNF aman digabung kembali.</p>
<h4>Kesalahan umum</h4>
<p>Mengira irisan cukup tidak kosong (<code>R1 ∩ R2 != ∅</code>) tanpa mengecek apakah irisan itu superkey.</p>
<p><strong>Sumber:</strong> Silberschatz et al. (2020), Database System Concepts, Bab 7.3-7.6 (Normal Forms & Decomposition).</p>
</details>
<details>
<summary><h3>C. Algoritma Matriks (Chase Test) untuk Dekomposisi Multi-Tabel (k &gt;= 3)</h3></summary>
<p><strong>Catatan:</strong> Menguji keutuhan lossless-join bila sebuah tabel dipecah langsung menjadi tiga tabel atau lebih.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu melakukan algoritma matriks <code>a_i</code> dan <code>b_ij</code> untuk menguji dekomposisi multi-tabel.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Uji biner tidak cukup bila ada 3+ tabel pecahan sekaligus.</li>
<li>Algoritma Chase membangun matriks dengan baris = jumlah tabel pecahan dan kolom = jumlah atribut, mengisi <code>a_j</code> bila atribut ada di tabel, dan <code>b_ij</code> bila tidak.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Aturan pengisian: untuk tiap FD <code>X -> Y</code>, jika dua baris sama pada semua kolom <code>X</code>, samakan nilainya pada kolom <code>Y</code> (utamakan simbol <code>a_j</code>). Dekomposisi lossless jika muncul minimal 1 baris yang semua kolomnya berisi <code>a</code>.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Buat matriks ukuran (jumlah tabel) x (jumlah atribut). 2) Isi <code>a</code> untuk atribut yang hadir di tabel tersebut. 3) Terapkan setiap FD untuk menyamakan simbol antar baris hingga konvergen. 4) Cek apakah ada satu baris penuh simbol <code>a</code>.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: <code>R(A, B, C, D)</code> dipecah menjadi <code>R1(A, B)</code>, <code>R2(B, C)</code>, <code>R3(C, D)</code> dengan <code>F = {B -> A, C -> D}</code>. Awalnya Baris 2 hanya punya <code>(b21, a2, a3, b24)</code>. Lewat <code>B -> A</code> (Baris 1 dan 2 sama di <code>a2</code>), <code>b21</code> menjadi <code>a1</code>. Lewat <code>C -> D</code> (Baris 2 dan 3 sama di <code>a3</code>), <code>b24</code> menjadi <code>a4</code>. Baris 2 kini menjadi <code>(a1, a2, a3, a4)</code> -> terbukti <strong>lossless</strong>! Latihan: Jika tiada baris penuh simbol <code>a</code> setelah semua FD diterapkan, apa kesimpulannya? Jawaban: Dekomposisi bersifat lossy (berisiko spurious tuple).</p>
<h4>Batas Cakupan</h4>
<p>Di luar cakupan: varian Chase untuk multi-valued dependency.</p>
<h4>Keterkaitan</h4>
<p>Lengkapi uji biner pada subbab B untuk dekomposisi kompleks.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap dekomposisi 3 tabel lossless hanya karena tiap pasangan punya irisan kolom.</p>
<p><strong>Sumber:</strong> Elmasri & Navathe (2016), Fundamentals of Database Systems, Bab 15.1-15.2 (Relational Database Design Algorithms & Lossless Join).</p>
</details>
<details>
<summary><h3>D. Menguji Dependency Preservation Secara Algoritmis</h3></summary>
<p><strong>Catatan:</strong> Memeriksa apakah semua aturan FD asal tetap terjaga oleh tabel-tabel hasil pecahan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menghitung proyeksi FD pada tiap tabel pecahan dan menguji kesetaraannya.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Dekomposisi disebut <em>dependency-preserving</em> jika gabungan semua FD lokal di tiap tabel pecahan (<code>F_1 ∪ F_2 ∪ ... ∪ F_k</code>) ekuivalen dengan <code>F</code>.</li>
<li>Artinya setiap aturan bisnis bisa diverifikasi pada satu tabel saja tanpa harus menjalankan JOIN mahal saat setiap <code>INSERT/UPDATE</code>.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Uji cepat tanpa menghitung semua <code>F+</code>: untuk tiap <code>α -> β ∈ F</code>, mulai <code>result = α</code>, lalu ulangi <code>result = result ∪ ((result ∩ R_i)+ ∩ R_i)</code> untuk tiap tabel <code>R_i</code>; bila <code>β ⊆ result</code>, maka FD itu terjaga.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Ambil setiap FD <code>α -> β</code> dari <code>F</code>. 2) Jalankan iterasi penutupan lokal per tabel <code>R_i</code>. 3) Jika semua FD asal lulus uji <code>β ⊆ result</code>, dekomposisi dependency-preserving.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: <code>R(A, B, C)</code> dengan <code>F = {A -> B, B -> C, C -> A}</code> dipecah menjadi <code>R1(A, B)</code> dan <code>R2(B, C)</code>. Uji <code>C -> A</code>: mulai <code>result = {C}</code>; di <code>R2</code>, <code>{C} ∩ {B, C} = {C}</code>, dan di F <code>C+ = {A, B, C}</code> hingga irisan dengan <code>R2</code> menambah <code>B</code> (<code>result = {B, C}</code>); di <code>R1</code>, <code>{B, C} ∩ {A, B} = {B}</code>, dan <code>B+ ∩ {A, B}</code> menambah <code>A</code>! Jadi <code>result = {A, B, C}</code> memuat <code>A</code> -> <code>C -> A</code> tetap terjaga! Latihan: Jika ada 1 dari 4 FD gagal uji ini, apakah dekomposisi tetap dependency-preserving? Jawaban: Tidak.</p>
<h4>Batas Cakupan</h4>
<p>Di luar cakupan: penegakan constraint lintas tabel via trigger (Buku 06).</p>
<h4>Keterkaitan</h4>
<p>Memberikan dasar matematis untuk dilema BCNF vs 3NF pada Bab 13D.</p>
<h4>Kesalahan umum</h4>
<p>Melihat <code>C -> A</code> tidak muncul utuh di R1 maupun R2 lalu langsung menyimpulkan FD itu hilang tanpa menghitung closure lokal bertahap.</p>
<p><strong>Sumber:</strong> Silberschatz et al. (2020), Database System Concepts, Bab 7.3-7.6 (Normal Forms & Decomposition).</p>
</details>
<details>
<summary><h3>E. Rangkuman Properti Ideal Desain Skema Relasional</h3></summary>
<p><strong>Catatan:</strong> Menyatukan tiga kriteria emas kualitas skema: penghapusan redundansi, lossless-join, dan dependency preservation.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu mengevaluasi desain tabel akhir atas tiga properti ideal secara seimbang.</p>
<h4>Poin bahasan</h4>
<ul>
<li>1) <strong>Lossless-Join</strong>: syarat mutlak (tak boleh ditawar, 0 toleransi spurious tuple).</li>
<li>2) <strong>Dependency Preservation</strong>: sangat dianjurkan agar constraint ditegakkan murah di 1 tabel.</li>
<li>3) <strong>Bebas Redundansi (3NF/BCNF)</strong>: tujuan utama untuk mencegah anomali insert/update/delete.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Peringkat prioritas: Lossless-Join (Wajib 100%) > Minimal 3NF + Dependency Preservation > BCNF penuh.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Pastikan setiap tabel pecahan lolos uji Lossless-Join. 2) Verifikasi status minimal 3NF. 3) Catat bila ada FD yang sengaja dipindahkan ke aplikasi demi BCNF.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Tim mengevaluasi 2 rancangan skema: Rancangan X (BCNF, lossless, 1 FD lintas tabel) vs Rancangan Y (3NF, lossless, 100% dependency-preserving). Keduanya memenuhi syarat mutlak lossless-join; pemilihan antara X dan Y bergantung pada apakah FD lintas tabel itu kritis ditegakkan di DB. Latihan: Manakah dari tiga properti ideal yang tak pernah boleh dilanggar dalam keadaan apa pun? Jawaban: Lossless-Join.</p>
<h4>Batas Cakupan</h4>
<p>Di luar cakupan: teknik denormalisasi performa (dibahas pada Bab 16).</p>
<h4>Keterkaitan</h4>
<p>Menutup teori dekomposisi formal sebelum meninjau sekilas 4NF/5NF di Bab 15.</p>
<h4>Kesalahan umum</h4>
<p>Mengorbankan Lossless-Join demi mengurangi jumlah kolom atau tabel.</p>
<p><strong>Sumber:</strong> Silberschatz et al. (2020), Database System Concepts, Bab 7.3-7.6 (Normal Forms & Decomposition).</p>
</details>
</details>
<details>
<summary><h2>Bab 15: Sekilas Normal Form Lanjutan (4NF MVD &amp; 5NF) dan Batas Praktis</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperkenalkan secara ringkas bentuk normal di atas BCNF agar pembaca mengenali anomali non-fungsional.</p>
<details>
<summary><h3>A. Multi-Valued Dependency (MVD: X -&gt;&gt; Y) dan Anomali Produk Kartesius</h3></summary>
<p><strong>Catatan:</strong> Pahami penyebab redundansi di tabel BCNF ketika dua atribut multi-nilai independen dicampur.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu mengenali pola MVD saat satu entitas punya dua daftar nilai yang tidak saling berkaitan.</p>
<h4>Poin bahasan</h4>
<ul>
<li><em>MVD</em> <code>X ->> Y</code> berarti untuk satu nilai <code>X</code>, ada himpunan nilai <code>Y</code> yang independen atas atribut sisanya <code>Z</code>.</li>
<li>Jika <code>Y</code> dan <code>Z</code> independen namun digabung dalam satu tabel <code>(X, Y, Z)</code> dengan semua atribut menjadi PK gabungan, tiada FD non-trivial hingga tabel lolos BCNF, tetapi muncul kombinasi perkalian Kartesius!</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Jumlah baris akibat pencampuran: jika 1 <code>X</code> punya <code>m</code> nilai <code>Y</code> dan <code>n</code> nilai <code>Z</code>, tabel menyimpan <code>m x n</code> baris alih-alih <code>m + n</code> baris.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Cari tabel jembatan ber-3 kolom yang semua kolomnya adalah PK gabungan. 2) Tanyakan apakah kolom ke-2 dan ke-3 saling bebas. 3) Jika ya, terjadi MVD.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Tabel <code>KaryawanInfo(id_karyawan, keahlian, bahasa)</code> mencatat 1 karyawan punya 4 keahlian dan 3 bahasa yang tidak saling terkait. Agar konsisten, ia harus disimpan dalam <code>4 x 3 = 12</code> baris kombinasi (padahal fakta aslinya hanya <code>4 + 3 = 7</code> item). Jika karyawan punya 5 keahlian dan 4 bahasa, jumlah baris membengkak menjadi <code>5 x 4 = 20</code> baris! Latihan: Berapa baris yang dibutuhkan jika dipecah menjadi dua tabel terpisah? Jawaban: <code>5 + 4 = 9</code> baris (hemat 55%).</p>
<h4>Batas Cakupan</h4>
<p>Hanya pengenalan konseptual; pembuktian aksioma MVD lengkap berada di luar cakupan praktis buku ini.</p>
<h4>Keterkaitan</h4>
<p>Jelaskan celah kecil yang masih tersisa setelah BCNF (Bab 13).</p>
<h4>Kesalahan umum</h4>
<p>Mencampur dua atribut multi-nilai milik entitas sama ke dalam satu tabel 3 kolom.</p>
<p><strong>Sumber:</strong> Silberschatz et al. (2020), Database System Concepts, Bab 7.7 (More Normal Forms: 4NF & 5NF).</p>
</details>
<details>
<summary><h3>B. Fourth Normal Form (4NF): Memisahkan MVD Independen</h3></summary>
<p><strong>Catatan:</strong> Menghilangkan ledakan baris perkalian Kartesius dengan memecah MVD menjadi dua tabel.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu mengonversi tabel BCNF bermasalah MVD menjadi skema 4NF.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Relasi berada pada <strong>4NF</strong> jika untuk setiap MVD non-trivial <code>X ->> Y</code>, <code>X</code> adalah superkey.</li>
<li>Solusi: pecah <code>R(X, Y, Z)</code> menjadi <code>R1(X, Y)</code> dan <code>R2(X, Z)</code>.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Aturan praktis: setiap entitas multi-nilai yang berdiri sendiri harus punya tabel M:N-nya sendiri.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Pisahkan setiap himpunan nilai independen ke tabel jembatan tersendiri. 2) Pastikan tiap tabel baru hanya ber-2 kolom kunci.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Memecah <code>KaryawanInfo(id, keahlian, bahasa)</code> menjadi <code>KeahlianKaryawan(id, keahlian)</code> dan <code>BahasaKaryawan(id, bahasa)</code> langsung mengubah 100 karyawan (rata-rata 4 keahlian dan 3 bahasa) dari <code>100 x 12 = 1.200</code> baris menjadi hanya <code>100 x (4 + 3) = 700</code> baris tanpa duplikasi silang. Latihan: Jika ada seorang karyawan menambah 1 bahasa baru, berapa baris yang perlu disisipkan di skema 4NF vs skema non-4NF (dengan 4 keahlian)? Jawaban: 1 baris di 4NF vs 4 baris di non-4NF.</p>
<h4>Batas Cakupan</h4>
<p>Di luar cakupan: detail algoritma dekomposisi 4NF skala besar.</p>
<h4>Keterkaitan</h4>
<p>Terapkan prinsip pemetaan atribut multi-nilai dari Bab 7E penuh.</p>
<h4>Kesalahan umum</h4>
<p>Menambah 1 kolom keahlian baru lalu lupa menyisipkan semua kombinasi bahasanya di tabel non-4NF.</p>
<p><strong>Sumber:</strong> Silberschatz et al. (2020), Database System Concepts, Bab 7.7 (More Normal Forms: 4NF & 5NF).</p>
</details>
<details>
<summary><h3>C. Sekilas Fifth Normal Form (5NF / PJNF) dan Join Dependency</h3></summary>
<p><strong>Catatan:</strong> Kenali batas tertinggi normalisasi berbasis ketergantungan gabung (join dependency).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu memahami kapan suatu relasi ternary bisa dipecah menjadi tiga relasi binary secara sah.</p>
<h4>Poin bahasan</h4>
<ul>
<li><em>Join Dependency</em> <code>*(R1, R2, ..., Rn)</code> terjadi bila relasi <code>R</code> selalu sama persis dengan hasil join dari N proyeksinya.</li>
<li>Relasi berada pada <strong>5NF</strong> jika setiap join dependency tersirat oleh candidate key-nya.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Berbeda dengan kasus ternary murni (Bab 6D), pada kasus khusus dengan aturan simetris siklik (mis. jika Agen menjual Produk tertentu, Agen mewakili Perusahaan tertentu, dan Perusahaan memproduksi Produk itu maka Agen pasti menjual Produk Perusahaan itu), pemecahan 3 tabel binary menjadi lossless dan 5NF.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Cek apakah tabel 3-arah menyimpan pola aturan kombinasi berulang yang sebenarnya berasal dari 3 hubungan berpasangan. 2) Jika tiada aturan simetris bisnis seperti itu, pertahankan sebagai 1 tabel ternary.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Terdapat 2 agen, 2 perusahaan, dan 2 produk yang memenuhi aturan kombinasi simetris hingga membentuk 6 baris di tabel ternary, padahal hanya berasal dari 2+2+2 = 6 fakta berpasangan yang jauh lebih ringkas dan bebas anomali penyisipan saat dipecah menjadi 3 tabel binary. Latihan: Apakah setiap tabel ternary otomatis melanggar 5NF? Jawaban: Tidak, sebagian besar relasi ternary murni (mis. Pemasok-Proyek-Komponen tanpa aturan implikasi siklik) sudah langsung 5NF.</p>
<h4>Batas Cakupan</h4>
<p>Hanya pengenalan sekilas sesuai Batas Cakupan buku.</p>
<h4>Keterkaitan</h4>
<p>Menjawab hubungan antara relasi ternary Bab 6D dan teori normalisasi tingkat lanjut.</p>
<h4>Kesalahan umum</h4>
<p>Memecah relasi ternary murni menjadi tiga tabel binary dengan alasan mengejar 5NF hingga memunculkan spurious tuple.</p>
<p><strong>Sumber:</strong> Elmasri & Navathe (2016), Fundamentals of Database Systems, Bab 14.3-14.5 (2NF, 3NF, dan BCNF).</p>
</details>
<details>
<summary><h3>D. Mengapa 3NF/BCNF Menjadi Standar Praktis Industri</h3></summary>
<p><strong>Catatan:</strong> Pahami alasan mayoritas proyek perangkat lunak berhenti pada 3NF atau BCNF.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menjelaskan keseimbangan antara kemurnian teoretis dan kompleksitas kueri.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Sebagian besar tabel yang sudah mencapai 3NF/BCNF dan memisahkan atribut multi-nilai otomatis sudah memenuhi 4NF dan 5NF.</li>
<li>Melangkah di luar 3NF/BCNF tanpa kasus MVD/JD nyata hanya menambah jumlah tabel dan JOIN tanpa nilai tambah.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Statistik desain praktis: desain ERD yang baik (Bab 6-7) + verifikasi 3NF/BCNF umumnya langsung menghasilkan 4NF/5NF.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Gunakan checklist 1NF -> 2NF -> 3NF/BCNF sebagai standar wajib. 2) Cek sekilas 4NF hanya bila menemukan tabel jembatan ber-3+ kolom kunci.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Pada aplikasi marketplace dengan 30 tabel, 28 tabel (93,3%) sudah otomatis 4NF/5NF begitu 3NF tercapai; 2 tabel sisanya langsung bersih setelah atribut multi-nilai dipisah ke tabel masing-masing. Latihan: Jika sebuah tabel hanya punya 2 kolom (mis. <code>(id_user, id_role)</code>), mungkinkah tabel itu melanggar 4NF atau 5NF? Jawaban: Tidak mungkin (semua proyeksi dua kolom sudah atomik).</p>
<h4>Batas Cakupan</h4>
<p>Di luar cakupan: performa kueri JOIN di tingkat mesin eksekusi (Buku 03).</p>
<h4>Keterkaitan</h4>
<p>Menjadi titik transisi dari normalisasi murni menuju denormalisasi terkendali di Bab 16.</p>
<h4>Kesalahan umum</h4>
<p>Menghafal definisi 5NF tanpa memahami bahwa 1NF-3NF dan pemisahan multi-nilai sudah menyelesaikan 99% masalah dunia nyata.</p>
<p><strong>Sumber:</strong> Silberschatz et al. (2020), Database System Concepts, Bab 7.7 (More Normal Forms: 4NF & 5NF).</p>
</details>
<details>
<summary><h3>E. Ringkasan Tangga Normalisasi: 1NF sampai 5NF</h3></summary>
<p><strong>Catatan:</strong> Peta saku satu halaman untuk membedakan syarat dan musuh setiap bentuk normal.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menyebutkan masalah spesifik yang diselesaikan oleh setiap tingkat bentuk normal.</p>
<h4>Poin bahasan</h4>
<ul>
<li><strong>1NF</strong>: hapus sel non-atomik dan repeating group.</li>
<li><strong>2NF</strong>: hapus dependensi parsial pada kunci gabungan.</li>
<li><strong>3NF</strong>: hapus dependensi transitif antar atribut non-prime.</li>
<li><strong>BCNF</strong>: pastikan setiap determinan FD adalah superkey.</li>
<li><strong>4NF</strong>: pisahkan multi-valued dependency independen.</li>
<li><strong>5NF</strong>: pisahkan join dependency yang tersisa.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Alur mental: <code>Atomik (1NF) -> Penuh pada Kunci (2NF) -> Hanya Kunci (3NF/BCNF) -> Independen Multi-Nilai (4NF)</code>.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Mulai dari cek visual 1NF. 2) Cek kunci gabungan untuk 2NF. 3) Cek rantai non-kunci untuk 3NF. 4) Cek kunci bertumpuk untuk BCNF.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Jika sebuah tabel 10 kolom mengalami: (a) 1 kolom berisi daftar koma (1NF), (b) 2 kolom bergantung parsial (2NF), dan (c) 2 kolom bergantung transitif (3NF), maka proses normalisasi bertahap memecahnya dari 1 tabel menjadi 4 tabel bersih dengan total 0 anomali. Latihan: Bentuk normal manakah yang khusus membasmi perkalian Kartesius dua daftar multi-nilai independen? Jawaban: 4NF.</p>
<h4>Batas Cakupan</h4>
<p>Di luar cakupan: bentuk normal khusus data temporal (6NF).</p>
<h4>Keterkaitan</h4>
<p>Menutup semua rangkaian bab normalisasi (Bab 8-15) sebelum masuk ke denormalisasi dan pola terapan.</p>
<h4>Kesalahan umum</h4>
<p>Mencoba melompat langsung ke 3NF tanpa membereskan repeating group 1NF dulu.</p>
<p><strong>Sumber:</strong> Elmasri & Navathe (2016), Fundamentals of Database Systems, Bab 14.3-14.5 (2NF, 3NF, dan BCNF).</p>
</details>
</details>
<details>
<summary><h2>Bab 16: Denormalisasi Terkendali untuk Kinerja dan Data Warehouse (Star Schema)</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas kapan dan bagaimana menyimpang sadar dari 3NF demi kecepatan baca dan analitik.</p>
<details>
<summary><h3>A. Filosofi Denormalisasi Terkendali: Normalkan Dulu, Denormalisasi Seperlunya</h3></summary>
<p><strong>Catatan:</strong> Jelaskan perbedaan antara desain ceroboh yang belum dinormalisasi dengan denormalisasi yang terukur.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menetapkan syarat ketat sebelum mengizinkan redundansi data di skema OLTP.</p>
<h4>Poin bahasan</h4>
<ul>
<li><em>Denormalisasi</em> adalah penambahan redundansi secara sengaja di skema yang sudah ternormalisasi (3NF) untuk mengurangi JOIN atau agregasi berulang.</li>
<li>Syarat wajib: ada bukti bottleneck baca yang terukur, dan ada mekanisme menjaga konsistensi kolom duplikat.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Trade-off: <code>Baca lebih cepat (O(1) tanpa JOIN)</code> ditukar dengan <code>Tulis lebih kompleks + ruang disk lebih besar + risiko sinkronisasi</code>.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Bangun skema 3NF dulu. 2) Ukur kueri baca yang tetap lambat setelah indeks optimal. 3) Terapkan denormalisasi spesifik pada kolom yang jarang berubah.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Halaman profil forum menampilkan jumlah postingan per pengguna (dilihat 100.000 kali/hari, berubah 500 kali/hari). Hitung <code>COUNT(*)</code> tiap kali butuh pindai 500 baris per pengguna; menambah kolom ter-denormalisasi <code>jumlah_post</code> mengurangi biaya baca dari 500 baris menjadi 1 baris per tampilan (hemat 99,8% I/O baca). Latihan: Jika suatu kolom master berubah 1.000 kali per detik, apakah layak didenormalisasi ke tabel transaksi 10 juta baris? Jawaban: Tidak, biaya sinkronisasi tulisnya terlalu mahal.</p>
<h4>Batas Cakupan</h4>
<p>Di luar cakupan: caching eksternal Redis atau optimasi indeks B-Tree (Buku 03).</p>
<h4>Keterkaitan</h4>
<p>Menjadi jembatan penyeimbang dari kemurnian 3NF (Bab 12) ke kebutuhan dunia nyata.</p>
<h4>Kesalahan umum</h4>
<p>Melakukan denormalisasi dini sebelum aplikasi berjalan atau tanpa membuat jalur pembaruan yang konsisten.</p>
<p><strong>Sumber:</strong> Kleppmann (2017), DDIA, Bab 2-3 (Data Models; Storage and Retrieval).</p>
</details>
<details>
<summary><h3>B. Teknik Denormalisasi Umum: Kolom Agregat, Salinan Master, dan Tabel Ringkasan</h3></summary>
<p><strong>Catatan:</strong> Kenali tiga pola denormalisasi paling aman dan paling sering dipakai di aplikasi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu memilih pola denormalisasi yang sesuai untuk laporan, feed, dan profil.</p>
<h4>Poin bahasan</h4>
<ul>
<li><strong>Pre-computed aggregate</strong>: menyimpan <code>total_item</code> atau <code>rata_rata_rating</code> di tabel induk.</li>
<li><strong>Duplicate attribute</strong>: menyalin atribut stabil (mis. <code>nama_kategori</code> atau <code>kode_mata_uang</code>) ke tabel anak.</li>
<li><strong>Summary table</strong>: tabel rekap harian/bulanan terpisah untuk dasbor eksekutif.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Aturan keselamatan: sumber kebenaran utama (source of truth) tetap berada di tabel ternormalisasi 3NF agar tabel ringkasan bisa dibangun ulang kapan saja.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Pastikan kolom duplikat bisa dihitung ulang dari tabel 3NF. 2) Pilih antara pembaruan sinkron dalam transaksi sama atau pembaruan berkala (batch) untuk dasbor.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Dasbor manajer menghitung omzet bulanan dari 5.000.000 baris transaksi harian. Dengan membangun tabel ringkasan <code>RekapBulanan(bulan, id_cabang, total_omzet)</code> berisi 360 baris (3 tahun x 10 cabang x 12 bulan), waktu muat dasbor turun dari jutaan baris menjadi hanya 360 baris (reduksi > 99,99%). Latihan: Jika tabel ringkasan mengalami bug perhitungan, bagaimana cara memperbaikinya? Jawaban: Hitung ulang (rebuild) dari tabel detail 3NF yang masih utuh.</p>
<h4>Batas Cakupan</h4>
<p>Di luar cakupan: materialized view atau trigger SQL (Buku 06).</p>
<h4>Keterkaitan</h4>
<p>Terapkan prinsip source of truth pada data warehouse dan pelaporan Indonesia (Bab 19).</p>
<h4>Kesalahan umum</h4>
<p>Menghapus data detail 3NF setelah membuat tabel ringkasan hingga data tidak bisa diaudit ulang.</p>
<p><strong>Sumber:</strong> Elmasri & Navathe (2016), Fundamentals of Database Systems, Bab 9 & Bab 14-15 (Pemetaan EER & Normalisasi).</p>
</details>
<details>
<summary><h3>C. OLTP vs OLAP: Mengapa Data Warehouse Memakai Skema Berbeda</h3></summary>
<p><strong>Catatan:</strong> Membedakan kebutuhan pemodelan untuk sistem transaksi harian dengan sistem analitik.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menjelaskan alasan 3NF cocok untuk OLTP sedang Star Schema cocok untuk OLAP.</p>
<h4>Poin bahasan</h4>
<ul>
<li><strong>OLTP</strong> (Online Transaction Processing): tulis/baca banyak baris pendek, butuh konsistensi tinggi tanpa update anomaly -> ideal memakai <strong>3NF</strong>.</li>
<li><strong>OLAP</strong> (Online Analytical Processing): baca jutaan baris sekaligus untuk agregasi (SUM, COUNT, AVG) dengan sedikit JOIN -> ideal memakai <strong>Dimensional Modeling</strong>.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Perbandingan: skema OLTP 3NF meminimalkan redundansi tulis; skema OLAP meminimalkan kedalaman JOIN baca.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Pisahkan skema/database operasional (OLTP) dari gudang data analitik (OLAP). 2) Jangan memaksakan grafik analitik berat berjalan langsung di tabel transaksi 3NF produksi.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Satu skema 3NF e-commerce punya 18 tabel ternormalisasi yang butuh 6 kali JOIN untuk laporan penjualan per kota per kategori. Dalam skema analitik OLAP, laporan sama cukup memakai 1 tabel fakta dan 2 tabel dimensi (hanya 2 kali JOIN). Latihan: Mengapa skema 3NF tetap wajib dipakai pada sistem kasir/perbankan OLTP? Jawaban: Karena tulis cepat, atomik, dan bebas anomali pembaruan.</p>
<h4>Batas Cakupan</h4>
<p>Di luar cakupan: infrastruktur ETL/pipeline (Buku 13-17).</p>
<h4>Keterkaitan</h4>
<p>Siapkan konteks sebelum membedah Star Schema dan Snowflake Schema pada subbab D dan E.</p>
<h4>Kesalahan umum</h4>
<p>Memakai Star Schema penuh untuk sistem transaksi kasir yang sering mengubah data pelanggan.</p>
<p><strong>Sumber:</strong> Kimball & Ross (2013), The Data Warehouse Toolkit, Bab 1-2 (Dimensional Modeling & Star Schema).</p>
</details>
<details>
<summary><h3>D. Star Schema (Skema Bintang): Tabel Fakta dan Tabel Dimensi</h3></summary>
<p><strong>Catatan:</strong> Kenali arsitektur data warehouse paling populer yang menggabungkan denormalisasi terkendali dengan kemudahan analisis.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu merancang satu tabel fakta beserta tabel dimensinya dalam bentuk Star Schema.</p>
<h4>Poin bahasan</h4>
<ul>
<li><strong>Fact Table (Tabel Fakta)</strong>: berada di tengah bintang, menyimpan ukuran numerik bisnis (kuantitas, nominal, diskon) dan FK ke semua dimensi.</li>
<li><strong>Dimension Table (Tabel Dimensi)</strong>: berada di sekeliling bintang, menyimpan konteks deskriptif (<code>DimWaktu</code>, <code>DimProduk</code>, <code>DimPelanggan</code>, <code>DimToko</code>) dalam bentuk ter-denormalisasi (2NF) agar rata dan mudah difilter.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Aturan Grain: setiap tabel fakta wajib mendefinisikan tingkat rincian terkecil per baris (mis. 1 baris = 1 item transaksi kasir).</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Tentukan proses bisnis (penjualan) dan grain-nya. 2) Pilih dimensi konteks (Siapa, Apa, Kapan, Di mana). 3) Tentukan ukuran numerik (fakta) yang bisa dijumlahkan (additive).</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: <code>FactPenjualan</code> punya 4 FK dimensi (<code>id_waktu</code>, <code>id_produk</code>, <code>id_toko</code>, <code>id_pelanggan</code>) dan 3 kolom fakta (<code>qty</code>, <code>total_kotor</code>, <code>laba_bersih</code>). Tabel <code>DimProduk</code> menyimpan langsung <code>nama_produk</code>, <code>subkategori</code>, dan <code>kategori</code> dalam 1 tabel datar (tanpa memecah tabel kategori lagi). Jika ada 10 juta baris fakta dan 5.000 produk, semua filter kategori langsung menuju 1 tabel <code>DimProduk</code>. Latihan: Di mana letak kolom angka penjualan yang dijumlahkan (<code>SUM</code>) pada Star Schema? Jawaban: Di tabel fakta (<code>FactPenjualan</code>).</p>
<h4>Batas Cakupan</h4>
<p>Di luar cakupan: teknik partisi tabel fakta di pipeline (Buku 13-17).</p>
<h4>Keterkaitan</h4>
<p>Menjadi pola utama desain data warehouse sesuai Batas Cakupan buku.</p>
<h4>Kesalahan umum</h4>
<p>Menaruh deskripsi teks panjang seperti nama produk atau alamat toko langsung di tabel fakta yang berisi jutaan baris.</p>
<p><strong>Sumber:</strong> Kimball & Ross (2013), The Data Warehouse Toolkit, Bab 1-2 (Dimensional Modeling & Star Schema).</p>
</details>
<details>
<summary><h3>E. Star Schema vs Snowflake Schema dalam Data Warehouse</h3></summary>
<p><strong>Catatan:</strong> Bandingkan tabel dimensi datar (Star) dengan tabel dimensi yang dinormalisasi ulang (Snowflake).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menimbang kapan harus mempertahankan Star Schema dan kapan memecah dimensi menjadi Snowflake.</p>
<h4>Poin bahasan</h4>
<ul>
<li><em>Snowflake Schema</em> menormalisasi tabel dimensi menjadi bercabang-cabang (mis. <code>DimProduk -> DimSubkategori -> DimKategori</code>).</li>
<li>Keuntungan Snowflake: sedikit hemat ruang penyimpanan dimensi; kerugiannya: menambah jumlah JOIN dan membingungkan analis bisnis.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Rekomendasi Kimball: utamakan <strong>Star Schema</strong> karena ukuran tabel dimensi umumnya < 1-5% dari total ukuran tabel fakta hingga penghematan ruang Snowflake tidak sebanding dengan kerumitan JOIN-nya.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Hitung rasio ukuran tabel dimensi atas tabel fakta. 2) Gunakan Star Schema datar untuk kemudahan BI dan kecepatan kueri. 3) Gunakan Snowflake hanya bila ada dimensi bertingkat dengan perbedaan grain sangat ekstrem.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Tabel <code>FactPenjualan</code> berukuran 50.000.000 baris (~4 GB), sedang <code>DimProduk</code> hanya 20.000 baris (~4 MB = 0,1% dari fakta). Menormalisasi <code>DimProduk</code> menjadi Snowflake hanya menghemat ~1 MB (0,025% total DB) namun menambah 2 JOIN ekstra di setiap laporan. Latihan: Berapa persen penghematan total database jika dimensi hanya 0,1% dari tabel fakta? Jawaban: Kurang dari 0,1%.</p>
<h4>Batas Cakupan</h4>
<p>Di luar cakupan: Galaxy Schema atau Data Vault.</p>
<h4>Keterkaitan</h4>
<p>Lengkapi pemahaman desain data warehouse dari subbab D.</p>
<h4>Kesalahan umum</h4>
<p>Mengubah semua Star Schema menjadi Snowflake demi mengejar kemurnian 3NF di tabel dimensi kecil.</p>
<p><strong>Sumber:</strong> Kimball & Ross (2013), The Data Warehouse Toolkit, Bab 1-2 (Dimensional Modeling & Star Schema).</p>
</details>
</details>
<details>
<summary><h2>Bab 17: Pola Desain Skema Umum: Hierarki, Polimorfisme, EAV, dan Audit Log</h2></summary>
<p><strong>Catatan:</strong> Bab ini membandingkan pola-pola pemodelan struktur fleksibel yang sering muncul pada desain aplikasi modern.</p>
<details>
<summary><h3>A. Pemodelan Hierarki Pohon: Adjacency List vs Path Enumeration vs Closure Table</h3></summary>
<p><strong>Catatan:</strong> Memilih cara terbaik menyimpan struktur kategori bertingkat atau bagan organisasi di tabel relasional.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu membandingkan tiga pola hierarki berdasar kebutuhan baca subtree vs tulis.</p>
<h4>Poin bahasan</h4>
<ul>
<li><strong>Adjacency List</strong> (<code>id, parent_id</code>): paling sederhana dan 3NF murni, tetapi membaca semua keturunan butuh kueri rekursif.</li>
<li><strong>Path Enumeration</strong> (<code>path = '/1/5/12/'</code>): cepat membaca subtree dengan prefix, namun melanggar atomisitas 1NF jika tidak hati-hati saat memindah cabang.</li>
<li><strong>Closure Table</strong>: tabel terpisah menyimpan semua pasangan <code>(ancestor_id, descendant_id, depth)</code>; paling cepat untuk baca subtree tanpa rekursi.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Ukuran Closure Table: untuk pohon kedalaman rata-rata <code>d</code> dan <code>N</code> simpul, tabel berisi sekitar <code>N x (d + 1)</code> baris.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Gunakan Adjacency List untuk kedalaman kecil atau tulis sering. 2) Gunakan Closure Table bila aplikasi sangat sering membaca semua sub-kategori sekaligus tanpa dukungan rekursi berat.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Pohon kategori berisi 100 simpul dengan kedalaman 3 tingkat. Adjacency List menyimpan 100 baris; Closure Table menyimpan sekitar 300 baris pasangan leluhur-keturunan (termasuk kedalaman 0 ke diri sendiri). Memindah 1 cabang di Closure Table tetap butuh memperbarui baris pasangan terkait. Latihan: Pola mana yang hanya menyimpan 1 kolom <code>parent_id</code> di tabel utama dan paling mudah dijaga integritas FK-nya? Jawaban: Adjacency List.</p>
<h4>Batas Cakupan</h4>
<p>Di luar cakupan: tipe khusus <code>ltree</code> atau sintaks <code>WITH RECURSIVE</code> (Buku 01).</p>
<h4>Keterkaitan</h4>
<p>Mengembangkan relasi rekursif dasar dari Bab 4E.</p>
<h4>Kesalahan umum</h4>
<p>Mengubah <code>parent_id</code> di Path Enumeration tanpa memperbarui semua string jalur anak-anak di bawahnya.</p>
<p><strong>Sumber:</strong> Kleppmann (2017), DDIA, Bab 2-3 (Data Models; Storage and Retrieval).</p>
</details>
<details>
<summary><h3>B. Asosiasi Polimorfik: Mengapa FK Tunggal Gagal dan Tiga Solusi Amannya</h3></summary>
<p><strong>Catatan:</strong> Menangani kasus ketika satu tabel (mis. <code>Komentar</code> atau <code>Lampiran</code>) bisa menempel ke beberapa tabel induk berbeda.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu mengganti anti-pattern <code>(entity_type, entity_id)</code> dengan desain yang tetap menjaga Foreign Key.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Anti-pattern umum ORM: menaruh <code>target_type = 'Artikel'/'Video'</code> dan <code>target_id</code> tanpa FK asli (basis data tidak bisa menjamin baris induk benar-benar ada).</li>
<li><strong>Tiga solusi aman ber-FK</strong>: (1) kolom FK nullable terpisah per induk dengan constraint <code>CHECK</code> tepat satu non-NULL, (2) tabel jembatan terpisah per tipe, atau (3) tabel supertype bersama.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Aturan <code>CHECK</code> eksklusif (Exclusive Arc): <code>((id_artikel IS NOT NULL)::int + (id_video IS NOT NULL)::int) = 1</code>.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Hindari kolom <code>entity_id</code> tanpa FK jika integritas data penting. 2) Jika tipe target <= 3-4 jenis, gunakan Exclusive Arc (kolom FK terpisah + CHECK). 3) Jika tipe target banyak, gunakan tabel jembatan terpisah atau supertype.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Tabel <code>Komentar</code> melayani 2 entitas: <code>Artikel</code> dan <code>Produk</code>. Memakai Exclusive Arc menambah <code>id_artikel FK NULL</code> dan <code>id_produk FK NULL</code> dengan aturan tepat 1 terisi. Kini RDBMS menjamin 0 komentar yatim! Latihan: Apa kelemahan utama pola ORM <code>(target_type, target_id)</code>? Jawaban: RDBMS tak bisa memasang constraint <code>FOREIGN KEY</code> hingga berisiko muncul data yatim saat induk dihapus.</p>
<h4>Batas Cakupan</h4>
<p>Di luar cakupan: sintaks trigger validasi kompleks (Buku 06).</p>
<h4>Keterkaitan</h4>
<p>Terapkan aturan integritas referensial dari Bab 4A dan pemetaan EER dari Bab 7F.</p>
<h4>Kesalahan umum</h4>
<p>Mengizinkan kedua kolom FK terisi bersamaan atau keduanya NULL pada pola Exclusive Arc karena lupa memasang constraint <code>CHECK</code>.</p>
<p><strong>Sumber:</strong> Elmasri & Navathe (2016), Fundamentals of Database Systems, Bab 9 & Bab 14-15 (Pemetaan EER & Normalisasi).</p>
</details>
<details>
<summary><h3>C. Pola Entity-Attribute-Value (EAV): Kegunaan Terbatas dan Bahayanya</h3></summary>
<p><strong>Catatan:</strong> Pahami risiko menyimpan atribut produk dinamis secara vertikal per baris.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menilai kapan EAV harus dihindari dan apa alternatifnya.</p>
<h4>Poin bahasan</h4>
<ul>
<li><em>EAV</em> menyimpan data sebagai 3 kolom: <code>(entity_id, attribute_name, attribute_value)</code>.</li>
<li>Kelemahan fatal EAV: tidak bisa memakai tipe data ketat per atribut (semua jadi teks), tidak bisa memasang constraint <code>NOT NULL</code>/<code>CHECK</code> per atribut, dan menyusun ulang 1 objek butuh banyak self-join.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Ledakan baris EAV: jika 100.000 produk tiap punya 15 atribut spesifikasi, tabel EAV membengkak menjadi <code>1.500.000</code> baris!</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Jangan pernah memakai EAV untuk kolom inti yang sudah pasti (nama, harga, stok). 2) Untuk atribut variasi spesifik kategori (mis. RAM laptop vs ukuran baju), gunakan strategi subtype atau kolom semi-terstruktur khusus bila RDBMS mendukung.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Toko elektronik memakai EAV untuk 50.000 produk dengan 20 atribut per produk (total 1.000.000 baris EAV). Mengambil 5 atribut sekaligus untuk 1 laporan butuh 5 kali JOIN ke tabel EAV yang sama. Latihan: Mengapa validasi tipe data angka (mis. <code>berat >= 0</code>) sulit ditegakkan di tabel EAV murni? Jawaban: Karena semua nilai atribut lain tipe dicampur ke dalam satu kolom nilai bertipe teks.</p>
<h4>Batas Cakupan</h4>
<p>Di luar cakupan: indeks GIN pada JSONB PostgreSQL (Buku 03).</p>
<h4>Keterkaitan</h4>
<p>Menegaskan pentingnya skema relasional terstruktur (Bab 1) dibanding skema serba-generik.</p>
<h4>Kesalahan umum</h4>
<p>Mendesain semua aplikasi memakai tabel EAV dengan alasan "agar tak perlu mengubah skema lagi nanti".</p>
<p><strong>Sumber:</strong> Kleppmann (2017), DDIA, Bab 2-3 (Data Models; Storage and Retrieval).</p>
</details>
<details>
<summary><h3>D. Desain Tabel Audit Log dan Riwayat Perubahan</h3></summary>
<p><strong>Catatan:</strong> Mencatat jejak siapa mengubah apa dan kapan tanpa merusak struktur tabel utama.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu merancang tabel audit yang aman, ringkas, dan tidak memblokir tabel utama.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Tabel audit (<code>audit_logs</code>) bersifat <em>append-only</em> (hanya tambah, tak pernah diubah/dihapus).</li>
<li>Simpan identitas tabel, ID baris target, jenis aksi (INSERT/UPDATE/DELETE), ID pelaku, waktu, dan nilai lama/baru.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Pemisahan siklus hidup: tabel audit tumbuh sangat cepat hingga harus dipisahkan dari tabel operasional inti.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Tentukan tabel mana yang wajib diaudit (mis. perubahan hak akses, rekening, harga). 2) Simpan perubahan minimal (delta atau snapshot JSON ringkas) beserta aktor dan stempel waktu UTC.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Tabel <code>Produk</code> berisi 50.000 baris dan mengalami rata-rata 2.000 perubahan harga per bulan. Dalam 1 tahun, tabel <code>audit_logs</code> tumbuh menjadi <code>24.000</code> baris tanpa menambah 1 kolom pun ke tabel <code>Produk</code>. Latihan: Mengapa tabel audit log tak boleh mengizinkan operasi <code>UPDATE</code> atau <code>DELETE</code> oleh pengguna aplikasi biasa? Jawaban: Untuk menjaga keutuhan bukti jejak audit (immutability).</p>
<h4>Batas Cakupan</h4>
<p>Di luar cakupan: implementasi trigger audit SQL (Buku 06) maupun partisi waktu (Buku 10-12).</p>
<h4>Keterkaitan</h4>
<p>Berkaitan dengan konsep data temporal pada Bab 18.</p>
<h4>Kesalahan umum</h4>
<p>Mencampur riwayat perubahan ke dalam tabel master sama hingga kunci unik bertabrakan.</p>
<p><strong>Sumber:</strong> Kleppmann (2017), DDIA, Bab 2-3 (Data Models; Storage and Retrieval).</p>
</details>
<details>
<summary><h3>E. Penggunaan Tabel Lookup (Referensi) vs ENUM Database</h3></summary>
<p><strong>Catatan:</strong> Bandingkan daftar nilai tetap memakai tabel relasional tersendiri vs tipe ENUM.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu memilih antara tabel lookup ber-FK dan tipe ENUM sesuai frekuensi perubahan opsi.</p>
<h4>Poin bahasan</h4>
<ul>
<li><strong>Tabel Lookup</strong>: daftar status/kategori disimpan di tabel kecil (mis. <code>StatusPesanan</code>) dengan FK; mudah ditambah/diubah/dinonaktifkan lewat DML biasa dan bisa menyimpan deskripsi.</li>
<li><strong>ENUM / CHECK</strong>: ringkas untuk nilai yang hampir mustahil berubah (mis. jenis kelamin biologis, mata uang utama, atau arah debit/kredit).</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Aturan praktis: jika daftar pilihan bisa ditambah oleh admin bisnis atau butuh label tampilan terpisah, wajib pakai <strong>Tabel Lookup</strong>.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Daftar nilai kategorikal di skema. 2) Pisahkan mana yang adalah konstanta logika aplikasi (pakai <code>CHECK</code>/ENUM) dan mana yang adalah data referensi bisnis (pakai Tabel Lookup).</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Daftar metode pengiriman ekspedisi (JNE, SiCepat, Anteraja, dll.) terus bertambah; memakai Tabel Lookup <code>Kurir(kode PK, nama, aktif)</code> memungkinkan penambahan kurir baru dalam 1 baris tanpa mengubah struktur tabel <code>Pesanan</code>. Latihan: Untuk kolom jenis mutasi akuntansi yang nilainya mutlak hanya <code>DEBIT</code> dan <code>KREDIT</code>, opsi mana yang lebih ringkas? Jawaban: Constraint <code>CHECK</code> atau ENUM.</p>
<h4>Batas Cakupan</h4>
<p>Di luar cakupan: sintaks <code>ALTER TYPE</code> (Buku 02).</p>
<h4>Keterkaitan</h4>
<p>Terapkan konsep integritas referensial (Bab 4) di tabel referensi kecil.</p>
<h4>Kesalahan umum</h4>
<p>Menaruh daftar kategori produk yang sering berubah ke dalam tipe ENUM kaku.</p>
<p><strong>Sumber:</strong> PostgreSQL Docs (current), Bab 5.5 & 5.11 (Constraints & Schemas), https://www.postgresql.org/docs/current/ddl-schemas.html.</p>
</details>
</details>
<details>
<summary><h2>Bab 18: Pemodelan Data Temporal, Soft Delete, dan Multi-Tenancy</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas tiga kebutuhan arsitektur aplikasi modern yang langsung memengaruhi kunci unik dan foreign key.</p>
<details>
<summary><h3>A. Pemodelan Data Temporal: Valid Time vs Transaction Time</h3></summary>
<p><strong>Catatan:</strong> Menyimpan riwayat nilai pada rentang tanggal tertentu (mis. riwayat gaji atau tarif pajak).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu merancang tabel riwayat berbasis rentang <code>(berlaku_mulai, berlaku_selesai)</code> tanpa tumpang tindih.</p>
<h4>Poin bahasan</h4>
<ul>
<li><em>Valid time</em>: kapan suatu fakta berlaku di dunia nyata (mis. kontrak tarif berlaku 1 Jan - 31 Mar).</li>
<li><em>Transaction time</em>: kapan fakta itu dicatat ke dalam basis data.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Aturan kunci temporal: kunci unik tak lagi <code>(id_produk)</code> saja, melainkan harus memastikan rentang waktu untuk <code>id_produk</code> sama tidak saling bertumpuk (non-overlapping).</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Pisahkan riwayat ke tabel anak (mis. <code>RiwayatTarif</code>). 2) Simpan <code>berlaku_dari</code> dan <code>berlaku_sampai</code> (NULL berarti masih aktif). 3) Cegah dua rentang aktif bertumpuk untuk entitas yang sama.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Tarif PPN berubah dari 11% (berlaku 2022-04-01 s.d. 2024-12-31) menjadi tarif baru mulai 2025-01-01. Tabel <code>RiwayatTarif(id, kode_pajak, persen, berlaku_dari, berlaku_sampai)</code> menyimpan 2 baris historis tanpa menimpa tarif lama, hingga audit faktur tahun 2023 tetap membaca 11%. Latihan: Jika ada 50 produk tiap mengalami 4 kali perubahan harga dalam setahun, berapa baris riwayat di tabel <code>RiwayatHarga</code>? Jawaban: <code>50 x 4 = 200</code> baris.</p>
<h4>Batas Cakupan</h4>
<p>Di luar cakupan: operator range PostgreSQL secara sintaks (Buku 02).</p>
<h4>Keterkaitan</h4>
<p>Lengkapi penanganan snapshot harga transaksi dari Bab 11E.</p>
<h4>Kesalahan umum</h4>
<p>Menimpa langsung kolom <code>tarif</code> di tabel master hingga perhitungan ulang faktur lama menjadi salah.</p>
<p><strong>Sumber:</strong> Elmasri & Navathe (2016), Fundamentals of Database Systems, Bab 26 (Enhanced Data Models: Temporal Databases).</p>
</details>
<details>
<summary><h3>B. Soft Delete (deleted_at) vs Hard Delete dan Jebakan Unique Key</h3></summary>
<p><strong>Catatan:</strong> Menangani penghapusan logis tanpa merusak keunikan email/kode atau integritas FK.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu mengatasi konflik constraint <code>UNIQUE</code> saat baris yang di-soft-delete dibuat ulang.</p>
<h4>Poin bahasan</h4>
<ul>
<li><em>Soft delete</em> menandai baris tidak aktif memakai kolom <code>deleted_at TIMESTAMP NULL</code> alih-alih menghapus fisik.</li>
<li>Jebakan klasik: jika <code>email</code> diberi <code>UNIQUE(email)</code> biasa, pengguna yang menghapus akun tidak bisa mendaftar ulang dengan email yang sama!</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Solusi elegan: gunakan <strong>Partial Unique Index</strong> (<code>WHERE deleted_at IS NULL</code>) atau pindahkan data yang dihapus ke tabel arsip terpisah (<code>deleted_users</code>).</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Evaluasi apakah entitas benar-benar butuh soft delete atau cukup status <code>aktif/arsip</code>. 2) Lindungi kolom unik hanya untuk baris aktif (<code>deleted_at IS NULL</code>). 3) Perhatikan bahwa FK tetap menunjuk ke baris yang sudah di-soft-delete.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Pada tabel <code>Pengguna</code> berisi 10.000 akun, 500 akun telah di-soft-delete. Dengan aturan unik parsial <code>WHERE deleted_at IS NULL</code>, keunikan hanya ditegakkan pada 9.500 akun aktif, hingga 500 alamat email lama tetap bisa didaftarkan kembali jika diperlukan tanpa bentrok. Latihan: Apa dampak buruk soft delete atas tabel anak bila tidak ditangani? Jawaban: Baris anak tetap hidup seolah induknya masih aktif bila kueri lupa menyaring <code>deleted_at IS NULL</code>.</p>
<h4>Batas Cakupan</h4>
<p>Di luar cakupan: kebijakan privasi penghapusan data permanen (UU PDP).</p>
<h4>Keterkaitan</h4>
<p>Berkaitan erat dengan pemilihan aksi referensial <code>RESTRICT</code> pada Bab 4B.</p>
<h4>Kesalahan umum</h4>
<p>Memakai <code>deleted_at</code> pada semua tabel tanpa memikirkan dampaknya pada constraint <code>UNIQUE</code> dan kueri pelaporan.</p>
<p><strong>Sumber:</strong> PostgreSQL Docs (current), Bab 5.5 & 5.11 (Constraints & Schemas), https://www.postgresql.org/docs/current/ddl-schemas.html.</p>
</details>
<details>
<summary><h3>C. Pemodelan Multi-Tenancy: Shared Schema dengan tenant_id</h3></summary>
<p><strong>Catatan:</strong> Merancang satu skema bersama untuk melayani ratusan perusahaan/klien secara terisolasi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu merancang PK/FK komposit ber-<code>tenant_id</code> untuk mencegah kebocoran data lintas penyewa.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Dalam pola <em>Shared Database, Shared Schema</em>, mayoritas tabel menambahkan kolom <code>tenant_id NOT NULL</code>.</li>
<li>Agar integritas referensial tetap terisolasi per penyewa, FK antar tabel milik penyewa sebaiknya menyertakan <code>(tenant_id, id_induk)</code>.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Aturan isolasi skema: <code>UNIQUE(tenant_id, kode_sku)</code> memastikan Kode SKU <code>'A01'</code> boleh dipakai di Tenant #1 dan Tenant #2 tanpa saling bertabrakan.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Tambahkan <code>tenant_id</code> ke setiap tabel milik penyewa. 2) Sertakan <code>tenant_id</code> di awal semua constraint <code>UNIQUE</code> bisnis. 3) Gunakan composite FK <code>(tenant_id, ref_id)</code> untuk mencegah baris Tenant A merujuk ke induk milik Tenant B.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Sistem kasir SaaS melayani 500 toko (tenant). Toko #1 dan Toko #2 sama-sama memakai nomor faktur <code>INV-001</code>. Dengan <code>UNIQUE(tenant_id, no_faktur)</code>, keduanya sah; tanpa <code>tenant_id</code> di constraint unik, Toko #2 akan gagal membuat faktur pertama! Latihan: Mengapa FK komposit <code>(tenant_id, id_pelanggan)</code> lebih aman daripada <code>(id_pelanggan)</code> saja? Jawaban: Karena mencegah bug aplikasi menautkan pesanan Toko #1 ke pelanggan milik Toko #2.</p>
<h4>Batas Cakupan</h4>
<p>Di luar cakupan: Row-Level Security atau pemisahan schema/database fisik per tenant secara operasional.</p>
<h4>Keterkaitan</h4>
<p>Terapkan konsep composite key (Bab 3E) untuk keamanan isolasi penyewa.</p>
<h4>Kesalahan umum</h4>
<p>Memasang <code>UNIQUE(email)</code> atau <code>UNIQUE(no_faktur)</code> global tanpa <code>tenant_id</code> pada aplikasi B2B multi-tenant.</p>
<p><strong>Sumber:</strong> PostgreSQL Docs (current), Bab 5.5 & 5.11 (Constraints & Schemas), https://www.postgresql.org/docs/current/ddl-schemas.html.</p>
</details>
<details>
<summary><h3>D. Versi Skema dan Evolusi Skema Tanpa Merusak Data Lama</h3></summary>
<p><strong>Catatan:</strong> Pahami prinsip perubahan struktur tabel saat aplikasi sudah berjalan di produksi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu merencanakan penambahan kolom, pemecahan tabel, dan migrasi bertahap dengan aman.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Perubahan skema yang merusak (mengubah tipe atau menghapus kolom langsung) memutus aplikasi yang sedang berjalan.</li>
<li>Gunakan pola <em>Expand-and-Contract</em>: tambah kolom/tabel baru -> isi ulang data -> alihkan pembacaan -> baru hapus kolom lama.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Tiga fase aman: <code>Expand (tambah struktur baru) -> Migrate (salin & tulis ganda) -> Contract (hapus struktur lama)</code>.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Jangan langsung menghapus atau mengganti nama kolom yang masih dipakai kode aktif. 2) Buat struktur ternormalisasi baru secara paralel. 3) Verifikasi 0 selisih data sebelum fase Contract.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Tabel <code>Pelanggan</code> awalnya menyimpan <code>alamat</code> dalam 1 kolom teks (100.000 baris) dan ingin dinormalisasi menjadi 4 kolom komponen. Melalui Expand-and-Contract, tim menambah 4 kolom baru (nullable dulu), mem-backfill 100.000 baris per batch, mengalihkan kode baca, lalu menonaktifkan kolom lama tanpa downtime. Latihan: Pada fase mana kolom lama yang tidak terpakai baru boleh dihapus? Jawaban: Pada fase terakhir (Contract) setelah semua kode aplikasi berhenti membacanya.</p>
<h4>Batas Cakupan</h4>
<p>Di luar cakupan: alat migrasi DDL spesifik (Buku 02).</p>
<h4>Keterkaitan</h4>
<p>Siapkan teknik refactoring aman untuk mempraktikkan audit normalisasi Bab 20.</p>
<h4>Kesalahan umum</h4>
<p>Menjalankan <code>DROP COLUMN</code> bersamaan dengan rilis kode baru hingga request yang sedang berjalan langsung error.</p>
<p><strong>Sumber:</strong> Kleppmann (2017), DDIA, Bab 4 (Encoding and Evolution).</p>
</details>
<details>
<summary><h3>E. Ringkasan Pertimbangan Desain Skema untuk Aplikasi Modern</h3></summary>
<p><strong>Catatan:</strong> Merangkum keterkaitan antara temporal, soft delete, multi-tenancy, dan normalisasi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menggabungkan pola arsitektur modern tanpa mengorbankan kebersihan 3NF.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Setiap pola ekstra (<code>tenant_id</code>, <code>deleted_at</code>, <code>berlaku_dari</code>) harus diperlakukan sebagai bagian nyata dari kunci dan dependensi fungsional.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Prinsip utama: uji ulang FD dan keunikan tiap menambah kolom arsitektural baru.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Cek apakah <code>tenant_id</code> masuk ke setiap constraint unik. 2) Cek apakah <code>deleted_at</code> butuh partial unique index. 3) Cek apakah tabel riwayat temporal sudah dipisah dari tabel master.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Menambah <code>tenant_id</code> dan <code>deleted_at</code> di tabel <code>Kategori</code> mengubah aturan unik dari <code>UNIQUE(slug)</code> menjadi <code>UNIQUE(tenant_id, slug) WHERE deleted_at IS NULL</code>. Latihan: Jika tabel <code>Kategori</code> punya 3 tenant tiap punya 1 kategori aktif bernama <code>'Promo'</code> dan 2 kategori <code>'Promo'</code> yang sudah di-soft-delete, berapa baris sah yang diizinkan? Jawaban: 9 baris (3 aktif + 6 soft-delete).</p>
<h4>Batas Cakupan</h4>
<p>Di luar cakupan: orkestrasi kontainer atau CI/CD migrasi.</p>
<h4>Keterkaitan</h4>
<p>Siapkan bekal lengkap sebelum masuk ke studi kasus Indonesia di Bab 19.</p>
<h4>Kesalahan umum</h4>
<p>Menambahkan kolom <code>deleted_at</code> dan <code>tenant_id</code> belakangan tanpa meninjau ulang semua constraint unik dan FK.</p>
<p><strong>Sumber:</strong> PostgreSQL Docs (current), Bab 5.5 & 5.11 (Constraints & Schemas), https://www.postgresql.org/docs/current/ddl-schemas.html.</p>
</details>
</details>
<details>
<summary><h2>Bab 19: Studi Kasus Desain Skema Aplikasi dan Data Warehouse di Indonesia</h2></summary>
<p><strong>Catatan:</strong> Bab ini menerapkan teori normalisasi, ERD, surrogate key, dan Star Schema pada skenario bisnis nyata di Indonesia.</p>
<details>
<summary><h3>A. Skema Aplikasi E-Commerce dan Ongkos Kirim Wilayah Indonesia</h3></summary>
<p><strong>Catatan:</strong> Merancang struktur produk, varian, pesanan, dan hierarki wilayah administratif Indonesia (Provinsi hingga Kode Pos).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu memodelkan alamat Indonesia dan varian SKU hingga memenuhi 3NF.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Wilayah Indonesia punya hierarki jelas: <code>Provinsi -> Kabupaten/Kota -> Kecamatan -> Kelurahan/Desa</code>.</li>
<li>Menyimpan 4 tingkat wilayah itu berulang di jutaan baris alamat pengguna tanpa tabel referensi melanggar 3NF (dependensi transitif).</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Skema wilayah 3NF: pisahkan tabel <code>Wilayah</code> (atau 4 tabel berjenjang) dan simpan <code>id_kelurahan</code> + detail jalan + <code>kode_pos</code> di tabel alamat pengguna, lalu snapshot teks alamat di tabel <code>Pesanan</code>.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Pisahkan master <code>Produk</code> dan <code>VarianSKU</code> (warna, ukuran, harga, berat). 2) Gunakan tabel referensi wilayah Indonesia untuk ongkos kirim. 3) Wajib snapshot alamat pengiriman di tabel <code>Pesanan</code>.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Aplikasi punya 500.000 pengguna di ~83.000 kelurahan Indonesia. Tanpa tabel referensi wilayah, nama provinsi dan kota diulang 500.000 kali (rawan salah ketik seperti "Jkt Selatan" vs "Jakarta Selatan"). Dengan tabel referensi <code>Kelurahan -> Kecamatan -> Kota -> Provinsi</code>, pengelompokan laporan pengiriman per kota akurat 100%. Latihan: Mengapa alamat tujuan yang sudah dipilih pada pesanan selesai tetap harus disalin (snapshot) ke tabel <code>Pesanan</code>? Jawaban: Agar jika pengguna mengubah alamat di profilnya bulan depan, riwayat faktur pengiriman lama tidak ikut berubah.</p>
<h4>Batas Cakupan</h4>
<p>Di luar cakupan: integrasi API kurir eksternal atau transaksi pembayaran (Buku 04).</p>
<h4>Keterkaitan</h4>
<p>Terapkan 3NF (Bab 12) dan snapshot transaksi (Bab 11E) pada konteks lokal Indonesia.</p>
<h4>Kesalahan umum</h4>
<p>Membiarkan pengguna mengetik nama kota/provinsi secara bebas tanpa tabel referensi wilayah saat menghitung tarif kirim.</p>
<p><strong>Sumber:</strong> Elmasri & Navathe (2016), Fundamentals of Database Systems, Bab 9 & Bab 14-15 (Pemetaan EER & Normalisasi).</p>
</details>
<details>
<summary><h3>B. Skema Aplikasi HRIS &amp; Penggajian Karyawan (NIK, NPWP, BPJS, PTKP)</h3></summary>
<p><strong>Catatan:</strong> Memodelkan data kepegawaian, komponen gaji tetap vs variabel, dan riwayat jabatan sesuai praktik di Indonesia.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu memisahkan data sensitif/tetap karyawan dari riwayat kontrak dan komponen slip gaji bulanan.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Satu karyawan punya satu identitas dasar (<code>id_karyawan BIGSERIAL</code>, <code>nik_ktp UNIQUE</code>, <code>npwp</code>), namun bisa punya banyak riwayat kontrak/jabatan (temporal 1:N) dan banyak komponen gaji per bulan.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Skema gaji 3NF: <code>Karyawan</code> (master), <code>RiwayatKontrak</code> (temporal), <code>KomponenGaji</code> (master tunjangan/potongan), <code>SlipGaji</code> (header bulanan), dan <code>DetailSlipGaji</code> (M:N <code>SlipGaji</code> dan <code>KomponenGaji</code>).</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Gunakan surrogate key <code>BIGINT</code> sebagai PK agar NIK KTP yang sensitif tidak menyebar ke puluhan tabel anak. 2) Simpan status PTKP pada periode slip gaji sebagai snapshot agar perubahan status tanggungan tahun depan tidak mengubah perhitungan pajak tahun lalu.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Perusahaan dengan 1.200 karyawan membayar 12 bulan/tahun dengan rata-rata 6 komponen per slip gaji (total <code>1.200 x 12 x 6 = 86.400</code> baris <code>DetailSlipGaji</code> per tahun). Memisahkan <code>KomponenGaji</code> menghilangkan pengulangan nama komponen 86.400 kali. Latihan: Mengapa <code>nik_ktp</code> sebaiknya dijadikan alternate key (<code>UNIQUE</code>) dan bukan primary key yang dirujuk tabel <code>DetailSlipGaji</code>? Jawaban: Karena <code>nik_ktp</code> adalah data pribadi sensitif (16 digit teks) yang lebih berisiko bocor dan lebih lebar daripada surrogate <code>BIGINT</code> 8 byte.</p>
<h4>Batas Cakupan</h4>
<p>Di luar cakupan: rumus perhitungan PPh 21 secara hukum perpajakan.</p>
<h4>Keterkaitan</h4>
<p>Menggabungkan materi Surrogate Key (Bab 5), 3NF (Bab 12), dan Data Temporal (Bab 18A).</p>
<h4>Kesalahan umum</h4>
<p>Memakai <code>nik_ktp</code> sebagai PK di semua tabel anak atau hanya menyimpan kolom statis <code>gaji_pokok_1, tunjangan_1..5</code> (melanggar 1NF).</p>
<p><strong>Sumber:</strong> Elmasri & Navathe (2016), Fundamentals of Database Systems, Bab 9 & Bab 14-15 (Pemetaan EER & Normalisasi).</p>
</details>
<details>
<summary><h3>C. Skema Data Warehouse Ritel/UMKM Nasional (Star Schema Penjualan)</h3></summary>
<p><strong>Catatan:</strong> Merancang skema bintang analitik untuk jaringan toko ritel dengan cabang di berbagai daerah.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menyusun <code>FactPenjualanHarian</code> beserta 4 tabel dimensi untuk kebutuhan BI ritel.</p>
<h4>Poin bahasan</h4>
<ul>
<li><strong>Grain</strong>: 1 baris pada <code>FactPenjualan</code> = 1 item barang pada 1 struk kasir.</li>
<li><strong>Dimensi</strong>: <code>DimWaktu</code> (tanggal, hari, minggu, bulan, kuartal, tahun, libur_nasional), <code>DimProduk</code>, <code>DimCabang</code> (kode_cabang, kota, provinsi, regional), dan <code>DimPembayaran</code> (tunai, QRIS, kartu).</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Fakta numerik: <code>qty_terjual</code>, <code>harga_jual_kotor</code>, <code>diskon_nominal</code>, dan <code>omzet_bersih</code>.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Tarik data dari tabel OLTP 3NF ke dimensi datar (Star Schema). 2) Lengkapi <code>DimWaktu</code> dengan atribut kalender lokal (mis. penanda akhir pekan dan hari libur nasional Indonesia) agar analisis musiman langsung siap pakai.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Jaringan minimarket punya 200 cabang dan 15.000 SKU, mencatat 500.000 baris item struk per hari (<code>15.000.000</code> baris/bulan). Dengan Star Schema, kueri total omzet QRIS per provinsi saat bulan Ramadan cukup me-JOIN <code>FactPenjualan</code> ke <code>DimCabang</code>, <code>DimWaktu</code>, dan <code>DimPembayaran</code> (3 JOIN saja). Latihan: Di tabel mana atribut <code>provinsi</code> cabang dan penanda <code>libur_nasional</code> harus disimpan? Jawaban: Masing-masing di tabel dimensi datar <code>DimCabang</code> dan <code>DimWaktu</code>, bukan di <code>FactPenjualan</code>.</p>
<h4>Batas Cakupan</h4>
<p>Di luar cakupan: pipeline penarikan ETL (Buku 13-17).</p>
<h4>Keterkaitan</h4>
<p>Terapkan Star Schema Kimball dari Bab 16D secara konkret.</p>
<h4>Kesalahan umum</h4>
<p>Menaruh nama provinsi dan nama metode pembayaran berupa teks panjang langsung di 15 juta baris tabel fakta.</p>
<p><strong>Sumber:</strong> Kimball & Ross (2013), The Data Warehouse Toolkit, Bab 1-2 (Dimensional Modeling & Star Schema).</p>
</details>
<details>
<summary><h3>D. Skema Aplikasi Klinik/Faskes: Pasien, Kunjungan, Diagnosis, dan Resep</h3></summary>
<p><strong>Catatan:</strong> Merancang skema rekam medis dasar yang menjaga hubungan M:N antara kunjungan, kode diagnosis, dan obat.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu memetakan kunjungan pasien menjadi tabel ternormalisasi tanpa kolom berulang.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Satu kunjungan bisa punya lebih dari satu diagnosis (kode ICD-10) dan lebih dari satu item resep obat.</li>
<li>Kesalahan tersering di klinik kecil adalah membuat kolom <code>diagnosa_1, diagnosa_2, obat_1, obat_2, obat_3</code> (melanggar 1NF).</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Skema 3NF: <code>Pasien</code>, <code>Dokter</code>, <code>Kunjungan(id, id_pasien, id_dokter, waktu_kunjung)</code>, <code>KunjunganDiagnosis(id_kunjungan, kode_icd10, urutan)</code>, dan <code>ResepItem(id_kunjungan, id_obat, dosis, qty)</code>.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Ganti kolom bernomor dengan tabel jembatan M:N. 2) Gunakan tabel referensi standar <code>MasterICD10</code> dan <code>MasterObat</code> agar penulisan seragam.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Jika 1 klinik melayani 100 pasien/hari dengan rata-rata 1,5 diagnosis dan 3 obat per kunjungan, maka dalam 30 hari ada <code>3.000</code> baris kunjungan, <code>4.500</code> baris diagnosis, dan <code>9.000</code> baris item resep tanpa 1 sel NULL pun akibat batas kolom statis. Latihan: Jika dokter meresepkan 7 jenis obat sekaligus untuk satu pasien lansia, apakah skema 3NF ini perlu diubah strukturnya? Jawaban: Tidak, cukup menyisipkan 7 baris di <code>ResepItem</code>.</p>
<h4>Batas Cakupan</h4>
<p>Di luar cakupan: regulasi enkripsi atau standar pertukaran data kesehatan SatuSehat.</p>
<h4>Keterkaitan</h4>
<p>Menghilangkan repeating group (Bab 10B) dan menerapkan tabel jembatan M:N (Bab 7D).</p>
<h4>Kesalahan umum</h4>
<p>Membatasi jumlah obat atau diagnosis per kunjungan dengan membuat kolom tetap bernomor urut.</p>
<p><strong>Sumber:</strong> Elmasri & Navathe (2016), Fundamentals of Database Systems, Bab 9 & Bab 14-15 (Pemetaan EER & Normalisasi).</p>
</details>
<details>
<summary><h3>E. Ringkasan Pola Penyesuaian Desain Skema untuk Konteks Lokal</h3></summary>
<p><strong>Catatan:</strong> Menarik pelajaran lintas studi kasus aplikasi di Indonesia agar siap direplikasi pada proyek nyata.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu mengidentifikasi elemen desain berulang yang khas pada sistem informasi Indonesia.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Pisahkan data sensitif berstandar nasional (NIK KTP, NPWP) sebagai alternate key <code>UNIQUE</code>, bukan PK berelasi.</li>
<li>Gunakan tabel referensi berjenjang untuk kode wilayah administratif Indonesia serta snapshot nilai utama (alamat, PTKP, harga) pada dokumen transaksi.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Empat pilar desain lokal: <code>Surrogate PK (BIGINT/UUIDv7) + Alternate Key Nasional + Referensi Wilayah 3NF + Snapshot Transaksi</code>.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Audit setiap kolom identitas warga sebelum menjadikannya PK. 2) Pastikan kolom uang memakai presisi desimal pasti (<code>NUMERIC</code>). 3) Pisahkan skema OLTP 3NF dari Star Schema OLAP.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Dari 4 studi kasus Indonesia (e-commerce, HRIS, ritel OLAP, klinik), seluruhnya (4/4 atau 100%) butuh pemisahan master referensi 3NF dan 3 dari 4 skema OLTP butuh mekanisme snapshot historis pada dokumen transaksi. Latihan: Tipe data apa yang wajib dipakai untuk nominal Rupiah dan tarif pajak agar bebas galat pembulatan biner? Jawaban: Tipe desimal pasti (<code>NUMERIC/DECIMAL</code>).</p>
<h4>Batas Cakupan</h4>
<p>Di luar cakupan: sintaks kueri laporan (Buku 01).</p>
<h4>Keterkaitan</h4>
<p>Menjadi rangkuman praktis sebelum bab penutup Audit Desain Skema (Bab 20).</p>
<h4>Kesalahan umum</h4>
<p>Menggunakan kode wilayah atau nomor identitas pribadi mentah sebagai primary key di semua tabel turunan.</p>
<p><strong>Sumber:</strong> Kleppmann (2017), DDIA, Bab 2-3 (Data Models; Storage and Retrieval).</p>
</details>
</details>
<details>
<summary><h2>Bab 20: Audit Desain Skema, Refactoring Normalisasi, dan Daftar Periksa Siap Produksi</h2></summary>
<p><strong>Catatan:</strong> Bab penutup ini merangkum prosedur peninjauan skema sebelum migrasi dijalankan serta langkah refactoring tabel warisan.</p>
<details>
<summary><h3>A. Audit Skema dari Katalog Sistem Basis Data</h3></summary>
<p><strong>Catatan:</strong> Memanfaatkan metadata RDBMS untuk mendeteksi tabel tanpa primary key, tanpa FK, atau bertipe longgar.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menginventarisasi potensi cacat skema secara objektif dari daftar tabel dan kolom.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Periksa lima bendera merah (red flag) struktural: (1) tabel tanpa PK, (2) kolom FK tanpa constraint <code>REFERENCES</code>, (3) kolom bernomor <code>_1, _2, _3</code>, (4) tabel dengan banyak kolom > 50% NULL, dan (5) kolom uang bertipe <code>FLOAT</code>.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Skor kesehatan skema awal: <code>persen_lulus = (tabel_bebas_red_flag / total_tabel) x 100%</code>.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Ekspor daftar semua tabel, kolom, PK, FK, dan constraint unik. 2) Tandai setiap tabel yang memicu minimal satu dari lima red flag di atas. 3) Urutkan perbaikan berdasar risiko bisnis.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Audit atas sistem warisan berisi 40 tabel menemukan: 2 tabel tanpa PK, 5 kolom <code>_1/_2</code>, dan 8 tabel tanpa constraint FK (beberapa tabel bertumpuk hingga total 12 tabel bermasalah). Kesehatan awal = <code>(40 - 12) / 40 = 70%</code>. Latihan: Jika ada 3 tabel baru dibuat tanpa PK dan 1 tabel lama diperbaiki, berapa jumlah tabel tanpa PK sekarang? Jawaban: <code>2 + 3 - 1 = 4</code> tabel.</p>
<h4>Batas Cakupan</h4>
<p>Di luar cakupan: sintaks query <code>information_schema</code> secara mendalam (Buku 01).</p>
<h4>Keterkaitan</h4>
<p>Mengubah semua teori Bab 1-19 menjadi langkah pemeriksaan konkret.</p>
<h4>Kesalahan umum</h4>
<p>Hanya mengaudit skema lewat wawancara lisan tim tanpa memeriksa definisi tabel yang benar-benar ada di basis data.</p>
<p><strong>Sumber:</strong> PostgreSQL Docs (current), Bab 5.5 & 5.11 (Constraints & Schemas), https://www.postgresql.org/docs/current/ddl-schemas.html.</p>
</details>
<details>
<summary><h3>B. Langkah Aman Refactoring Tabel Warisan yang Melanggar 1NF-3NF</h3></summary>
<p><strong>Catatan:</strong> Memperbaiki tabel produksi yang sudah terlanjur terisi jutaan baris tanpa menghentikan layanan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menyusun rencana migrasi bertahap dari tabel bermasalah menuju struktur 3NF.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Jangan mengubah tabel aktif langsung dalam satu langkah bila aplikasi masih membacanya.</li>
<li>Gunakan tabel referensi baru, isi data uniknya, tambahkan kolom FK nullable dulu, verifikasi tiada nilai yatim, baru aktifkan constraint FK dan hapus kolom teks redundan.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Urutan aman 5 langkah: <code>Buat Tabel Master -> Backfill Data Unik -> Tambah Kolom FK -> Sinkron & Validasi 100% -> Hapus Kolom Redundan</code>.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Pastikan data unik di kolom teks lama sudah dibersihkan (trim/lowercase) sebelum mengisi tabel master baru. 2) Lakukan backfill per batch kecil agar tidak mengunci tabel lama. 3) Uji integritas referensial sebelum memasang <code>NOT NULL</code>.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Tabel <code>Karyawan</code> (100.000 baris) masih menyimpan kolom teks <code>nama_divisi</code> secara redundan (melanggar 3NF). Setelah pembersihan spasi ganda, ditemukan hanya 12 nama divisi unik. Tim membuat tabel <code>Divisi</code> (12 baris), mengisi <code>id_divisi</code> pada 100.000 baris dalam 20 batch x 5.000 baris, memverifikasi 0 baris NULL, lalu menghapus kolom teks lama. Latihan: Mengapa pembersihan nilai teks (mis. 'IT' vs 'IT ') wajib dilakukan sebelum memindahkannya ke tabel master <code>Divisi</code>? Jawaban: Agar tidak tercipta dua baris master lain untuk divisi yang sama.</p>
<h4>Batas Cakupan</h4>
<p>Di luar cakupan: teknik locking transaksi batch secara detail (Buku 04).</p>
<h4>Keterkaitan</h4>
<p>Terapkan pola Expand-and-Contract (Bab 18D) khusus untuk perbaikan normalisasi.</p>
<h4>Kesalahan umum</h4>
<p>Langsung melakukan perintah pengubahan struktur berat pada semua tabel saat jam kerja sibuk.</p>
<p><strong>Sumber:</strong> Kleppmann (2017), DDIA, Bab 4 (Encoding and Evolution).</p>
</details>
<details>
<summary><h3>C. Menguji Kualitas Skema dengan Skenario Anomali dan Kueri Inti</h3></summary>
<p><strong>Catatan:</strong> Memvalidasi bahwa skema baru tidak hanya rapi di diagram, tetapi juga menjawab kebutuhan fitur aplikasi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menjalankan uji skenario tiga anomali dan kelengkapan jalur akses sebelum merilis skema.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Setiap rancangan ERD/logis wajib melewati dua uji: (1) uji 3 anomali (bisakah entitas induk dibuat sebelum anak? diubah di 1 tempat? aman saat anak dihapus?), dan (2) uji pemenuhan kebutuhan laporan utama.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Target kelulusan: 0 anomali insert/update/delete pada entitas utama dan 100% pertanyaan bisnis utama bisa dijawab tanpa parsing teks manual.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Ambil 5-10 fitur aplikasi terpenting. 2) Petakan tabel mana saja yang terlibat untuk tiap fitur. 3) Jalankan uji simulasi baris untuk memastikan tiada duplikasi atau data yatim.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Dari 8 fitur utama aplikasi HRIS, seluruhnya bisa dipenuhi oleh 12 tabel 3NF; saat diuji penghapusan 1 baris <code>DetailSlipGaji</code>, 0 data master <code>KomponenGaji</code> ikut hilang (lulus uji deletion anomaly). Latihan: Jika fitur pencarian produk per kategori masih memaksa aplikasi memotong string dipisah koma, syarat normalisasi mana yang gagal? Jawaban: 1NF.</p>
<h4>Batas Cakupan</h4>
<p>Di luar cakupan: pengujian beban konkurensi paralel (Buku 04).</p>
<h4>Keterkaitan</h4>
<p>Menguji kembali semua materi Bab 2 dan Bab 10-12.</p>
<h4>Kesalahan umum</h4>
<p>Menyetujui desain ERD hanya berdasar tampilan diagramnya tanpa pernah mensimulasikan skenario data nyata.</p>
<p><strong>Sumber:</strong> Elmasri & Navathe (2016), Fundamentals of Database Systems, Bab 9 & Bab 14-15 (Pemetaan EER & Normalisasi).</p>
</details>
<details>
<summary><h3>D. Daftar Periksa (Checklist) Review Desain Database Tim</h3></summary>
<p><strong>Catatan:</strong> Standar persetujuan desain skema saat code review atau design review antar-pengembang.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu memakai daftar periksa objektif sebelum menyetujui pembuatan tabel baru.</p>
<h4>Poin bahasan</h4>
<ul>
<li>1) Setiap tabel punya PK stabil dan ringkas (<code>BIGINT</code>/<code>UUIDv7</code>/natural stabil).</li>
<li>2) Setiap alternate key bisnis punya constraint <code>UNIQUE</code> (plus <code>tenant_id</code> atau partial index bila perlu).</li>
<li>3) Setiap hubungan antar tabel dilindungi <code>FOREIGN KEY</code> dengan aksi <code>RESTRICT/SET NULL/CASCADE</code> yang sadar risiko.</li>
<li>4) Tidak ada repeating group (1NF), dependensi parsial (2NF), atau dependensi transitif (3NF/BCNF) kecuali denormalisasi terdokumentasi.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Standar kelulusan review: 100% poin wajib terpenuhi dan setiap pengecualian denormalisasi tercatat alasannya.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Sertakan diagram ERD dan daftar aturan FD singkat pada dokumen usulan skema. 2) Periksa bertahap butir checklist saat review. 3) Tolak tabel tanpa PK atau FK tanpa alasan kuat.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Pada review 6 tabel baru untuk modul gudang, ditemukan 1 tabel lupa memberi <code>UNIQUE</code> pada <code>kode_rak</code> dan 1 tabel memakai <code>ON DELETE CASCADE</code> ke tabel riwayat stok (kepatuhan awal 4/6 = 66,7%). Setelah diperbaiki, kepatuhan menjadi 6/6 = 100%. Latihan: Dokumen apa yang sebaiknya dilampirkan saat mengajukan desain tabel baru agar mudah direview rekan setim? Jawaban: Diagram ERD (Crow's Foot) beserta penjelasan kunci, kardinalitas, dan alasan jika ada denormalisasi.</p>
<h4>Batas Cakupan</h4>
<p>Di luar cakupan: tata cara penamaan objek SQL spesifik (Buku 02).</p>
<h4>Keterkaitan</h4>
<p>Merangkum semua kaidah terbaik dari Bab 1 sampai Bab 19.</p>
<h4>Kesalahan umum</h4>
<p>Meloloskan desain tabel baru yang dibuat otomatis oleh ORM tanpa meninjau tipe kunci, aksi delete, dan constraint unik.</p>
<p><strong>Sumber:</strong> Silberschatz et al. (2020), Database System Concepts, Bab 7 & Bab 11 (Data Analytics / Warehouse).</p>
</details>
<details>
<summary><h3>E. Penutup dan Transisi Menuju View, Trigger, dan Stored Procedure (Buku 06)</h3></summary>
<p><strong>Catatan:</strong> Menempatkan penguasaan desain database dan normalisasi dalam peta besar rumpun Basis Data Relasional dan SQL.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu merangkum fondasi desain skema yang telah dikuasai dan bersiap menuju objek pemrograman dalam RDBMS.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Buku 05 menuntaskan fondasi desain database: model relasional, anomali, kunci, FK, surrogate key, ERD/EER, FD, 1NF hingga 3NF/BCNF, pengenalan 4NF/5NF, denormalisasi/Star Schema, pola skema modern, dan studi kasus Indonesia.</li>
<li>Langkah lanjut pada rumpun ini adalah membungkus kueri kompleks, validasi lanjutan, dan otomatisasi di sisi basis data melalui View, Trigger, dan Stored Procedure (Buku 06).</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Prinsip sambungan: skema 3NF yang bersih sangat memudahkan pembuatan <em>View</em> pelaporan dan menjaga <em>Trigger</em> tetap sederhana serta bebas efek samping tak terduga.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Terapkan checklist Bab 20D pada proyek saat ini. 2) Lanjutkan ke Buku 06 untuk mempelajari cara menyederhanakan akses skema ternormalisasi melalui View (termasuk Materialized View untuk denormalisasi baca) dan Trigger.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Setelah semua 20 bab dan 101 subbab dikuasai, pembaca bisa memetakan ERD ke tabel 3NF, membuktikan lossless-join dengan Chase test, serta merancang Star Schema ritel Indonesia. Latihan: Topik apa yang sengaja dikecualikan dari Buku 05 dan menjadi fokus Buku 01 serta Buku 06? Jawaban: Sintaks dasar SQL query (Buku 01) serta View, Trigger, dan Stored Procedure (Buku 06).</p>
<h4>Batas Cakupan</h4>
<p>Di luar cakupan: materi lanjutan Buku 06 (view, trigger, stored procedure) maupun Buku 07-12 (Basis Data NoSQL).</p>
<h4>Keterkaitan</h4>
<p>Hubungkan akhir Buku 05 dengan awal Buku 06 dalam rumpun Basis Data Relasional dan SQL.</p>
<h4>Kesalahan umum</h4>
<p>Menulis trigger kompleks untuk menambal data kotor yang sebenarnya cukup dicegah dengan memperbaiki desain normalisasi 3NF dan constraint FK.</p>
<p><strong>Sumber:</strong> Silberschatz et al. (2020), Database System Concepts, Bab 7 & Bab 11 (Data Analytics / Warehouse).</p>
</details>
</details>
