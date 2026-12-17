<h1>Trigger, View, dan Stored Procedure</h1>

<h2>Daftar Bab Buku 06</h2>

<p><strong>Batas Cakupan:</strong> Trigger (BEFORE/AFTER); view (simple, materialized); stored procedure; function; aplikasi (aplikasi enterprise, audit log); aplikasi di industri (Oracle, PostgreSQL). TIDAK membahas DDL dasar (dibahas di Buku 02)</p>

<details>
<summary><h2>Bab 1: Pengantar Logika di Sisi Basis Data: View, Trigger, Function, dan Procedure</h2></summary>
<p><strong>Catatan:</strong> Bab ini memetakan peran objek terprogram di dalam RDBMS serta batas kapan logika ditaruh di basis data vs aplikasi.</p>
  <details>
  <summary><h3>A. Peta Empat Objek Terprogram: View, Trigger, Function, dan Procedure</h3></summary>
  <p><strong>Catatan:</strong> Memahami perbedaan fungsi dan pemicu dari keempat objek utama dalam buku ini.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu membedakan tujuan View, Trigger, Function, dan Stored Procedure secara tepat.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li><strong>View</strong>: kueri <code>SELECT</code> tersimpan sebagai tabel virtual (atau fisik pada Materialized View).</li>
    <li><strong>Trigger</strong>: blok kode otomatis yang dipanggil oleh event DML (<code>INSERT/UPDATE/DELETE</code>).</li>
    <li><strong>Function</strong>: subprogram yang mengembalikan nilai dan bisa dipanggil di dalam kueri SQL.</li>
    <li><strong>Stored Procedure</strong>: subprogram yang dipanggil via <code>CALL</code> untuk menjalankan alur kerja dan kontrol transaksi.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Aturan pemetaan cepat: <code>Baca terabstraksi -> View</code>; <code>Reaksi otomatis event tabel -> Trigger</code>; <code>Kalkulasi dalam SQL -> Function</code>; <code>Batch/transaksi server-side -> Procedure</code>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Identifikasi apakah kebutuhan berupa pembacaan data, reaksi otomatis mutasi, atau eksekusi proses bisnis. 2) Pilih satu dari empat objek sesuai kontrak panggilannya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Tim butuh menyembunyikan kolom gaji saat HR junior membaca tabel pegawai (View), mencatat otomatis setiap perubahan gaji ke tabel audit (Trigger), menghitung PPh bulanan per baris (Function), dan menutup buku akhir bulan dengan commit per batch (Procedure). Latihan: Objek mana yang langsung berjalan otomatis tanpa dipanggil aplikasi ketika baris tabel diubah? Jawaban: Trigger.</p>
  <h4>Batas Cakupan</h4>
  <p>Di luar cakupan: sintaks DDL dasar pembuatan tabel (Buku 02) dan kueri SQL dasar (Buku 01).</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi peta jalan untuk pendalaman View (Bab 2-4), Function/Procedure (Bab 5-9), dan Trigger (Bab 10-14).</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai Trigger untuk pekerjaan laporan atau memaksakan Function untuk tugas yang membutuhkan <code>COMMIT</code> internal.</p>
  <p><strong>Sumber:</strong> Silberschatz et al. (2020), Database System Concepts ed. ke-7, Bab 4.2 (Views) & Bab 5.2-5.3 (Functions, Procedures, Triggers).</p>
  </details>
  <details>
  <summary><h3>B. Logika di Database Server vs Logika di Lapisan Aplikasi</h3></summary>
  <p><strong>Catatan:</strong> Menimbang trade-off arsitektural sebelum memindahkan logika bisnis ke PL/pgSQL atau PL/SQL.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu menilai keuntungan latensi jaringan vs keterbatasan skalabilitas CPU saat menaruh kode di DB.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Keunggulan di DB: mengurangi perjalanan bolak-balik jaringan (round-trip) saat memproses ribuan baris dan menjaga aturan konsisten lintas banyak aplikasi.</li>
    <li>Kelemahan di DB: lebih sulit di-scale secara horizontal dibanding server aplikasi stateless dan lebih sulit diuji unit bila terlalu kompleks.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Hemat round-trip: jika proses butuh 100 kueri berurutan dengan latensi jaringan 1 ms/kueri, panggilan dari aplikasi memakan 100 ms jaringan; dalam 1 Stored Procedure, latensi jaringan turun menjadi 1 ms (hemat 99%).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Taruh validasi/agregasi berat yang dekat data atau wajib seragam lintas banyak klien di DB. 2) Simpan alur orkestrasi HTTP/API eksternal dan logika UI di server aplikasi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Proses tutup buku memindahkan 50.000 baris antar tabel. Dari aplikasi, jika dilakukan per 500 baris (100 kali bolak-balik x 2 ms jaringan) memakan 200 ms jaringan murni; dengan 1 pemanggilan <code>CALL tutup_buku()</code>, jaringan hanya 2 ms. Latihan: Mengapa panggilan API eksternal (mis. kirim email atau HTTP webhook) tidak boleh dijalankan di dalam Trigger atau Stored Procedure? Jawaban: Karena membuat transaksi DB menahan kunci terlalu lama dan tidak bisa di-rollback jika DB batal.</p>
  <h4>Batas Cakupan</h4>
  <p>Di luar cakupan: arsitektur microservices dan pesan asinkron (Buku 17).</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi pedoman desain sebelum menulis prosedur bisnis pada Bab 9 dan Bab 17.</p>
  <h4>Kesalahan umum</h4>
  <p>Menaruh seluruh logika bisnis aplikasi web di Stored Procedure sehingga CPU server basis data menjadi bottleneck tunggal.</p>
  <p><strong>Sumber:</strong> Oracle Database PL/SQL Language Reference (21c/23ai), Bab 1 & Bab 8-9 (PL/SQL Subprograms & Triggers).</p>
  </details>
  <details>
  <summary><h3>C. Perbandingan Filosofi Implementasi: PostgreSQL vs Oracle Database</h3></summary>
  <p><strong>Catatan:</strong> Mengenal perbedaan arsitektur dan konvensi dua platform enterprise utama dalam buku ini.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu memetakan perbedaan cara kerja Trigger dan Stored Procedure antara PostgreSQL dan Oracle.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Di PostgreSQL, trigger wajib memanggil sebuah <em>trigger function</em> terpisah (<code>RETURNS TRIGGER</code>), sedangkan di Oracle isi trigger ditulis langsung di blok <code>CREATE TRIGGER</code>.</li>
    <li>Oracle memisahkan Function dan Procedure sejak lama dengan dukungan Package (<code>CREATE PACKAGE</code>), sedangkan PostgreSQL baru menambahkan <code>CREATE PROCEDURE</code> terpisah sejak versi 11.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Perbedaan sintaks inti: PostgreSQL memakai <code>$$ ... $$ LANGUAGE plpgsql</code>; Oracle memakai blok PL/SQL <code>BEGIN ... END; /</code>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Kenali mesin target sebelum menulis skrip. 2) Gunakan konvensi blok dan penanganan eksepsi sesuai vendor.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk membuat 5 trigger audit di Oracle cukup 5 objek <code>TRIGGER</code>; di PostgreSQL bisa memakai 1 fungsi trigger generik yang dipakai ulang oleh 5 definisi <code>CREATE TRIGGER</code> (mengurangi duplikasi kode hingga 80%). Latihan: Pada PostgreSQL, apa tipe kembalian wajib bagi fungsi yang dipanggil oleh trigger? Jawaban: <code>TRIGGER</code>.</p>
  <h4>Batas Cakupan</h4>
  <p>Di luar cakupan: sintaks RDBMS lain di luar Oracle dan PostgreSQL secara mendalam.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi acuan perbandingan lintas vendor pada Bab 5 hingga Bab 17.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyalin kode trigger Oracle mentah-mentah ke PostgreSQL yang tidak mengizinkan blok PL/pgSQL inline di dalam <code>CREATE TRIGGER</code>.</p>
  <p><strong>Sumber:</strong> PostgreSQL Docs (current), Bab 37 (Triggers) & CREATE TRIGGER, https://www.postgresql.org/docs/current/triggers.html. Oracle Database PL/SQL Language Reference (21c/23ai), Bab 1 & Bab 8-9 (PL/SQL Subprograms & Triggers).</p>
  </details>
  <details>
  <summary><h3>D. Ketergantungan Objek dan Katalog Metadata</h3></summary>
  <p><strong>Catatan:</strong> Memahami bagaimana View dan Procedure bergantung pada struktur tabel di bawahnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu mengantisipasi error kompilasi atau penghapusan kolom akibat dependensi objek.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>RDBMS melacak grafik ketergantungan: tabel -> view -> view turunan / function.</li>
    <li>Di PostgreSQL, mengubah tipe kolom yang dipakai View akan ditolak kecuali View dihapus atau diperbarui; di Oracle, View/Procedure menjadi status <code>INVALID</code> hingga dikompilasi ulang.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Dampak berantai: 1 tabel inti bisa dirujuk oleh 10 View dan 5 Procedure; mengubah 1 nama kolom memengaruhi 15 objek sekaligus.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Periksa daftar objek dependen sebelum menjalankan <code>ALTER TABLE</code>. 2) Gunakan skrip migrasi berurutan untuk memperbarui View dan Procedure terkait.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Tabel <code>Pegawai</code> dirujuk oleh 4 View dan 3 Function. Mengubah nama kolom <code>gapok</code> menjadi <code>gaji_pokok</code> tanpa memperbarui 7 objek tersebut mematahkan seluruh laporan terkait (100% error saat dipanggil). Latihan: Apa yang terjadi di Oracle ketika tabel dasar diubah dan View merujuknya? Jawaban: Status View berubah menjadi <code>INVALID</code> hingga divalidasi ulang.</p>
  <h4>Batas Cakupan</h4>
  <p>Di luar cakupan: mekanisme migrasi skema tabel (Buku 05).</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan kesadaran tata kelola kode basis data yang dirangkum pada Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengubah struktur tabel produksi tanpa memeriksa View atau Function mana saja yang bergantung padanya.</p>
  <p><strong>Sumber:</strong> PostgreSQL Docs (current), SQL Commands: CREATE VIEW & CREATE MATERIALIZED VIEW, https://www.postgresql.org/docs/current/sql-createview.html. Oracle Database PL/SQL Language Reference (21c/23ai), Bab 1 & Bab 8-9 (PL/SQL Subprograms & Triggers).</p>
  </details>
  <details>
  <summary><h3>E. Kapan Menghindari Trigger dan Memilih Alternatif Lebih Aman</h3></summary>
  <p><strong>Catatan:</strong> Mengenali sisi gelap logika tersembunyi (hidden side effects) pada trigger.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu memutuskan kapan constraint deklaratif atau kode aplikasi lebih baik daripada trigger.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Trigger berjalan diam-diam (implisit), sehingga pengembang baru sering bingung mengapa 1 <code>INSERT</code> memicu perubahan di 3 tabel lain.</li>
    <li>Jika aturan cukup dijaga oleh <code>CHECK</code>, <code>UNIQUE</code>, atau <code>FOREIGN KEY</code>, selalu pilih constraint deklaratif karena lebih cepat dan transparan.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Hierarki pilihan: <code>Constraint Deklaratif > Application Service / Procedure Eksplisit > Trigger</code>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Cek apakah aturan bisa dinyatakan lewat <code>CHECK/UNIQUE/FK</code>. 2) Jika tidak, cek apakah seluruh aplikasi memanggil satu jalur API/Procedure. 3) Gunakan Trigger hanya untuk jaminan lintas-jalur seperti audit log atau aturan mutlak di level baris.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Menjaga <code>stok >= 0</code> memakai <code>CHECK (stok >= 0)</code> membutuhkan 1 baris DDL dan overhead hampir nol, dibanding menulis 15 baris fungsi trigger <code>BEFORE INSERT OR UPDATE</code>. Latihan: Untuk menjaga keunikan email, haruskah memakai trigger? Jawaban: Tidak, gunakan constraint <code>UNIQUE</code>.</p>
  <h4>Batas Cakupan</h4>
  <p>Di luar cakupan: desain normalisasi dan constraint dasar (Buku 05).</p>
  <h4>Keterkaitan</h4>
  <p>Menjaga penggunaan trigger tetap tepat sasaran pada Bab 10-14.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai trigger untuk menggantikan constraint dasar seperti foreign key atau validasi rentang angka sederhana.</p>
  <p><strong>Sumber:</strong> PostgreSQL Docs (current), Bab 37 (Triggers) & CREATE TRIGGER, https://www.postgresql.org/docs/current/triggers.html.</p>
  </details>
</details>
<details>
<summary><h2>Bab 2: View Standar (Virtual View): Definisi, Keamanan Kolom, dan Abstraksi Skema</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas penggunaan View non-material sebagai lapisan abstraksi baca dan pembatas akses data.</p>
  <details>
  <summary><h3>A. Cara Kerja Virtual View: Query Rewrite oleh Optimizer</h3></summary>
  <p><strong>Catatan:</strong> Memahami bahwa View standar tidak menyimpan baris data sendiri di disk.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu menelusuri bagaimana RDBMS menggabungkan kueri pengguna dengan definisi View.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Saat kueri dijalankan terhadap View, RDBMS mengganti nama View dengan definisi <code>SELECT</code>-nya (<em>view expansion / query rewrite</em>) lalu mengoptimalkan rencana gabungannya.</li>
    <li>Karena tidak menyimpan salinan data, View selalu menampilkan data terbaru secara real-time.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Biaya eksekusi: <code>Waktu baca View = Waktu eksekusi kueri asli di dalamnya</code> (bisa lambat bila View menumpuk banyak JOIN).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Bungkus kueri kompleks yang sering dipakai menjadi View bernama jelas. 2) Pastikan tabel dasar memiliki indeks yang mendukung predikat <code>WHERE</code> yang biasa ditambahkan pemanggil View.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: View <code>v_penjualan_aktif</code> menggabungkan 3 tabel dan menyaring <code>status = 'PAID'</code>. Jika pengguna memanggil <code>SELECT * FROM v_penjualan_aktif WHERE id_toko = 7</code>, optimizer mendorong predikat <code>id_toko = 7</code> ke dalam rencana eksekusi tabel asal (predicate pushdown). Latihan: Apakah View standar memakan ruang penyimpanan data tambahan untuk baris-baris hasilnya? Jawaban: Tidak, hanya menyimpan definisi kuerinya.</p>
  <h4>Batas Cakupan</h4>
  <p>Di luar cakupan: pembacaan rencana eksekusi <code>EXPLAIN</code> secara rinci (Buku 03).</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi pembanding utama terhadap Materialized View fisik pada Bab 4.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira membuat View otomatis mempercepat kueri lambat seperti halnya indeks atau cache.</p>
  <p><strong>Sumber:</strong> PostgreSQL Docs (current), SQL Commands: CREATE VIEW & CREATE MATERIALIZED VIEW, https://www.postgresql.org/docs/current/sql-createview.html. Silberschatz et al. (2020), Database System Concepts ed. ke-7, Bab 4.2 (Views) & Bab 5.2-5.3 (Functions, Procedures, Triggers).</p>
  </details>
  <details>
  <summary><h3>B. Keamanan Berbasis View: Pembatasan Kolom dan Baris (Row/Column Security)</h3></summary>
  <p><strong>Catatan:</strong> Memanfaatkan View untuk memberi akses baca terbatas tanpa membuka seluruh tabel asli.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu merancang View aman untuk peran analitik, CS, atau mitra eksternal.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Dengan mencabut hak <code>SELECT</code> pada tabel induk dan hanya memberi hak pada View, admin bisa menyembunyikan kolom sensitif (gaji, NIK, hash password).</li>
    <li>Menambahkan klausa <code>WHERE</code> di View (mis. <code>divisi = current_user_divisi()</code>) membatasi baris yang boleh dilihat.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Prinsip hak minimal: jika tabel punya 15 kolom dan 3 kolom bersifat rahasia, View cukup mengekspos <code>15 - 3 = 12</code> kolom aman.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Buat View dengan hanya memilih kolom publik/non-sensitif. 2) Cabut akses langsung ke tabel dasar bagi role terbatas. 3) Berikan <code>GRANT SELECT ON view TO role</code>.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Tabel <code>Karyawan</code> berisi 12 kolom termasuk <code>nik_ktp</code>, <code>npwp</code>, dan <code>gaji_pokok</code>. Tim pemasaran hanya diberi akses ke <code>v_direktori_staf</code> berisi 5 kolom (nama, jabatan, departemen, email_kantor, ext), menyembunyikan 7 kolom sensitif (58,3% kolom terlindungi). Latihan: Apa syarat agar pengguna tidak tetap bisa membaca kolom gaji dari tabel asli? Jawaban: Hak <code>SELECT</code> pada tabel induk <code>Karyawan</code> wajib dicabut (tidak diberikan) kepada pengguna tersebut.</p>
  <h4>Batas Cakupan</h4>
  <p>Di luar cakupan: fitur Row-Level Security (RLS) native secara mendalam.</p>
  <h4>Keterkaitan</h4>
  <p>Berkaitan dengan konsep <code>SECURITY INVOKER</code> pada View di Bab 15.</p>
  <h4>Kesalahan umum</h4>
  <p>Membuat View keamanan tetapi lupa mencabut akses <code>SELECT</code> pada tabel induk yang asli.</p>
  <p><strong>Sumber:</strong> PostgreSQL Docs (current), SQL Commands: CREATE VIEW & CREATE MATERIALIZED VIEW, https://www.postgresql.org/docs/current/sql-createview.html.</p>
  </details>
  <details>
  <summary><h3>C. Abstraksi Skema dan Kompatibilitas Mundur Saat Refactoring</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan View sebagai antarmuka stabil ketika struktur tabel fisik di belakangnya berubah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu menjaga aplikasi lama tetap berjalan tanpa ubah kode saat tabel dipecah atau digabung.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Saat melakukan normalisasi atau pemecahan tabel (Buku 05), kueri lama yang mengharapkan tabel datar bisa dipertahankan lewat View bernama sama dengan tabel lama.</li>
    <li>Menjaga kontrak nama kolom dan tipe data agar konsumen BI/laporan tidak rusak.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pola stabilitas: ubah nama tabel fisik menjadi <code>tabel_v2</code>, lalu buat View bernama <code>tabel</code> yang memproyeksikan struktur lama.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Ubah nama/pecah tabel fisik sesuai skema baru. 2) Buat View bernama identik dengan tabel lama yang melakukan JOIN atau alias kolom lama. 3) Migrasikan konsumen secara bertahap.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Tabel <code>Pelanggan</code> dipecah menjadi <code>PelangganInti</code> dan <code>AlamatPelanggan</code> (3NF). Agar 12 skrip laporan lama tetap berjalan di hari ke-1 tanpa error, dibuat View <code>v_pelanggan_lengkap</code> (atau menggantikan nama lama) yang menggabungkan keduanya. Latihan: Mengapa View jenis ini membantu fase transisi migrasi skema? Jawaban: Karena aplikasi atau laporan lama tetap melihat kontrak kolom lama sementara tabel fisik sudah ternormalisasi.</p>
  <h4>Batas Cakupan</h4>
  <p>Di luar cakupan: algoritma normalisasi 1NF-3NF (Buku 05).</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan teknik evolusi skema Buku 05 dengan objek View.</p>
  <h4>Kesalahan umum</h4>
  <p>Membuat View bertumpuk (View memanggil View memanggil View) hingga 5-6 lapis yang menyulitkan pemeliharaan.</p>
  <p><strong>Sumber:</strong> Silberschatz et al. (2020), Database System Concepts ed. ke-7, Bab 4.2 (Views) & Bab 5.2-5.3 (Functions, Procedures, Triggers).</p>
  </details>
  <details>
  <summary><h3>D. Jebakan View Bertumpuk (Nested Views) dan SELECT *</h3></summary>
  <p><strong>Catatan:</strong> Memahami risiko kinerja dan kerusakan kolom ketika View didefinisikan di atas View lain atau memakai bintang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu menghindari dua anti-pattern paling umum dalam penulisan definisi View.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li><strong>Nested Views</strong>: View di atas View hingga beberapa tingkat sering menyembunyikan JOIN berulang ke tabel yang sama (redundant join) dan membingungkan optimizer.</li>
    <li><strong>SELECT * di dalam View</strong>: di PostgreSQL dan Oracle, <code>SELECT *</code> di-expand saat <code>CREATE VIEW</code> menjadi daftar kolom tetap saat itu, sehingga penambahan kolom baru di tabel induk tidak otomatis muncul di View.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Aturan kebersihan: tulis nama kolom secara eksplisit di setiap definisi View dan batasi kedalaman tumpukan maksimal 1-2 lapis.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Ganti <code>SELECT *</code> dengan daftar kolom eksplisit. 2) Audit View bertingkat; jika satu laporan hanya butuh 2 tabel dari 6 tabel yang di-JOIN di View induk, buat kueri langsung ke tabel dasar.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: View A me-JOIN 4 tabel. View B memanggil View A lalu me-JOIN lagi dengan 2 tabel (salah satunya sudah ada di View A). Kueri ke View B akhirnya memindai 6 tabel padahal laporan hanya butuh 2 kolom. Menulis ulang langsung memangkas jumlah JOIN dari 6 menjadi 2 (turun 66,7%). Latihan: Jika tabel dasar ditambah kolom ke-8 setelah View dibuat dengan <code>SELECT *</code>, apakah kolom ke-8 langsung terlihat saat membaca View? Jawaban: Tidak, definisi View harus dibuat ulang atau diganti.</p>
  <h4>Batas Cakupan</h4>
  <p>Di luar cakupan: penyetelan parameter planner SQL (Buku 03).</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi bagian dari daftar periksa tinjauan kode View di Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai <code>SELECT *</code> pada definisi View produksi dan menumpuk View hingga 4-5 lapisan.</p>
  <p><strong>Sumber:</strong> PostgreSQL Docs (current), SQL Commands: CREATE VIEW & CREATE MATERIALIZED VIEW, https://www.postgresql.org/docs/current/sql-createview.html.</p>
  </details>
  <details>
  <summary><h3>E. Ringkasan Kapan Memakai Virtual View vs Kueri Biasa di Aplikasi</h3></summary>
  <p><strong>Catatan:</strong> Menentukan batasan sehat penggunaan View standar agar basis data tetap mudah dirawat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu mengevaluasi apakah sebuah kueri layak dijadikan View atau cukup ditaruh di kode aplikasi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Layak jadi View: dipakai ulang oleh >= 3 laporan/layanan berbeda, butuh pembatasan akses kolom/baris di level DB, atau lapisan kompatibilitas refactoring.</li>
    <li>Cukup di aplikasi: kueri spesifik satu fitur UI dengan parameter dinamis kompleks yang hanya dipakai di satu endpoint.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Prinsip kesederhanaan: setiap View baru menambah objek yang harus dikelola saat migrasi skema tabel.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Hitung berapa konsumen independen (BI tool, admin, API) yang memakai kueri yang sama. 2) Jika hanya 1 endpoint API, simpan di repositori kueri aplikasi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Tim memiliki 30 kueri laporan: 8 dipakai oleh tim keuangan, tim data, sekaligus dasbor manajemen (layak jadi View), sedangkan 22 kueri khusus pagination halaman web tertentu cukup berada di kode API (73,3% tetap di aplikasi). Latihan: Sebutkan satu alasan kuat tetap membuat View meskipun hanya dipakai oleh satu tim analis! Jawaban: Untuk membatasi agar analis tersebut hanya dapat membaca kolom aman tanpa menyentuh kolom sensitif tabel induk.</p>
  <h4>Batas Cakupan</h4>
  <p>Di luar cakupan: penggunaan ORM di bahasa pemrograman aplikasi.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup dasar Virtual View sebelum membahas mutasi lewat View pada Bab 3.</p>
  <h4>Kesalahan umum</h4>
  <p>Membuat ratusan View satu-pakai untuk setiap halaman web di aplikasi.</p>
  <p><strong>Sumber:</strong> Silberschatz et al. (2020), Database System Concepts ed. ke-7, Bab 4.2 (Views) & Bab 5.2-5.3 (Functions, Procedures, Triggers).</p>
  </details>
