<h1>SQL untuk BI: Query dan Dashboard</h1>
<h2>Daftar Bab Buku 25</h2>
<p><strong>Batas Cakupan:</strong> SQL untuk BI (agregasi bisnis, agregasi bersyarat, GROUPING SETS/ROLLUP/CUBE, CTE dan recursive CTE, window function, penomoran dan peringkat, analisis deret waktu, kohort dan retensi, funnel dan sessionization, kueri berparameter untuk KPI, filter, drill-down, dan drill-through, semantic view/materialized view, optimasi indeks serta EXPLAIN ANALYZE, pola biaya gudang data awan, serta studi kasus industri perbankan dan telekomunikasi Indonesia). TIDAK membahas SQL dasar (dibahas di Buku 01–06, rumpun Basis Data Relasional dan SQL), antarmuka alat BI seperti Tableau/Power BI (Buku 24), narasi UX data storytelling (Buku 26), dashboard operasional SRE/Grafana (Buku 27), maupun tata kelola data enterprise dan UU PDP (Buku 28).</p>
<details>
<summary><h2>Bab 1: Fondasi SQL Analitik untuk Business Intelligence</h2></summary>
<p><strong>Catatan:</strong> Membahas pergeseran pola pikir dari kueri transaksional menuju kueri analitik BI, arsitektur grain data, kontrak metrik, dan urutan eksekusi logis pada mesin basis data relasional maupun gudang data.</p>
<details>
<summary><h3>A. Pergeseran dari Kueri Transaksional ke Kueri Analitik BI</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membedakan tuntutan performa, pola baca, serta desain kueri SQL untuk beban kerja pelaporan analitik dibanding operasi aplikasi harian.</p>
<h4>Poin bahasan</h4><ul><li>Karakteristik beban OLAP: pemindaian kolom lebar, agregasi jutaan baris, dan frekuensi tulis terjadwal.</li><li>Prinsip idempotensi kueri laporan agar angka historis konsisten saat dieksekusi ulang.</li><li>Pemisahan kueri eksploratif ad-hoc dari kueri produksi dashboard yang terikat SLA waktu muat.</li><li>Peran SQL sebagai bahasa kontrak antara rekayasa data dan analis bisnis.</li></ul>
<h4>Definisi &amp; notasi</h4><p>OLAP (Online Analytical Processing) adalah pola komputasi berorientasi baca-massif untuk agregasi historis; grain adalah tingkat rincian terkecil yang diwakili satu baris dalam tabel hasil kueri.</p>
<h4>Rumus &amp; prosedur</h4><p>1. Identifikasi pertanyaan bisnis dan frekuensi pembaruan laporan. 2. Pastikan sumber tabel bukan tabel produksi aktif tanpa replika baca. 3. Pilih kolom eksplisit tanpa bintang liar. 4. Validasi waktu eksekusi pada rentang tanggal puncak sebelum ditautkan ke dashboard.</p>
<h4>Contoh &amp; latihan</h4><p>Tim analis e-commerce memindahkan kueri total transaksi harian dari tabel order aktif ke replika analitik. Latihan: audit 3 kueri pelaporan yang lambat dan ubah menjadi kueri berbasis partisi tanggal dengan pemilihan kolom selektif.</p>
<h4>Batas Cakupan</h4><p>Tidak mengulas konfigurasi replikasi server maupun sintaks DDL dasar pembuatan tabel yang dibahas pada Buku 01–06.</p>
<h4>Keterkaitan</h4><p>Menjadi pijakan seluruh bab selanjutnya dalam merancang kueri BI yang cepat dan dapat diaudit. Sumber: Tanimura (2021, SQL for Data Analysis, Bab 1: Analysis with SQL).</p>
<h4>Kesalahan umum</h4><p>Menjalankan kueri agregasi tanpa filter waktu langsung di basis data produksi hingga mengganggu transaksi pelanggan.</p>
</details>
<details>
<summary><h3>B. Urutan Eksekusi Logis SQL untuk Debugging KPI</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menerapkan urutan evaluasi klausa SQL guna mendiagnosis anomali angka, filter yang keliru, dan kegagalan alias kolom.</p>
<h4>Poin bahasan</h4><ul><li>Urutan evaluasi standar: FROM/JOIN, WHERE, GROUP BY, HAVING, WINDOW, SELECT, DISTINCT, ORDER BY, LIMIT.</li><li>Mengapa alias yang didefinisikan pada SELECT belum dapat dipanggil pada klausa WHERE atau HAVING di sebagian besar mesin SQL.</li><li>Perbedaan waktu penyaringan baris oleh WHERE sebelum agregasi dan HAVING setelah agregasi.</li><li>Posisi evaluasi fungsi jendela setelah GROUP BY namun sebelum ORDER BY.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Logical Query Processing adalah rangkaian tahap konseptual penentuan himpunan baris oleh mesin SQL, terlepas dari optimasi fisik yang dilakukan query planner.</p>
<h4>Rumus &amp; prosedur</h4><p>1. Tulis ulang kueri secara mental mengikuti urutan FROM sampai LIMIT. 2. Periksa apakah kondisi filter menguji kolom mentah (WHERE) atau nilai teragregasi (HAVING). 3. Bila menyaring hasil window function, bungkus kueri dalam CTE atau gunakan QUALIFY jika dialek mendukung.</p>
<h4>Contoh &amp; latihan</h4><p>Analis heran mengapa <code>WHERE total_belanja > 1000000</code> menghasilkan galat alias tidak ditemukan. Latihan: urutkan ulang logika kueri penjualan bulanan yang menggabungkan <code>INNER JOIN</code>, filter wilayah di <code>WHERE</code>, dan batas omzet cabang di <code>HAVING</code>.</p>
<h4>Batas Cakupan</h4><p>Fokus pada evaluasi logis ANSI SQL, bukan pengoptimalan parser internal mesin basis data tertentu.</p>
<h4>Keterkaitan</h4><p>Mendukung debugging agregasi bersyarat di Bab 2 serta fungsi jendela di Bab 6 hingga Bab 8. Sumber: PostgreSQL Docs (7.2 Table Expressions — urutan evaluasi klausa SELECT/WHERE/GROUP BY/HAVING).</p>
<h4>Kesalahan umum</h4><p>Menempatkan filter dimensi non-agregat di dalam HAVING sehingga mesin mengagregasi terlalu banyak baris yang seharusnya dibuang lebih awal.</p>
</details>
<details>
<summary><h3>C. Kontrak Grain Data dan Pencegahan Fanout Join</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menjamin keakuratan angka KPI dengan mengunci tingkat rincian baris pada setiap tahap penggabungan tabel fakta dan dimensi.</p>
<h4>Poin bahasan</h4><ul><li>Definisi kunci primer unik dan pengujian kardinalitas hubungan satu-ke-banyak atau banyak-ke-banyak.</li><li>Mekanisme terjadinya fanout yang menggandakan nilai metrik moneter saat dua tabel rincian digabungkan langsung.</li><li>Strategi pre-aggregation di dalam CTE sebelum melakukan penggabungan lintas domain fakta.</li><li>Uji paritas jumlah baris (<code>COUNT(*)</code>) dan total nilai (<code>SUM</code>) sebelum dan sesudah setiap JOIN.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Fanout (chasm/fan trap) adalah ledakan jumlah baris hasil JOIN ketika satu baris pada sisi kiri cocok dengan banyak baris pada sisi kanan sehingga metrik penjumlahan membengkak semu.</p>
<h4>Rumus &amp; prosedur</h4><p>1. Jalankan <code>SELECT kunci, COUNT(*) FROM tbl GROUP BY 1 HAVING COUNT(*) &gt; 1</code> untuk memverifikasi keunikan. 2. Agregasikan masing-masing tabel anak ke grain yang sama (misal per <code>customer_id, bulan</code>). 3. Gabungkan CTE hasil agregasi. 4. Bandingkan total <code>SUM(nominal)</code> sebelum dan sesudah JOIN.</p>
<h4>Contoh &amp; latihan</h4><p>Satu order Rp200.000 dengan 2 item dan 2 cicilan pembayaran (Rp100.000 x 2) saat di-JOIN langsung menghasilkan 2 x 2 = 4 baris sehingga SUM(nilai_order) membengkak menjadi Rp800.000 (4x lipat). Setelah pre-aggregation per order_id, total kembali tepat Rp200.000. Latihan: audit 2 kueri multi-join dan uji paritas SUM sebelum serta sesudah agregasi.</p>
<h4>Batas Cakupan</h4><p>Desain fisik star schema di antarmuka Power BI berada pada Buku 24; di sini fokus sepenuhnya pada kueri SQL.</p>
<h4>Keterkaitan</h4><p>Menjadi prasyarat wajib sebelum membangun tabel metrik multidimensi di Bab 3 dan Bab 12. Sumber: Tanimura (2021, Bab 2: Preparing Data — pemeriksaan grain dan join).</p>
<h4>Kesalahan umum</h4><p>Menambahkan <code>DISTINCT</code> secara refleks untuk menutupi duplikasi hasil JOIN tanpa memperbaiki kesalahan grain sumber.</p>
</details>
<details>
<summary><h3>D. Penanganan NULL, Pembagian Nol, dan Konsistensi Tipe Data</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Melindungi kueri dashboard dari nilai kosong yang menyesatkan, galat pembagian nol, serta pemotongan presisi bilangan.</p>
<h4>Poin bahasan</h4><ul><li>Perilaku nilai NULL dalam agregasi <code>COUNT(*)</code>, <code>COUNT(kolom)</code>, <code>SUM</code>, dan <code>AVG</code>.</li><li>Penggunaan <code>COALESCE</code> dan <code>NULLIF</code> untuk menjaga perhitungan rasio agar tidak gagal di tengah pemuatan dashboard.</li><li>Risiko integer division pada PostgreSQL dan cara mengatasinya dengan casting <code>NUMERIC</code> atau pengali <code>1.0</code>.</li><li>Standardisasi zona waktu (<code>TIMESTAMPTZ</code>) pada pemotongan tanggal transaksi lintas wilayah Indonesia.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Safe Division adalah pola ekspresi <code>pembilang / NULLIF(penyebut, 0)</code> yang mengembalikan NULL daripada galat run-time saat penyebut bernilai nol.</p>
<h4>Rumus &amp; prosedur</h4><p>1. Periksa rasio NULL pada setiap kolom metrik. 2. Ganti pembagi langsung dengan <code>NULLIF(penyebut, 0)</code>. 3. Konversi bilangan bulat ke <code>DECIMAL</code> atau <code>NUMERIC</code> sebelum menghitung persentase. 4. Konversi timestamp UTC ke <code>Asia/Jakarta</code> sebelum memotong batas harian.</p>
<h4>Contoh &amp; latihan</h4><p>Rasio konversi toko baru menghasilkan galat division by zero ketika jumlah pengunjung bernilai 0 pada hari pertama. Latihan: tulis ekspresi konversi aman bertipe numerik dua desimal dengan <code>COALESCE</code> hanya pada tampilan akhir bila diperlukan.</p>
<h4>Batas Cakupan</h4><p>Tidak membahas pembersihan data hulu dalam pipeline ETL/ELT seperti dbt atau Spark.</p>
<h4>Keterkaitan</h4><p>Melengkapi perhitungan KPI komposit di Bab 2 dan penyusunan tampilan semantik di Bab 14. Sumber: PostgreSQL Docs (7.2 Table Expressions); Tanimura (2021, Bab 2).</p>
<h4>Kesalahan umum</h4><p>Mengganti seluruh NULL dengan angka nol sebelum menghitung <code>AVG()</code> sehingga menurunkan rata-rata bisnis secara tidak sah.</p>
</details>
<details>
<summary><h3>E. Merancang Kueri SQL yang Dapat Diaudit dan Dipelihara</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menyusun standar penulisan, dokumentasi logika bisnis, dan struktur modular kueri BI agar mudah diverifikasi tim analis.</p>
<h4>Poin bahasan</h4><ul><li>Penamaan CTE yang deskriptif sesuai tahap transformasi (sumber, pembersihan, agregasi, keluaran akhir).</li><li>Penempatan komentar singkat pada konstanta bisnis seperti kode produk aktif atau tanggal cut-off.</li><li>Konvensi huruf kapital pada kata kunci SQL dan penulisan satu kolom per baris untuk mempermudah git diff.</li><li>Pola header dokumentasi internal kueri yang mencatat pemilik metrik, grain akhir, dan dependensi tabel.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Auditability SQL adalah keterlacakan setiap angka keluaran kembali ke aturan penyaringan, definisi tabel sumber, dan rumus agregasi tanpa ambiguitas.</p>
<h4>Rumus &amp; prosedur</h4><p>1. Tambahkan blok komentar header berisi tujuan, grain, dan pemilik metrik. 2. Pisahkan filter bisnis inti di satu CTE awal. 3. Gunakan alias eksplisit pada setiap kolom hasil agregasi. 4. Hindari nomor posisi <code>GROUP BY 1</code> jika kueri sering dimodifikasi banyak kontributor.</p>
<h4>Contoh &amp; latihan</h4><p>Tim keuangan dan pemasaran memperdebatkan definisi pelanggan aktif. Latihan: refaktor satu kueri panjang bersarang menjadi rangkaian CTE bernama jelas dengan komentar aturan kelayakan transaksi lunas.</p>
<h4>Batas Cakupan</h4><p>Tidak membahas orkestrasi CI/CD Git penuh atau manajemen katalog enterprise yang dibahas pada Buku 28.</p>
<h4>Keterkaitan</h4><p>Menjembatani praktik CTE pada Bab 4 dan standar dokumentasi kamus KPI di Bab 12. Sumber: Tanimura (2021, Bab 1 &amp; Bab 8: Creating Complex Data Sets).</p>
<h4>Kesalahan umum</h4><p>Menumpuk aturan bisnis tersembunyi seperti <code>status_code NOT IN (4, 7, 9)</code> tanpa keterangan makna kode tersebut.</p>
</details>
</details>
<details>
<summary><h2>Bab 2: Agregasi Bisnis dan Metrik Bersyarat untuk KPI</h2></summary>
<p><strong>Catatan:</strong> Mengulas teknik agregasi tingkat lanjut untuk membangun scorecard KPI eksekutif dalam satu kali pemindaian tabel tanpa penggabungan berulang.</p>
<details>
<summary><h3>A. Agregasi Bersyarat dengan FILTER dan CASE WHEN</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghitung banyak metrik segmentasi secara paralel dalam satu pass kueri menggunakan kondisional agregasi.</p>
<h4>Poin bahasan</h4><ul><li>Sintaks standar SQL <code>COUNT(*) FILTER (WHERE kondisi)</code> pada PostgreSQL dan kompatibilitas lintas mesin via <code>CASE WHEN</code>.</li><li>Pembuatan perbandingan saluran penjualan (web, aplikasi, gerai) sebagai kolom berdampingan.</li><li>Pembedaan <code>SUM(CASE WHEN ... THEN nilai ELSE 0 END)</code> dibanding tanpa <code>ELSE 0</code> terhadap hasil NULL.</li><li>Keuntungan performa satu kali pemindaian tabel dibanding melakukan beberapa subquery atau self-join.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Conditional Aggregation adalah penerapan fungsi agregat terhadap subset baris terpilih di dalam satu blok GROUP BY melalui predikat logis per metrik.</p>
<h4>Rumus &amp; prosedur</h4><p>1. Tetapkan dimensi baris utama di <code>GROUP BY</code> (misal bulan atau cabang). 2. Definisikan setiap segmen sebagai kolom agregasi bersyarat terpisah. 3. Gunakan <code>0</code> pada <code>SUM</code> bila ketiadaan baris bermakna nol, namun biarkan <code>NULL</code> pada <code>AVG</code>. 4. Verifikasi jumlah segmen sama dengan total agregat.</p>
<h4>Contoh &amp; latihan</h4><p>Dashboard eksekutif menampilkan jumlah transaksi berhasil, gagal, dan dikembalikan dalam satu baris per provinsi. Latihan: tulis kueri ringkasan mingguan dengan <code>FILTER (WHERE ...)</code> lalu konversi ke <code>CASE WHEN</code> agar portabel ke BigQuery.</p>
<h4>Batas Cakupan</h4><p>Pivot dinamis dengan jumlah kolom tak terbatas saat run-time tidak dibahas karena ditangani lapisan BI.</p>
<h4>Keterkaitan</h4><p>Menjadi teknik inti dalam penghitungan metrik komparasi di Bab 3 dan rasio corong di Bab 11. Sumber: PostgreSQL Docs (7.2 Table Expressions — filter agregat); Tanimura (2021, Bab 2).</p>
<h4>Kesalahan umum</h4><p>Memasukkan <code>ELSE 0</code> ke dalam <code>COUNT(CASE WHEN kondisi THEN id ELSE 0 END)</code> sehingga semua baris tetap terhitung.</p>
</details>
<details>
<summary><h3>B. Rasio Tertimbang, Rata-Rata Harmonis, dan Anti-Rata-Rata Semu</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghitung metrik persentase dan rata-rata agregat secara matematis benar tanpa jatuh ke jebakan rata-rata dari rata-rata.</p>
<h4>Poin bahasan</h4><ul><li>Rumus rasio tingkat agregat <code>SUM(pembilang) / NULLIF(SUM(penyebut), 0)</code> dibanding <code>AVG(rasio_baris)</code>.</li><li>Perhitungan rata-rata tertimbang untuk margin produk, suku bunga efektif, dan durasi layanan.</li><li>Skenario di mana rata-rata aritmetika menyembunyikan dampak transaksi bernilai ekstrem.</li><li>Pengujian rekonsiliasi antara tabel regional dan ringkasan nasional.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Weighted Ratio (rasio gabungan) adalah pembagian total komponen pembilang terhadap total komponen penyebut pada grain yang diminta, bukan rerata persentase tiap baris. Harmonic Mean (rata-rata harmonis) adalah kebalikan dari rata-rata kebalikan nilai positif: n / SUM(1 / x_i), tepat untuk merata-ratakan laju/kecepatan atau rasio harga.</p>
<h4>Rumus &amp; prosedur</h4><p>1. Simpan komponen dasar (<code>laba_kotor</code> dan <code>pendapatan</code>) pada tabel perantara. 2. Jangan mengambil rata-rata kolom persentase prahitung. 3. Hitung ulang persentase pada tingkat <code>GROUP BY</code> laporan akhir. 4. Bandingkan angka agregat dengan rata-rata sederhana untuk memahami deviasi bobot.</p>
<h4>Contoh &amp; latihan</h4><p>Cabang A mencatat margin 50% (laba Rp5 juta dari Rp10 juta) dan Cabang B margin 10% (laba Rp9 juta dari Rp90 juta); margin gabungan sebenarnya Rp14 juta / Rp100 juta = 14%, bukan 30%. Untuk laju kirim 40 km/jam pergi dan 60 km/jam pulang pada jarak sama, rata-rata harmonisnya 2 / (1/40 + 1/60) = 48 km/jam (bukan 50 km/jam). Latihan: bangun kueri margin tertimbang dan kecepatan rata-rata harmonis kurir per wilayah.</p>
<h4>Batas Cakupan</h4><p>Teori inferensi statistik dan uji hipotesis dibahas pada Buku 18–20, bukan pada buku kueri BI ini.</p>
<h4>Keterkaitan</h4><p>Penting bagi perancangan drill-down di Bab 13 dan validasi metrik keuangan perbankan di Bab 17. Sumber: Tanimura (2021, Bab 2: Preparing Data — rasio dan agregasi tertimbang).</p>
<h4>Kesalahan umum</h4><p>Mengagregasi ulang kolom <code>persentase_margin</code> atau <code>rasio_konversi</code> menggunakan <code>AVG()</code> di tingkat nasional.</p>
</details>
<details>
<summary><h3>C. Distinct Count, Kardinalitas, dan Estimasi HyperLogLog</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengukur jumlah entitas unik secara akurat serta memahami kapan fungsi perkiraan dipakai pada tabel miliaran baris.</p>
<h4>Poin bahasan</h4><ul><li>Biaya memori dan pengurutan di balik <code>COUNT(DISTINCT user_id)</code> pada skala puluhan juta baris.</li><li>Sifat non-aditif metrik unik: mengapa <code>DAU</code> harian tidak dapat dijumlahkan menjadi <code>MAU</code> bulanan.</li><li>Alternatif aproksimasi seperti <code>APPROX_COUNT_DISTINCT</code> pada BigQuery dan kapan deviasi di bawah 1% dapat diterima.</li><li>Strategi menjaga metrik unik eksak untuk pelaporan regulasi dan keuangan.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Non-additive Metric adalah ukuran bisnis yang tidak sah dijumlahkan lintas dimensi atau waktu, misalnya jumlah nasabah aktif unik.</p>
<h4>Rumus &amp; prosedur</h4><p>1. Tentukan apakah laporan mewajibkan angka eksak (keuangan/audit) atau tren cepat (eksplorasi trafik). 2. Hitung <code>COUNT(DISTINCT)</code> langsung dari tabel transaksi pada grain laporan. 3. Untuk dashboard interaktif skala besar, bandingkan galat dan kecepatan <code>APPROX_COUNT_DISTINCT</code>. 4. Dokumentasikan toleransi galat di kamus metrik.</p>
<h4>Contoh &amp; latihan</h4><p>Analis produk membandingkan jumlah pengguna aktif bulanan aplikasi menggunakan <code>COUNT(DISTINCT user_id)</code> versus <code>APPROX_COUNT_DISTINCT(user_id)</code>. Latihan: uji perbedaan keduanya pada dataset harian dan bulanan.</p>
<h4>Batas Cakupan</h4><p>Tidak membahas implementasi algoritma probabilistik HyperLogLog pada tingkat bit.</p>
<h4>Keterkaitan</h4><p>Relevan langsung dengan analisis retensi dan kohort pada Bab 10. Sumber: BigQuery Docs (Approximate aggregate functions — APPROX_COUNT_DISTINCT &amp; HyperLogLog++).</p>
<h4>Kesalahan umum</h4><p>Menjumlahkan angka pengguna unik harian dari tujuh hari untuk menyajikan pengguna aktif mingguan.</p>
</details>
<details>
<summary><h3>D. Distribusi Bisnis: Kuantil, Persentil, dan Deteksi Outlier</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memperkaya KPI rata-rata dengan ukuran sebaran seperti median, P90, P95, serta rentang antarkuartil langsung dari SQL.</p>
<h4>Poin bahasan</h4><ul><li>Penggunaan fungsi agregat terurut <code>PERCENTILE_CONT</code> (kontinu) dan <code>PERCENTILE_DISC</code> (diskret) pada PostgreSQL.</li><li>Penerapan <code>APPROX_QUANTILES</code> pada BigQuery untuk meringkas waktu kirim atau nilai keranjang belanja.</li><li>Perbedaan bisnis antara median dan rata-rata pada distribusi pendapatan yang miring ke kanan.</li><li>Pola pengelompokan nilai ke dalam bucket histogram statis untuk visualisasi distribusi.</li></ul>
<h4>Definisi &amp; notasi</h4><p>PERCENTILE_CONT(0.5) menghitung median dengan interpolasi linier ketika jumlah baris genap, sedangkan PERCENTILE_DISC(0.5) mengembalikan nilai aktual yang ada pada tabel.</p>
<h4>Rumus &amp; prosedur</h4><p>1. Jalankan ringkasan <code>MIN</code>, <code>P25</code>, <code>P50</code>, <code>P75</code>, <code>P95</code>, dan <code>MAX</code> pada kolom target. 2. Hitung selisih <code>P75 - P25</code> (IQR) sebagai ukuran sebaran yang tahan outlier. 3. Tandai baris di atas <code>P75 + 1.5 * IQR</code> bila diperlukan untuk tinjauan anomali. 4. Sajikan berdampingan dengan <code>AVG</code> agar pemangku kepentingan melihat kemencengan data.</p>
<h4>Contoh &amp; latihan</h4><p>Rata-rata durasi pengiriman tercatat 3,8 hari, namun P90 mencapai 9 hari akibat beberapa rute antarpulau. Latihan: bangun kueri distribusi waktu penyelesaian tiket layanan pelanggan per kota.</p>
<h4>Batas Cakupan</h4><p>Tidak mengulas pemodelan distribusi probabilitas teoritis atau uji normalitas statistik.</p>
<h4>Keterkaitan</h4><p>Melengkapi analisis kinerja transaksi serta SLA di Bab 17 dan Bab 18. Sumber: BigQuery Docs (Approximate aggregate functions — APPROX_QUANTILES); PostgreSQL Docs (7.2 Table Expressions — klausa agregat &amp; filter).</p>
<h4>Kesalahan umum</h4><p>Menggunakan rata-rata tunggal sebagai target SLA sehingga mengabaikan keluhan 10% pelanggan terlambat.</p>
</details>
<details>
<summary><h3>E. Pengelompokan Dinamis dan Binning Metrik Berbasis CASE</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengklasifikasikan entitas numerik seperti usia, nominal kredit, atau frekuensi transaksi ke dalam segmen bisnis terstruktur.</p>
<h4>Poin bahasan</h4><ul><li>Urutan evaluasi top-down pada ekspresi <code>CASE WHEN</code> untuk mencegah tumpang tindih batas interval.</li><li>Penanganan batas inklusif dan eksklusif (<code>>=</code> dan <code><</code>) agar tidak ada celah nilai desimal.</li><li>Pembuatan kolom urutan tampilan (<code>sort_order</code>) agar segmen terurut logis di grafik dashboard, bukan alfabetis.</li><li>Opsi <code>WIDTH_BUCKET</code> untuk interval seragam tanpa menulis puluhan cabang <code>WHEN</code>.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Data Binning adalah proses memetakan nilai kontinu menjadi kategori diskret berurutan guna mempermudah perbandingan agregasi antar segmen.</p>
<h4>Rumus &amp; prosedur</h4><p>1. Tetapkan batas segmen yang disepakati tim bisnis tanpa celah. 2. Tulis cabang <code>CASE WHEN</code> berurutan dari terkecil ke terbesar. 3. Tambahkan kolom pendamping <code>tier_order</code> bernilai integer untuk pengurutan. 4. Validasi bahwa tidak ada nilai aktual yang jatuh ke cabang <code>ELSE 'Tak Terkategori'</code>.</p>
<h4>Contoh &amp; latihan</h4><p>Pengelompokan saldo rekening nasabah menjadi '< Rp1 Jt', 'Rp1–10 Jt', 'Rp10–100 Jt', dan '> Rp100 Jt' lengkap dengan <code>sort_order</code> 1–4. Latihan: klasifikasikan durasi keterlambatan pembayaran menjadi kategori kolektibilitas.</p>
<h4>Batas Cakupan</h4><p>Segmentasi berbasis klasterisasi machine learning seperti K-Means dibahas di rumpun Sains Data.</p>
<h4>Keterkaitan</h4><p>Menjadi dasar pembuatan matriks dimensi segmen untuk analisis kohort di Bab 10. Sumber: Tanimura (2021, Bab 2: Preparing Data — binning dan CASE).</p>
<h4>Kesalahan umum</h4><p>Menggunakan <code>BETWEEN 1 AND 10</code> lalu <code>BETWEEN 11 AND 20</code> sehingga angka desimal <code>10.5</code> gagal masuk ke kedua kategori.</p>
</details>
</details>
<details>
<summary><h2>Bab 3: Agregasi Multidimensi: GROUPING SETS, ROLLUP, dan CUBE</h2></summary>
<p><strong>Catatan:</strong> Memanfaatkan ekstensi GROUP BY standar SQL untuk menghasilkan subtotal, grand total, dan ringkasan lintas hierarki dalam satu kueri terpadu.</p>
<details>
<summary><h3>A. Menghindari UNION ALL Berulang dengan GROUPING SETS</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengganti rangkaian kueri agregasi yang digabung <code>UNION ALL</code> dengan satu ekspresi <code>GROUPING SETS</code> yang ringkas dan efisien.</p>
<h4>Poin bahasan</h4><ul><li>Perbandingan struktur dan rencana eksekusi <code>UNION ALL</code> bertingkat melawan <code>GROUPING SETS</code>.</li><li>Penulisan kombinasi dimensi eksplisit seperti <code>((wilayah, produk), (wilayah), ())</code>.</li><li>Pengurangan pemindaian tabel berulang pada dataset pelaporan bulanan berskala besar.</li><li>Kapan <code>GROUPING SETS</code> lebih hemat dibanding tabel ringkasan terpisah.</li></ul>
<h4>Definisi &amp; notasi</h4><p>GROUPING SETS adalah ekstensi klausa GROUP BY yang memungkinkan satu kueri menghasilkan beberapa tingkat agregasi sekaligus dalam satu tabel keluaran.</p>
<h4>Rumus &amp; prosedur</h4><p>1. Daftarkan seluruh kombinasi dimensi yang diminta laporan. 2. Satukan dalam sintaks <code>GROUP BY GROUPING SETS ((...), (...), ())</code>. 3. Sertakan tuple kosong <code>()</code> bila grand total dibutuhkan. 4. Bandingkan hasil dan waktu eksekusi terhadap versi <code>UNION ALL</code>.</p>
<h4>Contoh &amp; latihan</h4><p>Laporan penjualan nasional membutuhkan total per wilayah-kategori, per wilayah, per kategori, dan grand total. Latihan: ubah empat blok <code>SELECT ... UNION ALL</code> menjadi satu kueri <code>GROUPING SETS</code>.</p>
<h4>Batas Cakupan</h4><p>Tidak membahas pemodelan OLAP cube multidimensi fisik seperti MDX atau SSAS.</p>
<h4>Keterkaitan</h4><p>Mempersiapkan agregasi bertingkat untuk fitur subtotal pada drill-down di Bab 13. Sumber: PostgreSQL Docs (7.2.4 GROUPING SETS, CUBE, and ROLLUP).</p>
<h4>Kesalahan umum</h4><p>Menghapus baris grand total dengan filter <code>WHERE wilayah IS NOT NULL</code> tanpa memeriksa fungsi <code>GROUPING()</code>.</p>
</details>
<details>
<summary><h3>B. Subtotal Hierarkis Menggunakan ROLLUP</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghasilkan ringkasan berjenjang mengikuti urutan hierarki organisasi, geografi, atau kalender menggunakan <code>ROLLUP</code>.</p>
<h4>Poin bahasan</h4><ul><li>Perbedaan makna urutan argumen <code>ROLLUP(tahun, kuartal, bulan)</code> dibanding <code>ROLLUP(bulan, kuartal, tahun)</code>.</li><li>Hubungan langsung jumlah level <code>ROLLUP</code> (<i>n</i> + 1 himpunan pengelompokan untuk <i>n</i> dimensi).</li><li>Penggunaan tuple gabungan dalam <code>ROLLUP</code> agar atribut berkorelasi tidak dipecah sembarangan.</li><li>Penerapan pada laporan keuangan berjenjang seperti regional, area, dan cabang.</li></ul>
<h4>Definisi &amp; notasi</h4><p>ROLLUP(a, b, c) adalah pintasan sintaks untuk <code>GROUPING SETS ((a, b, c), (a, b), (a), ())</code> yang membentuk subtotal dari kanan ke kiri.</p>
<h4>Rumus &amp; prosedur</h4><p>1. Urutkan kolom hierarki dari level paling makro ke paling mikro. 2. Bungkus pasangan kode-nama seperti <code>(kode_wilayah, nama_wilayah)</code> dalam tanda kurung agar tidak melahirkan subtotal aneh. 3. Periksa jumlah baris keluaran dan kebenaran setiap subtotal terhadap grand total.</p>
<h4>Contoh &amp; latihan</h4><p>Laporan omzet per <code>(provinsi, kota, toko)</code> dengan subtotal provinsi dan total nasional. Latihan: susun kueri <code>ROLLUP</code> penjualan tahun-kuartal-bulan beserta penanda baris subtotal.</p>
<h4>Batas Cakupan</h4><p>Hierarki tidak beraturan (parent-child rekursif) ditangani di Bab 5 menggunakan recursive CTE.</p>
<h4>Keterkaitan</h4><p>Berhubungan erat dengan fungsi identifikasi subtotal <code>GROUPING()</code> pada Bab 3D. Sumber: PostgreSQL Docs (7.2.4 GROUPING SETS, CUBE, and ROLLUP).</p>
<h4>Kesalahan umum</h4><p>Menuliskan <code>ROLLUP(kode_cabang, nama_cabang)</code> tanpa tanda kurung pasangan sehingga muncul subtotal tak bermakna per kode cabang tanpa nama.</p>
</details>
<details>
<summary><h3>C. Analisis Matriks Silang dengan CUBE</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghitung seluruh permutasi subtotal lintas dimensi independen dengan <code>CUBE</code> secara terkendali.</p>
<h4>Poin bahasan</h4><ul><li>Ekspansi kombinatorial <code>CUBE</code> sebesar 2<sup><i>n</i></sup> himpunan pengelompokan untuk <i>n</i> kolom.</li><li>Kasus penggunaan tepat seperti analisis dua atau tiga dimensi kecil (saluran, segmen, produk).</li><li>Strategi membatasi dimensi guna mencegah ledakan ukuran hasil kueri.</li><li>Penerapan filter pasca-agregasi untuk memangkas kombinasi yang jarang terisi.</li></ul>
<h4>Definisi &amp; notasi</h4><p>CUBE(a, b) adalah bentuk ringkas dari <code>GROUPING SETS ((a, b), (a), (b), ())</code> yang memproduksi seluruh kemungkinan irisan agregasi.</p>
<h4>Rumus &amp; prosedur</h4><p>1. Pastikan jumlah kolom di dalam <code>CUBE</code> kecil (umumnya 2–3 dimensi). 2. Perkirakan jumlah baris keluaran sebelum menjalankan pada tabel besar. 3. Gunakan <code>CUBE</code> hanya ketika pemangku kepentingan benar-benar membutuhkan seluruh irisan silang.</p>
<h4>Contoh &amp; latihan</h4><p>Evaluasi volume klaim asuransi berdasarkan <code>CUBE(jenis_polis, kanal_penjualan, kelompok_usia)</code>. Latihan: hitung proyeksi jumlah baris maksimum ketika menambahkan dimensi keempat berisi 50 nilai unik.</p>
<h4>Batas Cakupan</h4><p>Tidak menggantikan kebutuhan mesin OLAP in-memory untuk eksplorasi kubus 10+ dimensi.</p>
<h4>Keterkaitan</h4><p>Menjadi opsi alternatif dari <code>GROUPING SETS</code> ketika semua kombinasi marginal diperlukan. Sumber: PostgreSQL Docs (7.2.4 GROUPING SETS, CUBE, and ROLLUP).</p>
<h4>Kesalahan umum</h4><p>Memasukkan kolom berkardinalitas tinggi seperti <code>customer_id</code> ke dalam <code>CUBE</code> hingga menghabiskan memori sementara.</p>
</details>
<details>
<summary><h3>D. Membedakan NULL Asli dari Subtotal dengan GROUPING()</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mencegah salah tafsir baris grand total sebagai data hilang dengan memanfaatkan fungsi <code>GROUPING()</code> dan <code>GROUPING_ID()</code>.</p>
<h4>Poin bahasan</h4><ul><li>Kembalian biner <code>0</code> untuk baris dimensi riil dan <code>1</code> untuk baris hasil pelipatan subtotal.</li><li>Pemanfaatan <code>GROUPING_ID(a, b)</code> untuk mengodekan tingkat agregasi sebagai bilangan bulat tunggal.</li><li>Pelabelan bersih seperti <code>'TOTAL NASIONAL'</code> atau <code>'SEMUA KATEGORI'</code> menggunakan <code>CASE WHEN GROUPING(kolom) = 1</code>.</li><li>Penggunaan penanda level untuk memudahkan penyaringan di alat visualisasi BI.</li></ul>
<h4>Definisi &amp; notasi</h4><p>GROUPING(kolom) adalah fungsi penanda yang bernilai 1 apabila kolom terkait bernilai NULL akibat agregasi subtotal/grand total, dan bernilai 0 apabila baris berasal dari data asli.</p>
<h4>Rumus &amp; prosedur</h4><p>1. Sertakan <code>GROUPING(dimensi)</code> pada klausa SELECT. 2. Gunakan nilainya untuk memberi label <code>'Semua'</code> pada baris agregat tanpa mengubah data NULL asli. 3. Tambahkan kolom <code>level_id</code> berbasis <code>GROUPING_ID</code> agar dashboard dapat memisahkan baris total dari detail.</p>
<h4>Contoh &amp; latihan</h4><p>Pada data pelanggan, sebagian baris memiliki <code>kota IS NULL</code> karena pengguna belum mengisi alamat. Latihan: bedakan baris <code>kota IS NULL</code> asli dari subtotal nasional menggunakan <code>GROUPING(kota)</code>.</p>
<h4>Batas Cakupan</h4><p>Dukungan sintaks <code>GROUPING_ID</code> sedikit berbeda antar dialek; fokus utama pada PostgreSQL dan ANSI SQL.</p>
<h4>Keterkaitan</h4><p>Melengkapi desain kueri <code>ROLLUP</code> dan <code>CUBE</code> pada Bab 3B dan Bab 3C. Sumber: PostgreSQL Docs (7.2.4 GROUPING SETS — fungsi GROUPING dan GROUPING_ID).</p>
<h4>Kesalahan umum</h4><p>Menggunakan <code>COALESCE(kota, 'Total')</code> tanpa <code>GROUPING()</code> sehingga data pelanggan tanpa alamat ikut diberi label Total.</p>
</details>
<details>
<summary><h3>E. Menghindari Perhitungan Ganda saat Mengonsumsi Output Subtotal</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menyusun kontrak penggunaan tabel hasil agregasi multidimensi agar alat BI tidak menjumlahkan baris detail bersama baris subtotal.</p>
<h4>Poin bahasan</h4><ul><li>Bahaya menggabungkan baris detail dan grand total dalam satu visualisasi batang atau pie chart.</li><li>Pola kolom <code>is_total</code> atau <code>aggregation_level</code> sebagai filter wajib di sisi kueri atau semantic layer.</li><li>Pengujian silang jumlah seluruh baris pada <code>level = detail</code> harus sama persis dengan nilai <code>level = grand_total</code>.</li><li>Kapan mengirim data granular ke BI versus mengirim hasil <code>ROLLUP</code> teragregasi.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Double Counting Risk adalah penggandaan nilai metrik yang terjadi ketika baris subtotal ikut terjumlahkan bersama baris pembentuknya di lapisan visualisasi.</p>
<h4>Rumus &amp; prosedur</h4><p>1. Tambahkan kolom <code>agg_level</code> eksplisit dari <code>GROUPING_ID()</code>. 2. Verifikasi <code>SUM(omzet)</code> pada <code>agg_level = 0</code> sama dengan <code>omzet</code> pada baris grand total. 3. Dokumentasikan bahwa konsumen kueri wajib memfilter tepat satu <code>agg_level</code> per komponen visual.</p>
<h4>Contoh &amp; latihan</h4><p>Ekspor tabel <code>ROLLUP</code> cabang ke spreadsheet menyebabkan staf menjumlahkan seluruh kolom sehingga omzet membengkak dua kali lipat. Latihan: rancang kueri view yang memisahkan <code>agg_level</code> dan tambahkan query rekonsiliasi otomatis.</p>
<h4>Batas Cakupan</h4><p>Konfigurasi filter halaman di Tableau atau Power BI dibahas pada Buku 24.</p>
<h4>Keterkaitan</h4><p>Menjembatani pembahasan model data bersih menuju pola CTE modular pada Bab 4. Sumber: PostgreSQL Docs (7.2.4); Tanimura (2021, Bab 2).</p>
<h4>Kesalahan umum</h4><p>Mengirim tabel campuran level detail dan subtotal tanpa kolom penanda tingkat agregasi.</p>
</details>
</details>
<details>
<summary><h2>Bab 4: Common Table Expressions (CTE) dan Modularitas Kueri BI</h2></summary>
<p><strong>Catatan:</strong> Mengubah kueri bersarang panjang menjadi alur transformasi langkah demi langkah yang mudah diuji, dioptimalkan, dan digunakan kembali oleh tim BI.</p>
<details>
<summary><h3>A. Arsitektur Pipeline Transformasi dengan WITH Berantai</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mendesain kueri BI yang kompleks sebagai rangkaian CTE linear yang menyerupai pipeline pemrosesan data.</p>
<h4>Poin bahasan</h4><ul><li>Pola empat lapisan CTE: <code>src_</code> (ekstraksi awal), <code>flt_</code> (penyaringan bisnis), <code>agg_</code> (ringkasan), dan <code>final_</code> (penggabungan keluaran).</li><li>Perbedaan keterbacaan CTE linear dibanding subquery bersarang tiga tingkat ke bawah.</li><li>Kemampuan menggunakan ulang satu CTE pada beberapa titik penggabungan dalam kueri yang sama.</li><li>Teknik debug cepat dengan mengganti <code>SELECT</code> akhir untuk memeriksa output tiap CTE secara terpisah.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Common Table Expression (CTE) adalah himpunan hasil sementara bernama yang didefinisikan dengan klausa <code>WITH</code> dan hanya berlaku selama eksekusi satu pernyataan SQL.</p>
<h4>Rumus &amp; prosedur</h4><p>1. Pecah masalah bisnis menjadi langkah logis tunggal. 2. Tulis satu CTE untuk setiap langkah dengan nama berawalan tahap. 3. Pastikan penyaringan tanggal dilakukan sedini mungkin di CTE pertama. 4. Uji jumlah baris dan nilai agregat per CTE sebelum merangkai output akhir.</p>
<h4>Contoh &amp; latihan</h4><p>Kueri perbandingan penjualan cabang terhadap target kuartalan dipecah menjadi <code>src_orders</code>, <code>src_targets</code>, <code>agg_sales</code>, dan <code>kpi_compare</code>. Latihan: refaktor subquery bersarang menjadi empat CTE linear.</p>
<h4>Batas Cakupan</h4><p>Tidak membahas persistensi orkestrasi model dbt maupun pembuatan tabel perantara terjadwal di Airflow.</p>
<h4>Keterkaitan</h4><p>Menjadi fondasi struktural untuk kueri kohort (Bab 10), corong (Bab 11), dan rekonsiliasi (Bab 12). Sumber: PostgreSQL Docs (7.8 WITH Queries — Common Table Expressions).</p>
<h4>Kesalahan umum</h4><p>Menumpuk semua join, filter, window function, dan formatting string ke dalam satu CTE raksasa.</p>
</details>
<details>
<summary><h3>B. CTE vs Subquery vs Temporary Table</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memilih struktur kueri perantara paling efisien berdasarkan frekuensi pemakaian, ukuran data, dan kebutuhan indeks.</p>
<h4>Poin bahasan</h4><ul><li>Sifat deklaratif CTE dan subquery yang hidup hanya satu pernyataan SQL.</li><li>Keunggulan temporary table ketika hasil antara dipakai oleh banyak kueri berurutan atau membutuhkan indeks tambahan.</li><li>Perilaku planner modern yang dapat melakukan inlining subquery dan CTE non-rekursif.</li><li>Pertimbangan batas hak akses skema pada basis data baca-saja yang sering membatasi pembuatan tabel sementara.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Temporary Table adalah objek tabel fisik berdurasi sesi yang menyimpan baris hasil kueri antara sehingga dapat diindeks dan dirujuk ulang lintas pernyataan.</p>
<h4>Rumus &amp; prosedur</h4><p>1. Gunakan CTE untuk keterbacaan dalam satu kueri tunggal. 2. Gunakan temporary table saat tahap transformasi berat berulang dipakai lebih dari dua kueri laporan atau membutuhkan indeks join. 3. Hindari subquery dalam klausa SELECT per baris (correlated scalar subquery) pada dataset besar.</p>
<h4>Contoh &amp; latihan</h4><p>Proses rekonsiliasi akhir bulan membutuhkan pemindaian tabel jurnal 50 juta baris yang dirujuk oleh 5 kueri laporan berbeda. Latihan: bandingkan waktu total eksekusi lima kueri berbasis CTE versus satu temporary table terindeks.</p>
<h4>Batas Cakupan</h4><p>Manajemen siklus hidup tabel staging permanen dibahas pada buku rekayasa data (Buku 11–16).</p>
<h4>Keterkaitan</h4><p>Langsung berkaitan dengan teknik optimasi performa eksekusi di Bab 15. Sumber: PostgreSQL Docs (7.8 WITH Queries); Winand (Use The Index, Luke).</p>
<h4>Kesalahan umum</h4><p>Mengulang logika kueri berat lima kali di lima CTE terpisah padahal hasilnya identik.</p>
</details>
<details>
<summary><h3>C. MATERIALIZED dan NOT MATERIALIZED pada PostgreSQL</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengendalikan perilaku optimasi CTE pada PostgreSQL 12+ agar predicate pushdown tetap berjalan sesuai kebutuhan performa.</p>
<h4>Poin bahasan</h4><ul><li>Perubahan perilaku PostgreSQL: CTE non-rekursif yang dirujuk sekali kini otomatis dilipat (inlined).</li><li>Penggunaan <code>AS MATERIALIZED</code> saat hasil antara mahal dihitung dan harus dievaluasi tepat satu kali.</li><li>Penggunaan <code>AS NOT MATERIALIZED</code> agar filter <code>WHERE</code> di luar CTE dapat didorong masuk hingga ke indeks sumber.</li><li>Pembuktian perbedaan rencana eksekusi melalui <code>EXPLAIN (ANALYZE, BUFFERS)</code>.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Predicate Pushdown adalah teknik query optimizer yang mendorong kondisi filter ke tahap pembacaan tabel sedini mungkin untuk menekan jumlah baris yang diproses.</p>
<h4>Rumus &amp; prosedur</h4><p>1. Jalankan <code>EXPLAIN ANALYZE</code> pada kueri ber-CTE yang lambat. 2. Cek apakah node <code>CTE Scan</code> muncul dan menghalangi penggunaan indeks. 3. Tambahkan <code>NOT MATERIALIZED</code> jika CTE dirujuk beberapa kali namun tetap perlu memfilter per cabang. 4. Uji ulang buffer read dan durasi eksekusi.</p>
<h4>Contoh &amp; latihan</h4><p>Filter <code>WHERE kode_cabang = 'JKT01'</code> tidak memicu indeks karena CTE dirujuk dua kali sehingga dimaterialisasi oleh PostgreSQL. Latihan: bandingkan rencana eksekusi sebelum dan sesudah memberi petunjuk <code>NOT MATERIALIZED</code>.</p>
<h4>Batas Cakupan</h4><p>Klausa <code>MATERIALIZED</code> spesifik pada PostgreSQL dan tidak tersedia langsung pada BigQuery.</p>
<h4>Keterkaitan</h4><p>Menjadi jembatan penting menuju pembahasan rencana eksekusi di Bab 15. Sumber: PostgreSQL Docs (7.8.3 Common Table Expression Materialization).</p>
<h4>Kesalahan umum</h4><p>Memaksa <code>MATERIALIZED</code> pada semua CTE dengan asumsi selalu mempercepat kueri padahal justru mematikan pemakaian indeks.</p>
</details>
<details>
<summary><h3>D. CTE untuk Reconciling dan Self-Comparison Antar Periode</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memanfaatkan CTE untuk menyandingkan dua himpunan waktu atau dua sumber tabel demi menghitung selisih serta mendeteksi diskrepansi.</p>
<h4>Poin bahasan</h4><ul><li>Pola <code>periode_kini</code> dan <code>periode_lalu</code> yang digabungkan via <code>FULL OUTER JOIN</code> agar item baru dan hilang tetap muncul.</li><li>Penggunaan <code>COALESCE</code> pada kedua sisi join untuk menghitung pertumbuhan absolut dan relatif.</li><li>Deteksi selisih baris antara tabel operasional dan tabel buku besar.</li><li>Pencegahan bias survivor ketika produk yang tidak terjual di bulan berjalan hilang dari <code>INNER JOIN</code>.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Symmetric Reconciliation adalah teknik perbandingan dua himpunan data memakai <code>FULL OUTER JOIN</code> sehingga baris yang hanya ada di kiri maupun hanya ada di kanan tetap terlihat.</p>
<h4>Rumus &amp; prosedur</h4><p>1. Bangun CTE <code>curr</code> dan CTE <code>prev</code> pada grain kunci yang identik. 2. Gabungkan dengan <code>FULL OUTER JOIN</code> menggunakan <code>COALESCE(curr.id, prev.id)</code>. 3. Hitung selisih nominal dan persentase dengan pembagian aman. 4. Kelompokkan hasil menjadi kategori <code>'Bertahan'</code>, <code>'Baru'</code>, dan <code>'Berhenti'</code>.</p>
<h4>Contoh &amp; latihan</h4><p>Produk musiman yang terjual Rp500 juta bulan lalu namun nol bulan ini menghilang saat memakai <code>INNER JOIN</code>. Latihan: ubah kueri perbandingan bulan-ke-bulan ke pola <code>FULL OUTER JOIN</code> antar CTE.</p>
<h4>Batas Cakupan</h4><p>Tidak menggantikan prosedur audit finansial eksternal atau mesin CDC otomatis.</p>
<h4>Keterkaitan</h4><p>Mendukung analisis pertumbuhan YoY/MoM di Bab 9 dan audit data warehouse. Sumber: Tanimura (2021, Bab 8: Creating Complex Data Sets — rekonsiliasi).</p>
<h4>Kesalahan umum</h4><p>Menggunakan <code>LEFT JOIN</code> dari bulan berjalan ke bulan lalu sehingga menghilangkan penurunan 100% dari produk yang berhenti terjual.</p>
</details>
<details>
<summary><h3>E. Penggunaan CTE Guna Menghindari Duplikasi Ekspresi Rumit</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menyederhanakan rumus KPI panjang seperti net revenue atau skor churn agar hanya didefinisikan satu kali dalam kueri.</p>
<h4>Poin bahasan</h4><ul><li>Masalah copy-paste rumus diskon dan pajak berulang di banyak kolom <code>SELECT</code>.</li><li>Sentralisasi definisi metrik dasar dalam satu CTE kalkulasi antara.</li><li>Kemudahan perubahan aturan bisnis di satu lokasi tanpa risiko inkonsistensi antar kolom.</li><li>Pola kueri bersih untuk rasio bersusun seperti Margin Bersih setelah Biaya Akuisisi.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Single Source of Logic (di tingkat kueri) adalah prinsip mendefinisikan ekspresi turunan tepat satu kali di CTE hulu lalu merujuk aliasnya di seluruh tahap hilir.</p>
<h4>Rumus &amp; prosedur</h4><p>1. Identifikasi sub-ekspresi yang muncul lebih dari sekali. 2. Pindahkan ekspresi tersebut ke CTE antara sebagai kolom baru bernama jelas. 3. Rujuk nama kolom tersebut di perhitungan rasio dan kondisi <code>CASE WHEN</code> selanjutnya.</p>
<h4>Contoh &amp; latihan</h4><p>Rumus <code>gross_sales - discount - voucher_subsidy - tax</code> sebelumnya disalin empat kali di satu kueri laporan. Latihan: ekstrak <code>net_revenue</code> ke CTE <code>calc_metrics</code> lalu turunkan margin dan rasio refund dari kolom tunggal tersebut.</p>
<h4>Batas Cakupan</h4><p>Konsistensi rumus lintas banyak dashboard berbeda dikelola melalui semantic view di Bab 14.</p>
<h4>Keterkaitan</h4><p>Melengkapi praktik pemeliharaan kueri di Bab 1E. Sumber: PostgreSQL Docs (7.8 WITH Queries); Tanimura (2021, Bab 8).</p>
<h4>Kesalahan umum</h4><p>Memperbarui potongan pajak di kolom <code>net_revenue</code> tetapi lupa memperbarui rumus yang sama di kolom <code>rasio_margin</code>.</p>
</details>
</details>
<details>
<summary><h2>Bab 5: Recursive CTE untuk Hierarki Organisasi dan Kalender BI</h2></summary>
<p><strong>Catatan:</strong> Menguasai kueri rekursif standar SQL guna menelusuri struktur pohon bertingkat serta membangkitkan deret tanggal lengkap tanpa tabel kalender fisik.</p>
<details>
<summary><h3>A. Struktur Anchor Member dan Recursive Member</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memahami mekanisme eksekusi iteratif <code>WITH RECURSIVE</code> serta menulis batas penghentian yang aman.</p>
<h4>Poin bahasan</h4><ul><li>Dua bagian wajib: kueri jangkar (titik awal) dan kueri rekursif yang dihubungkan dengan <code>UNION ALL</code>.</li><li>Penggunaan kolom <code>depth</code> untuk melacak kedalaman tingkat hierarki.</li><li>Peran <code>UNION</code> dibanding <code>UNION ALL</code> serta batasan <code>depth</code> guna mencegah looping tanpa akhir.</li><li>Batas iterasi default pada beberapa mesin basis data seperti PostgreSQL dan SQL Server.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Recursive CTE adalah ekspresi tabel sementara yang merujuk dirinya sendiri secara bertahap hingga iterasi terakhir tidak lagi mengembalikan baris baru.</p>
<h4>Rumus &amp; prosedur</h4><p>1. Tulis anchor member yang memilih simpul akar (misal <code>parent_id IS NULL</code>). 2. Tulis recursive member yang melakukan <code>JOIN</code> dari tabel sumber ke nama CTE sendiri. 3. Tambahkan penghitung <code>depth + 1</code> dan syarat pengaman <code>WHERE depth < 20</code>. 4. Uji pada sampel pohon kecil.</p>
<h4>Contoh &amp; latihan</h4><p>Menampilkan jalur pelaporan karyawan dari direktur utama hingga staf operasional. Latihan: tulis kueri rekursif yang mencetak ID, nama, dan level kedalaman setiap simpul.</p>
<h4>Batas Cakupan</h4><p>Tidak membahas algoritma graf kompleks seperti shortest path berbobot atau deteksi komunitas.</p>
<h4>Keterkaitan</h4><p>Menjadi prasyarat bagi roll-up anggaran dan hierarki wilayah pada Bab 5B hingga Bab 5C. Sumber: PostgreSQL Docs (7.8.2 Recursive Queries).</p>
<h4>Kesalahan umum</h4><p>Melupakan kondisi pengaman kedalaman pada data yang mengandung referensi melingkar sehingga kueri macet.</p>
</details>
<details>
<summary><h3>B. Roll-Up Hierarki Organisasi dan Bagan Akun Keuangan</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengagregasi biaya atau pendapatan dari simpul daun paling bawah naik ke setiap tingkat manajer atau akun induk.</p>
<h4>Poin bahasan</h4><ul><li>Pola penelusuran pasangan <code>(ancestor_id, descendant_id)</code> menggunakan CTE rekursif (closure table dinamis).</li><li>Penggabungan tabel transaksi fakta ke sisi <code>descendant_id</code> lalu <code>GROUP BY ancestor_id</code>.</li><li>Menghitung total biaya langsung versus biaya gabungan seluruh unit bawahan.</li><li>Penerapan pada bagan akun (Chart of Accounts) laporan laba rugi berjenjang.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Hierarchy Roll-Up adalah agregasi nilai numerik dari seluruh simpul turunan (descendant) menuju simpul induknya (ancestor) di sepanjang rantai hierarki.</p>
<h4>Rumus &amp; prosedur</h4><p>1. Gunakan recursive CTE untuk membangkitkan relasi setiap simpul terhadap seluruh leluhurnya. 2. Gabungkan CTE tersebut dengan tabel fakta pada <code>descendant_id</code>. 3. Agregasikan <code>SUM(nominal)</code> per <code>ancestor_id</code>. 4. Verifikasi total puncak sama dengan jumlah seluruh simpul daun.</p>
<h4>Contoh &amp; latihan</h4><p>Laporan biaya operasional perusahaan menampilkan pengeluaran masing-masing manajer sekaligus total unit di bawahnya. Latihan: bangun kueri roll-up saldo beban dari akun detail ke kelompok akun induk.</p>
<h4>Batas Cakupan</h4><p>Tidak membahas perubahan historis struktur organisasi (SCD Type 2) secara rinci di luar snapshot aktif.</p>
<h4>Keterkaitan</h4><p>Melengkapi agregasi <code>ROLLUP</code> kolom tetap pada Bab 3 untuk struktur pohon dengan kedalaman tidak seragam. Sumber: PostgreSQL Docs (7.8.2 Recursive Queries — penelusuran pohon).</p>
<h4>Kesalahan umum</h4><p>Menghitung <code>SUM(nominal)</code> pada semua level sekaligus setelah roll-up sehingga biaya cabang terhitung berulang kali.</p>
</details>
<details>
<summary><h3>C. Deteksi Siklus Data dan Jalur Breadcrumb pada Pohon</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membangun string jalur penuh (<code>path</code>) untuk filter BI sekaligus menangkap kesalahan data melingkar sebelum mencapai dashboard.</p>
<h4>Poin bahasan</h4><ul><li>Konstruksi path teks seperti <code>'Indonesia > Jawa Barat > Bandung'</code> atau array jalur <code>ARRAY[id]</code>.</li><li>Pengecekan siklus menggunakan operator <code>NOT (child.id = ANY(path_array))</code> pada PostgreSQL.</li><li>Penggunaan penanda boolean <code>is_cycle</code> agar baris bermasalah dapat dikirim ke laporan kualitas data.</li><li>Format jalur hierarki yang ramah untuk kotak pencarian atau slicer di alat BI.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Cycle Detection adalah verifikasi bahwa simpul anak yang sedang dikunjungi belum pernah muncul di daftar leluhur pada jalur iterasi berjalan.</p>
<h4>Rumus &amp; prosedur</h4><p>1. Simpan riwayat kunjungan dalam array <code>ARRAY[id]</code> atau string berpemisah pada anchor member. 2. Pada tahap rekursif, periksa apakah <code>id</code> anak sudah ada di dalam array tersebut. 3. Hentikan ekspansi bila siklus terdeteksi dan catat di kolom penanda.</p>
<h4>Contoh &amp; latihan</h4><p>Kesalahan input membuat Divisi A memiliki induk Divisi B dan sebaliknya. Latihan: modifikasi kueri hierarki agar mencetak jalur <code>path</code> sekaligus memisahkan baris bersiklus.</p>
<h4>Batas Cakupan</h4><p>Pencegahan siklus di sisi input aplikasi ditangani melalui constraint atau validasi backend.</p>
<h4>Keterkaitan</h4><p>Menjaga kestabilan tampilan hierarki pada kueri drill-down di Bab 13. Sumber: PostgreSQL Docs (7.8.2.2 Cycle Detection).</p>
<h4>Kesalahan umum</h4><p>Menggabungkan string path tanpa pembatas unik sehingga pengecekan substring salah menandai ID <code>'1'</code> ada di dalam <code>'10'</code>.</p>
</details>
<details>
<summary><h3>D. Pembangkitan Deret Tanggal (Date Spine) untuk Tren Tanpa Celah</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghasilkan deret kalender kontinu di SQL agar grafik tren harian tetap menampilkan angka nol pada tanggal tanpa transaksi.</p>
<h4>Poin bahasan</h4><ul><li>Pola <code>WITH RECURSIVE</code> untuk membuat rentang tanggal dinamis lintas dialek SQL.</li><li>Alternatif bawaan cepat seperti <code>generate_series()</code> pada PostgreSQL dan <code>GENERATE_DATE_ARRAY()</code> pada BigQuery.</li><li>Penggunaan <code>LEFT JOIN</code> dari <code>date_spine</code> ke tabel fakta teragregasi guna mengisi celah hari libur.</li><li>Menghindari pergeseran rata-rata bergerak akibat tanggal yang hilang.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Date Spine adalah tabel atau CTE berisi tepat satu baris untuk setiap hari, minggu, atau bulan secara kontinu tanpa jeda dalam rentang analisis.</p>
<h4>Rumus &amp; prosedur</h4><p>1. Tentukan tanggal awal dan akhir dari parameter atau <code>MIN/MAX</code> tabel fakta. 2. Bangkitkan deret tanggal lengkap. 3. Lakukan <code>LEFT JOIN</code> ke metrik harian yang sudah diagregasi. 4. Ganti nilai metrik NULL menjadi <code>0</code> untuk hari tanpa transaksi.</p>
<h4>Contoh &amp; latihan</h4><p>Gerai tutup pada tanggal libur nasional sehingga data 1 Januari hilang dan memotong sumbu grafik garis. Latihan: bangun kueri deret 90 hari terakhir dengan <code>COALESCE(jumlah_transaksi, 0)</code>.</p>
<h4>Batas Cakupan</h4><p>Untuk beban produksi berulang, pembuatan tabel fisik <code>dim_date</code> lengkap dengan penanda libur tetap disarankan.</p>
<h4>Keterkaitan</h4><p>Menjadi prasyarat wajib bagi perhitungan rata-rata bergerak 7 hari di Bab 9. Sumber: PostgreSQL Docs (7.8.2 Recursive Queries); Tanimura (2021, Bab 3: Time Series).</p>
<h4>Kesalahan umum</h4><p>Memfilter kolom tabel fakta kanan di dalam klausa <code>WHERE</code> setelah <code>LEFT JOIN</code>, yang secara tidak sengaja mengubahnya kembali menjadi <code>INNER JOIN</code>.</p>
</details>
<details>
<summary><h3>E. Ekspansi Rentang Aktif Langganan menjadi Deret Harian</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengubah data kontrak bertanggal mulai-selesai menjadi jumlah pelanggan aktif per hari atau bulan untuk laporan SaaS dan telco.</p>
<h4>Poin bahasan</h4><ul><li>Penggabungan <code>date_spine</code> dengan rentang <code>[start_date, end_date]</code> menggunakan operator ketidaksamaan.</li><li>Penanganan kontrak aktif terbuka di mana <code>end_date IS NULL</code> memakai <code>COALESCE(end_date, CURRENT_DATE)</code>.</li><li>Pembagian pendapatan kontrak tahunan menjadi pendapatan harian (prorata) untuk MRR/ARR.</li><li>Waspada ledakan baris saat rentang beberapa tahun dikalikan jutaan pelanggan aktif.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Range Expansion adalah transformasi satu baris interval waktu menjadi satu baris per unit periode (hari/bulan) agar metrik saldo aktif dapat dihitung langsung.</p>
<h4>Rumus &amp; prosedur</h4><p>1. Pilih granularity paling makro yang dibutuhkan laporan (bulanan bila hanya melapor MRR). 2. Bentuk <code>date_spine</code> dengan tanggal akhir atau awal bulan. 3. Gabungkan kondisi <code>spine_month BETWEEN start_month AND end_month</code>. 4. Agregasikan jumlah pelanggan aktif dan nilai prorata per bulan.</p>
<h4>Contoh &amp; latihan</h4><p>Perusahaan SaaS menghitung MRR bulanan dari kontrak 12 bulan yang dibayar di muka. Latihan: tulis kueri ekspansi bulanan untuk 10 kontrak simulasi termasuk dua kontrak yang masih aktif (<code>end_date IS NULL</code>).</p>
<h4>Batas Cakupan</h4><p>Aturan akuntansi pengakuan pendapatan GAAP/PSAK detail di luar lingkup kueri analitik ini.</p>
<h4>Keterkaitan</h4><p>Menghubungkan konsep rekursif ke analisis retensi dan MRR perbankan/telco di Bab 10 dan Bab 18. Sumber: Tanimura (2021, Bab 3: Time Series Analysis — date spine).</p>
<h4>Kesalahan umum</h4><p>Menghitung selisih tanggal secara inklusif di awal dan akhir bulan sehingga satu hari terhitung ganda pada bulan yang bersebelahan.</p>
</details>
</details>
<details>
<summary><h2>Bab 6: Konsep Inti Window Functions pada SQL Analitik</h2></summary>
<p><strong>Catatan:</strong> Memperkenalkan kekuatan fungsi jendela yang memungkinkan perhitungan agregat, peringkat, dan perbandingan baris tanpa mengurangi jumlah baris hasil kueri.</p>
<details>
<summary><h3>A. Perbedaan Fundamental GROUP BY dan OVER()</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memahami bagaimana fungsi jendela mempertahankan rincian baris sambil menyertakan konteks agregat tingkat grup.</p>
<h4>Poin bahasan</h4><ul><li>Klausa <code>GROUP BY</code> meruntuhkan banyak baris menjadi satu baris per grup; <code>OVER()</code> mempertahankan setiap baris.</li><li>Menampilkan nilai transaksi individu berdampingan dengan total omzet cabang dan persentase kontribusinya.</li><li>Penggunaan blok <code>OVER()</code> kosong untuk mengacu pada seluruh himpunan hasil kueri.</li><li>Dampak urutan evaluasi: window function melihat hasil setelah <code>WHERE</code>, <code>GROUP BY</code>, dan <code>HAVING</code> selesai.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Window Function adalah fungsi SQL yang melakukan kalkulasi lintas himpunan baris terkait (jendela) relatif terhadap baris saat ini tanpa menggabungkan baris-baris tersebut.</p>
<h4>Rumus &amp; prosedur</h4><p>1. Pastikan kueri dasar sudah memiliki grain yang diinginkan. 2. Tambahkan fungsi agregat diikuti <code>OVER()</code>. 3. Bandingkan jumlah baris sebelum dan sesudah penambahan fungsi jendela untuk memastikan tidak berubah. 4. Hitung porsi tiap baris terhadap total jendela.</p>
<h4>Contoh &amp; latihan</h4><p>Menampilkan setiap produk beserta omzetnya, total omzet kategorinya, dan persentase kontribusi produk terhadap kategori dalam satu baris. Latihan: ubah kueri yang sebelumnya memakai self-join agregat menjadi window function.</p>
<h4>Batas Cakupan</h4><p>Sintaks lanjut klausa <code>PARTITION BY</code> dan frame baris diuraikan detail pada subbab berikutnya.</p>
<h4>Keterkaitan</h4><p>Menjadi pintu masuk menuju Bab 7 (ranking), Bab 8 (frame), dan Bab 9 (deret waktu). Sumber: PostgreSQL Docs (3.5 Window Functions); BigQuery Docs (Window function calls).</p>
<h4>Kesalahan umum</h4><p>Mencoba memfilter hasil window function langsung di dalam <code>WHERE</code> pada blok kueri yang sama.</p>
</details>
<details>
<summary><h3>B. Partisi Data dengan PARTITION BY</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengisolasi batas kalkulasi fungsi jendela berdasarkan segmen bisnis seperti cabang, wilayah, atau kategori produk.</p>
<h4>Poin bahasan</h4><ul><li>Peran <code>PARTITION BY</code> dalam mereset kalkulasi agregat atau peringkat di setiap kelompok unik.</li><li>Partisi multi-kolom seperti <code>PARTITION BY wilayah, tahun</code>.</li><li>Perbedaan perilaku <code>PARTITION BY</code> saat nilai kolom bernilai NULL (semua NULL berkumpul dalam satu partisi).</li><li>Hubungan penyusunan partisi yang selaras dengan urutan pengelompokan laporan BI.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Partition dalam konteks window function adalah subset baris dari himpunan hasil kueri yang memiliki nilai identik pada daftar ekspresi di dalam <code>PARTITION BY</code>.</p>
<h4>Rumus &amp; prosedur</h4><p>1. Tentukan lingkup reset perhitungan (misalnya ulang dari 1 setiap berganti bulan). 2. Cantumkan dimensi tersebut di dalam <code>PARTITION BY</code>. 3. Pastikan tidak menyertakan kolom berlebih yang memecah kelompok menjadi satu baris tunggal. 4. Validasi hasil pada dua partisi berbeda.</p>
<h4>Contoh &amp; latihan</h4><p>Menghitung pangsa pasar tiap produk di dalam masing-masing provinsi secara terpisah. Latihan: tulis dua metrik jendela berbeda (<code>PARTITION BY provinsi</code> dan <code>OVER()</code>) untuk melihat kontribusi lokal dan nasional.</p>
<h4>Batas Cakupan</h4><p>Berbeda dari physical partitioning tabel di disk yang dibahas pada Bab 16.</p>
<h4>Keterkaitan</h4><p>Menentukan perilaku reset seluruh fungsi ranking di Bab 7 dan kumulatif di Bab 8. Sumber: PostgreSQL Docs (3.5 Window Functions — PARTITION BY).</p>
<h4>Kesalahan umum</h4><p>Mengosongkan <code>PARTITION BY</code> saat seharusnya mereset total berjalan per pelanggan atau per tahun.</p>
</details>
<details>
<summary><h3>C. Pengurutan dalam Jendela dengan ORDER BY</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengendalikan arah urutan baris di dalam partisi dan memahami efek samping default frame ketika <code>ORDER BY</code> hadir.</p>
<h4>Poin bahasan</h4><ul><li>Perbedaan <code>ORDER BY</code> di dalam <code>OVER()</code> (urutan evaluasi jendela) melawan <code>ORDER BY</code> di akhir kueri (urutan tampilan).</li><li>Perilaku bawaan penting SQL: menambahkan <code>ORDER BY</code> di <code>OVER()</code> otomatis mengaktifkan frame <code>RANGE BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW</code>.</li><li>Penentuan <code>NULLS FIRST</code> atau <code>NULLS LAST</code> untuk mencegah nilai kosong mendominasi urutan peringkat.</li><li>Penggunaan pemecah seri deterministik (misal <code>, order_id</code>) agar hasil tidak berubah acak antar eksekusi.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Deterministic Window Ordering adalah penyertaan kolom kunci unik sebagai pengurut terakhir di <code>OVER(ORDER BY ...)</code> sehingga setiap ikatan nilai memiliki urutan tetap.</p>
<h4>Rumus &amp; prosedur</h4><p>1. Tentukan kolom pengurut utama dan arahnya (<code>ASC</code>/<code>DESC</code>). 2. Tambahkan <code>NULLS LAST</code> bila nilai kosong harus ditempatkan di bawah. 3. Sertakan kolom unik sebagai pemecah seri. 4. Periksa apakah hasil akhir juga membutuhkan <code>ORDER BY</code> luar yang terpisah.</p>
<h4>Contoh &amp; latihan</h4><p>Urutan transaksi pelanggan yang terjadi pada menit yang sama bergeser tiap kueri dijalankan ulang. Latihan: tambahkan <code>transaction_id</code> sebagai tie-breaker pada <code>OVER(PARTITION BY customer_id ORDER BY created_at, transaction_id)</code>.</p>
<h4>Batas Cakupan</h4><p>Tidak membahas algoritma pengurutan eksternal pada disk mesin basis data.</p>
<h4>Keterkaitan</h4><p>Langsung memengaruhi akurasi nilai kumulatif serta <code>LAG</code>/<code>LEAD</code> di Bab 8 dan Bab 9. Sumber: BigQuery Docs (Window function calls — ORDER BY &amp; frame default).</p>
<h4>Kesalahan umum</h4><p>Mengira <code>ORDER BY</code> di dalam <code>OVER()</code> menjamin baris keluaran akhir dashboard selalu tampil berurutan.</p>
</details>
<details>
<summary><h3>D. Klausa WINDOW Bernama dan QUALIFY untuk Keringkasan</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghindari pengulangan definisi partisi yang panjang dan menyaring hasil window function secara ringkas.</p>
<h4>Poin bahasan</h4><ul><li>Penggunaan klausa <code>WINDOW w AS (PARTITION BY ... ORDER BY ...)</code> pada PostgreSQL dan BigQuery.</li><li>Pemakaian ulang jendela bernama oleh banyak fungsi agregat dan ranking sekaligus.</li><li>Klausa <code>QUALIFY</code> (tersedia di BigQuery, Snowflake, DuckDB) sebagai padanan filter hasil window function tanpa subquery pembungkus.</li><li>Alternatif portabel menggunakan CTE untuk mesin SQL yang belum mendukung <code>QUALIFY</code>.</li></ul>
<h4>Definisi &amp; notasi</h4><p>QUALIFY adalah klausa penyaring khusus pada beberapa gudang data modern yang mengevaluasi kondisi terhadap keluaran fungsi jendela setelah tahap WINDOW selesai.</p>
<h4>Rumus &amp; prosedur</h4><p>1. Jika tiga kolom memakai <code>OVER(PARTITION BY a ORDER BY b)</code> yang sama, deklarasikan sebagai <code>WINDOW w_ab AS (...)</code>. 2. Pada BigQuery, gunakan <code>QUALIFY ROW_NUMBER() OVER (...) = 1</code> untuk mengambil baris terbaru. 3. Pada PostgreSQL, bungkus dalam CTE lalu filter di luar.</p>
<h4>Contoh &amp; latihan</h4><p>Kueri metrik toko menulis definisi partisi tanggal yang sama lima kali beruntun. Latihan: refaktor menggunakan klausa <code>WINDOW</code> bernama dan bandingkan panjang kueri dengan versi sebelumnya.</p>
<h4>Batas Cakupan</h4><p>Ketersediaan <code>QUALIFY</code> bergantung dialek; selalu verifikasi versi mesin SQL target.</p>
<h4>Keterkaitan</h4><p>Mempersingkat pola deduplikasi baris terbaru dan Top-N per grup pada Bab 7. Sumber: PostgreSQL Docs (3.5 Window Functions — WINDOW bernama); BigQuery Docs (Window function calls — QUALIFY).</p>
<h4>Kesalahan umum</h4><p>Menulis klausa <code>QUALIFY</code> di dalam kueri PostgreSQL standar yang hanya menerima pola pembungkusan CTE.</p>
</details>
<details>
<summary><h3>E. Menggabungkan GROUP BY dan Window Function dalam Satu Kueri</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menjalankan agregasi dua tahap secara elegan: meringkas baris ke tingkat bulan lalu menghitung pangsa dan pertumbuhan bulanan.</p>
<h4>Poin bahasan</h4><ul><li>Pola sintaks valid seperti <code>SUM(SUM(omzet)) OVER (PARTITION BY tahun)</code>.</li><li>Alasan sintaks tersebut legal: agregat bagian dalam diselesaikan pada tahap <code>GROUP BY</code>, sedangkan agregat luar berjalan pada tahap <code>WINDOW</code>.</li><li>Perbandingan keterbacaan gaya satu lapis versus pemisahan melalui dua CTE.</li><li>Uji konsistensi total kolom jendela terhadap ringkasan independen.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Nested Aggregate-Window adalah pemakaian fungsi agregat hasil <code>GROUP BY</code> sebagai masukan langsung bagi window function dalam satu pernyataan SELECT.</p>
<h4>Rumus &amp; prosedur</h4><p>1. Tulis agregasi <code>GROUP BY</code> terlebih dahulu dan pastikan grain sudah tepat. 2. Bungkus hasil agregat tersebut ke dalam fungsi jendela <code>OVER()</code>. 3. Bila rumus mulai melebihi dua tingkat perhitungan, pisahkan kembali ke CTE agar mudah diaudit.</p>
<h4>Contoh &amp; latihan</h4><p>Menampilkan total penjualan bulanan per cabang sekaligus pangsa penjualan cabang terhadap total tahunan dalam satu query tanpa subquery. Latihan: tulis kueri tersebut menggunakan <code>SUM(SUM(omzet)) OVER(...)</code> lalu bandingkan keterbacaannya dengan versi dua CTE.</p>
<h4>Batas Cakupan</h4><p>Tidak dianjurkan untuk rumus panjang bersyarat ganda yang sulit dibaca rekan setim.</p>
<h4>Keterkaitan</h4><p>Menjadi jembatan praktis menuju seluruh studi kasus BI di Bab 9 hingga Bab 18. Sumber: PostgreSQL Docs (3.5 Window Functions &amp; 7.2 Table Expressions).</p>
<h4>Kesalahan umum</h4><p>Menempatkan kolom non-agregat mentah ke dalam ekspresi luar window function di kueri yang memiliki <code>GROUP BY</code>.</p>
</details>
</details>
<details>
<summary><h2>Bab 7: Fungsi Penomoran, Peringkat, dan Pola Top-N per Grup</h2></summary>
<p><strong>Catatan:</strong> Mengulas perbedaan ROW_NUMBER, RANK, DENSE_RANK, NTILE, serta PERCENT_RANK untuk pemeringkatan produk, deduplikasi snapshot, dan segmentasi RFM.</p>
<details>
<summary><h3>A. Memilih ROW_NUMBER, RANK, dan DENSE_RANK Secara Tepat</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membedakan perilaku penomoran saat terjadi nilai imbang agar peringkat KPI selaras dengan kebijakan insentif bisnis.</p>
<h4>Poin bahasan</h4><ul><li><code>ROW_NUMBER()</code>: nomor urut unik berkesinambungan (1, 2, 3, 4) tanpa jeda meski ada nilai sama.</li><li><code>RANK()</code>: angka sama untuk nilai imbang dengan jeda peringkat berikutnya (1, 2, 2, 4).</li><li><code>DENSE_RANK()</code>: angka sama untuk nilai imbang tanpa jeda peringkat berikutnya (1, 2, 2, 3).</li><li>Dampak pemilihan fungsi pada laporan bonus sales dan daftar produk terlaris.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Ranking Tie Behavior adalah aturan pemberian nomor urut ketika dua atau lebih baris dalam satu partisi memiliki nilai pengurutan yang identik.</p>
<h4>Rumus &amp; prosedur</h4><p>1. Tanyakan kepada pemilik bisnis apakah dua cabang bernilai sama berhak berbagi peringkat atau tetap diurutkan berdasarkan waktu/ID. 2. Gunakan <code>RANK()</code> untuk kompetisi standar, <code>DENSE_RANK()</code> untuk tingkat podium tanpa lompatan, dan <code>ROW_NUMBER()</code> untuk deduplikasi baris tunggal.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh 4 penjual (Rp150 jt, Rp150 jt, Rp120 jt, Rp90 jt): <code>ROW_NUMBER()</code> = 1, 2, 3, 4; <code>RANK()</code> = 1, 1, 3, 4; <code>DENSE_RANK()</code> = 1, 1, 2, 3. Latihan: sajikan ketiga fungsi tersebut berdampingan pada tabel contoh 10 baris beserta dampaknya terhadap bonus Top-2.</p>
<h4>Batas Cakupan</h4><p>Tidak membahas pembobotan skor multikriteria seperti AHP atau TOPSIS.</p>
<h4>Keterkaitan</h4><p>Menjadi dasar langsung bagi pola Top-N per grup pada Bab 7B dan deduplikasi pada Bab 7C. Sumber: BigQuery Docs (Numbering functions — ROW_NUMBER, RANK, DENSE_RANK).</p>
<h4>Kesalahan umum</h4><p>Memakai <code>ROW_NUMBER()</code> untuk laporan Top-3 produk terlaris tanpa pemecah seri sehingga produk beromzet sama terpotong acak.</p>
</details>
<details>
<summary><h3>B. Pola Top-N dan Bottom-N per Kategori Bisnis</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengambil tepat N entitas terbaik atau terburuk pada setiap wilayah, bulan, atau kategori secara portabel.</p>
<h4>Poin bahasan</h4><ul><li>Pemeringkatan dalam CTE lalu penyaringan <code>WHERE rn <= N</code> pada kueri luar.</li><li>Alternatif ringkas <code>QUALIFY DENSE_RANK() OVER (...) <= 5</code> pada BigQuery dan Snowflake.</li><li>Menggabungkan sisa peringkat di luar Top-N menjadi satu baris <code>'Lainnya'</code> untuk visualisasi grafik batang.</li><li>Validasi bahwa setiap partisi menampilkan hingga N item (atau lebih jika memakai <code>RANK()</code> dengan seri).</li></ul>
<h4>Definisi &amp; notasi</h4><p>Top-N per Group adalah pola kueri analitik yang memilih sebagian baris dengan peringkat tertinggi di dalam setiap kelompok dimensi secara independen.</p>
<h4>Rumus &amp; prosedur</h4><p>1. Agregasikan metrik penjualan pada level <code>(kategori, produk)</code>. 2. Berikan peringkat turun berdasarkan <code>SUM(omzet)</code> dalam <code>PARTITION BY kategori</code>. 3. Saring <code><= N</code> di CTE hilir atau labeli sisanya sebagai <code>'Lainnya'</code>. 4. Agregasikan kembali total kategori agar persentase tidak hilang.</p>
<h4>Contoh &amp; latihan</h4><p>Manajemen ritel meminta 3 produk penyumbang omzet terbesar di tiap pulau serta satu baris agregat sisa produk. Latihan: susun kueri Top-3 + <code>'Lainnya'</code> sehingga total per pulau tetap sama dengan omzet penuh.</p>
<h4>Batas Cakupan</h4><p>Pengaturan visual Top-N otomatis pada kartu grafik Tableau dibahas di Buku 24.</p>
<h4>Keterkaitan</h4><p>Sangat berguna saat menyiapkan dataset drill-down ringkas pada Bab 13. Sumber: BigQuery Docs (Numbering functions &amp; QUALIFY); Tanimura (2021, Bab 2).</p>
<h4>Kesalahan umum</h4><p>Menggunakan <code>LIMIT 5</code> di akhir kueri dengan harapan mendapatkan lima baris per kategori, padahal hanya mengembalikan lima baris total.</p>
</details>
<details>
<summary><h3>C. Deduplikasi Snapshot dan Pengambilan Baris Terkini</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membersihkan duplikasi catatan perubahan status atau mengambil posisi saldo terakhir tiap pelanggan menggunakan penomoran jendela.</p>
<h4>Poin bahasan</h4><ul><li>Pola <code>ROW_NUMBER() OVER (PARTITION BY entity_id ORDER BY updated_at DESC, ingest_id DESC) = 1</code>.</li><li>Mengapa penyertaan kolom sekunder (<code>ingest_id</code>) wajib saat dua pembaruan memiliki stempel waktu identik.</li><li>Perbandingan <code>ROW_NUMBER() = 1</code> dengan <code>DISTINCT ON</code> spesifik PostgreSQL.</li><li>Audit jumlah baris duplikat sebelum dibuang agar anomali pipeline hulu terdeteksi.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Latest-Row Deduplication adalah teknik memilih tepat satu versi terbaru untuk setiap kunci entitas dari tabel riwayat bertipe append-only.</p>
<h4>Rumus &amp; prosedur</h4><p>1. Periksa apakah ada duplikasi pada <code>(entity_id, updated_at)</code>. 2. Tambahkan <code>ROW_NUMBER()</code> diurutkan mundur dari waktu terbaru dengan tie-breaker unik. 3. Filter <code>rn = 1</code> pada kueri hilir. 4. Hitung selisih jumlah baris sebelum dan sesudah deduplikasi.</p>
<h4>Contoh &amp; latihan</h4><p>Tabel status pengiriman mencatat lima baris pembaruan per resi. Dashboard SLA hanya membutuhkan status terakhir tiap resi. Latihan: ambil status terakhir menggunakan <code>ROW_NUMBER() = 1</code> sekaligus hitung total resi yang tertunda.</p>
<h4>Batas Cakupan</h4><p>Pembersihan permanen di lapisan bronze/silver pipeline data dibahas pada Buku 11–16.</p>
<h4>Keterkaitan</h4><p>Penting untuk menyiapkan tabel dimensi bersih sebelum analisis retensi (Bab 10) dan studi kasus perbankan (Bab 17). Sumber: BigQuery Docs (Numbering functions); PostgreSQL Docs (3.5 Window Functions).</p>
<h4>Kesalahan umum</h4><p>Menggunakan <code>GROUP BY entity_id</code> lalu <code>MAX(updated_at)</code> tetapi gagal mengaitkan kolom teks <code>status</code> ke baris waktu terbaru tersebut.</p>
</details>
<details>
<summary><h3>D. Segmentasi Kuantil dan Skor RFM dengan NTILE</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membagi populasi pelanggan ke dalam N kelompok berukuran relatif seimbang untuk strategi pemasaran dan penilaian RFM.</p>
<h4>Poin bahasan</h4><ul><li>Pembagian kuintil (<code>NTILE(5)</code>) atau desil (<code>NTILE(10)</code>) untuk Recency, Frequency, dan Monetary.</li><li>Perhatikan arah pengurutan: Recency bernilai kecil (baru saja belanja) memperoleh skor 5.</li><li>Perilaku <code>NTILE</code> saat nilai identik terbelah melintasi batas kuantil berbeda.</li><li>Kombinasi skor RFM menjadi segmen bisnis seperti <code>'Champion'</code>, <code>'Loyal'</code>, <code>'At Risk'</code>, dan <code>'Dormant'</code>.</li></ul>
<h4>Definisi &amp; notasi</h4><p>NTILE(k) membagi baris dalam satu partisi terurut menjadi <i>k</i> ember bernomor <code>1</code> sampai <code>k</code> dengan selisih jumlah baris paling banyak satu antar ember.</p>
<h4>Rumus &amp; prosedur</h4><p>1. Hitung metrik <code>recency_days</code>, <code>tx_count</code>, dan <code>total_spend</code> per <code>customer_id</code>. 2. Terapkan <code>NTILE(5)</code> dengan arah <code>ORDER BY</code> yang sesuai pada ketiga metrik. 3. Gabungkan menjadi kode segmen dan petakan ke label tindakan pemasaran lewat <code>CASE WHEN</code>.</p>
<h4>Contoh &amp; latihan</h4><p>Tim CRM memprioritaskan kampanye retensi untuk pelanggan skor M=5 namun R=1–2. Latihan: tulis kueri RFM lengkap dari tabel transaksi 12 bulan terakhir hingga tabel ringkasan jumlah pelanggan per segmen.</p>
<h4>Batas Cakupan</h4><p>Tidak membahas pemodelan prediksi CLV probabilistik (BG/NBD) yang berada pada ranah Sains Data.</p>
<h4>Keterkaitan</h4><p>Memanfaatkan prinsip binning Bab 2 serta persiapan kueri retensi Bab 10. Sumber: BigQuery Docs (Numbering functions — NTILE); Tanimura (2021, Bab 4: Cohorts &amp; Segmentation).</p>
<h4>Kesalahan umum</h4><p>Mengurutkan Recency secara naik sehingga pelanggan paling lama tidak aktif justru memperoleh skor tertinggi.</p>
</details>
<details>
<summary><h3>E. Peringkat Persentil Relatif dengan PERCENT_RANK dan CUME_DIST</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengukur posisi relatif suatu cabang, produk, atau nasabah terhadap seluruh populasi tanpa terpengaruh jumlah baris.</p>
<h4>Poin bahasan</h4><ul><li>Rumus <code>PERCENT_RANK()</code> = <code>(rank - 1) / (total_rows - 1)</code> untuk <code>total_rows > 1</code>, dengan rentang <code>[0, 1]</code>; khusus kasus batas <code>total_rows = 1</code>, SQL mengembalikan <code>0</code>.</li><li>Rumus <code>CUME_DIST()</code> = jumlah baris <code><=</code> baris saat ini dibagi total baris dalam partisi.</li><li>Penggunaan untuk mengidentifikasi 10% cabang dengan tingkat keluhan tertinggi secara proporsional.</li><li>Penyajian label persentil yang mudah dipahami manajer non-teknis.</li></ul>
<h4>Definisi &amp; notasi</h4><p>CUME_DIST adalah fungsi distribusi kumulatif empiris yang menunjukkan proporsi baris dalam partisi yang memiliki nilai kurang dari atau sama dengan baris berjalan.</p>
<h4>Rumus &amp; prosedur</h4><p>1. Tentukan partisi pembanding yang adil (misal bandingkan cabang tipe A sesama tipe A). 2. Hitung <code>PERCENT_RANK()</code> dan <code>CUME_DIST()</code>. 3. Filter kelompok persentil teratas (misal <code>CUME_DIST() >= 0.90</code>) untuk prioritas audit kualitas layanan.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh 5 cabang berurut (skor 60, 70, 80, 90, 100): <code>PERCENT_RANK()</code> = 0,00; 0,25; 0,50; 0,75; 1,00 dan <code>CUME_DIST()</code> = 0,20; 0,40; 0,60; 0,80; 1,00. Latihan: identifikasi cabang di atas P80 untuk rasio retensi nasabah dari 120 cabang.</p>
<h4>Batas Cakupan</h4><p>Tidak mencakup estimasi kurva densitas kernel atau uji Kolmogorov-Smirnov.</p>
<h4>Keterkaitan</h4><p>Melengkapi analisis sebaran kuantil <code>PERCENTILE_CONT</code> pada Bab 2D. Sumber: BigQuery Docs (Numbering functions — PERCENT_RANK &amp; CUME_DIST).</p>
<h4>Kesalahan umum</h4><p>Menafsirkan <code>PERCENT_RANK() = 0</code> sebagai tidak ada data, padahal nilai tersebut menunjukkan baris pertama pada urutan partisi.</p>
</details>
</details>
<details>
<summary><h2>Bab 8: Window Frame, Running Total, dan Analisis Pareto 80/20</h2></summary>
<p><strong>Catatan:</strong> Menguasai batas bingkai baris (<code>ROWS</code>, <code>RANGE</code>, <code>GROUPS</code>) guna menghitung saldo berjalan, rata-rata bergerak, dan kontribusi kumulatif Pareto secara presisi.</p>
<details>
<summary><h3>A. Sintaks Frame: ROWS vs RANGE vs GROUPS</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memilih tipe bingkai jendela yang tepat sehingga nilai duplikat pada kolom pengurut tidak mengacaukan total berjalan.</p>
<h4>Poin bahasan</h4><ul><li>Perbedaan mendasar <code>ROWS</code> (berdasarkan jumlah fisik baris), <code>RANGE</code> (berdasarkan rentang nilai logis), dan <code>GROUPS</code> (berdasarkan kelompok nilai unik).</li><li>Mengapa <code>RANGE</code> bawaan sering membuat dua baris bertanggal sama memiliki total berjalan yang identik melompat.</li><li>Kata kunci batas: <code>UNBOUNDED PRECEDING</code>, <code>n PRECEDING</code>, <code>CURRENT ROW</code>, <code>n FOLLOWING</code>, <code>UNBOUNDED FOLLOWING</code>.</li><li>Penerapan <code>RANGE BETWEEN INTERVAL '6 days' PRECEDING AND CURRENT ROW</code> pada PostgreSQL.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Window Frame adalah jendela geser di dalam satu partisi yang membatasi subset baris mana saja yang ikut dihitung oleh fungsi jendela terhadap baris aktif.</p>
<h4>Rumus &amp; prosedur</h4><p>1. Pastikan apakah dua baris bernilai sama harus dihitung terpisah (<code>ROWS</code>) atau digabung sebagai satu titik waktu (<code>RANGE</code>). 2. Tuliskan klausa frame secara eksplisit tanpa mengandalkan default mesin. 3. Uji pada data yang sengaja diberi dua transaksi bertanggal identik.</p>
<h4>Contoh &amp; latihan</h4><p>Dua faktur bertanggal 10 Maret masing-masing Rp1 juta menghasilkan running total Rp2 juta pada kedua baris bila memakai <code>RANGE</code>, bukan Rp1 juta lalu Rp2 juta seperti <code>ROWS</code>. Latihan: bandingkan hasil kedua mode tersebut.</p>
<h4>Batas Cakupan</h4><p>Dukungan <code>GROUPS</code> tidak tersedia di seluruh dialek gudang data; fokus pada PostgreSQL dan BigQuery.</p>
<h4>Keterkaitan</h4><p>Menjadi kunci akurasi semua kueri kumulatif dan moving average di Bab 8 dan Bab 9. Sumber: BigQuery Docs (Window function calls — ROWS vs RANGE frame).</p>
<h4>Kesalahan umum</h4><p>Membiarkan <code>ORDER BY</code> tanpa frame eksplisit saat menghitung running total pada transaksi dengan tanggal duplikat.</p>
</details>
<details>
<summary><h3>B. Total Berjalan (Running Total) dan Saldo Harian Akurat</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menyusun kueri pendapatan kumulatif MTD/YTD serta saldo berjalan rekening tanpa self-join kuadratik.</p>
<h4>Poin bahasan</h4><ul><li>Pola <code>SUM(mutasi) OVER (PARTITION BY akun_id ORDER BY tgl, tx_id ROWS BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW)</code>.</li><li>Reset otomatis total kumulatif bulanan (MTD) atau tahunan (YTD) lewat <code>PARTITION BY DATE_TRUNC('month', tgl)</code>.</li><li>Penanganan saldo awal periode ketika kueri hanya memuat rentang tanggal terbaru.</li><li>Rekonsiliasi saldo akhir hasil running total terhadap buku besar.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Running Total (jumlah kumulatif) adalah akumulasi berurutan suatu metrik dari awal partisi hingga baris saat ini.</p>
<h4>Rumus &amp; prosedur</h4><p>1. Ambil saldo awal periode bila analisis tidak dimulai dari hari pertama sejarah akun. 2. Urutkan mutasi secara deterministik berdasarkan tanggal dan ID transaksi. 3. Terapkan <code>SUM()</code> dengan frame <code>ROWS UNBOUNDED PRECEDING</code>. 4. Tambahkan saldo awal pada keluaran akhir.</p>
<h4>Contoh &amp; latihan</h4><p>Dashboard kas menampilkan posisi saldo harian rekening operasional perusahaan serta akumulasi pemasukan YTD. Latihan: bangun kueri saldo berjalan yang direset setiap awal kuartal.</p>
<h4>Batas Cakupan</h4><p>Penguncian transaksi konkuren (locking) saat pembaruan saldo operasional berada di luar ranah BI.</p>
<h4>Keterkaitan</h4><p>Digunakan langsung pada laporan keuangan serta pelacakan arus kas perbankan di Bab 17. Sumber: PostgreSQL Docs (3.5 Window Functions); BigQuery Docs (Window functions).</p>
<h4>Kesalahan umum</h4><p>Memfilter transaksi sebelum bulan berjalan di <code>WHERE</code> tanpa menambahkan saldo awal penutupan bulan sebelumnya.</p>
</details>
<details>
<summary><h3>C. Analisis Pareto 80/20 Berbasis Kontribusi Kumulatif</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengidentifikasi kelompok produk atau pelanggan inti yang menyumbang sekitar 80% total pendapatan perusahaan.</p>
<h4>Poin bahasan</h4><ul><li>Langkah berurutan: agregasi total per entitas, urutkan turun, hitung kumulatif, bagi dengan total keseluruhan.</li><li>Rumus <code>SUM(omzet) OVER (ORDER BY omzet DESC ROWS UNBOUNDED PRECEDING) / NULLIF(SUM(omzet) OVER (), 0)</code>.</li><li>Klasifikasi ABC (A: <= 80%, B: 80–95%, C: > 95%) menggunakan <code>CASE WHEN</code>.</li><li>Penghindaran salah klasifikasi pada entitas tunggal pertama yang nilainya melebihi 80%.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Analisis Pareto (Klasifikasi ABC) memetakan distribusi kontribusi kumulatif guna memfokuskan pengawasan inventaris atau retensi pada kelompok bernilai terbesar.</p>
<h4>Rumus &amp; prosedur</h4><p>1. Ringkas omzet per SKU dalam rentang evaluasi. 2. Hitung rasio kumulatif berurutan dari omzet terbesar. 3. Gunakan rasio kumulatif baris sebelumnya (<code>COALESCE(lag_cum, 0)</code>) agar SKU yang mendorong melewati ambang 80% tetap masuk kelas A. 4. Hitung jumlah SKU dan nilai omzet tiap kelas.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh 4 SKU total Rp100 jt: SKU-1 Rp50 jt (kumulatif 50%, kelas A), SKU-2 Rp31 jt (81%, kelas A karena batas sebelumnya &lt; 80%), SKU-3 Rp14 jt (95%, kelas B), SKU-4 Rp5 jt (100%, kelas C). Latihan: susun kueri Pareto per wilayah cabang.</p>
<h4>Batas Cakupan</h4><p>Pemilihan tata letak grafik kombinasi batang-garis Pareto dibahas pada Buku 24.</p>
<h4>Keterkaitan</h4><p>Memperluas pemahaman persentase bagian-terhadap-total dari Bab 6. Sumber: Tanimura (2021, Bab 3 &amp; Bab 8 — kontribusi kumulatif).</p>
<h4>Kesalahan umum</h4><p>Menghitung kumulatif langsung dari tabel transaksi mentah tanpa mengagregasi per produk terlebih dahulu.</p>
</details>
<details>
<summary><h3>D. FIRST_VALUE, LAST_VALUE, dan NTH_VALUE untuk Nilai Referensi</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menarik harga perdana, transaksi terakhir, atau titik pembanding tertentu dalam satu partisi tanpa melakukan join balik.</p>
<h4>Poin bahasan</h4><ul><li>Penggunaan <code>FIRST_VALUE</code> untuk membandingkan harga jual saat ini terhadap harga awal peluncuran.</li><li>Jebakan klasik <code>LAST_VALUE</code>: default frame berhenti di <code>CURRENT ROW</code> sehingga selalu mengembalikan nilai baris sendiri.</li><li>Solusi wajib <code>LAST_VALUE</code>: tambahkan <code>ROWS BETWEEN UNBOUNDED PRECEDING AND UNBOUNDED FOLLOWING</code>.</li><li>Pemanfaatan <code>NTH_VALUE(kolom, 2)</code> untuk mengambil pembelian kedua pelanggan.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Value Window Functions mengambil nilai dari posisi baris spesifik (pertama, terakhir, atau ke-n) di dalam frame yang sedang dievaluasi.</p>
<h4>Rumus &amp; prosedur</h4><p>1. Tentukan partisi dan urutan kronologis yang deterministik. 2. Untuk <code>FIRST_VALUE</code>, default frame sudah aman. 3. Untuk <code>LAST_VALUE</code> atau <code>NTH_VALUE</code>, deklarasikan frame penuh <code>UNBOUNDED PRECEDING AND UNBOUNDED FOLLOWING</code>. 4. Uji hasil pada tiga baris berbeda dalam satu partisi.</p>
<h4>Contoh &amp; latihan</h4><p>Analis e-commerce melacak apakah harga produk naik atau turun dibanding hari pertama rilis serta harga penutupan akhir bulan. Latihan: bangun kueri perbandingan <code>harga_awal</code>, <code>harga_kini</code>, dan <code>harga_akhir</code> tiap SKU.</p>
<h4>Batas Cakupan</h4><p>Opsi <code>IGNORE NULLS</code> tersedia di BigQuery tetapi belum didukung secara bawaan pada PostgreSQL versi lama.</p>
<h4>Keterkaitan</h4><p>Melengkapi ekstraksi peristiwa pertama pada analisis kohort (Bab 10) dan retensi. Sumber: BigQuery Docs (Window function calls — FIRST_VALUE, LAST_VALUE, NTH_VALUE).</p>
<h4>Kesalahan umum</h4><p>Menjalankan <code>LAST_VALUE(status) OVER (PARTITION BY id ORDER BY tgl)</code> tanpa memperluas frame hingga akhir partisi.</p>
</details>
<details>
<summary><h3>E. Menghitung Rata-Rata Bergerak dengan Frame Berbobot</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Meratakan fluktuasi harian penjualan dan trafik dengan jendela bergerak 7, 14, atau 30 hari langsung di SQL.</p>
<h4>Poin bahasan</h4><ul><li>Perbedaan moving average berbasis baris (<code>6 PRECEDING</code>) setelah date spine versus berbasis rentang tanggal (<code>RANGE INTERVAL</code>).</li><li>Penanganan periode awal yang belum memiliki cukup riwayat (misal hari 1–6 memakai NULL atau rata-rata parsial).</li><li>Penggunaan <code>COUNT(*) OVER w</code> untuk menandai apakah jendela sudah penuh 7 hari.</li><li>Penerapan jendela terpusat (<code>3 PRECEDING AND 3 FOLLOWING</code>) untuk analisis historis non-real-time.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Simple Moving Average (SMA) adalah rata-rata aritmetika dari <i>k</i> titik periode berurutan guna meredam gangguan musiman mingguan.</p>
<h4>Rumus &amp; prosedur</h4><p>1. Pastikan data harian sudah digabungkan dengan <code>date_spine</code> (Bab 5D). 2. Definisikan frame <code>ROWS BETWEEN 6 PRECEDING AND CURRENT ROW</code>. 3. Hitung <code>AVG(metrik)</code> dan <code>COUNT(metrik)</code> pada frame tersebut. 4. Kembalikan <code>NULL</code> bila jumlah hari <code>< 7</code> bila kebijakan grafik menuntut jendela penuh.</p>
<h4>Contoh &amp; latihan</h4><p>Lonjakan transaksi setiap akhir pekan mengaburkan tren pertumbuhan bulanan aplikasi ritel. Latihan: sajikan metrik harian bersama SMA 7 hari dan SMA 28 hari dalam satu kueri.</p>
<h4>Batas Cakupan</h4><p>Peramalan statistik ARIMA atau Prophet berada pada buku Deret Waktu Sains Data (Buku 21).</p>
<h4>Keterkaitan</h4><p>Menghubungkan <code>date_spine</code> Bab 5 dengan analisis pertumbuhan periode Bab 9. Sumber: Tanimura (2021, Bab 3: Time Series Analysis — rolling window).</p>
<h4>Kesalahan umum</h4><p>Menerapkan <code>6 PRECEDING</code> pada data yang melewatkan hari libur sehingga rata-rata bergerak mencakup rentang 10–12 hari kalender.</p>
</details>
</details>
<details>
<summary><h2>Bab 9: Analisis Deret Waktu Bisnis: MoM, YoY, YTD, dan LAG/LEAD</h2></summary>
<p><strong>Catatan:</strong> Membangun metrik komparasi waktu yang menjadi tulang punggung dashboard eksekutif seperti pertumbuhan bulanan, tahunan, serta selang antar transaksi.</p>
<details>
<summary><h3>A. Perbandingan Antar Periode dengan LAG dan LEAD</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghitung selisih absolut, rasio pertumbuhan, dan perubahan status antar baris waktu berurutan.</p>
<h4>Poin bahasan</h4><ul><li>Sintaks <code>LAG(kolom, offset, default)</code> dan <code>LEAD(kolom, offset, default)</code>.</li><li>Menghitung MoM (offset 1 pada data bulanan) dan YoY (offset 12 pada data bulanan lengkap).</li><li>Mengapa offset 12 berbahaya bila satu bulan di tengah tidak memiliki baris transaksi.</li><li>Penerapan <code>LEAD</code> untuk mencari tanggal perubahan status paket berikutnya.</li></ul>
<h4>Definisi &amp; notasi</h4><p>LAG dan LEAD adalah fungsi jendela navigasi yang membaca nilai dari baris sebelum atau sesudah baris saat ini di dalam partisi terurut.</p>
<h4>Rumus &amp; prosedur</h4><p>1. Agregasikan data ke granularity target dan gabungkan dengan <code>date_spine</code> agar tidak ada bulan lompat. 2. Gunakan <code>LAG(nilai, 1)</code> untuk periode sebelumnya. 3. Hitung <code>(nilai - prev) / NULLIF(prev, 0)</code>. 4. Uji hasil pada bulan pertama yang tidak memiliki pendahulu.</p>
<h4>Contoh &amp; latihan</h4><p>Dashboard eksekutif menampilkan omzet bulanan, omzet bulan lalu, dan persentase perubahan MoM per lini bisnis. Latihan: tulis kueri pertumbuhan MoM dan QoQ sekaligus tanpa self-join.</p>
<h4>Batas Cakupan</h4><p>Tidak membahas dekomposisi musiman STL atau peramalan otomatis.</p>
<h4>Keterkaitan</h4><p>Memanfaatkan date spine Bab 5 dan teknik pembagian aman Bab 1. Sumber: Tanimura (2021, Bab 3: Time Series Analysis — MoM/YoY); BigQuery Docs (Window functions).</p>
<h4>Kesalahan umum</h4><p>Menggunakan <code>LAG(omzet, 12)</code> langsung pada cabang baru yang bolong di dua bulan sehingga membandingkan bulan yang keliru.</p>
</details>
<details>
<summary><h3>B. Pertumbuhan YoY yang Aman terhadap Tahun Kabisat dan Kalender</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membandingkan kinerja tahun berjalan dengan periode setara tahun lalu menggunakan penggabungan kalender eksplisit.</p>
<h4>Poin bahasan</h4><ul><li>Self-join CTE bulanan/harian berbasis <code>curr.dt = prev.dt + INTERVAL '1 year'</code> alih-alih sekadar offset baris.</li><li>Penanganan tanggal 29 Februari pada tahun kabisat agar tidak menghilangkan atau menggandakan baris.</li><li>Perbandingan <code>day-of-week aligned</code> (mundur 364 hari / 52 minggu) untuk ritel yang sensitif akhir pekan.</li><li>Metrik komparasi <code>Same-Store Sales Growth</code> (hanya toko yang aktif di kedua tahun).</li></ul>
<h4>Definisi &amp; notasi</h4><p>Day-of-Week Aligned YoY adalah perbandingan tanggal saat ini terhadap tanggal yang mundur tepat 364 hari agar hari Sabtu dibandingkan dengan hari Sabtu tahun lalu.</p>
<h4>Rumus &amp; prosedur</h4><p>1. Pilih metode perbandingan kalender (tanggal sama vs hari sama). 2. Agregasikan metrik harian atau bulanan per toko. 3. Lakukan <code>LEFT JOIN</code> ke tabel yang sama dengan kunci tanggal tergeser. 4. Filter hanya toko yang beroperasi penuh di kedua periode untuk metrik Same-Store.</p>
<h4>Contoh &amp; latihan</h4><p>Penjualan 1 Maret 2024 terlihat turun dibanding 2023 bila membandingkan jumlah hari Februari yang berbeda. Latihan: bandingkan hasil YoY kalender murni dengan YoY tergeser 364 hari.</p>
<h4>Batas Cakupan</h4><p>Penyesuaian kalender hari raya bergerak seperti Ramadan atau Lebaran ditangani lewat tabel kalender bisnis khusus.</p>
<h4>Keterkaitan</h4><p>Melengkapi analisis komparasi antar periode pada Bab 4D. Sumber: Tanimura (2021, Bab 3: Time Series Analysis — kalender dan tahun kabisat).</p>
<h4>Kesalahan umum</h4><p>Membandingkan bulan berjalan yang baru berlangsung 15 hari terhadap bulan lalu atau tahun lalu yang penuh 30 hari.</p>
</details>
<details>
<summary><h3>C. Metrik Berjalan YTD, QTD, MTD, dan Apple-to-Apple Cutoff</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghitung akumulasi sejak awal tahun/kuartal/bulan yang adil saat dibandingkan dengan periode sebelumnya.</p>
<h4>Poin bahasan</h4><ul><li>Konstruksi <code>YTD</code> dengan partisi <code>DATE_TRUNC('year', dt)</code>.</li><li>Aturan Apple-to-Apple Cutoff: saat tanggal hari ini 18 Mei, perbandingan YTD tahun lalu juga wajib dipotong di 18 Mei.</li><li>Penggunaan penanda <code>EXTRACT(DOY FROM dt)</code> atau <code>MM-DD</code> untuk memotong periode pembanding secara adil.</li><li>Menghitung run-rate proyeksi akhir bulan berdasarkan jumlah hari kerja tersisa.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Apple-to-Apple Cutoff adalah pembatasan jendela waktu pembanding historis pada jumlah hari berjalan yang setara dengan periode saat ini.</p>
<h4>Rumus &amp; prosedur</h4><p>1. Tetapkan tanggal laporan efektif <code>as_of_date</code>. 2. Saring tahun berjalan hingga <code>as_of_date</code> dan tahun lalu hingga tanggal yang sama setahun sebelumnya. 3. Hitung kumulatif <code>SUM()</code> pada kedua sisi. 4. Laporkan persentase pertumbuhan YTD maupun deviasi terhadap target prorata.</p>
<h4>Contoh &amp; latihan</h4><p>Pada tanggal 10 Juni, laporan direksi membandingkan penjualan 1 Jan–10 Jun tahun ini melawan 1 Jan–10 Jun tahun lalu. Latihan: bangun kueri YTD dengan parameter tunggal <code>as_of_date</code>.</p>
<h4>Batas Cakupan</h4><p>Kalender fiskal non-Januari (misal tahun buku April–Maret) diselesaikan melalui pemetaan kolom <code>fiscal_year</code> di <code>dim_date</code>.</p>
<h4>Keterkaitan</h4><p>Relevan langsung dengan kueri dashboard berparameter pada Bab 13. Sumber: Tanimura (2021, Bab 3: Time Series Analysis — YTD/MTD).</p>
<h4>Kesalahan umum</h4><p>Membagi realisasi MTD hari ke-10 terhadap target penuh 30 hari tanpa memberi label prorata.</p>
</details>
<details>
<summary><h3>D. Jeda Antar Kejadian (Time-Between-Events) dan Deteksi Churn Awal</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengukur selang waktu antar pembelian pelanggan guna memetakan ritme belanja dan mendeteksi gejala penurunan aktivitas.</p>
<h4>Poin bahasan</h4><ul><li>Penggunaan <code>LAG(order_date)</code> per <code>customer_id</code> untuk menghitung <code>days_since_prev_order</code>.</li><li>Statistik rata-rata, median, dan P90 interval pembelian ulang per segmen produk.</li><li>Identifikasi pelanggan yang telah melewati ambang <code>2x median_gap</code> sejak transaksi terakhirnya.</li><li>Pola penanganan transaksi ganda di hari yang sama (gap = 0).</li></ul>
<h4>Definisi &amp; notasi</h4><p>Inter-Purchase Time (IPT) adalah durasi waktu (hari atau jam) antara dua transaksi berurutan yang dilakukan oleh pelanggan yang sama.</p>
<h4>Rumus &amp; prosedur</h4><p>1. Agregasikan transaksi per <code>(customer_id, order_date)</code> bila beberapa struk di hari sama dihitung satu kunjungan. 2. Hitung selisih terhadap <code>LAG(order_date)</code>. 3. Agregasikan median IPT per kategori pelanggan. 4. Tandai akun aktif yang masa diamnya melewati ambang batas.</p>
<h4>Contoh &amp; latihan</h4><p>Pelanggan produk susu bayi biasanya membeli ulang tiap 14 hari; ketiadaan order setelah 30 hari menjadi sinyal risiko churn. Latihan: susun kueri daftar pelanggan berisiko tinggi berdasarkan <code>days_since_last_order</code> versus median IPT pribadi.</p>
<h4>Batas Cakupan</h4><p>Pemodelan klasifikasi churn machine learning dibahas di rumpun Sains Data.</p>
<h4>Keterkaitan</h4><p>Memperkaya strategi retensi kohort pada Bab 10 dan kasus telco di Bab 18. Sumber: BigQuery Docs (Window function calls — LAG/LEAD); Tanimura (2021, Bab 4).</p>
<h4>Kesalahan umum</h4><p>Menghitung rata-rata IPT termasuk baris transaksi pertama (yang bernilai NULL atau 0) sehingga menggeser durasi menjadi terlalu pendek.</p>
</details>
<details>
<summary><h3>E. Gaps and Islands: Menghitung Streak Aktif Berturut-Turut</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengelompokkan rangkaian tanggal kontinu seperti hari berturut-turut cabang mencapai target atau pengguna aktif harian (streak).</p>
<h4>Poin bahasan</h4><ul><li>Teknik klasik selisih <code>tgl - ROW_NUMBER() * INTERVAL '1 day'</code> menghasilkan kunci pulau identik untuk tanggal berurutan.</li><li>Agregasi per <code>(entitas, island_key)</code> untuk mendapatkan <code>streak_start</code>, <code>streak_end</code>, dan <code>streak_days</code>.</li><li>Deteksi periode gangguan layanan atau kekosongan stok berturut-turut.</li><li>Menghitung rekor streak terpanjang serta status streak aktif saat ini.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Gaps and Islands adalah pola SQL untuk mengidentifikasi kelompok kejadian berurutan (islands) yang dipisahkan oleh jeda waktu atau perubahan status (gaps).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Deduplikasi hingga satu baris per <code>(entitas, tanggal_aktif)</code>. 2. Kurangi <code>tanggal_aktif</code> dengan <code>ROW_NUMBER()</code> berformat interval hari untuk membentuk <code>island_id</code>. 3. Kelompokkan berdasarkan <code>(entitas, island_id)</code> untuk menghitung panjang setiap streak. 4. Ambil nilai maksimum per entitas.</p>
<h4>Contoh &amp; latihan</h4><p>Tim produk gamifikasi ingin mengetahui pengguna dengan streak login terpanjang dan rata-rata panjang streak. Latihan: terapkan teknik selisih tanggal-ROW_NUMBER pada log login harian simulasi.</p>
<h4>Batas Cakupan</h4><p>Untuk urutan berbasis perubahan status tidak bergantung kalender, gunakan penanda transisi <code>LAG(status)</code>.</p>
<h4>Keterkaitan</h4><p>Menyempurnakan analisis keterlibatan harian pada aplikasi konsumen dan monitoring cabang. Sumber: Tanimura (2021, Bab 3 &amp; Bab 4 — gaps and islands).</p>
<h4>Kesalahan umum</h4><p>Lupa melakukan deduplikasi per tanggal sehingga dua login di hari yang sama menggeser <code>ROW_NUMBER()</code> dan memecah satu pulau menjadi dua.</p>
</details>
</details>
<details>
<summary><h2>Bab 10: Analisis Kohort, Retensi Pelanggan, dan Tabel Segitiga</h2></summary>
<p><strong>Catatan:</strong> Merancang kueri retensi berbasis waktu akuisisi, churn bulanan, serta nilai pelanggan kumulatif (LTV) untuk produk langganan maupun transaksi berulang.</p>
<details>
<summary><h3>A. Menentukan Tanggal Kohort dan Indeks Periode</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengelompokkan pelanggan berdasarkan bulan atau minggu akuisisi pertama lalu menghitung umur kohort pada setiap aktivitas.</p>
<h4>Poin bahasan</h4><ul><li>Ekstraksi <code>cohort_month</code> dengan <code>MIN(DATE_TRUNC('month', order_date))</code> per pelanggan.</li><li>Rumus <code>month_index</code> integer: <code>(tahun_tx - tahun_kohort)*12 + (bulan_tx - bulan_kohort)</code>.</li><li>Keuntungan memakai <code>month_index</code> integer dibanding pembagian kasar <code>DATEDIFF / 30</code>.</li><li>Pencegahan bias dari pelanggan yang melakukan pembelian pertama sebelum jendela riwayat dimulai.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Cohort Index (periode relatif) adalah bilangan bulat non-negatif (<code>0, 1, 2, ...</code>) yang menyatakan jarak bulan atau minggu antara aktivitas saat ini dan periode akuisisi pertama pelanggan.</p>
<h4>Rumus &amp; prosedur</h4><p>1. Pastikan tabel fakta mencakup sejarah penuh sejak peluncuran atau tandai batas akuisisi. 2. Buat CTE <code>user_cohort</code> dengan <code>MIN(order_month)</code>. 3. Gabungkan kembali ke aktivitas bulanan unik. 4. Hitung <code>period_number</code> sebagai selisih bulan kalender eksak.</p>
<h4>Contoh &amp; latihan</h4><p>Pelanggan yang bergabung pada Januari dan bertransaksi lagi pada Maret tercatat di <code>cohort_month = '2026-01-01'</code> dan <code>month_index = 2</code>. Latihan: tulis kueri pembentuk pasangan unik <code>(user_id, cohort_month, month_index)</code>.</p>
<h4>Batas Cakupan</h4><p>Visualisasi heatmap warna matriks retensi dibahas pada Buku 24.</p>
<h4>Keterkaitan</h4><p>Menjadi prasyarat wajib bagi seluruh metrik retensi, churn, dan LTV pada Bab 10B–10E. Sumber: Tanimura (2021, Bab 4: Cohort Analysis — indeks periode).</p>
<h4>Kesalahan umum</h4><p>Membagi selisih hari dengan <code>30</code> sehingga aktivitas 1 Februari dan 1 Maret salah terpetakan ke indeks bulan yang sama.</p>
</details>
<details>
<summary><h3>B. Membangun Matriks Retensi Segitiga (Long vs Wide Format)</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghasilkan rasio retensi per kohort dalam format panjang yang ramah alat BI sekaligus format matriks lebar bila dibutuhkan.</p>
<h4>Poin bahasan</h4><ul><li>Menghitung <code>cohort_size</code> pada <code>month_index = 0</code> menggunakan fungsi jendela <code>FIRST_VALUE</code> atau join CTE.</li><li>Rumus retensi: <code>active_users / NULLIF(cohort_size, 0)</code>.</li><li>Format panjang (<code>cohort_month, month_index, retention_rate</code>) untuk heatmap dinamis di Tableau/Power BI.</li><li>Pemotongan sel masa depan yang belum terjadi agar tidak tampil sebagai penurunan 0% semu.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Triangle Retention Matrix adalah penyajian tingkat keberlangsungan aktivitas kohort dari bulan ke-0 (100%) hingga bulan terakhir yang telah lengkap teramati.</p>
<h4>Rumus &amp; prosedur</h4><p>1. Hitung jumlah pengguna unik per <code>(cohort_month, month_index)</code>. 2. Ekstrak ukuran awal kohort pada indeks 0. 3. Hitung rasio retensi dengan pembagian aman. 4. Pastikan hanya indeks <code><=</code> selisih terhadap bulan laporan terakhir yang ditampilkan.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh kohort Januari berisi 100 pengguna (M0 = 100%): 62 aktif di M1 (62%), 48 aktif di M2 (48%), dan 41 aktif di M3 (41%). Latihan: bangun tabel retensi format panjang dan pivot statis <code>M0</code>–<code>M6</code> memakai agregasi bersyarat.</p>
<h4>Batas Cakupan</h4><p>Tidak membahas pemodelan kurva retensi parametrik seperti distribusi Weibull.</p>
<h4>Keterkaitan</h4><p>Mengaplikasikan conditional aggregation Bab 2 untuk membuat format pivot statis. Sumber: Tanimura (2021, Bab 4: Cohort Analysis — matriks retensi).</p>
<h4>Kesalahan umum</h4><p>Menggunakan <code>COUNT(*)</code> transaksi alih-alih <code>COUNT(DISTINCT user_id)</code> sehingga rasio retensi dapat menembus angka di atas 100%.</p>
</details>
<details>
<summary><h3>C. Net Revenue Retention (NRR) dan Pergerakan MRR</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memecah perubahan pendapatan bulanan menjadi New, Expansion, Contraction, Churn, dan Reactivation langsung dari SQL.</p>
<h4>Poin bahasan</h4><ul><li>Perbandingan MRR tiap pelanggan pada bulan <code>t</code> dan <code>t-1</code> menggunakan <code>FULL OUTER JOIN</code> atau <code>LEAD</code>/<code>LAG</code>.</li><li>Definisi tegas kelima ember pergerakan pendapatan langganan.</li><li>Rumus <code>NRR = (Starting MRR + Expansion - Contraction - Churn) / Starting MRR</code>.</li><li>Pentingnya <code>NRR > 100%</code> sebagai penanda ekspansi bisnis yang sehat dari pelanggan eksisting.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Net Revenue Retention (NRR) mengukur persentase pendapatan berulang yang tersisa dari kelompok pelanggan awal setelah memperhitungkan upgrade, downgrade, dan pembatalan.</p>
<h4>Rumus &amp; prosedur</h4><p>1. Bentuk tabel saldo MRR per <code>(customer_id, month)</code>. 2. Gunakan <code>FULL OUTER JOIN</code> atau <code>date_spine</code> per akun agar bulan tanpa tagihan tercatat sebagai <code>0</code>. 3. Klasifikasikan perubahan dengan <code>CASE WHEN</code>. 4. Agregasikan kelima komponen per bulan untuk kartu waterfall dashboard.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Starting MRR bulan lalu Rp200 juta, Expansion +Rp26 juta, Contraction -Rp6 juta, Churn -Rp4 juta -> NRR = (200 + 26 - 6 - 4) / 200 = 216 / 200 = 108%. Latihan: tulis kueri jembatan MRR (bridge) dari bulan ke bulan dan uji saldo akhir = Starting MRR + New + Expansion - Contraction - Churn.</p>
<h4>Batas Cakupan</h4><p>Pengakuan akuntansi pendapatan ditangguhkan (deferred revenue) dibahas pada modul sistem keuangan.</p>
<h4>Keterkaitan</h4><p>Menggunakan teknik rekonsiliasi simetris <code>FULL OUTER JOIN</code> dari Bab 4D. Sumber: Tanimura (2021, Bab 4: Cohort Analysis — retensi pendapatan).</p>
<h4>Kesalahan umum</h4><p>Menghitung selisih hanya dari pelanggan yang aktif di bulan berjalan sehingga nilai Churn otomatis lenyap dari NRR.</p>
</details>
<details>
<summary><h3>D. Menghitung Kumulatif LTV dan Periode Payback CAC</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Melacak total pendapatan bersih kumulatif per kohort dan menemukan bulan tepat saat biaya akuisisi (CAC) tertutup.</p>
<h4>Poin bahasan</h4><ul><li>Agregasi <code>SUM(net_margin)</code> per <code>(cohort_month, month_index)</code> diikuti running total per kohort.</li><li>Pembagian kumulatif margin terhadap <code>cohort_size</code> awal untuk mendapatkan ARPU/LTV kumulatif.</li><li>Penggabungan tabel biaya akuisisi per kohort untuk menandai bulan payback pertama (<code>cumulative_ltv >= cac</code>).</li><li>Mengapa margin kotor wajib dipakai dibanding omzet kotor dalam perhitungan payback.</li></ul>
<h4>Definisi &amp; notasi</h4><p>CAC Payback Period adalah jumlah bulan yang dibutuhkan oleh margin kotor kumulatif dari satu kohort untuk menyamai atau melampaui biaya akuisisi awal per pelanggan.</p>
<h4>Rumus &amp; prosedur</h4><p>1. Agregasikan laba kotor (bukan sekadar omzet) per <code>(cohort_month, month_index)</code>. 2. Hitung kumulatif margin menggunakan <code>SUM() OVER (PARTITION BY cohort_month ORDER BY month_index)</code>. 3. Bagi dengan <code>cohort_size</code>. 4. Gabungkan dengan <code>cac_per_user</code> dan cari <code>MIN(month_index)</code> saat margin kumulatif <code>>= CAC</code>.</p>
<h4>Contoh &amp; latihan</h4><p>Kampanye iklan berbayar mengeluarkan CAC Rp150.000 per pelanggan dengan margin rata-rata Rp40.000/bulan sehingga payback terjadi pada bulan ke-4. Latihan: bangun kueri perbandingan kurva LTV kumulatif antar kanal akuisisi.</p>
<h4>Batas Cakupan</h4><p>Tidak mencakup diskonto arus kas (NPV) untuk proyeksi LTV bertahun-tahun.</p>
<h4>Keterkaitan</h4><p>Memanfaatkan pola running total Bab 8 serta segmentasi kanal Bab 2. Sumber: Tanimura (2021, Bab 4: Cohort Analysis — nilai kumulatif pelanggan).</p>
<h4>Kesalahan umum</h4><p>Membagi total pendapatan kumulatif dengan jumlah pelanggan yang masih aktif di bulan ke-N alih-alih <code>cohort_size</code> awal.</p>
</details>
<details>
<summary><h3>E. Retensi Multi-Dimensi: Segmen, Kanal, dan Jenis Produk</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membandingkan ketahanan kohort lintas kanal akuisisi dan kategori produk tanpa menyebabkan data jarang (sparsity).</p>
<h4>Poin bahasan</h4><ul><li>Penyertaan atribut tetap pada saat akuisisi (first-touch channel, produk pertama, kota awal).</li><li>Penambahan filter ambang ukuran kohort minimum (misal <code>>= 50</code> pengguna) agar rasio tidak berfluktuasi liar.</li><li>Pola perbandingan retensi bulan ke-1 dan bulan ke-3 antar segmen secara berdampingan.</li><li>Pencegahan kebocoran atribut masa kini (menggunakan kota terkini untuk menganalisis kohort lama).</li></ul>
<h4>Definisi &amp; notasi</h4><p>First-Touch Attribution adalah pencatatan atribut kanal atau produk dari peristiwa akuisisi pertama pelanggan yang disimpan statis untuk seluruh analisis kohort.</p>
<h4>Rumus &amp; prosedur</h4><p>1. Ekstrak kanal dan kota dari baris transaksi pertama menggunakan <code>FIRST_VALUE</code> atau <code>ROW_NUMBER() = 1</code>. 2. Kunci atribut tersebut di CTE <code>user_cohort</code>. 3. Hitung ulang metrik retensi per <code>(cohort_month, first_channel, month_index)</code>. 4. Tandai segmen berukuran kecil sebagai sampel tipis.</p>
<h4>Contoh &amp; latihan</h4><p>Pelanggan dari program referral organik memiliki retensi bulan ke-6 dua kali lipat dibanding pelanggan promosi diskon kilat. Latihan: tulis kueri pembanding retensi M1, M3, dan M6 antar kanal akuisisi.</p>
<h4>Batas Cakupan</h4><p>Model atribusi multi-touch berbasis Markov atau Shapley dibahas di rumpun Sains Data Pemasaran.</p>
<h4>Keterkaitan</h4><p>Langsung dipakai pada studi kasus retensi pelanggan telco di Bab 18. Sumber: Tanimura (2021, Bab 4: Cohort Analysis — segmentasi kohort).</p>
<h4>Kesalahan umum</h4><p>Menggabungkan kohort dengan dimensi ber-kardinalitas sangat tinggi sehingga setiap sel hanya berisi 2–3 pelanggan.</p>
</details>
</details>
<details>
<summary><h2>Bab 11: Analisis Funnel, Sesi Pengguna, dan Konversi Multi-Tahap</h2></summary>
<p><strong>Catatan:</strong> Mengubah log klik dan peristiwa berurutan menjadi metrik konversi corong, durasi transisi tahap, serta sesi aktivitas yang terstruktur.</p>
<details>
<summary><h3>A. Funnel Terbuka vs Funnel Berurutan Ketat</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memilih definisi corong konversi yang tepat antara kemunculan bebas versus urutan peristiwa kronologis ketat.</p>
<h4>Poin bahasan</h4><ul><li>Open Funnel: pengguna dihitung mencapai tahap B meski tidak melalui tahap A di jendela yang sama.</li><li>Strict Sequential Funnel: tahap B hanya sah bila <code>ts_b > ts_a</code> (dan opsional dalam batas waktu tertentu).</li><li>Penerapan <code>MAX(CASE WHEN event = ... THEN ts END)</code> atau <code>MIN()</code> untuk memeriksa urutan kronologis.</li><li>Dampak selisih angka drop-off di antara kedua pendekatan tersebut pada rapat produk.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Strict Sequential Funnel adalah corong konversi yang hanya menghitung pengguna lanjut ke tahap berikutnya jika stempel waktu tahap tersebut benar-benar terjadi setelah tahap sebelumnya.</p>
<h4>Rumus &amp; prosedur</h4><p>1. Tentukan urutan peristiwa resmi (misal <code>view -> cart -> checkout -> pay</code>). 2. Ambil stempel waktu kemunculan pertama tiap tahap per <code>user_id</code> atau <code>session_id</code>. 3. Tambahkan syarat logis berantai (<code>ts_cart > ts_view</code>, <code>ts_pay > ts_checkout</code>). 4. Hitung jumlah pengguna serta rasio konversi tiap langkah.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh 100 pengguna melihat produk, 60 menambah ke keranjang, 40 checkout, dan 45 membayar (5 langsung beli ulang): Open Funnel mencatat konversi 45%, sedangkan Strict Sequential Funnel mencatat 40% (tanpa lompatan tahap). Latihan: bandingkan kedua versi pada log simulasi.</p>
<h4>Batas Cakupan</h4><p>Tidak membahas implementasi SDK pelacakan event di aplikasi seluler atau web.</p>
<h4>Keterkaitan</h4><p>Memanfaatkan teknik agregasi bersyarat Bab 2 dan perbandingan waktu Bab 9. Sumber: Tanimura (2021, Bab 6: Experiment Analysis &amp; Funnel); BigQuery Docs (Window functions).</p>
<h4>Kesalahan umum</h4><p>Memakai <code>COUNT(DISTINCT user_id)</code> terpisah per tahap sehingga jumlah pembeli bisa tampak lebih tinggi dari jumlah pengunjung keranjang.</p>
</details>
<details>
<summary><h3>B. Sessionization Log Peristiwa dengan Jeda 30 Menit</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengelompokkan aliran klik mentah menjadi sesi kunjungan individual menggunakan aturan timeout ketidakaktifan.</p>
<h4>Poin bahasan</h4><ul><li>Penggunaan <code>LAG(event_ts)</code> per <code>user_id</code> untuk mengukur celah waktu sejak klik terakhir.</li><li>Penandaan sesi baru (<code>is_new_session = 1</code>) bila <code>gap > 30 menit</code> atau <code>LAG</code> bernilai NULL.</li><li>Pembentukan <code>session_id</code> unik lewat <code>SUM(is_new_session) OVER (PARTITION BY user_id ORDER BY event_ts)</code>.</li><li>Penanganan aturan pemutusan sesi pada tengah malam bila laporan mensyaratkan sesi harian.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Inactivity Sessionization adalah pembagian aliran peristiwa pengguna menjadi sesi terpisah setiap kali jeda antar dua peristiwa berurutan melewati ambang batas tertentu (lazimnya 30 menit).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Urutkan log peristiwa per <code>user_id</code> berdasarkan <code>event_ts, event_id</code>. 2. Hitung selisih terhadap klik sebelumnya dengan <code>LAG</code>. 3. Tandai <code>1</code> jika ini baris pertama atau selisih melewati ambang batas. 4. Jalankan cumulative <code>SUM()</code> untuk memberi nomor sesi dan gabungkan dengan <code>user_id</code>.</p>
<h4>Contoh &amp; latihan</h4><p>Satu pengguna membuka aplikasi pukul 09:00–09:10 lalu kembali pukul 14:00–14:05; sessionization memecahnya menjadi dua sesi terpisah. Latihan: tulis kueri sessionization dan hitung rata-rata durasi serta jumlah halaman per sesi.</p>
<h4>Batas Cakupan</h4><p>Pemrosesan sessionization streaming real-time (Flink/Kafka) telah dibahas pada Buku 14.</p>
<h4>Keterkaitan</h4><p>Menjadi prasyarat bagi pengukuran konversi tingkat sesi pada Bab 11C. Sumber: Tanimura (2021, Bab 3 &amp; Bab 6 — sessionization).</p>
<h4>Kesalahan umum</h4><p>Mengurutkan hanya berdasarkan <code>event_ts</code> tanpa pemecah seri unik ketika dua peristiwa klik dikirim pada milidetik yang sama.</p>
</details>
<details>
<summary><h3>C. Mengukur Waktu Transisi Antar Tahap Funnel</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghitung seberapa cepat pengguna berpindah dari satu langkah ke langkah berikutnya guna menemukan hambatan UX.</p>
<h4>Poin bahasan</h4><ul><li>Selisih waktu <code>ts_tahap_k - ts_tahap_k_minus_1</code> dalam detik atau menit.</li><li>Penyajian median dan P90 durasi transisi karena distribusi waktu konversi selalu miring ke kanan.</li><li>Pemisahan antara pengguna yang segera membayar versus pengguna yang menunda berjam-jam.</li><li>Korelasi durasi lama pada langkah pembayaran terhadap tingkat pembatalan.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Step Latency adalah distribusi durasi yang ditempuh pengguna dari waktu penyelesaian tahap sebelumnya hingga mencapai tahap berikutnya.</p>
<h4>Rumus &amp; prosedur</h4><p>1. Ekstrak timestamp tahap berurutan pada CTE funnel. 2. Hitung selisih timestamp hanya untuk pengguna yang berhasil menyelesaikan kedua tahap. 3. Ringkas dengan <code>PERCENTILE_CONT(0.5)</code> dan <code>PERCENTILE_CONT(0.9)</code> per perangkat atau kanal.</p>
<h4>Contoh &amp; latihan</h4><p>Median waktu dari halaman checkout ke konfirmasi bayar pada metode virtual account adalah 45 detik, namun melonjak menjadi 11 menit pada kartu kredit. Latihan: buat tabel metrik konversi beserta median durasi per tahap.</p>
<h4>Batas Cakupan</h4><p>Evaluasi heuristik antarmuka layar aplikasi berada pada ranah desain UX (Buku 26).</p>
<h4>Keterkaitan</h4><p>Menggunakan fungsi kuantil Bab 2 untuk merangkum latensi alur transaksi. Sumber: Tanimura (2021, Bab 6); BigQuery Docs (Approximate aggregate functions — kuantil).</p>
<h4>Kesalahan umum</h4><p>Menggunakan <code>AVG()</code> durasi transisi sehingga satu pengguna yang lupa menutup tab selama 3 hari menaikkan rata-rata seluruh sistem.</p>
</details>
<details>
<summary><h3>D. Penghitungan Tingkat Drop-Off dan Alasan Kegagalan</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengkuantifikasi titik kebocoran utama corong dan mengaitkannya dengan atribut kesalahan teknis atau promo.</p>
<h4>Poin bahasan</h4><ul><li>Rumus <code>step_conversion</code> (dari tahap sebelumnya) versus <code>overall_conversion</code> (dari puncak corong).</li><li>Penggabungan tahap drop-off ke log kode error pembayaran atau status keranjang kosong.</li><li>Segmentasi corong berdasarkan sistem operasi (Android, iOS, Web) untuk isolasi bug.</li><li>Format tabel yang siap diubah menjadi grafik corong atau diagram batang bertingkat.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Drop-Off Rate adalah persentase pengguna yang menyelesaikan tahap <i>k</i> namun gagal melanjutkan ke tahap <i>k</i>+1 dalam batas waktu analisis.</p>
<h4>Rumus &amp; prosedur</h4><p>1. Hitung jumlah pengguna unik per tahap berurutan. 2. Tambahkan kolom <code>drop_off_pct = 1 - (tahap_berikutnya / NULLIF(tahap_ini, 0))</code>. 3. Identifikasi baris penyebab keluar terbanyak bagi kelompok yang berhenti. 4. Urutkan prioritas perbaikan berdasarkan dampak volume absolut.</p>
<h4>Contoh &amp; latihan</h4><p>Drop-off tertinggi terjadi pada tahap verifikasi OTP sebesar 38%, terkonsentrasi pada satu operator seluler. Latihan: tulis kueri breakdown drop-off berdasarkan perangkat dan kode galat terakhir.</p>
<h4>Batas Cakupan</h4><p>Tidak membahas pengujian A/B inferensial (p-value/sample ratio mismatch) secara statistik.</p>
<h4>Keterkaitan</h4><p>Menyambung langsung ke pemantauan kegagalan transaksi perbankan dan telco di Bab 17–18. Sumber: Tanimura (2021, Bab 6: Funnel &amp; Drop-Off Analysis).</p>
<h4>Kesalahan umum</h4><p>Fokus memperbaiki tahap dengan persentase drop-off terbesar padahal volume pengguna yang melewati tahap tersebut sangat kecil.</p>
</details>
<details>
<summary><h3>E. Deteksi Jalur Konversi Awal dan Analisis Eksperimen Dasar</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menyandingkan rasio konversi antar kelompok varian A/B dengan pemeriksaan kualitas distribusi sampel langsung di SQL.</p>
<h4>Poin bahasan</h4><ul><li>Pemisahan tabel penugasan eksperimen (<code>experiment_assignments</code>) dari tabel peristiwa konversi.</li><li>Pencegahan pengguna yang muncul di kedua varian (cross-over) sebelum menghitung metrik.</li><li>Perhitungan jumlah pengguna, jumlah konversi, dan rasio konversi per varian dalam satu ringkasan bersih.</li><li>Penandaan waktu mulai eksperimen agar peristiwa sebelum penugasan tidak ikut dihitung.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Post-Assignment Window adalah aturan penyaringan SQL yang hanya mengakui peristiwa konversi dengan <code>event_ts >= assignment_ts</code>.</p>
<h4>Rumus &amp; prosedur</h4><p>1. Deduplikasi pengguna yang tercatat di dua varian berbeda. 2. Gabungkan penugasan ke log konversi memakai syarat waktu setelah assignment. 3. Agregasikan <code>n_users</code>, <code>n_converted</code>, dan <code>cvr</code> per varian. 4. Serahkan angka tersebut ke modul kalkulasi uji signifikansi.</p>
<h4>Contoh &amp; latihan</h4><p>Uji perubahan tata letak tombol bayar menunjukkan varian B unggul 1,4% poin. Latihan: tulis kueri validasi bersih yang membuang pengguna crossover dan peristiwa sebelum waktu penugasan.</p>
<h4>Batas Cakupan</h4><p>Perhitungan z-test, confidence interval, dan koreksi Bonferroni dibahas di Buku 18–19.</p>
<h4>Keterkaitan</h4><p>Menutup blok analisis perilaku pengguna sebelum beralih ke arsitektur query dashboard di Bab 12. Sumber: Tanimura (2021, Bab 6: Experiment Analysis — post-assignment).</p>
<h4>Kesalahan umum</h4><p>Menghitung konversi dari peristiwa sebelum pengguna benar-benar terpapar halaman eksperimen.</p>
</details>
</details>
<details>
<summary><h2>Bab 12: Arsitektur Kueri untuk Kartu KPI dan Kamus Metrik</h2></summary>
<p><strong>Catatan:</strong> Merancang struktur dataset keluaran SQL agar langsung sesuai dengan komponen kartu KPI, indikator target, dan tata letak scorecard dashboard eksekutif.</p>
<details>
<summary><h3>A. Pola Tabel Lebar vs Panjang untuk Kartu Scorecard KPI</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menentukan struktur kolom hasil kueri optimal antara format metrik melebar dan format key-value panjang untuk lapisan BI.</p>
<h4>Poin bahasan</h4><ul><li>Format lebar: satu baris per periode berisi kolom <code>revenue</code>, <code>orders</code>, <code>aov</code>, <code>margin_pct</code>.</li><li>Format panjang (<code>metric_name, actual, target, prev_period, status</code>): mudah dirender menjadi tabel kartu seragam.</li><li>Konversi tabel lebar ke panjang memakai <code>UNPIVOT</code> atau <code>UNION ALL</code> di tahap akhir kueri.</li><li>Pertimbangan satuan campur (Rupiah, persen, hitungan) ketika memakai format panjang.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Scorecard Dataset adalah keluaran SQL terstandar yang menyatukan nilai aktual, pembanding periode lalu, target, serta status pencapaian bagi setiap KPI utama.</p>
<h4>Rumus &amp; prosedur</h4><p>1. Hitung seluruh komponen KPI pada satu CTE lebar agar pemindaian tabel terjadi satu kali. 2. Putuskan apakah alat BI membutuhkan satu baris per KPI (panjang) atau satu kolom per KPI (lebar). 3. Sertakan kolom <code>metric_unit</code> (<code>currency</code>, <code>percent</code>, <code>count</code>) agar format tampilan tidak keliru.</p>
<h4>Contoh &amp; latihan</h4><p>Satu halaman ringkasan direksi menampilkan enam KPI utama dengan delta MoM dan persentase terhadap target. Latihan: ubah hasil CTE lebar 4 metrik menjadi tabel scorecard panjang menggunakan <code>CROSS JOIN LATERAL (VALUES ...)</code> pada PostgreSQL.</p>
<h4>Batas Cakupan</h4><p>Tata letak visual dan skema warna kartu KPI dibahas pada Buku 24 dan Buku 26.</p>
<h4>Keterkaitan</h4><p>Menjembatani teknik CTE Bab 4 dengan desain tampilan semantik pada Bab 14. Sumber: Tanimura (2021, Bab 8: Creating Complex Data Sets); PostgreSQL Docs (7.2 Table Expressions — klausa agregat &amp; filter).</p>
<h4>Kesalahan umum</h4><p>Menggabungkan nilai Rupiah dan persentase dalam satu kolom numerik tanpa kolom penanda format atau satuan.</p>
</details>
<details>
<summary><h3>B. Pencocokan Aktual terhadap Target pada Grain Berbeda</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menggabungkan transaksi harian dengan target bulanan atau kuartalan secara akurat tanpa melipatgandakan angka target.</p>
<h4>Poin bahasan</h4><ul><li>Masalah fanout ketika target bulanan digabung langsung ke ribuan transaksi harian.</li><li>Pendekatan 1: agregasikan aktual naik ke grain target (bulanan per cabang).</li><li>Pendekatan 2: alokasikan target bulanan menjadi target harian (prorata jumlah hari kalender atau bobot hari kerja).</li><li>Uji paritas <code>SUM(target_harian)</code> harus persis sama dengan target bulanan asli.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Target Proration adalah pemecahan nilai target periode makro ke periode mikro secara proporsional agar perbandingan harian tetap adil.</p>
<h4>Rumus &amp; prosedur</h4><p>1. Periksa grain tabel target (misal <code>bulan, kode_cabang</code>). 2. Jika laporan bulanan, agregasikan fakta ke <code>(bulan, kode_cabang)</code> sebelum <code>LEFT JOIN</code>. 3. Jika laporan harian, bagi target dengan jumlah hari aktif di bulan terkait. 4. Verifikasi jumlah total tidak berubah akibat pembulatan.</p>
<h4>Contoh &amp; latihan</h4><p>Target omzet cabang bulan Januari Rp3,1 miliar dibagi 31 hari menjadi Rp100 juta per hari agar grafik progres harian dapat digambar. Latihan: tulis kueri progres aktual terhadap target prorata untuk satu bulan berjalan.</p>
<h4>Batas Cakupan</h4><p>Tidak membahas pemodelan peramalan anggaran tahunan (FP&A).</p>
<h4>Keterkaitan</h4><p>Menerapkan pencegahan fanout join dari Bab 1C. Sumber: Tanimura (2021, Bab 2: Preparing Data — pencegahan fanout).</p>
<h4>Kesalahan umum</h4><p>Menulis <code>SUM(target_bulanan)</code> setelah melakukan join langsung ke tabel transaksi harian sehingga target tampak ratusan kali lebih besar.</p>
</details>
<details>
<summary><h3>C. Status Ambang Batas RAG (Red-Amber-Green) di Sisi SQL</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memusatkan logika penentuan status kinerja KPI di dalam kueri SQL agar warna indikator konsisten di seluruh laporan.</p>
<h4>Poin bahasan</h4><ul><li>Aturan polaritas metrik: <code>higher_is_better</code> (pendapatan, retensi) vs <code>lower_is_better</code> (churn, waktu tunggu, NPL).</li><li>Ekspresi <code>CASE WHEN</code> untuk memetakan pencapaian terhadap ambang merah, kuning, dan hijau.</li><li>Penyimpanan batas ambang di tabel konfigurasi kecil ketimbang hardcode angka di banyak kueri.</li><li>Penanganan status <code>'N/A'</code> bila target belum ditetapkan atau penyebut nol.</li></ul>
<h4>Definisi &amp; notasi</h4><p>RAG Status Classification adalah pemetaan nilai KPI terukur menjadi kategori peringatan diskret (<code>Hijau</code>, <code>Kuning</code>, <code>Merah</code>) berdasarkan ambang bisnis resmi.</p>
<h4>Rumus &amp; prosedur</h4><p>1. Catat polaritas dan ambang warna tiap KPI bersama pemilik bisnis. 2. Gunakan CTE atau tabel <code>kpi_thresholds</code>. 3. Hitung pencapaian lalu petakan ke kode status. 4. Uji kasus batas tepat di ambang (misal 90% dan 100%).</p>
<h4>Contoh &amp; latihan</h4><p>Rasio kredit bermasalah (NPL) memiliki polaritas makin rendah makin baik: <code><= 2%</code> Hijau, <code>2–3,5%</code> Kuning, <code>> 3,5%</code> Merah. Latihan: bangun kueri klasifikasi RAG dinamis dengan join ke tabel konfigurasi ambang.</p>
<h4>Batas Cakupan</h4><p>Aturan alerting otomatis ke Slack atau PagerDuty dibahas pada Buku 27.</p>
<h4>Keterkaitan</h4><p>Menyediakan metadata siap pakai bagi komponen drill-through di Bab 13. Sumber: Tanimura (2021, Bab 8: Creating Complex Data Sets — klasifikasi metrik).</p>
<h4>Kesalahan umum</h4><p>Menerapkan logika hijau <code>>= target</code> secara seragam pada metrik biaya dan churn sehingga lonjakan biaya justru diberi warna hijau.</p>
</details>
<details>
<summary><h3>D. Normalisasi Multi-Mata Uang dan Kurs Historis</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menyajikan KPI penjualan atau transaksi lintas negara dalam satu mata uang pelaporan (IDR atau USD) secara konsisten.</p>
<h4>Poin bahasan</h4><ul><li>Join transaksi ke tabel kurs berdasarkan <code>(currency_code, transaction_date)</code> dengan penanganan hari libur pasar valas.</li><li>Teknik <code>last known rate</code> ketika kurs tidak terbit pada akhir pekan.</li><li>Perbedaan bisnis antara kurs historis transaksi (spot) dan kurs penutupan akhir bulan.</li><li>Pencatatan kode mata uang asli agar audit rekonsiliasi tetap memungkinkan.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Effective FX Lookup adalah pengaitan setiap transaksi valuta asing ke nilai tukar resmi terakhir yang berlaku pada atau sebelum tanggal transaksi.</p>
<h4>Rumus &amp; prosedur</h4><p>1. Pertahankan kolom <code>amount_orig</code> dan <code>currency_code</code>. 2. Cari kurs terbaru pada tanggal <code><= tx_date</code> (melalui <code>LEFT JOIN LATERAL</code> di PostgreSQL atau tabel kurs terisi penuh). 3. Hitung <code>amount_idr = amount_orig * fx_rate</code>. 4. Pastikan transaksi tanpa kurs tertandai untuk audit.</p>
<h4>Contoh &amp; latihan</h4><p>Perusahaan SaaS Indonesia menerima pembayaran dalam USD, SGD, dan IDR; seluruh laporan direksi harus tampil dalam IDR. Latihan: tulis kueri konversi kurs yang menangani transaksi hari Minggu memakai kurs Jumat.</p>
<h4>Batas Cakupan</h4><p>Pencatatan selisih kurs akuntansi terealisasi dan belum terealisasi berada di luar cakupan BI dasar.</p>
<h4>Keterkaitan</h4><p>Relevan bagi laporan keuangan konsolidasi dan perbankan internasional di Bab 17. Sumber: PostgreSQL Docs (7.2 Table Expressions — LATERAL lookup).</p>
<h4>Kesalahan umum</h4><p>Mengalikan seluruh transaksi historis setahun dengan kurs hari ini sehingga angka bulan-bulan lampau terus berubah setiap pagi.</p>
</details>
<details>
<summary><h3>E. Pencatatan Metadata Kesegaran Data (Data Freshness)</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menyertakan stempel waktu pembaruan terakhir dan cakupan tanggal langsung pada keluaran SQL agar pengguna percaya pada angka dashboard.</p>
<h4>Poin bahasan</h4><ul><li>Menghitung <code>MAX(updated_at)</code> atau <code>MAX(transaction_date)</code> via CTE kecil.</li><li>Penandaan status keterlambatan (<code>is_stale</code>) bila data lebih tua dari SLA harian.</li><li>Penggabungan stempel kesegaran dengan <code>CROSS JOIN</code> satu baris ke kartu metadata dashboard.</li><li>Transparansi saat tanggal berjalan bersifat parsial (belum tutup hari).</li></ul>
<h4>Definisi &amp; notasi</h4><p>Data Freshness Indicator adalah informasi waktu pembaruan paling mutakhir dari tabel sumber yang dilaporkan bersama angka KPI.</p>
<h4>Rumus &amp; prosedur</h4><p>1. Ambil <code>MAX(ingested_at)</code> dan <code>MAX(tx_date)</code> dari tabel fakta. 2. Bandingkan selisih jam terhadap SLA (misal > 26 jam dianggap terlambat). 3. Ekspos sebagai view kecil <code>v_dashboard_meta</code> agar dapat diletakkan di sudut atas laporan.</p>
<h4>Contoh &amp; latihan</h4><p>Manajer melihat penurunan omzet hari ini sebesar 40%, lalu menyadari label kesegaran menunjukkan ETL baru selesai pukul 10:00 WIB. Latihan: tulis kueri metadata kesegaran beserta status <code>'Segar'</code> atau <code>'Terlambat'</code>.</p>
<h4>Batas Cakupan</h4><p>Monitoring observability pipeline terpusat dibahas pada Buku 27 dan Buku 28.</p>
<h4>Keterkaitan</h4><p>Memperkuat keandalan operasional bagi seluruh kueri dashboard pada Bab 13 dan Bab 14. Sumber: Tanimura (2021, Bab 8 — metadata kesegaran).</p>
<h4>Kesalahan umum</h4><p>Menampilkan <code>CURRENT_TIMESTAMP</code> sebagai waktu pembaruan data padahal itu hanya waktu layar dibuka pengguna.</p>
</details>
<details>
<summary><h3>F. Kamus Metrik SQL: Kontrak Definisi antara Bisnis dan Analis</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menstandarkan satu definisi matematis dan syarat pengecualian untuk setiap KPI utama yang dipanggil oleh banyak laporan.</p>
<h4>Poin bahasan</h4><ul><li>Komponen wajib kamus metrik: nama resmi, rumus SQL baku, grain, filter pengecualian, pemilik bisnis, dan frekuensi refresh.</li><li>Pencegahan metrik kembar seperti tiga definisi berbeda untuk <code>'Pelanggan Aktif'</code> di tiga divisi.</li><li>Pola pengemasan rumus baku di dalam SQL view terversi.</li><li>Daftar periksa tinjauan metrik setiap kuartal bersama perwakilan keuangan dan operasi.</li></ul>
<h4>Definisi &amp; notasi</h4><p>SQL Metric Contract adalah spesifikasi teknis tertulis dan tereksekusi yang mengikat satu nama KPI pada tepat satu rumus agregasi dan aturan penyaringan.</p>
<h4>Rumus &amp; prosedur</h4><p>1. Inventarisasi lima sampai sepuluh KPI inti organisasi. 2. Diskusikan dan dokumentasikan pengecualian (misal transaksi uji coba internal, status batal, retur penuh). 3. Tuangkan rumus final ke dalam lapisan view terpusat. 4. Rujuk view tersebut dari semua kueri dashboard.</p>
<h4>Contoh &amp; latihan</h4><p>Tim pemasaran menghitung <code>'Order'</code> termasuk pesanan yang dibatalkan, sementara keuangan hanya menghitung yang lunas. Latihan: susun spesifikasi kontrak SQL untuk metrik Net Revenue dan Active Customer.</p>
<h4>Batas Cakupan</h4><p>Platform katalog data enterprise seperti DataHub atau Amundsen dibahas khusus di Buku 28.</p>
<h4>Keterkaitan</h4><p>Menjadi jembatan konseptual menuju implementasi Semantic Layer dan Views di Bab 14. Sumber: Tanimura (2021, Bab 1 &amp; Bab 8 — definisi metrik terpadu).</p>
<h4>Kesalahan umum</h4><p>Membiarkan setiap analis menyalin dan memodifikasi rumus KPI di masing-masing file kueri lokal tanpa acuan tunggal.</p>
</details>
</details>
<details>
<summary><h2>Bab 13: Kueri Berparameter untuk Filter, Drill-Down, dan Drill-Through</h2></summary>
<p><strong>Catatan:</strong> Merancang kueri SQL yang responsif terhadap interaksi pengguna dashboard—mulai dari filter rentang tanggal, navigasi hierarki drill-down, hingga penelusuran baris transaksi drill-through.</p>
<details>
<summary><h3>A. Filter Opsional Aman dan Pencegahan SQL Injection</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menyusun kueri berparameter yang mampu menangani filter kosong ('Semua') secara aman tanpa penggabungan string mentah.</p>
<h4>Poin bahasan</h4><ul><li>Penggunaan placeholder parameter terikat (<code>$1</code>, <code>:param</code>, <code>@param</code>) alih-alih interpolasi teks langsung.</li><li>Pola filter opsional <code>($1 IS NULL OR wilayah = $1)</code> dan dampaknya terhadap rencana eksekusi indeks.</li><li>Penanganan filter multi-nilai menggunakan <code>= ANY($2)</code> pada PostgreSQL atau <code>IN UNNEST(@arr)</code> pada BigQuery.</li><li>Risiko keamanan SQL injection bila parameter pengguna ditempel langsung ke klausa <code>WHERE</code>.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Parameterized Query adalah kueri SQL yang memisahkan kerangka pernyataan dari nilai masukan pengguna sehingga nilai tersebut selalu diperlakukan sebagai data, bukan kode.</p>
<h4>Rumus &amp; prosedur</h4><p>1. Ganti seluruh nilai filter literal dengan parameter resmi alat BI/driver. 2. Definisikan perilaku default saat parameter kosong atau memilih semua. 3. Uji rencana eksekusi ketika filter spesifik diisi versus dikosongkan. 4. Pastikan kolom pencarian teks dibatasi panjangnya.</p>
<h4>Contoh &amp; latihan</h4><p>Dashboard nasional menyediakan dropdown opsional Provinsi dan Kategori Produk. Latihan: tulis kueri penjualan berparameter aman untuk filter tanggal wajib serta dua filter opsional multi-pilih.</p>
<h4>Batas Cakupan</h4><p>Tidak mengulas mekanisme ORM aplikasi web atau pengujian penetrasi keamanan siber penuh.</p>
<h4>Keterkaitan</h4><p>Menjadi prasyarat keamanan sebelum menghubungkan kueri drill-through ke antarmuka BI pada Bab 13C. Sumber: PostgreSQL Docs (7.2 Table Expressions — filter aman); Tanimura (2021, Bab 8).</p>
<h4>Kesalahan umum</h4><p>Memakai <code>LIKE '%' || input_user || '%'</code> tanpa parameter terikat yang membuka celah injeksi sekaligus mematikan indeks B-tree.</p>
</details>
<details>
<summary><h3>B. SQL Drill-Down Hierarkis Dinamis</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengubah tingkat agregasi SQL secara mulus dari Nasional ke Provinsi hingga Kota atau dari Tahun ke Bulan berdasarkan klik pengguna.</p>
<h4>Poin bahasan</h4><ul><li>Pola <code>CASE WHEN @level = 'tahun' THEN DATE_TRUNC('year', dt) ...</code> pada dimensi waktu dan geografi.</li><li>Menjaga agar kolom <code>GROUP BY</code> dan <code>ORDER BY</code> selalu cocok dengan level terpilih.</li><li>Penggabungan hasil <code>drill-down</code> dengan <code>ROLLUP</code> saat total induk perlu selalu terlihat di baris atas.</li><li>Keuntungan satu kueri parametrik versus memelihara banyak tab kueri terpisah.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Hierarchical Drill-Down adalah perpindahan tingkat rincian agregasi dari level makro ke level mikro di dalam satu jalur dimensi yang sama.</p>
<h4>Rumus &amp; prosedur</h4><p>1. Tetapkan urutan level resmi (misal <code>nasional -> regional -> cabang</code>). 2. Gunakan parameter <code>drill_level</code> dan <code>parent_key</code>. 3. Saring data berdasarkan <code>parent_key</code> lalu agregasikan satu level di bawahnya. 4. Kembalikan label dimensi beserta kunci teknisnya untuk klik lanjutan.</p>
<h4>Contoh &amp; latihan</h4><p>Direktur mengklik batang <code>'Jawa Timur'</code> pada grafik omzet provinsi lalu melihat rincian seluruh kota di Jawa Timur. Latihan: tulis kueri drill-down tiga tingkat untuk dimensi waktu (tahun, kuartal, bulan).</p>
<h4>Batas Cakupan</h4><p>Interaksi visual aksi klik dan navigasi halaman di Tableau/Power BI berada pada Buku 24.</p>
<h4>Keterkaitan</h4><p>Menggunakan fondasi hierarki dari Bab 3 dan Bab 5. Sumber: PostgreSQL Docs (7.2.4 GROUPING SETS/ROLLUP); Tanimura (2021, Bab 8).</p>
<h4>Kesalahan umum</h4><p>Mengizinkan pengguna melompat ke level rincian paling dalam tanpa membatasi filter <code>parent_key</code> atau rentang tanggal.</p>
</details>
<details>
<summary><h3>C. Kueri Drill-Through ke Transaksi Sumber</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghadirkan tabel rincian baris transaksi yang melatarbelakangi satu angka KPI tanpa membebani memori layar dashboard.</p>
<h4>Poin bahasan</h4><ul><li>Prinsip drill-through: menerima seluruh konteks filter aktif dari halaman ringkasan (tanggal, cabang, kategori, status).</li><li>Penambahan <code>LIMIT</code> dan pagination berbasis kunci (<code>keyset pagination</code>) dibanding <code>OFFSET</code> besar.</li><li>Pemilihan kolom bisnis yang ramah dibaca pengguna tanpa mengekspos data pribadi mentah sensitif.</li><li>Rekonsiliasi bahwa jumlah baris atau total nominal drill-through cocok tepat dengan angka kartu KPI induk.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Drill-Through Query adalah kueri ber-grain paling halus yang dipanggil untuk menampilkan daftar transaksi penyusun satu titik metrik teragregasi.</p>
<h4>Rumus &amp; prosedur</h4><p>1. Teruskan seluruh parameter filter induk secara konsisten ke kueri rincian. 2. Gunakan syarat bisnis identik (<code>status = 'PAID'</code>, tanpa akun internal). 3. Terapkan <code>ORDER BY tx_date DESC, tx_id DESC LIMIT 200</code> untuk menjaga waktu muat. 4. Sediakan opsi ekspor terkontrol bila diperlukan.</p>
<h4>Contoh &amp; latihan</h4><p>Manajer melihat anomali refund Rp85 juta di Cabang Medan dan membuka tabel drill-through berisi 24 faktur pengembalian terkait. Latihan: tulis pasangan kueri ringkasan KPI dan kueri drill-through dengan filter identik.</p>
<h4>Batas Cakupan</h4><p>Aturan penyamaran PII enterprise dan hak akses UU PDP dibahas khusus pada Buku 28.</p>
<h4>Keterkaitan</h4><p>Memanfaatkan kontrak definisi metrik Bab 12 agar tidak terjadi selisih angka antar layar. Sumber: Winand (Use The Index, Luke — keyset pagination).</p>
<h4>Kesalahan umum</h4><p>Lupa meneruskan salah satu filter tersembunyi (seperti pengecualian transaksi batal) ke kueri drill-through sehingga rincian melebihi angka KPI.</p>
</details>
<details>
<summary><h3>D. Parameter Granularitas Waktu dan Perbandingan Dinamis</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memungkinkan pengguna mengganti tampilan tren antara harian, mingguan, dan bulanan dalam satu komponen grafik.</p>
<h4>Poin bahasan</h4><ul><li>Pemetaan parameter <code>'day'</code>, <code>'week'</code>, <code>'month'</code> ke fungsi <code>DATE_TRUNC</code> yang diizinkan melalui <code>CASE WHEN</code>.</li><li>Penyesuaian otomatis label sumbu waktu dan panjang offset pembanding.</li><li>Penggunaan <code>DATE_TRUNC('week', dt)</code> sesuai standar ISO (Senin awal minggu) untuk laporan ritel Indonesia.</li><li>Penandaan periode parsial terakhir agar lonjakan atau penurunan palsu di awal minggu dapat dikenali.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Dynamic Time Grain adalah kemampuan kueri BI menyesuaikan lebar pengelompokan tanggal secara aman lewat daftar nilai (allowlist) yang telah divalidasi.</p>
<h4>Rumus &amp; prosedur</h4><p>1. Definisikan allowlist <code>('day', 'week', 'month', 'quarter')</code>. 2. Gunakan <code>CASE WHEN</code> untuk memilih ekspresi <code>DATE_TRUNC</code> (jangan mengoper teks bebas langsung ke argumen fungsi). 3. Tambahkan kolom boolean <code>is_partial_period</code> untuk periode yang belum berakhir.</p>
<h4>Contoh &amp; latihan</h4><p>Analis operasional memantau grafik harian untuk minggu berjalan, lalu mengganti toggle ke bulanan untuk tinjauan kuartal. Latihan: tulis kueri tren omzet berparameter granularitas dengan penanda periode parsial.</p>
<h4>Batas Cakupan</h4><p>Format tampilan label tanggal lokal di antarmuka visual diatur pada lapisan BI.</p>
<h4>Keterkaitan</h4><p>Melengkapi perbandingan periode berjalan <code>MTD/YTD</code> pada Bab 9C. Sumber: PostgreSQL Docs (7.2 Table Expressions — DATE_TRUNC).</p>
<h4>Kesalahan umum</h4><p>Menampilkan minggu berjalan yang baru berjalan dua hari pada grafik tren mingguan tanpa memberi penanda periode belum penuh.</p>
</details>
<details>
<summary><h3>E. Slicer Silang, Cascading Filter, dan Daftar Opsi Cepat</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menyediakan kueri pengisi daftar dropdown yang ringan serta mendukung ketergantungan bertingkat (provinsi -> kota -> cabang).</p>
<h4>Poin bahasan</h4><ul><li>Penggunaan tabel dimensi kecil (<code>dim_branch</code>) dibanding menjalankan <code>SELECT DISTINCT kota FROM fact_transactions</code>.</li><li>Filter berjenjang: daftar kota hanya menampilkan kota di dalam provinsi yang sedang dipilih.</li><li>Menghindari opsi dropdown yatim (cabang uji coba yang tidak pernah memiliki transaksi aktif).</li><li>Cache singkat pada kueri opsi filter agar halaman dashboard terbuka dalam milidetik.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Cascading Filter Query adalah kueri pengambil nilai pilihan filter anak yang secara otomatis membatasi pilihannya berdasarkan nilai filter induk terpilih.</p>
<h4>Rumus &amp; prosedur</h4><p>1. Tarik daftar pilihan dari tabel dimensi resmi. 2. Bila daftar harus dibatasi entitas aktif, saring memakai flag <code>is_active = TRUE</code> atau <code>EXISTS</code>. 3. Urutkan pilihan secara alfabetis atau urutan bisnis. 4. Uji beban kueri tanpa parameter.</p>
<h4>Contoh &amp; latihan</h4><p>Saat dashboard awal memuat 10 dropdown, <code>SELECT DISTINCT</code> pada tabel transaksi 100 juta baris menunda layar hingga 15 detik. Latihan: ganti sumber dropdown ke tabel dimensi dan buat kueri cascading Provinsi -> Kota.</p>
<h4>Batas Cakupan</h4><p>Pengaturan cache browser dan Extract Power BI dibahas pada Buku 24.</p>
<h4>Keterkaitan</h4><p>Menyambung langsung ke topik optimasi performa pada Bab 15. Sumber: Winand (Use The Index, Luke — desain indeks filter).</p>
<h4>Kesalahan umum</h4><p>Menghubungkan seluruh dropdown filter langsung ke kueri berat tabel fakta mentah tanpa indeks.</p>
</details>
</details>
<details>
<summary><h2>Bab 14: Semantic Views, Materialized Views, dan Lapisan Konsumsi BI</h2></summary>
<p><strong>Catatan:</strong> Memisahkan logika bisnis kompleks dari alat visualisasi melalui lapisan view SQL yang rapi, cepat, dan terkendali hak aksesnya.</p>
<details>
<summary><h3>A. Merancang Lapisan Presentation View untuk Konsumen BI</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membungkus join bintang dan rumus KPI baku di dalam skema khusus (<code>mart</code> atau <code>bi</code>) sehingga analis cukup melakukan kueri sederhana.</p>
<h4>Poin bahasan</h4><ul><li>Pemisahan skema sumber mentah dari skema presentasi siap pakai untuk alat BI.</li><li>Penamaan kolom ramah bisnis yang konsisten (<code>total_penjualan_bersih</code>, <code>kode_cabang</code>, <code>tanggal_transaksi</code>).</li><li>Penggabungan dimensi umum ke tabel fakta dalam view lebar (One Big Table ringan) untuk mempercepat eksplorasi.</li><li>Mengunci aturan bisnis seperti filter akun uji coba di dalam satu view utama.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Presentation View (Semantic SQL View) adalah objek view logis yang menyediakan antarmuka kolom bersih dan definisi metrik terpadu bagi berbagai alat BI sekaligus.</p>
<h4>Rumus &amp; prosedur</h4><p>1. Rancang satu skema terpisah khusus konsumen laporan. 2. Buat view yang menggabungkan tabel fakta terfilter dengan dimensi inti. 3. Gunakan alias kolom jelas dalam Bahasa Indonesia atau standar tim. 4. Berikan hak akses <code>SELECT</code> hanya pada skema presentasi tersebut.</p>
<h4>Contoh &amp; latihan</h4><p>Alih-alih sepuluh dashboard menulis lima <code>LEFT JOIN</code> yang sama berulang kali, seluruhnya membaca <code>bi.v_sales_mart</code>. Latihan: tulis definisi DDL satu presentation view penjualan dengan metrik bersih.</p>
<h4>Batas Cakupan</h4><p>Tidak membahas pembangunan headless semantic layer komersial seperti LookML atau Cube.dev secara penuh.</p>
<h4>Keterkaitan</h4><p>Mengimplementasikan kontrak kamus metrik dari Bab 12F secara fisik di basis data. Sumber: PostgreSQL Docs (7.8 WITH Queries); Tanimura (2021, Bab 8).</p>
<h4>Kesalahan umum</h4><p>Menumpuk view di atas view hingga lima lapis dalam sehingga query optimizer sulit membaca jalur eksekusi optimal.</p>
</details>
<details>
<summary><h3>B. Materialized Views untuk Agregasi Berat yang Terjadwal</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memangkas waktu muat dashboard dari puluhan detik menjadi milidetik dengan menyimpan hasil agregasi SQL di disk.</p>
<h4>Poin bahasan</h4><ul><li>Perbedaan view biasa (dihitung ulang tiap dibuka) melawan materialized view (disimpan fisik dan disegarkan terjadwal).</li><li>Perintah <code>REFRESH MATERIALIZED VIEW CONCURRENTLY</code> pada PostgreSQL beserta syarat indeks uniknya.</li><li>Alternatif materialized view otomatis dengan incremental refresh pada BigQuery.</li><li>Penentuan jadwal refresh yang menyeimbangkan kesegaran data dan beban server.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Materialized View adalah objek basis data yang menyimpan hasil eksekusi suatu kueri secara fisik sehingga pembacaan berikutnya tidak perlu memindai tabel mentah ulang.</p>
<h4>Rumus &amp; prosedur</h4><p>1. Identifikasi kueri agregasi dashboard yang memakan waktu > 3 detik dan dijalankan sangat sering. 2. Buat materialized view pada grain terkecil yang masih mendukung kebutuhan filter. 3. Tambahkan indeks unik agar penyegaran <code>CONCURRENTLY</code> tidak memblokir pembaca dashboard. 4. Jadwalkan refresh setelah ETL selesai.</p>
<h4>Contoh &amp; latihan</h4><p>Laporan harian direksi memindai 40 juta baris setiap pagi; setelah dipindahkan ke <code>mv_daily_branch_kpi</code>, waktu muat turun menjadi 35 ms. Latihan: tulis DDL materialized view beserta indeks pendukungnya.</p>
<h4>Batas Cakupan</h4><p>Penjadwalan orkestrasi Airflow/dbt berada pada cakupan rekayasa data (Buku 11–16).</p>
<h4>Keterkaitan</h4><p>Berhubungan erat dengan indikator kesegaran data Bab 12E. Sumber: PostgreSQL Docs (7.2 Table Expressions &amp; 7.8 — ringkasan teragregasi).</p>
<h4>Kesalahan umum</h4><p>Menjalankan <code>REFRESH MATERIALIZED VIEW</code> tanpa <code>CONCURRENTLY</code> saat jam kerja sehingga mengunci pembacaan dashboard selama proses berlangsung.</p>
</details>
<details>
<summary><h3>C. Menangani Non-Additive Metrics pada Tabel Ringkasan</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mencegah kerusakan angka rasio, median, dan <code>COUNT(DISTINCT)</code> ketika dashboard membaca tabel pre-aggregated.</p>
<h4>Poin bahasan</h4><ul><li>Metrik aditif (<code>SUM</code> nominal, jumlah transaksi) aman dijumlahkan ulang lintas waktu dan wilayah.</li><li>Metrik semi-aditif (saldo rekening akhir hari, stok gudang) tidak boleh dijumlahkan lintas tanggal.</li><li>Metrik non-aditif (lihat Bab 2C untuk <code>COUNT(DISTINCT)</code>) wajib disimpan dalam bentuk komponen pembilang dan penyebut agar rasio selalu dapat dihitung ulang secara sah pada filter baru.</li><li>Strategi menyimpan struktur HyperLogLog untuk menggabungkan unique count lintas hari secara cepat.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Semi-Additive Metric adalah metrik yang sah dijumlahkan lintas satu dimensi (seperti antar cabang) tetapi tidak sah dijumlahkan lintas dimensi waktu (seperti saldo harian).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Klasifikasikan setiap metrik di dalam view sebagai aditif, semi-aditif, atau non-aditif. 2. Jangan menyimpan rasio final sebagai satu-satunya kolom; simpan juga <code>pembilang</code> dan <code>penyebut</code>. 3. Beri akhiran jelas atau dokumentasi larangan <code>SUM()</code> pada kolom saldo dan unik.</p>
<h4>Contoh &amp; latihan</h4><p>Saldo tabungan akhir Januari Rp100 miliar dan akhir Februari Rp105 miliar bukan berarti total saldo dua bulan adalah Rp205 miliar. Latihan: klasifikasikan 8 metrik e-commerce dan perbankan ke dalam tiga kategori aditivitas.</p>
<h4>Batas Cakupan</h4><p>Pengaturan perilaku agregasi kartu di alat BI dibahas pada Buku 24.</p>
<h4>Keterkaitan</h4><p>Melengkapi konsep rasio tertimbang Bab 2 dan saldo berjalan Bab 8. Sumber: BigQuery Docs (Approximate aggregate functions); Tanimura (2021, Bab 2).</p>
<h4>Kesalahan umum</h4><p>Menyimpan <code>avg_order_value</code> dan <code>conversion_rate</code> di materialized view lalu membiarkan alat BI menjumlahkannya ulang saat pengguna memperluas rentang tanggal.</p>
</details>
<details>
<summary><h3>D. Row-Level Filtering Dasar di Sisi View SQL</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membatasi baris yang terlihat oleh pengguna cabang atau mitra tertentu langsung dari definisi view basis data.</p>
<h4>Poin bahasan</h4><ul><li>Penggunaan tabel pemetaan akses <code>(user_email, allowed_branch_code)</code> yang di-join ke fakta.</li><li>Konsep Row-Level Security (<code>CREATE POLICY</code>) pada PostgreSQL sebagai pengaman berlapis.</li><li>Pengujian view dengan akun uji dua cabang berbeda guna membuktikan isolasi data.</li><li>Alasan keamanan sisi SQL wajib melengkapi filter di layar dashboard.</li></ul>
<h4>Definisi &amp; notasi</h4><p>SQL Row-Level Filtering adalah pembatasan visibilitas baris pada tingkat kueri atau kebijakan basis data berdasarkan identitas pengguna yang terautentikasi.</p>
<h4>Rumus &amp; prosedur</h4><p>1. Bangun tabel kecil <code>user_scope_map</code> dengan indeks pada <code>(user_id, scope_key)</code>. 2. Terapkan filter berbasis <code>current_user</code> atau variabel sesi aplikasi. 3. Uji skenario pengguna tanpa hak akses (harus mengembalikan 0 baris, bukan seluruh data).</p>
<h4>Contoh &amp; latihan</h4><p>Kepala Cabang Surabaya hanya boleh membaca transaksi wilayah Jawa Timur melalui kueri maupun dashboard. Latihan: tulis kebijakan <code>CREATE POLICY</code> dasar PostgreSQL untuk tabel ringkasan penjualan.</p>
<h4>Batas Cakupan</h4><p>Tata kelola akses enterprise RBAC/ABAC lintas sistem dan kepatuhan UU PDP diulas lengkap pada Buku 28.</p>
<h4>Keterkaitan</h4><p>Melengkapi pembahasan RLS Power BI yang ada pada Buku 24. Sumber: PostgreSQL Docs (7.2 Table Expressions — penyaringan baris berbasis kebijakan).</p>
<h4>Kesalahan umum</h4><p>Mempercayakan pembatasan data cabang sepenuhnya pada parameter URL dashboard yang bisa diubah manual oleh pengguna.</p>
</details>
<details>
<summary><h3>E. Versioning View dan Strategi Migrasi Tanpa Gangguan</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memperbarui definisi metrik atau nama kolom di view produksi tanpa mematahkan dashboard yang sedang berjalan.</p>
<h4>Poin bahasan</h4><ul><li>Prinsip backward compatibility: tambahkan kolom baru alih-alih menghapus atau mengganti nama kolom lama secara mendadak.</li><li>Pola penamaan versi seperti <code>v_sales_mart_v2</code> selama masa transisi pemindahan dashboard.</li><li>Checklist verifikasi paritas angka antara versi lama dan baru sebelum cut-over.</li><li>Pencatatan riwayat perubahan rumus KPI pada repositori SQL tim.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Expand-and-Contract Migration adalah pola pembaruan objek SQL yang menambahkan kolom/view baru berdampingan dengan versi lama hingga seluruh konsumen selesai berpindah.</p>
<h4>Rumus &amp; prosedur</h4><p>1. Buat view baru atau tambahkan kolom di ujung kanan definisi. 2. Bandingkan output versi lama dan baru pada rentang 90 hari terakhir. 3. Beri tahu pemilik dashboard untuk berpindah ke versi baru. 4. Pensiunkan view lama setelah tidak ada trafik pembaca.</p>
<h4>Contoh &amp; latihan</h4><p>Tim mengubah definisi <code>net_revenue</code> setelah kebijakan cashback baru berlaku. Latihan: rancang rencana migrasi dua tahap dan kueri pembanding deviasi antara <code>v1</code> dan <code>v2</code>.</p>
<h4>Batas Cakupan</h4><p>Tidak membahas otomatisasi CI/CD skema seperti Flyway atau Liquibase secara rinci.</p>
<h4>Keterkaitan</h4><p>Menutup aspek rekayasa konsumsi BI sebelum masuk ke optimasi performa mesin di Bab 15. Sumber: Tanimura (2021, Bab 8: Creating Complex Data Sets — tata kelola versi kueri).</p>
<h4>Kesalahan umum</h4><p>Menjalankan <code>DROP VIEW</code> dan mengubah nama kolom pada jam sibuk sehingga puluhan grafik dashboard menampilkan galat.</p>
</details>
</details>
<details>
<summary><h2>Bab 15: Optimasi Kueri BI dengan EXPLAIN ANALYZE dan Indeks</h2></summary>
<p><strong>Catatan:</strong> Membaca rencana eksekusi mesin basis data, memilih strategi indeks yang sesuai untuk pola filter BI, serta menyingkirkan antipattern penyebab kelambatan.</p>
<details>
<summary><h3>A. Membaca Output EXPLAIN (ANALYZE, BUFFERS) PostgreSQL</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengidentifikasi simpul eksekusi paling lambat, kesalahan estimasi baris, serta aktivitas baca disk pada kueri analitik.</p>
<h4>Poin bahasan</h4><ul><li>Perbedaan <code>estimated rows</code> versus <code>actual rows</code> sebagai indikator statistik tabel yang kedaluwarsa.</li><li>Membedakan <code>Seq Scan</code>, <code>Index Scan</code>, dan <code>Index Only Scan</code> dalam konteks jumlah baris yang dibaca.</li><li>Memahami <code>shared hit</code> (cache RAM) melawan <code>shared read</code> (pembacaan disk) serta <code>temp read/written</code> (spill ke disk).</li><li>Membaca simpul eksekusi dari bagian paling dalam (terbawah menjorok) menuju akar atas.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Execution Plan adalah pohon operasi fisik yang dipilih query planner untuk mengambil, menggabungkan, mengurutkan, dan mengagregasi data.</p>
<h4>Rumus &amp; prosedur</h4><p>1. Jalankan <code>EXPLAIN (ANALYZE, BUFFERS)</code> hanya pada lingkungan aman atau kueri baca (<code>SELECT</code>). 2. Cari simpul dengan <code>actual time</code> tertinggi dan selisih terbesar antara estimasi dan baris aktual. 3. Periksa apakah <code>Sort</code> atau <code>Hash</code> tumpah ke disk (<code>temp written</code>). 4. Jalankan <code>ANALYZE nama_tabel</code> bila statistik usang.</p>
<h4>Contoh &amp; latihan</h4><p>Kueri dashboard berjalan 14 detik karena planner salah mengira filter cabang hanya mengembalikan 50 baris padahal aktualnya 400.000 baris. Latihan: diagnosis tiga potongan output <code>EXPLAIN ANALYZE</code> dan tentukan akar masalahnya.</p>
<h4>Batas Cakupan</h4><p>Tidak membahas penyetelan parameter memori global <code>postgresql.conf</code> oleh DBA.</p>
<h4>Keterkaitan</h4><p>Menjadi alat verifikasi objektif untuk optimasi CTE Bab 4 dan indeks Bab 15B. Sumber: Winand (Use The Index, Luke — analisis execution plan).</p>
<h4>Kesalahan umum</h4><p>Hanya menebak penyebab kueri lambat dari jumlah baris kode SQL tanpa pernah memeriksa rencana eksekusi aktual.</p>
</details>
<details>
<summary><h3>B. Indeks B-Tree, Composite Index, dan Covering Index untuk BI</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Merancang indeks selektif yang mengikuti pola filter tanggal dan dimensi dashboard guna meminimalkan I/O.</p>
<h4>Poin bahasan</h4><ul><li>Aturan urutan kolom pada composite index: kolom kesamaan (<code>=</code>) lebih dahulu, lalu kolom rentang (<code>BETWEEN</code>, <code>>=</code>).</li><li>Konsep covering index (<code>INCLUDE (...)</code>) untuk memicu <code>Index Only Scan</code> pada kueri agregasi kecil.</li><li>Partial index (<code>WHERE status = 'PAID'</code>) guna mengecilkan ukuran indeks pada tabel transaksi besar.</li><li>Trade-off ukuran indeks di disk dan tambahan beban saat proses tulis.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Covering Index adalah indeks yang turut menyimpan kolom non-kunci tambahan sehingga seluruh kebutuhan kueri terpenuhi langsung dari indeks tanpa mengakses halaman tabel utama.</p>
<h4>Rumus &amp; prosedur</h4><p>1. Kumpulkan 5 pola <code>WHERE</code> paling sering muncul di dashboard. 2. Urutkan kolom indeks berdasarkan pola kesamaan diikuti rentang tanggal. 3. Uji apakah query planner memakai indeks baru melalui <code>EXPLAIN ANALYZE</code>. 4. Evaluasi ukuran indeks dan hapus indeks yang tidak pernah dipakai.</p>
<h4>Contoh &amp; latihan</h4><p>Dashboard selalu memfilter <code>cabang_id = X AND tx_date BETWEEN A AND B</code>. Composite index <code>(cabang_id, tx_date)</code> jauh lebih selektif daripada urutan terbalik. Latihan: rancang DDL indeks covering untuk kueri ringkasan omzet harian.</p>
<h4>Batas Cakupan</h4><p>Indeks teks penuh (GIN) atau geospasial (GiST) tidak dibahas mendalam di luar kebutuhan BI tabular.</p>
<h4>Keterkaitan</h4><p>Melengkapi praktik filter berparameter dari Bab 13. Sumber: Winand (Use The Index, Luke — composite &amp; covering index).</p>
<h4>Kesalahan umum</h4><p>Membuat indeks terpisah pada setiap kolom tunggal tanpa memahami urutan kombinasi predikat kueri.</p>
</details>
<details>
<summary><h3>C. Menulis Predikat SARGable agar Indeks Tetap Terpakai</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghindari pembungkusan kolom terindeks di dalam fungsi yang memaksa basis data melakukan pemindaian penuh tabel.</p>
<h4>Poin bahasan</h4><ul><li>Antipattern non-SARGable: <code>WHERE EXTRACT(YEAR FROM tx_date) = 2026</code> atau <code>WHERE DATE(created_at) = '2026-12-01'</code>.</li><li>Bentuk SARGable setara: <code>WHERE tx_date >= '2026-01-01' AND tx_date < '2027-01-01'</code>.</li><li>Bahaya konversi tipe data implisit (misal membandingkan kolom VARCHAR berisi angka dengan integer literal).</li><li>Penggunaan operator <code>>=</code> dan <code><</code> agar aman terhadap komponen jam/menit/detik pada timestamp.</li></ul>
<h4>Definisi &amp; notasi</h4><p>SARGable (Search Argument Able) adalah kondisi filter SQL yang ditulis sedemikian rupa sehingga mesin basis data dapat langsung melakukan pencarian rentang di indeks.</p>
<h4>Rumus &amp; prosedur</h4><p>1. Pindai klausa <code>WHERE</code> dan <code>JOIN</code> untuk menemukan fungsi yang membungkus kolom tabel. 2. Pindahkan transformasi ke sisi konstanta kanan atau ubah menjadi rentang setengah terbuka <code>[awal, akhir)</code>. 3. Verifikasi perubahan dari <code>Seq Scan</code> ke <code>Index Scan</code>.</p>
<h4>Contoh &amp; latihan</h4><p>Mengubah <code>WHERE DATE(created_at) = '2026-12-19'</code> menjadi rentang <code>>= '2026-12-19 00:00:00' AND < '2026-12-20 00:00:00'</code> memangkas waktu kueri dari 4,2 detik menjadi 18 ms. Latihan: perbaiki lima predikat non-SARGable menjadi bentuk SARGable.</p>
<h4>Batas Cakupan</h4><p>Pada gudang data kolumnar tanpa indeks B-tree, prinsip serupa tetap penting untuk partition pruning.</p>
<h4>Keterkaitan</h4><p>Langsung berkaitan dengan teknik partition pruning gudang data di Bab 16. Sumber: Winand (Use The Index, Luke — predikat SARGable pada B-tree).</p>
<h4>Kesalahan umum</h4><p>Memakai <code>BETWEEN '2026-12-01' AND '2026-12-31'</code> pada kolom <code>TIMESTAMP</code>, yang secara tidak sengaja melewatkan seluruh transaksi tanggal 31 Desember di atas pukul 00:00.</p>
</details>
<details>
<summary><h3>D. Optimasi Strategi Join dan Pengurangan Data Sebelum Join</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mempercepat kueri BI multi-tabel dengan memahami cara kerja Nested Loop, Hash Join, dan Merge Join.</p>
<h4>Poin bahasan</h4><ul><li>Kapan Hash Join efisien (menggabungkan dua himpunan besar tanpa urutan) dan kapan membutuhkan memori <code>work_mem</code> besar.</li><li>Pola filter-and-aggregate-early: menyaring tabel fakta ke rentang tanggal yang relevan sebelum melakukan join.</li><li>Mengganti <code>DISTINCT</code> mahal dengan <code>EXISTS</code> atau <code>SEMI JOIN</code> ketika hanya menguji keberadaan pasangan.</li><li>Penanganan data skew pada satu kunci null atau akun populer yang memperlambat distribusi join.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Semi-Join (<code>EXISTS</code> / <code>IN</code>) adalah operasi penggabungan yang hanya mempertahankan baris sisi kiri yang memiliki setidaknya satu kecocokan di sisi kanan tanpa menggandakan baris.</p>
<h4>Rumus &amp; prosedur</h4><p>1. Saring setiap tabel sebesar mungkin di CTE awal. 2. Pastikan tipe data kunci join identik pada kedua tabel. 3. Gunakan <code>EXISTS</code> bila tidak membutuhkan kolom dari tabel kanan. 4. Periksa apakah Hash Join mengalami spill ke disk.</p>
<h4>Contoh &amp; latihan</h4><p>Menghitung pelanggan yang pernah melakukan klaim dengan <code>INNER JOIN</code> lalu <code>DISTINCT</code> memindai jutaan baris; versi <code>EXISTS</code> berhenti tepat saat kecocokan pertama ditemukan. Latihan: refaktor dua kueri BI agar mengagregasi fakta sebelum join ke dimensi besar.</p>
<h4>Batas Cakupan</h4><p>Tidak membahas distribusi shuffle jaringan antar node pada klaster Spark atau Presto.</p>
<h4>Keterkaitan</h4><p>Memperkuat desain pipeline CTE linear dari Bab 4. Sumber: Winand (Use The Index, Luke — join strategies &amp; semi-join).</p>
<h4>Kesalahan umum</h4><p>Menggabungkan lima tabel besar secara penuh baru memfilter <code>WHERE tahun = 2026</code> di baris paling akhir.</p>
</details>
<details>
<summary><h3>E. Menekan Biaya Pengurutan dan Window Function Ganda</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengatur urutan operasi <code>OVER()</code> agar mesin basis data tidak melakukan pengurutan berulang kali pada dataset yang sama.</p>
<h4>Poin bahasan</h4><ul><li>Menyelaraskan <code>ORDER BY</code> pada beberapa window function agar satu tahap sort dapat dipakai bersama.</li><li>Menempatkan fungsi jendela yang memiliki definisi partisi sama berdekatan di dalam rencana eksekusi.</li><li>Memantau munculnya <code>Sort Method: external merge Disk</code> pada <code>EXPLAIN ANALYZE</code>.</li><li>Menghindari pemanggilan <code>ORDER BY</code> yang tidak perlu pada subquery atau CTE perantara.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Sort Spill adalah kondisi ketika ruang memori kerja tidak cukup menampung pengurutan data sehingga mesin harus menulis file sementara ke disk.</p>
<h4>Rumus &amp; prosedur</h4><p>1. Kelompokkan semua window function yang berbagi partisi dan urutan identik. 2. Buang <code>ORDER BY</code> di dalam CTE yang tidak diperlukan untuk semantik <code>LIMIT</code> atau window. 3. Saring kolom yang tidak dipakai sejak awal agar ukuran baris yang diurutkan tetap ramping.</p>
<h4>Contoh &amp; latihan</h4><p>Kueri analitik dengan 4 window function berbeda memicu 4 tahap sort eksternal ke disk. Menyeragamkan dua partisi yang hampir identik memangkas durasi hingga 45%. Latihan: audit satu kueri dengan banyak <code>OVER()</code> dan hitung jumlah node <code>Sort</code> pada rencana eksekusinya.</p>
<h4>Batas Cakupan</h4><p>Tidak mengulas konfigurasi tuning <code>work_mem</code> tingkat sesi DBA.</p>
<h4>Keterkaitan</h4><p>Menutup bahasan optimasi PostgreSQL sebelum beralih ke optimasi gudang data awan di Bab 16. Sumber: Winand (Use The Index, Luke — biaya pengurutan).</p>
<h4>Kesalahan umum</h4><p>Menambahkan <code>ORDER BY</code> di akhir setiap CTE dengan keyakinan hal tersebut menjaga urutan akhir hasil kueri.</p>
</details>
</details>
<details>
<summary><h2>Bab 16: Pola SQL untuk Gudang Data: Partisi, Clustering, dan Biaya Kueri</h2></summary>
<p><strong>Catatan:</strong> Menyesuaikan teknik penulisan SQL analitik pada gudang data kolumnar modern seperti BigQuery dan Snowflake agar hemat biaya pemindaian serta cepat.</p>
<details>
<summary><h3>A. Pemindaian Kolumnar: Mengapa SELECT * Mahal di Cloud DW</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memahami model penyimpanan berorientasi kolom dan menghitung penghematan biaya pemindaian dengan memilih kolom eksplisit.</p>
<h4>Poin bahasan</h4><ul><li>Perbedaan model bayar per volume byte terpindai (BigQuery on-demand) versus compute credit (Snowflake).</li><li>Mengapa <code>SELECT * LIMIT 10</code> tetap memindai seluruh kolom tabel pada penyimpanan kolumnar.</li><li>Memanfaatkan pratinjau tabel gratis atau estimasi byte (dry-run) sebelum menjalankan kueri.</li><li>Dampak ukuran kolom string panjang (JSON log/payload) terhadap tagihan BI bulanan.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Column Pruning adalah kemampuan mesin kolumnar untuk hanya membaca file atau segmen kolom yang benar-benar dirujuk dalam kueri SQL.</p>
<h4>Rumus &amp; prosedur</h4><p>1. Hapus <code>SELECT *</code> dari seluruh kueri produksi dashboard maupun CTE eksplorasi. 2. Gunakan fitur dry-run estimator untuk memeriksa gigabyte yang akan dipindai. 3. Hindari menarik kolom deskripsi panjang bila hanya dibutuhkan dalam popup drill-through.</p>
<h4>Contoh &amp; latihan</h4><p>Tabel fakta 200 GB berisi 60 kolom (asumsi 56 kolom rata-rata 3,36 GB/kolom = 188 GB dan 4 kolom numerik 3 GB/kolom = 12 GB); memilih 4 kolom numerik memangkas baca sebesar (200 - 12)/200 = 94%. Jika dipanggil 500 kali/hari, volume turun dari 100 TB/hari menjadi 6 TB/hari. Latihan: hitung penghematan bulanan pada tarif per TB wilayah cloud Anda.</p>
<h4>Batas Cakupan</h4><p>Arsitektur internal Snowflake/BigQuery dan tata kelola tagihan cloud dibahas pada Buku 15.</p>
<h4>Keterkaitan</h4><p>Menyambung langsung ke pemilihan kolom eksplisit dari Bab 1. Sumber: BigQuery Docs (Introduction to partitioned tables &amp; penyimpanan kolumnar).</p>
<h4>Kesalahan umum</h4><p>Memakai <code>SELECT *</code> pada subquery awal lalu memilih hanya tiga kolom di luar karena tidak selalu mengeliminasi beban baca saat logika rumit.</p>
</details>
<details>
<summary><h3>B. Partition Pruning dengan Filter Tanggal Eksplisit</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memastikan kueri hanya membaca partisi tanggal yang dibutuhkan dan tidak memicu pemindaian seluruh riwayat bertahun-tahun.</p>
<h4>Poin bahasan</h4><ul><li>Penerapan syarat <code>WHERE event_date BETWEEN '2026-11-01' AND '2026-12-01'</code> langsung pada kolom partisi.</li><li>Berbeda dari indeks B-tree pada Bab 15C, partisi kolumnar bekerja pada level segmen file: syarat rentang langsung di atas kolom partisi memungkinkan mesin melewati segmen sebelum komputasi dimulai.</li><li>Penggunaan pengaturan <code>require_partition_filter</code> sebagai pagar pengaman biaya di tabel fakta besar.</li><li>Pencegahan pemindaian penuh saat bergabung memakai kolom tanggal dinamis dari subquery.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Partition Pruning adalah pengabaian seluruh segmen partisi penyimpanan yang secara matematis tidak mungkin memenuhi syarat filter tanggal kueri.</p>
<h4>Rumus &amp; prosedur</h4><p>1. Periksa kolom mana yang menjadi kunci partisi tabel. 2. Tuliskan filter rentang langsung tanpa fungsi pembungkus pada kolom partisi. 3. Bandingkan byte terpindai sebelum dan sesudah penerapan filter statis.</p>
<h4>Contoh &amp; latihan</h4><p>Filter 30 hari terakhir pada tabel partisi harian hanya membaca 30 dari 1.095 partisi (penghematan 97%). Latihan: ubah kueri filter bulan berjalan yang membungkus kolom partisi menjadi rentang eksplisit.</p>
<h4>Batas Cakupan</h4><p>Strategi penentuan partisi fisik saat membangun pipeline ETL dibahas pada Buku 15.</p>
<h4>Keterkaitan</h4><p>Sejalan dengan prinsip predikat SARGable pada Bab 15C. Sumber: BigQuery Docs (Introduction to partitioned tables — partition pruning).</p>
<h4>Kesalahan umum</h4><p>Memakai fungsi <code>DATE_DIFF(CURRENT_DATE(), event_date, DAY) <= 30</code> yang memaksa pemindaian seluruh partisi tabel.</p>
</details>
<details>
<summary><h3>C. Memanfaatkan Clustering Key untuk Filter Dimensi Selektif</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menekan volume pemindaian lebih lanjut di dalam satu partisi menggunakan urutan filter yang selaras dengan clustering key.</p>
<h4>Poin bahasan</h4><ul><li>Cara kerja blok penyimpanan terurut (micro-partition/clustering) pada BigQuery dan Snowflake.</li><li>Hubungan antara urutan kolom <code>CLUSTER BY</code> dan efektivitas penyaringan <code>merchant_id</code> atau <code>region</code>.</li><li>Kapan clustering jauh lebih hemat dibanding membuat ratusan tabel cabang terpisah.</li><li>Memantau metrik rasio blok terpindai pada riwayat eksekusi kueri.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Clustering Key adalah daftar kolom penentu pengurutan blok data di dalam partisi sehingga mesin dapat melompati blok yang tidak memuat nilai filter target.</p>
<h4>Rumus &amp; prosedur</h4><p>1. Periksa definisi clustering tabel target. 2. Sertakan kolom clustering terdepan pada klausa <code>WHERE</code> dashboard ketika tersedia. 3. Hindari penggunaan wildcard di depan teks (<code>LIKE '%abc'</code>) pada kolom cluster.</p>
<h4>Contoh &amp; latihan</h4><p>Tabel log pembayaran harian dipartisi per <code>tx_date</code> dan di-cluster berdasarkan <code>merchant_id, status</code>. Kueri satu merchant tertentu hanya membaca sebagian kecil blok harian. Latihan: susun kueri pelaporan merchant yang mengoptimalkan urutan filter.</p>
<h4>Batas Cakupan</h4><p>Tidak membahas biaya pemeliharaan otomatis reclustering di belakang layar.</p>
<h4>Keterkaitan</h4><p>Melengkapi desain composite index PostgreSQL pada Bab 15B. Sumber: BigQuery Docs (Introduction to clustered tables — pengurutan blok).</p>
<h4>Kesalahan umum</h4><p>Memasukkan terlalu banyak fungsi transformasi pada kolom clustering di klausa <code>WHERE</code> sehingga pruning blok gagal bekerja.</p>
</details>
<details>
<summary><h3>D. Pre-Aggregated Rollup Tables dan Kontrol Kesegaran</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membangun tabel ringkasan harian/bulanan terpisah untuk memangkas biaya BI sekaligus tetap mendukung penelusuran detail.</p>
<h4>Poin bahasan</h4><ul><li>Arsitektur dua lapis: tabel fakta mentah (untuk drill-through terbatas) dan tabel ringkasan harian (untuk grafik utama).</li><li>Penggunaan pembaruan inkremental (<code>DELETE + INSERT</code> atau <code>MERGE</code> untuk 7 hari terakhir) guna menangani data terlambat.</li><li>Penamaan tabel ringkasan berdasarkan grain (<code>agg_sales_daily_branch</code>).</li><li>Verifikasi otomatis kesesuaian total antara tabel fakta mentah dan tabel ringkasan.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Incremental Summary Table adalah tabel fisik teragregasi yang hanya memperbarui rentang partisi terbaru tanpa menghitung ulang seluruh sejarah bertahun-tahun.</p>
<h4>Rumus &amp; prosedur</h4><p>1. Tetapkan grain paling bermanfaat bagi mayoritas kartu dashboard. 2. Jalankan kueri pembaruan inkremental mencakup jendela koreksi data terlambat. 3. Arahkan kueri visual utama ke tabel ringkasan. 4. Jalankan uji paritas mingguan.</p>
<h4>Contoh &amp; latihan</h4><p>Dashboard eksekutif yang dibuka 300 manajer tiap pagi diarahkan ke tabel ringkasan 50 MB alih-alih tabel log 5 TB. Latihan: tulis kueri <code>MERGE</code> inkremental 7 hari terakhir untuk tabel ringkasan harian.</p>
<h4>Batas Cakupan</h4><p>Penjadwalan pipeline DBT atau Airflow tidak dibahas mendetail di sini.</p>
<h4>Keterkaitan</h4><p>Menjadi padanan cloud dari materialized view pada Bab 14B. Sumber: BigQuery Docs (Introduction to partitioned tables — ringkasan inkremental).</p>
<h4>Kesalahan umum</h4><p>Hanya memuat <code>H-1</code> secara append-only tanpa memproses ulang transaksi yang datang terlambat atau mengalami refund.</p>
</details>
<details>
<summary><h3>E. Audit Kueri Boros dan Pagar Pengaman Biaya BI</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menggunakan metadata riwayat kueri untuk menemukan dashboard terboros dan menerapkan batas pemindaian yang sehat.</p>
<h4>Poin bahasan</h4><ul><li>Menganalisis tabel sistem seperti <code>INFORMATION_SCHEMA.JOBS</code> di BigQuery untuk melihat kueri teratas berdasarkan byte terpindai.</li><li>Mengidentifikasi pola refresh otomatis tiap menit yang membakar kuota tanpa nilai bisnis nyata.</li><li>Pengaturan <code>maximum_bytes_billed</code> pada koneksi BI agar kesalahan filter tidak memicu lonjakan tagihan.</li><li>Menghitung ROI refaktor kueri dari penurunan konsumsi byte harian.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Query Cost Guardrail adalah batas tegas byte terpindai atau waktu eksekusi pada koneksi BI guna mencegah kueri tanpa filter menguras anggaran komputasi.</p>
<h4>Rumus &amp; prosedur</h4><p>1. Tarik daftar 10 kueri BI dengan total byte tertinggi dalam 30 hari terakhir. 2. Kelompokkan berdasarkan label dashboard atau akun layanan. 3. Periksa jadwal refresh dan keberadaan filter partisi. 4. Pasang batas maksimum byte pada profil koneksi laporan.</p>
<h4>Contoh &amp; latihan</h4><p>Satu grafik kecil yang tidak memiliki filter tanggal ternyata menyumbang 40% tagihan gudang data bulanan. Latihan: tulis kueri audit terhadap <code>INFORMATION_SCHEMA.JOBS</code> untuk meranking 10 kueri terboros.</p>
<h4>Batas Cakupan</h4><p>Tidak membahas negosiasi harga kontrak cloud atau manajemen komitmen slot reservation.</p>
<h4>Keterkaitan</h4><p>Menutup aspek rekayasa performa sebelum masuk ke dua studi kasus industri Indonesia di Bab 17–18. Sumber: BigQuery Docs (Introduction to partitioned tables &amp; kontrol pemindaian byte).</p>
<h4>Kesalahan umum</h4><p>Menyalahkan pengguna akhir atas tagihan tinggi tanpa memasang pagar pengaman batas byte maupun filter partisi wajib.</p>
</details>
</details>
<details>
<summary><h2>Bab 17: Studi Kasus Industri: SQL untuk BI Perbankan Indonesia</h2></summary>
<p><strong>Catatan:</strong> Menerapkan seluruh teknik SQL BI—agregasi bersyarat, running total, kohort, dan optimasi—untuk metrik perbankan seperti NPL, CASA, LDR, dan saldo berjalan rekening.</p>
<details>
<summary><h3>A. Klasifikasi Kolektibilitas dan Rasio NPL Berbasis SQL</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghitung rasio kredit bermasalah (Non-Performing Loan) sesuai lima golongan kolektibilitas berdasarkan hari tunggakan.</p>
<h4>Poin bahasan</h4><ul><li>Pemetaan hari tunggakan (DPD) ke Golongan 1 (Lancar) hingga Golongan 5 (Macet).</li><li>Rumus NPL bruto: total baki debet Golongan 3–5 dibagi total baki debet portofolio kredit.</li><li>Pemecahan rasio NPL menurut segmen kredit (mikro, KPR, korporasi) dan wilayah kanwil dalam satu kueri.</li><li>Pencegahan pencampuran saldo kredit lunas (<code>os_balance = 0</code>) dalam penyebut hitungan jumlah debitur aktif.</li></ul>
<h4>Definisi &amp; notasi</h4><p>NPL (Non-Performing Loan) Gross adalah proporsi baki debet kredit bermasalah (kolektibilitas kurang lancar, diragukan, dan macet) terhadap total baki debet kredit yang disalurkan.</p>
<h4>Rumus &amp; prosedur</h4><p>1. Ambil snapshot posisi akhir bulan yang telah dideduplikasi per nomor rekening pinjaman. 2. Petakan DPD ke golongan 1–5 menggunakan <code>CASE WHEN</code>. 3. Hitung <code>SUM(baki_debet) FILTER (WHERE kol >= 3) / NULLIF(SUM(baki_debet), 0)</code>. 4. Bandingkan tren MoM dan YoY.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh terhitung portofolio Rp1.000 miliar: Kol 1 Rp910 miliar, Kol 2 Rp60 miliar, Kol 3 Rp15 miliar, Kol 4 Rp10 miliar, Kol 5 Rp5 miliar -> NPL Gross = (15 + 10 + 5) / 1.000 = 3,0%. Latihan: tulis kueri ringkasan portofolio per kolektibilitas dan wilayah lengkap dengan delta MoM.</p>
<h4>Batas Cakupan</h4><p>Tidak mengulas perhitungan CKPN/PSAK 71 probabilitas gagal bayar (PD/LGD/EAD) secara statistik.</p>
<h4>Keterkaitan</h4><p>Menerapkan conditional aggregation Bab 2 dan rasio tertimbang Bab 2B. Sumber: OJK POJK No. 40/POJK.03/2019 (Penilaian Kualitas Aset Bank Umum — kolektibilitas 1–5).</p>
<h4>Kesalahan umum</h4><p>Menghitung NPL dari jumlah rekening bermasalah dibagi total rekening, bukan berdasarkan nilai nominal baki debet.</p>
</details>
<details>
<summary><h3>B. Rasio CASA, Dana Pihak Ketiga, dan LDR</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membangun kartu KPI likuiditas dan pendanaan murah perbankan dari tabel snapshot rekening simpanan dan pinjaman.</p>
<h4>Poin bahasan</h4><ul><li>Rumus <code>CASA Ratio = (Giro + Tabungan) / (Giro + Tabungan + Deposito)</code>.</li><li>Penggabungan posisi akhir DPK dan kredit secara aman di grain <code>(tanggal_laporan, kode_cabang)</code>.</li><li>Perhitungan <code>LDR = Total Kredit / NULLIF(Total DPK, 0)</code> dengan status ambang RAG.</li><li>Perbedaan bisnis antara saldo akhir bulan (<code>end-of-month</code>) dan rata-rata saldo harian (<code>average balance</code>).</li></ul>
<h4>Definisi &amp; notasi</h4><p>CASA (Current Account Saving Account) mencerminkan porsi dana pihak ketiga berbiaya bunga rendah dibanding total dana simpanan bank.</p>
<h4>Rumus &amp; prosedur</h4><p>1. Agregasikan saldo simpanan per <code>(tgl, cabang)</code> menggunakan filter produk Giro, Tabungan, dan Deposito. 2. Agregasikan saldo kredit pada grain sama di CTE terpisah. 3. Gabungkan kedua CTE dengan <code>FULL OUTER JOIN</code>. 4. Hitung rasio CASA dan LDR serta klasifikasi status RAG.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh terhitung cabang: Giro Rp200 miliar, Tabungan Rp400 miliar, Deposito Rp400 miliar (Total DPK Rp1.000 miliar), Kredit Rp820 miliar -> CASA = 600 / 1.000 = 60,0% dan LDR = 820 / 1.000 = 82,0%. Latihan: tulis kueri deteksi cabang dengan CASA < 55% tiga bulan beruntun.</p>
<h4>Batas Cakupan</h4><p>Aturan rasio likuiditas regulasi makro (GWM/LCR) selengkapnya mengikuti pedoman OJK/BI terkini.</p>
<h4>Keterkaitan</h4><p>Memanfaatkan kontrak grain Bab 1C dan ambang RAG Bab 12C. Sumber: OJK POJK No. 40/POJK.03/2019; Tanimura (2021, Bab 2 — rasio keuangan).</p>
<h4>Kesalahan umum</h4><p>Menjumlahkan saldo harian 30 hari langsung sebagai total DPK bulanan alih-alih membaginya 30 atau mengambil saldo akhir bulan.</p>
</details>
<details>
<summary><h3>C. Matriks Migrasi Kredit (Roll Rate) Antar Kolektibilitas</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Melacak perpindahan status kualitas pinjaman dari bulan lalu ke bulan ini guna mendeteksi pemburukan portofolio lebih awal.</p>
<h4>Poin bahasan</h4><ul><li>Penggunaan <code>LAG(kolektibilitas)</code> atau self-join snapshot <code>t-1</code> ke <code>t</code> per nomor rekening pinjaman.</li><li>Pembentukan matriks perpindahan 5x5 (<code>kol_awal -> kol_akhir</code>) dari nilai baki debet dan jumlah rekening.</li><li>Menghitung persentase roll rate (misal berapa persen Lancar turun menjadi DPK/Golongan 2).</li><li>Penanganan rekening baru (pencairan bulan berjalan) dan rekening lunas di bulan berjalan.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Roll Rate Migration Matrix adalah tabel transisi yang menunjukkan proporsi portofolio kredit yang bertahan, membaik, atau memburuk golongan kolektibilitasnya antar dua periode.</p>
<h4>Rumus &amp; prosedur</h4><p>1. Siapkan snapshot bulan lalu dan bulan ini pada kunci <code>loan_account_id</code>. 2. Gabungkan dengan <code>FULL OUTER JOIN</code>. 3. Beri label <code>'Lunas'</code> bila hanya ada di bulan lalu dan <code>'Baru'</code> bila hanya ada di bulan ini. 4. Agregasikan baki debet per pasangan <code>(kol_prev, kol_curr)</code>.</p>
<h4>Contoh &amp; latihan</h4><p>Tim risiko kredit melihat lonjakan roll rate dari Golongan 1 ke Golongan 2 sebesar 1,8% poin pada segmen otomotif. Latihan: bangun kueri matriks migrasi 5x5 dalam format panjang dan persentase baris.</p>
<h4>Batas Cakupan</h4><p>Tidak membahas pemodelan rantai Markov multi-tahun untuk proyeksi kerugian kredit.</p>
<h4>Keterkaitan</h4><p>Menerapkan teknik <code>FULL OUTER JOIN</code> Bab 4 dan rasio proporsi Bab 6. Sumber: OJK POJK No. 40/POJK.03/2019; BigQuery Docs (Window function calls — LAG).</p>
<h4>Kesalahan umum</h4><p>Mengabaikan rekening yang lunas di bulan berjalan sehingga total baki debet awal tidak cocok dengan posisi penutupan bulan lalu.</p>
</details>
<details>
<summary><h3>D. Saldo Berjalan Rekening dan Deteksi Transaksi Mencurigakan Dasar</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menyusun mutasi rekening koran dengan saldo berjalan sekaligus menandai lonjakan nilai atau frekuensi transaksi tak wajar.</p>
<h4>Poin bahasan</h4><ul><li>Running total mutasi kredit dan debit yang diurutkan secara deterministik per <code>(account_id, posting_ts, tx_id)</code>.</li><li>Pengukuran lonjakan terhadap rata-rata 30 hari sebelumnya menggunakan <code>RANGE</code> atau <code>ROWS</code> yang tidak menyertakan baris aktif.</li><li>Penandaan aturan sederhana seperti transfer berulang bernilai mendekati batas pelaporan (structuring).</li><li>Penyajian kolom bukti transaksi untuk investigasi analis kepatuhan.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Baseline Rolling Window (<code>PRECEDING</code> tanpa <code>CURRENT ROW</code>) adalah jendela referensi historis yang mengecualikan transaksi saat ini agar lonjakan tersebut tidak ikut menggelembungkan rata-ratanya sendiri.</p>
<h4>Rumus &amp; prosedur</h4><p>1. Susun running total saldo dengan saldo awal bulan. 2. Hitung rata-rata dan standar deviasi nominal transaksi dalam jendela <code>20 PRECEDING AND 1 PRECEDING</code>. 3. Tandai transaksi yang melebihi <code>5x</code> rata-rata historis maupun ambang nominal tetap.</p>
<h4>Contoh &amp; latihan</h4><p>Rekening dengan riwayat transaksi rata-rata Rp2 juta tiba-tiba mencatat tiga transfer Rp95 juta dalam dua jam. Latihan: tulis kueri pendeteksi lonjakan mutasi dan frekuensi 24 jam terakhir.</p>
<h4>Batas Cakupan</h4><p>Sistem AML/fraud detection real-time berbasis machine learning berada di luar ruang lingkup kueri BI ini.</p>
<h4>Keterkaitan</h4><p>Memanfaatkan frame window akurat dari Bab 8 dan deteksi jarak antar transaksi Bab 9. Sumber: BigQuery Docs (Window function calls — rolling frame); Tanimura (2021, Bab 3).</p>
<h4>Kesalahan umum</h4><p>Menyertakan baris saat ini ke dalam perhitungan rata-rata pembanding sehingga transaksi ekstrem tampak lebih normal.</p>
</details>
<details>
<summary><h3>E. Drill-Down Performa Cabang dan Rekonsiliasi Harian</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Merancang paket kueri BI perbankan lengkap dari scorecard nasional hingga daftar rekening penunggak untuk rapat operasional cabang.</p>
<h4>Poin bahasan</h4><ul><li>Hierarki pelaporan: Nasional -> Kantor Wilayah -> Area -> Cabang -> Account Officer.</li><li>Rekonsiliasi harian total mutasi transaksi terhadap jurnal buku besar (selisih wajib Rp0).</li><li>Parameter tanggal efektif (<code>as_of_date</code>) yang konsisten di semua level drill-down.</li><li>Penerapan kolom mask pada nomor rekening dan NIK untuk melindungi privasi nasabah pada layar tampilan.</li></ul>
<h4>Definisi &amp; notasi</h4><p>End-of-Day Reconciliation Query adalah kueri pembanding antara agregasi transaksi operasional harian dan posisi jurnal penutupan buku besar.</p>
<h4>Rumus &amp; prosedur</h4><p>1. Bangun scorecard wilayah berbasis <code>ROLLUP</code>. 2. Sediakan kueri drill-down per <code>kode_cabang</code> untuk top 20 penunggak terbesar. 3. Jalankan kueri audit selisih antara tabel transaksi dan jurnal setiap pagi sebelum dashboard dibuka.</p>
<h4>Contoh &amp; latihan</h4><p>Kepala cabang membuka dashboard pukul 08:00 WIB, memastikan status rekonsiliasi <code>'SEIMBANG'</code>, lalu menelusuri 10 debitur prioritas penagihan. Latihan: rancang pasangan kueri ringkasan wilayah dan drill-through daftar rekening termasking.</p>
<h4>Batas Cakupan</h4><p>Tata kelola kerahasiaan data nasabah dan regulasi PDP dibahas secara menyeluruh di Buku 28.</p>
<h4>Keterkaitan</h4><p>Mengintegrasikan seluruh pola Bab 3, Bab 12, Bab 13, dan Bab 14. Sumber: OJK POJK No. 40/POJK.03/2019; PostgreSQL Docs (7.2.4 ROLLUP).</p>
<h4>Kesalahan umum</h4><p>Menampilkan nomor KTP atau nomor rekening penuh pada kueri drill-through yang dapat diekspor bebas ke Excel.</p>
</details>
</details>
<details>
<summary><h2>Bab 18: Studi Kasus Industri: SQL untuk BI Telekomunikasi Indonesia</h2></summary>
<p><strong>Catatan:</strong> Mengaplikasikan teknik SQL BI untuk bisnis langganan dan prabayar skala puluhan juta pelanggan seperti ARPU, churn bulanan, analisis paket data, serta pemantauan trafik jaringan.</p>
<details>
<summary><h3>A. Perhitungan ARPU, ARPPU, dan Pendapatan per Segmen</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghitung pendapatan rata-rata per pelanggan secara konsisten pada model bisnis prabayar dan pascabayar.</p>
<h4>Poin bahasan</h4><ul><li>Definisi penyebut ARPU: rata-rata pelanggan aktif awal dan akhir bulan (<code>(start_subs + end_subs)/2</code>).</li><li>Pemisahan <code>ARPU</code> (seluruh pelanggan aktif) melawan <code>ARPPU</code> (hanya pelanggan yang membayar di bulan tersebut).</li><li>Pecahan komponen pendapatan: paket data, suara/SMS, dan layanan digital bernilai tambah.</li><li>Pencegahan pencampuran pelanggan IoT/M2M ber-ARPU kecil dengan pelanggan ritel konsumen.</li></ul>
<h4>Definisi &amp; notasi</h4><p>ARPU (Average Revenue Per User) adalah total pendapatan layanan dalam satu periode dibagi rata-rata jumlah pelanggan aktif pada periode yang sama.</p>
<h4>Rumus &amp; prosedur</h4><p>1. Agregasikan pendapatan bersih per <code>(bulan, segmen, jenis_layanan)</code>. 2. Ambil jumlah pelanggan aktif di awal dan akhir bulan dari tabel status subscriber. 3. Hitung <code>ARPU = total_rev / NULLIF((start_subs + end_subs) / 2.0, 0)</code>. 4. Bandingkan tren lintas regional.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh terhitung regional: pendapatan bersih Rp120 miliar, pelanggan aktif awal bulan 1,9 juta dan akhir bulan 2,1 juta (rata-rata 2,0 juta), pelanggan berbayar 1,6 juta -> ARPU = Rp120 miliar / 2,0 juta = Rp60.000 dan ARPPU = Rp120 miliar / 1,6 juta = Rp75.000. Latihan: tulis kueri tren ARPU dan ARPPU per provinsi 6 bulan terakhir.</p>
<h4>Batas Cakupan</h4><p>Tidak membahas penetapan tarif interkoneksi antar operator.</p>
<h4>Keterkaitan</h4><p>Menerapkan rasio gabungan Bab 2 dan pembandingan periode Bab 9. Sumber: Tanimura (2021, Bab 2 &amp; Bab 4 — ARPU dan pendapatan per pelanggan).</p>
<h4>Kesalahan umum</h4><p>Menghitung ARPU dengan membagi pendapatan bulan penuh hanya oleh pelanggan aktif yang tercatat pada hari terakhir bulan saja.</p>
</details>
<details>
<summary><h3>B. Analisis Churn Prabayar Berbasis Jendela Ketidakaktifan</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengukur tingkat perpindahan pelanggan pada produk prabayar yang tidak memiliki tanggal pembatalan kontrak resmi.</p>
<h4>Poin bahasan</h4><ul><li>Definisi aturan bisnis <code>RGU-30</code> atau <code>RGU-90</code> (Revenue Generating User tanpa aktivitas berbayar selama 30/90 hari).</li><li>Perbedaan churn sukarela, churn tak disengaja (masa tenggang habis), dan pelanggan multi-SIM.</li><li>Rumus churn bulanan: jumlah churned subscriber dibagi rata-rata subscriber aktif bulan tersebut.</li><li>Penggunaan <code>LEAD</code> atau <code>date_spine</code> untuk mendeteksi bulan tepat pelanggan keluar lalu kembali (win-back).</li></ul>
<h4>Definisi &amp; notasi</h4><p>Implicit Prepaid Churn adalah status pelanggan prabayar yang dinyatakan berhenti ketika melewati batas maksimum hari tanpa transaksi berbayar (misal 90 hari berturut-turut).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Catat tanggal transaksi berbayar terakhir tiap MSISDN (nomor terenkripsi/hash). 2. Bentuk status aktif/churn per akhir bulan. 3. Hitung jumlah subscriber berpindah dari Aktif (<code>t-1</code>) menjadi Churn (<code>t</code>). 4. Laporkan rasio churn beserta volume win-back.</p>
<h4>Contoh &amp; latihan</h4><p>Lonjakan churn prabayar sebesar 0,9% terjadi tepat setelah penyesuaian harga paket 10 GB. Latihan: susun kueri klasifikasi subscriber bulanan menjadi <code>'Aktif'</code>, <code>'Baru'</code>, <code>'Churn'</code>, dan <code>'Win-Back'</code>.</p>
<h4>Batas Cakupan</h4><p>Model prediksi skor churn machine learning per individu dibahas di rumpun Sains Data.</p>
<h4>Keterkaitan</h4><p>Memanfaatkan konsep inter-purchase time Bab 9 dan kohort retensi Bab 10. Sumber: Tanimura (2021, Bab 4: Cohort &amp; Churn Analysis).</p>
<h4>Kesalahan umum</h4><p>Menyamakan satu hari tanpa penggunaan data dengan status churn pada pelanggan prabayar musiman.</p>
</details>
<details>
<summary><h3>C. Kohort Akuisisi Kartu Perdana dan Retensi Pembelian Paket</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengevaluasi kualitas saluran distribusi gerai dan agen digital berdasarkan ketahanan pembelian ulang paket data.</p>
<h4>Poin bahasan</h4><ul><li>Pengelompokan kohort menurut bulan aktivasi pertama dan jenis outlet akuisisi.</li><li>Pelacakan persentase pelanggan yang membeli ulang paket data pada bulan ke-1, ke-2, hingga ke-6.</li><li>Perbandingan nilai margin bersih kumulatif terhadap subsidi kartu perdana/kuota perdana.</li><li>Isolasi fenomena pelanggan pencari promo sekali pakai (<em>rotational churn</em>).</li></ul>
<h4>Definisi &amp; notasi</h4><p>Rotational Churn adalah pola pembeli yang membuang kartu perdana setelah kuota promosi awal habis lalu membeli kartu baru untuk memperoleh harga diskon.</p>
<h4>Rumus &amp; prosedur</h4><p>1. Kunci atribut bulan aktivasi dan kanal outlet pertama di CTE <code>sub_cohort</code>. 2. Hitung keaktifan isi ulang bulanan per <code>month_index</code>. 3. Tambahkan kumulatif pendapatan bersih untuk melihat waktu balik modal subsidi kartu perdana.</p>
<h4>Contoh &amp; latihan</h4><p>Kanal aplikasi digital mencatat retensi M3 sebesar 62%, jauh di atas program promo kuota murah di kanal agen tertentu (28%). Latihan: tulis kueri matriks retensi M0–M6 dan payback subsidi kartu perdana.</p>
<h4>Batas Cakupan</h4><p>Optimasi skema komisi dealer fisik di luar cakupan buku kueri BI ini.</p>
<h4>Keterkaitan</h4><p>Mengaplikasikan langsung seluruh pola matriks segitiga dan LTV dari Bab 10. Sumber: Tanimura (2021, Bab 4: Cohort Analysis — matriks retensi dan LTV).</p>
<h4>Kesalahan umum</h4><p>Mengukur keberhasilan penjualan hanya dari volume kartu perdana yang aktif di M0 tanpa melacak kelangsungan di M2–M3.</p>
</details>
<details>
<summary><h3>D. Kueri Funnel Aktivasi Paket dan Kegagalan Transaksi USSD/Aplikasi</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mendiagnosis titik kegagalan saat pelanggan memilih hingga membayar paket data melalui kanal digital.</p>
<h4>Poin bahasan</h4><ul><li>Corong aktivasi: lihat katalog -> pilih paket -> konfirmasi saldo/bayar -> paket aktif.</li><li>Pemisahan kegagalan akibat saldo tidak cukup versus gangguan teknis gateway sistem.</li><li>Pengukuran median durasi aktivasi dari konfirmasi bayar hingga kuota masuk.</li><li>Perbandingan performa antar kanal (aplikasi, USSD, dompet digital, minimarket).</li></ul>
<h4>Definisi &amp; notasi</h4><p>Fulfillment Success Rate adalah rasio transaksi pembayaran yang berhasil memicu pengaktifan kuota layanan dalam batas SLA.</p>
<h4>Rumus &amp; prosedur</h4><p>1. Gabungkan log pemilihan paket dengan log status pembayaran memakai kunci <code>order_id</code>. 2. Bangun strict funnel per kanal transaksi. 3. Hitung <code>drop_off_pct</code> serta rincian kode alasan gagal terbanyak. 4. Sajikan latensi P50 dan P95 aktivasi.</p>
<h4>Contoh &amp; latihan</h4><p>Kegagalan aktivasi melonjak menjadi 12% pada jam sibuk pukul 19:00–21:00 akibat timeout API mitra dompet digital. Latihan: tulis kueri perbandingan funnel aktivasi per jam dan kanal pembayaran.</p>
<h4>Batas Cakupan</h4><p>Alerting real-time insiden API ke tim SRE menggunakan Grafana dibahas pada Buku 27.</p>
<h4>Keterkaitan</h4><p>Menerapkan pola strict funnel dan latensi transisi dari Bab 11. Sumber: Tanimura (2021, Bab 6: Funnel Analysis &amp; latensi transisi).</p>
<h4>Kesalahan umum</h4><p>Menggabungkan alasan gagal <code>'Saldo Tidak Cukup'</code> ke dalam metrik kegagalan teknis sistem.</p>
</details>
<details>
<summary><h3>E. Skala Besar BigQuery: Optimasi CDR dan Ringkasan Traffic Regional</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mendesain kueri hemat biaya pada log Call Detail Record (CDR) atau trafik data harian berskala miliaran baris.</p>
<h4>Poin bahasan</h4><ul><li>Wajib filter partisi tanggal harian dan clustering pada <code>(kode_tower, kode_kota)</code>.</li><li>Pemanfaatan <code>APPROX_COUNT_DISTINCT</code> untuk menghitung jumlah pengguna unik per menara BTS secara cepat.</li><li>Agregasi berjenjang ke tabel harian <code>agg_tower_daily</code> untuk mendukung dashboard kapasitas regional.</li><li>Deteksi menara BTS yang mengalami utilisasi P95 mendekati kapasitas maksimum.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Tower Congestion Signal adalah identifikasi menara seluler yang secara konsisten menembus ambang batas beban trafik P95 pada jam sibuk.</p>
<h4>Rumus &amp; prosedur</h4><p>1. Terapkan filter partisi rentang waktu singkat pada tabel log CDR. 2. Ringkas metrik volume GB dan <code>APPROX_COUNT_DISTINCT(sub_hash)</code> per menara dan jam. 3. Simpan ke tabel ringkasan harian. 4. Jalankan kueri deteksi menara prioritas perluasan kapasitas.</p>
<h4>Contoh &amp; latihan</h4><p>Kueri analitik kapasitas 45.000 BTS dipangkas dari 2,4 TB menjadi 18 GB per eksekusi melalui tabel ringkasan per jam dan <code>APPROX_COUNT_DISTINCT</code>. Latihan: tulis kueri identifikasi 50 BTS terpadat per pulau lengkap dengan estimasi biaya byte.</p>
<h4>Batas Cakupan</h4><p>Pemrosesan streaming data menara secara real-time dibahas pada Buku 14 (Kafka dan Flink).</p>
<h4>Keterkaitan</h4><p>Menggabungkan optimasi biaya Bab 16 dan estimasi kardinalitas Bab 2C. Sumber: BigQuery Docs (Partitioned tables, Clustered tables, &amp; Approximate aggregate functions).</p>
<h4>Kesalahan umum</h4><p>Menjalankan <code>COUNT(DISTINCT msisdn)</code> eksak lintas 90 hari langsung pada tabel log CDR mentah untuk peta kapasitas dashboard harian.</p>
</details>
</details>
<h2>Sumber Utama &amp; Referensi</h2>
<ul><li>PostgreSQL Documentation — 3.5. Window Functions: https://www.postgresql.org/docs/current/tutorial-window.html</li><li>PostgreSQL Documentation — 7.2. Table Expressions: https://www.postgresql.org/docs/current/queries-table-expressions.html</li><li>PostgreSQL Documentation — 7.8. WITH Queries (Common Table Expressions): https://www.postgresql.org/docs/current/queries-with.html</li><li>Google Cloud BigQuery Documentation — Window function calls: https://docs.cloud.google.com/bigquery/docs/reference/standard-sql/window-function-calls</li><li>Google Cloud BigQuery Documentation — Numbering functions: https://docs.cloud.google.com/bigquery/docs/reference/standard-sql/numbering_functions</li><li>Google Cloud BigQuery Documentation — Window functions: https://docs.cloud.google.com/bigquery/docs/reference/standard-sql/window-functions</li><li>Cathy Tanimura (2021), <em>SQL for Data Analysis: Advanced Techniques for Transforming Data into Insights</em>, O'Reilly Media: https://www.oreilly.com/library/view/sql-for-data/9781492088776/</li><li>Markus Winand, <em>Use The Index, Luke: A Guide to Database Performance for Developers</em>: https://use-the-index-luke.com/</li><li>Google Cloud BigQuery Documentation — Introduction to partitioned tables: https://docs.cloud.google.com/bigquery/docs/partitioned-tables</li><li>Google Cloud BigQuery Documentation — Introduction to clustered tables: https://docs.cloud.google.com/bigquery/docs/clustered-tables</li><li>Google Cloud BigQuery Documentation — Approximate aggregate functions: https://docs.cloud.google.com/bigquery/docs/reference/standard-sql/approximate_aggregate_functions</li><li>Otoritas Jasa Keuangan (2019), Peraturan OJK No. 40/POJK.03/2019 tentang Penilaian Kualitas Aset Bank Umum (JDIH BPK): https://peraturan.bpk.go.id/Details/128448/peraturan-ojk-no-40pojk032019-tahun-2019</li></ul>