</details>
<details>
<summary><h2>Bab 3: Updatable View, WITH CHECK OPTION, dan INSTEAD OF Trigger pada View</h2></summary>
<p><strong>Catatan:</strong> Bab ini menjelaskan aturan kapan sebuah View bisa menerima operasi INSERT, UPDATE, atau DELETE secara aman.</p>
  <details>
  <summary><h3>A. Syarat Simple Updatable View Menurut Standar SQL</h3></summary>
  <p><strong>Catatan:</strong> Memahami kondisi agar RDBMS otomatis meneruskan DML pada View ke tabel dasar di bawahnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu memeriksa apakah definisi sebuah View otomatis dapat diperbarui (updatable).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Secara umum (PostgreSQL & Oracle), View otomatis updatable jika hanya merujuk <strong>1 tabel</strong> pada klausa <code>FROM</code>, tidak memakai <code>GROUP BY</code>, <code>DISTINCT</code>, <code>HAVING</code>, agregat (<code>SUM/COUNT</code>), fungsi window, atau operasi himpunan (<code>UNION</code>).</li>
    <li>Kolom yang diproyeksikan harus langsung merujuk ke kolom tabel dasar (bukan ekspresi kalkulasi seperti <code>harga * 1.1</code>).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Uji cepat: jika 1 baris di View berkorespondensi 1-ke-1 dengan tepat 1 baris di 1 tabel dasar, View tersebut memenuhi syarat updatable.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Cek jumlah tabel di <code>FROM</code> (harus 1). 2) Pastikan tidak ada agregasi, pengelompokan, atau <code>DISTINCT</code>. 3) Uji <code>UPDATE/INSERT</code> pada kolom langsung.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: View <code>v_produk_aktif</code> memilih <code>id, nama, harga FROM produk WHERE aktif = true</code> (1 tabel, tanpa agregat). Mengubah <code>harga</code> lewat <code>v_produk_aktif</code> langsung memperbarui baris di tabel <code>produk</code>. Sebaliknya, View <code>v_total_per_kategori</code> yang memakai <code>GROUP BY kategori</code> otomatis ditolak jika di-UPDATE. Latihan: Mengapa View yang memakai <code>DISTINCT</code> tidak bisa di-UPDATE langsung? Jawaban: Karena 1 baris hasil <code>DISTINCT</code> dapat berasal dari banyak baris berbeda di tabel dasar sehingga pemetaannya ambigu.</p>
  <h4>Batas Cakupan</h4>
  <p>Di luar cakupan: aturan khusus key-preserved table Oracle untuk join view yang kompleks.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi prasyarat sebelum mengamankan batas filter View lewat <code>WITH CHECK OPTION</code>.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencoba menjalankan <code>INSERT</code> ke View hasil <code>GROUP BY</code> tanpa menyadari RDBMS menolaknya.</p>
  <p><strong>Sumber:</strong> PostgreSQL Docs (current), SQL Commands: CREATE VIEW & CREATE MATERIALIZED VIEW, https://www.postgresql.org/docs/current/sql-createview.html. Silberschatz et al. (2020), Database System Concepts ed. ke-7, Bab 4.2 (Views) & Bab 5.2-5.3 (Functions, Procedures, Triggers).</p>
  </details>
  <details>
  <summary><h3>B. WITH CHECK OPTION: Mencegah Baris Menghilang Setelah Diubah</h3></summary>
  <p><strong>Catatan:</strong> Mengunci agar operasi <code>INSERT</code> atau <code>UPDATE</code> lewat View tidak melanggar syarat <code>WHERE</code> milik View itu sendiri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu menerapkan <code>WITH CHECK OPTION</code> (<code>LOCAL</code> vs <code>CASCADED</code>) untuk menjaga batas akses.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Tanpa <code>WITH CHECK OPTION</code>, pengguna bisa menyisipkan baris dengan <code>divisi = 'IT'</code> ke dalam View yang sebenarnya disaring khusus <code>WHERE divisi = 'HR'</code> (baris berhasil masuk ke tabel asli lalu menghilang dari View!).</li>
    <li><code>WITH CASCADED CHECK OPTION</code> (default) memeriksa syarat View saat ini beserta seluruh View di bawahnya; <code>LOCAL</code> hanya memeriksa View saat ini.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Aturan keamanan mutasi: setiap updatable View yang membatasi akses baris berdasarkan peran wajib menyertakan <code>WITH CHECK OPTION</code>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Tambahkan <code>WITH CHECK OPTION</code> di akhir perintah pembuatan updatable View berfilter. 2) Uji menyisipkan baris di luar filter <code>WHERE</code> dan pastikan RDBMS menolaknya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Admin cabang Bandung hanya diberi View <code>v_order_bdg</code> (<code>WHERE kota = 'Bandung' WITH CHECK OPTION</code>). Saat ia mencoba mengubah baris agar <code>kota = 'Jakarta'</code>, RDBMS menolak dengan error pelanggaran check option (0 baris bocor ke cabang lain). Latihan: Apa yang terjadi jika <code>WITH CHECK OPTION</code> lupa ditambahkan pada skenario tersebut? Jawaban: Perubahan berhasil tersimpan dengan kota Jakarta dan baris itu tiba-tiba hilang dari tampilan admin Bandung.</p>
  <h4>Batas Cakupan</h4>
  <p>Di luar cakupan: kebijakan RLS multi-kolom (Buku 05/administrasi).</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi pengamanan View baca-tulis dari Bab 2B.</p>
  <h4>Kesalahan umum</h4>
  <p>Memberi hak <code>INSERT/UPDATE</code> pada View berfilter peran tanpa menyertakan <code>WITH CHECK OPTION</code>.</p>
  <p><strong>Sumber:</strong> PostgreSQL Docs (current), SQL Commands: CREATE VIEW & CREATE MATERIALIZED VIEW, https://www.postgresql.org/docs/current/sql-createview.html.</p>
  </details>
  <details>
  <summary><h3>C. INSTEAD OF Trigger pada View Kompleks (Multi-Tabel JOIN)</h3></summary>
  <p><strong>Catatan:</strong> Mengizinkan operasi tulis pada View yang menggabungkan beberapa tabel dengan mencegatnya lewat trigger.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu merancang <code>INSTEAD OF</code> trigger untuk memecah 1 mutasi View menjadi mutasi ke beberapa tabel dasar.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>View yang me-JOIN 2 tabel (mis. <code>Pegawai</code> dan <code>Departemen</code>) tidak otomatis updatable secara seragam di semua kasus.</li>
    <li>Trigger <code>INSTEAD OF INSERT/UPDATE/DELETE</code> menggantikan aksi DML bawaan pada View dan mengeksekusi logika terarah ke masing-masing tabel dasar.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pola eksekusi: aplikasi menjalankan <code>INSERT INTO v_gabungan</code> -> RDBMS membatalkan aksi langsung -> RDBMS menjalankan fungsi trigger <code>INSTEAD OF</code> untuk menulis ke Tabel A dan Tabel B.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Buat View gabungan antar tabel. 2) Buat trigger dengan timing <code>INSTEAD OF</code> (khusus View). 3) Di dalam trigger, arahkan kolom <code>NEW.*</code> ke tabel induk dan anak secara berurutan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: View <code>v_profil_lengkap</code> menggabungkan <code>Akun(id, email)</code> dan <code>Profil(id_akun, bio)</code>. Trigger <code>INSTEAD OF INSERT</code> pada View tersebut menyisipkan 1 baris ke <code>Akun</code> lalu mengambil ID barunya untuk menyisipkan 1 baris ke <code>Profil</code> (total 2 baris di 2 tabel dari 1 perintah ke View). Latihan: Bisakah trigger bertipe <code>BEFORE</code> atau <code>AFTER</code> dipasang pada Virtual View biasa di PostgreSQL? Jawaban: Tidak, untuk Virtual View umumnya dipakai <code>INSTEAD OF</code> (level row).</p>
  <h4>Batas Cakupan</h4>
  <p>Di luar cakupan: detail penuh variabel <code>NEW/OLD</code> trigger (dibahas pada Bab 11).</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan topik View (Bab 2-3) dengan konsep arsitektur Trigger (Bab 10).</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis trigger <code>INSTEAD OF</code> yang hanya menangani <code>INSERT</code> tetapi lupa menangani <code>UPDATE</code> dan <code>DELETE</code> padahal aplikasi memakainya.</p>
  <p><strong>Sumber:</strong> PostgreSQL Docs (current), Bab 37 (Triggers) & CREATE TRIGGER, https://www.postgresql.org/docs/current/triggers.html. Oracle Database PL/SQL Language Reference (21c/23ai), Bab 1 & Bab 8-9 (PL/SQL Subprograms & Triggers).</p>
  </details>
  <details>
  <summary><h3>D. Keamanan View dengan SECURITY INVOKER vs Owner Privileges</h3></summary>
  <p><strong>Catatan:</strong> Memastikan hak akses pengguna pemanggil tidak tereskalasi secara tidak sengaja saat membaca View.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu membedakan perilaku izin akses pembuat View vs pemanggil View.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Secara tradisional (dan default sebelum PostgreSQL 15), akses ke tabel di dalam View dicek memakai hak milik <strong>pembuat/pemilik View</strong> (mirip definer), bukan pemanggil.</li>
    <li>Mulai PostgreSQL 15+, tersedia opsi <code>WITH (security_invoker = true)</code> agar pengecekan hak tabel dan RLS tetap memakai hak <strong>pengguna pemanggil</strong>.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pilihan keamanan: pakai default (pemilik) bila memang ingin menyembunyikan tabel dasar dari pemanggil; pakai <code>security_invoker = true</code> bila ingin aturan RLS tabel dasar tetap berlaku bagi pemanggil.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Tentukan model keamanan: delegasi akses (sembunyikan tabel) atau pembatasan pemanggil (RLS). 2) Di PostgreSQL 15+, setel <code>security_invoker = true</code> pada View non-delegasi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Tabel <code>Faktur</code> punya aturan RLS per penyewa (tenant). Jika Admin membuat View tanpa <code>security_invoker = true</code>, seluruh penyewa berisiko melihat data penyewa lain karena View berjalan dengan hak Admin. Mengaktifkan <code>security_invoker = true</code> menutup celah kebocoran 100%. Latihan: Kapan mode default (hak pemilik View) justru dibutuhkan? Jawaban: Ketika tabel dasar sengaja ditutup aksesnya dari pengguna dan View menjadi satu-satunya jendela kolom yang diizinkan.</p>
  <h4>Batas Cakupan</h4>
  <p>Di luar cakupan: keamanan Stored Procedure <code>SECURITY DEFINER</code> (dibahas di Bab 15).</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan kesadaran privilege escalation sebelum Bab 15.</p>
  <h4>Kesalahan umum</h4>
  <p>Membuat View sebagai superuser di atas tabel ber-RLS tanpa menyadari hak superuser bisa membypass RLS.</p>
  <p><strong>Sumber:</strong> PostgreSQL Docs (current), SQL Commands: CREATE VIEW & CREATE MATERIALIZED VIEW, https://www.postgresql.org/docs/current/sql-createview.html.</p>
  </details>
  <details>
  <summary><h3>E. Ringkasan Matriks Keputusan Penggunaan Updatable View</h3></summary>
  <p><strong>Catatan:</strong> Panduan memilih apakah mutasi data harus melewati tabel langsung, Updatable View, atau Stored Procedure.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu memilih antarmuka tulis terbaik sesuai kompleksitas validasi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Mutasi sederhana 1 tabel dengan filter baris: Simple Updatable View + <code>WITH CHECK OPTION</code>.</li>
    <li>Mutasi lapisan kompatibilitas multi-tabel sementara: View + <code>INSTEAD OF</code> trigger.</li>
    <li>Mutasi alur bisnis kompleks dengan validasi bercabang: Stored Procedure (Bab 9).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Prinsip kejelasan: jangan sembunyikan alur bisnis rumit di balik <code>INSERT</code> ke View jika Stored Procedure jauh lebih eksplisit.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Nilai kompleksitas mutasi. 2) Pilih jalur paling transparan bagi tim pengembang.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sebuah tim punya 3 kebutuhan: (a) admin regional mengubah stok gudangnya sendiri (Updatable View + <code>WITH CHECK OPTION</code>), (b) modul warisan menulis ke struktur lama 2 tabel (<code>INSTEAD OF</code> trigger), dan (c) proses tutup buku akhir bulan (Stored Procedure). Latihan: Antarmuka mana yang paling jelas untuk proses tutup buku akhir bulan? Jawaban: Stored Procedure.</p>
  <h4>Batas Cakupan</h4>
  <p>Di luar cakupan: desain API REST di aplikasi.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup topik Virtual View sebelum masuk ke Materialized View fisik pada Bab 4.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengubah seluruh tabel aplikasi menjadi View ber-<code>INSTEAD OF</code> trigger tanpa alasan kompatibilitas atau keamanan.</p>
  <p><strong>Sumber:</strong> Silberschatz et al. (2020), Database System Concepts ed. ke-7, Bab 4.2 (Views) & Bab 5.2-5.3 (Functions, Procedures, Triggers).</p>
  </details>
</details>
<details>
<summary><h2>Bab 4: Materialized View: Penyimpanan Fisik, Refresh, Concurrently, dan Strategi Eager/Lazy</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas View yang menyimpan hasil kuerinya secara fisik di disk untuk mempercepat laporan analitik berat.</p>
  <details>
  <summary><h3>A. Konsep Materialized View: Menukar Kesegaran Data dengan Kecepatan Baca</h3></summary>
  <p><strong>Catatan:</strong> Memahami perbedaan mendasar antara Virtual View dan Materialized View.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu menghitung penghematan waktu baca dan menentukan toleransi keterlambatan data (staleness).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li><em>Materialized View</em> mengeksekusi kueri sekali lalu menyimpan hasilnya secara fisik seperti tabel di disk, dan dapat diberi indeks sendiri.</li>
    <li>Data tidak otomatis berubah saat tabel dasar berubah; diperlukan proses <code>REFRESH</code>.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Trade-off utama: <code>Kecepatan baca instan (O(1) / terindeks)</code> ditukar dengan <code>ruang disk ekstra + data tertinggal sebesar interval refresh</code>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Identifikasi laporan berat (agregasi jutaan baris) yang sering diakses tetapi tidak butuh data detik-ke-detik. 2) Buat Materialized View. 3) Pasang indeks pada kolom filter laporan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dasbor penjualan harian memindai 10.000.000 baris transaksi dan butuh 12 detik per muat untuk 500 manajer/hari (total beban 6.000 detik komputasi/hari). Dengan Materialized View berisi 300 baris rekap harian yang di-refresh tiap 15 menit (96 kali/hari x 2 detik = 192 detik/hari), beban komputasi turun 96,8% dan waktu muat dasbor menjadi < 5 ms! Latihan: Jika ada transaksi baru masuk pada menit ke-5 setelah refresh terakhir, apakah langsung muncul di Materialized View yang di-refresh tiap 15 menit? Jawaban: Tidak, baru muncul pada siklus refresh berikutnya.</p>
  <h4>Batas Cakupan</h4>
  <p>Di luar cakupan: pembuatan indeks B-Tree di Materialized View secara teknis (Buku 03).</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi solusi konkret untuk teknik tabel ringkasan denormalisasi (Buku 05).</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai Materialized View untuk menampilkan saldo dompet pengguna yang wajib akurat real-time.</p>
  <p><strong>Sumber:</strong> PostgreSQL Docs (current), SQL Commands: CREATE VIEW & CREATE MATERIALIZED VIEW, https://www.postgresql.org/docs/current/sql-createview.html. Oracle Database Data Warehousing Guide, Bab Materialized Views.</p>
  </details>
  <details>
  <summary><h3>B. Refresh Penuh vs REFRESH CONCURRENTLY di PostgreSQL</h3></summary>
  <p><strong>Catatan:</strong> Memahami mekanisme pembaruan isi Materialized View tanpa memblokir pembaca yang sedang mengaksesnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu menggunakan opsi <code>CONCURRENTLY</code> beserta syarat indeks uniknya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li><code>REFRESH MATERIALIZED VIEW nama_mv;</code> mengganti seluruh isi dan memasang kunci <code>ACCESS EXCLUSIVE</code> sehingga semua pembaca harus menunggu hingga refresh selesai.</li>
    <li><code>REFRESH MATERIALIZED VIEW CONCURRENTLY nama_mv;</code> menghitung selisih (diff) dan hanya memperbarui baris yang berubah tanpa memblokir pembaca (tetapi butuh waktu lebih lama).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Syarat mutlak <code>CONCURRENTLY</code>: Materialized View wajib memiliki minimal satu <code>UNIQUE INDEX</code> pada seluruh baris (tidak boleh ada baris duplikat atau filter parsial).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Pastikan hasil kueri Materialized View memiliki kunci unik per baris. 2) Buat <code>UNIQUE INDEX</code> pada kunci tersebut. 3) Jalankan refresh dengan kata kunci <code>CONCURRENTLY</code> di jam kerja.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sebuah Materialized View berukuran 200.000 baris butuh 8 detik untuk refresh penuh. Tanpa <code>CONCURRENTLY</code>, 400 permintaan dasbor yang datang selama 8 detik tersebut tertahan antrean kunci. Dengan <code>UNIQUE INDEX (tanggal, id_cabang)</code> dan opsi <code>CONCURRENTLY</code>, ke-400 pembaca tetap terlayani dalam < 10 ms. Latihan: Apa yang terjadi jika mencoba menjalankan <code>REFRESH CONCURRENTLY</code> tanpa memiliki <code>UNIQUE INDEX</code>? Jawaban: PostgreSQL menolak perintah dengan error.</p>
  <h4>Batas Cakupan</h4>
  <p>Di luar cakupan: penyetelan memori <code>maintenance_work_mem</code> (Buku 10-12).</p>
  <h4>Keterkaitan</h4>
  <p>Berkaitan dengan konsep penguncian baca-tulis dari Buku 04.</p>
  <h4>Kesalahan umum</h4>
  <p>Menjalankan refresh standar tanpa <code>CONCURRENTLY</code> setiap 1 menit di jam sibuk produksi sehingga pembaca terus terblokir.</p>
  <p><strong>Sumber:</strong> PostgreSQL Docs (current), SQL Commands: CREATE VIEW & CREATE MATERIALIZED VIEW, https://www.postgresql.org/docs/current/sql-createview.html.</p>
  </details>
  <details>
  <summary><h3>C. Materialized View di Oracle: FAST REFRESH, COMPLETE, dan Materialized View Log</h3></summary>
  <p><strong>Catatan:</strong> Mengenal kemampuan unggulan Oracle memperbarui Materialized View secara inkremental.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu membandingkan <code>REFRESH COMPLETE</code>, <code>REFRESH FAST</code>, dan peran <code>MV Log</code> di Oracle.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li><strong>COMPLETE</strong>: menghitung ulang seluruh kueri dari awal (sama seperti PostgreSQL standar).</li>
    <li><strong>FAST</strong>: hanya menerapkan perubahan baris terbaru (delta) dari <em>Materialized View Log</em> pada tabel induk.</li>
    <li><strong>ON COMMIT vs ON DEMAND</strong>: pembaruan otomatis tiap komit transaksi atau sesuai jadwal.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Syarat <code>FAST REFRESH</code>: setiap tabel dasar di kueri wajib memiliki <code>CREATE MATERIALIZED VIEW LOG</code> untuk merekam perubahan PK/ROWID.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Buat Materialized View Log pada tabel induk. 2) Definisikan MV dengan opsi <code>REFRESH FAST ON DEMAND</code> (atau <code>ON COMMIT</code> untuk agregat ringan). 3) Jadwalkan pembaruan inkremental.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Tabel transaksi berisi 20.000.000 baris dan hanya bertambah 5.000 baris per jam. Dengan <code>REFRESH COMPLETE</code>, sistem memindai ulang 20 juta baris tiap jam; dengan <code>REFRESH FAST</code> berbasis MV Log, sistem hanya memproses 5.000 baris delta (0,025% beban kerja). Latihan: Mengapa opsi <code>REFRESH FAST ON COMMIT</code> harus dipakai sangat hati-hati pada tabel transaksi super sibuk? Jawaban: Karena beban pemeliharaan MV ikut dibebankan langsung ke durasi setiap transaksi <code>COMMIT</code>.</p>
  <h4>Batas Cakupan</h4>
  <p>Di luar cakupan: fitur query rewrite otomatis Oracle pada gudang data berskala petabyte.</p>
  <h4>Keterkaitan</h4>
  <p>Menjelaskan keunggulan komparatif Oracle sesuai Batas Cakupan buku.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengaktifkan <code>ON COMMIT</code> pada Materialized View dengan JOIN kompleks di tabel OLTP berkecepatan ribuan TPS.</p>
  <p><strong>Sumber:</strong> Oracle Database Data Warehousing Guide, Bab Materialized Views.</p>
  </details>
  <details>
  <summary><h3>D. Strategi Eager vs Lazy Materialized View Menggunakan Trigger</h3></summary>
  <p><strong>Catatan:</strong> Membangun mekanisme pemeliharaan tabel ringkasan real-time di RDBMS yang tidak punya Fast Refresh bawaan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu merancang tabel ringkasan yang diperbarui secara inkremental (delta) oleh trigger.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li><strong>Eager MV</strong>: trigger <code>AFTER INSERT/UPDATE/DELETE</code> langsung menambah atau mengurangi nilai agregat (mis. <code>saldo</code> atau <code>total_poin</code>) pada tabel ringkasan di transaksi yang sama.</li>
    <li><strong>Lazy MV</strong>: trigger hanya mencatat ID induk yang kotor (dirty) ke tabel antrean, lalu worker memperbaruinya berkala.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Rumus inkremental Eager pada <code>UPDATE</code>: <code>nilai_baru_ringkasan = nilai_lama - OLD.nominal + NEW.nominal</code>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Buat tabel fisik ringkasan ber-PK entitas induk. 2) Gunakan strategi Eager (delta) bila data wajib real-time dan kontensi per induk rendah. 3) Gunakan strategi Lazy bila ratusan baris anak berubah serentak pada satu induk yang sama.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Tabel <code>Dompet(id_user PK, saldo)</code> diperbarui eager dari tabel <code>Mutasi</code>. Setiap <code>INSERT</code> mutasi +Rp50.000 langsung menambah 1 baris di <code>Dompet</code> (O(1), bukan <code>SUM()</code> 100.000 baris mutasi). Namun untuk postingan viral dengan 1.000 like/detik, strategi Lazy mengumpulkan ID ke antrean dan menyapu tiap 5 detik (menghindari ribuan lock contention di baris postingan). Latihan: Bagaimana penanganan jika terjadi <code>DELETE</code> pada strategi Eager saldo? Jawaban: Trigger mengurangi nilai saldo sebesar <code>OLD.nominal</code>.</p>
  <h4>Batas Cakupan</h4>
  <p>Di luar cakupan: stream processing eksternal seperti Kafka (Buku 13-17).</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan Materialized View (Bab 4) dengan Trigger pemeliharaan (Bab 14).</p>
  <h4>Kesalahan umum</h4>
  <p>Menjalankan <code>REFRESH MATERIALIZED VIEW</code> penuh di dalam trigger setiap kali 1 baris tabel diubah.</p>
  <p><strong>Sumber:</strong> PostgreSQL Docs (current), Bab 37 (Triggers) & CREATE TRIGGER, https://www.postgresql.org/docs/current/triggers.html.</p>
  </details>
  <details>
  <summary><h3>E. Penjadwalan Refresh dan Pengelolaan Kontensi Kunci</h3></summary>
  <p><strong>Catatan:</strong> Menentukan ritme pembaruan Materialized View agar tidak menumpuk atau bertabrakan dengan backup.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu merancang jadwal refresh yang aman dari tumpang tindih eksekusi (overlapping refresh).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Refresh yang berjalan lebih lama dari interval jadwalnya akan menyebabkan antrean refresh bertumpuk dan menghabiskan I/O disk.</li>
    <li>Gunakan kunci pengaman (advisory lock atau flag status) agar siklus baru dilewati bila siklus sebelumnya masih berjalan.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Aturan aman: <code>interval_jadwal >= 3 x durasi_refresh_p95</code>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Ukur durasi refresh pada data produksi (mis. 40 detik). 2) Tetapkan interval minimal 3 kali lipatnya (mis. tiap 2-5 menit). 3) Catat waktu mulai, durasi, dan status tiap refresh di tabel log.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika durasi <code>REFRESH CONCURRENTLY</code> memakan rata-rata 45 detik (p95 = 60 detik), menjadwalkannya setiap 30 detik pasti menyebabkan tabrakan tanpa henti; menjadwalkannya setiap 5 menit (300 detik = 5x durasi p95) memberi jeda aman 240 detik antar siklus. Latihan: Jika durasi p95 refresh adalah 20 detik, berapa interval jadwal minimum yang direkomendasikan? Jawaban: Minimal 60 detik (1 menit).</p>
  <h4>Batas Cakupan</h4>
  <p>Di luar cakupan: konfigurasi alat scheduler OS seperti cron.</p>
  <h4>Keterkaitan</h4>
  <p>Berkaitan dengan konsep advisory lock dari Buku 04.</p>
  <h4>Kesalahan umum</h4>
  <p>Membuat trigger yang memanggil <code>REFRESH MATERIALIZED VIEW</code> setiap ada mutasi pada tabel bertrafik tinggi.</p>
  <p><strong>Sumber:</strong> PostgreSQL Docs (current), SQL Commands: CREATE VIEW & CREATE MATERIALIZED VIEW, https://www.postgresql.org/docs/current/sql-createview.html.</p>
  </details>
  <details>
  <summary><h3>F. Audit Kasus Nyata: Memilih Virtual View, Materialized View, atau Summary Table</h3></summary>
  <p><strong>Catatan:</strong> Menyusun matriks keputusan pemilihan jenis View untuk berbagai skenario beban baca.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu memilih teknologi ringkasan paling efisien sesuai SLA kesegaran dan ukuran data.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li><strong>Virtual View</strong>: data kecil/terindeks baik, wajib real-time mutlak, atau untuk keamanan kolom.</li>
    <li><strong>Materialized View Bawaan</strong>: laporan agregasi berat yang boleh tertinggal beberapa menit hingga jam.</li>
    <li><strong>Summary Table + Trigger Eager/Lazy</strong>: butuh pembaruan inkremental real-time di PostgreSQL pada baris tertentu tanpa refresh penuh.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Matriks evaluasi: periksa 3 sumbu (Kesegaran Data, Kompleksitas Query, Frekuensi Tulis Tabel Induk).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Uji Virtual View terindeks dulu. 2) Jika tetap lambat dan lag diizinkan, naik ke Materialized View. 3) Jika wajib real-time dan butuh inkremental di PostgreSQL, gunakan Summary Table + Trigger.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Aplikasi punya 3 laporan: (a) daftar 50 pesanan terakhir per user (Virtual View terindeks, < 2 ms), (b) peringkat 100 toko terlaris bulan ini dari 8 juta transaksi (Materialized View refresh tiap 1 jam), dan (c) saldo kas real-time per cabang (Summary Table + Trigger Eager). Latihan: Mengapa daftar 50 pesanan terakhir per user tidak perlu dibuat Materialized View? Jawaban: Karena sudah sangat cepat memakai indeks pada tabel dasar dan harus selalu langsung terlihat setelah checkout.</p>
  <h4>Batas Cakupan</h4>
  <p>Di luar cakupan: teknik caching aplikasi di Redis.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup seluruh bahasan View sebelum memasuki bahasa prosedural PL/pgSQL & PL/SQL di Bab 5.</p>
  <h4>Kesalahan umum</h4>
  <p>Langsung memakai Materialized View untuk kueri sederhana yang sebenarnya hanya kurang indeks pada tabel dasar.</p>
  <p><strong>Sumber:</strong> PostgreSQL Docs (current), SQL Commands: CREATE VIEW & CREATE MATERIALIZED VIEW, https://www.postgresql.org/docs/current/sql-createview.html. Oracle Database Data Warehousing Guide, Bab Materialized Views.</p>
  </details>
</details>
<details>
<summary><h2>Bab 5: Dasar Pemrograman Prosedural di RDBMS: PL/pgSQL dan PL/SQL</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperkenalkan struktur blok prosedural pada PostgreSQL dan Oracle sebagai fondasi Function, Procedure, dan Trigger.</p>
  <details>
  <summary><h3>A. Anatomi Blok Prosedural: DECLARE, BEGIN, EXCEPTION, END</h3></summary>
  <p><strong>Catatan:</strong> Memahami kerangka dasar kode prosedural yang berlaku seragam di PL/pgSQL dan PL/SQL.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu membaca dan menulis blok anonim (<code>DO</code> / <code>BEGIN..END</code>) yang valid.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Bagian <code>DECLARE</code> (opsional): tempat mendefinisikan variabel lokal, konstanta, dan cursor.</li>
    <li>Bagian <code>BEGIN ... END</code> (wajib): memuat logika eksekusi SQL dan percabangan.</li>
    <li>Bagian <code>EXCEPTION</code> (opsional): menangani galat runtime agar blok bisa pulih atau mencatat error.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Struktur blok anonim uji coba: di PostgreSQL memakai <code>DO $$ DECLARE ... BEGIN ... END $$;</code>; di Oracle memakai <code>DECLARE ... BEGIN ... END; /</code>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Deklarasikan tipe variabel secara eksplisit di <code>DECLARE</code>. 2) Tulis logika di dalam <code>BEGIN</code>. 3) Tangani error spesifik di <code>EXCEPTION WHEN ...</code>.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Blok menghitung bonus 10% dari gaji pokok Rp8.000.000 menyimpan <code>v_gaji NUMERIC := 8000000;</code> dan <code>v_bonus NUMERIC := v_gaji * 0.10;</code> menghasilkan <code>Rp800.000</code> dalam 1 blok tanpa perlu membuat objek permanen dulu. Latihan: Bagian mana dari blok prosedural yang bersifat wajib selalu ada? Jawaban: Bagian <code>BEGIN ... END</code>.</p>
  <h4>Batas Cakupan</h4>
  <p>Di luar cakupan: penulisan skrip SQL interaktif klien.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi struktur dasar bagi semua Function (Bab 7), Procedure (Bab 9), dan Trigger (Bab 10).</p>
  <h4>Kesalahan umum</h4>
  <p>Menjalankan blok panjang tanpa blok <code>EXCEPTION</code> sehingga error kecil menghentikan keseluruhan batch tanpa pesan jelas.</p>
  <p><strong>Sumber:</strong> PostgreSQL Docs (current), Bab 41 (PL/pgSQL - SQL Procedural Language), https://www.postgresql.org/docs/current/plpgsql.html. Oracle Database PL/SQL Language Reference (21c/23ai), Bab 1 & Bab 8-9 (PL/SQL Subprograms & Triggers).</p>
  </details>
  <details>
  <summary><h3>B. Penamaan Blok, Dollar Quoting ($$) di PostgreSQL, dan Lexical Scope</h3></summary>
  <p><strong>Catatan:</strong> Menghindari kerumitan tanda kutip ganda beruntun serta bentrok nama variabel dan kolom.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu memakai dollar quoting <code>$$</code> dan memberi awalan konvensi pada nama variabel.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Di PostgreSQL, <em>dollar quoting</em> (<code>$$ ... $$</code> atau <code>$body$ ... $body$</code>) menggantikan tanda kutip tunggal sehingga string SQL di dalam fungsi tidak perlu di-escape ganda (<code>''</code>).</li>
    <li>Hindari memberi nama variabel lokal sama persis dengan nama kolom tabel (mis. pakai awalan <code>v_</code> untuk variabel dan <code>p_</code> untuk parameter) agar tidak terjadi error <em>ambiguous column</em>.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Konvensi aman: parameter <code>p_id</code>, variabel lokal <code>v_saldo</code>, konstanta <code>c_ppn CONSTANT NUMERIC := 0.11</code>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Bungkus seluruh badan fungsi PostgreSQL dengan <code>$func$ ... $func$</code>. 2) Terapkan awalan <code>p_</code> dan <code>v_</code> secara konsisten pada seluruh kode.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika parameter fungsi bernama <code>id</code> lalu di dalamnya tertulis <code>WHERE id = id</code>, Oracle menganggap keduanya merujuk kolom (selalu TRUE untuk non-NULL -> memperbarui seluruh 10.000 baris tabel!), sedangkan PostgreSQL menolak dengan error ambigu. Memakai <code>WHERE id = p_id</code> mencegah bencana mutasi seluruh tabel. Latihan: Apa bahaya terbesar di Oracle bila variabel lokal diberi nama sama persis dengan nama kolom tabel? Jawaban: Pada klausa <code>WHERE</code>, Oracle memprioritaskan nama kolom sehingga kondisi bisa selalu benar dan mengenai seluruh baris tabel.</p>
  <h4>Batas Cakupan</h4>
  <p>Di luar cakupan: aturan parsing lexer SQL secara internal.</p>
  <h4>Keterkaitan</h4>
  <p>Mencegah bug paling berbahaya saat menulis Procedure dan Trigger di Bab 9-14.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai tanda kutip tunggal <code>'...'</code> untuk membungkus badan fungsi panjang di PostgreSQL atau menamai variabel sama dengan kolom.</p>
  <p><strong>Sumber:</strong> PostgreSQL Docs (current), Bab 41 (PL/pgSQL - SQL Procedural Language), https://www.postgresql.org/docs/current/plpgsql.html. Oracle Database PL/SQL Language Reference (21c/23ai), Bab 1 & Bab 8-9 (PL/SQL Subprograms & Triggers).</p>
  </details>
  <details>
  <summary><h3>C. Tipe Data Anchored (%TYPE dan %ROWTYPE) serta RECORD</h3></summary>
  <p><strong>Catatan:</strong> Menjaga kode prosedural tetap tahan terhadap perubahan tipe kolom tabel di masa depan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu mendeklarasikan variabel berbasis <code>%TYPE</code> dan <code>%ROWTYPE</code> dengan tepat.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li><code>nama_tabel.nama_kolom%TYPE</code> otomatis mewarisi tipe data kolom tersebut.</li>
    <li><code>nama_tabel%ROWTYPE</code> menyimpan satu baris utuh tabel dalam satu variabel komposit.</li>
    <li><code>RECORD</code> (PostgreSQL) adalah tipe baris dinamis yang menyesuaikan hasil kueri <code>SELECT</code> atau loop.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Ketahanan skema: jika kolom <code>kode_sku</code> diperlebar dari <code>VARCHAR(20)</code> menjadi <code>VARCHAR(50)</code>, variabel <code>v_sku produk.kode_sku%TYPE</code> otomatis ikut menyesuaikan tanpa mengubah kode fungsi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Gunakan <code>%TYPE</code> untuk variabel yang menampung nilai kolom tabel. 2) Gunakan <code>%ROWTYPE</code> saat membaca seluruh baris lewat <code>SELECT * INTO v_row</code>.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sebuah sistem memiliki 25 prosedur yang membaca kolom <code>nominal</code>. Ketika tipe kolom dinaikkan dari <code>NUMERIC(12,2)</code> menjadi <code>NUMERIC(15,2)</code> untuk mendukung transaksi miliaran Rupiah, prosedur yang memakai <code>%TYPE</code> langsung kompatibel (0 perubahan kode dari 25 prosedur). Latihan: Tipe variabel mana yang digunakan untuk menyimpan satu baris utuh dari tabel <code>Pelanggan</code>? Jawaban: <code>pelanggan%ROWTYPE</code>.</p>
  <h4>Batas Cakupan</h4>
  <p>Di luar cakupan: pembuatan tipe komposit custom DDL (Buku 02).</p>
  <h4>Keterkaitan</h4>
  <p>Digunakan langsung saat memproses baris pada Cursor di Bab 6.</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis tipe statis seperti <code>INTEGER</code> atau <code>VARCHAR(10)</code> berulang kali di puluhan fungsi sehingga error saat ukuran kolom diperbesar.</p>
  <p><strong>Sumber:</strong> PostgreSQL Docs (current), Bab 41 (PL/pgSQL - SQL Procedural Language), https://www.postgresql.org/docs/current/plpgsql.html. Oracle Database PL/SQL Language Reference (21c/23ai), Bab 1 & Bab 8-9 (PL/SQL Subprograms & Triggers).</p>
  </details>
  <details>
  <summary><h3>D. Menjalankan SQL di Dalam Blok: SELECT INTO dan DIAGNOSTICS</h3></summary>
  <p><strong>Catatan:</strong> Menangkap hasil kueri tunggal ke dalam variabel dan memeriksa jumlah baris terdampak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu menggunakan <code>SELECT ... INTO</code> dengan aman terhadap kasus 0 baris atau > 1 baris.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li><code>SELECT kol INTO v_var FROM ...</code> wajib mengembalikan tepat 1 baris.</li>
    <li>Jika 0 baris: Oracle melempar <code>NO_DATA_FOUND</code>; PostgreSQL mengisi <code>NULL</code> (kecuali ditambah klausa <code>STRICT</code>). Jika > 1 baris: keduanya melempar <code>TOO_MANY_ROWS</code>.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Cek jumlah baris terdampak setelah DML: di PostgreSQL pakai <code>GET DIAGNOSTICS v_jml = ROW_COUNT;</code> (atau <code>IF NOT FOUND</code>); di Oracle pakai <code>SQL%ROWCOUNT</code>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Gunakan <code>SELECT ... INTO STRICT</code> di PostgreSQL bila tepat 1 baris wajib ada. 2) Selalu periksa <code>ROW_COUNT</code> setelah <code>UPDATE/DELETE</code> bersyarat.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Prosedur pemotongan stok menjalankan <code>UPDATE produk SET stok = stok - p_qty WHERE id = p_id AND stok >= p_qty</code>, lalu mengecek <code>GET DIAGNOSTICS v_cnt = ROW_COUNT</code>. Jika <code>v_cnt = 0</code>, prosedur tahu stok kurang (bukan sukses) dan langsung melempar eksepsi. Latihan: Apa perbedaan default PostgreSQL vs Oracle saat <code>SELECT ... INTO</code> tidak menemukan satu pun baris (tanpa <code>STRICT</code>)? Jawaban: Oracle melempar <code>NO_DATA_FOUND</code>, sedangkan PostgreSQL mengisi variabel dengan <code>NULL</code> dan melanjutkan eksekusi.</p>
  <h4>Batas Cakupan</h4>
  <p>Di luar cakupan: eksekusi SQL dinamis <code>EXECUTE</code> (dibahas pada Bab 15).</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi pola wajib dalam menjaga atomisitas pembaruan saldo di Bab 9 dan Bab 17.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan pemeriksaan <code>ROW_COUNT</code> setelah <code>UPDATE</code> sehingga aplikasi mengira mutasi berhasil padahal 0 baris berubah.</p>
  <p><strong>Sumber:</strong> PostgreSQL Docs (current), Bab 41 (PL/pgSQL - SQL Procedural Language), https://www.postgresql.org/docs/current/plpgsql.html. Oracle Database PL/SQL Language Reference (21c/23ai), Bab 1 & Bab 8-9 (PL/SQL Subprograms & Triggers).</p>
  </details>
  <details>
  <summary><h3>E. Ringkasan Perbedaan Sintaks Harian PL/pgSQL vs PL/SQL</h3></summary>
  <p><strong>Catatan:</strong> Tabel referensi cepat bagi pengembang yang bekerja lintas PostgreSQL dan Oracle.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu menerjemahkan konstruksi dasar prosedural antara PL/pgSQL dan PL/SQL.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penugasan nilai: keduanya memakai <code>:=</code>.</li>
    <li>Pemanggilan fungsi tanpa hasil (void): PostgreSQL memakai <code>PERFORM func();</code>, sedangkan Oracle memanggil nama prosedur langsung.</li>
    <li>Pesan diagnostik: PostgreSQL memakai <code>RAISE NOTICE / RAISE EXCEPTION</code>; Oracle memakai <code>DBMS_OUTPUT.PUT_LINE / RAISE_APPLICATION_ERROR</code>.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Aturan ingat: di PL/pgSQL, kueri <code>SELECT</code> yang hasilnya dibuang harus ditulis dengan kata kunci <code>PERFORM</code>, bukan <code>SELECT</code>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Gunakan <code>PERFORM</code> di PL/pgSQL saat memanggil fungsi yang nilai kembaliannya diabaikan. 2) Gunakan kode error standar atau custom (<code>P0001</code> di PG, <code>-20001..-20999</code> di Oracle).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk menggugurkan transaksi dengan pesan kesalahan bisnis, PostgreSQL memakai <code>RAISE EXCEPTION 'Saldo tidak cukup' USING ERRCODE = 'P0001';</code>, sedangkan Oracle memakai <code>RAISE_APPLICATION_ERROR(-20001, 'Saldo tidak cukup');</code>. Latihan: Mengapa menulis <code>SELECT my_func();</code> tanpa <code>INTO</code> di dalam PL/pgSQL menimbulkan error runtime? Jawaban: Karena PL/pgSQL mewajibkan kata kunci <code>PERFORM</code> jika hasil kueri tidak disimpan ke variabel.</p>
  <h4>Batas Cakupan</h4>
  <p>Di luar cakupan: pemrograman paket Oracle lanjutan (Packages).</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan kelancaran membaca contoh kode pada Bab 6 hingga Bab 17.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencoba menjalankan <code>SELECT func();</code> tanpa <code>INTO</code> di dalam blok PL/pgSQL.</p>
  <p><strong>Sumber:</strong> PostgreSQL Docs (current), Bab 41 (PL/pgSQL - SQL Procedural Language), https://www.postgresql.org/docs/current/plpgsql.html. Oracle Database PL/SQL Language Reference (21c/23ai), Bab 1 & Bab 8-9 (PL/SQL Subprograms & Triggers).</p>
  </details>
</details>
<details>
<summary><h2>Bab 6: Variabel, Kontrol Alur, Cursor, dan Penanganan Eksepsi</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas kendali logika prosedural, iterasi baris besar memakai cursor, dan pemulihan galat.</p>
  <details>
  <summary><h3>A. Percabangan Kondisional: IF-ELSIF-ELSE dan CASE</h3></summary>
  <p><strong>Catatan:</strong> Mengendalikan alur keputusan bisnis di dalam blok prosedural.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu menulis percabangan bersih tanpa terjebak nilai <code>NULL</code> pada perbandingan boolean.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li><code>IF ... THEN ... ELSIF ... ELSE ... END IF;</code> (perhatikan ejaan <code>ELSIF</code> tanpa huruf E kedua).</li>
    <li>Ingat logika tiga nilai SQL: jika <code>v_x</code> bernilai <code>NULL</code>, maka <code>IF v_x = 1</code> bernilai <code>UNKNOWN</code> (dianggap FALSE) dan langsung masuk ke blok <code>ELSE</code>!</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Aturan aman NULL: selalu tangani <code>IS NULL</code> atau gunakan <code>COALESCE(v_x, 0)</code> sebelum membandingkan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Gunakan <code>IF/ELSIF</code> untuk syarat rentang kompleks. 2) Gunakan <code>CASE</code> untuk pencocokan nilai diskrit (status, kategori). 3) Pastikan cabang <code>ELSE</code> selalu menangani nilai tak terduga.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Perhitungan diskon: jika <code>v_total >= 1000000</code> (10%), <code>ELSIF v_total >= 500000</code> (5%), <code>ELSE</code> (0%). Pada belanja Rp750.000, cabang kedua terpilih dengan diskon Rp37.500. Jika <code>v_total</code> bernilai <code>NULL</code> tanpa <code>COALESCE</code>, cabang <code>ELSE</code> akan memberi 0% diam-diam. Latihan: Mengapa ejaan <code>ELSEIF</code> (memakai huruf E) sering gagal kompilasi di PL/SQL Oracle? Jawaban: Karena sintaks standar PL/SQL (dan konvensi utama PL/pgSQL) adalah <code>ELSIF</code>.</p>
  <h4>Batas Cakupan</h4>
  <p>Di luar cakupan: ekspresi <code>CASE</code> dalam kueri <code>SELECT</code> biasa (Buku 01).</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi dasar pengambilan keputusan pada Function (Bab 7) dan Trigger (Bab 11).</p>
  <h4>Kesalahan umum</h4>
  <p>Membandingkan <code>IF v_status != 'LUNAS'</code> saat <code>v_status</code> bisa bernilai <code>NULL</code> (hasilnya tidak masuk blok IF).</p>
  <p><strong>Sumber:</strong> PostgreSQL Docs (current), Bab 41 (PL/pgSQL - SQL Procedural Language), https://www.postgresql.org/docs/current/plpgsql.html. Oracle Database PL/SQL Language Reference (21c/23ai), Bab 1 & Bab 8-9 (PL/SQL Subprograms & Triggers).</p>
  </details>
  <details>
  <summary><h3>B. Perulangan: LOOP, WHILE, dan FOR Loop Atas Hasil Query</h3></summary>
  <p><strong>Catatan:</strong> Melakukan iterasi terstruktur beserta pencegahan perulangan tanpa batas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu memilih jenis loop yang paling ringkas dan hemat memori untuk pemrosesan baris.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li><code>FOR v_rec IN (SELECT ...) LOOP ... END LOOP;</code> otomatis membuka, mengambil baris, dan menutup cursor secara aman.</li>
    <li>Selalu utamakan operasi berbasis himpunan (1 perintah <code>UPDATE/INSERT</code> massal) daripada memproses baris satu per satu di dalam loop (<em>RBAR: Row-By-Agonizing-Row</em>) bila memungkinkan.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Perbandingan kecepatan: memproses 100.000 baris dengan 1 kueri set-based umumnya 10x-100x lebih cepat daripada 100.000 iterasi loop + 100.000 <code>UPDATE</code> individual.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Cek dulu apakah pekerjaan bisa diselesaikan dengan 1 perintah SQL set-based. 2) Jika wajib iterasi prosedural (mis. memanggil logika kompleks berurutan), gunakan <code>FOR v_rec IN SELECT ... LOOP</code>.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Menaikkan gaji 5.000 staf sebesar 5%: memakai <code>FOR</code> loop memicu 5.000 kali pembaruan individual (~1.500 ms), sedangkan 1 perintah set-based <code>UPDATE pegawai SET gaji = gaji * 1.05</code> selesai dalam ~30 ms (50x lebih cepat). Latihan: Kapan penggunaan <code>FOR ... LOOP</code> di prosedur tetap dibenarkan? Jawaban: Saat setiap baris butuh pemanggilan logika alokasi berurutan yang bergantung pada sisa kuota baris sebelumnya (mis. pelunasan faktur FIFO).</p>
  <h4>Batas Cakupan</h4>
  <p>Di luar cakupan: teknik window function SQL untuk agregasi berjalan (Buku 01).</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan pemahaman sebelum membahas Cursor eksplisit pada subbab C.</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis loop <code>WHILE</code> untuk memperbarui jutaan baris satu per satu padahal cukup dengan 1 pernyataan <code>UPDATE</code>.</p>
  <p><strong>Sumber:</strong> PostgreSQL Docs (current), Bab 41 (PL/pgSQL - SQL Procedural Language), https://www.postgresql.org/docs/current/plpgsql.html. Oracle Database PL/SQL Language Reference (21c/23ai), Bab 1 & Bab 8-9 (PL/SQL Subprograms & Triggers).</p>
  </details>
  <details>
  <summary><h3>C. Cursor Eksplisit dan Penghematan Memori pada Data Besar</h3></summary>
  <p><strong>Catatan:</strong> Mengambil hasil kueri secara bertahap (chunk/fetch) agar RAM server tidak habis saat memproses jutaan baris.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu menggunakan cursor eksplisit beserta siklus <code>OPEN -> FETCH -> CLOSE</code> (atau <code>BULK COLLECT LIMIT</code> di Oracle).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Cursor standar langsung membaca ke RAM jika dipaksa menjadi array penuh; cursor eksplisit memungkinkan pengambilan bertahap per <code>N</code> baris (mis. 1.000 baris per fetch).</li>
    <li>Di Oracle, kombinasi <code>BULK COLLECT ... LIMIT 1000</code> dan <code>FORALL</code> memangkas context switch antara mesin PL/SQL dan mesin SQL secara drastis.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Batas memori: menarik 1.000.000 baris sekaligus (@500 B = 500 MB per sesi) vs menarik per batch 1.000 baris (@500 B = 0,5 MB per sesi -> hemat 99,9% RAM).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Deklarasikan cursor berparameter. 2) Buka cursor (<code>OPEN</code>). 3) Ambil per batch kecil (<code>FETCH</code>) dalam loop hingga habis (<code>NOT FOUND</code> / <code>%NOTFOUND</code>). 4) Selalu tutup cursor (<code>CLOSE</code>).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pekerjaan ekspor 500.000 baris memakai ukuran batch 2.000 baris membutuhkan tepat <code>500.000 / 2.000 = 250</code> siklus fetch dengan jejak memori tetap di bawah 2 MB. Latihan: Apa dampak bila cursor eksplisit dibuka dalam suatu proses panjang tetapi lupa ditutup? Jawaban: Kebocoran memori dan penahanan sumber daya cursor server hingga batas <code>open_cursors</code> terlampaui.</p>
  <h4>Batas Cakupan</h4>
  <p>Di luar cakupan: fitur scrollable cursor di sisi klien aplikasi.</p>
  <h4>Keterkaitan</h4>
  <p>Digunakan pada Stored Procedure pemrosesan batch pada Bab 9.</p>
  <h4>Kesalahan umum</h4>
  <p>Menarik jutaan baris ke dalam satu koleksi memori PL/SQL tanpa klausa <code>LIMIT</code>.</p>
  <p><strong>Sumber:</strong> PostgreSQL Docs (current), Bab 41 (PL/pgSQL - SQL Procedural Language), https://www.postgresql.org/docs/current/plpgsql.html. Oracle Database PL/SQL Language Reference (21c/23ai), Bab 1 & Bab 8-9 (PL/SQL Subprograms & Triggers).</p>
  </details>
  <details>
  <summary><h3>D. Blok EXCEPTION: Menangkap Galat Spesifik dan SAVEPOINT Tersembunyi</h3></summary>
  <p><strong>Catatan:</strong> Memahami mekanisme penanganan error dan biaya internal subtransaksi di PostgreSQL.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu menulis blok <code>EXCEPTION</code> yang presisi tanpa menelan error tak terduga.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Tangkap kode error spesifik seperti <code>unique_violation</code> (PG) / <code>DUP_VAL_ON_INDEX</code> (Oracle) atau <code>no_data_found</code>, jangan selalu <code>WHEN OTHERS</code> secara buta.</li>
    <li>Di PostgreSQL, setiap blok <code>BEGIN ... EXCEPTION ... END</code> secara internal menciptakan sebuah <em>subtransaksi (savepoint)</em>.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Biaya subtransaksi PG: menjalankan blok <code>EXCEPTION</code> di dalam loop 100.000 iterasi menciptakan 100.000 sub-XID yang memicu lonjakan overhead dan risiko suboverflow!</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Jangan menaruh blok <code>EXCEPTION</code> di dalam loop iterasi besar jika bisa diganti cek kondisional atau <code>ON CONFLICT</code>. 2) Selalu catat pesan dan <code>SQLSTATE</code> asli saat menangani <code>WHEN OTHERS</code>.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Menyisipkan 10.000 baris dengan blok <code>EXCEPTION WHEN unique_violation</code> di dalam loop menghasilkan 10.000 subtransaksi; menggantinya dengan pengecekan atau upsert set-based memangkas subtransaksi dari 10.000 menjadi 0. Latihan: Apa bahaya menggunakan <code>EXCEPTION WHEN OTHERS THEN NULL;</code>? Jawaban: Seluruh error serius (seperti disk penuh atau pelanggaran foreign key) ditelan diam-diam sehingga data rusak tanpa jejak.</p>
  <h4>Batas Cakupan</h4>
  <p>Di luar cakupan: arsitektur subtransaksi WAL secara mendalam (Buku 04).</p>
  <h4>Keterkaitan</h4>
  <p>Berkaitan dengan keamanan penanganan error pada Bab 16 dan Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis <code>EXCEPTION WHEN OTHERS THEN RETURN NULL;</code> untuk menyembunyikan bug kueri.</p>
  <p><strong>Sumber:</strong> PostgreSQL Docs (current), Bab 41 (PL/pgSQL - SQL Procedural Language), https://www.postgresql.org/docs/current/plpgsql.html. Oracle Database PL/SQL Language Reference (21c/23ai), Bab 1 & Bab 8-9 (PL/SQL Subprograms & Triggers).</p>
  </details>
  <details>
  <summary><h3>E. Melempar Error Terstruktur untuk Validasi Bisnis</h3></summary>
  <p><strong>Catatan:</strong> Mengirimkan kode dan pesan kesalahan yang mudah dibaca oleh lapisan aplikasi pemanggil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu melempar error dengan <code>ERRCODE</code>/<code>MESSAGE</code>/<code>HINT</code> yang konsisten.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Gunakan pesan kesalahan yang memuat konteks ID dan batas aturan yang dilanggar.</li>
    <li>Di PostgreSQL, gunakan <code>RAISE EXCEPTION USING ERRCODE = 'P0001', MESSAGE = ..., HINT = ...</code>; di Oracle, gunakan <code>RAISE_APPLICATION_ERROR(-20xxx, ...)</code>.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Rentang kode aman: Oracle menyediakan <code>-20000</code> s.d. <code>-20999</code> untuk aplikasi; PostgreSQL menyediakan kelas <code>P0</code>/<code>U0</code> khusus pengguna.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Tetapkan daftar kode error bisnis tim (mis. -20001 untuk saldo kurang, -20002 untuk stok habis). 2) Lempar error dari Procedure/Trigger dengan format seragam agar API bisa memetakannya ke HTTP 400/422.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Daripada pesan generik "Error", fungsi melempar kode <code>P0001</code> dengan pesan "Stok SKU-99 tersisa 2, diminta 5". Aplikasi langsung memetakan kode <code>P0001</code> ke HTTP 422 Unprocessable Entity. Latihan: Rentang nomor kode berapakah yang dicadangkan Oracle untuk <code>RAISE_APPLICATION_ERROR</code> aplikasi? Jawaban: <code>-20000</code> hingga <code>-20999</code>.</p>
  <h4>Batas Cakupan</h4>
  <p>Di luar cakupan: konvensi status HTTP REST API secara keseluruhan.</p>
  <h4>Keterkaitan</h4>
  <p>Digunakan kembali pada validasi Trigger di Bab 11 dan studi kasus Bab 17.</p>
  <h4>Kesalahan umum</h4>
  <p>Melempar pesan error statis tanpa menyertakan nilai atau ID baris penyebab kegagalan.</p>
  <p><strong>Sumber:</strong> PostgreSQL Docs (current), Bab 41 (PL/pgSQL - SQL Procedural Language), https://www.postgresql.org/docs/current/plpgsql.html. Oracle Database PL/SQL Language Reference (21c/23ai), Bab 1 & Bab 8-9 (PL/SQL Subprograms & Triggers).</p>
  </details>
</details>
<details>
<summary><h2>Bab 7: User-Defined Functions (UDF): Scalar, Table-Valued, dan Parameter IN/OUT</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas pembuatan fungsi terpakai ulang yang dapat disisipkan langsung ke dalam ekspresi SQL.</p>
  <details>
  <summary><h3>A. Scalar Function: Mengembalikan Nilai Tunggal dalam Ekspresi SQL</h3></summary>
  <p><strong>Catatan:</strong> Membuat fungsi yang menerima masukan dan mengembalikan satu nilai skalar (angka, teks, boolean, tanggal).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu menulis Scalar Function bersih untuk kalkulasi bisnis yang sering berulang.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Scalar function dapat dipanggil di daftar <code>SELECT</code>, klausa <code>WHERE</code>, maupun definisi View.</li>
    <li>Di PostgreSQL, dapat ditulis dalam bahasa <code>SQL</code> murni (sering bisa di-inline oleh optimizer) atau <code>PL/pgSQL</code>.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Keunggulan fungsi bahasa <code>SQL</code> murni: untuk ekspresi tunggal, optimizer PostgreSQL mampu melakukan <em>inlining</em> sehingga tidak ada overhead pemanggilan fungsi per baris!</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Pilih bahasa <code>SQL</code> murni bila logika cukup 1 ekspresi atau 1 kueri. 2) Gunakan <code>PL/pgSQL</code> bila butuh variabel, percabangan bertingkat, atau eksepsi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Fungsi <code>hitung_ppn(p_harga NUMERIC, p_tarif NUMERIC DEFAULT 0.11)</code> mengembalikan <code>ROUND(p_harga * p_tarif, 2)</code>. Pada harga Rp250.000 dengan tarif default 11%, hasilnya tepat Rp27.500. Jika ditulis dalam <code>LANGUAGE sql</code>, pada 100.000 baris ia di-inline langsung tanpa context switch per baris. Latihan: Kapan fungsi bahasa <code>SQL</code> murni lebih disarankan daripada <code>PL/pgSQL</code>? Jawaban: Saat logika dapat ditulis dalam satu ekspresi SQL sederhana karena mendukung inlining optimizer.</p>
  <h4>Batas Cakupan</h4>
  <p>Di luar cakupan: fungsi agregat kustom atau fungsi C.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi dasar bagi optimasi volatilitas pada Bab 8.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai PL/pgSQL untuk fungsi 1 baris sederhana lalu memanggilnya di klausa <code>WHERE</code> tabel berjuta-juta baris tanpa indeks fungsional.</p>
  <p><strong>Sumber:</strong> PostgreSQL Docs (current), Bab 41 (PL/pgSQL - SQL Procedural Language), https://www.postgresql.org/docs/current/plpgsql.html. Silberschatz et al. (2020), Database System Concepts ed. ke-7, Bab 4.2 (Views) & Bab 5.2-5.3 (Functions, Procedures, Triggers).</p>
  </details>
  <details>
  <summary><h3>B. Table-Valued Function (RETURNS TABLE / Pipelined Table Function)</h3></summary>
  <p><strong>Catatan:</strong> Mengembalikan himpunan baris seperti tabel dinamis yang bisa menerima parameter.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu merancang fungsi berparameter yang dapat di-JOIN seperti halnya tabel biasa.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Berbeda dengan View yang tidak menerima parameter, Table-Valued Function (<code>RETURNS TABLE(...)</code> atau <code>SETOF</code> di PG; <code>PIPELINED</code> di Oracle) mengembalikan set baris berdasarkan argumen masukan.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pola pemanggilan: <code>SELECT * FROM fn_mutasi_bulanan(101, '2026-12-01');</code>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Definisikan daftar kolom keluaran pada <code>RETURNS TABLE(kol1 tipe1, ...)</code>. 2) Isi keluaran dengan <code>RETURN QUERY SELECT ...</code> (PostgreSQL) atau <code>PIPE ROW(...)</code> (Oracle). 3) Hindari menggabungkan fungsi tabel dengan jutaan baris bila View/CTE biasa lebih mudah dioptimalkan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Fungsi <code>fn_rekap_cabang(p_bulan DATE)</code> menerima 1 parameter tanggal dan mengembalikan 25 baris (1 per cabang) berisi <code>id_cabang, total_trx, omzet</code>. Aplikasi dapat langsung memfilternya memakai <code>WHERE omzet > 100000000</code>. Latihan: Apa keunggulan utama Table-Valued Function dibanding View standar? Jawaban: Dapat menerima parameter input dinamis untuk menyaring atau menghitung sebelum hasil dikembalikan.</p>
  <h4>Batas Cakupan</h4>
  <p>Di luar cakupan: kueri CTE rekursif standar (Buku 01).</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi fleksibilitas pelaporan yang belum tercakup oleh View pada Bab 2.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai fungsi tabel di dalam <code>CROSS JOIN</code> pada jutaan baris saat kueri SQL murni sebenarnya jauh lebih cepat.</p>
  <p><strong>Sumber:</strong> PostgreSQL Docs (current), Bab 41 (PL/pgSQL - SQL Procedural Language), https://www.postgresql.org/docs/current/plpgsql.html. Oracle Database PL/SQL Language Reference (21c/23ai), Bab 1 & Bab 8-9 (PL/SQL Subprograms & Triggers).</p>
  </details>
  <details>
  <summary><h3>C. Mode Parameter: IN, OUT, INOUT, dan Nilai Default</h3></summary>
  <p><strong>Catatan:</strong> Mengatur arah aliran data antara pemanggil dan subprogram.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu menggunakan parameter <code>IN</code>, <code>OUT</code>, dan <code>INOUT</code> secara tepat.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li><code>IN</code> (default): nilai masuk dibaca saja, tidak bisa diubah untuk pemanggil.</li>
    <li><code>OUT</code>: parameter keluaran (di PostgreSQL otomatis mengubah signature kembalian fungsi menjadi record jika > 1 OUT).</li>
    <li><code>INOUT</code>: menerima nilai awal sekaligus mengembalikan nilai yang sudah dimodifikasi.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Aturan parameter default: seluruh parameter yang memiliki nilai <code>DEFAULT</code> harus diletakkan setelah parameter wajib tanpa default.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Gunakan <code>IN</code> untuk semua input murni. 2) Gunakan <code>OUT</code> atau <code>RETURNS TABLE</code> bila perlu mengembalikan lebih dari satu nilai ringkasan. 3) Berikan <code>DEFAULT</code> pada parameter opsional di posisi paling kanan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Fungsi <code>hitung_diskon_pajak(p_subtotal IN NUMERIC, p_diskon OUT NUMERIC, p_total OUT NUMERIC)</code> dengan masukan Rp1.000.000 dan diskon 10% mengembalikan 2 nilai sekaligus: <code>p_diskon = 100.000</code> dan <code>p_total = 900.000</code>. Latihan: Bolehkah meletakkan parameter <code>p_diskon NUMERIC DEFAULT 0</code> di posisi pertama sebelum parameter wajib <code>p_subtotal NUMERIC</code>? Jawaban: Tidak, parameter ber-nilai default harus berada di bagian akhir.</p>
  <h4>Batas Cakupan</h4>
  <p>Di luar cakupan: overloading fungsi yang membingungkan pemanggil.</p>
  <h4>Keterkaitan</h4>
  <p>Berlaku pula pada parameter Stored Procedure di Bab 9.</p>
  <h4>Kesalahan umum</h4>
  <p>Membuat terlalu banyak versi overload fungsi dengan jumlah parameter hampir mirip sehingga memicu error pemanggilan ambigu.</p>
  <p><strong>Sumber:</strong> PostgreSQL Docs (current), Bab 41 (PL/pgSQL - SQL Procedural Language), https://www.postgresql.org/docs/current/plpgsql.html. Oracle Database PL/SQL Language Reference (21c/23ai), Bab 1 & Bab 8-9 (PL/SQL Subprograms & Triggers).</p>
  </details>
  <details>
  <summary><h3>D. Side Effect dalam Function dan Batas Mutasi di Oracle vs PostgreSQL</h3></summary>
  <p><strong>Catatan:</strong> Memahami aturan mengapa Function yang dipanggil di dalam SELECT umumnya dilarang mengubah tabel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu memisahkan fungsi baca murni dari prosedur pengubah data.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Di <strong>Oracle</strong>, Function yang dipanggil di dalam pernyataan <code>SELECT</code> dilarang keras menjalankan DML (<code>INSERT/UPDATE/DELETE</code>) atau mengakhiri transaksi (<code>COMMIT/ROLLBACK</code>) karena merusak konsistensi baca.</li>
    <li>Di <strong>PostgreSQL</strong>, fungsi bertipe <code>VOLATILE</code> secara teknis boleh melakukan DML, tetapi jika dipanggil dalam <code>SELECT</code> berisiko dieksekusi tak terduga jumlah kalinya tergantung rencana optimizer.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Aturan emas: setiap Function yang dimaksudkan untuk dipakai di dalam <code>SELECT</code> atau <code>WHERE</code> harus bebas efek samping (<em>pure / read-only</em>).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Jaga fungsi pembacaan agar murni membaca atau menghitung. 2) Pindahkan operasi <code>INSERT/UPDATE/DELETE</code> ke dalam Stored Procedure atau fungsi mutasi khusus yang dipanggil terpisah.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sebuah fungsi penghitung diskon ternyata diam-diam menulis ke tabel <code>log_akses</code> tiap kali dipanggil. Saat dipanggil dalam <code>SELECT ... FROM produk LIMIT 10</code>, tergantung urutan filter dan sort optimizer, log bisa tercatat 10 kali atau 5.000 kali! Latihan: Apa yang dilakukan Oracle jika fungsi berisi perintah <code>UPDATE</code> dipanggil di dalam kueri <code>SELECT</code>? Jawaban: Oracle langsung menolak eksekusi dengan error (ORA-14551).</p>
  <h4>Batas Cakupan</h4>
  <p>Di luar cakupan: pragma <code>AUTONOMOUS_TRANSACTION</code> Oracle yang hanya untuk kasus log audit khusus.</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan dasar sebelum membahas kategori volatilitas di Bab 8.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyelipkan perintah <code>INSERT/UPDATE</code> ke dalam fungsi yang dipanggil dari daftar kolom <code>SELECT</code>.</p>
  <p><strong>Sumber:</strong> Oracle Database PL/SQL Language Reference (21c/23ai), Bab 1 & Bab 8-9 (PL/SQL Subprograms & Triggers). PostgreSQL Docs (current), Bab 41 (PL/pgSQL - SQL Procedural Language), https://www.postgresql.org/docs/current/plpgsql.html.</p>
  </details>
  <details>
  <summary><h3>E. Fungsi Kustom pada Constraint CHECK dan Indeks Ekspresi</h3></summary>
  <p><strong>Catatan:</strong> Memahami syarat ketat agar UDF boleh dipakai di dalam definisi tabel atau indeks.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu menjelaskan alasan hanya fungsi deterministik/immutable yang diizinkan pada indeks dan kolom turunan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Indeks B-Tree dan kolom tergenerasi membutuhkan hasil fungsi yang <strong>100% deterministik</strong> sepanjang waktu.</li>
    <li>Jika fungsi bergantung pada zona waktu atau nilai tabel lain, indeksnya akan langsung rusak saat waktu berubah.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Syarat mutlak: wajib bersifat <code>IMMUTABLE</code> (PostgreSQL) atau <code>DETERMINISTIC</code> (Oracle).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Uji apakah hasil fungsi selalu identik untuk masukan yang sama selamanya. 2) Hindari membaca tabel lain atau memanggil <code>NOW()</code> di dalam fungsi indeks.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Fungsi <code>normalisasi_telp(p_telp TEXT)</code> mengubah <code>'0812-345'</code> menjadi <code>'+62812345'</code>. Karena hasilnya hanya bergantung pada teks input dan selalu sama selamanya, ia sah ditandai <code>IMMUTABLE</code> dan dapat dipakai pada expression index untuk pencarian cepat. Latihan: Mengapa fungsi <code>hitung_umur(tgl_lahir)</code> tidak boleh ditandai <code>IMMUTABLE</code>? Jawaban: Karena hasilnya berubah seiring bertambahnya tanggal hari ini (bergantung pada <code>CURRENT_DATE</code>).</p>
  <h4>Batas Cakupan</h4>
  <p>Di luar cakupan: struktur indeks ekspresi B-Tree (Buku 03).</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan langsung dengan kategori volatilitas pada Bab 8.</p>
  <h4>Kesalahan umum</h4>
  <p>Memaksa memberi label <code>IMMUTABLE</code> pada fungsi yang membaca <code>NOW()</code> atau tabel konfigurasi hanya agar bisa dibuatkan indeks.</p>
  <p><strong>Sumber:</strong> PostgreSQL Docs (current), Bab 36.7 (Function Volatility Categories), https://www.postgresql.org/docs/current/xfunc-volatility.html. Oracle Database PL/SQL Language Reference (21c/23ai), Bab 1 & Bab 8-9 (PL/SQL Subprograms & Triggers).</p>
  </details>
</details>
<details>
<summary><h2>Bab 8: Volatilitas Fungsi (IMMUTABLE, STABLE, VOLATILE) dan Dampak Optimasi</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengupas label volatilitas yang menentukan seberapa sering optimizer mengeksekusi ulang fungsi.</p>
  <details>
  <summary><h3>A. Kategori IMMUTABLE (PostgreSQL) dan DETERMINISTIC (Oracle)</h3></summary>
  <p><strong>Catatan:</strong> Menandai fungsi matematika atau manipulasi string murni yang hasilnya abadi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu mengidentifikasi fungsi yang aman diberi label <code>IMMUTABLE</code>.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li><strong>IMMUTABLE</strong>: tidak boleh mengubah basis data dan dijamin selalu mengembalikan hasil yang persis sama untuk argumen masukan yang sama, kapan pun dipanggil.</li>
    <li>Optimizer dapat mengevaluasi fungsi berargumen konstanta <strong>satu kali saja</strong> saat perencanaan kueri (constant folding).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Penghematan eksekusi: pada kueri 1.000.000 baris dengan kondisi <code>WHERE id = decode_kode('A10')</code>, fungsi <code>IMMUTABLE</code> hanya dipanggil <strong>1 kali</strong> saat planning, bukan 1.000.000 kali!</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Pastikan tidak ada pembacaan tabel, tidak ada panggilan <code>RANDOM()</code>, <code>NOW()</code>, atau pengaturan sesi. 2) Tandai secara eksplisit <code>IMMUTABLE</code> (default PG adalah <code>VOLATILE</code>!).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Fungsi <code>format_npwp(p_angka TEXT)</code> hanya menyisipkan titik dan tanda hubung pada 15/16 digit input. Pada pemindaian 500.000 baris, memanggil dengan konstanta dan label <code>IMMUTABLE</code> memangkas evaluasi dari 500.000 kali menjadi 1 kali (hemat 99,9998% panggilan). Latihan: Apa nilai volatilitas default di PostgreSQL jika pembuat fungsi lupa menuliskannya? Jawaban: <code>VOLATILE</code>.</p>
  <h4>Batas Cakupan</h4>
  <p>Di luar cakupan: detail kostum estimator biaya planner.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan syarat fungsi indeks dari Bab 7E.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa menulis kata kunci <code>IMMUTABLE</code> pada fungsi murni sehingga PostgreSQL memperlakukannya sebagai <code>VOLATILE</code> dan gagal memanfaatkan indeks.</p>
  <p><strong>Sumber:</strong> PostgreSQL Docs (current), Bab 36.7 (Function Volatility Categories), https://www.postgresql.org/docs/current/xfunc-volatility.html.</p>
  </details>
  <details>
  <summary><h3>B. Kategori STABLE: Konsisten Dalam Satu Pernyataan SQL</h3></summary>
  <p><strong>Catatan:</strong> Memahami fungsi pembacaan tabel atau fungsi waktu transaksi yang aman dioptimalkan per kueri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu membedakan kapan fungsi harus bertipe <code>STABLE</code> alih-alih <code>IMMUTABLE</code> atau <code>VOLATILE</code>.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li><strong>STABLE</strong>: tidak boleh mengubah basis data, dan dijamin mengembalikan hasil sama untuk argumen sama <em>di dalam satu pernyataan tabel scan</em>.</li>
    <li>Cocok untuk fungsi yang membaca tabel referensi atau memakai <code>CURRENT_TIMESTAMP / transaction_timestamp()</code>.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Manfaat besar <code>STABLE</code>: optimizer mengizinkan fungsi ini dipakai bersama <strong>Index Scan</strong> bila argumennya konstanta atau berasal dari tabel luar!</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Gunakan <code>STABLE</code> untuk fungsi lookup nilai tukar atau batas usia terhadap <code>CURRENT_DATE</code>. 2) Jangan pernah memakai <code>STABLE</code> jika fungsi melakukan <code>INSERT/UPDATE/DELETE</code>.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Fungsi <code>batas_bulan_lalu()</code> mengembalikan <code>date_trunc('month', CURRENT_DATE) - INTERVAL '1 month'</code>. Karena <code>CURRENT_DATE</code> tetap sama selama 1 kueri berjalan, menandainya <code>STABLE</code> memungkinkan kueri <code>WHERE tgl >= batas_bulan_lalu()</code> memakai indeks pada kolom <code>tgl</code> (memindai 30.000 baris bulan lalu alih-alih full scan 3.000.000 baris). Latihan: Mengapa fungsi tersebut tidak boleh ditandai <code>IMMUTABLE</code>? Jawaban: Karena hasilnya bergantung pada tanggal hari ini yang berubah setiap hari.</p>
  <h4>Batas Cakupan</h4>
  <p>Di luar cakupan: isolasi snapshot per pernyataan (Buku 04).</p>
  <h4>Keterkaitan</h4>
  <p>Menjelaskan kesenjangan performa paling sering antara fungsi default <code>VOLATILE</code> vs <code>STABLE</code>.</p>
  <h4>Kesalahan umum</h4>
  <p>Membiarkan fungsi lookup tanggal atau kurs memakai default <code>VOLATILE</code> sehingga indeks pada kolom tanggal diabaikan.</p>
  <p><strong>Sumber:</strong> PostgreSQL Docs (current), Bab 36.7 (Function Volatility Categories), https://www.postgresql.org/docs/current/xfunc-volatility.html.</p>
  </details>
  <details>
  <summary><h3>C. Kategori VOLATILE: Wajib untuk Mutasi, RANDOM(), dan clock_timestamp()</h3></summary>
  <p><strong>Catatan:</strong> Mengetahui kapan optimizer dilarang meng-cache atau melewatkan pemanggilan fungsi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu mengenali fungsi yang wajib bertipe <code>VOLATILE</code> agar kebenaran hasil tetap terjaga.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li><strong>VOLATILE</strong> (default PostgreSQL): fungsi boleh mengubah basis data atau mengembalikan hasil berbeda bahkan dalam satu baris dan satu kueri yang sama.</li>
    <li>Optimizer tidak akan melakukan constant folding dan wajib mengevaluasi ulang fungsi pada setiap baris.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Contoh wajib <code>VOLATILE</code>: <code>random()</code>, <code>gen_random_uuid()</code>, <code>nextval()</code> sequence, <code>clock_timestamp()</code>, dan fungsi yang melakukan DML.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Gunakan <code>VOLATILE</code> jika fungsi memang bertujuan menghasilkan nilai baru per baris atau menulis ke tabel. 2) Hindari menaruh fungsi <code>VOLATILE</code> di sebelah kanan perbandingan kolom terindeks pada tabel besar.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Menghasilkan token unik untuk 1.000 baris lewat <code>UPDATE kupon SET kode = buat_kode_acak()</code>. Karena <code>buat_kode_acak()</code> bertipe <code>VOLATILE</code>, 1.000 baris mendapat 1.000 kode acak berbeda. Jika keliru ditandai <code>STABLE</code> atau <code>IMMUTABLE</code>, optimizer bisa mengevaluasi 1 kali saja sehingga seluruh 1.000 baris mendapat kode kembar yang sama! Latihan: Apa yang terjadi jika fungsi pemanggil <code>nextval('seq_id')</code> salah ditandai <code>IMMUTABLE</code>? Jawaban: Seluruh baris dalam satu kueri berisiko menerima nomor urut yang sama.</p>
  <h4>Batas Cakupan</h4>
  <p>Di luar cakupan: generator bilangan acak kriptografis.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi tiga kategori volatilitas PostgreSQL.</p>
  <h4>Kesalahan umum</h4>
  <p>Salah memberi label <code>STABLE/IMMUTABLE</code> pada fungsi penghasil UUID atau pembaca <code>clock_timestamp()</code>.</p>
  <p><strong>Sumber:</strong> PostgreSQL Docs (current), Bab 36.7 (Function Volatility Categories), https://www.postgresql.org/docs/current/xfunc-volatility.html.</p>
  </details>
  <details>
  <summary><h3>D. Dampak Volatilitas terhadap Rencana Eksekusi Paralel dan Inlining</h3></summary>
  <p><strong>Catatan:</strong> Memahami hubungan label volatilitas dengan kemampuan RDBMS menjalankan kueri secara paralel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu mengecek syarat <code>PARALLEL SAFE</code> bersama volatilitas fungsi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Selain volatilitas, PostgreSQL memiliki label paralelisme: <code>PARALLEL SAFE</code>, <code>PARALLEL RESTRICTED</code>, dan <code>PARALLEL UNSAFE</code> (default!).</li>
    <li>Fungsi yang melakukan mutasi atau mengubah state sesi wajib <code>PARALLEL UNSAFE</code>; fungsi kalkulasi murni <code>IMMUTABLE</code> sebaiknya ditandai <code>PARALLEL SAFE</code> agar kueri analitik tetap bisa berjalan paralel di banyak inti CPU.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Dampak performa: 1 fungsi bertipe <code>PARALLEL UNSAFE</code> (default) di dalam kueri 10 juta baris memaksa seluruh rencana eksekusi turun menjadi 1 worker (serial)!</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Evaluasi apakah fungsi baca murni tidak menyentuh state sesi/tabel sementara/DML. 2) Tambahkan <code>PARALLEL SAFE</code> bersamaan dengan <code>IMMUTABLE</code> atau <code>STABLE</code>.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Kueri agregasi 10 juta baris memakai 4 worker paralel (selesai dalam 1,2 detik). Setelah pengembang menyelipkan UDF <code>format_kode()</code> yang lupa diberi <code>PARALLEL SAFE</code>, kueri turun ke 1 core dan melambat menjadi 4,5 detik (3,75x lebih lambat). Menambahkan <code>IMMUTABLE PARALLEL SAFE</code> memulihkan waktu kembali ke 1,2 detik. Latihan: Apa label paralelisme default jika tidak dituliskan saat membuat fungsi PostgreSQL? Jawaban: <code>PARALLEL UNSAFE</code>.</p>
  <h4>Batas Cakupan</h4>
  <p>Di luar cakupan: penyetelan parameter <code>max_parallel_workers</code> (Buku 03).</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan prinsip efisiensi sebelum masuk ke Stored Procedure pada Bab 9.</p>
  <h4>Kesalahan umum</h4>
  <p>Menandai fungsi mutasi tabel sebagai <code>PARALLEL SAFE</code> (berbahaya dan memicu error runtime saat dijalankan paralel).</p>
  <p><strong>Sumber:</strong> PostgreSQL Docs (current), Bab 36.7 (Function Volatility Categories), https://www.postgresql.org/docs/current/xfunc-volatility.html.</p>
  </details>
  <details>
  <summary><h3>E. Ringkasan Matriks Pengaturan Volatilitas dan Paralelisme</h3></summary>
  <p><strong>Catatan:</strong> Panduan cepat memilih kombinasi label paling aman dan optimal saat membuat Function.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu menentukan kombinasi <code>IMMUTABLE/STABLE/VOLATILE</code> dan status paralelisme dari fungsi apa pun.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kalkulasi murni tanpa tabel/waktu: <code>IMMUTABLE PARALLEL SAFE</code>.</li>
    <li>Baca tabel referensi atau tanggal transaksi saat ini: <code>STABLE PARALLEL SAFE</code>.</li>
    <li>Penghasil nilai acak/sequence/mutasi tabel: <code>VOLATILE PARALLEL UNSAFE</code>.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Aturan audit: tidak boleh ada fungsi baca murni di klausa <code>WHERE</code> yang dibiarkan bertipe default <code>VOLATILE</code>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Tentukan sifat deterministik fungsi. 2) Pasangkan dengan label paralelisme yang sesuai. 3) Uji dengan kueri pada tabel sampel berindeks.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dari 12 fungsi baru di modul akuntansi: 4 fungsi pembulatan/format teks diberi <code>IMMUTABLE PARALLEL SAFE</code>, 6 fungsi lookup kurs/tarif diberi <code>STABLE PARALLEL SAFE</code>, dan 2 fungsi generator nomor seri diberi <code>VOLATILE PARALLEL UNSAFE</code>. Latihan: Kombinasi label apa yang tepat untuk fungsi pembaca tarif PPN aktif dari tabel <code>pengaturan_pajak</code>? Jawaban: <code>STABLE PARALLEL SAFE</code>.</p>
  <h4>Batas Cakupan</h4>
  <p>Di luar cakupan: kompilasi JIT LLVM.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup seluruh bab User-Defined Function sebelum masuk ke Stored Procedure di Bab 9.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyalin templat fungsi yang sama tanpa memperbarui label volatilitas dan paralelismenya.</p>
  <p><strong>Sumber:</strong> PostgreSQL Docs (current), Bab 36.7 (Function Volatility Categories), https://www.postgresql.org/docs/current/xfunc-volatility.html.</p>
  </details>
</details>
<details>
<summary><h2>Bab 9: Stored Procedure: Perbedaan dengan Function serta Kontrol Transaksi Internal</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas subprogram yang dirancang khusus untuk menjalankan proses bisnis lengkap termasuk manajemen COMMIT/ROLLBACK.</p>
  <details>
  <summary><h3>A. Stored Procedure vs Function: Kontrak Pemanggilan dan Nilai Kembali</h3></summary>
  <p><strong>Catatan:</strong> Memahami alasan PostgreSQL memisahkan <code>CREATE PROCEDURE</code> dari <code>CREATE FUNCTION</code>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu memilih antara Procedure dan Function sesuai kebutuhan pemanggilan dan transaksi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li><strong>Function</strong>: dipanggil di dalam SQL (<code>SELECT</code>), wajib mengembalikan nilai (atau void), berjalan di dalam transaksi pemanggil dan <strong>dilarang</strong> melakukan <code>COMMIT/ROLLBACK</code> internal.</li>
    <li><strong>Stored Procedure</strong>: dipanggil berdiri sendiri via <code>CALL nama_proc(...)</code>, tidak mengembalikan himpunan baris seperti tabel (hanya parameter <code>OUT/INOUT</code>), dan <strong>diizinkan</strong> mengatur <code>COMMIT/ROLLBACK</code> internal untuk pekerjaan batch.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Perbedaan kunci: butuh hasil di tengah <code>SELECT</code> -> <code>Function</code>; butuh manajemen transaksi per batch atau alur kerja prosedural -> <code>Procedure</code>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Gunakan Procedure untuk proses mutasi terenkapsulasi (seperti transfer saldo, tutup buku, arsip bertahap). 2) Panggil dengan <code>CALL</code>.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Proses penghapusan 1.000.000 log lama tidak mungkin dilakukan di dalam Function karena seluruh 1 juta baris terkunci dalam 1 transaksi raksasa. Dengan Stored Procedure, ia dapat memproses 10.000 baris lalu <code>COMMIT</code> sebanyak 100 kali! Latihan: Mengapa Function tidak boleh menjalankan <code>COMMIT</code> di dalamnya ketika dipanggil lewat <code>SELECT</code>? Jawaban: Karena pernyataan <code>SELECT</code> itu sendiri sedang berada di tengah transaksi aktif dan penguncian snapshot.</p>
  <h4>Batas Cakupan</h4>
  <p>Di luar cakupan: isolasi transaksi dan MVCC (Buku 04).</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan perbandingan arsitektur dari Bab 1 dan Bab 7.</p>
  <h4>Kesalahan umum</h4>
  <p>Membuat Function berkembalikan void hanya karena kebiasaan lama PostgreSQL sebelum versi 11 padahal butuh kontrol batch transaksi.</p>
  <p><strong>Sumber:</strong> PostgreSQL Docs (current), Bab 41 (PL/pgSQL - SQL Procedural Language), https://www.postgresql.org/docs/current/plpgsql.html. Oracle Database PL/SQL Language Reference (21c/23ai), Bab 1 & Bab 8-9 (PL/SQL Subprograms & Triggers).</p>
  </details>
  <details>
  <summary><h3>B. Kontrol Transaksi di Dalam Stored Procedure (COMMIT dan ROLLBACK Per Batch)</h3></summary>
  <p><strong>Catatan:</strong> Memecah pekerjaan raksasa menjadi transaksi-transaksi kecil agar tidak memicu bloat atau lock panjang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu menulis loop pemrosesan batch aman dengan <code>COMMIT</code> berkala di dalam Procedure.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Di PostgreSQL (mulai v11) dan Oracle, Stored Procedure tingkat atas (yang tidak dipanggil dari dalam blok transaksi luar atau blok <code>EXCEPTION</code>) dapat menjalankan <code>COMMIT</code> dan <code>ROLLBACK</code> di tengah eksekusi.</li>
    <li>Di PostgreSQL, variabel lokal dan cursor <code>WITH HOLD</code> tetap dipertahankan melampaui batas <code>COMMIT</code>.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Batas ukuran batch sehat: umumnya <code>1.000 - 10.000</code> baris per <code>COMMIT</code> agar WAL tetap ringkas dan lock segera lepas.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Pastikan Procedure dipanggil dalam mode autocommit (tidak di dalam <code>BEGIN</code> luar). 2) Proses N baris per iterasi. 3) Jalankan <code>COMMIT</code> dan jeda singkat (<code>pg_sleep</code> bila perlu) sebelum batch berikutnya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Migrasi data 200.000 baris dengan batch 5.000 baris menjalankan <code>200.000 / 5.000 = 40</code> transaksi pendek. Jika proses terhenti di iterasi ke-25, sebanyak 125.000 baris sudah aman tersimpan dan proses bisa dilanjutkan tanpa mengulang dari 0. Latihan: Apa yang terjadi di PostgreSQL bila <code>CALL proc_batch()</code> dipanggil setelah klien menjalankan <code>BEGIN;</code> secara manual? Jawaban: PostgreSQL menolak perintah <code>COMMIT</code> di dalam Procedure dengan error transaksi tidak valid.</p>
  <h4>Batas Cakupan</h4>
  <p>Di luar cakupan: mekanisme WAL dan vacuum (Buku 04).</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi solusi praktis untuk refactoring data produksi besar.</p>
  <h4>Kesalahan umum</h4>
  <p>Menempatkan <code>COMMIT</code> di dalam blok <code>EXCEPTION</code> di PostgreSQL (tidak diizinkan).</p>
  <p><strong>Sumber:</strong> PostgreSQL Docs (current), Bab 41 (PL/pgSQL - SQL Procedural Language), https://www.postgresql.org/docs/current/plpgsql.html. Oracle Database PL/SQL Language Reference (21c/23ai), Bab 1 & Bab 8-9 (PL/SQL Subprograms & Triggers).</p>
  </details>
  <details>
  <summary><h3>C. Enkapsulasi Logika Bisnis Multi-Langkah dan Parameter OUT</h3></summary>
  <p><strong>Catatan:</strong> Membungkus beberapa mutasi tabel yang harus atomik dalam satu prosedur teruji.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu merancang Stored Procedure dengan validasi, mutasi multi-tabel, dan parameter status keluaran.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Satu panggilan <code>CALL proses_checkout(...)</code> dari aplikasi bisa memvalidasi stok, memotong saldo, membuat header pesanan, menyisipkan detail item, dan mencatat log dalam satu unit rapi.</li>
    <li>Parameter <code>OUT</code> mengembalikan ID transaksi baru atau status ringkas ke pemanggil.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Keuntungan keamanan: aplikasi klien bahkan tidak perlu diberi hak <code>INSERT/UPDATE</code> langsung ke tabel sensitif bila cukup diberi hak <code>EXECUTE</code> pada Procedure!</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Validasi semua input di awal prosedur. 2) Jalankan mutasi dengan urutan kunci konsisten (menghindari deadlock). 3) Kembalikan ID hasil melalui parameter <code>OUT</code>.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Prosedur <code>transfer_dana(p_asal, p_tujuan, p_nominal, OUT p_id_tx)</code> mengunci 2 rekening berurutan, mengecek saldo >= <code>p_nominal</code>, menyisipkan 2 baris jurnal double-entry, dan mengembalikan <code>p_id_tx</code> ke aplikasi dalam 1 round-trip. Latihan: Berapa kali perjalanan jaringan aplikasi-ke-database yang dibutuhkan untuk ke-5 langkah tersebut lewat 1 Stored Procedure? Jawaban: Hanya 1 round-trip.</p>
  <h4>Batas Cakupan</h4>
  <p>Di luar cakupan: teori deadlock dan isolation level (Buku 04).</p>
  <h4>Keterkaitan</h4>
  <p>Mendasari studi kasus perbankan dan ERP di Bab 17.</p>
  <h4>Kesalahan umum</h4>
  <p>Membiarkan Procedure berjalan tanpa validasi input awal lalu berharap database constraint saja yang menangkapnya tanpa pesan bisnis jelas.</p>
  <p><strong>Sumber:</strong> Oracle Database PL/SQL Language Reference (21c/23ai), Bab 1 & Bab 8-9 (PL/SQL Subprograms & Triggers). PostgreSQL Docs (current), Bab 41 (PL/pgSQL - SQL Procedural Language), https://www.postgresql.org/docs/current/plpgsql.html.</p>
  </details>
  <details>
  <summary><h3>D. Oracle Packages: Mengelompokkan Procedure, Function, dan Variabel</h3></summary>
  <p><strong>Catatan:</strong> Mengenal fitur pengorganisasian kode modular khas Oracle Database.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu membedakan bagian <code>PACKAGE SPECIFICATION</code> (antarmuka publik) dan <code>PACKAGE BODY</code> (implementasi privat).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li><strong>Package Specification</strong>: mendeklarasikan prosedur/fungsi/konstanta publik yang boleh dipanggil modul lain.</li>
    <li><strong>Package Body</strong>: memuat implementasi lengkap serta fungsi pembantu (helper) privat yang tersembunyi dari luar.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Keuntungan arsitektural: mengubah implementasi di <code>Package Body</code> tidak membatalkan (invalidate) objek luar selama tanda tangan di <code>Specification</code> tetap sama.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Kelompokkan subprogram berdasarkan domain bisnis (mis. <code>PKG_PENGGAJIAN</code>, <code>PKG_AKUNTANSI</code>). 2) Ekspor hanya prosedur utama di Specification. 3) Simpan helper internal di Body.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sebuah modul ERP Oracle memiliki 20 prosedur publik dan 35 fungsi pembantu privat. Memasukkannya ke dalam 3 Package domain menghilangkan 35 fungsi privat dari ruang nama global dan meminimalkan kompilasi ulang berantai saat bug di helper diperbaiki. Latihan: Di PostgreSQL yang tidak memiliki objek <code>CREATE PACKAGE</code> native, bagaimana cara terdekat mengelompokkan fungsi per domain? Jawaban: Menggunakan <code>SCHEMA</code> terpisah (mis. <code>akuntansi.hitung_pajak()</code>).</p>
  <h4>Batas Cakupan</h4>
  <p>Di luar cakupan: sintaks DDL <code>CREATE SCHEMA</code> dasar (Buku 02).</p>
  <h4>Keterkaitan</h4>
  <p>Menjelaskan perbedaan ekosistem Oracle vs PostgreSQL sesuai Batas Cakupan buku.</p>
  <h4>Kesalahan umum</h4>
  <p>Menaruh puluhan prosedur unrelated ke dalam satu Package raksasa (God Package) ribuan baris.</p>
  <p><strong>Sumber:</strong> Oracle Database PL/SQL Language Reference (21c/23ai), Bab 1 & Bab 8-9 (PL/SQL Subprograms & Triggers).</p>
  </details>
  <details>
  <summary><h3>E. Penamaan, Dokumentasi, dan Pengelolaan Transaksi Caller vs Callee</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan aturan jelas siapa yang bertanggung jawab melakukan COMMIT: pemanggil atau prosedur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu menjaga agar kode Procedure bisa dipanggil bersama prosedur lain dalam satu transaksi utuh.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Sebuah Procedure yang dimaksudkan agar bisa digabung dalam transaksi lebih besar oleh pemanggil sebaiknya <strong>tidak</strong> melakukan <code>COMMIT</code> atau <code>ROLLBACK</code> internal.</li>
    <li>Pisahkan dengan tegas antara <em>Transactional Procedure</em> (untuk orkestrasi batch top-level) dan <em>Composable Procedure</em> (bagian dari transaksi pemanggil).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Aturan komposisi: jika <code>Proc_A</code> memanggil <code>Proc_B</code> dan <code>Proc_B</code> melakukan <code>COMMIT</code> diam-diam, maka kegagalan di langkah akhir <code>Proc_A</code> tidak lagi bisa membatalkan kerja <code>Proc_B</code>!</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Beri awalan/penanda jelas pada prosedur batch top-level (mis. <code>batch_*</code>). 2) Jangan pernah menaruh <code>COMMIT</code> pada prosedur pembantu yang dipanggil oleh prosedur lain.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Tim memiliki prosedur <code>proc_potong_stok</code> dan <code>proc_catat_faktur</code> yang dipanggil berurutan dalam 1 transaksi API. Karena <code>proc_potong_stok</code> tidak melakukan <code>COMMIT</code> internal, ketika <code>proc_catat_faktur</code> gagal validasi, pemotongan stok ikut ter-rollback 100%. Latihan: Apa akibatnya jika <code>proc_potong_stok</code> melakukan <code>COMMIT</code> internal lalu langkah kedua gagal? Jawaban: Stok sudah terlanjur berkurang permanen sementara faktur tidak pernah terbuat.</p>
  <h4>Batas Cakupan</h4>
  <p>Di luar cakupan: orkestrasi Saga lintas layanan (Buku 04).</p>
  <h4>Keterkaitan</h4>
  <p>Menutup seluruh bahasan Function dan Procedure sebelum masuk ke Trigger pada Bab 10.</p>
  <h4>Kesalahan umum</h4>
  <p>Menambahkan <code>COMMIT</code> secara refleks di setiap akhir Stored Procedure tanpa memikirkan komposisi transaksi.</p>
  <p><strong>Sumber:</strong> PostgreSQL Docs (current), Bab 41 (PL/pgSQL - SQL Procedural Language), https://www.postgresql.org/docs/current/plpgsql.html. Oracle Database PL/SQL Language Reference (21c/23ai), Bab 1 & Bab 8-9 (PL/SQL Subprograms & Triggers).</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Arsitektur Trigger: Event, Timing (BEFORE, AFTER, INSTEAD OF), dan Granularitas (ROW vs STATEMENT)</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedah model ECA (Event-Condition-Action) pada trigger relasional, perbedaan BEFORE, AFTER, dan INSTEAD OF, serta pemilihan FOR EACH ROW vs FOR EACH STATEMENT.</p>
  <details>
  <summary><h3>A. Model Event-Condition-Action (ECA) dan Siklus Hidup Trigger</h3></summary>
  <p><strong>Catatan:</strong> Paradigma basis data aktif berbasis aturan ECA.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memahami bagaimana RDBMS mengeksekusi trigger sebagai aturan Event-Condition-Action dalam transaksi DML.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Event: <code>INSERT</code>, <code>UPDATE [OF col]</code>, <code>DELETE</code>, dan <code>TRUNCATE</code> (PostgreSQL).</li>
    <li>Condition: klausa opsional <code>WHEN (...)</code> sebelum pemanggilan fungsi trigger.</li>
    <li>Action: fungsi/prosedur trigger yang ikut <code>COMMIT</code> atau <code>ROLLBACK</code> transaksi pemanggil.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Aturan ECA: saat <em>Event</em> <i>E</i> terjadi pada tabel <i>T</i> dan <em>Condition</em> <i>C</i> bernilai <code>TRUE</code>, <em>Action</em> <i>A</i> dijalankan atomik dalam transaksi aktif.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Buat fungsi trigger (PostgreSQL: <code>RETURNS TRIGGER</code>). 2. Ikatkan via <code>CREATE TRIGGER nama timing event ON tabel FOR EACH ... EXECUTE FUNCTION fn();</code>.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: <code>INSERT</code> ke <code>pesanan(id, total)</code> (Event) dengan <code>WHEN (NEW.total &gt; 10000000)</code> (Condition) menulis ke <code>audit_risiko</code> (Action). Latihan: Sebutkan E, C, dan A untuk aturan audit kenaikan gaji &gt; 20%. Jawaban: E = <code>UPDATE OF gaji ON pegawai</code>; C = <code>WHEN (NEW.gaji &gt; OLD.gaji * 1.20)</code>; A = <code>INSERT INTO log_sdm</code>.</p>
  <h4>Batas Cakupan</h4>
  <p>Membahas model ECA pada trigger DML; tidak membahas DDL dasar pembuatan tabel (Buku 02).</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan Bab 1A dan menjadi dasar Subbab 10B.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira trigger berjalan di transaksi terpisah padahal kegagalan trigger membatalkan pernyataan pemanggil.</p>
  <p><strong>Sumber:</strong> Elmasri &amp; Navathe (2016), <em>Fundamentals of Database Systems</em> (ed. 7), Bab 26 (Active Databases)</p>
  </details>
  <details>
  <summary><h3>B. Timing BEFORE vs AFTER pada Tabel Dasar</h3></summary>
  <p><strong>Catatan:</strong> Pemilihan waktu sebelum atau sesudah penulisan baris dan pemeriksaan constraint.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menentukan kapan memakai <code>BEFORE</code> untuk mengubah <code>NEW</code> dan kapan memakai <code>AFTER</code> untuk audit atau propagasi tabel lain.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Urutan PostgreSQL: <code>BEFORE STATEMENT</code> &rarr; <code>BEFORE ROW</code> &rarr; constraint &rarr; tulis heap/indeks &rarr; <code>AFTER ROW</code> &rarr; <code>AFTER STATEMENT</code>.</li>
    <li><code>BEFORE ROW</code> boleh memodifikasi <code>NEW</code> atau membatalkan baris (<code>RETURN NULL</code>).</li>
    <li><code>AFTER ROW</code> membaca status final baris setelah seluruh constraint lolos.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada timing <code>AFTER</code>, modifikasi <code>NEW.kolom</code> di PostgreSQL diabaikan, sedangkan di Oracle memicu error kompilasi <code>ORA-04084</code>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pakai <code>BEFORE</code> untuk normalisasi nilai <code>NEW</code>. 2. Pakai <code>AFTER</code> untuk audit log atau pembaruan tabel lain.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: <code>INSERT INTO produk(kode) VALUES (' ab-12 ')</code> memicu <code>BEFORE INSERT</code> yang mengisi <code>NEW.kode := UPPER(TRIM(NEW.kode))</code> menjadi <code>'AB-12'</code> sebelum diperiksa <code>UNIQUE(kode)</code>. Latihan: Mengapa audit log ditaruh di <code>AFTER</code>? Jawaban: Karena di <code>BEFORE</code> baris masih bisa ditolak constraint atau trigger lain.</p>
  <h4>Batas Cakupan</h4>
  <p>Membahas timing <code>BEFORE</code> vs <code>AFTER</code> pada tabel dasar; <code>INSTEAD OF</code> dibahas di 10C.</p>
  <h4>Keterkaitan</h4>
  <p>Berkaitan dengan Bab 3B dan menjadi dasar Bab 11.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengubah nilai <code>NEW</code> di dalam trigger <code>AFTER</code>.</p>
  <p><strong>Sumber:</strong> PostgreSQL Global Development Group, <em>PostgreSQL Documentation (current): Bab 37 (Triggers)</em> (<a href="https://www.postgresql.org/docs/current/triggers.html">postgresql.org/docs/current/triggers.html</a>)</p>
  </details>
  <details>
  <summary><h3>C. Trigger INSTEAD OF untuk View dan Pemisahan Logika DML</h3></summary>
  <p><strong>Catatan:</strong> Pengalihan DML pada view multi-tabel yang tidak dapat diperbarui langsung.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menerapkan <code>INSTEAD OF INSERT/UPDATE/DELETE</code> pada view agar DML diteruskan ke tabel dasar.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Hanya berlaku pada view dan wajib <code>FOR EACH ROW</code>.</li>
    <li>Operasi asli pada view digantikan sepenuhnya oleh badan trigger.</li>
    <li>Wajib mengembalikan <code>NEW</code> atau <code>OLD</code> di PostgreSQL agar <code>RETURNING</code> akurat.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk view <i>V</i> gabungan <i>T</i><sub>1</sub> dan <i>T</i><sub>2</sub>, setiap tuple target memicu <code>INSTEAD OF</code> satu kali per baris.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Buat view gabungan. 2. Pecah kolom <code>NEW</code> ke tabel dasar di fungsi trigger. 3. Daftarkan <code>INSTEAD OF INSERT/UPDATE/DELETE</code> pada view.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: View <code>v_pegawai_dept(id, nama, nama_dept)</code> menerima <code>INSERT (101, 'Rina', 'Keuangan')</code>; trigger mencari <code>id_dept = 4</code> lalu menyisipkan <code>(101, 'Rina', 4)</code> ke <code>pegawai</code> dan mengembalikan <code>NEW</code> (hasil <code>INSERT 0 1</code>). Latihan: Apa hasil jika fungsi mengembalikan <code>NULL</code>? Jawaban: Baris dilewati (<code>INSERT 0 0</code>).</p>
  <h4>Batas Cakupan</h4>
  <p>Membahas arsitektur <code>INSTEAD OF</code> pada view; pengantar view di Bab 3C.</p>
  <h4>Keterkaitan</h4>
  <p>Memperluas Bab 3C dengan fokus pada kontrak nilai kembali.</p>
  <h4>Kesalahan umum</h4>
  <p>Memasang trigger <code>BEFORE/AFTER ROW</code> pada view PostgreSQL yang tidak diizinkan.</p>
  <p><strong>Sumber:</strong> PostgreSQL Global Development Group, <em>PostgreSQL Documentation (current): Bab 37 (Triggers)</em> (<a href="https://www.postgresql.org/docs/current/triggers.html">postgresql.org/docs/current/triggers.html</a>)</p>
  </details>
  <details>
  <summary><h3>D. Granularitas FOR EACH ROW vs FOR EACH STATEMENT</h3></summary>
  <p><strong>Catatan:</strong> Perbandingan overhead pemanggilan per baris dan per pernyataan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memilih granularitas yang tepat agar pembaruan massal tidak tercekik oleh context switch.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li><code>FOR EACH ROW</code> dipanggil <i>N</i> kali untuk <i>N</i> baris terdampak (0 kali jika 0 baris).</li>
    <li><code>FOR EACH STATEMENT</code> dipanggil tepat 1 kali per pernyataan (termasuk jika 0 baris atau untuk <code>TRUNCATE</code>).</li>
    <li>Overhead per-baris membengkak linear terhadap jumlah baris.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk <i>N</i> = 50.000 baris dengan overhead <i>t<sub>call</sub></i> = 0,04 ms, <code>FOR EACH ROW</code> memakan 50.000 &times; 0,04 = 2.000 ms, sedangkan <code>FOR EACH STATEMENT</code> memakan 0,04 ms untuk pemanggilan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Gunakan <code>FOR EACH ROW</code> untuk validasi/mutasi <code>NEW</code> per baris. 2. Gunakan <code>FOR EACH STATEMENT</code> untuk log atau agregasi batch.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pembaruan 10.000 harga produk dengan row-level log (0,15 ms/baris) memakan 1.500 ms, sedangkan statement-level dengan <code>INSERT ... SELECT FROM new_table</code> hanya 45 ms (hemat 97%). Latihan: Jika <code>DELETE</code> menyentuh 0 baris, berapa kali <code>AFTER DELETE FOR EACH STATEMENT</code> berjalan? Jawaban: 1 kali.</p>
  <h4>Batas Cakupan</h4>
  <p>Membahas perbandingan granularitas; sintaks transition table dibahas di Bab 12.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan Bab 1E dengan Bab 12.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai <code>FOR EACH ROW</code> untuk memperbarui tabel ringkasan global saat impor puluhan ribu baris.</p>
  <p><strong>Sumber:</strong> PostgreSQL Global Development Group, <em>PostgreSQL Documentation (current): Bab 37 (Triggers)</em> (<a href="https://www.postgresql.org/docs/current/triggers.html">postgresql.org/docs/current/triggers.html</a>)</p>
  </details>
  <details>
  <summary><h3>E. Urutan Eksekusi Multi-Trigger dan Kontrol Prioritas</h3></summary>
  <p><strong>Catatan:</strong> Penentuan urutan eksekusi jika beberapa trigger berada di event yang sama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjaga determinisme urutan trigger dengan penamaan berprefiks di PostgreSQL dan klausa <code>FOLLOWS</code> di Oracle.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>PostgreSQL mengurutkan trigger sejenis berdasarkan urutan abjad ASCII nama trigger.</li>
    <li>Oracle memakai klausa eksplisit <code>FOLLOWS</code> atau <code>PRECEDES</code>.</li>
    <li>Konvensi prefiks angka: <code>t10_normalisasi</code>, <code>t20_validasi</code>, <code>t30_audit</code>.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Dalam urutan ASCII, karakter angka <code>'0'..'9'</code> (48–57) mendahului huruf besar <code>'A'..'Z'</code> (65–90) dan huruf kecil <code>'a'..'z'</code> (97–122).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Gunakan prefiks angka dua/tiga digit di PostgreSQL. 2. Gunakan <code>FOLLOWS</code> di Oracle. 3. Uji urutan efek pada kolom <code>NEW</code>.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: <code>t10_norm_email</code> mengubah <code>' Budi@Co.id '</code> menjadi <code>'budi@co.id'</code>, lalu <code>t20_cek_domain</code> memeriksa <code>LIKE '%@co.id'</code>. Karena <code>'t10_' &lt; 't20_'</code>, validasi selalu sukses. Latihan: Urutkan di PostgreSQL: <code>z_log</code>, <code>a_cek</code>, <code>10_init</code>. Jawaban: <code>10_init</code>, <code>a_cek</code>, <code>z_log</code>.</p>
  <h4>Batas Cakupan</h4>
  <p>Membahas urutan eksekusi multi-trigger pada satu tabel.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi Subbab 10B dan mendukung desain Bab 14.</p>
  <h4>Kesalahan umum</h4>
  <p>Menamai trigger tanpa prefiks urutan lalu mengandalkan urutan waktu pembuatan.</p>
  <p><strong>Sumber:</strong> PostgreSQL Global Development Group, <em>PostgreSQL Documentation (current): Bab 37 (Triggers)</em> (<a href="https://www.postgresql.org/docs/current/triggers.html">postgresql.org/docs/current/triggers.html</a>)</p>
  </details>
  <details>
  <summary><h3>F. Trigger Bersyarat (WHEN) vs Kondisi IF di Dalam Badan Fungsi</h3></summary>
  <p><strong>Catatan:</strong> Menyaring eksekusi trigger sebelum memasuki mesin prosedural.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menggunakan klausa <code>WHEN</code> dengan operator <code>IS DISTINCT FROM</code> untuk memangkas pemanggilan fungsi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li><code>WHEN</code> dievaluasi di mesin SQL sebelum fungsi PL/pgSQL dipanggil.</li>
    <li>Mendukung <code>OLD</code> dan <code>NEW</code> pada row trigger, mis. <code>WHEN (OLD.saldo IS DISTINCT FROM NEW.saldo)</code>.</li>
    <li>Tidak boleh berisi subquery di PostgreSQL.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p><code>IS DISTINCT FROM</code> memperlakukan dua <code>NULL</code> sebagai sama (<code>FALSE</code>), sedangkan <code>NULL</code> vs nilai bukan-<code>NULL</code> menghasilkan <code>TRUE</code>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pindahkan pemeriksaan perubahan kolom ke klausa <code>WHEN</code>. 2. Gunakan <code>IS DISTINCT FROM</code> untuk kolom nullable.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dari 200.000 <code>UPDATE akun</code> harian, hanya 10.000 yang mengubah <code>saldo</code>; <code>WHEN (OLD.saldo IS DISTINCT FROM NEW.saldo)</code> memangkas pemanggilan fungsi sebesar (200.000 &minus; 10.000)/200.000 = 95%. Latihan: Mengapa <code>OLD.saldo &lt;&gt; NEW.saldo</code> salah saat <code>OLD.saldo IS NULL</code>? Jawaban: <code>NULL &lt;&gt; 0</code> bernilai <code>UNKNOWN</code> (dianggap <code>FALSE</code>).</p>
  <h4>Batas Cakupan</h4>
  <p>Membahas optimasi klausa <code>WHEN</code>; kueri umum di Buku 01.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan desain trigger efisien ke Bab 11.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai <code>&lt;&gt;</code> di klausa <code>WHEN</code> pada kolom nullable.</p>
  <p><strong>Sumber:</strong> PostgreSQL Global Development Group, <em>PostgreSQL Documentation (current): Bab 37 (Triggers)</em> (<a href="https://www.postgresql.org/docs/current/triggers.html">postgresql.org/docs/current/triggers.html</a>)</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Variabel Transisi (OLD, NEW), Kondisi WHEN, dan Pembatalan Operasi</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas akses record OLD dan NEW per event DML, variabel metadata trigger di PostgreSQL, serta perbedaan pembatalan operasi dengan RETURN NULL vs RAISE EXCEPTION.</p>
  <details>
  <summary><h3>A. Semantik Record OLD dan NEW pada INSERT, UPDATE, dan DELETE</h3></summary>
  <p><strong>Catatan:</strong> Ketersediaan <code>OLD</code> dan <code>NEW</code> menurut jenis operasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengakses <code>OLD</code> dan <code>NEW</code> secara aman pada trigger tunggal maupun multi-event.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li><code>INSERT</code>: <code>NEW</code> terisi, <code>OLD = NULL</code>.</li>
    <li><code>UPDATE</code>: <code>OLD</code> dan <code>NEW</code> keduanya terisi.</li>
    <li><code>DELETE</code>: <code>OLD</code> terisi, <code>NEW = NULL</code>.</li>
    <li><code>FOR EACH STATEMENT</code>: <code>OLD</code> dan <code>NEW</code> bernilai <code>NULL</code>.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Selisih stok <i>&Delta;</i> pada event gabungan: <code>INSERT</code> &rarr; +<code>NEW.qty</code>; <code>UPDATE</code> &rarr; <code>NEW.qty - OLD.qty</code>; <code>DELETE</code> &rarr; &minus;<code>OLD.qty</code>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Cek <code>TG_OP</code> (PostgreSQL) atau <code>INSERTING/UPDATING/DELETING</code> (Oracle) sebelum membaca field. 2. Gunakan <code>:OLD</code> dan <code>:NEW</code> di Oracle.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Baris stok masuk 10 (<code>INSERT</code>, <i>&Delta;</i>=+10), diubah jadi 15 (<code>UPDATE</code>, <i>&Delta;</i>=15&minus;10=+5), lalu dihapus (<code>DELETE</code>, <i>&Delta;</i>=&minus;15). Latihan: Apa error jika <code>AFTER DELETE</code> membaca <code>NEW.id</code>? Jawaban: <code>record "new" is not assigned yet</code>.</p>
  <h4>Batas Cakupan</h4>
  <p>Membahas record baris tunggal <code>OLD/NEW</code>; tabel transisi di Bab 12.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan Bab 10A–B dan dipakai di Bab 14.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengakses <code>NEW</code> pada trigger <code>DELETE</code> tanpa cabang <code>TG_OP</code>.</p>
  <p><strong>Sumber:</strong> PostgreSQL Global Development Group, <em>PostgreSQL Documentation (current): Bab 41 (PL/pgSQL)</em> (<a href="https://www.postgresql.org/docs/current/plpgsql.html">postgresql.org/docs/current/plpgsql.html</a>)</p>
  </details>
  <details>
  <summary><h3>B. Variabel Metadata Trigger di PostgreSQL (TG_OP, TG_TABLE_NAME, TG_ARGV)</h3></summary>
  <p><strong>Catatan:</strong> Membangun satu fungsi trigger generik yang dapat dipakai banyak tabel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memanfaatkan <code>TG_OP</code>, <code>TG_TABLE_NAME</code>, dan <code>TG_ARGV</code> untuk mengurangi duplikasi fungsi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li><code>TG_OP</code> menyimpan <code>'INSERT'</code>, <code>'UPDATE'</code>, <code>'DELETE'</code>, atau <code>'TRUNCATE'</code>.</li>
    <li><code>TG_TABLE_NAME</code> dan <code>TG_TABLE_SCHEMA</code> mengidentifikasi tabel pemicu.</li>
    <li><code>TG_ARGV[]</code> menerima argumen teks statis dari deklarasi <code>CREATE TRIGGER</code>.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Seluruh elemen <code>TG_ARGV[0..TG_NARGS-1]</code> bertipe <code>text</code> dan diindeks mulai dari <code>0</code>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pakai <code>to_jsonb(OLD)</code> dan <code>to_jsonb(NEW)</code> di fungsi audit generik. 2. Teruskan kategori atau nama kolom lewat <code>TG_ARGV[0]</code>.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 12 tabel memakai satu fungsi <code>fn_log_generik('KEUANGAN')</code>; saat tabel <code>jurnal</code> diubah, <code>TG_TABLE_NAME = 'jurnal'</code> dan <code>TG_ARGV[0] = 'KEUANGAN'</code> dicatat otomatis. Latihan: Berapa fungsi trigger yang perlu ditulis untuk 12 tabel dengan pola ini? Jawaban: Cukup 1 fungsi generik.</p>
  <h4>Batas Cakupan</h4>
  <p>Membahas metadata trigger PostgreSQL (Bab 41.10 PL/pgSQL).</p>
  <h4>Keterkaitan</h4>
  <p>Berkaitan dengan Bab 7 dan Bab 14A.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira <code>TG_ARGV[0]</code> otomatis bertipe integer tanpa casting <code>::int</code>.</p>
  <p><strong>Sumber:</strong> PostgreSQL Global Development Group, <em>PostgreSQL Documentation (current): Bab 41 (PL/pgSQL)</em> (<a href="https://www.postgresql.org/docs/current/plpgsql.html">postgresql.org/docs/current/plpgsql.html</a>)</p>
  </details>
  <details>
  <summary><h3>C. Memodifikasi Nilai NEW pada BEFORE Trigger dan Pola Normalisasi</h3></summary>
  <p><strong>Catatan:</strong> Pengisian otomatis metadata dan optimistic locking di BEFORE ROW.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjaga konsistensi <code>updated_at</code>, kolom immutable, dan nomor versi baris di dalam trigger.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Isi <code>NEW.updated_at := clock_timestamp()</code> pada setiap <code>UPDATE</code>.</li>
    <li>Kunci <code>created_at</code> dengan <code>NEW.created_at := OLD.created_at</code>.</li>
    <li>Naikkan <code>NEW.row_version := OLD.row_version + 1</code> untuk optimistic locking.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pola optimistic locking: klien mengirim <code>UPDATE ... WHERE id = x AND row_version = v</code>; pembaruan sukses menaikkan versi menjadi <code>v + 1</code> sehingga klien kedua mendapat <code>0 rows</code>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Buat trigger <code>BEFORE INSERT OR UPDATE FOR EACH ROW</code>. 2. Inisialisasi versi <code>1</code> saat <code>INSERT</code>. 3. Akhiri dengan <code>RETURN NEW;</code>.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Baris <code>id=5</code> berversi <code>1</code>. Klien A memperbarui dengan <code>WHERE row_version = 1</code> &rarr; sukses, versi menjadi <code>2</code>. Klien B mengirim versi <code>1</code> &rarr; 0 baris terubah (konflik terdeteksi). Latihan: Mengapa stempel waktu sebaiknya diisi trigger? Jawaban: Menjamin konsistensi lintas semua jalur tulis (API maupun skrip SQL).</p>
  <h4>Batas Cakupan</h4>
  <p>Membahas modifikasi <code>NEW</code> di <code>BEFORE ROW</code>; isolasi penuh di Buku 04.</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan Bab 10B untuk integritas data.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa menuliskan <code>RETURN NEW;</code> di akhir fungsi <code>BEFORE ROW</code>.</p>
  <p><strong>Sumber:</strong> PostgreSQL Global Development Group, <em>PostgreSQL Documentation (current): Bab 37 (Triggers)</em> (<a href="https://www.postgresql.org/docs/current/triggers.html">postgresql.org/docs/current/triggers.html</a>)</p>
  </details>
  <details>
  <summary><h3>D. Pembatalan Operasi: RETURN NULL vs RAISE EXCEPTION</h3></summary>
  <p><strong>Catatan:</strong> Memilih antara melewati baris diam-diam dan membatalkan seluruh transaksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membedakan dampak <code>RETURN NULL</code> (silent skip) dengan <code>RAISE EXCEPTION</code> pada pernyataan massal.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li><code>RETURN NULL</code> pada <code>BEFORE ROW</code> membatalkan 1 baris saja tanpa error.</li>
    <li><code>RAISE EXCEPTION</code> (PostgreSQL) / <code>RAISE_APPLICATION_ERROR</code> (Oracle) menggagalkan seluruh pernyataan SQL.</li>
    <li><code>RETURN NULL</code> memengaruhi jumlah baris pada <code>ROW_COUNT</code> dan <code>RETURNING</code>.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada <code>INSERT</code> 100 baris, 3 kali <code>RETURN NULL</code> menghasilkan <code>INSERT 0 97</code>, sedangkan 1 kali <code>RAISE EXCEPTION</code> menghasilkan 0 baris masuk.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Gunakan <code>RAISE EXCEPTION</code> dengan <code>ERRCODE</code> untuk pelanggaran aturan bisnis. 2. Pakai <code>RETURN NULL</code> hanya bila skip diam-diam memang diinginkan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: <code>DELETE FROM faktur</code> mengenai 4 faktur <code>'TERBIT'</code> dan 6 <code>'DRAFT'</code>. Dengan <code>RETURN NULL</code> pada <code>'TERBIT'</code>, 6 draft tetap terhapus (<code>DELETE 6</code>); dengan <code>RAISE EXCEPTION</code>, semua 10 faktur batal dihapus. Latihan: Mengapa <code>RETURN NULL</code> berbahaya untuk validasi keamanan? Jawaban: Aplikasi bisa mengira operasi sukses karena tidak menerima error.</p>
  <h4>Batas Cakupan</h4>
  <p>Membahas pembatalan operasi di dalam trigger DML.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan teknik eksepsi Bab 6D–E.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai <code>RETURN NULL</code> untuk menolak pelanggaran aturan bisnis kritis.</p>
  <p><strong>Sumber:</strong> PostgreSQL Global Development Group, <em>PostgreSQL Documentation (current): Bab 41 (PL/pgSQL)</em> (<a href="https://www.postgresql.org/docs/current/plpgsql.html">postgresql.org/docs/current/plpgsql.html</a>)</p>
  </details>
  <details>
  <summary><h3>E. Menyampaikan Konteks Aplikasi ke Trigger (Session Variables / GUC)</h3></summary>
  <p><strong>Catatan:</strong> Meneruskan identitas aktor aplikasi melalui connection pool.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memakai <code>set_config(..., true)</code> (PostgreSQL) dan <code>SYS_CONTEXT</code> (Oracle) agar identitas pengguna tidak tertukar di connection pool.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Connection pool memakai satu user DB bersama (mis. <code>app_user</code>).</li>
    <li>PostgreSQL: <code>SELECT set_config('app.actor_id', 'U-402', true);</code> (<code>is_local = true</code> = setara <code>SET LOCAL</code>).</li>
    <li>Baca di trigger: <code>COALESCE(current_setting('app.actor_id', true), current_user)</code>.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Argumen kedua <code>missing_ok = true</code> pada <code>current_setting('app.actor_id', true)</code> mengembalikan <code>NULL</code> (bukan error) jika sesi tidak menyetel GUC.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Setel GUC lokal di awal transaksi aplikasi. 2. Baca dengan <code>missing_ok = true</code> di trigger. 3. Hindari <code>SET</code> tanpa <code>LOCAL</code> pada PgBouncer.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Request 1 menyetel <code>set_config('app.actor_id', 'USR-10', true)</code> dan commit; nilai otomatis terhapus. Request 2 (cron job) tanpa GUC memicu trigger yang mencatat <code>'app_service'</code> via <code>COALESCE</code>, bukan <code>'USR-10'</code>. Latihan: Apa risikonya jika memakai <code>SET</code> non-lokal? Jawaban: Identitas user sebelumnya bocor ke request berikutnya pada koneksi pool yang sama.</p>
  <h4>Batas Cakupan</h4>
  <p>Membahas konteks sesi di trigger; konfigurasi PgBouncer di luar cakupan.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan GUC ke audit log Bab 14A dan Bab 15.</p>
  <h4>Kesalahan umum</h4>
  <p>Melupakan parameter <code>true</code> pada <code>current_setting</code> sehingga skrip migrasi manual langsung gagal error.</p>
  <p><strong>Sumber:</strong> PostgreSQL Global Development Group, <em>PostgreSQL Documentation (current): Bab 41 (PL/pgSQL)</em> (<a href="https://www.postgresql.org/docs/current/plpgsql.html">postgresql.org/docs/current/plpgsql.html</a>)</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Trigger Tingkat Statement dan Tabel Transisi (REFERENCING OLD/NEW TABLE)</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas penggunaan transition tables di PostgreSQL untuk memproses seluruh himpunan baris terdampak dalam satu kueri set-based serta perbandingan dengan Oracle Compound Trigger.</p>
  <details>
  <summary><h3>A. Deklarasi REFERENCING OLD TABLE dan NEW TABLE</h3></summary>
  <p><strong>Catatan:</strong> Sintaks dan batasan tabel transisi pada trigger PostgreSQL 10+.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mendeklarasikan <code>OLD TABLE AS ...</code> dan <code>NEW TABLE AS ...</code> pada trigger <code>AFTER</code> per event.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Hanya tersedia pada trigger <code>AFTER</code> (bukan <code>BEFORE</code> atau <code>INSTEAD OF</code>).</li>
    <li><code>INSERT</code> hanya boleh memakai <code>NEW TABLE</code>; <code>DELETE</code> hanya <code>OLD TABLE</code>; <code>UPDATE</code> boleh keduanya.</li>
    <li>Trigger gabungan multi-event (<code>INSERT OR UPDATE</code>) dilarang memakai klausa <code>REFERENCING ... TABLE</code>; pisahkan per event.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika <code>UPDATE</code> mengubah 5.000 baris, <code>OLD TABLE</code> dan <code>NEW TABLE</code> masing-masing menampung 5.000 tuple selama eksekusi trigger.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Buat trigger terpisah untuk <code>INSERT</code>, <code>UPDATE</code>, dan <code>DELETE</code>. 2. Deklarasikan <code>REFERENCING NEW TABLE AS baru FOR EACH STATEMENT</code>. 3. Kueri relasi <code>baru</code> langsung di SQL.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: <code>AFTER UPDATE ON item_faktur REFERENCING NEW TABLE AS baru FOR EACH STATEMENT</code> menghitung <code>SELECT DISTINCT id_faktur FROM baru</code> untuk 200 item pada 3 faktur sekaligus. Latihan: Mengapa <code>AFTER INSERT OR DELETE ... REFERENCING NEW TABLE</code> ditolak? Jawaban: PostgreSQL melarang transition table pada trigger multi-event; buat 2 trigger terpisah.</p>
  <h4>Batas Cakupan</h4>
  <p>Membahas deklarasi transition table PostgreSQL; tabel sementara reguler di Buku 02.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan Bab 10D.</p>
  <h4>Kesalahan umum</h4>
  <p>Memasang <code>REFERENCING NEW TABLE</code> pada trigger <code>BEFORE INSERT</code>.</p>
  <p><strong>Sumber:</strong> PostgreSQL Global Development Group, <em>PostgreSQL Documentation (current): Bab 37 (Triggers)</em> (<a href="https://www.postgresql.org/docs/current/triggers.html">postgresql.org/docs/current/triggers.html</a>)</p>
  </details>
  <details>
  <summary><h3>B. Agregasi Set-Based vs Pemrosesan Baris per Baris</h3></summary>
  <p><strong>Catatan:</strong> Keunggulan performa pemrosesan himpunan atas perulangan baris.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengganti update berulang per baris dengan satu kueri agregasi atas tabel transisi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Mengubah kompleksitas pemanggilan PL/pgSQL dari <i>O(N)</i> ke <i>O(1)</i>.</li>
    <li>Menggabungkan perubahan via <code>GROUP BY id_induk</code> sebelum memperbarui tabel induk.</li>
    <li>Mengurangi dead tuple dan kontensi kunci pada induk yang sama.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk <i>N</i> = 2.000 item anak pada <i>G</i> = 50 induk, statement-level melakukan 1 kali <code>UPDATE</code> atas 50 baris alih-alih 2.000 kali <code>UPDATE</code> (reduksi tulis 97,5%).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Agregasikan delta per <code>id_induk</code> dari tabel transisi. 2. Terapkan dalam satu <code>UPDATE induk ... FROM agg</code>.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sisip 1.000 baris ke <code>detail_jurnal</code> untuk 20 akun; satu kueri <code>UPDATE akun a SET saldo = saldo + s.net FROM (SELECT id_akun, SUM(debit-kredit) AS net FROM bt GROUP BY id_akun) s</code> mengunci hanya 20 baris. Latihan: Jika 1.000 baris anak menunjuk 1 akun sama, berapa kali baris akun diperbarui? Jawaban: Tepat 1 kali.</p>
  <h4>Batas Cakupan</h4>
  <p>Membahas optimasi set-based di trigger; tuning indeks di Buku 03.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan Bab 10D dan strategi eager Bab 4D.</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis loop <code>FOR r IN SELECT * FROM new_table</code> di dalam statement trigger.</p>
  <p><strong>Sumber:</strong> PostgreSQL Global Development Group, <em>PostgreSQL Documentation (current): Bab 37 (Triggers)</em> (<a href="https://www.postgresql.org/docs/current/triggers.html">postgresql.org/docs/current/triggers.html</a>)</p>
  </details>
  <details>
  <summary><h3>C. Menggabungkan Transition Tables dengan Audit Log Batch</h3></summary>
  <p><strong>Catatan:</strong> Mencatat audit massal dalam satu pernyataan sisip.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menggunakan <code>JOIN</code> antara <code>OLD TABLE</code> dan <code>NEW TABLE</code> untuk menyisipkan log perubahan secara batch.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pasangkan baris <code>o</code> dan <code>n</code> memakai primary key yang stabil (mis. <code>id</code>).</li>
    <li>Saring baris yang benar-benar berubah dengan <code>WHERE o IS DISTINCT FROM n</code>.</li>
    <li>Satu pernyataan <code>INSERT INTO audit SELECT ...</code> jauh lebih hemat WAL daripada loop <code>INSERT</code>.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Menghapus 500 tiket lama dengan satu <code>INSERT INTO arsip_tiket SELECT *, now() FROM o</code> selesai dalam 18 ms dibanding 320 ms pada row trigger (17,7 kali lebih cepat).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pastikan PK tidak berubah saat <code>UPDATE</code>. 2. Lakukan <code>JOIN o ON o.id = n.id</code>. 3. Sisipkan ke tabel audit/arsip dalam 1 perintah.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Penghapusan 500 baris tiket otomatis terarsipkan lewat 1 kali <code>INSERT INTO arsip_tiket ... FROM o</code>. Latihan: Mengapa <code>o.id = n.id</code> gagal jika PK ikut diubah saat <code>UPDATE</code>? Jawaban: Karena <code>o.id &lt;&gt; n.id</code>; batasi perubahan PK atau gunakan row trigger.</p>
  <h4>Batas Cakupan</h4>
  <p>Membahas audit batch memakai transition table di PostgreSQL.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi Bab 12A–B dan menjadi opsi performa tinggi bagi Bab 14A.</p>
  <h4>Kesalahan umum</h4>
  <p>Melakukan cross join <code>FROM o, n</code> tanpa klausa <code>ON o.id = n.id</code>.</p>
  <p><strong>Sumber:</strong> PostgreSQL Global Development Group, <em>PostgreSQL Documentation (current): Bab 37 (Triggers)</em> (<a href="https://www.postgresql.org/docs/current/triggers.html">postgresql.org/docs/current/triggers.html</a>)</p>
  </details>
  <details>
  <summary><h3>D. Validasi Lintas Baris Setelah Pernyataan Selesai (Invariant Antar-Baris)</h3></summary>
  <p><strong>Catatan:</strong> Menegakkan aturan agregat multi-baris di akhir pernyataan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menggunakan <code>AFTER ... FOR EACH STATEMENT</code> untuk memvalidasi jumlah atau keseimbangan antar-baris.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Invarian seperti <code>SUM(bobot) = 100%</code> tidak bisa dicek per baris.</li>
    <li>Filter hanya kelompok <code>id</code> yang muncul di <code>new_table</code> atau <code>old_table</code>.</li>
    <li>Lempar <code>RAISE EXCEPTION</code> jika ada kelompok yang melanggar invarian.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Invarian alokasi proyek: &forall; <i>p</i> &isin; <i>ProyekTerdampak</i>, &Sigma;<sub><i>i</i> &isin; <i>p</i></sub> <i>bobot<sub>i</sub></i> = 100,00.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Ambil daftar ID kelompok dari transition table. 2. Hitung agregat dari tabel utama hanya untuk ID tersebut. 3. Tolak bila menyimpang.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: <code>INSERT INTO alokasi VALUES (7,'A',40),(7,'B',35),(7,'C',25)</code> lolos karena total = 100; jika baris ke-3 bernilai <code>20</code> (total 95), trigger menggagalkan seluruh pernyataan. Latihan: Bagaimana jika perubahan dilakukan dalam 2 <code>UPDATE</code> terpisah dalam 1 transaksi? Jawaban: Pakai <code>CONSTRAINT TRIGGER ... DEFERRABLE INITIALLY DEFERRED</code>.</p>
  <h4>Batas Cakupan</h4>
  <p>Membahas validasi invarian satu-pernyataan; deferred trigger di 12E.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan statement trigger ke validasi Bab 14B.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung <code>SUM()</code> seluruh tabel jutaan baris tanpa menyaring ID dari transition table.</p>
  <p><strong>Sumber:</strong> PostgreSQL Global Development Group, <em>PostgreSQL Documentation (current): Bab 37 (Triggers)</em> (<a href="https://www.postgresql.org/docs/current/triggers.html">postgresql.org/docs/current/triggers.html</a>)</p>
  </details>
  <details>
  <summary><h3>E. Compound Trigger di Oracle vs Constraint Trigger Deferrable di PostgreSQL</h3></summary>
  <p><strong>Catatan:</strong> Penundaan validasi lintas pernyataan hingga COMMIT dan pengumpulan state di Oracle.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membandingkan <code>COMPOUND TRIGGER</code> Oracle dengan <code>CONSTRAINT TRIGGER ... DEFERRABLE INITIALLY DEFERRED</code> PostgreSQL.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Oracle <em>Compound Trigger</em> berbagi memori di antara 4 titik waktu eksekusi.</li>
    <li>PostgreSQL <code>CONSTRAINT TRIGGER</code> mendukung <code>DEFERRABLE INITIALLY DEFERRED</code> untuk menunda eksekusi hingga <code>COMMIT</code>.</li>
    <li>Constraint trigger di PostgreSQL wajib bertipe <code>AFTER ... FOR EACH ROW</code>.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Dengan <code>INITIALLY DEFERRED</code>, <i>t</i><sub>1</sub> menyisipkan Debit Rp500.000 dan <i>t</i><sub>2</sub> menyisipkan Kredit Rp500.000 secara terpisah, lalu validasi saldo = 0 baru dievaluasi saat <code>COMMIT</code>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Di PostgreSQL: gunakan <code>CREATE CONSTRAINT TRIGGER ... AFTER ... DEFERRABLE INITIALLY DEFERRED FOR EACH ROW</code>. 2. Di Oracle: tampung ID di <code>AFTER EACH ROW</code> dan validasi di <code>AFTER STATEMENT</code> pada <code>COMPOUND TRIGGER</code>.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dua baris jurnal Rp500.000 masuk terpisah pada <i>t</i>=1 ms dan <i>t</i>=3 ms, lalu validasi saat <code>COMMIT</code> pada <i>t</i>=4 ms mendapati selisih 0 (sah). Latihan: Kapan pemeriksaan deferred dipicu lebih awal? Jawaban: Saat klien menjalankan <code>SET CONSTRAINTS ALL IMMEDIATE;</code>.</p>
  <h4>Batas Cakupan</h4>
  <p>Membahas penundaan validasi transaksi di PostgreSQL dan Oracle.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi dasar pemecahan mutating table di Bab 13D dan studi kasus Bab 17A.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencoba memasang <code>DEFERRABLE</code> pada <code>CREATE TRIGGER</code> biasa tanpa kata kunci <code>CONSTRAINT</code>.</p>
  <p><strong>Sumber:</strong> PostgreSQL Global Development Group, <em>PostgreSQL Documentation (current): Bab 37 (Triggers)</em> (<a href="https://www.postgresql.org/docs/current/triggers.html">postgresql.org/docs/current/triggers.html</a>)</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Bahaya Trigger: Rekursi Tak Terbatas, Cascading Trigger, dan Mutating Table (Oracle)</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas mode kegagalan kritis pada trigger—rekursi tak berujung, rantai cascading tersembunyi, dan galat ORA-04091—serta teknik mitigasinya.</p>
  <details>
  <summary><h3>A. Rekursi Trigger Langsung dan Tidak Langsung (Infinite Loop)</h3></summary>
  <p><strong>Catatan:</strong> Siklus pemicuan berulang pada tabel yang sama atau berpasangan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mendeteksi dan mencegah loop tak terbatas sebelum batas kedalaman stack atau trigger terlampaui.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Rekursi langsung: trigger <code>AFTER UPDATE</code> pada <i>A</i> mengeksekusi <code>UPDATE</code> pada <i>A</i>.</li>
    <li>Rekursi tidak langsung: <i>A</i> memicu <i>B</i> lalu <i>B</i> memicu <i>A</i>.</li>
    <li>Batas PostgreSQL: <code>max_stack_depth</code> (baku 2 MB); Oracle: maksimum 32 tingkat cascading (<code>ORA-00036</code>).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Dengan konsumsi 16 KB per bingkai stack dan batas 2.048 KB, rekursi langsung gagal dengan <code>stack depth limit exceeded</code> di sekitar kedalaman 128 langkah.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pindahkan pembaruan baris sendiri dari <code>AFTER UPDATE</code> ke <code>BEFORE UPDATE</code> lewat <code>NEW</code>. 2. Batasi siklus sah memakai <code>WHEN</code> atau <code>pg_trigger_depth()</code>.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: <code>AFTER UPDATE ON produk</code> yang menjalankan <code>UPDATE produk SET updated_at = now() WHERE id = NEW.id</code> selalu gagal karena loop tak terbatas; memindahkannya ke <code>BEFORE UPDATE</code> dengan <code>NEW.updated_at := now()</code> meniadakan rekursi 100%. Latihan: Bagaimana memutus loop trigger yang menggeser urutan saudara kandung di tabel sama? Jawaban: Tambahkan kondisi <code>pg_trigger_depth() = 0</code> atau pengecualian di <code>WHEN</code>.</p>
  <h4>Batas Cakupan</h4>
  <p>Membahas diagnosis dan pencegahan rekursi trigger.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan Bab 11C dengan kontrol kedalaman Subbab 13B.</p>
  <h4>Kesalahan umum</h4>
  <p>Memperbarui baris yang sama via <code>UPDATE</code> di dalam trigger <code>AFTER UPDATE</code>.</p>
  <p><strong>Sumber:</strong> PostgreSQL Global Development Group, <em>PostgreSQL Documentation (current): Bab 37 (Triggers)</em> (<a href="https://www.postgresql.org/docs/current/triggers.html">postgresql.org/docs/current/triggers.html</a>)</p>
  </details>
  <details>
  <summary><h3>B. Mengendalikan Kedalaman dengan pg_trigger_depth() dan Flag Sesi</h3></summary>
  <p><strong>Catatan:</strong> Teknik memutus rantai eksekusi trigger secara selektif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menggunakan <code>pg_trigger_depth()</code> dan flag GUC lokal transaksi untuk mencegah pantulan tanpa mematikan trigger audit.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li><code>pg_trigger_depth()</code> bernilai <code>0</code> di luar trigger, <code>1</code> pada tingkat pertama, dan bertambah di setiap pemicuan bersarang.</li>
    <li>Memasang <code>WHEN (pg_trigger_depth() &lt; 1)</code> pada semua trigger berisiko memblokir trigger audit saat dipicu oleh trigger bisnis.</li>
    <li>Flag GUC lokal (<code>app.sync_source</code>) mengisolasi pemicuan antar-modul secara presisi.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika trigger sinkronisasi (kedalaman 1) memperbarui tabel target yang memiliki trigger audit (kedalaman 2), filter <code>pg_trigger_depth() = 0</code> pada trigger audit akan menghilangkan catatan audit perubahan tersebut.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Gunakan flag spesifik seperti <code>set_config('app.sync_source', 'crm', true)</code> sebelum DML sinkronisasi. 2. Periksa flag di klausa <code>WHEN</code> trigger pasangan tanpa memblokir trigger audit.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sinkronisasi CRM &harr; ERP menyetel <code>app.sync_source = 'crm'</code> sebelum update ERP; trigger ERP memakai <code>WHEN (COALESCE(current_setting('app.sync_source', true), '') &lt;&gt; 'crm')</code> sehingga tidak memantul ke CRM sementara audit tetap berjalan. Latihan: Mengapa flag boolean global tanpa <code>is_local = true</code> berbahaya? Jawaban: Jika error terjadi dan tertangkap, flag tidak otomatis reset.</p>
  <h4>Batas Cakupan</h4>
  <p>Membahas kontrol kedalaman eksekusi dan flag isolasi trigger.</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan mekanisme GUC dari Bab 11E.</p>
  <h4>Kesalahan umum</h4>
  <p>Memasang <code>WHEN (pg_trigger_depth() = 0)</code> pada trigger audit sehingga perubahan dari trigger lain tidak tercatat.</p>
  <p><strong>Sumber:</strong> PostgreSQL Global Development Group, <em>PostgreSQL Documentation (current): Bab 37 (Triggers)</em> (<a href="https://www.postgresql.org/docs/current/triggers.html">postgresql.org/docs/current/triggers.html</a>)</p>
  </details>
  <details>
  <summary><h3>C. Cascading Trigger dan Efek Samping Tersembunyi</h3></summary>
  <p><strong>Catatan:</strong> Risiko latensi tinggi dan deadlock akibat rantai trigger lintas tabel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membatasi kedalaman rantai trigger dan memindahkan orkestrasi multi-tabel ke Stored Procedure.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Rantai <i>T</i><sub>1</sub> &rarr; <i>T</i><sub>2</sub> &rarr; <i>T</i><sub>3</sub> &rarr; <i>T</i><sub>4</sub> menyembunyikan biaya tulis dan urutan kunci.</li>
    <li>Urutan penguncian tak terduga meningkatkan risiko <em>deadlock</em>.</li>
    <li>Pastikan graf ketergantungan trigger selalu asiklik (DAG) dan dangkal.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Rantai 4 trigger yang masing-masing mengeksekusi 3 kueri &times; 4 ms menaikkan latensi 1 baris dari 2 ms menjadi 2 + 4 &times; (3 &times; 4) = 50 ms (25 kali lebih lambat).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Batasi rantai maksimal 1–2 hop. 2. Pindahkan orkestrasi 3+ tabel ke Stored Procedure eksplisit (Bab 9C).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Kasir memicu rantai <code>penjualan</code> &rarr; <code>stok</code> &rarr; <code>permintaan_ulang</code> &rarr; <code>anggaran</code> yang berbenturan urutan kunci dengan proses tutup buku (deadlock). Memindahkan permintaan ulang ke prosedur/antrean terpisah memutus siklus kunci. Latihan: Mengapa Stored Procedure lebih mudah dirawat daripada cascading trigger 4 tingkat? Jawaban: Alur modifikasi tabel terlihat eksplisit dalam satu prosedur.</p>
  <h4>Batas Cakupan</h4>
  <p>Membahas risiko arsitektural cascading trigger; alternatif dibahas di Bab 1E dan 9C.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi Bab 1D.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpan logika orkestrasi bisnis lintas 5 tabel di dalam rantai trigger implisit.</p>
  <p><strong>Sumber:</strong> Silberschatz, Korth, &amp; Sudarshan (2020), <em>Database System Concepts</em> (ed. 7), Bab 5 &amp; Bab 9</p>
  </details>
  <details>
  <summary><h3>D. Masalah Mutating Table di Oracle (ORA-04091) dan Solusinya</h3></summary>
  <p><strong>Catatan:</strong> Penyebab error ORA-04091 pada Oracle dan cara mengatasinya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memahami larangan membaca tabel yang sedang bermutasi di Oracle row-level trigger dan solusinya dengan Compound Trigger.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Di Oracle, trigger <code>FOR EACH ROW</code> dilarang melakukan <code>SELECT</code>/DML pada tabel <i>T</i> yang sedang diubah (<code>ORA-04091</code>).</li>
    <li>PostgreSQL tidak memunculkan <code>ORA-04091</code> karena model MVCC/command-ID, namun tetap rawan bergantung urutan baris bila tidak memakai statement trigger.</li>
    <li>Solusi standar Oracle: kumpulkan ID di <code>AFTER EACH ROW</code> dan kueri agregat di <code>AFTER STATEMENT</code> dalam <code>COMPOUND TRIGGER</code>.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Himpunan operasi terlarang pada tabel <i>T</i> di dalam row trigger Oracle atas <i>T</i>: <code>{SELECT, INSERT, UPDATE, DELETE}</code>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Konversi trigger Oracle ke <code>COMPOUND TRIGGER</code>. 2. Simpan kunci terdampak pada koleksi PL/SQL per baris, lalu validasi sekali di blok <code>AFTER STATEMENT</code>.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Aturan maksimal 2 manajer per departemen memicu <code>ORA-04091</code> saat <code>UPDATE pegawai SET peran='MANAJER' WHERE id IN (10, 11)</code>. Dengan <code>COMPOUND TRIGGER</code>, blok <code>AFTER STATEMENT</code> menghitung <code>COUNT(*)</code> setelah kedua baris selesai diubah tanpa error. Latihan: Mengapa <code>PRAGMA AUTONOMOUS_TRANSACTION</code> bukan solusi yang benar untuk <code>ORA-04091</code>? Jawaban: Karena transaksi otonom tidak melihat baris yang baru diubah oleh transaksi utama yang belum di-commit.</p>
  <h4>Batas Cakupan</h4>
  <p>Membahas masalah mutating table di Oracle vs perilaku snapshot PostgreSQL.</p>
  <h4>Keterkaitan</h4>
  <p>Menuntaskan konsep Compound Trigger dari Bab 12E.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan <code>AUTONOMOUS_TRANSACTION</code> untuk mengakali <code>ORA-04091</code> sehingga validasi membaca data basi.</p>
  <p><strong>Sumber:</strong> Oracle Corporation, <em>Oracle Database 21c PL/SQL Packages and Types Reference</em> (<a href="https://docs.oracle.com/en/database/oracle/oracle-database/21/arpls/database-pl-sql-packages-and-types-reference.pdf">docs.oracle.com/en/database/oracle/oracle-database/21/arpls</a>)</p>
  </details>
  <details>
  <summary><h3>E. Dampak Trigger terhadap Operasi Massal (COPY, Bulk Load, dan Replikasi)</h3></summary>
  <p><strong>Catatan:</strong> Kontrol aktivasi trigger saat impor massal dan replikasi logis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengelola <code>DISABLE/ENABLE TRIGGER USER</code> saat <code>COPY</code> dan memahami mode replikasi <code>ORIGIN/REPLICA/ALWAYS</code>.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li><code>COPY ... FROM</code> tetap memicu trigger di PostgreSQL jika tidak dinonaktifkan.</li>
    <li>Gunakan <code>ALTER TABLE t DISABLE TRIGGER USER</code> (bukan <code>ALL</code> agar FK sistem tidak ikut mati).</li>
    <li>Mode replikasi logis (<code>session_replication_role</code>): trigger baku (<code>ORIGIN</code>) tidak berjalan ulang di subscriber.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Memuat 500.000 baris via <code>COPY</code> dengan trigger row-level aktif berbiaya 0,08 ms/baris menambah 500.000 &times; 0,08 = 40.000 ms (40 detik) overhead trigger saja.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Nonaktifkan hanya trigger user saat migrasi historis massal di maintenance window, lalu aktifkan kembali dan lakukan rekonsiliasi. 2. Gunakan <code>ENABLE REPLICA</code> hanya jika trigger khusus wajib jalan di subscriber.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Impor 1 juta baris historis ke <code>transaksi</code> turun dari 62 detik menjadi 5,4 detik (hemat 91,3%) setelah menonaktifkan trigger audit user selama <code>COPY</code>. Latihan: Apa bahaya <code>DISABLE TRIGGER ALL</code>? Jawaban: Ikut mematikan trigger internal Foreign Key sehingga data tak konsisten bisa masuk.</p>
  <h4>Batas Cakupan</h4>
  <p>Membahas perilaku trigger pada bulk load dan replikasi logis PostgreSQL.</p>
  <h4>Keterkaitan</h4>
  <p>Menjembatani operasional trigger ke Bab 14 dan Bab 16.</p>
  <h4>Kesalahan umum</h4>
  <p>Menjalankan <code>DISABLE TRIGGER ALL</code> saat impor data produksi.</p>
  <p><strong>Sumber:</strong> PostgreSQL Global Development Group, <em>PostgreSQL Documentation (current): Bab 37 (Triggers)</em> (<a href="https://www.postgresql.org/docs/current/triggers.html">postgresql.org/docs/current/triggers.html</a>)</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Pola Trigger untuk Audit Log, Validasi Lintas Baris, dan Denormalisasi Terkendali</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyajikan tiga blueprint pola trigger paling umum di sistem produksi: audit log diff JSONB, validasi lintas baris terkunci, dan pemeliharaan kolom denormalisasi.</p>
  <details>
  <summary><h3>A. Pola Audit Log Terstruktur Berbasis JSONB (Diff Lama vs Baru)</h3></summary>
  <p><strong>Catatan:</strong> Mencatat hanya kolom yang berubah ke tabel audit berpartisi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membangun fungsi trigger audit generik berbasis <code>to_jsonb()</code> yang hemat penyimpanan dan bebas kolom rahasia.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Simpan <code>nama_tabel</code>, <code>operasi</code>, <code>aktor</code>, <code>data_lama JSONB</code>, <code>data_baru JSONB</code>, dan <code>kolom_berubah TEXT[]</code>.</li>
    <li>Hitung diff per kunci JSONB dengan <code>IS DISTINCT FROM</code>.</li>
    <li>Hapus kolom sensitif seperti <code>password_hash</code> dengan operator <code>- 'password_hash'</code>.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada tabel 25 kolom berukuran 1.200 byte/baris, mengubah 1 kolom <code>no_hp</code> (45 byte) dengan pola diff menghemat (1.200 &minus; 45) / 1.200 = 96,25% ruang payload.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Buat tabel <code>audit_log</code> terpartisi bulanan. 2. Iterasi <code>jsonb_each</code> pada <code>UPDATE</code> untuk mengambil hanya kolom berubah. 3. Ambil aktor dari GUC Bab 11E.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pembaruan harga <code>75000 &rarr; 82000</code> pada <code>produk(id=9)</code> hanya menyimpan <code>data_lama: {"harga": 75000}</code> dan <code>data_baru: {"harga": 82000}</code>; 100.000 pembaruan bulanan hanya memakan ~4,5 MB alih-alih ~120 MB. Latihan: Mengapa kolom sensitif harus disaring sebelum masuk <code>audit_log</code>? Jawaban: Mencegah kebocoran kredensial ke auditor atau staf operasional.</p>
  <h4>Batas Cakupan</h4>
  <p>Membahas pola audit log JSONB pada trigger; indeks GIN dibahas di Buku 03.</p>
  <h4>Keterkaitan</h4>
  <p>Menggabungkan Bab 11B dan Bab 11E.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpan salinan penuh seluruh kolom <code>OLD</code> dan <code>NEW</code> pada setiap <code>UPDATE</code> tanpa partisi log.</p>
  <p><strong>Sumber:</strong> PostgreSQL Global Development Group, <em>PostgreSQL Documentation (current): Bab 37 (Triggers)</em> (<a href="https://www.postgresql.org/docs/current/triggers.html">postgresql.org/docs/current/triggers.html</a>)</p>
  </details>
  <details>
  <summary><h3>B. Pola Validasi Lintas Baris dan Lintas Tabel dengan Locking Eksplisit</h3></summary>
  <p><strong>Catatan:</strong> Mencegah race condition pada pemeriksaan kuota atau kapasitas di dalam trigger.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengunci baris induk dengan <code>SELECT ... FOR UPDATE</code> sebelum menghitung agregat anak pada tingkat isolasi <code>READ COMMITTED</code>.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Tanpa kunci induk, dua transaksi paralel di <code>READ COMMITTED</code> sama-sama melihat hitungan lama.</li>
    <li>Kunci baris induk terlebih dahulu: <code>SELECT 1 FROM kelas WHERE id = NEW.id_kelas FOR UPDATE</code>.</li>
    <li>Baru hitung <code>COUNT(*)</code> atau <code>SUM()</code> dan tolak bila melampaui batas.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kapasitas kelas = 30 dan pendaftar saat ini = 29; tanpa <code>FOR UPDATE</code>, dua transaksi T1 dan T2 paralel sama-sama membaca <code>29 &lt; 30</code> dan meloloskan 31 pendaftar.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Eksekusi <code>SELECT 1 FROM induk WHERE id = NEW.id_induk FOR UPDATE</code> di awal trigger validasi. 2. Hitung jumlah/total anak. 3. Lempar <code>RAISE EXCEPTION</code> jika penuh.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Transaksi A mengunci <code>kelas = 'K-101'</code> dengan <code>FOR UPDATE</code>, mendaftarkan peserta ke-30, lalu commit; Transaksi B yang menunggu langsung membaca <code>COUNT = 30</code> dan ditolak. Latihan: Apakah pendaftaran kelas K-102 ikut terblokir? Jawaban: Tidak, karena <code>FOR UPDATE</code> hanya mengunci tingkat baris <code>K-101</code>.</p>
  <h4>Batas Cakupan</h4>
  <p>Membahas penguncian baris induk di dalam trigger; isolasi transaksi lengkap di Buku 04.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi Bab 12D dengan keamanan konkurensi.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira <code>IF (SELECT COUNT(*) ...) &gt;= batas</code> di dalam trigger sudah aman terhadap balapan transaksi paralel.</p>
  <p><strong>Sumber:</strong> Silberschatz, Korth, &amp; Sudarshan (2020), <em>Database System Concepts</em> (ed. 7), Bab 5 &amp; Bab 9</p>
  </details>
  <details>
  <summary><h3>C. Pola Denormalisasi Terkendali: Kolom Saldo, Total, dan Hitungan Anak</h3></summary>
  <p><strong>Catatan:</strong> Sinkronisasi kolom ringkasan induk secara inkremental oleh trigger tabel anak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menangani seluruh jalur <code>INSERT</code>, <code>DELETE</code>, dan <code>UPDATE</code> (termasuk perpindahan <code>id_induk</code>) tanpa deadlock.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li><code>INSERT</code> menambah <code>NEW.nilai</code>; <code>DELETE</code> mengurangi <code>OLD.nilai</code>.</li>
    <li><code>UPDATE</code> dengan induk sama menambah <code>NEW.nilai - OLD.nilai</code>.</li>
    <li>Jika <code>OLD.id_induk IS DISTINCT FROM NEW.id_induk</code>, kurangi induk lama dan tambah induk baru dengan urutan ID menaik.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Perpindahan mutasi Rp75.000 dari Dompet #1 (saldo Rp500.000) ke Dompet #2 (saldo Rp200.000) mengunci ID kecil dahulu (#1 &rarr; Rp425.000, lalu #2 &rarr; Rp275.000), menjaga total tetap Rp700.000.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tangani tiga event dan kasus pindah induk. 2. Kunci dua induk secara terurut (<code>LEAST</code> ke <code>GREATEST</code>) saat pindah induk. 3. Sediakan prosedur rekonsiliasi berkala.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Trigger memindahkan Rp75.000 dari Dompet #1 ke #2 dengan urutan kunci #1 lalu #2 sehingga transfer berlawanan arah (#2 &rarr; #1) tetap bebas deadlock. Latihan: Apa dampak bila lupa menangani perubahan <code>id_induk</code> saat <code>UPDATE</code>? Jawaban: Saldo induk baru bertambah sedangkan saldo induk lama tidak berkurang.</p>
  <h4>Batas Cakupan</h4>
  <p>Membahas sinkronisasi kolom denormalisasi berbasis trigger; desain skema di Buku 05.</p>
  <h4>Keterkaitan</h4>
  <p>Mengimplementasikan strategi eager Bab 4D pada kolom tabel.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa mengurutkan penguncian saat <code>UPDATE</code> memindahkan foreign key ke baris induk lain.</p>
  <p><strong>Sumber:</strong> Elmasri &amp; Navathe (2016), <em>Fundamentals of Database Systems</em> (ed. 7), Bab 26 (Active Databases)</p>
  </details>
  <details>
  <summary><h3>D. Pola Soft-Delete dan Pengarsipan Otomatis Saat Penghapusan</h3></summary>
  <p><strong>Catatan:</strong> Menjaga jejak baris terhapus tanpa membebani indeks tabel operasional.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memindahkan baris terhapus secara otomatis ke tabel arsip pada fase <code>AFTER DELETE</code>.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Dua opsi: kolom <code>deleted_at</code> + view (Bab 2B) vs arsip fisik pada <code>AFTER DELETE</code>.</li>
    <li>Arsip fisik menjaga ukuran indeks tabel aktif tetap kecil.</li>
    <li>Simpan <code>OLD.*</code> beserta <code>deleted_at</code> dan <code>deleted_by</code> pada tabel <code>_arsip</code>.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Memindahkan 4 juta baris usang dari tabel <code>pesanan</code> berisi 10 juta baris ke <code>pesanan_arsip</code> memangkas ukuran indeks aktif sebesar 40%.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Buat tabel <code>_arsip</code> sepadan. 2. Gunakan <code>AFTER DELETE ... REFERENCING OLD TABLE</code> untuk menyalin baris terhapus secara batch. 3. Batasi izin <code>DELETE</code> pada tabel arsip.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: <code>DELETE FROM pesanan WHERE tanggal &lt; '2024-01-01'</code> (25 baris) otomatis tersalin dalam 1 pernyataan ke <code>pesanan_arsip</code> lewat <code>OLD TABLE</code>. Latihan: Mengapa memakai <code>AFTER DELETE</code> bukan <code>BEFORE DELETE</code>? Jawaban: Agar hanya baris yang benar-benar lolos constraint <code>ON DELETE RESTRICT</code> yang diarsipkan.</p>
  <h4>Batas Cakupan</h4>
  <p>Membahas pengarsipan otomatis berbasis trigger DML; partisi tabel di Buku 02.</p>
  <h4>Keterkaitan</h4>
  <p>Memanfaatkan batch Bab 12C dan kontrol akses Bab 2B.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengubah skema tabel utama tanpa menyelaraskan struktur tabel arsip.</p>
  <p><strong>Sumber:</strong> PostgreSQL Global Development Group, <em>PostgreSQL Documentation (current): Bab 37 (Triggers)</em> (<a href="https://www.postgresql.org/docs/current/triggers.html">postgresql.org/docs/current/triggers.html</a>)</p>
  </details>
  <details>
  <summary><h3>E. Pola Trigger Pengisian Kolom Pencarian Teks (tsvector) dan Penomoran</h3></summary>
  <p><strong>Catatan:</strong> Pemeliharaan otomatis kolom teks dan pembangkit nomor dokumen berurutan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menentukan kapan memakai trigger <code>tsvector</code> serta membandingkan <code>SEQUENCE</code> vs tabel counter terkunci untuk penomoran.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Gunakan trigger <code>BEFORE INSERT OR UPDATE</code> untuk <code>tsvector</code> bila menggabungkan data lintas tabel atau bobot dinamis.</li>
    <li><code>SEQUENCE</code> berkecepatan tinggi tetapi dapat menyisakan celah nomor saat rollback.</li>
    <li>Penomoran tanpa celah memakai tabel counter per seri/bulan dengan <code>UPDATE ... RETURNING</code>.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Dengan rata-rata transaksi faktur 25 ms yang mengunci baris counter seri cabang, throughput maksimum teoretis menjadi 1.000 ms / 25 ms = 40 faktur/detik per seri.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Isi <code>NEW.tsv := setweight(to_tsvector(...), 'A') ...</code> di <code>BEFORE ROW</code>. 2. Pilih <code>SEQUENCE</code> jika celah diizinkan, atau tabel counter terkunci jika regulasi melarang celah.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Counter <code>('JKT-202612')</code> naik dari <code>104</code> ke <code>105</code> menghasilkan <code>'INV/JKT/202612/0105'</code> secara atomik tanpa duplikasi. Latihan: Mengapa <code>SELECT MAX(nomor) + 1</code> salah? Jawaban: Dua transaksi paralel membaca nilai <code>MAX</code> yang sama dan memicu duplikat.</p>
  <h4>Batas Cakupan</h4>
  <p>Membahas trigger <code>tsvector</code> dan generator nomor; indeks GIN dibahas di Buku 03.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan Bab 11C dengan locking Bab 14B.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan <code>SELECT MAX(nomor) + 1</code> tanpa penguncian di lingkungan multi-kasir.</p>
  <p><strong>Sumber:</strong> PostgreSQL Global Development Group, <em>PostgreSQL Documentation (current): Bab 37 (Triggers)</em> (<a href="https://www.postgresql.org/docs/current/triggers.html">postgresql.org/docs/current/triggers.html</a>)</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Keamanan Objek Prosedural: SECURITY DEFINER vs SECURITY INVOKER, SQL Dinamis, dan search_path</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas model hak akses eksekusi fungsi, prosedur, dan view, pencegahan eskalasi hak akses lewat search_path, serta sanitasi SQL dinamis melawan SQL injection.</p>
  <details>
  <summary><h3>A. SECURITY INVOKER vs SECURITY DEFINER (PostgreSQL) dan AUTHID (Oracle)</h3></summary>
  <p><strong>Catatan:</strong> Perbedaan konteks otorisasi saat function atau procedure dieksekusi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memilih antara hak akses pemanggil (<code>INVOKER</code> / <code>CURRENT_USER</code>) dan hak akses pemilik objek (<code>DEFINER</code>).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li><code>SECURITY INVOKER</code> (baku di PostgreSQL): objek berjalan memakai hak akses pemanggil.</li>
    <li><code>SECURITY DEFINER</code> (dan <code>AUTHID DEFINER</code> di Oracle): berjalan dengan hak akses pemiliknya untuk enkapsulasi tabel sensitif.</li>
    <li>Risiko eskalasi hak akses jika fungsi <code>SECURITY DEFINER</code> milik superuser tidak mengunci skema.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Akun <code>kasir</code> yang tidak memiliki hak <code>SELECT/UPDATE</code> pada tabel <code>gaji</code> tetap dapat mengeksekusi operasi tervalidasi lewat fungsi <code>SECURITY DEFINER</code> milik <code>hr_owner</code>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Gunakan <code>SECURITY INVOKER</code> secara baku. 2. Gunakan <code>SECURITY DEFINER</code> hanya untuk gateway aman. 3. Tambahkan <code>SET search_path</code> dan cabut hak <code>PUBLIC</code>.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: <code>app_web</code> hanya diberi <code>EXECUTE ON FUNCTION auth.verifikasi_login(text, text)</code> (<code>SECURITY DEFINER</code> milik <code>sec_owner</code>) tanpa akses <code>SELECT</code> ke <code>auth.pengguna</code>. Latihan: Apa bahaya <code>SECURITY DEFINER</code> milik superuser tanpa <code>SET search_path</code>? Jawaban: Pengguna biasa dapat membuat fungsi trojan di <code>pg_temp</code> dan membajak eksekusi superuser.</p>
  <h4>Batas Cakupan</h4>
  <p>Membahas keamanan eksekusi fungsi, prosedur, dan trigger; administrasi peran dasar di Buku 02.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan Bab 3D dan menjadi fondasi Bab 15B–E.</p>
  <h4>Kesalahan umum</h4>
  <p>Membuat seluruh fungsi aplikasi sebagai <code>SECURITY DEFINER</code> milik akun <code>postgres</code>.</p>
  <p><strong>Sumber:</strong> PostgreSQL Global Development Group, <em>PostgreSQL Documentation (current): Bab 41 (PL/pgSQL)</em> (<a href="https://www.postgresql.org/docs/current/plpgsql.html">postgresql.org/docs/current/plpgsql.html</a>)</p>
  </details>
  <details>
  <summary><h3>B. Serangan Pembajakan search_path dan Cara Menguncinya</h3></summary>
  <p><strong>Catatan:</strong> Celah resolusi nama objek pada fungsi berhak istimewa di PostgreSQL.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengamankan setiap fungsi <code>SECURITY DEFINER</code> dengan klausa <code>SET search_path</code> dan kualifikasi skema eksplisit.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Urutan pencarian baku PostgreSQL dapat memeriksa <code>pg_temp</code> terlebih dahulu bila tidak dikunci.</li>
    <li>Mitigasi wajib: pasang <code>SET search_path = app_core, pg_catalog, pg_temp</code> (dengan <code>pg_temp</code> di paling akhir).</li>
    <li>Kualifikasikan tabel dan operator secara eksplisit (mis. <code>app_core.akun</code>).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika <code>pg_temp</code> ditempatkan di paling akhir daftar <code>search_path</code>, objek di skema resmi selalu diprioritaskan di atas objek sementara sesi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pasang <code>SET search_path</code> di header <code>CREATE FUNCTION/PROCEDURE</code>. 2. Kualifikasikan nama tabel dengan skema. 3. Cabut hak <code>CREATE</code> pada skema <code>public</code> dari <code>PUBLIC</code>.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Penyerang membuat <code>pg_temp.texteq</code> lalu memanggil fungsi admin; dengan <code>SET search_path = pg_catalog, app_core</code> di header fungsi, resolusi mengabaikan <code>pg_temp</code> sepenuhnya. Latihan: Mengapa <code>SET search_path</code> harus ditaruh di header <code>CREATE FUNCTION</code> bukan di dalam badan fungsi? Jawaban: Agar berlaku sebelum evaluasi parameter dan rencana SQL.</p>
  <h4>Batas Cakupan</h4>
  <p>Membahas pengamanan <code>search_path</code> pada objek prosedural PostgreSQL.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi Subbab 15A dan berhubungan dengan Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira pengamanan skema cukup tanpa mengunci <code>search_path</code> di fungsi <code>SECURITY DEFINER</code>.</p>
  <p><strong>Sumber:</strong> PostgreSQL Global Development Group, <em>PostgreSQL Documentation (current): Bab 41 (PL/pgSQL)</em> (<a href="https://www.postgresql.org/docs/current/plpgsql.html">postgresql.org/docs/current/plpgsql.html</a>)</p>
  </details>
  <details>
  <summary><h3>C. SQL Dinamis (EXECUTE ... USING) dan Pencegahan SQL Injection</h3></summary>
  <p><strong>Catatan:</strong> Menjalankan kueri dinamis secara aman di PL/pgSQL dan PL/SQL.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memakai <code>format('%I', ...)</code> untuk pengenal dan <code>EXECUTE ... USING</code> untuk nilai guna menutup celah SQL injection.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penggabungan string langsung <code>|| p_nama ||</code> membuka celah SQL injection.</li>
    <li>PostgreSQL: <code>EXECUTE format('SELECT ... FROM %I WHERE col = $1', p_tbl) USING p_val</code>.</li>
    <li>Oracle: <code>EXECUTE IMMEDIATE '... WHERE col = :1' USING p_val</code> dan <code>DBMS_ASSERT.SIMPLE_SQL_NAME</code>.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Spesifier <code>%I</code> mengapit pengenal dengan tanda kutip ganda (<code>a"b</code> &rarr; <code>"a""b"</code>), sedangkan <code>USING</code> mengirim nilai sebagai parameter terikat terpisah.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Gunakan <code>USING</code> untuk semua nilai literal. 2. Validasi pengenal dengan daftar putih atau <code>format('%I')</code> / <code>DBMS_ASSERT</code>.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Input penyerang <code>p_kolom = 'id; DROP TABLE produk--'</code> pada <code>format('... WHERE %I &gt;= $1', p_kolom)</code> berubah menjadi pengenal tunggal <code>"id; DROP TABLE produk--"</code> yang ditolak sebagai kolom tidak valid. Latihan: Mengapa <code>SELECT * FROM $1</code> ditolak? Jawaban: Bind parameter hanya untuk nilai literal, bukan nama tabel atau kolom.</p>
  <h4>Batas Cakupan</h4>
  <p>Membahas SQL dinamis aman di database; tidak membahas ORM aplikasi.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan Bab 5–9 dengan disiplin keamanan produksi.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai spesifier <code>%s</code> mentah pada <code>format()</code> untuk menyisipkan input pengguna ke string SQL.</p>
  <p><strong>Sumber:</strong> PostgreSQL Global Development Group, <em>PostgreSQL Documentation (current): Bab 41 (PL/pgSQL)</em> (<a href="https://www.postgresql.org/docs/current/plpgsql.html">postgresql.org/docs/current/plpgsql.html</a>)</p>
  </details>
  <details>
  <summary><h3>D. Pembatasan Hak Eksekusi (REVOKE/GRANT EXECUTE) dan Enkapsulasi Skema API</h3></summary>
  <p><strong>Catatan:</strong> Pemisahan skema data internal dari antarmuka prosedur publik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mencabut hak baku <code>PUBLIC</code> dan memetakan <code>GRANT EXECUTE</code> secara selektif per peran.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>PostgreSQL secara baku memberi hak <code>EXECUTE</code> ke grup implisit <code>PUBLIC</code> pada setiap fungsi/prosedur baru.</li>
    <li>Wajib jalankan <code>REVOKE ALL ON FUNCTION/PROCEDURE ... FROM PUBLIC;</code> lalu <code>GRANT EXECUTE ... TO role_tertentu;</code>.</li>
    <li>Pisahkan skema <code>core</code> (tabel) dan <code>api</code> (view, function, procedure).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pemisahan 3 peran (<code>ro_analytics</code>, <code>rw_kasir</code>, <code>admin_keuangan</code>) memastikan masing-masing hanya mengeksekusi objek skema <code>api</code> yang relevan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pisahkan skema <code>core</code> dan <code>api</code>. 2. Cabut hak <code>PUBLIC</code> di setiap skema <code>api</code>. 3. Berikan <code>EXECUTE</code> per peran spesifik.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: <code>REVOKE ALL ON PROCEDURE api.tutup_buku(date) FROM PUBLIC; GRANT EXECUTE ON PROCEDURE api.tutup_buku(date) TO role_manajer;</code> menolak panggilan akun kasir dengan <code>permission denied</code>. Latihan: Mengapa <code>REVOKE ... FROM PUBLIC</code> wajib walau belum ada <code>GRANT</code> lain? Jawaban: Semua user database otomatis menjadi anggota <code>PUBLIC</code>.</p>
  <h4>Batas Cakupan</h4>
  <p>Membahas kontrol akses objek prosedural; enkripsi jaringan di luar cakupan.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan Bab 2B, 9C, dan 15A.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira fungsi baru otomatis tertutup bagi user lain tanpa <code>REVOKE FROM PUBLIC</code>.</p>
  <p><strong>Sumber:</strong> PostgreSQL Global Development Group, <em>PostgreSQL Documentation (current): Bab 41 (PL/pgSQL)</em> (<a href="https://www.postgresql.org/docs/current/plpgsql.html">postgresql.org/docs/current/plpgsql.html</a>)</p>
  </details>
  <details>
  <summary><h3>E. Row-Level Security (RLS) dan Interaksinya dengan View, Function, dan Trigger</h3></summary>
  <p><strong>Catatan:</strong> Pengaruh kebijakan RLS terhadap eksekusi objek terprogram.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mencegah kebocoran data multi-tenant saat view, function, atau trigger membaca tabel ber-RLS.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Fungsi <code>SECURITY DEFINER</code> milik pemilik tabel melewati RLS kecuali tabel memakai <code>FORCE ROW LEVEL SECURITY</code>.</li>
    <li>Sejak PostgreSQL 15, gunakan <code>WITH (security_invoker = true)</code> pada view agar RLS pemanggil tetap berlaku.</li>
    <li>Tandai fungsi operator aman dengan <code>LEAKPROOF</code> agar bisa mendorong filter di bawah RLS.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada tabel <code>tagihan</code> ber-RLS 5.000 baris total, view <code>WITH (security_invoker = true)</code> memastikan Tenant 10 hanya melihat 12 baris miliknya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pasang <code>WITH (security_invoker = true)</code> pada semua view di atas tabel ber-RLS. 2. Gunakan <code>SECURITY INVOKER</code> pada fungsi baca.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: <code>CREATE VIEW api.v_tagihan WITH (security_invoker = true) AS SELECT id, jumlah FROM core.tagihan;</code> menjaga isolasi tenant tetap aktif bagi 100% pemanggil. Latihan: Mengapa fungsi non-<code>LEAKPROOF</code> tidak didorong sebelum filter RLS? Jawaban: Agar fungsi tidak membocorkan baris rahasia lewat pesan error (mis. division by zero).</p>
  <h4>Batas Cakupan</h4>
  <p>Membahas interaksi RLS dengan view, function, dan trigger; konfigurasi RLS dasar di Buku 02.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi Bab 3D dan 15A.</p>
  <h4>Kesalahan umum</h4>
  <p>Membuat view di PostgreSQL atas tabel ber-RLS tanpa <code>security_invoker = true</code>.</p>
  <p><strong>Sumber:</strong> PostgreSQL Global Development Group, <em>PostgreSQL Documentation (current): Bab 41 (PL/pgSQL)</em> (<a href="https://www.postgresql.org/docs/current/plpgsql.html">postgresql.org/docs/current/plpgsql.html</a>)</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Kinerja, Pengujian, dan Debugging Trigger, Function, dan Procedure</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas pengukuran overhead prosedural dengan EXPLAIN ANALYZE, pelacakan kueri bersarang, debugging stack trace, dan pengujian unit pgTAP/utPLSQL.</p>
  <details>
  <summary><h3>A. Mengukur Overhead Trigger dan Function dengan EXPLAIN ANALYZE</h3></summary>
  <p><strong>Catatan:</strong> Memisahkan waktu DML inti dari waktu eksekusi masing-masing trigger.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membaca baris <code>Trigger nama_trig: time=... calls=...</code> pada output <code>EXPLAIN (ANALYZE, BUFFERS)</code>.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li><code>EXPLAIN ANALYZE</code> pada DML merinci waktu total dan jumlah pemanggilan setiap trigger.</li>
    <li><code>BUFFERS</code> menampilkan pembacaan blok memori/disk di dalam trigger.</li>
    <li>Bungkus dengan <code>BEGIN; ... ROLLBACK;</code> agar data uji tidak berubah permanen.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika <i>t<sub>total</sub></i> = 4.580 ms dan <code>Trigger trg_audit</code> memakan 4.500 ms (<i>calls</i> = 10.000), maka rasio overhead trigger = 4.500 / 4.580 = 98,25%.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Jalankan <code>BEGIN; EXPLAIN (ANALYZE, BUFFERS) UPDATE ...; ROLLBACK;</code>. 2. Identifikasi trigger terlama. 3. Ubah ke statement-level atau perbaiki indeks kueri dalamnya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pembaruan 2.000 baris awalnya memakan 1.840 ms (<code>Trigger trg_audit_row: time=1.620 ms calls=2000</code>); setelah diubah ke statement-level turun menjadi 35 ms (52,6 kali lebih cepat dibanding total waktu awal 1.840 ms). Latihan: Mengapa uji <code>DELETE</code> dengan <code>EXPLAIN ANALYZE</code> harus diakhiri <code>ROLLBACK</code>? Jawaban: Karena <code>EXPLAIN ANALYZE</code> benar-benar mengeksekusi penghapusan data.</p>
  <h4>Batas Cakupan</h4>
  <p>Membahas profiling trigger/function; teori rencana kueri lengkap di Buku 03.</p>
  <h4>Keterkaitan</h4>
  <p>Mengukur dampak desain Bab 8D, 10D, dan 12B.</p>
  <h4>Kesalahan umum</h4>
  <p>Menjalankan <code>EXPLAIN</code> tanpa <code>ANALYZE</code> saat mendiagnosis trigger lambat.</p>
  <p><strong>Sumber:</strong> PostgreSQL Global Development Group, <em>PostgreSQL Documentation (current): Bab 37 (Triggers)</em> (<a href="https://www.postgresql.org/docs/current/triggers.html">postgresql.org/docs/current/triggers.html</a>)</p>
  </details>
  <details>
  <summary><h3>B. Profiling Isi Fungsi: auto_explain dan pg_stat_statements</h3></summary>
  <p><strong>Catatan:</strong> Menangkap kueri lambat yang bersembunyi di dalam blok PL/pgSQL.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengaktifkan <code>auto_explain.log_nested_statements</code> dan membaca <code>pg_stat_user_functions</code>.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Secara baku, statistik hanya mencatat perintah tingkat atas tanpa merinci SQL di dalam prosedur.</li>
    <li><code>auto_explain.log_nested_statements = on</code> mencatat rencana kueri di dalam fungsi/trigger.</li>
    <li><code>pg_stat_user_functions</code> memisahkan <code>total_time</code> dan <code>self_time</code>.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika <code>sp_rekonsiliasi</code> mencatat <code>total_time = 12.400 ms</code> dan <code>self_time = 15 ms</code>, maka 99,88% waktu habis di SQL/fungsi anak yang dipanggil.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Aktifkan <code>track_functions = 'pl'</code>. 2. Cek <code>pg_stat_user_functions</code>. 3. Aktifkan <code>auto_explain.log_nested_statements = on</code> di staging.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: <code>auto_explain</code> mengungkap kueri <code>SELECT SUM(...) FROM mutasi WHERE ref_kode = $1</code> di dalam loop memakan 11.900 ms akibat <em>Sequential Scan</em> tanpa indeks. Latihan: Apa artinya jika <code>self_time</code> hampir sama dengan <code>total_time</code>? Jawaban: Bottleneck ada di kode prosedural murni (mis. loop jutaan iterasi), bukan di kueri SQL.</p>
  <h4>Batas Cakupan</h4>
  <p>Membahas instrumentasi profiling kueri bersarang di PostgreSQL.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi Bab 16A.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganalisis hanya durasi total perintah <code>CALL</code> tanpa mengaktifkan pelacakan pernyataan bersarang.</p>
  <p><strong>Sumber:</strong> PostgreSQL Global Development Group, <em>PostgreSQL Documentation (current): Bab 41 (PL/pgSQL)</em> (<a href="https://www.postgresql.org/docs/current/plpgsql.html">postgresql.org/docs/current/plpgsql.html</a>)</p>
  </details>
  <details>
  <summary><h3>C. Debugging Langkah-demi-Langkah: RAISE NOTICE, Stack Trace, dan DBMS_OUTPUT</h3></summary>
  <p><strong>Catatan:</strong> Pelacakan alur dan lokasi baris error di PL/pgSQL dan PL/SQL.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menggunakan <code>GET STACKED DIAGNOSTICS ... PG_EXCEPTION_CONTEXT</code> dan <code>DBMS_UTILITY.FORMAT_ERROR_BACKTRACE</code>.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>PostgreSQL: <code>RAISE NOTICE</code> untuk pengembangan; <code>PG_EXCEPTION_CONTEXT</code> di blok <code>EXCEPTION</code> untuk call stack lengkap.</li>
    <li>Oracle: <code>DBMS_OUTPUT.PUT_LINE</code> dan <code>DBMS_UTILITY.FORMAT_ERROR_BACKTRACE</code>.</li>
    <li>Hindari <code>RAISE NOTICE</code> di dalam loop besar produksi karena mengirim paket sinkron ke klien.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Menangkap <code>PG_EXCEPTION_CONTEXT</code> mempertahankan jejak lengkap seperti <code>fn_hitung_pph line 28; sp_proses_gaji line 14</code> saat error dilempar ulang.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Gunakan <code>RAISE DEBUG/LOG</code> untuk produksi. 2. Tangkap <code>RETURNED_SQLSTATE</code> dan <code>PG_EXCEPTION_CONTEXT</code> di blok <code>EXCEPTION</code> penting.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pembagian dengan nol pada baris 28 <code>fn_hitung_pph</code> tertangkap bersama stack trace pemanggil <code>sp_proses_gaji</code> baris 14 sehingga bug langsung ditemukan. Latihan: Mengapa <code>RAISE NOTICE</code> di loop 100.000 baris memperlambat prosedur? Jawaban: Setiap pesan dikirim sinkron ke soket jaringan klien.</p>
  <h4>Batas Cakupan</h4>
  <p>Membahas debugging internal PL/pgSQL dan PL/SQL.</p>
  <h4>Keterkaitan</h4>
  <p>Memperluas Bab 5D dan 6D.</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis <code>EXCEPTION WHEN OTHERS THEN NULL;</code> yang menelan error tanpa mencatat konteks.</p>
  <p><strong>Sumber:</strong> PostgreSQL Global Development Group, <em>PostgreSQL Documentation (current): Bab 41 (PL/pgSQL)</em> (<a href="https://www.postgresql.org/docs/current/plpgsql.html">postgresql.org/docs/current/plpgsql.html</a>)</p>
  </details>
  <details>
  <summary><h3>D. Pengujian Unit Otomatis: Kerangka pgTAP (PostgreSQL) dan utPLSQL (Oracle)</h3></summary>
  <p><strong>Catatan:</strong> Membangun suite unit test otomatis di dalam database.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menulis asersi jalur sukses dan jalur penolakan (<code>throws_ok</code>) memakai <code>pgTAP</code> dan <code>utPLSQL</code>.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li><code>pgTAP</code>: <code>plan(n)</code>, <code>is()</code>, <code>results_eq()</code>, dan <code>throws_ok(sql, errcode, msg)</code> di dalam blok <code>BEGIN ... ROLLBACK</code>.</li>
    <li><code>utPLSQL</code>: anotasi <code>--%suite</code>, <code>--%test</code>, dan <code>ut.expect(...).to_equal(...)</code>.</li>
    <li>Wajib menguji jalur negatif agar trigger penolakan terbukti bekerja.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Suite minimal 6 asersi per modul: 2 uji fungsi skalar/hasil (<code>is</code>), 2 uji view/tabel (<code>results_eq</code>), dan 2 uji penolakan trigger (<code>throws_ok</code>).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Bungkus skrip pgTAP dengan <code>BEGIN; SELECT plan(N); ... SELECT * FROM finish(); ROLLBACK;</code>. 2. Uji kasus batas <code>NULL</code> dan error trigger. 3. Jalankan via <code>pg_prove</code> di CI/CD.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: <code>SELECT throws_ok($$ UPDATE dompet SET saldo = -500 WHERE id = 1 $$, 'P0001', 'Saldo tidak boleh negatif');</code> memverifikasi penolakan trigger secara otomatis setiap rilis. Latihan: Mengapa uji negatif wajib ada? Jawaban: Tanpa uji penolakan, kondisi <code>IF</code> yang salah logika tidak pernah ketahuan.</p>
  <h4>Batas Cakupan</h4>
  <p>Membahas unit testing database dengan pgTAP dan utPLSQL.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan Bab 7–14 dengan CI/CD di Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Menguji prosedur hanya sekali secara manual untuk skenario sukses saja.</p>
  <p><strong>Sumber:</strong> pgTAP Documentation (<a href="https://pgtap.org/documentation.html">pgtap.org/documentation.html</a>); utPLSQL (<a href="https://www.utplsql.org/utPLSQL/">utplsql.org/utPLSQL</a>); Oracle Corporation, <em>Oracle Database 21c PL/SQL Packages and Types Reference</em> (<a href="https://docs.oracle.com/en/database/oracle/oracle-database/21/arpls/database-pl-sql-packages-and-types-reference.pdf">docs.oracle.com/en/database/oracle/oracle-database/21/arpls</a>)</p>
  </details>
  <details>
  <summary><h3>E. Daftar Periksa Optimasi Kode Prosedural dan Penghindaran Jebakan Umum</h3></summary>
  <p><strong>Catatan:</strong> Panduan refaktor cepat dari pola prosedural lambat ke pola SQL set-based.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengaudit perulangan cursor, fungsi <code>VOLATILE</code> non-SARGable, dan context switch berlebih.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Ganti loop cursor pembaruan massal dengan satu perintah <code>UPDATE ... FROM</code> atau <code>INSERT ... SELECT</code>.</li>
    <li>Hindari membungkus kolom berindeks dengan fungsi di klausa <code>WHERE</code> (non-SARGable).</li>
    <li>Cache nilai lookup statis di awal blok alih-alih di dalam loop.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Mengubah loop 20.000 baris pembaruan status faktur menjadi satu pernyataan set-based memangkas durasi dari 6.800 ms menjadi 42 ms (161 kali lebih cepat).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Audit setiap <code>FOR ... LOOP</code> untuk potensi set-based. 2. Cek volatilitas fungsi (Bab 8). 3. Ubah kueri <code>WHERE fn(kolom) = x</code> menjadi rentang indeks langsung.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Mengubah <code>WHERE fn_bulan(created_at) = '2026-12'</code> menjadi <code>created_at &gt;= '2026-12-01' AND created_at &lt; '2027-01-01'</code> mengaktifkan kembali Index Range Scan pada 5 juta baris. Latihan: Berapa pengurangan context switch jika lookup harga di loop 10.000 baris diubah menjadi <code>JOIN</code>? Jawaban: Dari 10.000 pemanggilan menjadi 1 operasi SQL.</p>
  <h4>Batas Cakupan</h4>
  <p>Membahas optimasi kode prosedural; optimasi kueri umum di Buku 03.</p>
  <h4>Keterkaitan</h4>
  <p>Merangkum Bab 6C, 8D, dan 12B.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai cursor baris-per-baris untuk semua transformasi batch.</p>
  <p><strong>Sumber:</strong> Silberschatz, Korth, &amp; Sudarshan (2020), <em>Database System Concepts</em> (ed. 7), Bab 5 &amp; Bab 9</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Studi Kasus Enterprise di Indonesia: Audit Keuangan, Perbankan, dan ERP (PostgreSQL &amp; Oracle)</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengintegrasikan view, materialized view, stored procedure, dan trigger dalam tiga studi kasus enterprise di Indonesia.</p>
  <details>
  <summary><h3>A. Studi Kasus 1: Mesin Posting Jurnal Akuntansi Double-Entry (Stored Procedure + Constraint Trigger)</h3></summary>
  <p><strong>Catatan:</strong> Arsitektur jurnal keuangan yang menjamin keseimbangan debit-kredit mutlak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memadukan <em>Stored Procedure</em> posting, <em>Deferred Constraint Trigger</em>, dan trigger proteksi immutability.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li><code>CHECK</code> baris memastikan <code>debit &gt;= 0 AND kredit &gt;= 0 AND (debit = 0 OR kredit = 0)</code>.</li>
    <li><code>CONSTRAINT TRIGGER ... DEFERRABLE INITIALLY DEFERRED</code> memeriksa <code>SUM(debit) = SUM(kredit) &gt; 0</code> saat <code>COMMIT</code>.</li>
    <li>Trigger proteksi menolak <code>UPDATE/DELETE</code> pada jurnal berstatus <code>'POSTED'</code>.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Invarian: untuk setiap jurnal <i>j</i> berstatus <code>'POSTED'</code>, &Sigma; <i>debit<sub>d</sub></i> = &Sigma; <i>kredit<sub>d</sub></i> &gt; 0; contoh faktur Rp11.100.000 memiliki Piutang Debit Rp11.100.000 = Pendapatan Rp10.000.000 + PPN Rp1.100.000.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pasang deferred constraint trigger pada <code>jurnal_detail</code>. 2. Pasang trigger anti-ubah untuk status <code>'POSTED'</code>. 3. Jalankan posting lewat <code>sp_posting_jurnal</code>.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Upaya menghapus 1 baris PPN Rp1.100.000 setelah jurnal berstatus <code>'POSTED'</code> langsung ditolak trigger dengan <code>RAISE EXCEPTION 'Jurnal POSTED bersifat immutable; buat jurnal reversal'</code>. Latihan: Mengapa koreksi jurnal terposting wajib memakai jurnal pembalik? Jawaban: Menjaga jejak audit akuntansi tetap utuh tanpa menghapus riwayat.</p>
  <h4>Batas Cakupan</h4>
  <p>Membahas desain objek prosedural jurnal akuntansi; standar akuntansi di luar cakupan.</p>
  <h4>Keterkaitan</h4>
  <p>Menggabungkan Bab 9C, 12E, dan 11D.</p>
  <h4>Kesalahan umum</h4>
  <p>Memvalidasi keseimbangan debit-kredit hanya di backend aplikasi tanpa penjagaan di database.</p>
  <p><strong>Sumber:</strong> Silberschatz, Korth, &amp; Sudarshan (2020), <em>Database System Concepts</em> (ed. 7), Bab 5 &amp; Bab 9</p>
  </details>
  <details>
  <summary><h3>B. Studi Kasus 2: Pencatatan Mutasi Saldo Dompet/Perbankan dengan Ledger &amp; Audit Trail</h3></summary>
  <p><strong>Catatan:</strong> Pencegahan race condition dan anomali saldo pada transfer konkuren.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengimplementasikan transfer antar-rekening idempoten dalam Stored Procedure dengan penguncian terurut.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Model <em>append-only ledger</em> pada <code>mutasi_rekening</code> dan cerminan di <code>rekening.saldo_terkini</code>.</li>
    <li>Gunakan <em>idempotency key</em> unik agar retry jaringan tidak menggandakan transfer.</li>
    <li>Kunci kedua rekening berurutan <code>ORDER BY id FOR UPDATE</code> untuk mencegah deadlock.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Transfer Rp250.000 dari Rekening A (Rp1.000.000) ke B (Rp300.000) menghasilkan A = Rp750.000, B = Rp550.000, total tetap Rp1.300.000, dan 2 baris ledger (&minus;250.000 dan +250.000).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Periksa <code>idempotency_key</code>. 2. Kunci kedua rekening berurutan ID menaik (<code>ORDER BY id FOR UPDATE</code>). 3. Cek saldo cukup lalu catat ledger dan perbarui saldo.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Transfer bersamaan #10&rarr;#25 dan #25&rarr;#10 sama-sama mengunci #10 dulu lalu #25 melalui <code>ORDER BY id FOR UPDATE</code> sehingga 0% terjadi deadlock. Latihan: Apa bahaya mengecek <code>IF saldo &gt;= nominal</code> sebelum <code>FOR UPDATE</code>? Jawaban: Dua transaksi paralel sama-sama lolos dan membuat saldo minus (lost update).</p>
  <h4>Batas Cakupan</h4>
  <p>Membahas prosedur transfer dan mutasi perbankan di RDBMS.</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan Bab 9, Bab 14B, dan Bab 14A.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengunci rekening pengirim lalu penerima tanpa pengurutan ID.</p>
  <p><strong>Sumber:</strong> PostgreSQL Global Development Group, <em>PostgreSQL Documentation (current): Bab 41 (PL/pgSQL)</em> (<a href="https://www.postgresql.org/docs/current/plpgsql.html">postgresql.org/docs/current/plpgsql.html</a>)</p>
  </details>
  <details>
  <summary><h3>C. Studi Kasus 3: Sistem ERP Inventaris Gudang dan View Pelaporan Eksekutif</h3></summary>
  <p><strong>Catatan:</strong> Integrasi trigger stok, View keamanan cabang, dan Materialized View dashboard.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjaga stok riil secara atomik sekaligus menyajikan laporan analitik berlatensi milidetik.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Trigger <code>AFTER INSERT ON kartu_stok</code> memperbarui <code>stok_ringkas</code> dan menolak stok negatif.</li>
    <li>View <code>v_stok_cabang</code> (<code>SECURITY INVOKER</code>) membatasi visibilitas staf per cabang.</li>
    <li>Materialized View <code>mv_omzet_harian</code> di-refresh via <code>REFRESH CONCURRENTLY</code> tiap jam.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kueri dashboard atas 5 juta baris penjualan turun dari 4.200 ms menjadi 3 ms saat membaca <code>mv_omzet_harian</code> (3.650 baris) yang terindeks unik.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Jadikan <code>kartu_stok</code> sebagai append-only ledger. 2. Sinkronkan ke <code>stok_ringkas</code> via trigger terkunci. 3. Sajikan dashboard lewat MV berindeks unik.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Gudang Surabaya mengeluarkan 45 dari 60 unit SKU-99 (sisa 15); permintaan berikutnya 20 unit ditolak trigger (15&minus;20=&minus;5 &lt; 0). Sementara itu, <code>REFRESH CONCURRENTLY</code> memperbarui laporan direksi tanpa memblokir pembaca. Latihan: Mengapa memakai <code>REFRESH CONCURRENTLY</code>? Jawaban: Refresh standar mengambil kunci <code>ACCESS EXCLUSIVE</code> yang memblokir semua <code>SELECT</code> selama proses berlangsung.</p>
  <h4>Batas Cakupan</h4>
  <p>Membahas arsitektur ERP trigger + MV.</p>
  <h4>Keterkaitan</h4>
  <p>Mengintegrasikan Bab 2B, 4B, dan 14C.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung <code>SUM(qty)</code> langsung dari jutaan baris <code>kartu_stok</code> di setiap transaksi kasir.</p>
  <p><strong>Sumber:</strong> PostgreSQL Global Development Group, <em>PostgreSQL Documentation (current): Bab 37 (Triggers)</em> (<a href="https://www.postgresql.org/docs/current/triggers.html">postgresql.org/docs/current/triggers.html</a>)</p>
  </details>
  <details>
  <summary><h3>D. Migrasi Logika Prosedural Antara Oracle PL/SQL dan PostgreSQL PL/pgSQL</h3></summary>
  <p><strong>Catatan:</strong> Peta konversi objek prosedural dari Oracle ke PostgreSQL.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memetakan padanan <code>PACKAGE</code>, <code>AUTONOMOUS_TRANSACTION</code>, dan fungsi bawaan Oracle ke PostgreSQL.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li><code>PACKAGE</code> Oracle &rarr; <code>SCHEMA</code> PostgreSQL + fungsi/prosedur terkelompok + GUC/temp table.</li>
    <li><code>RAISE_APPLICATION_ERROR(-20001, msg)</code> &rarr; <code>RAISE EXCEPTION msg USING ERRCODE = 'P0001'</code>.</li>
    <li><code>NVL(a,b)</code> &rarr; <code>COALESCE(a,b)</code>; <code>SYSDATE</code> &rarr; <code>CURRENT_TIMESTAMP</code>.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada migrasi 120 prosedur dan 45 trigger Oracle: ~75% logika standar terkonversi langsung, sedangkan ~25% (Package state, Autonomous Transaction, Fast MV) butuh desain ulang.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Inventarisasi <code>USER_OBJECTS</code>. 2. Identifikasi penggunaan Package state dan <code>AUTONOMOUS_TRANSACTION</code>. 3. Tulis suite uji <code>pgTAP</code> untuk memverifikasi kesetaraan hasil.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: <code>CREATE PACKAGE pkg_pajak</code> (4 fungsi + 1 konstanta) dipetakan ke skema <code>pkg_pajak</code> di PostgreSQL dengan 4 fungsi dan 1 fungsi <code>IMMUTABLE</code> <code>pkg_pajak.tarif_ppn()</code> mengembalikan <code>0.11</code>. Latihan: Mengapa perlu mengaudit string kosong <code>''</code> saat migrasi Oracle ke PostgreSQL? Jawaban: Oracle memperlakukan <code>''</code> sama dengan <code>NULL</code>, sedangkan PostgreSQL membedakannya.</p>
  <h4>Batas Cakupan</h4>
  <p>Membahas migrasi logika prosedural Oracle ke PostgreSQL.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan Bab 5E, 9D, dan 13D.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengandalkan konverter sintaks otomatis tanpa menguji perbedaan perilaku <code>''</code> vs <code>NULL</code>.</p>
  <p><strong>Sumber:</strong> Oracle Corporation, <em>Oracle Database 21c PL/SQL Packages and Types Reference</em> (<a href="https://docs.oracle.com/en/database/oracle/oracle-database/21/arpls/database-pl-sql-packages-and-types-reference.pdf">docs.oracle.com/en/database/oracle/oracle-database/21/arpls</a>)</p>
  </details>
  <details>
  <summary><h3>E. Kepatuhan Audit Eksternal (SOX, OJK, ISO 27001) dan Tata Kelola Perubahan Data</h3></summary>
  <p><strong>Catatan:</strong> Kontrol teknis database untuk integritas jejak audit di industri teregulasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Melindungi tabel <code>audit_log</code> agar append-only dan memantau perubahan DDL melalui Event Trigger.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Prinsip <em>immutability</em>: akun aplikasi tidak memiliki hak <code>UPDATE/DELETE/TRUNCATE</code> pada <code>audit_log</code>.</li>
    <li>Trigger audit memakai <code>SECURITY DEFINER</code> milik peran khusus <code>audit_owner</code>.</li>
    <li><em>Event Trigger</em> (<code>ddl_command_end</code>) atau <code>pgaudit</code> mencatat perubahan skema/trigger.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kebijakan <em>least privilege</em>: <code>REVOKE UPDATE, DELETE, TRUNCATE ON audit_log FROM app_user, app_owner;</code> menjamin 100% catatan log terlindungi dari akun aplikasi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pisahkan pemilik <code>audit_log</code> (<code>audit_owner</code>) dari peran aplikasi. 2. Gunakan trigger <code>SECURITY DEFINER</code> untuk menulis log. 3. Aktifkan logging DDL atau <code>pgaudit</code>.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Auditor menguji penghapusan log memakai akun aplikasi; sistem menolak dengan <code>permission denied for table audit_log</code> karena kepemilikan terisolasi pada <code>audit_owner</code>. Latihan: Bagaimana mendeteksi jika DBA menonaktifkan trigger sementara? Jawaban: Aktifkan <code>log_statement = 'ddl'</code> ke log terpusat atau pasang Event Trigger pada <code>ALTER TABLE</code>.</p>
  <h4>Batas Cakupan</h4>
  <p>Membahas kontrol teknis audit di RDBMS; regulasi hukum lengkap di luar cakupan.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan Bab 14A dan Bab 15 ke kepatuhan enterprise.</p>
  <h4>Kesalahan umum</h4>
  <p>Membuat pemilik tabel <code>audit_log</code> sama dengan akun aplikasi sehingga aplikasi dapat menghapus jejaknya sendiri.</p>
  <p><strong>Sumber:</strong> PostgreSQL Global Development Group, <em>PostgreSQL Documentation (current): Bab 41 (PL/pgSQL)</em> (<a href="https://www.postgresql.org/docs/current/plpgsql.html">postgresql.org/docs/current/plpgsql.html</a>)</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Tata Kelola, Versi Kode Basis Data, dan Daftar Periksa Siap Produksi</h2></summary>
<p><strong>Catatan:</strong> Bab penutup ini membahas pengelolaan kode View, Function, Procedure, dan Trigger di Git, deployment zero-downtime, penjadwalan, dokumentasi katalog, dan daftar periksa rilis produksi.</p>
  <details>
  <summary><h3>A. Pengelolaan Kode View, Function, dan Trigger dalam Sistem Kontrol Versi (Git &amp; Migrasi)</h3></summary>
  <p><strong>Catatan:</strong> Sinkronisasi objek prosedural antara Git dan database produksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengelola file SQL deklaratif memakai skrip <em>repeatable migrations</em> (<code>R__*.sql</code>) di Flyway/Liquibase.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Berbeda dari tabel (migrasi versi <code>V__</code>), objek prosedural memakai pola deklaratif <code>CREATE OR REPLACE</code> (<code>R__</code>).</li>
    <li>Alat migrasi hanya mengeksekusi ulang file yang checksum-nya berubah.</li>
    <li>Larang edit objek langsung di server produksi untuk mencegah <em>schema drift</em>.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Dari 40 file fungsi dan 15 view yang dikelola via <code>R__*.sql</code>, pembaruan pada 2 file hanya mengeksekusi ulang 2 file tersebut (efisiensi 96,4%).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Simpan satu objek/modul per file SQL di Git dengan <code>CREATE OR REPLACE</code>. 2. Buat definisi trigger idempoten (<code>DROP TRIGGER IF EXISTS ...; CREATE TRIGGER ...;</code>). 3. Jalankan migrasi otomatis lewat CI/CD.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Perubahan rumus di <code>R__fn_pajak.sql</code> mengubah hash berkas sehingga Flyway mengeksekusi ulang definisi fungsi secara otomatis tanpa membuat skrip versi <code>V45__</code> baru. Latihan: Kapan <code>CREATE OR REPLACE VIEW</code> gagal? Jawaban: Saat menghapus kolom atau mengubah urutan/tipe kolom di tengah view yang sudah ada.</p>
  <h4>Batas Cakupan</h4>
  <p>Membahas manajemen versi objek prosedural; administrasi CI/CD penuh di luar lingkup.</p>
  <h4>Keterkaitan</h4>
  <p>Mengatasi tantangan dependensi Bab 1D.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengedit fungsi atau trigger langsung di server produksi tanpa memasukkannya ke Git.</p>
  <p><strong>Sumber:</strong> PostgreSQL Global Development Group, <em>PostgreSQL Documentation (current): Bab 41 (PL/pgSQL)</em> (<a href="https://www.postgresql.org/docs/current/plpgsql.html">postgresql.org/docs/current/plpgsql.html</a>)</p>
  </details>
  <details>
  <summary><h3>B. Deployment Zero-Downtime untuk View, Function, dan Trigger</h3></summary>
  <p><strong>Catatan:</strong> Strategi pembaruan objek prosedural di sistem aktif 24/7.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menerapkan pola <em>Expand-and-Contract</em> dan <code>lock_timeout</code> agar rilis DDL tidak memblokir trafik.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Mengubah daftar parameter fungsi di PostgreSQL menciptakan <em>overload</em> baru, bukan menimpa versi lama.</li>
    <li>Gunakan parameter <code>DEFAULT NULL</code> di akhir atau pola Expand-and-Contract.</li>
    <li>Selalu pasang <code>SET lock_timeout = '3s'</code> sebelum DDL agar tidak memicu antrean blokir.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika kueri laporan berdurasi 60 detik memegang kunci baca pada <code>v_laporan</code>, <code>DROP VIEW</code> tanpa <code>lock_timeout</code> memblokir seluruh trafik <code>SELECT</code> baru hingga 60 detik.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Awali skrip DDL dengan <code>SET lock_timeout = '2s';</code>. 2. Tambah parameter baru dengan nilai <code>DEFAULT</code>. 3. Hindari <code>DROP ... CASCADE</code> di produksi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Menambah parameter <code>p_kode_promo text DEFAULT NULL</code> ke <code>fn_hitung_diskon(p_total numeric)</code> membuat pemanggil lama (1 argumen) dan baru (2 argumen) berjalan serentak tanpa downtime. Latihan: Apa bahaya <code>CREATE OR REPLACE FUNCTION fn_a(int, text)</code> atas <code>fn_a(int)</code>? Jawaban: Tercipta dua overload berbeda, bukan penggantian fungsi lama.</p>
  <h4>Batas Cakupan</h4>
  <p>Membahas deployment zero-downtime untuk view, function, dan trigger.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi Bab 1D dan 18A.</p>
  <h4>Kesalahan umum</h4>
  <p>Menjalankan <code>DROP FUNCTION ... CASCADE</code> di produksi yang ikut menghapus trigger dan view dependen.</p>
  <p><strong>Sumber:</strong> PostgreSQL Global Development Group, <em>PostgreSQL Documentation (current): Bab 41 (PL/pgSQL)</em> (<a href="https://www.postgresql.org/docs/current/plpgsql.html">postgresql.org/docs/current/plpgsql.html</a>)</p>
  </details>
  <details>
  <summary><h3>C. Penjadwalan Eksekusi Stored Procedure dan Refresh Materialized View</h3></summary>
  <p><strong>Catatan:</strong> Otomasi job berkala di database dan pencegahan eksekusi tumpang tindih.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menggunakan <code>pg_cron</code> / <code>DBMS_SCHEDULER</code> bersama <em>advisory lock</em> agar job berat tidak bertumpuk.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li><code>pg_cron</code> (PostgreSQL) dan <code>DBMS_SCHEDULER</code> (Oracle) menjadwalkan eksekusi SQL/procedure di sisi database.</li>
    <li>Gunakan <code>pg_try_advisory_xact_lock(key)</code> di awal prosedur agar hanya satu instance job yang berjalan pada satu waktu.</li>
    <li>Catat waktu mulai, selesai, dan status ke tabel <code>job_run_log</code>.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika refresh MV rata-rata 4 menit dijadwalkan tiap 5 menit dan suatu saat melambat jadi 7 menit, <code>pg_try_advisory_xact_lock</code> menggagalkan eksekusi ke-2 secara aman tanpa penumpukan beban.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Daftarkan jadwal di <code>pg_cron</code> atau orkestrator. 2. Ambil <code>pg_try_advisory_xact_lock</code> di awal prosedur. 3. Catat metrik durasi ke <code>job_run_log</code>.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: <code>SELECT cron.schedule('refresh-omzet', '15 * * * *', $$ CALL sp_refresh_omzet_aman(); $$);</code> memeriksa <code>pg_try_advisory_xact_lock(7001)</code> sebelum menjalankan <code>REFRESH MATERIALIZED VIEW CONCURRENTLY</code>. Latihan: Mengapa <code>pg_try_advisory_xact_lock</code> lebih aman dari <code>pg_try_advisory_lock</code>? Jawaban: Lock tingkat transaksi otomatis lepas saat commit atau rollback error.</p>
  <h4>Batas Cakupan</h4>
  <p>Membahas penjadwalan procedure dan MV; orkestrasi ETL pipeline dibahas di Buku 13.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan Bab 4E dan Bab 9B.</p>
  <h4>Kesalahan umum</h4>
  <p>Menjadwalkan job berat per menit tanpa advisory lock anti-tumpang-tindih.</p>
  <p><strong>Sumber:</strong> PostgreSQL Documentation: System Administration Functions (Advisory Locks); pg_cron (<a href="https://github.com/citusdata/pg_cron">github.com/citusdata/pg_cron</a>); Oracle Corporation, <em>Oracle Database 21c PL/SQL Packages and Types Reference</em> (<a href="https://docs.oracle.com/en/database/oracle/oracle-database/21/arpls/database-pl-sql-packages-and-types-reference.pdf">docs.oracle.com/en/database/oracle/oracle-database/21/arpls</a>)</p>
  </details>
  <details>
  <summary><h3>D. Dokumentasi Objek Terprogram dengan COMMENT ON dan Katalog Mandiri</h3></summary>
  <p><strong>Catatan:</strong> Pendokumentasian permanen langsung di dalam katalog metadata RDBMS.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyertakan pernyataan <code>COMMENT ON</code> untuk setiap view, function, procedure, dan trigger di skrip migrasi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Komentar <code>COMMENT ON</code> tersimpan di <code>pg_description</code> (PostgreSQL) dan <code>USER_TAB_COMMENTS</code> (Oracle).</li>
    <li>Ditampilkan langsung oleh klien seperti <code>psql</code> (<code>\df+</code>, <code>\d+</code>) dan generator dokumentasi.</li>
    <li>Cantumkan tujuan bisnis, kode error (<code>P00xx</code>), serta dependensi GUC.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Tim dengan 35 fungsi dan 20 trigger yang mendokumentasikan 100% objek via <code>COMMENT ON</code> dapat membuat kamus data otomatis dari 1 kueri ke <code>pg_proc</code> dan <code>pg_description</code>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tambahkan <code>COMMENT ON FUNCTION/TRIGGER ... IS '...';</code> di setiap file <code>R__*.sql</code>. 2. Tinjau kelengkapan dokumentasi saat code review.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: <code>COMMENT ON TRIGGER trg_10_audit_jurnal ON jurnal IS 'Audit diff JSONB memakai GUC app.actor_id.';</code> langsung muncul saat tim menjalankan <code>\d+ jurnal</code>. Latihan: Mengapa komentar <code>--</code> di luar blok <code>CREATE</code> tidak muncul di kamus data? Jawaban: Karena komentar <code>--</code> dibuang saat parsing SQL dan tidak masuk katalog metadata.</p>
  <h4>Batas Cakupan</h4>
  <p>Membahas dokumentasi katalog objek terprogram.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi Bab 1D dan 18A.</p>
  <h4>Kesalahan umum</h4>
  <p>Membiarkan puluhan trigger dan fungsi produksi tanpa keterangan tujuan dan efek sampingnya.</p>
  <p><strong>Sumber:</strong> PostgreSQL Global Development Group, <em>PostgreSQL Documentation (current): Bab 41 (PL/pgSQL)</em> (<a href="https://www.postgresql.org/docs/current/plpgsql.html">postgresql.org/docs/current/plpgsql.html</a>)</p>
  </details>
  <details>
  <summary><h3>E. Daftar Periksa Audit Siap Produksi (Production Readiness Checklist)</h3></summary>
  <p><strong>Catatan:</strong> Verifikasi akhir sebelum merilis objek prosedural ke produksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengaudit seluruh view, trigger, function, dan procedure terhadap 6 pilar mutu sebelum deployment.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pilar Kebenaran: constraint <code>CHECK/FK</code> diutamakan; kasus <code>NULL</code> dan pindah induk tertangani.</li>
    <li>Pilar Keamanan: <code>SECURITY DEFINER</code> mengunci <code>search_path</code>, hak <code>PUBLIC</code> dicabut, SQL dinamis memakai <code>USING/%I</code>.</li>
    <li>Pilar Konkurensi &amp; Performa: validasi kuota memakai <code>FOR UPDATE</code>, trigger massal memakai <code>WHEN/STATEMENT</code>.</li>
    <li>Pilar Observabilitas &amp; Rilis: kode error jelas, skrip memakai <code>lock_timeout</code>, teruji di <code>pgTAP/utPLSQL</code>.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Daftar periksa berjumlah 12 butir kendali (2 butir per pilar dari 6 pilar utama); kelulusan rilis mensyaratkan skor 12/12 (100%).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Lakukan tinjauan 12 butir saat PR review. 2. Verifikasi rencana eksekusi pada volume data realistis. 3. Siapkan skrip rollback untuk setiap file <code>R__*.sql</code>.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Audit pra-rilis modul pembayaran menemukan 11/12 butir lulus dan 1 gagal (<code>SECURITY DEFINER</code> lupa <code>SET search_path</code>); setelah diperbaiki menjadi 12/12, rilis berjalan tanpa insiden. Latihan: Mengapa uji performa harus memakai volume data realistis (mis. 1 juta baris)? Jawaban: Karena kueri non-SARGable atau row trigger tampak cepat pada 100 baris namun memicu timeout di produksi.</p>
  <h4>Batas Cakupan</h4>
  <p>Membahas daftar periksa siap produksi seluruh materi Buku 06.</p>
  <h4>Keterkaitan</h4>
  <p>Merangkum seluruh Buku 06 dari Bab 1 hingga Bab 18D.</p>
  <h4>Kesalahan umum</h4>
  <p>Merilis objek prosedural ke produksi setelah hanya lulus uji 5 baris data sampel tanpa audit keamanan dan konkurensi.</p>
  <p><strong>Sumber:</strong> Silberschatz, Korth, &amp; Sudarshan (2020), <em>Database System Concepts</em> (ed. 7), Bab 5 &amp; Bab 9</p>
  </details>
</details>
