<h1>Data Warehouse: Snowflake dan BigQuery</h1>

<p><strong>Identitas Blueprint:</strong> Bidang <code>08. ILMU KOMPUTER</code> &rsaquo; Cabang <code>02. Basis Data dan Sains Data</code> &rsaquo; Rumpun <code>Rekayasa Data dan Pipeline</code> &rsaquo; <code>Blueprint Buku 15.md</code>.</p>
<p><strong>Batas Cakupan:</strong> Data warehouse (Snowflake, BigQuery, Redshift; star schema, snowflake schema; columnar; OLAP; data mart); aplikasi (BI, reporting); aplikasi di industri Indonesia (perbankan, telco). TIDAK membahas NoSQL (dibahas di Buku 07-12, rumpun Basis Data NoSQL)</p>
<p><strong>Target Pembaca &amp; Prasyarat:</strong> Insinyur data, arsitek analitik, pengembang BI, serta mahasiswa tingkat akhir ilmu komputer dan sistem informasi yang telah menguasai dasar SQL relasional, pemodelan entitas-relasi, dan konsep komputasi awan.</p>

<h2>Daftar Bab Buku 15</h2>

<details>
<summary><h2>Bab 1: Fondasi dan Evolusi Data Warehouse Modern</h2></summary>

<p><strong>Catatan:</strong> Menetapkan kedudukan data warehouse modern terhadap sistem transaksional, membandingkan paradigma Inmon dan Kimball, serta memetakan pergeseran ke arsitektur awan.</p>

  <details>
  <summary><h3>A. Karakteristik Beban Kerja OLTP vs OLAP</h3></summary>

  <p><strong>Brief:</strong> Karakteristik Beban Kerja OLTP vs OLAP — Membedakan pola akses tulis-intensif sistem operasional terhadap pemindaian agregasi analitik.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 1A: Membedakan pola akses tulis-intensif sistem operasional terhadap pemindaian agregasi analitik.</p>

  <h4>Poin bahasan</h4>
  <p>Fokus pada latensi sub-detik versus throughput pindaian gigabita hingga petabita, rasio baca-tulis, normalisasi 3NF terhadap denormalisasi dimensi, serta isolasi dampak beban kerja.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>OLTP (Online Transaction Processing), OLAP (Online Analytical Processing), normalisasi 3NF, throughput pindaian ($B/\text{s}$), konkurensi kueri analitik.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rasio selektivitas pindaian $s = \frac{R_{\text{hasil}}}{R_{\text{tabel}}}$; estimasi I/O $T_{\text{io}} = \frac{V_{\text{scan}}}{\text{BW}_{\text{disk}}}$. Langkah audit: profil kueri 7 hari, pisahkan SELECT agregat berat dari transaksi INSERT/UPDATE.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Bank dengan 12 juta rekening mencatat 3.500 TPS ATM pada OLTP sementara tim risiko memindai 4 tahun histori saldo; isolasi warehouse mencegah lock contention. Latihan: klasifikasikan 10 kueri operasional dan analitik menurut pola I/O.</p>

  <h4>Batas Cakupan</h4>
  <p>Membatasi pembahasan pada perbandingan OLTP dan OLAP dalam lingkup data warehouse relasional serta tidak mencakup penyimpanan dokumen atau key-value NoSQL.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi dasar pemisahan penyimpanan kolumnar di Bab 3 serta arsitektur komputasi awan di Bab 4 dan Bab 7.</p>

  <h4>Kesalahan umum</h4>
  <p>Menjalankan dashboard agregasi historis langsung di replika utama OLTP sehingga transaksi inti ikut melambat pada jam sibuk.</p>

  <p><strong>Sumber:</strong> <a href="https://www.kimballgroup.com/data-warehouse-business-intelligence-resources/kimball-techniques/dimensional-modeling-techniques/">Kimball Group</a>; <a href="https://cloud.google.com/blog/products/data-analytics/new-blog-series-bigquery-explained-overview">BigQuery Explained</a>; <a href="https://docs.snowflake.com/en/user-guide/warehouses">Snowflake: Warehouses</a>.</p>

  </details>

  <details>
  <summary><h3>B. Paradigma Arsitektur Inmon (CIF) vs Kimball (Bus Architecture)</h3></summary>

  <p><strong>Brief:</strong> Paradigma Arsitektur Inmon (CIF) vs Kimball (Bus Architecture) — Menilai kelebihan dan kompromi pendekatan top-down enterprise normalized terhadap bottom-up dimensional data mart.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 1B: Menilai kelebihan dan kompromi pendekatan top-down enterprise normalized terhadap bottom-up dimensional data mart.</p>

  <h4>Poin bahasan</h4>
  <p>Corporate Information Factory (CIF), Enterprise Data Warehouse (EDW) 3NF, Enterprise Data Warehouse Bus Matrix, kecepatan pengiriman nilai bisnis, dan beban pemeliharaan ETL.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>CIF (Inmon), Bus Matrix (Kimball), dimensi terkonformasi (conformed dimensions), atomic grain.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Susun Bus Matrix dengan baris proses bisnis (pembukaan rekening, mutasi kartu, klaim) dan kolom dimensi (nasabah, produk, tanggal, cabang). Tandai persimpangan dengan huruf X untuk mengidentifikasi dimensi berbagi pakai.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Operator seluler ingin meluncurkan laporan churn prabayar dalam 6 minggu; pendekatan Kimball membangun data mart CDR terlebih dahulu dengan dimensi pelanggan terkonformasi. Latihan: rancang Bus Matrix untuk 4 proses ritel.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada perancangan skema logis data warehouse analitik dan tidak merinci perangkat lunak orkestrasi pesan streaming.</p>

  <h4>Keterkaitan</h4>
  <p>Berlanjut langsung ke perancangan teknis star schema, snowflake schema, dan SCD di Bab 2.</p>

  <h4>Kesalahan umum</h4>
  <p>Membangun silo data mart tanpa kesepakatan definisi pelanggan sehingga angka pendapatan berbeda antar divisi.</p>

  <p><strong>Sumber:</strong> <a href="https://www.kimballgroup.com/data-warehouse-business-intelligence-resources/kimball-techniques/dimensional-modeling-techniques/">Kimball Group</a>; <a href="https://cloud.google.com/blog/products/data-analytics/new-blog-series-bigquery-explained-overview">BigQuery Explained</a>; <a href="https://docs.snowflake.com/en/user-guide/warehouses">Snowflake: Warehouses</a>.</p>

  </details>

  <details>
  <summary><h3>C. Evolusi dari On-Premises Appliance ke Cloud-Native Warehouse</h3></summary>

  <p><strong>Brief:</strong> Evolusi dari On-Premises Appliance ke Cloud-Native Warehouse — Menguraikan pendorong migrasi dari perangkat keras terpadu menuju layanan awan elastis dengan pemisahan penyimpanan dan komputasi.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 1C: Menguraikan pendorong migrasi dari perangkat keras terpadu menuju layanan awan elastis dengan pemisahan penyimpanan dan komputasi.</p>

  <h4>Poin bahasan</h4>
  <p>Batas penskalaan perangkat keras statis, biaya modal (CapEx) versus operasional (OpEx), elastisitas komputasi per detik, pemeliharaan indeks manual versus optimasi otomatis.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>MPP (Massively Parallel Processing), decoupled storage-compute, elastisitas horizontal, autoscaling.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan Total Cost of Ownership (TCO) 3 tahun: $\text{TCO}_{\text{onprem}} = C_{\text{hw}} + 3(C_{\text{lisensi}} + C_{\text{ops}})$ terhadap $\text{TCO}_{\text{cloud}} = \sum_{t=1}^{36} (V_t \cdot p_{\text{gb}} + K_t \cdot p_{\text{compute}})$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Migrasi 80 TB data historis transaksi dari rack lokal dengan utilisasi CPU rata-rata 18% ke warehouse awan menurunkan kapasitas menganggur secara drastis. Latihan: hitung titik impas migrasi berdasarkan pertumbuhan data 25% per tahun.</p>

  <h4>Batas Cakupan</h4>
  <p>Mencakup analisis arsitektur Snowflake, BigQuery, dan Redshift; migrasi database dokumen NoSQL berada di luar lingkup buku ini.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan konteks teknis bagi Bab 4 (Snowflake), Bab 7 (BigQuery), dan Bab 10 (Redshift).</p>

  <h4>Kesalahan umum</h4>
  <p>Memindahkan skema lama secara lift-and-shift tanpa menyesuaikan pola elastisitas sehingga tagihan komputasi awan membengkak.</p>

  <p><strong>Sumber:</strong> <a href="https://www.kimballgroup.com/data-warehouse-business-intelligence-resources/kimball-techniques/dimensional-modeling-techniques/">Kimball Group</a>; <a href="https://cloud.google.com/blog/products/data-analytics/new-blog-series-bigquery-explained-overview">BigQuery Explained</a>; <a href="https://docs.snowflake.com/en/user-guide/warehouses">Snowflake: Warehouses</a>.</p>

  </details>

  <details>
  <summary><h3>D. Komponen Inti Ekosistem Data Warehouse dan Data Mart</h3></summary>

  <p><strong>Brief:</strong> Komponen Inti Ekosistem Data Warehouse dan Data Mart — Memetakan alur data dari sumber operasional, lapisan staging, penyimpanan inti, data mart departemen, hingga lapisan penyajian BI.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 1D: Memetakan alur data dari sumber operasional, lapisan staging, penyimpanan inti, data mart departemen, hingga lapisan penyajian BI.</p>

  <h4>Poin bahasan</h4>
  <p>Ekstraksi sumber, zona staging sementara, lapisan terintegrasi, data mart fungsional, metadata katalog, dan antarmuka SQL untuk alat pelaporan.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Staging layer, EDW core, dependent data mart, independent data mart, metadata teknis dan bisnis.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tetapkan kontrak SLA tiap lapisan: $\text{Freshness} = t_{\text{now}} - \max(t_{\text{event\_loaded}})$. Verifikasi checksum jumlah baris dan total nominal antara staging dan tabel fakta inti sebelum promosi ke data mart.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Perusahaan multifinance memisahkan staging mentah 7 hari, tabel fakta angsuran historis 10 tahun, dan data mart kolektibilitas untuk dashboard harian. Latihan: gambar diagram alir 5 lapisan dengan titik pemeriksaan mutu.</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya mencakup pipeline batch/micro-batch ke warehouse analitik; topik NoSQL operasional berada di buku terpisah.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi kerangka kerja bagi Bab 11 (pola ELT) dan Bab 12 (data mart dan semantic layer).</p>

  <h4>Kesalahan umum</h4>
  <p>Membiarkan pengguna BI membaca langsung tabel staging mentah yang belum selesai divalidasi atau masih mengandung duplikat.</p>

  <p><strong>Sumber:</strong> <a href="https://www.kimballgroup.com/data-warehouse-business-intelligence-resources/kimball-techniques/dimensional-modeling-techniques/">Kimball Group</a>; <a href="https://cloud.google.com/blog/products/data-analytics/new-blog-series-bigquery-explained-overview">BigQuery Explained</a>; <a href="https://docs.snowflake.com/en/user-guide/warehouses">Snowflake: Warehouses</a>.</p>

  </details>

  <details>
  <summary><h3>E. Kriteria Pemilihan Platform: Snowflake, BigQuery, dan Redshift</h3></summary>

  <p><strong>Brief:</strong> Kriteria Pemilihan Platform: Snowflake, BigQuery, dan Redshift — Menyusun kerangka evaluasi objektif untuk memilih platform data warehouse awan sesuai profil tim, ekosistem, dan pola kueri.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 1E: Menyusun kerangka evaluasi objektif untuk memilih platform data warehouse awan sesuai profil tim, ekosistem, dan pola kueri.</p>

  <h4>Poin bahasan</h4>
  <p>Model penetapan harga (kredit komputasi, slot/byte, node terkelola), dukungan multi-cloud, ekosistem keamanan IAM, konkurensi puncak, dan kurva belajar SQL/admin.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Multi-cluster shared data (Snowflake), serverless Dremel/Capacitor (BigQuery), RA3 managed storage (Redshift).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Skor terbobot platform $S_p = \sum_{i} w_i \cdot s_{p,i}$ dengan $\sum w_i = 1$. Contoh bobot: elastisitas 0,25; prediktabilitas biaya 0,25; integrasi ekosistem cloud 0,20; tata kelola keamanan 0,20; beban admin 0,10.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Tim data kecil di perusahaan fintech tanpa administrator basis data khusus cenderung mengutamakan operasi serverless BigQuery atau auto-managed Snowflake. Latihan: isi matriks skor 3 platform untuk 2 skenario industri berbeda.</p>

  <h4>Batas Cakupan</h4>
  <p>Perbandingan berfokus pada kapabilitas data warehouse SQL/OLAP dan mengecualikan evaluasi engine NoSQL.</p>

  <h4>Keterkaitan</h4>
  <p>Ditelusuri secara teknis mendalam per platform pada Bab 4–10 dan aspek biaya pada Bab 15.</p>

  <h4>Kesalahan umum</h4>
  <p>Memilih platform semata berdasarkan harga unit termurah per terabita tanpa memperhitungkan biaya komputasi, egress, dan beban pemeliharaan.</p>

  <p><strong>Sumber:</strong> <a href="https://www.kimballgroup.com/data-warehouse-business-intelligence-resources/kimball-techniques/dimensional-modeling-techniques/">Kimball Group</a>; <a href="https://cloud.google.com/blog/products/data-analytics/new-blog-series-bigquery-explained-overview">BigQuery Explained</a>; <a href="https://docs.snowflake.com/en/user-guide/warehouses">Snowflake: Warehouses</a>.</p>

  </details>

</details>

<details>
<summary><h2>Bab 2: Pemodelan Dimensi: Star Schema, Snowflake Schema, dan SCD</h2></summary>

<p><strong>Catatan:</strong> Membangun cetak biru skema dimensional yang ketat mulai dari penetapan grain fakta, dimensi terkonformasi, hingga penanganan perubahan historis atribut dimensi.</p>

  <details>
  <summary><h3>A. Prinsip Grain dan Empat Langkah Desain Dimensional Kimball</h3></summary>

  <p><strong>Brief:</strong> Prinsip Grain dan Empat Langkah Desain Dimensional Kimball — Menetapkan tingkat atomisitas paling rinci pada tabel fakta agar seluruh metrik dapat diagregasi secara akurat dan konsisten.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 2A: Menetapkan tingkat atomisitas paling rinci pada tabel fakta agar seluruh metrik dapat diagregasi secara akurat dan konsisten.</p>

  <h4>Poin bahasan</h4>
  <p>Pemilihan proses bisnis, deklarasi grain satu baris, identifikasi dimensi kontekstual, dan pemilihan metrik numerik aditif, semi-aditif, serta non-aditif.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Grain (butir data), additive fact, semi-additive fact, non-additive fact, surrogate key.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Aturan verifikasi: jumlah seluruh baris pada satu fakta harus memetakan unik ke kombinasi foreign key plus nomor degenerasi (jika ada). Contoh semi-aditif: saldo rekening tidak boleh dijumlahkan lintas waktu, gunakan rata-rata atau posisi akhir periode.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada transaksi POS ritel, grain yang benar adalah satu baris per item produk pada satu struk belanja, bukan satu baris per struk. Latihan: tentukan grain dan klasifikasikan 6 metrik perbankan menjadi aditif, semi-aditif, atau non-aditif.</p>

  <h4>Batas Cakupan</h4>
  <p>Mencakup teknik pemodelan dimensi relasional Kimball; pemodelan dokumen bersarang NoSQL tidak dibahas di sini.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi prasyarat wajib bagi seluruh desain tabel fakta dan data mart pada Bab 12, Bab 17, dan Bab 18.</p>

  <h4>Kesalahan umum</h4>
  <p>Mencampur dua tingkat grain berbeda (misalnya harian dan bulanan) dalam satu tabel fakta yang memicu penghitungan ganda.</p>

  <p><strong>Sumber:</strong> <a href="https://www.kimballgroup.com/data-warehouse-business-intelligence-resources/kimball-techniques/dimensional-modeling-techniques/">Kimball Group</a>.</p>

  </details>

  <details>
  <summary><h3>B. Desain Star Schema dan Dimensi Terkonformasi</h3></summary>

  <p><strong>Brief:</strong> Desain Star Schema dan Dimensi Terkonformasi — Merancang tabel fakta pusat yang dikelilingi tabel dimensi denormalisasi untuk meminimalkan jumlah operasi join.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 2B: Merancang tabel fakta pusat yang dikelilingi tabel dimensi denormalisasi untuk meminimalkan jumlah operasi join.</p>

  <h4>Poin bahasan</h4>
  <p>Keunggulan keterbacaan bagi pengguna bisnis, pemangkasan kedalaman join, peran date dimension khusus, role-playing dimension, dan dimensi terkonformasi lintas mart.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Star schema, conformed dimension, role-playing dimension (mis. tanggal pesan, tanggal kirim), junk dimension.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung rasio ukuran fakta terhadap dimensi: umumnya fakta mencakup >90% volume penyimpanan sementara dimensi kecil dapat direplikasi/di-broadcast saat join. Pastikan setiap foreign key di fakta bernilai valid (gunakan baris -1 untuk Unknown/Not Applicable).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah bank menggunakan satu `dim_tanggal` yang direferensikan oleh `sk_tgl_transaksi` dan `sk_tgl_posting` pada `fact_mutasi`. Latihan: susun DDL star schema untuk penjualan e-commerce dengan 5 dimensi termasuk junk dimension.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada pola star schema untuk beban kerja OLAP SQL dan bukan normalisasi operasional OLTP.</p>

  <h4>Keterkaitan</h4>
  <p>Dibandingkan langsung dengan trade-off normalisasi snowflake schema pada subbab F bab ini.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan NULL pada foreign key fakta sehingga baris transaksi hilang diam-diam saat pengguna BI memakai INNER JOIN.</p>

  <p><strong>Sumber:</strong> <a href="https://www.kimballgroup.com/data-warehouse-business-intelligence-resources/kimball-techniques/dimensional-modeling-techniques/">Kimball Group</a>.</p>

  </details>

  <details>
  <summary><h3>C. Snowflake Schema dan Trade-Off Normalisasi Dimensi</h3></summary>

  <p><strong>Brief:</strong> Snowflake Schema dan Trade-Off Normalisasi Dimensi — Memahami kapan menormalisasi dimensi menjadi sub-dimensi bertingkat dan bagaimana dampaknya pada performa kueri analitik.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 2C: Memahami kapan menormalisasi dimensi menjadi sub-dimensi bertingkat dan bagaimana dampaknya pada performa kueri analitik.</p>

  <h4>Poin bahasan</h4>
  <p>Pengurangan redundansi atribut deskriptif, kompleksitas kueri SQL akibat rantai join panjang, kompresi kolumnar modern yang menekan manfaat hemat ruang snowflake.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Snowflake schema, normalized hierarchy (mis. kota -> provinsi -> pulau), join fan-out risk.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Ukur tambahan latensi join $\Delta T = \sum_{j=1}^{k} T_{\text{join},j}$. Pada penyimpanan kolumnar dengan dictionary encoding, nilai string berulang seperti nama provinsi sudah terkompresi sangat efisien di dalam star schema.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dimensi geografis nasional di perusahaan distribusi memiliki 500 kota dan 38 provinsi; menormalisasi ke 3 tabel menambah 2 join pada setiap kueri regional. Latihan: bandingkan jumlah join dan konsumsi memori pada star versus snowflake untuk 3 kueri KPI.</p>

  <h4>Batas Cakupan</h4>
  <p>Istilah snowflake schema adalah pola pemodelan dimensional dan tidak merujuk pada platform Snowflake yang dibahas di Bab 4.</p>

  <h4>Keterkaitan</h4>
  <p>Mengaitkan analisis kompresi kolumnar di Bab 3 dengan keputusan denormalisasi dimensi.</p>

  <h4>Kesalahan umum</h4>
  <p>Menormalisasi seluruh dimensi secara berlebihan demi menghemat beberapa megabita padahal memperlambat seluruh dashboard BI.</p>

  <p><strong>Sumber:</strong> <a href="https://www.kimballgroup.com/data-warehouse-business-intelligence-resources/kimball-techniques/dimensional-modeling-techniques/">Kimball Group</a>.</p>

  </details>

  <details>
  <summary><h3>D. Tiga Jenis Tabel Fakta: Transaksional, Periodic Snapshot, Accumulating</h3></summary>

  <p><strong>Brief:</strong> Tiga Jenis Tabel Fakta: Transaksional, Periodic Snapshot, Accumulating — Memilih pola tabel fakta yang tepat untuk menangkap kejadian sesaat, potret saldo berkala, maupun siklus proses bertahap.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 2D: Memilih pola tabel fakta yang tepat untuk menangkap kejadian sesaat, potret saldo berkala, maupun siklus proses bertahap.</p>

  <h4>Poin bahasan</h4>
  <p>Kejadian diskret (transaction fact), potret akhir hari/bulan (periodic snapshot), serta tonggak siklus hidup pesanan/kredit (accumulating snapshot).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Factless fact table, periodic snapshot, accumulating snapshot, lag metric.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pada accumulating snapshot, hitung durasi antar tonggak: $\Delta d_{12} = t_{\text{setuju}} - t_{\text{aju}}$. Pada periodic snapshot, simpan jumlah baris tetap per entitas aktif per periode untuk query tren cepat.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pengajuan KPR perbankan memakai accumulating snapshot dengan kolom tanggal pengajuan, verifikasi dokumen, analisis kredit, akad, dan pencairan. Latihan: pilih jenis fakta yang sesuai untuk 5 kasus bisnis asuransi dan telco.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada perancangan skema logis fakta di warehouse; implementasi streaming CDC dibahas pada buku terpisah.</p>

  <h4>Keterkaitan</h4>
  <p>Mendasari implementasi model inkremental ELT pada Bab 11 dan studi kasus KPR/churn pada Bab 17–18.</p>

  <h4>Kesalahan umum</h4>
  <p>Memaksa metrik siklus hidup yang terus diperbarui ke dalam transaction fact sehingga penghitungan durasi menjadi lambat dan rapuh.</p>

  <p><strong>Sumber:</strong> <a href="https://www.kimballgroup.com/data-warehouse-business-intelligence-resources/kimball-techniques/dimensional-modeling-techniques/">Kimball Group</a>.</p>

  </details>

  <details>
  <summary><h3>E. Slowly Changing Dimensions (SCD) Tipe 0, 1, 2, 3, 4, dan 6</h3></summary>

  <p><strong>Brief:</strong> Slowly Changing Dimensions (SCD) Tipe 0, 1, 2, 3, 4, dan 6 — Mengelola perubahan atribut dimensi dari waktu ke waktu sambil menjaga akurasi pelaporan historis.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 2E: Mengelola perubahan atribut dimensi dari waktu ke waktu sambil menjaga akurasi pelaporan historis.</p>

  <h4>Poin bahasan</h4>
  <p>Tipe 0 (pertahankan asli), Tipe 1 (timpa), Tipe 2 (baris historis baru dengan rentang efektif), Tipe 3 (kolom sebelumnya), Tipe 4 (mini-dimension), dan Tipe 6 (hibrida 1+2+3).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Surrogate key (`sk`), natural key (`nk`), `effective_from`, `effective_to`, `is_current`, hash diff kolom atribut.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur SCD Tipe 2: deteksi perubahan via `SHA256(concat_ws('|', attr_1, attr_2)) != old_hash`. Tutup baris lama dengan `effective_to = t_change - 1` dan `is_current = FALSE`, lalu sisipkan baris baru dengan `sk` baru dan `is_current = TRUE`.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Nasabah pindah segmen dari Reguler ke Prioritas pada 15 Maret; transaksi sebelum 15 Maret tetap tercatat di segmen Reguler berkat join ke `sk` historis yang berlaku saat transaksi terjadi. Latihan: tulis SQL MERGE untuk pembaruan SCD Tipe 2.</p>

  <h4>Batas Cakupan</h4>
  <p>Berlaku pada dimensi relasional data warehouse; mekanisme versioned document store NoSQL di luar cakupan.</p>

  <h4>Keterkaitan</h4>
  <p>Terhubung erat dengan strategi deduplikasi ELT pada Bab 11 dan kepatuhan audit historis di Bab 14.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan natural key langsung sebagai foreign key di fakta ketika menerapkan SCD Tipe 2 sehingga relasi menjadi many-to-many dan melipatgandakan total nilai.</p>

  <p><strong>Sumber:</strong> <a href="https://www.kimballgroup.com/data-warehouse-business-intelligence-resources/kimball-techniques/dimensional-modeling-techniques/">Kimball Group</a>.</p>

  </details>

  <details>
  <summary><h3>F. Bridge Table dan Hierarki Many-to-Many dalam Model Dimensi</h3></summary>

  <p><strong>Brief:</strong> Bridge Table dan Hierarki Many-to-Many dalam Model Dimensi — Menangani relasi banyak-ke-banyak (seperti rekening bersama atau kelompok produk) tanpa mendistorsi agregasi tabel fakta.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 2F: Menangani relasi banyak-ke-banyak (seperti rekening bersama atau kelompok produk) tanpa mendistorsi agregasi tabel fakta.</p>

  <h4>Poin bahasan</h4>
  <p>Weighting factor (faktor bobot alokasi), impact report versus weighted report, serta pola bridge table untuk hierarki pohon kedalaman variabel.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Bridge table, group key, allocation weight ($w_i$), double-counting prevention.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Syarat keseimbangan bobot: untuk setiap grup entitas $g$, pastikan $\sum_{i \in g} w_i = 1{,}00$. Laporan berbobot menghitung $\sum (\text{nilai} \times w_i)$ agar total portofolio tetap tepat.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu polis asuransi atau rekening giro dapat dimiliki oleh 2 nasabah dengan porsi 60% dan 40%; bridge table mencegah nilai saldo terhitung 200%. Latihan: buat kueri SQL yang menghasilkan laporan berbobot dan laporan keterpaparan total tanpa duplikasi.</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya membahas solusi bridge table SQL dalam skema dimensional, bukan graph database NoSQL.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup rangkaian desain dimensional Bab 2 dan digunakan langsung pada pemodelan kepemilikan akun perbankan di Bab 17.</p>

  <h4>Kesalahan umum</h4>
  <p>Melakukan join langsung fakta ke bridge table tanpa faktor bobot lalu menjumlahkan kolom moneter seolah-olah masih aditif murni.</p>

  <p><strong>Sumber:</strong> <a href="https://www.kimballgroup.com/data-warehouse-business-intelligence-resources/kimball-techniques/dimensional-modeling-techniques/">Kimball Group</a>.</p>

  </details>

</details>

<details>
<summary><h2>Bab 3: Arsitektur Penyimpanan Kolumnar, Kompresi, dan Encoding</h2></summary>

<p><strong>Catatan:</strong> Membedah alasan fisik penyimpanan berbasis kolom unggul drastis untuk beban kerja analitik OLAP dibanding format baris tradisional.</p>

  <details>
  <summary><h3>A. Penyimpanan Row-Oriented vs Column-Oriented</h3></summary>

  <p><strong>Brief:</strong> Penyimpanan Row-Oriented vs Column-Oriented — Menganalisis perbedaan tata letak byte pada disk dan pengaruhnya terhadap efisiensi baca kueri agregasi.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 3A: Menganalisis perbedaan tata letak byte pada disk dan pengaruhnya terhadap efisiensi baca kueri agregasi.</p>

  <h4>Poin bahasan</h4>
  <p>Eliminasi baca kolom tidak terpakai (projection pushdown), lokalitas cache CPU untuk satu atribut, serta tingginya biaya rekonstruksi satu baris penuh pada operasi tulis acak.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>NSM (N-ary Storage Model / row), DSM (Decomposition Storage Model / column), projection pushdown.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jika tabel memiliki 120 kolom berukuran rata-rata sama dan kueri hanya meminta 3 kolom, rasio penghematan I/O teoritis adalah $1 - \frac{3}{120} = 97{,}5\%$. Bandingkan total byte dibaca terhadap kapasitas NVMe/cloud object storage.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Laporan total pendapatan harian dari tabel 80 kolom cukup memindai 2 kolom (`tgl_trx` dan `nominal`). Latihan: estimasi volume I/O untuk 1 miliar baris pada format baris versus kolom.</p>

  <h4>Batas Cakupan</h4>
  <p>Membahas format penyimpanan kolumnar internal warehouse (micro-partitions, Capacitor) dan format file analitik, bukan document store NoSQL.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi landasan teknis micro-partitions Snowflake (Bab 4) dan Capacitor BigQuery (Bab 7).</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai `SELECT *` pada tabel lebar kolumnar yang membatalkan seluruh manfaat penghematan I/O projection pushdown.</p>

  <p><strong>Sumber:</strong> <a href="https://docs.snowflake.com/en/user-guide/tables-clustering-micropartitions">Snowflake: Micro-partitions</a>; <a href="https://cloud.google.com/blog/products/data-analytics/new-blog-series-bigquery-explained-overview">BigQuery Explained</a>.</p>

  </details>

  <details>
  <summary><h3>B. Teknik Encoding: Dictionary, Run-Length (RLE), dan Delta Encoding</h3></summary>

  <p><strong>Brief:</strong> Teknik Encoding: Dictionary, Run-Length (RLE), dan Delta Encoding — Mengidentifikasi skema pengodean nilai kolom yang tepat untuk memaksimalkan rasio kompresi sekaligus mempercepat komputasi.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 3B: Mengidentifikasi skema pengodean nilai kolom yang tepat untuk memaksimalkan rasio kompresi sekaligus mempercepat komputasi.</p>

  <h4>Poin bahasan</h4>
  <p>Dictionary encoding untuk kardinalitas rendah, RLE untuk deretan nilai berulang terurut, delta/frame-of-reference untuk deret waktu dan bilangan monoton.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Cardinality, compression ratio $CR = \frac{\text{raw}}{\text{compressed}}$, RLE, dictionary ID.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Dengan dictionary encoding pada kolom 16 negara ($\lceil \log_2 16 \rceil = 4$ bit per baris), ukuran 100 juta baris menyusut dari $\sim 1{,}2$ GB teks mentah menjadi $\sim 50$ MB indeks bit sebelum kompresi umum seperti Zstd/LZ4.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Mengurutkan tabel CDR berdasarkan `kode_menara` membuat jutaan baris berurutan bernilai sama sehingga RLE mencapai kompresi ekstrem. Latihan: pilih encoding ideal untuk kolom status, timestamp, UUID acak, dan nominal.</p>

  <h4>Batas Cakupan</h4>
  <p>Berfokus pada encoding kolom OLAP; kompresi lampiran biner atau blob tak terstruktur berada di luar cakupan.</p>

  <h4>Keterkaitan</h4>
  <p>Berkaitan langsung dengan pemilihan sort key di Redshift (Bab 10) dan clustering key di Snowflake/BigQuery (Bab 5 & 8).</p>

  <h4>Kesalahan umum</h4>
  <p>Menyimpan UUID acak sebagai teks panjang pada kunci clustering sehingga dictionary meledak dan kompresi RLE gagal total.</p>

  <p><strong>Sumber:</strong> <a href="https://docs.snowflake.com/en/user-guide/tables-clustering-micropartitions">Snowflake: Micro-partitions</a>; <a href="https://cloud.google.com/blog/products/data-analytics/new-blog-series-bigquery-explained-overview">BigQuery Explained</a>.</p>

  </details>

  <details>
  <summary><h3>C. Zone Maps, Min-Max Metadata, dan Predicate Pushdown</h3></summary>

  <p><strong>Brief:</strong> Zone Maps, Min-Max Metadata, dan Predicate Pushdown — Memanfaatkan ringkasan statistik per blok kolom untuk melewati jutaan baris tanpa perlu mendekode isinya.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 3C: Memanfaatkan ringkasan statistik per blok kolom untuk melewati jutaan baris tanpa perlu mendekode isinya.</p>

  <h4>Poin bahasan</h4>
  <p>Metadata `min`, `max`, jumlah `NULL`, jumlah nilai unik perkiraan per blok, serta filter predikat (`WHERE`) yang didorong langsung ke lapisan penyimpanan.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Zone map, block pruning, predicate pushdown, sargable predicate.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Blok $b$ dilewati jika kondisi `WHERE x = c` memenuhi $c < \min(b)$ atau $c > \max(b)$. Efektivitas pruning diukur dari $P_{\text{prune}} = 1 - \frac{B_{\text{scan}}}{B_{\text{total}}}$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Predikat `YEAR(tgl_trx) = 2025` membungkus kolom dalam fungsi sehingga optimizer gagal memanfaatkan zone map; ubah menjadi `tgl_trx >= '2025-01-01' AND tgl_trx < '2026-01-01'`. Latihan: tulis ulang 5 predikat non-sargable.</p>

  <h4>Batas Cakupan</h4>
  <p>Membahas metadata pemangkasan blok penyimpanan kolumnar SQL, bukan indeks sekunder B-tree OLTP.</p>

  <h4>Keterkaitan</h4>
  <p>Dipakai secara nyata pada pruning micro-partition Snowflake (Bab 5) dan partition pruning BigQuery (Bab 8).</p>

  <h4>Kesalahan umum</h4>
  <p>Melakukan konversi tipe data implisit atau membungkus kolom filter dalam fungsi string/tanggal di klausa WHERE.</p>

  <p><strong>Sumber:</strong> <a href="https://docs.snowflake.com/en/user-guide/tables-clustering-micropartitions">Snowflake: Micro-partitions</a>; <a href="https://cloud.google.com/blog/products/data-analytics/new-blog-series-bigquery-explained-overview">BigQuery Explained</a>.</p>

  </details>

  <details>
  <summary><h3>D. Eksekusi Tervektorisasi dan Instruksi SIMD</h3></summary>

  <p><strong>Brief:</strong> Eksekusi Tervektorisasi dan Instruksi SIMD — Menjelaskan bagaimana mesin kueri modern memproses array nilai secara batch di register CPU untuk mengurangi overhead interpretasi.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 3D: Menjelaskan bagaimana mesin kueri modern memproses array nilai secara batch di register CPU untuk mengurangi overhead interpretasi.</p>

  <h4>Poin bahasan</h4>
  <p>Perbedaan model iterator Volcano baris-demi-baris melawan vektor 1.024–4.096 nilai, pemanfaatan cache L1/L2, dan late materialization.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Vectorized execution, SIMD (Single Instruction Multiple Data), late materialization.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jika overhead pemanggilan fungsi per baris adalah 30 ns, model vektor batch 1.024 baris memangkas overhead menjadi $\sim 0{,}03$ ns per nilai—percepatan signifikan pada filter dan agregasi numerik.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Operasi `SUM(nominal * (1 - diskon))` pada jutaan baris kolumnar terkompresi berjalan pada blok array kontigu tanpa menyentuh kolom nama pelanggan. Latihan: bandingkan jumlah cache miss teoritis model baris terhadap batch.</p>

  <h4>Batas Cakupan</h4>
  <p>Berfokus pada konsep eksekusi mesin kueri kolumnar OLAP tingkat konseptual dan analitik.</p>

  <h4>Keterkaitan</h4>
  <p>Menjelaskan efisiensi CPU virtual warehouse Snowflake dan slot BigQuery pada bab-bab berikutnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Menulis User-Defined Function (UDF) baris-demi-baris yang tidak dapat divektorisasi pada kueri agregasi miliaran baris.</p>

  <p><strong>Sumber:</strong> <a href="https://docs.snowflake.com/en/user-guide/tables-clustering-micropartitions">Snowflake: Micro-partitions</a>; <a href="https://cloud.google.com/blog/products/data-analytics/new-blog-series-bigquery-explained-overview">BigQuery Explained</a>.</p>

  </details>

  <details>
  <summary><h3>E. Penghapusan, Pembaruan, dan Immutabilitas Blok Kolumnar</h3></summary>

  <p><strong>Brief:</strong> Penghapusan, Pembaruan, dan Immutabilitas Blok Kolumnar — Menguraikan mekanisme mutasi data pada penyimpanan objek awan yang bersifat immutable melalui copy-on-write dan tombstone.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 3E: Menguraikan mekanisme mutasi data pada penyimpanan objek awan yang bersifat immutable melalui copy-on-write dan tombstone.</p>

  <h4>Poin bahasan</h4>
  <p>Mengapa operasi `UPDATE`/`DELETE` satu baris mahal di warehouse kolumnar, strategi micro-batch MERGE, dan dampak fragmentasi terhadap performa baca.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Immutable storage, copy-on-write, delete vector, compaction / background reclustering.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pembaruan 1 baris pada micro-partition 16 MB memicu penulisan ulang seluruh partisi 16 MB tersebut. Akumulasi pembaruan kecil meningkatkan write amplification factor $WAF = \frac{V_{\text{tulis\_fisik}}}{V_{\text{ubah\_logis}}}$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Melakukan 5.000 pernyataan `UPDATE` tunggal berurutan pada Snowflake atau BigQuery menghabiskan komputasi berlipat dibanding menggabungkannya dalam satu batch `MERGE`. Latihan: rancang pola batching staging untuk perubahan harian.</p>

  <h4>Batas Cakupan</h4>
  <p>Membahas mutasi pada tabel warehouse kolumnar, bukan operasi update dokumen pada basis data NoSQL.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi dasar praktik ELT idempotent di Bab 11 serta retensi Time Travel di Bab 6.</p>

  <h4>Kesalahan umum</h4>
  <p>Memperlakukan data warehouse kolumnar seperti basis data OLTP dengan mengirim ribuan pernyataan UPDATE/INSERT satu baris per detik.</p>

  <p><strong>Sumber:</strong> <a href="https://docs.snowflake.com/en/user-guide/tables-clustering-micropartitions">Snowflake: Micro-partitions</a>; <a href="https://cloud.google.com/blog/products/data-analytics/new-blog-series-bigquery-explained-overview">BigQuery Explained</a>.</p>

  </details>

</details>

<details>
<summary><h2>Bab 4: Arsitektur Snowflake: Pemisahan Storage, Compute, dan Cloud Services</h2></summary>

<p><strong>Catatan:</strong> Membedah arsitektur tiga lapis Snowflake dan mekanisme kerja virtual warehouse serta micro-partitions.</p>

  <details>
  <summary><h3>A. Tiga Lapisan Utama: Storage, Compute, dan Cloud Services</h3></summary>

  <p><strong>Brief:</strong> Tiga Lapisan Utama: Storage, Compute, dan Cloud Services — Memahami peran terpisah ketiga lapisan agar tim dapat menskalakan kapasitas penyimpanan dan komputasi secara independen.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 4A: Memahami peran terpisah ketiga lapisan agar tim dapat menskalakan kapasitas penyimpanan dan komputasi secara independen.</p>

  <h4>Poin bahasan</h4>
  <p>Cloud object storage terkelola terkompresi, klaster virtual warehouse terisolasi untuk eksekusi kueri, dan lapisan layanan awan untuk autentikasi, optimizer, metadata, dan transaksi ACID.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Multi-cluster shared data, cloud services layer, ACID transaction manager, metadata store.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Layanan komputasi dan penyimpanan ditagih terpisah: $\text{Biaya} = (C_{\text{wh}} \cdot r_{\text{kredit}}) + (S_{\text{tb}} \cdot r_{\text{storage}}) + C_{\text{cs\_overage}}$ (layanan awan dikenakan hanya jika melebihi 10% kredit komputasi harian).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Tim keuangan dan tim data science membaca tabel `fact_transaksi` yang sama secara bersamaan melalui dua virtual warehouse berbeda tanpa saling memperebutkan CPU atau memori. Latihan: petakan 6 aktivitas sistem ke lapisan Snowflake yang sesuai.</p>

  <h4>Batas Cakupan</h4>
  <p>Berfokus pada arsitektur resmi Snowflake untuk SQL data warehouse dan bukan platform eksternal.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi konteks wajib sebelum masuk ke manajemen sizing warehouse dan optimasi pruning di Bab 5.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira memperbesar ukuran virtual warehouse akan otomatis mempercepat proses autentikasi atau metadata commit murni di Cloud Services.</p>

  <p><strong>Sumber:</strong> <a href="https://docs.snowflake.com/en/user-guide/tables-clustering-micropartitions">Snowflake: Micro-partitions</a>; <a href="https://docs.snowflake.com/en/user-guide/warehouses">Snowflake: Warehouses</a>; <a href="https://docs.snowflake.com/en/user-guide/data-availability">Snowflake: Data Availability</a>.</p>

  </details>

  <details>
  <summary><h3>B. Micro-Partitions: Ukuran, Kompresi, dan Immutabilitas</h3></summary>

  <p><strong>Brief:</strong> Micro-Partitions: Ukuran, Kompresi, dan Immutabilitas — Mengenal unit penyimpanan fisik otomatis Snowflake yang tidak memerlukan penentuan partisi manual.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 4B: Mengenal unit penyimpanan fisik otomatis Snowflake yang tidak memerlukan penentuan partisi manual.</p>

  <h4>Poin bahasan</h4>
  <p>Setiap micro-partition menyimpan antara 50 MB hingga 500 MB data tak terkompresi dalam format kolumnar terkompresi dan immutable.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Micro-partition (50–500 MB uncompressed), automatic metadata, pruning statistics.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Perkirakan jumlah micro-partition: $N_{\text{mp}} \approx \frac{\text{Ukuran\_Uncompressed}}{100\text{–}500\text{ MB}}$. Snowflake mencatat nilai min, max, jumlah nilai unik, dan metadata lain per kolom pada setiap micro-partition.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Tabel 1 TB tak terkompresi otomatis terbagi ke ribuan micro-partition yang dipangkas secara dinamis saat kueri memfilter `tgl_trx`. Latihan: hitung rasio pruning jika kueri hanya membaca 42 dari 2.100 micro-partition.</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya merujuk spesifikasi terdokumentasi micro-partitions Snowflake.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan zone maps di Bab 3 dan menjadi dasar clustering key di Bab 5.</p>

  <h4>Kesalahan umum</h4>
  <p>Mencoba mendefinisikan partisi harian manual seperti di sistem lama pada tabel Snowflake yang justru tidak mendukung sintaks partisi manual.</p>

  <p><strong>Sumber:</strong> <a href="https://docs.snowflake.com/en/user-guide/tables-clustering-micropartitions">Snowflake: Micro-partitions</a>; <a href="https://docs.snowflake.com/en/user-guide/warehouses">Snowflake: Warehouses</a>; <a href="https://docs.snowflake.com/en/user-guide/data-availability">Snowflake: Data Availability</a>.</p>

  </details>

  <details>
  <summary><h3>C. Virtual Warehouse: Ukuran, Penagihan Kredit, dan Auto-Suspend</h3></summary>

  <p><strong>Brief:</strong> Virtual Warehouse: Ukuran, Penagihan Kredit, dan Auto-Suspend — Menentukan ukuran virtual warehouse (`X-Small` hingga `6X-Large`) secara presisi berdasarkan profil memori dan paralelisme.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 4C: Menentukan ukuran virtual warehouse (`X-Small` hingga `6X-Large`) secara presisi berdasarkan profil memori dan paralelisme.</p>

  <h4>Poin bahasan</h4>
  <p>Penggandaan node linear tiap tingkat ukuran (1, 2, 4, 8, 16 kredit/jam), penagihan per detik dengan minimum 60 detik saat start/resume, dan kebijakan `AUTO_SUSPEND`/`AUTO_RESUME`.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Virtual warehouse size, credit per hour, `AUTO_SUSPEND`, local SSD cache.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jika kueri selesai dalam 15 menit pada `Medium` (4 kredit/jam) atau 7,5 menit pada `Large` (8 kredit/jam), konsumsi kredit identik ($1{,}0$ kredit). Pilih ukuran terkecil yang bebas disk spillage.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dashboard BI ringan cukup memakai `X-Small` dengan `AUTO_SUSPEND = 60`, sedangkan job ETL rekonsiliasi berat memakai `Medium` terpisah. Latihan: hitung selisih kredit harian untuk 3 variasi setting auto-suspend.</p>

  <h4>Batas Cakupan</h4>
  <p>Mencakup konfigurasi virtual warehouse standar di Snowflake; model biaya BigQuery dibahas di Bab 7 dan 15.</p>

  <h4>Keterkaitan</h4>
  <p>Berpasangan langsung dengan manajemen FinOps Snowflake di Bab 15.</p>

  <h4>Kesalahan umum</h4>
  <p>Mematikan `AUTO_SUSPEND` sehingga warehouse menganggur semalaman dan menghabiskan kredit tanpa menjalankan satu pun kueri.</p>

  <p><strong>Sumber:</strong> <a href="https://docs.snowflake.com/en/user-guide/tables-clustering-micropartitions">Snowflake: Micro-partitions</a>; <a href="https://docs.snowflake.com/en/user-guide/warehouses">Snowflake: Warehouses</a>; <a href="https://docs.snowflake.com/en/user-guide/data-availability">Snowflake: Data Availability</a>.</p>

  </details>

  <details>
  <summary><h3>D. Multi-Cluster Warehouses dan Strategi Auto-Scaling</h3></summary>

  <p><strong>Brief:</strong> Multi-Cluster Warehouses dan Strategi Auto-Scaling — Menangani lonjakan konkurensi pengguna BI agar kueri tidak mengantre lama di satu klaster.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 4D: Menangani lonjakan konkurensi pengguna BI agar kueri tidak mengantre lama di satu klaster.</p>

  <h4>Poin bahasan</h4>
  <p>Perbedaan scale-up (memperbesar ukuran node untuk kueri kompleks) versus scale-out (menambah jumlah klaster untuk banyak pengguna bersamaan), mode `Standard` dan `Economy`.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Scale-up vs scale-out, `MIN_CLUSTER_COUNT`, `MAX_CLUSTER_COUNT`, `SCALING_POLICY`.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pada mode `Standard`, klaster baru segera ditambahkan begitu kueri mulai mengantre atau beban melebihi ambang sistem; mode `Economy` menunggu estimasi antrean bertahan sekitar 6 menit untuk menghemat kredit.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Senin pagi pukul 08.00–09.30, 80 manajer cabang membuka dashboard serentak; multi-cluster `Small` (1–4 klaster, mode `Standard`) meredam antrean lalu otomatis menyusut kembali ke 1 klaster pukul 10.00. Latihan: pilih kebijakan scaling untuk laporan internal versus API pelanggan.</p>

  <h4>Batas Cakupan</h4>
  <p>Membahas kapabilitas multi-cluster Snowflake untuk konkurensi SQL.</p>

  <h4>Keterkaitan</h4>
  <p>Menunjang performa SLA serving BI pada Bab 16.</p>

  <h4>Kesalahan umum</h4>
  <p>Menaikkan ukuran dari `Small` ke `2X-Large` untuk mengatasi antrean konkurensi 100 pengguna kueri ringan padahal yang dibutuhkan adalah scale-out.</p>

  <p><strong>Sumber:</strong> <a href="https://docs.snowflake.com/en/user-guide/tables-clustering-micropartitions">Snowflake: Micro-partitions</a>; <a href="https://docs.snowflake.com/en/user-guide/warehouses">Snowflake: Warehouses</a>; <a href="https://docs.snowflake.com/en/user-guide/data-availability">Snowflake: Data Availability</a>.</p>

  </details>

  <details>
  <summary><h3>E. Tiga Lapisan Cache: Result, Local SSD, dan Remote Storage</h3></summary>

  <p><strong>Brief:</strong> Tiga Lapisan Cache: Result, Local SSD, dan Remote Storage — Memaksimalkan penggunaan ulang hasil kueri dan blok kolumnar tanpa membayar ulang komputasi penuh.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 4E: Memaksimalkan penggunaan ulang hasil kueri dan blok kolumnar tanpa membayar ulang komputasi penuh.</p>

  <h4>Poin bahasan</h4>
  <p>Result cache 24 jam di Cloud Services, data cache lokal SSD pada virtual warehouse yang aktif, serta ketahanan remote storage permanen.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Result cache, local disk cache (SSD), cache invalidation, cold vs warm warehouse.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Result cache dipakai ulang bila teks kueri identik (atau ekuivalen), tabel dasar tidak berubah, peran/hak akses mengizinkan, dan hasil tidak memakai fungsi non-deterministik seperti `CURRENT_TIMESTAMP()`.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Saat 30 eksekutif membuka dashboard laporan mingguan yang sama berturut-turut, eksekusi kedua hingga ke-30 dilayani langsung dari result cache tanpa memakan kredit warehouse. Latihan: uji pengaruh `AUTO_SUSPEND` singkat terhadap hilangnya SSD cache.</p>

  <h4>Batas Cakupan</h4>
  <p>Berfokus pada mekanisme caching bawaan Snowflake yang terdokumentasi resmi.</p>

  <h4>Keterkaitan</h4>
  <p>Mempengaruhi strategi pengujian performa di Bab 5 dan SLA dashboard BI di Bab 16.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengukur kecepatan optimasi kueri SQL hanya dari eksekusi kedua tanpa mematikan result cache sehingga angka benchmark menyesatkan.</p>

  <p><strong>Sumber:</strong> <a href="https://docs.snowflake.com/en/user-guide/tables-clustering-micropartitions">Snowflake: Micro-partitions</a>; <a href="https://docs.snowflake.com/en/user-guide/warehouses">Snowflake: Warehouses</a>; <a href="https://docs.snowflake.com/en/user-guide/data-availability">Snowflake: Data Availability</a>.</p>

  </details>

</details>

<details>
<summary><h2>Bab 5: Clustering, Pruning, dan Optimasi Kueri di Snowflake</h2></summary>

<p><strong>Catatan:</strong> Menerapkan teknik pengelompokan data dan pembacaan Query Profile agar pemindaian tabel multi-terabita tetap cepat dan hemat kredit.</p>

  <details>
  <summary><h3>A. Pengertian Clustering Key dan Automatic Clustering</h3></summary>

  <p><strong>Brief:</strong> Pengertian Clustering Key dan Automatic Clustering — Menentukan kapan sebuah tabel besar membutuhkan clustering key eksplisit di atas pengurutan alami waktu masuk data.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 5A: Menentukan kapan sebuah tabel besar membutuhkan clustering key eksplisit di atas pengurutan alami waktu masuk data.</p>

  <h4>Poin bahasan</h4>
  <p>Konsep clustering depth, clustering overlap, beban kredit background automatic clustering, serta aturan batas maksimal 3–4 kolom/ekspresi.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Clustering key, average clustering depth, overlap count, `SYSTEM$CLUSTERING_INFORMATION`.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus ideal pemilihan kolom: letakkan kolom kardinalitas lebih rendah atau paling sering muncul di predikat kesetaraan/rentang di posisi pertama (mis. `tgl_trx`, lalu `kode_produk`). Evaluasi `total_partition_count` terhadap `average_depth`.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Tabel `fact_mutasi` 15 TB yang sering difilter oleh `tgl_trx` dan `id_cabang` mengalami degradasi pruning setelah banyak update; menambahkan clustering key `(tgl_trx, id_cabang)` memulihkan pruning di atas 95%. Latihan: interpretasi keluaran `SYSTEM$CLUSTERING_INFORMATION`.</p>

  <h4>Batas Cakupan</h4>
  <p>Khusus fitur clustering pada Snowflake; clustering BigQuery dibahas di Bab 8.</p>

  <h4>Keterkaitan</h4>
  <p>Meneruskan materi micro-partitions Bab 4 dan membantu mengurangi biaya pindaian pada Bab 15.</p>

  <h4>Kesalahan umum</h4>
  <p>Memasang clustering key pada tabel kecil (<100 GB) atau memakai kolom UUID acak yang memicu biaya automatic clustering tinggi tanpa hasil pruning.</p>

  <p><strong>Sumber:</strong> <a href="https://docs.snowflake.com/en/user-guide/tables-clustering-micropartitions">Snowflake: Micro-partitions</a>; <a href="https://docs.snowflake.com/en/user-guide/warehouses">Snowflake: Warehouses</a>.</p>

  </details>

  <details>
  <summary><h3>B. Diagnosis Query Profile: Spillage, Join Explosion, dan Pruning</h3></summary>

  <p><strong>Brief:</strong> Diagnosis Query Profile: Spillage, Join Explosion, dan Pruning — Membaca grafik eksekusi Snowflake Query Profile untuk menemukan hambatan utama performa kueri.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 5B: Membaca grafik eksekusi Snowflake Query Profile untuk menemukan hambatan utama performa kueri.</p>

  <h4>Poin bahasan</h4>
  <p>Bytes spilled to local storage, bytes spilled to remote storage, persentase `Partitions scanned / Partitions total`, serta deteksi ledakan baris pada operator Join.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Local spillage, remote spillage, pruning ratio, join cardinality explosion.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jika `Bytes spilled to remote storage > 0`, memori warehouse tidak cukup dan data meluap ke object storage yang jauh lebih lambat; naikkan ukuran warehouse satu tingkat atau perbaiki filter sebelum join.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu kueri bulanan melambat dari 20 detik menjadi 9 menit karena join tanpa kunci unik menghasilkan 400 juta baris dari 2 juta baris awal. Latihan: diagnosis 3 skenario Query Profile bermasalah.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada interpretasi profil eksekusi kueri SQL Snowflake.</p>

  <h4>Keterkaitan</h4>
  <p>Digunakan saat melakukan tuning pipeline ELT Bab 11 dan optimasi dashboard BI Bab 16.</p>

  <h4>Kesalahan umum</h4>
  <p>Langsung menaikkan ukuran virtual warehouse ke `2X-Large` untuk kueri yang sebenarnya mengalami join explosion karena kunci join duplikat.</p>

  <p><strong>Sumber:</strong> <a href="https://docs.snowflake.com/en/user-guide/tables-clustering-micropartitions">Snowflake: Micro-partitions</a>; <a href="https://docs.snowflake.com/en/user-guide/warehouses">Snowflake: Warehouses</a>.</p>

  </details>

  <details>
  <summary><h3>C. Search Optimization Service untuk Kueri Selektif</h3></summary>

  <p><strong>Brief:</strong> Search Optimization Service untuk Kueri Selektif — Mempercepat pencarian titik (point lookup) dan filter selektivitas tinggi tanpa harus mengubah urutan fisik clustering.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 5C: Mempercepat pencarian titik (point lookup) dan filter selektivitas tinggi tanpa harus mengubah urutan fisik clustering.</p>

  <h4>Poin bahasan</h4>
  <p>Struktur akses pencarian terkelola di belakang layar, perbandingan kegunaan terhadap clustering key, serta biaya pemeliharaan storage dan compute tambahan.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Search Optimization Service (SOS), point lookup, equality predicate, substring search.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Cocok bila kueri mengembalikan sebagian sangat kecil baris (mis. <0,1%) berdasarkan ID transaksi atau email pada tabel multi-terabita yang tidak di-cluster menurut kolom tersebut.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Tim layanan nasabah bank mencari satu `nomor_referensi` di antara 20 miliar baris histori transaksi dalam sub-detik berkat SOS. Latihan: putuskan antara clustering key atau SOS untuk 4 pola kueri.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada kapabilitas Search Optimization di platform Snowflake.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi strategi akses data operasional di studi kasus perbankan Bab 17.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengaktifkan Search Optimization pada tabel yang kuerinya mayoritas melakukan agregasi rentang luas tanpa filter selektif.</p>

  <p><strong>Sumber:</strong> <a href="https://docs.snowflake.com/en/user-guide/tables-clustering-micropartitions">Snowflake: Micro-partitions</a>; <a href="https://docs.snowflake.com/en/user-guide/warehouses">Snowflake: Warehouses</a>.</p>

  </details>

  <details>
  <summary><h3>D. Materialized Views dan Dynamic Tables untuk Pra-Agregasi</h3></summary>

  <p><strong>Brief:</strong> Materialized Views dan Dynamic Tables untuk Pra-Agregasi — Mempercepat metrik yang berulang kali dihitung dengan menyimpan hasil pra-agregasi yang diperbarui otomatis.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 5D: Mempercepat metrik yang berulang kali dihitung dengan menyimpan hasil pra-agregasi yang diperbarui otomatis.</p>

  <h4>Poin bahasan</h4>
  <p>Perbedaan view standar (virtual), materialized view (satu tabel dasar, rewrite otomatis oleh optimizer), dan dynamic table untuk pipeline transformasi deklaratif.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Standard view, materialized view, query rewrite, lag target.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung trade-off: jika biaya refresh berkala lebih rendah daripada penghematan total kredit dari ratusan eksekusi kueri BI harian, maka pra-agregasi bernilai ekonomis positif.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Ringkasan KPI transaksi per jam per kanal perbankan di-refresh berkala sehingga dashboard eksekutif tidak memindai tabel atomik miliaran baris setiap 5 menit. Latihan: tentukan jenis view terbaik untuk 3 kasus pelaporan.</p>

  <h4>Batas Cakupan</h4>
  <p>Mencakup objek pra-agregasi SQL pada data warehouse.</p>

  <h4>Keterkaitan</h4>
  <p>Berhubungan erat dengan pola ELT di Bab 11 dan serving BI di Bab 16.</p>

  <h4>Kesalahan umum</h4>
  <p>Membuat materialized view di atas tabel yang berubah setiap beberapa detik sehingga biaya pemeliharaan melebihi biaya kueri langsung.</p>

  <p><strong>Sumber:</strong> <a href="https://docs.snowflake.com/en/user-guide/tables-clustering-micropartitions">Snowflake: Micro-partitions</a>; <a href="https://docs.snowflake.com/en/user-guide/warehouses">Snowflake: Warehouses</a>.</p>

  </details>

  <details>
  <summary><h3>E. Strategi Tuning SQL Khusus Mesin Kolumnar Snowflake</h3></summary>

  <p><strong>Brief:</strong> Strategi Tuning SQL Khusus Mesin Kolumnar Snowflake — Menerapkan pola penulisan SQL yang bersih dan ramah optimizer agar eksekusi tetap paralel dan hemat memori.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 5E: Menerapkan pola penulisan SQL yang bersih dan ramah optimizer agar eksekusi tetap paralel dan hemat memori.</p>

  <h4>Poin bahasan</h4>
  <p>Menghindari `SELECT *`, memanfaatkan `QUALIFY` untuk deduplikasi window function, CTE yang tepat, serta penyederhanaan subquery korelasi.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>`QUALIFY`, window function (`ROW_NUMBER`), `UNION ALL` vs `UNION`, early aggregation.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Ganti pola `SELECT DISTINCT` lebar atau subquery bertingkat dengan `QUALIFY ROW_NUMBER() OVER (PARTITION BY id ORDER BY updated_at DESC) = 1` agar pemangkasan baris terjadi langsung setelah pengurutan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Mengganti `UNION` dengan `UNION ALL` ketika dua sumber sudah pasti disjoint menghilangkan tahap sort-deduplication yang memakan memori besar. Latihan: refaktor 3 kueri lambat menjadi pola kolumnar efisien.</p>

  <h4>Batas Cakupan</h4>
  <p>Berfokus pada penulisan SQL analitik Snowflake; dialek BigQuery dibahas di Bab 9.</p>

  <h4>Keterkaitan</h4>
  <p>Diterapkan pada tahap Silver-to-Gold ELT di Bab 11.</p>

  <h4>Kesalahan umum</h4>
  <p>Menulis `ORDER BY` di dalam CTE perantara atau view tanpa `LIMIT` sehingga memaksa pengurutan global yang mahal dan tidak perlu.</p>

  <p><strong>Sumber:</strong> <a href="https://docs.snowflake.com/en/user-guide/tables-clustering-micropartitions">Snowflake: Micro-partitions</a>; <a href="https://docs.snowflake.com/en/user-guide/warehouses">Snowflake: Warehouses</a>.</p>

  </details>

</details>

<details>
<summary><h2>Bab 6: Perlindungan Data, Time Travel, dan Zero-Copy Cloning di Snowflake</h2></summary>

<p><strong>Catatan:</strong> Menjaga ketersediaan dan ketahanan data melalui fitur Time Travel, Fail-safe, cloning berbasis metadata, serta otomatisasi CDC.</p>

  <details>
  <summary><h3>A. Arsitektur Time Travel dan Konfigurasi Retensi</h3></summary>

  <p><strong>Brief:</strong> Arsitektur Time Travel dan Konfigurasi Retensi — Mengakses, membandingkan, dan memulihkan keadaan tabel historis akibat kesalahan pengguna atau bug pipeline.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 6A: Mengakses, membandingkan, dan memulihkan keadaan tabel historis akibat kesalahan pengguna atau bug pipeline.</p>

  <h4>Poin bahasan</h4>
  <p>Periode retensi 0–1 hari pada edisi Standard hingga 90 hari pada edisi Enterprise ke atas, sintaks `AT`/`BEFORE`, dan `UNDROP TABLE`.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>`DATA_RETENTION_TIME_IN_DAYS`, Time Travel, `UNDROP`, query ID snapshot.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Sintaks pemulihan: `SELECT * FROM t AT(OFFSET => -3600);` atau `CREATE TABLE t_pulih CLONE t BEFORE(STATEMENT => '<query_id>');`. Biaya penyimpanan mencakup seluruh micro-partition lama yang masih ditahan selama jendela retensi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Job ELT keliru menjalankan `DELETE` tanpa klausa `WHERE` pada tabel `dim_nasabah`; tim memulihkan keadaan 10 menit sebelumnya dalam hitungan detik menggunakan `BEFORE(STATEMENT => ...)`. Latihan: hitung tambahan biaya penyimpanan bila 20% tabel 10 TB berubah harian dengan retensi 30 hari.</p>

  <h4>Batas Cakupan</h4>
  <p>Fitur spesifik berdasarkan dokumentasi resmi Snowflake Data Availability.</p>

  <h4>Keterkaitan</h4>
  <p>Berkaitan langsung dengan keamanan operasional dan audit data pada Bab 14.</p>

  <h4>Kesalahan umum</h4>
  <p>Menetapkan retensi 90 hari pada tabel staging sementara yang terus di-truncate dan di-reload harian sehingga biaya storage historis membengkak.</p>

  <p><strong>Sumber:</strong> <a href="https://docs.snowflake.com/en/user-guide/data-availability">Snowflake: Data Availability</a>; <a href="https://docs.snowflake.com/en/user-guide/tables-clustering-micropartitions">Snowflake: Micro-partitions</a>.</p>

  </details>

  <details>
  <summary><h3>B. Fail-Safe dan Perbedaan Tabel Permanent, Transient, dan Temporary</h3></summary>

  <p><strong>Brief:</strong> Fail-Safe dan Perbedaan Tabel Permanent, Transient, dan Temporary — Memilih tipe tabel yang sesuai agar perlindungan bencana selaras dengan anggaran penyimpanan.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 6B: Memilih tipe tabel yang sesuai agar perlindungan bencana selaras dengan anggaran penyimpanan.</p>

  <h4>Poin bahasan</h4>
  <p>Periode Fail-safe 7 hari yang tidak dapat dikonfigurasi untuk tabel Permanent, versus 0 hari Fail-safe untuk Transient dan Temporary.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Fail-safe (7 hari), Permanent table, Transient table, Temporary table.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Total retensi penyimpanan maksimum tabel Permanent = `DATA_RETENTION_TIME_IN_DAYS` + 7 hari Fail-safe. Gunakan tabel `TRANSIENT` untuk data staging/intermediate yang dapat dibangun ulang dari sumber.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Memindahkan 40 TB tabel staging harian dari `PERMANENT` ke `TRANSIENT` memangkas seluruh biaya penyimpanan Fail-safe 7 hari tanpa menurunkan kemampuan pemulihan. Latihan: klasifikasikan 8 tabel warehouse ke tipe tabel optimal.</p>

  <h4>Batas Cakupan</h4>
  <p>Merujuk langsung pada kebijakan resmi penyimpanan dan ketersediaan data Snowflake.</p>

  <h4>Keterkaitan</h4>
  <p>Berdampak langsung pada optimasi FinOps penyimpanan di Bab 15.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira pengguna dapat mengkueri data di dalam periode Fail-safe secara mandiri seperti halnya Time Travel.</p>

  <p><strong>Sumber:</strong> <a href="https://docs.snowflake.com/en/user-guide/data-availability">Snowflake: Data Availability</a>; <a href="https://docs.snowflake.com/en/user-guide/tables-clustering-micropartitions">Snowflake: Micro-partitions</a>.</p>

  </details>

  <details>
  <summary><h3>C. Zero-Copy Cloning untuk Dev, QA, dan Pengujian Rilis</h3></summary>

  <p><strong>Brief:</strong> Zero-Copy Cloning untuk Dev, QA, dan Pengujian Rilis — Membuat salinan instan basis data, skema, atau tabel besar tanpa menggandakan penyimpanan fisik.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 6C: Membuat salinan instan basis data, skema, atau tabel besar tanpa menggandakan penyimpanan fisik.</p>

  <h4>Poin bahasan</h4>
  <p>Penyalinan penunjuk metadata ke micro-partition yang sama, copy-on-write saat ada perubahan pada klon atau sumber, serta isolasi hak akses.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Zero-copy clone, copy-on-write storage divergence, metadata pointer.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pada saat pembuatan ($t=0$), ukuran penyimpanan tambahan klon $\Delta S = 0$. Seiring pembaruan sebesar $f$ pada klon, penyimpanan tambahan tumbuh proporsional hanya untuk micro-partition yang dimodifikasi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebelum menjalankan migrasi skema besar akhir pekan, tim membuat `CLONE prod_dw` ke `qa_dw` dalam 3 detik untuk pengujian penuh dengan volume realistis. Latihan: susun SOP rilis CI/CD berbasis zero-copy clone dan swap skema.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada fitur zero-copy cloning Snowflake.</p>

  <h4>Keterkaitan</h4>
  <p>Membantu pengujian mutu otomatis Bab 13 dan kontrol akses lingkungan non-produksi Bab 14.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa menghapus klon pengujian setelah selesai sehingga divergensi data harian lama-kelamaan memakan ruang penyimpanan setara produksi.</p>

  <p><strong>Sumber:</strong> <a href="https://docs.snowflake.com/en/user-guide/data-availability">Snowflake: Data Availability</a>; <a href="https://docs.snowflake.com/en/user-guide/tables-clustering-micropartitions">Snowflake: Micro-partitions</a>.</p>

  </details>

  <details>
  <summary><h3>D. Streams dan Tasks untuk Change Data Capture (CDC) Internal</h3></summary>

  <p><strong>Brief:</strong> Streams dan Tasks untuk Change Data Capture (CDC) Internal — Mengotomatiskan pemrosesan inkremental di dalam Snowflake menggunakan pelacakan perubahan tabel dan penjadwalan task.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 6D: Mengotomatiskan pemrosesan inkremental di dalam Snowflake menggunakan pelacakan perubahan tabel dan penjadwalan task.</p>

  <h4>Poin bahasan</h4>
  <p>Jenis stream (standard, append-only), konsumsi offset stream di dalam transaksi DML, dan rantai DAG Task tanpa server (serverless tasks).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Stream offset, `METADATA$ACTION`, `METADATA$ISUPDATE`, Task DAG.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Stream hanya maju (advance) ketika dikonsumsi oleh pernyataan DML yang sukses; gunakan `WHEN SYSTEM$STREAM_HAS_DATA('s_nama')` pada definisi Task agar warehouse tidak menyala saat tidak ada data baru.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Alur staging-ke-mart memproses hanya baris yang masuk atau berubah sejak eksekusi terakhir tiap 15 menit tanpa pemindaian penuh tabel sumber. Latihan: rancang DAG 3 Task dengan kondisi stream.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada CDC internal antar tabel Snowflake, bukan broker streaming eksternal.</p>

  <h4>Keterkaitan</h4>
  <p>Mendukung arsitektur ELT inkremental Bab 11.</p>

  <h4>Kesalahan umum</h4>
  <p>Membiarkan stream tidak dikonsumsi melewati batas retensi data tabel sehingga stream menjadi stale dan harus dibuat ulang.</p>

  <p><strong>Sumber:</strong> <a href="https://docs.snowflake.com/en/user-guide/data-availability">Snowflake: Data Availability</a>; <a href="https://docs.snowflake.com/en/user-guide/tables-clustering-micropartitions">Snowflake: Micro-partitions</a>.</p>

  </details>

  <details>
  <summary><h3>E. Strategi Pemulihan Bencana, Replikasi Lintas Region, dan Biaya Historis</h3></summary>

  <p><strong>Brief:</strong> Strategi Pemulihan Bencana, Replikasi Lintas Region, dan Biaya Historis — Merancang kontinuitas bisnis lintas region awan dengan target RPO dan RTO yang terukur.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 6E: Merancang kontinuitas bisnis lintas region awan dengan target RPO dan RTO yang terukur.</p>

  <h4>Poin bahasan</h4>
  <p>Replikasi basis data asinkron, failover group lintas region atau lintas penyedia cloud, serta perhitungan trade-off latensi replikasi terhadap biaya.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>RPO (Recovery Point Objective), RTO (Recovery Time Objective), failover group.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Catat biaya ganda penyimpanan pada region sekunder serta biaya komputasi transfer replikasi berkala. Jadwal replikasi 10 menit memberi RPO sekitar 10–15 menit dengan biaya komputasi lebih tinggi dibanding replikasi per jam.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Bank berizin OJK menyiapkan replikasi baca lintas region agar laporan risiko tetap tersedia bila region utama mengalami gangguan besar. Latihan: susun tabel target RPO/RTO untuk 3 tingkat kekritisan data mart.</p>

  <h4>Batas Cakupan</h4>
  <p>Mencakup konsep replikasi dan pemulihan bencana pada tingkat data warehouse SQL.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi tata kelola keandalan dan kepatuhan regulasi perbankan di Bab 14 dan Bab 17.</p>

  <h4>Kesalahan umum</h4>
  <p>Tidak pernah menguji prosedur failover ke region sekunder sehingga skrip koneksi BI gagal saat insiden nyata terjadi.</p>

  <p><strong>Sumber:</strong> <a href="https://docs.snowflake.com/en/user-guide/data-availability">Snowflake: Data Availability</a>; <a href="https://docs.snowflake.com/en/user-guide/tables-clustering-micropartitions">Snowflake: Micro-partitions</a>.</p>

  </details>

</details>

<details>
<summary><h2>Bab 7: Arsitektur BigQuery: Dremel, Colossus, Jupiter, dan Borg</h2></summary>

<p><strong>Catatan:</strong> Menguraikan bagaimana Google BigQuery menghadirkan eksekusi SQL serverless berskala petabita tanpa pengelolaan server atau indeks manual.</p>

  <details>
  <summary><h3>A. Pohon Eksekusi Dremel dan Shuffling Terdistribusi</h3></summary>

  <p><strong>Brief:</strong> Pohon Eksekusi Dremel dan Shuffling Terdistribusi — Memahami pemrosesan paralel massif pada arsitektur serverless tree Dremel.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 7A: Memahami pemrosesan paralel massif pada arsitektur serverless tree Dremel.</p>

  <h4>Poin bahasan</h4>
  <p>Pembagian kueri ke root server, mixer, dan ribuan leaf node; pemrosesan in-memory shuffle tier terpisah untuk join dan agregasi berskala besar.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Dremel serving tree, leaf node, mixer, in-memory shuffle layer.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pola eksekusi membagi pemindaian $N$ byte ke $M$ slot pekerja paralel: $T_{\text{scan}} \approx \frac{N}{M \cdot \text{BW}_{\text{slot}}}$, di luar latensi koordinasi pohon dan shuffle antar tahap.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Agregasi log jaringan telco 500 GB dipecah oleh ribuan slot Dremel sehingga selesai dalam hitungan detik tanpa perlu menyalakan klaster terlebih dahulu. Latihan: jelaskan perbedaan bottleneck tahap scan dan tahap shuffle.</p>

  <h4>Batas Cakupan</h4>
  <p>Berfokus pada arsitektur resmi BigQuery berdasarkan dokumentasi Google Cloud.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi konteks wajib bagi strategi partitioning/clustering Bab 8 dan optimasi slot Bab 9.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengasumsikan BigQuery bekerja seperti server basis data tunggal yang memerlukan penyesuaian parameter buffer pool manual.</p>

  <p><strong>Sumber:</strong> <a href="https://cloud.google.com/blog/products/data-analytics/new-blog-series-bigquery-explained-overview">BigQuery Explained</a>; <a href="https://docs.cloud.google.com/bigquery/docs/partitioned-tables">BigQuery: Partitioned Tables</a>.</p>

  </details>

  <details>
  <summary><h3>B. Penyimpanan Colossus dan Format Kolumnar Capacitor</h3></summary>

  <p><strong>Brief:</strong> Penyimpanan Colossus dan Format Kolumnar Capacitor — Menjelaskan ketahanan penyimpanan terdistribusi Google serta efisiensi struktur file Capacitor.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 7B: Menjelaskan ketahanan penyimpanan terdistribusi Google serta efisiensi struktur file Capacitor.</p>

  <h4>Poin bahasan</h4>
  <p>Replikasi lintas domain kegagalan di Colossus, kompresi kolumnar Capacitor, serta dukungan kolom `STRUCT` dan `ARRAY` (nested/repeated) bawaan.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Colossus, Capacitor, nested & repeated fields (`STRUCT`, `ARRAY`), durability.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Menyimpan detail item struk sebagai `ARRAY<STRUCT<sku, qty, harga>>` di dalam tabel pesanan menghindari join mahal sekaligus mempertahankan keunggulan pemindaian kolumnar saat field diakses.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Event transaksi e-commerce direpresentasikan secara denormalisasi menggunakan `ARRAY<STRUCT>` sehingga kueri jumlah pesanan per pelanggan tidak perlu menyentuh array item. Latihan: ubah desain tabel header-detail menjadi skema nested.</p>

  <h4>Batas Cakupan</h4>
  <p>Membahas skema nested/repeated SQL di BigQuery, bukan penyimpanan dokumen NoSQL independen.</p>

  <h4>Keterkaitan</h4>
  <p>Berhubungan erat dengan materi format kolumnar Bab 3 dan partitioning Bab 8.</p>

  <h4>Kesalahan umum</h4>
  <p>Melakukan `UNNEST` di awal kueri terhadap array besar sebelum menerapkan filter tanggal sehingga volume data yang diproses meledak.</p>

  <p><strong>Sumber:</strong> <a href="https://cloud.google.com/blog/products/data-analytics/new-blog-series-bigquery-explained-overview">BigQuery Explained</a>; <a href="https://docs.cloud.google.com/bigquery/docs/partitioned-tables">BigQuery: Partitioned Tables</a>.</p>

  </details>

  <details>
  <summary><h3>C. Jaringan Jupiter dan Orkestrasi Komputasi Borg</h3></summary>

  <p><strong>Brief:</strong> Jaringan Jupiter dan Orkestrasi Komputasi Borg — Memahami peran jaringan berkecepatan tinggi dan orkestrasi kontainer dalam memisahkan komputasi dari penyimpanan.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 7C: Memahami peran jaringan berkecepatan tinggi dan orkestrasi kontainer dalam memisahkan komputasi dari penyimpanan.</p>

  <h4>Poin bahasan</h4>
  <p>Bandwidth petabit/detik jaringan Jupiter yang menghilangkan bottleneck transfer storage-ke-compute serta isolasi tugas dinamis oleh Borg.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Jupiter fabric, Borg cluster manager, decoupled compute-storage.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kecepatan baca agregat tidak lagi dibatasi oleh kapasitas disk lokal tiap server, melainkan oleh alokasi slot dan bandwidth jaringan antar rak.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Saat tim analitik menjalankan backfill 2 tahun secara mendadak, Borg mengalokasikan pekerja komputasi baru di rak yang berbeda yang membaca blok Capacitor langsung melalui jaringan Jupiter. Latihan: bandingkan batasan arsitektur MPP lokal versus Jupiter-Colossus.</p>

  <h4>Batas Cakupan</h4>
  <p>Berfokus pada gambaran arsitektur resmi BigQuery untuk pemrosesan OLAP.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi perbandingan arsitektur terhadap Snowflake (Bab 4) dan Redshift (Bab 10).</p>

  <h4>Kesalahan umum</h4>
  <p>Berupaya mengoptimalkan lokasi disk fisik seperti pada sistem shared-nothing tradisional padahal penyimpanan Colossus sudah sepenuhnya terkelola.</p>

  <p><strong>Sumber:</strong> <a href="https://cloud.google.com/blog/products/data-analytics/new-blog-series-bigquery-explained-overview">BigQuery Explained</a>; <a href="https://docs.cloud.google.com/bigquery/docs/partitioned-tables">BigQuery: Partitioned Tables</a>.</p>

  </details>

  <details>
  <summary><h3>D. Model Komputasi: On-Demand vs BigQuery Editions (Capacity)</h3></summary>

  <p><strong>Brief:</strong> Model Komputasi: On-Demand vs BigQuery Editions (Capacity) — Memilih model penagihan komputasi BigQuery yang paling hemat berdasarkan pola pemakaian byte dan slot.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 7D: Memilih model penagihan komputasi BigQuery yang paling hemat berdasarkan pola pemakaian byte dan slot.</p>

  <h4>Poin bahasan</h4>
  <p>Penagihan on-demand berbasis byte terproses (TiB scanned) versus reservasi kapasitas slot (`Standard`, `Enterprise`, `Enterprise Plus`) dengan autoscaling.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>On-demand bytes billed, BigQuery slot, capacity autoscaling, baseline & max slots.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan biaya bulanan: $\text{Biaya}_{\text{od}} = B_{\text{TiB}} \cdot p_{\text{TiB}}$ terhadap $\text{Biaya}_{\text{cap}} = \sum (\text{slot\_jam}_t \cdot p_{\text{slot\_jam}})$. Workload stabil sepanjang hari biasanya lebih hemat memakai kapasitas slot.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Perusahaan dengan ribuan kueri kecil berulang memindai 120 TB per bulan; memindahkannya ke reservasi kapasitas autoscaling menekan lonjakan tagihan tak terduga. Latihan: hitung titik impas antara model on-demand dan reservasi slot.</p>

  <h4>Batas Cakupan</h4>
  <p>Mengacu pada konsep resmi penagihan BigQuery tanpa menyertakan tarif dinamis regional yang dapat berubah.</p>

  <h4>Keterkaitan</h4>
  <p>Ditelusuri lebih lanjut pada tata kelola FinOps Bab 15.</p>

  <h4>Kesalahan umum</h4>
  <p>Membiarkan pengguna ad-hoc memakai proyek on-demand tanpa batas maksimum `maximum_bytes_billed` sehingga satu kueri salah filter menghabiskan anggaran bulanan.</p>

  <p><strong>Sumber:</strong> <a href="https://cloud.google.com/blog/products/data-analytics/new-blog-series-bigquery-explained-overview">BigQuery Explained</a>; <a href="https://docs.cloud.google.com/bigquery/docs/partitioned-tables">BigQuery: Partitioned Tables</a>.</p>

  </details>

  <details>
  <summary><h3>E. Dataset, Region, Multi-Region, dan Manajemen Penyimpanan</h3></summary>

  <p><strong>Brief:</strong> Dataset, Region, Multi-Region, dan Manajemen Penyimpanan — Menentukan lokasi penyimpanan dataset yang tepat untuk latensi, ketersediaan, serta kepatuhan residensi data.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 7E: Menentukan lokasi penyimpanan dataset yang tepat untuk latensi, ketersediaan, serta kepatuhan residensi data.</p>

  <h4>Poin bahasan</h4>
  <p>Perbedaan lokasi regional (mis. `asia-southeast2` Jakarta) versus multi-region (`US`, `EU`), serta diskon otomatis active storage ke long-term storage setelah 90 hari tidak dimodifikasi.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Regional dataset, multi-region dataset, active storage, long-term storage (90 hari).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Setiap partisi atau tabel yang tidak mengalami modifikasi selama 90 hari berturut-turut otomatis beralih ke kategori biaya long-term storage tanpa mengubah kinerja atau ketersediaan baca.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Instansi perbankan dan telekomunikasi Indonesia memilih region `asia-southeast2` (Jakarta) untuk memenuhi kepatuhan residensi data nasional sekaligus menekan latensi ke layanan awan lokal. Latihan: audit dampak modifikasi kecil yang mereset argo 90 hari.</p>

  <h4>Batas Cakupan</h4>
  <p>Membahas tata letak region dataset BigQuery untuk kepatuhan data warehouse SQL.</p>

  <h4>Keterkaitan</h4>
  <p>Berlanjut langsung ke perancangan partisi tabel di Bab 8 dan kepatuhan regulasi Bab 14 & 17.</p>

  <h4>Kesalahan umum</h4>
  <p>Membuat satu dataset di region berbeda dengan sistem sumber sehingga proses join lintas lokasi gagal dan transfer lintas region berbiaya tinggi.</p>

  <p><strong>Sumber:</strong> <a href="https://cloud.google.com/blog/products/data-analytics/new-blog-series-bigquery-explained-overview">BigQuery Explained</a>; <a href="https://docs.cloud.google.com/bigquery/docs/partitioned-tables">BigQuery: Partitioned Tables</a>.</p>

  </details>

</details>

<details>
<summary><h2>Bab 8: Partitioning dan Clustering di BigQuery</h2></summary>

<p><strong>Catatan:</strong> Mengoptimalkan penghematan byte pindaian dan waktu eksekusi BigQuery melalui kombinasi partitioning dan clustering yang presisi.</p>

  <details>
  <summary><h3>A. Jenis Partitioned Tables: Ingestion-Time, Time-Unit, dan Integer-Range</h3></summary>

  <p><strong>Brief:</strong> Jenis Partitioned Tables: Ingestion-Time, Time-Unit, dan Integer-Range — Memilih strategi partisi yang selaras dengan pola filter utama dan batasan resmi BigQuery.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 8A: Memilih strategi partisi yang selaras dengan pola filter utama dan batasan resmi BigQuery.</p>

  <h4>Poin bahasan</h4>
  <p>Partisi berbasis waktu masuk (`_PARTITIONTIME`), kolom `DATE`/`DATETIME`/`TIMESTAMP` (jam, hari, bulan, tahun), serta rentang bilangan bulat (`RANGE_BUCKET`).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Ingestion-time partitioning, time-unit column partitioning, integer-range partitioning, batas 4.000 partisi per tabel.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rencanakan granularitas agar total partisi tidak melampaui batas platform (mis. 4.000 partisi per tabel pada dokumentasi standar): 10 tahun histori harian $\approx 3.650$ partisi masih aman, tetapi 10 tahun histori per jam melebihi batas sehingga harus memakai harian atau bulanan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Tabel `fact_transaksi_harian` dipartisi menurut `DATE(tgl_transaksi)` dengan `require_partition_filter = TRUE` agar setiap kueri wajib menyertakan filter tanggal. Latihan: pilih jenis partisi untuk 5 tabel dengan rentang histori 1–15 tahun.</p>

  <h4>Batas Cakupan</h4>
  <p>Merujuk langsung pada dokumentasi resmi Google BigQuery partitioned tables.</p>

  <h4>Keterkaitan</h4>
  <p>Dasar optimasi biaya pindaian sebelum menambahkan clustering pada subbab berikutnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Memilih partisi per jam untuk data histori multi-tahun sehingga menabrak batas maksimum partisi tabel.</p>

  <p><strong>Sumber:</strong> <a href="https://docs.cloud.google.com/bigquery/docs/partitioned-tables">BigQuery: Partitioned Tables</a>; <a href="https://docs.cloud.google.com/bigquery/docs/clustered-tables">BigQuery: Clustered Tables</a>; <a href="https://docs.cloud.google.com/bigquery/docs/creating-clustered-tables">BigQuery: Creating Clustered Tables</a>.</p>

  </details>

  <details>
  <summary><h3>B. Mekanisme Partition Pruning dan Estimasi Bytes Billed</h3></summary>

  <p><strong>Brief:</strong> Mekanisme Partition Pruning dan Estimasi Bytes Billed — Memastikan predikat filter benar-benar memangkas partisi sebelum kueri dieksekusi dan menagih byte.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 8B: Memastikan predikat filter benar-benar memangkas partisi sebelum kueri dieksekusi dan menagih byte.</p>

  <h4>Poin bahasan</h4>
  <p>Penggunaan dry-run validator, perbedaan estimasi static pruning terhadap dynamic pruning, serta peran `require_partition_filter`.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Partition pruning, `maximum_bytes_billed`, dry run, `require_partition_filter`.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Saat memakai filter pada kolom `TIMESTAMP` bertipe partisi harian, hindari `FORMAT_DATE` atau cast rumit; gunakan ekspresi rentang langsung `tgl_ts >= '2026-01-01' AND tgl_ts < '2026-02-01'`. Periksa hasil estimasi byte sebelum menjalankan kueri mahal.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Mengubah kueri tanpa filter tanggal pada tabel 20 TB menjadi filter 30 hari terakhir memangkas byte yang ditagih sebesar $\sim 99\%$. Latihan: verifikasi perubahan estimasi bytes billed melalui 3 variasi klausa WHERE.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada perilaku pruning SQL BigQuery.</p>

  <h4>Keterkaitan</h4>
  <p>Berkaitan langsung dengan pengendalian biaya ad-hoc Bab 15.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan fungsi pembungkus seperti `EXTRACT(YEAR FROM tgl)` di klausa WHERE sehingga BigQuery gagal memangkas partisi dan memindai seluruh tabel.</p>

  <p><strong>Sumber:</strong> <a href="https://docs.cloud.google.com/bigquery/docs/partitioned-tables">BigQuery: Partitioned Tables</a>; <a href="https://docs.cloud.google.com/bigquery/docs/clustered-tables">BigQuery: Clustered Tables</a>; <a href="https://docs.cloud.google.com/bigquery/docs/creating-clustered-tables">BigQuery: Creating Clustered Tables</a>.</p>

  </details>

  <details>
  <summary><h3>C. Cara Kerja Clustered Tables dan Batas Kolom Clustering</h3></summary>

  <p><strong>Brief:</strong> Cara Kerja Clustered Tables dan Batas Kolom Clustering — Mengelompokkan data secara otomatis di dalam setiap partisi berdasarkan urutan hingga 4 kolom untuk mempercepat filter dan agregasi.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 8C: Mengelompokkan data secara otomatis di dalam setiap partisi berdasarkan urutan hingga 4 kolom untuk mempercepat filter dan agregasi.</p>

  <h4>Poin bahasan</h4>
  <p>Pengurutan blok internal berbasis hingga 4 kolom clustering, automatic re-clustering tanpa biaya komputasi pengguna, serta sinergi filter berurutan.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Clustered table (maks 4 kolom), block pruning, automatic re-clustering.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Letakkan kolom dengan frekuensi filter tertinggi dan selektivitas besar di posisi 1, diikuti kolom yang sering digabungkan dalam `WHERE` atau `GROUP BY` di posisi 2–4.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Tabel `cdr_harian` dipartisi `tanggal` lalu di-cluster oleh `(kode_provinsi, kode_layanan, id_pelanggan)`. Kueri yang memfilter `tanggal` dan `kode_provinsi` memangkas blok jauh lebih kecil dibanding partisi saja. Latihan: urutkan 4 kandidat kolom clustering untuk tabel penjualan bank.</p>

  <h4>Batas Cakupan</h4>
  <p>Mengacu pada dokumentasi resmi BigQuery clustered tables.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi materi partitioning subbab A dan perbandingan dengan clustering Snowflake di Bab 5.</p>

  <h4>Kesalahan umum</h4>
  <p>Meletakkan kolom yang jarang difilter di urutan pertama daftar clustering sehingga kueri yang hanya memfilter kolom ketiga gagal memperoleh manfaat pruning.</p>

  <p><strong>Sumber:</strong> <a href="https://docs.cloud.google.com/bigquery/docs/partitioned-tables">BigQuery: Partitioned Tables</a>; <a href="https://docs.cloud.google.com/bigquery/docs/clustered-tables">BigQuery: Clustered Tables</a>; <a href="https://docs.cloud.google.com/bigquery/docs/creating-clustered-tables">BigQuery: Creating Clustered Tables</a>.</p>

  </details>

  <details>
  <summary><h3>D. Kombinasi Partitioning dan Clustering pada Tabel Skala Besar</h3></summary>

  <p><strong>Brief:</strong> Kombinasi Partitioning dan Clustering pada Tabel Skala Besar — Merancang strategi hibrida partisi-plus-klaster untuk menghadapi tabel puluhan terabita sekaligus menjaga ukuran tiap partisi tetap sehat.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 8D: Merancang strategi hibrida partisi-plus-klaster untuk menghadapi tabel puluhan terabita sekaligus menjaga ukuran tiap partisi tetap sehat.</p>

  <h4>Poin bahasan</h4>
  <p>Risiko over-partitioning (banyak partisi kecil < 1 GB), pilihan partisi bulanan plus clustering tanggal, dan efisiensi pemindaian.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Over-partitioning, coarse partitioning + fine clustering, block size efficiency.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jika volume harian hanya 200 MB, partisi harian menciptakan ribuan partisi terlalu kecil; gunakan partisi bulanan (~6 GB/partisi) lalu cluster berdasarkan `(tgl_trx, kategori)` untuk tetap mendapat efisiensi blok sekaligus pruning cepat.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Startup pembayaran memiliki 100 juta baris per tahun (~50 GB total); partisi bulanan dengan clustering `(merchant_id, status_trx)` lebih optimal daripada partisi harian. Latihan: desain kombinasi partisi dan klaster untuk 3 skala tabel (50 GB, 5 TB, 200 TB).</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada desain fisik tabel BigQuery.</p>

  <h4>Keterkaitan</h4>
  <p>Menunjang desain pipeline ELT Bab 11 dan arsitektur CDR telco Bab 18.</p>

  <h4>Kesalahan umum</h4>
  <p>Membuat partisi terlalu halus tanpa memeriksa ukuran fisik per partisi sehingga biaya metadata meningkat dan pruning blok menjadi kurang efektif.</p>

  <p><strong>Sumber:</strong> <a href="https://docs.cloud.google.com/bigquery/docs/partitioned-tables">BigQuery: Partitioned Tables</a>; <a href="https://docs.cloud.google.com/bigquery/docs/clustered-tables">BigQuery: Clustered Tables</a>; <a href="https://docs.cloud.google.com/bigquery/docs/creating-clustered-tables">BigQuery: Creating Clustered Tables</a>.</p>

  </details>

  <details>
  <summary><h3>E. Pemantauan Efektivitas Partisi dan Re-Clustering pada Produksi</h3></summary>

  <p><strong>Brief:</strong> Pemantauan Efektivitas Partisi dan Re-Clustering pada Produksi — Mengaudit pemakaian kueri nyata lewat `INFORMATION_SCHEMA` untuk memastikan konfigurasi partisi dan klaster masih relevan.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 8E: Mengaudit pemakaian kueri nyata lewat `INFORMATION_SCHEMA` untuk memastikan konfigurasi partisi dan klaster masih relevan.</p>

  <h4>Poin bahasan</h4>
  <p>Pemanfaatan `INFORMATION_SCHEMA.JOBS` dan `INFORMATION_SCHEMA.PARTITIONS`, deteksi kueri yang memindai penuh, serta jadwal peninjauan ulang skema.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>`INFORMATION_SCHEMA.JOBS`, `total_bytes_billed`, `total_slot_ms`, partition skew.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung rasio efisiensi bulanan: $\eta = 1 - \frac{\text{avg\_bytes\_scanned}}{\text{table\_total\_bytes}}$. Audit 20 kueri penyumbang byte/slot terbesar setiap minggu untuk menemukan kandidat clustering baru.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Setelah tim bisnis meluncurkan fitur segmentasi wilayah baru, audit `JOBS` menunjukkan 65% kueri kini memfilter `kode_area`; menambahkan kolom tersebut ke cluster memangkas total byte bulanan secara signifikan. Latihan: tulis kueri audit top-10 tabel paling mahal di `INFORMATION_SCHEMA`.</p>

  <h4>Batas Cakupan</h4>
  <p>Berlaku pada ekosistem metadata BigQuery SQL.</p>

  <h4>Keterkaitan</h4>
  <p>Terhubung langsung dengan dashboard FinOps Bab 15.</p>

  <h4>Kesalahan umum</h4>
  <p>Menetapkan strategi partisi dan klaster sekali di awal proyek lalu tidak pernah meninjau ulang ketika pola kueri bisnis berubah.</p>

  <p><strong>Sumber:</strong> <a href="https://docs.cloud.google.com/bigquery/docs/partitioned-tables">BigQuery: Partitioned Tables</a>; <a href="https://docs.cloud.google.com/bigquery/docs/clustered-tables">BigQuery: Clustered Tables</a>; <a href="https://docs.cloud.google.com/bigquery/docs/creating-clustered-tables">BigQuery: Creating Clustered Tables</a>.</p>

  </details>

</details>

<details>
<summary><h2>Bab 9: Optimasi Kueri, Materialized Views, dan BI Engine di BigQuery</h2></summary>

<p><strong>Catatan:</strong> Menyempurnakan efisiensi komputasi kueri BigQuery melalui pembacaan Execution Graph, reduksi shuffle, fungsi aproksimasi, dan akselerasi in-memory.</p>

  <details>
  <summary><h3>A. Membaca Query Execution Details dan Stage Contention</h3></summary>

  <p><strong>Brief:</strong> Membaca Query Execution Details dan Stage Contention — Mendiagnosis bottleneck tahap eksekusi BigQuery melalui metrik wait, read, compute, dan write.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 9A: Mendiagnosis bottleneck tahap eksekusi BigQuery melalui metrik wait, read, compute, dan write.</p>

  <h4>Poin bahasan</h4>
  <p>Identifikasi ketidakseimbangan pekerja (data skew), batas shuffle spilling ke disk, dan lonjakan rasio `records_read` terhadap `records_written`.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Execution graph, slot time ms, data skew, repartition stage.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Amati rasio waktu `wait` dan `compute`: jika satu pekerja membutuhkan waktu 10x lebih lama dari rata-rata, besar kemungkinan terjadi skew pada kunci `JOIN` atau `GROUP BY` (misalnya nilai `NULL` atau akun sistem raksasa).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Kueri agregasi `GROUP BY id_user` melambat drastis karena 18% transaksi berasal dari nilai `id_user = 'GUEST'`; memisahkan nilai khusus sebelum join menyelesaikan bottleneck skew. Latihan: uraikan 4 indikator utama pada tab Execution Details.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada diagnostik mesin kueri BigQuery.</p>

  <h4>Keterkaitan</h4>
  <p>Berpasangan dengan pembahasan Query Profile Snowflake di Bab 5.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira durasi wall-clock tinggi selalu berarti kekurangan slot padahal penyebab sebenarnya adalah satu kunci skew ekstrem.</p>

  <p><strong>Sumber:</strong> <a href="https://cloud.google.com/blog/products/data-analytics/new-blog-series-bigquery-explained-overview">BigQuery Explained</a>; <a href="https://docs.cloud.google.com/bigquery/docs/clustered-tables">BigQuery: Clustered Tables</a>.</p>

  </details>

  <details>
  <summary><h3>B. Fungsi Aproksimasi (`APPROX_COUNT_DISTINCT`) dan HyperLogLog</h3></summary>

  <p><strong>Brief:</strong> Fungsi Aproksimasi (`APPROX_COUNT_DISTINCT`) dan HyperLogLog — Menghemat konsumsi slot dan memori secara besar-besaran pada metrik kardinalitas tinggi yang menoleransi galat kecil.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 9B: Menghemat konsumsi slot dan memori secara besar-besaran pada metrik kardinalitas tinggi yang menoleransi galat kecil.</p>

  <h4>Poin bahasan</h4>
  <p>Perbedaan `COUNT(DISTINCT x)` eksak yang memaksa shuffle penuh versus `APPROX_COUNT_DISTINCT(x)` dan sketch `HLL_COUNT` yang dapat digabung lintas periode.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>HyperLogLog (HLL), `APPROX_COUNT_DISTINCT`, `HLL_COUNT.INIT` / `MERGE`.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>HLL mempertahankan ukuran sketch tetap kecil ($\sim$ beberapa kilobita) dengan simpangan baku relatif tipikal di bawah 1–2%. Sketch harian dapat dijumlahkan ulang (`HLL_COUNT.MERGE`) untuk mendapatkan pengguna unik mingguan/bulanan tanpa memindai baris mentah.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Menghitung unique active subscribers harian lalu mingguan pada 120 juta pengguna telco memakai `HLL_COUNT` menurunkan penggunaan slot lebih dari 70%. Latihan: rancang tabel rollup harian HLL untuk laporan MAU.</p>

  <h4>Batas Cakupan</h4>
  <p>Membahas algoritma aproksimasi SQL analitik bawaan BigQuery.</p>

  <h4>Keterkaitan</h4>
  <p>Diterapkan pada kasus metrik analitik telco Bab 18 dan serving BI Bab 16.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai `APPROX_COUNT_DISTINCT` untuk angka pelaporan audit keuangan atau rekonsiliasi saldo regulator yang mewajibkan ketepatan eksak 100%.</p>

  <p><strong>Sumber:</strong> <a href="https://cloud.google.com/blog/products/data-analytics/new-blog-series-bigquery-explained-overview">BigQuery Explained</a>; <a href="https://docs.cloud.google.com/bigquery/docs/clustered-tables">BigQuery: Clustered Tables</a>.</p>

  </details>

  <details>
  <summary><h3>C. Materialized Views dan Smart Tuning di BigQuery</h3></summary>

  <p><strong>Brief:</strong> Materialized Views dan Smart Tuning di BigQuery — Menyediakan pra-agregasi terkelola yang secara otomatis menjaga konsistensi inkremental dan menulis ulang kueri pengguna.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 9C: Menyediakan pra-agregasi terkelola yang secara otomatis menjaga konsistensi inkremental dan menulis ulang kueri pengguna.</p>

  <h4>Poin bahasan</h4>
  <p>Mekanisme incremental refresh, syarat sintaks agregasi yang didukung, serta fitur smart tuning yang mengarahkan kueri tabel dasar ke materialized view.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Materialized view, smart tuning, staleness window (`max_staleness`).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Perhatikan bahwa `max_staleness` memungkinkan pembacaan data sedikit tertunda demi memangkas komputasi sinkronisasi ulang terhadap perubahan menit terakhir di tabel dasar.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dashboard penjualan per menit membaca tabel dasar tetapi smart tuning otomatis mengalihkan kueri ke materialized view agregasi jam sehingga latensi turun dari 8 detik ke <1 detik. Latihan: evaluasi kapan materialized view gagal memenuhi syarat incremental refresh.</p>

  <h4>Batas Cakupan</h4>
  <p>Berfokus pada kapabilitas SQL materialized view BigQuery.</p>

  <h4>Keterkaitan</h4>
  <p>Mendukung layer penyajian cepat di Bab 16.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengharapkan materialized view bekerja efisien di atas kueri dengan banyak join kompleks non-inkremental yang memicu recompute penuh.</p>

  <p><strong>Sumber:</strong> <a href="https://cloud.google.com/blog/products/data-analytics/new-blog-series-bigquery-explained-overview">BigQuery Explained</a>; <a href="https://docs.cloud.google.com/bigquery/docs/clustered-tables">BigQuery: Clustered Tables</a>.</p>

  </details>

  <details>
  <summary><h3>D. BI Engine untuk Akselerasi Dashboard In-Memory</h3></summary>

  <p><strong>Brief:</strong> BI Engine untuk Akselerasi Dashboard In-Memory — Mengurangi latensi dashboard BI sub-detik dengan menempatkan kolom paling sering diakses dalam reservasi memori terkelola.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 9D: Mengurangi latensi dashboard BI sub-detik dengan menempatkan kolom paling sering diakses dalam reservasi memori terkelola.</p>

  <h4>Poin bahasan</h4>
  <p>Integrasi mulus dengan alat BI berbasis SQL, ukuran reservasi memori, pemanfaatan metadata statistik untuk query acceleration otomatis.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>BI Engine, in-memory vectorized reservation, sub-second latency.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pantau metrik `bi_engine_statistics` pada job kueri untuk memastikan mode akselerasi bernilai `FULL` atau `PARTIAL` dan mendeteksi alasan fallback ke eksekusi BigQuery standar.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dashboard eksekutif BOD dengan 20 filter interaktif melayani 50 pengguna bersamaan dengan respons di bawah 500 ms menggunakan reservasi memori BI Engine. Latihan: identifikasi fungsi SQL yang dapat menonaktifkan akselerasi penuh.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada fitur akselerasi analitik BI Engine di ekosistem BigQuery.</p>

  <h4>Keterkaitan</h4>
  <p>Langsung diterapkan pada optimasi serving layer BI di Bab 16.</p>

  <h4>Kesalahan umum</h4>
  <p>Membeli kapasitas memori BI Engine terlalu kecil untuk tabel kerja utama sehingga sebagian besar kueri terus mengalami cache eviction dan fallback.</p>

  <p><strong>Sumber:</strong> <a href="https://cloud.google.com/blog/products/data-analytics/new-blog-series-bigquery-explained-overview">BigQuery Explained</a>; <a href="https://docs.cloud.google.com/bigquery/docs/clustered-tables">BigQuery: Clustered Tables</a>.</p>

  </details>

  <details>
  <summary><h3>E. Pola Join, CTE, dan Scripting SQL Efisien di BigQuery</h3></summary>

  <p><strong>Brief:</strong> Pola Join, CTE, dan Scripting SQL Efisien di BigQuery — Menerapkan disiplin penulisan SQL BigQuery agar optimizer memaksimalkan pruning dan meminimalkan pembacaan berulang.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 9E: Menerapkan disiplin penulisan SQL BigQuery agar optimizer memaksimalkan pruning dan meminimalkan pembacaan berulang.</p>

  <h4>Poin bahasan</h4>
  <p>Menempatkan tabel terbesar di sisi kiri pada join tertentu, menghindari pemanggilan CTE mahal berkali-kali, penggunaan temp table untuk hasil antara kompleks.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Broadcast join, CTE materialization, `TEMP TABLE`, `QUALIFY`.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pada BigQuery, CTE yang dirujuk di beberapa tempat dalam satu kueri bisa dievaluasi ulang; simpan ke `TEMP TABLE` bila hasilnya besar dan dipakai berulang dalam skrip prosedur.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Mengganti self-join ganda dengan satu pass window function (`LAG`/`LEAD`) pada tabel 800 juta baris memangkas byte terproses menjadi setengahnya. Latihan: refaktor skrip ELT multi-CTE menjadi terstruktur dengan pemeriksaan byte.</p>

  <h4>Batas Cakupan</h4>
  <p>Berfokus pada dialek GoogleSQL di BigQuery.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi pedoman langsung bagi implementasi transformasi ELT di Bab 11.</p>

  <h4>Kesalahan umum</h4>
  <p>Menulis join silang tersirat (`CROSS JOIN` tanpa filter ketat) saat memperkaya tabel transaksi dengan kalender yang melipatgandakan baris.</p>

  <p><strong>Sumber:</strong> <a href="https://cloud.google.com/blog/products/data-analytics/new-blog-series-bigquery-explained-overview">BigQuery Explained</a>; <a href="https://docs.cloud.google.com/bigquery/docs/clustered-tables">BigQuery: Clustered Tables</a>.</p>

  </details>

</details>

<details>
<summary><h2>Bab 10: Arsitektur Amazon Redshift dan Perbandingan Tiga Platform</h2></summary>

<p><strong>Catatan:</strong> Memahami arsitektur MPP Redshift beserta teknik distribution/sort key, lalu menyusun perbandingan objektif terhadap Snowflake dan BigQuery.</p>

  <details>
  <summary><h3>A. Arsitektur MPP Redshift: Leader Node, Compute Nodes, dan RA3</h3></summary>

  <p><strong>Brief:</strong> Arsitektur MPP Redshift: Leader Node, Compute Nodes, dan RA3 — Mengenal peran koordinasi kueri dan pemrosesan slice paralel pada Amazon Redshift modern.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 10A: Mengenal peran koordinasi kueri dan pemrosesan slice paralel pada Amazon Redshift modern.</p>

  <h4>Poin bahasan</h4>
  <p>Perbedaan tipe node generasi lama (lokal terikat) melawan RA3 managed storage berbasis S3, fungsi leader node menyusun rencana eksekusi, dan slice paralel compute node.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>MPP (Massively Parallel Processing), leader node, compute node, slice, RA3 managed storage.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Setiap compute node dibagi menjadi beberapa slice pekerja; kueri terdistribusi memproses potongan data secara serentak lalu menggabungkan hasil akhir di leader node.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Perusahaan e-commerce memindahkan klaster padat disk ke RA3 agar kapasitas histori 5 tahun dapat bertambah di managed storage tanpa harus terus menambah jumlah node komputasi. Latihan: petakan tugas eksekusi antara leader dan compute nodes.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada arsitektur resmi Amazon Redshift SQL warehouse.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi pembahasan Snowflake (Bab 4) dan BigQuery (Bab 7).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengabaikan peran leader node sehingga kueri yang mengembalikan jutaan baris mentah langsung ke klien menyebabkan bottleneck pada satu node koordinator.</p>

  <p><strong>Sumber:</strong> <a href="https://docs.aws.amazon.com/redshift/latest/dg/c_choosing_dist_sort.html">Redshift: Distribution Styles</a>; <a href="https://docs.aws.amazon.com/redshift/latest/dg/t_Sorting_data.html">Redshift: Sort Keys</a>; <a href="https://docs.snowflake.com/en/user-guide/warehouses">Snowflake: Warehouses</a>; <a href="https://cloud.google.com/blog/products/data-analytics/new-blog-series-bigquery-explained-overview">BigQuery Explained</a>.</p>

  </details>

  <details>
  <summary><h3>B. Distribution Style: AUTO, EVEN, KEY, dan ALL</h3></summary>

  <p><strong>Brief:</strong> Distribution Style: AUTO, EVEN, KEY, dan ALL — Memilih strategi penyebaran baris antar slice node untuk meminimalkan lalu lintas data jaringan saat operasi JOIN.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 10B: Memilih strategi penyebaran baris antar slice node untuk meminimalkan lalu lintas data jaringan saat operasi JOIN.</p>

  <h4>Poin bahasan</h4>
  <p>Kapan memakai `KEY` pada kolom join terbesar, `ALL` untuk dimensi kecil statis, `EVEN` untuk tabel tanpa pola join dominan, dan `AUTO` sebagai default adaptif.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>`DISTSTYLE`, `DISTKEY`, data redistribution (`DS_DIST_BOTH`, `DS_BCAST_INNER`), skew.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus distribusi sehat: pada `DISTKEY`, jumlah baris per slice tidak boleh timpang jauh (rasio maks/rata-rata mendekati 1). Gunakan `SVV_TABLE_INFO` untuk mendeteksi persentase skew antar slice.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Menempatkan `DISTKEY(id_nasabah)` pada `fact_transaksi` dan `dim_nasabah` membuat join berlangsung lokal di dalam slice masing-masing tanpa reshuffle jaringan. Latihan: tentukan `DISTSTYLE` optimal untuk 6 tabel dalam satu star schema.</p>

  <h4>Batas Cakupan</h4>
  <p>Mengacu pada dokumentasi resmi Amazon Redshift data distribution styles.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi analog teknis terhadap partitioning/clustering Snowflake dan BigQuery.</p>

  <h4>Kesalahan umum</h4>
  <p>Memilih `DISTKEY` pada kolom ber-kardinalitas sangat rendah (mis. jenis kelamin hanya 2 nilai) sehingga seluruh data menumpuk di 2 slice saja.</p>

  <p><strong>Sumber:</strong> <a href="https://docs.aws.amazon.com/redshift/latest/dg/c_choosing_dist_sort.html">Redshift: Distribution Styles</a>; <a href="https://docs.aws.amazon.com/redshift/latest/dg/t_Sorting_data.html">Redshift: Sort Keys</a>; <a href="https://docs.snowflake.com/en/user-guide/warehouses">Snowflake: Warehouses</a>; <a href="https://cloud.google.com/blog/products/data-analytics/new-blog-series-bigquery-explained-overview">BigQuery Explained</a>.</p>

  </details>

  <details>
  <summary><h3>C. Sort Key: Compound, Interleaved, dan Pemeliharaan VACUUM</h3></summary>

  <p><strong>Brief:</strong> Sort Key: Compound, Interleaved, dan Pemeliharaan VACUUM — Mengurutkan data fisik di dalam blok penyimpanan Redshift untuk mengaktifkan zone map pruning.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 10C: Mengurutkan data fisik di dalam blok penyimpanan Redshift untuk mengaktifkan zone map pruning.</p>

  <h4>Poin bahasan</h4>
  <p>Perbedaan compound sort key (urut hierarkis, cocok untuk filter prefiks/rentang) versus interleaved sort key (bobot setara untuk banyak kombinasi filter), serta perawatan `VACUUM` dan `ANALYZE`.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>`SORTKEY`, `COMPOUND`, `INTERLEAVED`, `VACUUM`, `ANALYZE`, unsorted percentage.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk compound sort key `(a, b, c)`, kueri paling cepat bila memfilter `a`, `(a, b)`, atau `(a, b, c)`. Periksa metrik `unsorted` dan `stats_off` di `SVV_TABLE_INFO` agar optimizer tetap akurat.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Tabel `fact_log_harian` memakai `COMPOUND SORTKEY(tgl_log, kode_region)` sehingga laporan mingguan melewati 96% blok penyimpanan lama. Latihan: bandingkan performa compound dan interleaved untuk 3 pola filter dashboard.</p>

  <h4>Batas Cakupan</h4>
  <p>Mengacu pada dokumentasi resmi Amazon Redshift sorting data.</p>

  <h4>Keterkaitan</h4>
  <p>Berhubungan langsung dengan materi zone maps di Bab 3.</p>

  <h4>Kesalahan umum</h4>
  <p>Melakukan banyak `UPDATE`/`DELETE` rutin tanpa menjaga pemeliharaan `VACUUM` sehingga persentase unsorted naik dan zone map kehilangan efektivitas.</p>

  <p><strong>Sumber:</strong> <a href="https://docs.aws.amazon.com/redshift/latest/dg/c_choosing_dist_sort.html">Redshift: Distribution Styles</a>; <a href="https://docs.aws.amazon.com/redshift/latest/dg/t_Sorting_data.html">Redshift: Sort Keys</a>; <a href="https://docs.snowflake.com/en/user-guide/warehouses">Snowflake: Warehouses</a>; <a href="https://cloud.google.com/blog/products/data-analytics/new-blog-series-bigquery-explained-overview">BigQuery Explained</a>.</p>

  </details>

  <details>
  <summary><h3>D. Redshift Serverless dan Concurrency Scaling</h3></summary>

  <p><strong>Brief:</strong> Redshift Serverless dan Concurrency Scaling — Menangani beban kerja tak terduga dan lonjakan kueri BI tanpa mengelola ukuran klaster statis secara manual.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 10D: Menangani beban kerja tak terduga dan lonjakan kueri BI tanpa mengelola ukuran klaster statis secara manual.</p>

  <h4>Poin bahasan</h4>
  <p>Alokasi kapasitas otomatis berbasis RPU (Redshift Processing Units), kredit concurrency scaling harian untuk klaster terkelola, serta isolasi antrean WLM.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>RPU (Redshift Processing Unit), Concurrency Scaling, WLM (Workload Management).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Atur batas kapasitas maksimum RPU dan batas biaya kueri WLM agar satu kueri ad-hoc berat tidak menahan slot antrean seluruh tim bisnis.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Job ETL akhir bulan memicu tambahan klaster sementara lewat concurrency scaling sehingga pengguna dashboard pagi tidak mengalami antrean panjang. Latihan: rancang 3 antrean WLM (ETL, BI, ad-hoc) beserta porsi memorinya.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada kapabilitas elastisitas Redshift modern.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi bahan perbandingan langsung terhadap multi-cluster Snowflake (Bab 4) dan BigQuery Editions (Bab 7).</p>

  <h4>Kesalahan umum</h4>
  <p>Membiarkan semua pengguna dan job ETL berbagi satu antrean default tanpa batas waktu eksekusi atau isolasi memori.</p>

  <p><strong>Sumber:</strong> <a href="https://docs.aws.amazon.com/redshift/latest/dg/c_choosing_dist_sort.html">Redshift: Distribution Styles</a>; <a href="https://docs.aws.amazon.com/redshift/latest/dg/t_Sorting_data.html">Redshift: Sort Keys</a>; <a href="https://docs.snowflake.com/en/user-guide/warehouses">Snowflake: Warehouses</a>; <a href="https://cloud.google.com/blog/products/data-analytics/new-blog-series-bigquery-explained-overview">BigQuery Explained</a>.</p>

  </details>

  <details>
  <summary><h3>E. Matriks Perbandingan Teknis: Snowflake vs BigQuery vs Redshift</h3></summary>

  <p><strong>Brief:</strong> Matriks Perbandingan Teknis: Snowflake vs BigQuery vs Redshift — Menyintesis perbedaan arsitektural, operasional, dan optimasi ketiga platform data warehouse utama dalam satu acuan keputusan.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 10E: Menyintesis perbedaan arsitektural, operasional, dan optimasi ketiga platform data warehouse utama dalam satu acuan keputusan.</p>

  <h4>Poin bahasan</h4>
  <p>Perbandingan unit penyimpanan, model elastisitas komputasi, strategi pruning/indexing, kurva operasi, dan ekosistem integrasi cloud.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Micro-partitions vs Capacitor vs RA3 blocks; credit vs slot/TiB vs node/RPU.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Susun matriks evaluasi 8 dimensi: (1) pemisahan storage-compute, (2) otomatisitas tuning, (3) dukungan multi-cloud, (4) konkurensi puncak, (5) model harga, (6) fitur CDC/Time Travel, (7) keamanan baris/kolom, (8) kedalaman integrasi BI/ML.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Organisasi multi-cloud (AWS + GCP) menilai Snowflake karena konsistensi tata kelola lintas cloud, sementara perusahaan yang seluruh stack-nya di GCP atau AWS condong pada integrasi native BigQuery atau Redshift. Latihan: buat rekomendasi tertulis untuk 2 profil perusahaan Indonesia.</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya membandingkan layanan SQL data warehouse; tidak mencakup layanan NoSQL dari ketiga penyedia cloud.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup blok arsitektur platform (Bab 4–10) dan mengantar ke praktik lintas-platform pada Bab 11–18.</p>

  <h4>Kesalahan umum</h4>
  <p>Memilih platform berdasarkan popularitas semata tanpa memetakan kecocokan ekosistem cloud, kemampuan tim, dan profil konkurensi aktual.</p>

  <p><strong>Sumber:</strong> <a href="https://docs.aws.amazon.com/redshift/latest/dg/c_choosing_dist_sort.html">Redshift: Distribution Styles</a>; <a href="https://docs.aws.amazon.com/redshift/latest/dg/t_Sorting_data.html">Redshift: Sort Keys</a>; <a href="https://docs.snowflake.com/en/user-guide/warehouses">Snowflake: Warehouses</a>; <a href="https://cloud.google.com/blog/products/data-analytics/new-blog-series-bigquery-explained-overview">BigQuery Explained</a>.</p>

  </details>

</details>

<details>
<summary><h2>Bab 11: Pola ELT, Staging Layer, dan Transformasi SQL</h2></summary>

<p><strong>Catatan:</strong> Merancang alur pemrosesan data modern dari ekstraksi mentah hingga lapisan konsumsi analitik yang idempotent, tahan gagal, dan mudah diaudit.</p>

  <details>
  <summary><h3>A. Pergeseran ETL ke ELT dan Arsitektur Medallion (Bronze-Silver-Gold)</h3></summary>

  <p><strong>Brief:</strong> Pergeseran ETL ke ELT dan Arsitektur Medallion (Bronze-Silver-Gold) — Memanfaatkan daya komputasi elastis warehouse awan untuk menjalankan transformasi langsung di dalam platform.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 11A: Memanfaatkan daya komputasi elastis warehouse awan untuk menjalankan transformasi langsung di dalam platform.</p>

  <h4>Poin bahasan</h4>
  <p>Pemisahan tegas antara zona mentah tak diubah (Bronze), zona bersih terstandarisasi (Silver), dan zona dimensional/agregat bisnis (Gold).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>ELT (Extract, Load, Transform), Medallion architecture, Bronze/Silver/Gold.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Setiap lapisan memiliki tanggung jawab tunggal dan dapat dibangun ulang: jika logika bisnis Gold berubah, tim cukup memproses ulang dari Silver tanpa mengekstrak ulang sumber OLTP.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Bank menyimpan dump tabel core banking harian di Bronze (retensi ketat), melakukan pembersihan tipe data serta deduplikasi di Silver, lalu membentuk `fact_mutasi` dan `dim_nasabah` di Gold. Latihan: petakan 7 tabel pipeline ke tiga lapisan Medallion.</p>

  <h4>Batas Cakupan</h4>
  <p>Membahas alur transformasi SQL di data warehouse; orkestrasi pesan streaming dibahas di buku terpisah.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi standar teknis penyusunan data mart pada Bab 12.</p>

  <h4>Kesalahan umum</h4>
  <p>Mencampurkan aturan perhitungan KPI keuangan langsung di skrip ekstraksi sumber sehingga logika bisnis sulit dilacak dan diaudit.</p>

  <p><strong>Sumber:</strong> <a href="https://www.kimballgroup.com/data-warehouse-business-intelligence-resources/kimball-techniques/dimensional-modeling-techniques/">Kimball Group</a>; <a href="https://docs.snowflake.com/en/user-guide/warehouses">Snowflake: Warehouses</a>; <a href="https://docs.cloud.google.com/bigquery/docs/partitioned-tables">BigQuery: Partitioned Tables</a>.</p>

  </details>

  <details>
  <summary><h3>B. Model Inkremental dan Prinsip Idempotensi Pipeline</h3></summary>

  <p><strong>Brief:</strong> Model Inkremental dan Prinsip Idempotensi Pipeline — Memastikan job pemuatan data dapat dijalankan ulang berkali-kali tanpa menciptakan duplikat atau kehilangan baris.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 11B: Memastikan job pemuatan data dapat dijalankan ulang berkali-kali tanpa menciptakan duplikat atau kehilangan baris.</p>

  <h4>Poin bahasan</h4>
  <p>Pola delete-then-insert per partisi, pola `MERGE`, watermark timestamp, serta jaminan deterministik ketika job mengalami retry otomatis.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Idempotency, incremental load, high-watermark, lookback window.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pada pemuatan partisi harian tanggal $d$, hapus dulu seluruh baris tanggal $d$ pada target (dalam satu transaksi atomik) atau jalankan `MERGE` memakai kunci unik stabil, lalu muat ulang data tanggal $d$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pipeline tagihan telco gagal di menit ke-40 karena gangguan jaringan sementara; karena bersifat idempotent, eksekusi ulang langsung menghasilkan angka identik tanpa transaksi ganda. Latihan: ubah kueri `INSERT INTO` biasa menjadi prosedur idempotent.</p>

  <h4>Batas Cakupan</h4>
  <p>Berfokus pada keandalan transformasi batch SQL data warehouse.</p>

  <h4>Keterkaitan</h4>
  <p>Mendasari pengujian kualitas data Bab 13 dan operasional produksi perbankan/telco Bab 17–18.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai `INSERT INTO target SELECT ...` tanpa pengecekan duplikat sehingga setiap retry pipeline melipatgandakan nilai metrik.</p>

  <p><strong>Sumber:</strong> <a href="https://www.kimballgroup.com/data-warehouse-business-intelligence-resources/kimball-techniques/dimensional-modeling-techniques/">Kimball Group</a>; <a href="https://docs.snowflake.com/en/user-guide/warehouses">Snowflake: Warehouses</a>; <a href="https://docs.cloud.google.com/bigquery/docs/partitioned-tables">BigQuery: Partitioned Tables</a>.</p>

  </details>

  <details>
  <summary><h3>C. Deduplikasi dan Penanganan Late-Arriving Data</h3></summary>

  <p><strong>Brief:</strong> Deduplikasi dan Penanganan Late-Arriving Data — Menangani catatan transaksi yang terkirim ulang atau tiba terlambat melewati batas jadwal penutupan harian.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 11C: Menangani catatan transaksi yang terkirim ulang atau tiba terlambat melewati batas jadwal penutupan harian.</p>

  <h4>Poin bahasan</h4>
  <p>Jendela lookback bergeser (mis. 3–7 hari), urutan prioritas timestamp kejadian versus timestamp muat, dan penggunaan `ROW_NUMBER()` di lapisan Silver.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Late-arriving fact, late-arriving dimension, lookback window, tie-breaker key.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pilih catatan terbaru dengan `QUALIFY ROW_NUMBER() OVER (PARTITION BY event_id ORDER BY updated_at DESC, ingested_at DESC) = 1`. Jika fakta merujuk dimensi yang belum tiba, gunakan baris placeholder sementara dan perbarui saat dimensi datang.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Transaksi EDC luar jaringan (offline settlement) baru masuk 48 jam setelah kejadian; jendela lookback 3 hari menangkap seluruh transaksi tersebut ke partisi tanggal kejadian asli. Latihan: susun strategi lookback untuk 2 kasus settlement berbeda.</p>

  <h4>Batas Cakupan</h4>
  <p>Mencakup penanganan data terlambat dalam pipeline batch warehouse SQL.</p>

  <h4>Keterkaitan</h4>
  <p>Sangat krusial untuk rekonsiliasi perbankan Bab 17 dan CDR telco Bab 18.</p>

  <h4>Kesalahan umum</h4>
  <p>Hanya memproses watermark `t > max(t_target)` tanpa jendela lookback sehingga transaksi yang tiba terlambat hilang permanen dari laporan.</p>

  <p><strong>Sumber:</strong> <a href="https://www.kimballgroup.com/data-warehouse-business-intelligence-resources/kimball-techniques/dimensional-modeling-techniques/">Kimball Group</a>; <a href="https://docs.snowflake.com/en/user-guide/warehouses">Snowflake: Warehouses</a>; <a href="https://docs.cloud.google.com/bigquery/docs/partitioned-tables">BigQuery: Partitioned Tables</a>.</p>

  </details>

  <details>
  <summary><h3>D. Modularisasi Transformasi SQL dan Kontrol Versi (CI/CD)</h3></summary>

  <p><strong>Brief:</strong> Modularisasi Transformasi SQL dan Kontrol Versi (CI/CD) — Menerapkan praktik rekayasa perangkat lunak standar pada kode SQL transformasi warehouse.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 11D: Menerapkan praktik rekayasa perangkat lunak standar pada kode SQL transformasi warehouse.</p>

  <h4>Poin bahasan</h4>
  <p>Pemecahan model menjadi staging, intermediate, dan marts; pengujian unit otomatis di skema sementara; review Pull Request dan dokumentasi katalog.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Staging model, DAG dependensi, CI/CD schema isolation, code review.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hindari satu file SQL monolitik >500 baris; pecah menjadi modul kecil yang masing-masing mudah diuji jumlah baris dan keunikan kunci utamanya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Setiap Pull Request perubahan definisi pendapatan memicu build otomatis di skema pratinjau (memanfaatkan zero-copy clone atau dataset staging) sebelum diizinkan masuk ke produksi. Latihan: susun struktur folder repository transformasi SQL.</p>

  <h4>Batas Cakupan</h4>
  <p>Berfokus pada disiplin modularisasi transformasi SQL lintas platform.</p>

  <h4>Keterkaitan</h4>
  <p>Terhubung erat dengan kontrol mutu otomatis Bab 13.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengedit langsung view atau prosedur SQL produksi lewat konsol web tanpa kontrol versi sehingga perubahan tidak dapat dilacak atau di-rollback.</p>

  <p><strong>Sumber:</strong> <a href="https://www.kimballgroup.com/data-warehouse-business-intelligence-resources/kimball-techniques/dimensional-modeling-techniques/">Kimball Group</a>; <a href="https://docs.snowflake.com/en/user-guide/warehouses">Snowflake: Warehouses</a>; <a href="https://docs.cloud.google.com/bigquery/docs/partitioned-tables">BigQuery: Partitioned Tables</a>.</p>

  </details>

  <details>
  <summary><h3>E. Penanganan Schema Evolution dan Backward Compatibility</h3></summary>

  <p><strong>Brief:</strong> Penanganan Schema Evolution dan Backward Compatibility — Mengelola penambahan, perubahan tipe, atau penghapusan kolom sumber tanpa mematahkan dashboard hilir.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 11E: Mengelola penambahan, perubahan tipe, atau penghapusan kolom sumber tanpa mematahkan dashboard hilir.</p>

  <h4>Poin bahasan</h4>
  <p>Strategi schema contract, penambahan kolom opsional yang aman (additive change), deprecation window untuk kolom lama, dan view kompatibilitas.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Schema drift, breaking change, schema contract, deprecation notice.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Urutan aman perubahan nama kolom: (1) tambah kolom baru sambil mempertahankan kolom lama; (2) migrasikan seluruh pengguna BI ke kolom baru selama masa transisi 30 hari; (3) baru hapus kolom lama setelah tidak ada kueri aktif.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sistem core banking menambah kolom `kode_kanal_qris`; karena pipeline menerapkan additive schema evolution, seluruh laporan historis tetap berjalan tanpa henti. Latihan: identifikasi 4 perubahan skema yang tergolong breaking change.</p>

  <h4>Batas Cakupan</h4>
  <p>Membahas evolusi skema tabel relasional data warehouse.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi tata kelola metadata dan pemantauan kualitas Bab 13.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengganti nama atau tipe data kolom langsung di tabel fakta produksi sehingga puluhan dashboard eksekutif mendadak gagal.</p>

  <p><strong>Sumber:</strong> <a href="https://www.kimballgroup.com/data-warehouse-business-intelligence-resources/kimball-techniques/dimensional-modeling-techniques/">Kimball Group</a>; <a href="https://docs.snowflake.com/en/user-guide/warehouses">Snowflake: Warehouses</a>; <a href="https://docs.cloud.google.com/bigquery/docs/partitioned-tables">BigQuery: Partitioned Tables</a>.</p>

  </details>

</details>

<details>
<summary><h2>Bab 12: Orkestrasi Data Mart, Semantic Layer, dan Reverse ETL</h2></summary>

<p><strong>Catatan:</strong> Mengubah tabel warehouse yang bersih menjadi produk data departemen yang konsisten, bebas konflik definisi KPI, dan siap digunakan lintas tim.</p>

  <details>
  <summary><h3>A. Desain Dependent Data Mart per Fungsi Bisnis</h3></summary>

  <p><strong>Brief:</strong> Desain Dependent Data Mart per Fungsi Bisnis — Menyediakan subset data yang fokus, cepat, dan terisolasi hak akses bagi tiap divisi.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 12A: Menyediakan subset data yang fokus, cepat, dan terisolasi hak akses bagi tiap divisi.</p>

  <h4>Poin bahasan</h4>
  <p>Data mart Keuangan, Risiko Kredit, Pemasaran, dan Operasional yang semuanya bersumber dari tabel fakta dan dimensi terkonformasi di EDW.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Dependent data mart, conformed metric, subject area isolation.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Verifikasi rekonsiliasi: jumlah metrik utama di seluruh data mart departemen harus sama persis dengan tabel fakta inti pada irisan waktu dan filter yang setara ($\Delta = 0$).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Divisi pemasaran hanya mengakses `mart_crm_pelanggan` yang sudah disamarkan nomor rekeningnya, sementara tim keuangan memakai `mart_rekonsiliasi_buku_besar` dengan akses penuh teraudit. Latihan: petakan hak akses dan tabel untuk 4 data mart bank.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada arsitektur dependent data mart berbasis EDW Kimball.</p>

  <h4>Keterkaitan</h4>
  <p>Langsung melanjutkan paradigma Bus Matrix Bab 1 dan desain dimensional Bab 2.</p>

  <h4>Kesalahan umum</h4>
  <p>Membiarkan setiap divisi membangun data mart independen langsung dari salinan CSV atau sumber OLTP berbeda.</p>

  <p><strong>Sumber:</strong> <a href="https://www.kimballgroup.com/data-warehouse-business-intelligence-resources/kimball-techniques/dimensional-modeling-techniques/">Kimball Group</a>.</p>

  </details>

  <details>
  <summary><h3>B. Semantic Layer dan Tata Kelola Definisi KPI Tunggal</h3></summary>

  <p><strong>Brief:</strong> Semantic Layer dan Tata Kelola Definisi KPI Tunggal — Menghilangkan perdebatan 'angka siapa yang benar' dengan memusatkan rumus metrik bisnis di satu lapisan bersama.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 12B: Menghilangkan perdebatan 'angka siapa yang benar' dengan memusatkan rumus metrik bisnis di satu lapisan bersama.</p>

  <h4>Poin bahasan</h4>
  <p>Definisi deklaratif metrik (seperti Churn Rate, Net Revenue, ARPU, NPL), grain agregasi sah, dan pencegahan kesalahan agregasi ulang rasio.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Semantic layer, metric governance, single source of truth, ratio re-aggregation.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Aturan rasio: rata-rata dari rasio tidak sama dengan rasio dari total ($\frac{1}{n}\sum \frac{a_i}{b_i} \neq \frac{\sum a_i}{\sum b_i}$). Simpan pembilang dan penyebut secara terpisah di semantic layer.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Tim finansial menghitung NPL sebagai rasio saldo macet terhadap total plafon cair, sementara cabang keliru memakai jumlah rekening; semantic layer menyatukan satu rumus resmi di semua alat BI. Latihan: definisikan 5 KPI beserta pembilang, penyebut, dan grain validnya.</p>

  <h4>Batas Cakupan</h4>
  <p>Berfokus pada konsistensi metrik analitik SQL untuk BI dan pelaporan.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi tulang punggung lapisan BI serving Bab 16.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyalin rumus KPI kompleks secara manual ke puluhan workbook BI terpisah sehingga setiap revisi aturan bisnis menciptakan ketidaksinkronan.</p>

  <p><strong>Sumber:</strong> <a href="https://www.kimballgroup.com/data-warehouse-business-intelligence-resources/kimball-techniques/dimensional-modeling-techniques/">Kimball Group</a>.</p>

  </details>

  <details>
  <summary><h3>C. Wide Tables / One Big Table (OBT) vs Star Schema di Lapisan Serving</h3></summary>

  <p><strong>Brief:</strong> Wide Tables / One Big Table (OBT) vs Star Schema di Lapisan Serving — Menilai secara objektif kapan tabel denormalisasi lebar cocok melengkapi star schema di data mart akhir.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 12C: Menilai secara objektif kapan tabel denormalisasi lebar cocok melengkapi star schema di data mart akhir.</p>

  <h4>Poin bahasan</h4>
  <p>Kecepatan kueri tanpa join bagi alat BI sederhana atau ekstraksi fitur ML versus biaya penyimpanan ulang dan risiko update lambat jika digunakan sebagai lapisan inti.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>OBT (One Big Table), denormalized serving layer, storage-maintenance trade-off.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan star schema sebagai lapisan penyimpanan inti Gold yang tahan pembaruan, lalu materialisasikan OBT hanya untuk kebutuhan konsumsi spesifik seperti satu dashboard berkecepatan tinggi atau dataset pelatihan model.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dashboard penjualan nasional 15 metrik berjalan 2x lebih cepat saat disuplai oleh `obt_penjualan_harian` yang direfresh tiap malam dari 4 tabel star schema. Latihan: bandingkan biaya refresh OBT terhadap biaya join langsung.</p>

  <h4>Batas Cakupan</h4>
  <p>Membahas kompromi serving table di warehouse kolumnar SQL.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi analisis star vs snowflake schema di Bab 2.</p>

  <h4>Kesalahan umum</h4>
  <p>Menjadikan OBT sebagai satu-satunya lapisan penyimpanan tanpa star schema inti sehingga perubahan satu atribut dimensi memaksa penulisan ulang seluruh histori fakta.</p>

  <p><strong>Sumber:</strong> <a href="https://www.kimballgroup.com/data-warehouse-business-intelligence-resources/kimball-techniques/dimensional-modeling-techniques/">Kimball Group</a>.</p>

  </details>

  <details>
  <summary><h3>D. Reverse ETL: Menyalurkan Wawasan Warehouse ke Sistem Operasional</h3></summary>

  <p><strong>Brief:</strong> Reverse ETL: Menyalurkan Wawasan Warehouse ke Sistem Operasional — Menutup siklus analitik dengan mengirim skor, segmen, dan indikator hasil pengolahan warehouse kembali ke aplikasi bisnis.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 12D: Menutup siklus analitik dengan mengirim skor, segmen, dan indikator hasil pengolahan warehouse kembali ke aplikasi bisnis.</p>

  <h4>Poin bahasan</h4>
  <p>Sinkronisasi skor churn atau segmen pelanggan ke CRM/kampanye, kontrol rate limit API tujuan, serta pemisahan tanggung jawab sistem pencatatan.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Reverse ETL, activation layer, diff-based sync, API rate limit.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kirim hanya baris yang nilainya berubah (delta diff) sejak sinkronisasi terakhir untuk menghemat kuota API CRM dan menjaga waktu sinkronisasi singkat.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Segmen pelanggan berisiko churn hasil perhitungan data mart telco disinkronkan setiap pagi ke aplikasi retensi agen call center. Latihan: rancang mekanisme validasi pra-kirim agar tidak ada ribuan pesan kosong terkirim akibat bug query.</p>

  <h4>Batas Cakupan</h4>
  <p>Berfokus pada pola keluaran data warehouse; bukan integrasi transaksional dua arah real-time.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan data mart analitik ke nilai bisnis nyata pada kasus telco Bab 18.</p>

  <h4>Kesalahan umum</h4>
  <p>Menulis balik hasil Reverse ETL langsung ke tabel inti sistem OLTP tanpa melalui antarmuka API resmi dan validasi kontrak.</p>

  <p><strong>Sumber:</strong> <a href="https://www.kimballgroup.com/data-warehouse-business-intelligence-resources/kimball-techniques/dimensional-modeling-techniques/">Kimball Group</a>.</p>

  </details>

  <details>
  <summary><h3>E. Katalog Data, Kontrak Data, dan Kepemilikan Produk Data</h3></summary>

  <p><strong>Brief:</strong> Katalog Data, Kontrak Data, dan Kepemilikan Produk Data — Menjaga keberlanjutan data mart skala enterprise dengan dokumentasi, pemilik jelas, dan perjanjian tingkat layanan.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 12E: Menjaga keberlanjutan data mart skala enterprise dengan dokumentasi, pemilik jelas, dan perjanjian tingkat layanan.</p>

  <h4>Poin bahasan</h4>
  <p>Data owner versus data steward, kamus definisi kolom, kontrak skema hulu-hilir, dan jadwal ulasan masa pakai tabel (lifecycle).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Data owner, data steward, data contract, SLA freshness, deprecation.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Setiap tabel Gold wajib memiliki 4 metadata inti: pemilik bisnis, pemilik teknis, SLA keterbaruan (mis. pukul 06.00 WIB), dan deskripsi setiap kolom KPI.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Saat jumlah tabel warehouse melewati 1.200 objek, penerapan katalog dan penandaan pemilik berhasil mengarsipkan 340 tabel usang yang tidak pernah dikueri selama 180 hari. Latihan: susun template kontrak data satu halaman.</p>

  <h4>Batas Cakupan</h4>
  <p>Berfokus pada tata kelola data warehouse SQL.</p>

  <h4>Keterkaitan</h4>
  <p>Berlanjut langsung ke pengujian mutu otomatis Bab 13 dan keamanan akses Bab 14.</p>

  <h4>Kesalahan umum</h4>
  <p>Membiarkan tabel mart yatim piatu terus diperbarui setiap malam tanpa ada pemilik yang memantau kebenaran nilainya.</p>

  <p><strong>Sumber:</strong> <a href="https://www.kimballgroup.com/data-warehouse-business-intelligence-resources/kimball-techniques/dimensional-modeling-techniques/">Kimball Group</a>.</p>

  </details>

</details>

<details>
<summary><h2>Bab 13: Kualitas Data, Pengujian Otomatis, dan Data Lineage</h2></summary>

<p><strong>Catatan:</strong> Membangun jaring pengaman otomatis agar anomali data terdeteksi di hulu sebelum sempat merusak keputusan eksekutif atau laporan regulator.</p>

  <details>
  <summary><h3>A. Enam Dimensi Kualitas Data pada Data Warehouse</h3></summary>

  <p><strong>Brief:</strong> Enam Dimensi Kualitas Data pada Data Warehouse — Mengukur mutu data secara objektif melalui indikator kuantitatif yang dapat diuji otomatis.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 13A: Mengukur mutu data secara objektif melalui indikator kuantitatif yang dapat diuji otomatis.</p>

  <h4>Poin bahasan</h4>
  <p>Kelengkapan (completeness), keunikan (uniqueness), keakuratan (accuracy), konsistensi (consistency), ketepatan waktu (timeliness), dan validitas domain (validity).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Null rate, duplicate rate, referential integrity, freshness SLA, range check.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tetapkan ambang alert terukur: mis. `null_rate(id_nasabah) == 0%`, `duplicate_rate(trx_id) == 0%`, serta `freshness <= 2 jam` pada hari kerja.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Bank memantau `sum(debet) - sum(kredit) = 0` di akhir setiap batch harian untuk membuktikan integritas akuntansi sebelum laporan dibuka manajemen. Latihan: tulis 6 aturan pengujian kualitas untuk tabel pembayaran.</p>

  <h4>Batas Cakupan</h4>
  <p>Berfokus pada kualitas data analitik warehouse SQL.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi syarat kelulusan promosi data dari staging/Silver ke Gold pada Bab 11.</p>

  <h4>Kesalahan umum</h4>
  <p>Hanya mengecek 'apakah job selesai tanpa error sintaks' tanpa pernah menguji apakah isinya kosong atau bernilai aneh.</p>

  <p><strong>Sumber:</strong> <a href="https://www.kimballgroup.com/data-warehouse-business-intelligence-resources/kimball-techniques/dimensional-modeling-techniques/">Kimball Group</a>; <a href="https://docs.snowflake.com/en/user-guide/data-availability">Snowflake: Data Availability</a>.</p>

  </details>

  <details>
  <summary><h3>B. Uji Skema, Integritas Referensial, dan Rekonsiliasi Sumber</h3></summary>

  <p><strong>Brief:</strong> Uji Skema, Integritas Referensial, dan Rekonsiliasi Sumber — Mencegah kesalahan senyap (silent corruption) dengan membandingkan metrik ringkas antara sistem sumber dan warehouse.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 13B: Mencegah kesalahan senyap (silent corruption) dengan membandingkan metrik ringkas antara sistem sumber dan warehouse.</p>

  <h4>Poin bahasan</h4>
  <p>Uji `not_null`, `unique`, `accepted_values`, `relationships` (foreign key valid), serta rekonsiliasi jumlah baris dan total nominal lintas sistem.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Referential integrity test, source-to-target reconciliation, control total.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung selisih relatif: $\delta = \frac{|M_{\text{dw}} - M_{\text{src}}|}{\max(1, |M_{\text{src}}|)}$. Untuk metrik keuangan, toleransi wajib $\delta = 0$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Perubahan format mata uang di sumber menyebabkan nilai desimal bergeser 100x; uji rekonsiliasi total nominal langsung memblokir publikasi tabel sebelum masuk dashboard. Latihan: buat kueri rekonsiliasi 3 tingkat (row count, sum, hash).</p>

  <h4>Batas Cakupan</h4>
  <p>Mencakup verifikasi data warehouse SQL terhadap sumber relasional.</p>

  <h4>Keterkaitan</h4>
  <p>Penting untuk kepatuhan pelaporan OJK/BI pada Bab 17.</p>

  <h4>Kesalahan umum</h4>
  <p>Menonaktifkan pengujian `relationships` karena 'terlalu lambat' sehingga ribuan baris fakta menjadi yatim tanpa referensi dimensi.</p>

  <p><strong>Sumber:</strong> <a href="https://www.kimballgroup.com/data-warehouse-business-intelligence-resources/kimball-techniques/dimensional-modeling-techniques/">Kimball Group</a>; <a href="https://docs.snowflake.com/en/user-guide/data-availability">Snowflake: Data Availability</a>.</p>

  </details>

  <details>
  <summary><h3>C. Deteksi Anomali Volume, Freshness, dan Distribusi Nilai</h3></summary>

  <p><strong>Brief:</strong> Deteksi Anomali Volume, Freshness, dan Distribusi Nilai — Menangkap masalah tak terduga yang tidak tertangkap oleh aturan statis melalui pemantauan pola historis.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 13C: Menangkap masalah tak terduga yang tidak tertangkap oleh aturan statis melalui pemantauan pola historis.</p>

  <h4>Poin bahasan</h4>
  <p>Pemantauan lonjakan/penurunan jumlah baris (volume drop), keterlambatan update tabel (freshness lag), serta pergeseran rata-rata/persentil fitur.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Volume anomaly, freshness monitoring, Z-score, rolling baseline.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Sinyal anomali sederhana: jika volume harian $V_t$ berada di luar rentang $\mu_{28} \pm 3\sigma_{28}$ (dibedakan antara hari kerja dan akhir pekan), picu peringatan ke kanal operasional.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada hari gajian, volume transaksi tetap tercatat namun rata-rata nominal turun drastis ke nol akibat bug mapping kolom; deteksi distribusi nilai langsung memberi alarm. Latihan: rancang ambang alert yang bebas dari alarm palsu akhir pekan.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada observabilitas data warehouse.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi tata kelola operasional serving BI Bab 16.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai ambang statis tunggal untuk hari kerja dan hari libur sehingga tim mengalami alert fatigue lalu mengabaikan alarm nyata.</p>

  <p><strong>Sumber:</strong> <a href="https://www.kimballgroup.com/data-warehouse-business-intelligence-resources/kimball-techniques/dimensional-modeling-techniques/">Kimball Group</a>; <a href="https://docs.snowflake.com/en/user-guide/data-availability">Snowflake: Data Availability</a>.</p>

  </details>

  <details>
  <summary><h3>D. Data Lineage Tingkat Tabel dan Tingkat Kolom</h3></summary>

  <p><strong>Brief:</strong> Data Lineage Tingkat Tabel dan Tingkat Kolom — Memetakan asal-usul serta dampak hilir setiap perubahan kolom sehingga analisis dampak dapat dilakukan cepat.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 13D: Memetakan asal-usul serta dampak hilir setiap perubahan kolom sehingga analisis dampak dapat dilakukan cepat.</p>

  <h4>Poin bahasan</h4>
  <p>Lineage otomatis dari parsing SQL/query log, analisis dampak pra-perubahan (impact analysis), dan pelacakan akar masalah insiden (root cause analysis).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Table-level lineage, column-level lineage, upstream source, downstream consumer.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Sebelum mengubah kolom `status_rekening`, telusuri graf ketergantungan ke kanan untuk melihat seluruh view, data mart, dan dashboard BI yang bergantung pada kolom tersebut.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Saat regulator meminta bukti asal perhitungan metrik rasio likuiditas, diagram lineage kolom-ke-kolom menelusuri kembali secara transparan hingga tabel buku besar asli. Latihan: buat peta lineage 4 tingkat untuk satu KPI pendapatan.</p>

  <h4>Batas Cakupan</h4>
  <p>Membahas pelacakan lineage dalam ekosistem SQL data warehouse.</p>

  <h4>Keterkaitan</h4>
  <p>Mendukung kepatuhan audit dan privasi Bab 14 serta perbankan Bab 17.</p>

  <h4>Kesalahan umum</h4>
  <p>Melakukan refaktorisasi kolom besar tanpa memeriksa graf ketergantungan hilir sehingga dashboard eksekutif rusak.</p>

  <p><strong>Sumber:</strong> <a href="https://www.kimballgroup.com/data-warehouse-business-intelligence-resources/kimball-techniques/dimensional-modeling-techniques/">Kimball Group</a>; <a href="https://docs.snowflake.com/en/user-guide/data-availability">Snowflake: Data Availability</a>.</p>

  </details>

  <details>
  <summary><h3>E. Alur Penanganan Insiden Data dan Post-Mortem Tanpa Menyalahkan</h3></summary>

  <p><strong>Brief:</strong> Alur Penanganan Insiden Data dan Post-Mortem Tanpa Menyalahkan — Membangun prosedur respons cepat ketika data salah terlanjur terdeteksi di lingkungan produksi.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 13E: Membangun prosedur respons cepat ketika data salah terlanjur terdeteksi di lingkungan produksi.</p>

  <h4>Poin bahasan</h4>
  <p>Klasifikasi tingkat keparahan insiden (SEV-1 hingga SEV-3), komunikasi proaktif kepada pengguna BI, isolasi/rollback (Time Travel/clone), dan perbaikan pencegahan.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Incident severity, rollback snapshot, blameless post-mortem, preventive test.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Standar respons: (1) tampilkan penanda peringatan di dashboard terdampak; (2) hentikan job hilir; (3) pulihkan versi bersih atau backfill; (4) tambahkan pengujian otomatis baru agar insiden serupa tidak berulang.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Tim mendapati angka penutupan akhir bulan ganda di satu regional; dalam 45 menit dashboard ditandai, penyebab duplikat diperbaiki di lapisan Silver, data direload idempotent, dan uji `unique` diperketat. Latihan: susun checklist respons insiden 5 langkah.</p>

  <h4>Batas Cakupan</h4>
  <p>Berfokus pada operasional data warehouse enterprise.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup pilar reliabilitas data sebelum masuk ke keamanan dan kepatuhan di Bab 14.</p>

  <h4>Kesalahan umum</h4>
  <p>Memperbaiki angka produksi secara diam-diam tanpa memberi tahu pengguna BI yang mungkin sudah mengunduh laporan lama.</p>

  <p><strong>Sumber:</strong> <a href="https://www.kimballgroup.com/data-warehouse-business-intelligence-resources/kimball-techniques/dimensional-modeling-techniques/">Kimball Group</a>; <a href="https://docs.snowflake.com/en/user-guide/data-availability">Snowflake: Data Availability</a>.</p>

  </details>

</details>

<details>
<summary><h2>Bab 14: Keamanan, Tata Kelola, RBAC, dan Kepatuhan Privasi</h2></summary>

<p><strong>Catatan:</strong> Melindungi data sensitif pada warehouse melalui kontrol akses berlapis, masking dinamis, enkripsi, audit log, dan kepatuhan regulasi privasi Indonesia.</p>

  <details>
  <summary><h3>A. Role-Based Access Control (RBAC) dan Prinsip Least Privilege</h3></summary>

  <p><strong>Brief:</strong> Role-Based Access Control (RBAC) dan Prinsip Least Privilege — Merancang hierarki peran yang rapi agar setiap pengguna hanya memperoleh hak akses minimum yang dibutuhkan pekerjaannya.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 14A: Merancang hierarki peran yang rapi agar setiap pengguna hanya memperoleh hak akses minimum yang dibutuhkan pekerjaannya.</p>

  <h4>Poin bahasan</h4>
  <p>Pemisahan peran fungsional (pembaca BI, insinyur data, administrator keamanan) terhadap peran akses objek, serta larangan memakai akun superuser untuk beban harian.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>RBAC, least privilege, separation of duties, functional role vs access role.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Susun rantai pewarisan peran: `Objek -> Access Role (RO/RW) -> Functional Role -> User`. Hindari pemberian hak langsung ke individu agar pencabutan akses saat mutasi pegawai instan dan bebas celah.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Tim pemasaran menerima peran `ROLE_ANALIS_PEMASARAN` yang hanya berhak `SELECT` pada skema `mart_pemasaran` melalui warehouse khusus beranggaran terkendali. Latihan: gambar hierarki peran 3 tingkat untuk sebuah bank digital.</p>

  <h4>Batas Cakupan</h4>
  <p>Berfokus pada prinsip keamanan akses data warehouse SQL.</p>

  <h4>Keterkaitan</h4>
  <p>Berpasangan dengan isolasi data mart Bab 12.</p>

  <h4>Kesalahan umum</h4>
  <p>Memberikan peran `ACCOUNTADMIN` atau `Owner` proyek kepada seluruh analis agar tidak repot mengatur izin akses.</p>

  <p><strong>Sumber:</strong> <a href="https://docs.snowflake.com/en/user-guide/data-availability">Snowflake: Data Availability</a>; <a href="https://cloud.google.com/blog/products/data-analytics/new-blog-series-bigquery-explained-overview">BigQuery Explained</a>.</p>

  </details>

  <details>
  <summary><h3>B. Row-Level Security (RLS) dan Column-Level Security (CLS)</h3></summary>

  <p><strong>Brief:</strong> Row-Level Security (RLS) dan Column-Level Security (CLS) — Menegakkan pembatasan akses data halus langsung di level mesin kueri sehingga satu tabel dapat melayani banyak profil pengguna.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 14B: Menegakkan pembatasan akses data halus langsung di level mesin kueri sehingga satu tabel dapat melayani banyak profil pengguna.</p>

  <h4>Poin bahasan</h4>
  <p>Kebijakan filter baris otomatis (mis. berdasarkan kode cabang atau regional) dan pembatasan akses kolom sensitif (seperti gaji, NIK, atau saldo).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Row-Level Security (row access policy), Column-Level Security (policy tag), mapping table.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan tabel pemetaan `user_branch_access(user_role, kode_cabang)` agar kebijakan baris dapat diubah secara dinamis tanpa menyunting definisi kebijakan kueri.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Kepala cabang Medan dan Surabaya membuka dashboard yang persis sama, namun RLS memastikan masing-masing hanya melihat nasabah di wilayahnya sendiri. Latihan: rancang kebijakan RLS untuk struktur wilayah nasional.</p>

  <h4>Batas Cakupan</h4>
  <p>Berlaku pada mekanisme policy-based SQL Snowflake, BigQuery, dan Redshift.</p>

  <h4>Keterkaitan</h4>
  <p>Wajib diterapkan pada sistem perbankan multi-cabang Bab 17.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengandalkan filter manual di sisi antarmuka BI saja sebagai mekanisme keamanan padahal pengguna masih bisa menembus tabel lewat koneksi SQL langsung.</p>

  <p><strong>Sumber:</strong> <a href="https://docs.snowflake.com/en/user-guide/data-availability">Snowflake: Data Availability</a>; <a href="https://cloud.google.com/blog/products/data-analytics/new-blog-series-bigquery-explained-overview">BigQuery Explained</a>.</p>

  </details>

  <details>
  <summary><h3>C. Dynamic Data Masking, Tokenisasi, dan Pseudonimisasi PII</h3></summary>

  <p><strong>Brief:</strong> Dynamic Data Masking, Tokenisasi, dan Pseudonimisasi PII — Melindungi identitas pribadi (PII) agar tetap dapat dianalisis secara agregat tanpa memaparkan nilai sensitif asli.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 14C: Melindungi identitas pribadi (PII) agar tetap dapat dianalisis secara agregat tanpa memaparkan nilai sensitif asli.</p>

  <h4>Poin bahasan</h4>
  <p>Penyamaran dinamis berdasarkan peran saat kueri dieksekusi (`****-****-1234`), hashing bergaram (salted hash), dan penyimpanan kunci pemetaan token terpisah.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>PII (Personally Identifiable Information), dynamic data masking, tokenization, salted SHA-256.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan token acak tak dapat dibalik (atau hashing bergaram dengan kunci KMS) untuk kebutuhan join `id_nasabah` di lingkungan analitik/non-produksi agar pola perilaku tetap utuh tanpa membocorkan NIK atau nomor HP.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Analis produk melihat nomor kartu tersamarkan sebagai `XXXX-XXXX-XXXX-8821`, sementara tim pencegahan fraud resmi dengan audit log aktif melihat nilai penuh. Latihan: klasifikasikan 10 kolom nasabah ke level Publik, Internal, Rahasia, dan Sangat Rahasia.</p>

  <h4>Batas Cakupan</h4>
  <p>Berfokus pada perlindungan kolom PII di dalam data warehouse.</p>

  <h4>Keterkaitan</h4>
  <p>Mendukung kepatuhan UU PDP Indonesia pada subbab E bab ini.</p>

  <h4>Kesalahan umum</h4>
  <p>Melakukan hash MD5/SHA-256 tanpa salt pada nomor telepon atau NIK karena nilai input pendek sangat mudah ditebak ulang memakai rainbow table.</p>

  <p><strong>Sumber:</strong> <a href="https://docs.snowflake.com/en/user-guide/data-availability">Snowflake: Data Availability</a>; <a href="https://cloud.google.com/blog/products/data-analytics/new-blog-series-bigquery-explained-overview">BigQuery Explained</a>.</p>

  </details>

  <details>
  <summary><h3>D. Enkripsi at-Rest, in-Transit, KMS, dan Audit Logging</h3></summary>

  <p><strong>Brief:</strong> Enkripsi at-Rest, in-Transit, KMS, dan Audit Logging — Menjamin kerahasiaan data dalam penyimpanan serta perjalanan sekaligus merekam seluruh aktivitas pembacaan untuk pemeriksaan forensik.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 14D: Menjamin kerahasiaan data dalam penyimpanan serta perjalanan sekaligus merekam seluruh aktivitas pembacaan untuk pemeriksaan forensik.</p>

  <h4>Poin bahasan</h4>
  <p>Enkripsi TLS saat transmisi, AES-256 di penyimpanan, opsi Customer-Managed Encryption Keys (CMEK/Tri-Secret Secure), dan pemantauan log akses.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>TLS, AES-256, KMS/CMEK, access history / audit log.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Simpan log audit akses kueri di lokasi terpisah yang bersifat append-only dengan akses baca khusus tim keamanan/compliance untuk mencegah modifikasi jejak.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Inspeksi keamanan triwulanan melacak setiap pengguna yang mengeksekusi kueri berisi lebih dari 10.000 baris kolom PII dalam satu minggu untuk memverifikasi keabsahan tugasnya. Latihan: susun daftar 4 alert anomali keamanan berbasis audit log.</p>

  <h4>Batas Cakupan</h4>
  <p>Membahas standar enkripsi dan pencatatan audit tingkat platform cloud data warehouse.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi syarat wajib kepatuhan industri teregulasi Bab 17 dan Bab 18.</p>

  <h4>Kesalahan umum</h4>
  <p>Mencatat siapa yang mengubah skema tetapi lupa mengaktifkan pencatatan siapa yang membaca/mengekspor data sensitif.</p>

  <p><strong>Sumber:</strong> <a href="https://docs.snowflake.com/en/user-guide/data-availability">Snowflake: Data Availability</a>; <a href="https://cloud.google.com/blog/products/data-analytics/new-blog-series-bigquery-explained-overview">BigQuery Explained</a>.</p>

  </details>

  <details>
  <summary><h3>E. Kepatuhan UU Pelindungan Data Pribadi (UU PDP) dan Tata Kelola Retensi</h3></summary>

  <p><strong>Brief:</strong> Kepatuhan UU Pelindungan Data Pribadi (UU PDP) dan Tata Kelola Retensi — Menerjemahkan prinsip regulasi privasi data Indonesia ke dalam desain teknis penyimpanan dan penghapusan warehouse.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 14E: Menerjemahkan prinsip regulasi privasi data Indonesia ke dalam desain teknis penyimpanan dan penghapusan warehouse.</p>

  <h4>Poin bahasan</h4>
  <p>Minimalisasi data, pembatasan tujuan pemrosesan, kebijakan retensi otomatis, dan mekanisme penanganan hak penghapusan data (right to erasure).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>UU No. 27 Tahun 2022 (UU PDP), minimalisasi data, jadwal retensi, penghapusan PII.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pisahkan PII asli ke satu tabel terenkripsi terpusat agar jika ada permintaan penghapusan data yang sah, cukup menghapus/meng-crypto-shred satu catatan kunci tanpa harus menulis ulang jutaan baris fakta historis agregat.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Perusahaan telekomunikasi mengonfigurasi kedaluwarsa otomatis 24 bulan untuk log lokasi rinci pelanggan sambil tetap mempertahankan agregat trafik anonim jangka panjang. Latihan: rancang alur teknis penghapusan data subjek dengan arsitektur kunci terpisah.</p>

  <h4>Batas Cakupan</h4>
  <p>Merupakan pedoman arsitektur teknis data warehouse dan bukan nasihat hukum formal.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi pijakan kepatuhan bagi studi kasus perbankan (Bab 17) dan telco (Bab 18).</p>

  <h4>Kesalahan umum</h4>
  <p>Menyalin salinan mentah penuh tabel produksi berisi NIK ke laptop lokal atau skema QA terbuka tanpa penyamaran PII.</p>

  <p><strong>Sumber:</strong> <a href="https://docs.snowflake.com/en/user-guide/data-availability">Snowflake: Data Availability</a>; <a href="https://cloud.google.com/blog/products/data-analytics/new-blog-series-bigquery-explained-overview">BigQuery Explained</a>.</p>

  </details>

</details>

<details>
<summary><h2>Bab 15: Manajemen Biaya (FinOps) untuk Data Warehouse Cloud</h2></summary>

<p><strong>Catatan:</strong> Mengendalikan anggaran komputasi dan penyimpanan awan melalui visibilitas biaya per tim, pagar pengaman kuota otomatis, dan optimasi kapasitas.</p>

  <details>
  <summary><h3>A. Anatomi Biaya Warehouse Cloud: Compute, Storage, dan Network</h3></summary>

  <p><strong>Brief:</strong> Anatomi Biaya Warehouse Cloud: Compute, Storage, dan Network — Memecah komponen tagihan bulanan ke dalam pendorong utama agar optimasi diarahkan pada pos terbesar.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 15A: Memecah komponen tagihan bulanan ke dalam pendorong utama agar optimasi diarahkan pada pos terbesar.</p>

  <h4>Poin bahasan</h4>
  <p>Porsi komputasi (sering 70–85% dari total tagihan), biaya penyimpanan aktif versus historis/Time Travel/Fail-safe, serta biaya transfer lintas region.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>FinOps, cost attribution, compute dominance, egress cost.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan persamaan biaya per unit wawasan: $\text{Biaya/Kueri} = \frac{\text{Total\_Komputasi\_Tim}}{N_{\text{kueri\_tim}}}$. Lakukan tagging kueri (`QUERY_TAG` di Snowflake, `labels` di BigQuery) agar tiap rupiah terpetakan ke proyek atau divisi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Audit menunjukkan 62% total tagihan warehouse berasal dari satu job ETL rekonsiliasi yang dijalankan tiap 15 menit padahal datanya hanya berubah satu kali sehari. Latihan: petakan porsi biaya 4 kategori beban kerja.</p>

  <h4>Batas Cakupan</h4>
  <p>Mencakup model penghematan biaya lintas platform data warehouse SQL tanpa mengunci harga dinamis sementara.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan keputusan arsitektur Bab 4–10 dengan disiplin anggaran operasional.</p>

  <h4>Kesalahan umum</h4>
  <p>Fokus menghapus beberapa gigabita tabel lama demi menghemat penyimpanan receh sembari membiarkan kebocoran komputasi puluhan kali lebih besar.</p>

  <p><strong>Sumber:</strong> <a href="https://docs.snowflake.com/en/user-guide/warehouses">Snowflake: Warehouses</a>; <a href="https://cloud.google.com/blog/products/data-analytics/new-blog-series-bigquery-explained-overview">BigQuery Explained</a>; <a href="https://docs.cloud.google.com/bigquery/docs/partitioned-tables">BigQuery: Partitioned Tables</a>.</p>

  </details>

  <details>
  <summary><h3>B. Resource Monitors, Quotas, dan Circuit Breaker Biaya</h3></summary>

  <p><strong>Brief:</strong> Resource Monitors, Quotas, dan Circuit Breaker Biaya — Mencegah tagihan meledak akibat kesalahan skrip atau loop kueri menggunakan batas keras otomatis.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 15B: Mencegah tagihan meledak akibat kesalahan skrip atau loop kueri menggunakan batas keras otomatis.</p>

  <h4>Poin bahasan</h4>
  <p>Snowflake Resource Monitor (notify, suspend, suspend immediate), BigQuery `maximum_bytes_billed` dan kuota per pengguna/proyek, serta alert anggaran cloud.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Resource Monitor, `maximum_bytes_billed`, budget alert (50%/80%/100%), circuit breaker.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Terapkan tiga ambang eskalasi: 70% kirim notifikasi peringatan ke tim data, 90% kirim eskalasi ke manajer dan batasi kueri berat, 100% hentikan eksekusi non-kritis otomatis (kecuali beban produksi inti).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Analis baru tidak sengaja menulis kueri tanpa filter tanggal pada tabel 80 TB di BigQuery; parameter `maximum_bytes_billed` 500 GB langsung menggagalkan kueri sebelum menagih biaya besar. Latihan: susun kebijakan kuota untuk 3 jenis lingkungan.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada fitur pagar pengaman biaya resmi Snowflake dan BigQuery.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi tata kelola kueri ad-hoc dan BI serving Bab 16.</p>

  <h4>Kesalahan umum</h4>
  <p>Hanya mengandalkan email peringatan tagihan harian yang terlambat dibaca saat akhir pekan ketika skrip salah sudah menghabiskan kuota bulanan.</p>

  <p><strong>Sumber:</strong> <a href="https://docs.snowflake.com/en/user-guide/warehouses">Snowflake: Warehouses</a>; <a href="https://cloud.google.com/blog/products/data-analytics/new-blog-series-bigquery-explained-overview">BigQuery Explained</a>; <a href="https://docs.cloud.google.com/bigquery/docs/partitioned-tables">BigQuery: Partitioned Tables</a>.</p>

  </details>

  <details>
  <summary><h3>C. Optimasi Jadwal Refresh, Auto-Suspend, dan Right-Sizing</h3></summary>

  <p><strong>Brief:</strong> Optimasi Jadwal Refresh, Auto-Suspend, dan Right-Sizing — Menyesuaikan frekuensi komputasi dengan kebutuhan bisnis nyata guna memangkas pemborosan kapasitas menganggur.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 15C: Menyesuaikan frekuensi komputasi dengan kebutuhan bisnis nyata guna memangkas pemborosan kapasitas menganggur.</p>

  <h4>Poin bahasan</h4>
  <p>Evaluasi SLA segar data (apakah perlu tiap 5 menit atau cukup tiap jam/harian), pemisahan warehouse ETL batch dari BI interaktif, serta penyesuaian auto-suspend agresif.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Right-sizing, refresh cadence, idle credit burn, workload separation.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Penghematan frekuensi: menurunkan jadwal refresh job 4 menit dari tiap 15 menit menjadi tiap 1 jam memangkas jumlah eksekusi sebesar 75% tanpa mengganggu laporan pagi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dengan mengelompokkan 12 pipeline laporan pagi ke dalam satu jendela eksekusi berurutan, virtual warehouse tidak perlu menyala-mati berulang kali sehingga overhead minimum 60 detik jauh berkurang. Latihan: audit jadwal 5 job untuk mencari peluang konsolidasi.</p>

  <h4>Batas Cakupan</h4>
  <p>Berfokus pada optimasi jadwal dan ukuran komputasi data warehouse.</p>

  <h4>Keterkaitan</h4>
  <p>Terhubung langsung dengan desain SLA ETL Bab 11.</p>

  <h4>Kesalahan umum</h4>
  <p>Menjalankan pipeline setiap 5 menit hanya agar terlihat 'hampir real-time' padahal pengguna bisnis hanya membuka laporan satu kali setiap hari Senin.</p>

  <p><strong>Sumber:</strong> <a href="https://docs.snowflake.com/en/user-guide/warehouses">Snowflake: Warehouses</a>; <a href="https://cloud.google.com/blog/products/data-analytics/new-blog-series-bigquery-explained-overview">BigQuery Explained</a>; <a href="https://docs.cloud.google.com/bigquery/docs/partitioned-tables">BigQuery: Partitioned Tables</a>.</p>

  </details>

  <details>
  <summary><h3>D. Strategi Manajemen Biaya Penyimpanan Historis dan Arsip</h3></summary>

  <p><strong>Brief:</strong> Strategi Manajemen Biaya Penyimpanan Historis dan Arsip — Menekan pertumbuhan biaya penyimpanan jangka panjang tanpa mengorbankan kepatuhan audit.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 15D: Menekan pertumbuhan biaya penyimpanan jangka panjang tanpa mengorbankan kepatuhan audit.</p>

  <h4>Poin bahasan</h4>
  <p>Transisi otomatis ke long-term storage (BigQuery 90 hari), pemakaian tabel Transient untuk staging (Snowflake), dan pembersihan tabel klon/sandbox usang.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Long-term storage, table lifecycle expiration, orphan clone cleanup, zero-usage table.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Buat kueri inventaris mingguan untuk mengidentifikasi tabel di atas 100 GB yang tidak pernah dibaca selama 90 hari terakhir, lalu konfirmasi ke pemilik bisnis untuk diarsipkan atau diturunkan masa retensinya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Program pembersihan otomatis sandbox dan tabel staging sementara berumur >30 hari memangkas 38% ukuran penyimpanan total tanpa menghapus satu pun tabel produksi. Latihan: buat aturan retensi 4 tingkat (Temp, Staging, Mart, Arsip).</p>

  <h4>Batas Cakupan</h4>
  <p>Membahas pengelolaan siklus hidup penyimpanan SQL warehouse.</p>

  <h4>Keterkaitan</h4>
  <p>Berkaitan langsung dengan Time Travel/Fail-safe Bab 6 dan dataset lifecycle Bab 7.</p>

  <h4>Kesalahan umum</h4>
  <p>Membiarkan tabel backup manual bernama `fact_trx_backup_final_v2_old` tersimpan permanen bertahun-tahun tanpa tanggal kedaluwarsa.</p>

  <p><strong>Sumber:</strong> <a href="https://docs.snowflake.com/en/user-guide/warehouses">Snowflake: Warehouses</a>; <a href="https://cloud.google.com/blog/products/data-analytics/new-blog-series-bigquery-explained-overview">BigQuery Explained</a>; <a href="https://docs.cloud.google.com/bigquery/docs/partitioned-tables">BigQuery: Partitioned Tables</a>.</p>

  </details>

  <details>
  <summary><h3>E. Showback, Chargeback, dan Dashboard Pemantauan FinOps</h3></summary>

  <p><strong>Brief:</strong> Showback, Chargeback, dan Dashboard Pemantauan FinOps — Menumbuhkan budaya tanggung jawab biaya melalui transparansi penggunaan sumber daya per divisi.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 15E: Menumbuhkan budaya tanggung jawab biaya melalui transparansi penggunaan sumber daya per divisi.</p>

  <h4>Poin bahasan</h4>
  <p>Laporan pemakaian komputasi mingguan berbasis query tag, membedakan showback (transparansi informasi) dari chargeback (pembebanan anggaran internal), serta KPI efisiensi.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Showback, chargeback, cost per TB scanned, top-10 expensive queries.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Lacak 4 metrik mingguan di dashboard FinOps: total konsumsi terhadap anggaran, biaya per divisi, daftar 10 kueri termahal, dan tren pertumbuhan penyimpanan bulanan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Begitu tiap kepala tim menerima ringkasan mingguan 5 kueri termahal miliknya, tim analitik secara sukarela memperbaiki join silang dan memangkas biaya komputasi divisi sebesar 29% dalam sebulan. Latihan: rancang tata letak dashboard FinOps satu halaman.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada tata kelola biaya data warehouse internal organisasi.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi siklus pengelolaan platform sebelum membahas konsumsi BI di Bab 16.</p>

  <h4>Kesalahan umum</h4>
  <p>Menempatkan seluruh tagihan warehouse di satu pos anggaran IT terpusat sehingga tim bisnis tidak melihat dampak biaya dari kueri boros yang mereka minta.</p>

  <p><strong>Sumber:</strong> <a href="https://docs.snowflake.com/en/user-guide/warehouses">Snowflake: Warehouses</a>; <a href="https://cloud.google.com/blog/products/data-analytics/new-blog-series-bigquery-explained-overview">BigQuery Explained</a>; <a href="https://docs.cloud.google.com/bigquery/docs/partitioned-tables">BigQuery: Partitioned Tables</a>.</p>

  </details>

</details>

<details>
<summary><h2>Bab 16: Integrasi Business Intelligence (BI), Reporting, dan Serving Layer</h2></summary>

<p><strong>Catatan:</strong> Menghubungkan data warehouse ke alat BI dan pelaporan manajemen dengan latensi rendah, angka yang akurat, serta tata kelola self-service yang aman.</p>

  <details>
  <summary><h3>A. Arsitektur Koneksi BI: Live Query vs Scheduled Extract</h3></summary>

  <p><strong>Brief:</strong> Arsitektur Koneksi BI: Live Query vs Scheduled Extract — Memilih mode koneksi yang tepat antara pembacaan langsung ke warehouse atau pemuatan ekstrak terkompresi di sisi alat BI.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 16A: Memilih mode koneksi yang tepat antara pembacaan langsung ke warehouse atau pemuatan ekstrak terkompresi di sisi alat BI.</p>

  <h4>Poin bahasan</h4>
  <p>Trade-off kesegaran data, biaya komputasi per klik filter, batasan ukuran memori server BI, dan keamanan baris (RLS).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Live connection, BI extract, cache TTL, concurrency trade-off.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan extract terjadwal untuk dashboard ringkasan eksekutif dengan data harian stabil yang dibuka ratusan orang; gunakan live query (dengan semantic/materialized view cepat) untuk eksplorasi detail berskala besar atau kebutuhan data segar per jam.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Laporan kinerja harian nasional 120 cabang disajikan dari extract pagi agar tidak menyalakan komputasi warehouse berulang kali setiap kali filter wilayah diganti. Latihan: pilih mode koneksi ideal untuk 4 skenario dashboard.</p>

  <h4>Batas Cakupan</h4>
  <p>Membahas integrasi alat BI SQL ke data warehouse tanpa mempromosikan vendor tunggal tertentu.</p>

  <h4>Keterkaitan</h4>
  <p>Memanfaatkan kapabilitas result cache Snowflake (Bab 4) dan BI Engine BigQuery (Bab 7).</p>

  <h4>Kesalahan umum</h4>
  <p>Menghubungkan 100 dashboard operasional dengan mode live query langsung ke tabel fakta mentah tanpa pra-agregasi sehingga biaya dan antrean melonjak.</p>

  <p><strong>Sumber:</strong> <a href="https://www.kimballgroup.com/data-warehouse-business-intelligence-resources/kimball-techniques/dimensional-modeling-techniques/">Kimball Group</a>; <a href="https://docs.snowflake.com/en/user-guide/warehouses">Snowflake: Warehouses</a>; <a href="https://cloud.google.com/blog/products/data-analytics/new-blog-series-bigquery-explained-overview">BigQuery Explained</a>.</p>

  </details>

  <details>
  <summary><h3>B. Desain Data Mart Khusus Dashboard Berkinerja Tinggi</h3></summary>

  <p><strong>Brief:</strong> Desain Data Mart Khusus Dashboard Berkinerja Tinggi — Menyesuaikan bentuk tabel serving agar setiap grafik di halaman utama termuat dalam target SLA 1–3 detik.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 16B: Menyesuaikan bentuk tabel serving agar setiap grafik di halaman utama termuat dalam target SLA 1–3 detik.</p>

  <h4>Poin bahasan</h4>
  <p>Tabel pra-agregasi harian/mingguan, pembatasan jumlah kolom hanya yang dipakai visualisasi, penghindaran ekspresi regex berat saat runtime dashboard.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pre-aggregated mart, SLA load time (<3 s), pushed-down filter.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung rasio klik-ke-baris: jika dashboard hanya menampilkan grafik 12 bulan terakhir, batasi sumber tabel ke partisi 13–24 bulan alih-alih memindai histori 10 tahun penuh setiap filter dibuka.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Membuat `mart_dashboard_direksi` berisi 15 metrik agregat harian memangkas ukuran baca per buka halaman dari 40 GB menjadi 12 MB dengan waktu muat stabil di bawah 1,5 detik. Latihan: optimalkan satu desain dashboard lambat yang berisi 8 grafik berbeda.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada desain sisi warehouse untuk performa BI.</p>

  <h4>Keterkaitan</h4>
  <p>Menerapkan teknik materialized view (Bab 5 & 9) serta semantic layer (Bab 12).</p>

  <h4>Kesalahan umum</h4>
  <p>Memasukkan logika `CASE WHEN` 80 baris dan join 12 tabel langsung sebagai custom SQL di dalam alat BI sehingga tidak bisa dioptimalkan atau dipakai ulang.</p>

  <p><strong>Sumber:</strong> <a href="https://www.kimballgroup.com/data-warehouse-business-intelligence-resources/kimball-techniques/dimensional-modeling-techniques/">Kimball Group</a>; <a href="https://docs.snowflake.com/en/user-guide/warehouses">Snowflake: Warehouses</a>; <a href="https://cloud.google.com/blog/products/data-analytics/new-blog-series-bigquery-explained-overview">BigQuery Explained</a>.</p>

  </details>

  <details>
  <summary><h3>C. Tata Kelola Self-Service BI dan Pencegahan Spreadmart</h3></summary>

  <p><strong>Brief:</strong> Tata Kelola Self-Service BI dan Pencegahan Spreadmart — Memberdayakan analis bisnis melakukan eksplorasi mandiri tanpa mengorbankan konsistensi definisi atau keamanan.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 16C: Memberdayakan analis bisnis melakukan eksplorasi mandiri tanpa mengorbankan konsistensi definisi atau keamanan.</p>

  <h4>Poin bahasan</h4>
  <p>Penggunaan dataset terkurasi (certified datasets), pelatihan literasi SQL/filter dasar, larangan unduh masal PII ke spreadsheet lokal (spreadmart).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Self-service BI, certified dataset, spreadmart, row export cap.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Terapkan tiga lapis akses: pengguna umum cukup memfilter dashboard tersertifikasi; analis terlatih memakai semantic layer terkurasi; hanya insinyur data yang mengakses lapisan Silver/Bronze.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Setelah mensertifikasi 12 dataset utama lengkap dengan kamus metriknya, jumlah pertanyaan 'mengapa angka kita beda?' antar rapat mingguan turun drastis. Latihan: susun panduan singkat 5 aturan emas eksplorasi mandiri bagi analis bisnis.</p>

  <h4>Batas Cakupan</h4>
  <p>Berfokus pada tata kelola konsumsi data warehouse oleh pengguna bisnis.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi tata kelola RBAC dan masking PII Bab 14.</p>

  <h4>Kesalahan umum</h4>
  <p>Membuka seluruh skema warehouse mentah ke ratusan pengguna bisnis tanpa dataset tersertifikasi sehingga muncul puluhan versi laporan saling bertentangan.</p>

  <p><strong>Sumber:</strong> <a href="https://www.kimballgroup.com/data-warehouse-business-intelligence-resources/kimball-techniques/dimensional-modeling-techniques/">Kimball Group</a>; <a href="https://docs.snowflake.com/en/user-guide/warehouses">Snowflake: Warehouses</a>; <a href="https://cloud.google.com/blog/products/data-analytics/new-blog-series-bigquery-explained-overview">BigQuery Explained</a>.</p>

  </details>

  <details>
  <summary><h3>D. Pelaporan Terjadwal, Audit Versi Laporan, dan Distribusi Aman</h3></summary>

  <p><strong>Brief:</strong> Pelaporan Terjadwal, Audit Versi Laporan, dan Distribusi Aman — Mengirimkan laporan rutin eksekutif maupun regulasi secara tepat waktu dengan jejak verifikasi yang dapat dipertanggungjawabkan.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 16D: Mengirimkan laporan rutin eksekutif maupun regulasi secara tepat waktu dengan jejak verifikasi yang dapat dipertanggungjawabkan.</p>

  <h4>Poin bahasan</h4>
  <p>Ketergantungan pengiriman laporan pada selesainya uji kualitas data (event-driven trigger), penanda waktu data (`as_of_timestamp`), dan kontrol distribusi PDF/link aman.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Event-driven reporting, `as_of_timestamp`, sign-off checkpoint, access-controlled link.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jangan jadwalkan pengiriman email laporan berdasarkan jam buta (mis. pukul 07.00 tepat); kaitkan pemicu kirim dengan sinyal `PASS` dari job rekonsiliasi dan uji kualitas data.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Ketika pemuatan data pagi tertunda 30 menit akibat gangguan sumber, mekanisme event-driven menahan email laporan hingga data terverifikasi lengkap sehingga direksi tidak menerima grafik kosong. Latihan: susun alur validasi pra-kirim laporan bulanan.</p>

  <h4>Batas Cakupan</h4>
  <p>Mencakup otomasi distribusi pelaporan dari data warehouse.</p>

  <h4>Keterkaitan</h4>
  <p>Berkaitan langsung dengan pemantauan kualitas data Bab 13.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengirimkan PDF laporan berisikan angka parsial setiap pukul 06.00 pagi ketika proses penutupan batch masih berjalan di latar belakang.</p>

  <p><strong>Sumber:</strong> <a href="https://www.kimballgroup.com/data-warehouse-business-intelligence-resources/kimball-techniques/dimensional-modeling-techniques/">Kimball Group</a>; <a href="https://docs.snowflake.com/en/user-guide/warehouses">Snowflake: Warehouses</a>; <a href="https://cloud.google.com/blog/products/data-analytics/new-blog-series-bigquery-explained-overview">BigQuery Explained</a>.</p>

  </details>

  <details>
  <summary><h3>E. Pengukuran Adopsi, Pengamatan Kueri BI, dan Pensiun Dashboard</h3></summary>

  <p><strong>Brief:</strong> Pengukuran Adopsi, Pengamatan Kueri BI, dan Pensiun Dashboard — Menjaga lingkungan pelaporan tetap ramping dengan melacak dashboard mana yang benar-benar dipakai dan mengarsipkan sisanya.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 16E: Menjaga lingkungan pelaporan tetap ramping dengan melacak dashboard mana yang benar-benar dipakai dan mengarsipkan sisanya.</p>

  <h4>Poin bahasan</h4>
  <p>Log kunjungan dashboard, rasio kueri lambat (>10 detik), survei kebutuhan pengguna berkala, dan siklus pensiun dashboard usang.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Dashboard adoption, P95 query latency, deprecation cycle.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Lakukan audit per kuartal: setiap dashboard tanpa kunjungan pengguna aktif selama 90 hari dimasukkan ke daftar arsip 30 hari sebelum dihentikan jadwal refresh-nya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Penghentian refresh otomatis terhadap 65 dashboard kampanye lama yang sudah tidak dibuka selama 6 bulan menghemat 18% konsumsi komputasi warehouse BI. Latihan: susun daftar 4 metrik kesehatan portofolio BI.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada pengelolaan siklus hidup produk pelaporan berbasis data warehouse.</p>

  <h4>Keterkaitan</h4>
  <p>Mengakhiri bab teknis umum sebelum masuk ke dua studi kasus industri Indonesia (Bab 17 dan Bab 18).</p>

  <h4>Kesalahan umum</h4>
  <p>Mempertahankan ratusan dashboard lama aktif selamanya sehingga tim data habis waktu memperbaiki kerusakan yang tidak lagi dibaca siapa pun.</p>

  <p><strong>Sumber:</strong> <a href="https://www.kimballgroup.com/data-warehouse-business-intelligence-resources/kimball-techniques/dimensional-modeling-techniques/">Kimball Group</a>; <a href="https://docs.snowflake.com/en/user-guide/warehouses">Snowflake: Warehouses</a>; <a href="https://cloud.google.com/blog/products/data-analytics/new-blog-series-bigquery-explained-overview">BigQuery Explained</a>.</p>

  </details>

</details>

<details>
<summary><h2>Bab 17: Studi Kasus Industri Indonesia: Perbankan</h2></summary>

<p><strong>Catatan:</strong> Menerapkan seluruh prinsip data warehouse awan pada tantangan nyata perbankan Indonesia: rekonsiliasi core banking, KYC/AML, skor kredit, pelaporan OJK/BI, dan kepatuhan UU PDP.</p>

  <details>
  <summary><h3>A. Arsitektur Rekonsiliasi Core Banking dan Buku Besar (GL)</h3></summary>

  <p><strong>Brief:</strong> Arsitektur Rekonsiliasi Core Banking dan Buku Besar (GL) — Membangun pusat kebenaran finansial yang menyatukan mutasi rekening dari kanal ATM, mobile banking, QRIS, dan core banking.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 17A: Membangun pusat kebenaran finansial yang menyatukan mutasi rekening dari kanal ATM, mobile banking, QRIS, dan core banking.</p>

  <h4>Poin bahasan</h4>
  <p>Struktur transaksi dua sisi (debet-kredit), pencocokan referensi lintas kanal (switch vs core), penanganan transaksi menggantung (in-flight settlement), dan jendela cutoff H+0/H+1.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Core banking, General Ledger (GL), three-way reconciliation, cutoff time WIB.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Aturan keseimbangan wajib pada setiap tanggal posting: $\sum \text{Debet}_{d} - \sum \text{Kredit}_{d} = 0$. Pisahkan kolom `tgl_transaksi` (kejadian nasabah) dari `tgl_posting` (pencatatan buku besar).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah bank nasional memproses puluhan juta transaksi QRIS dan transfer harian; pipeline rekonsiliasi otomatis mengidentifikasi 140 transaksi selisih dalam 12 menit dibandingkan proses manual sebelumnya yang memakan waktu setengah hari. Latihan: rancang star schema rekonsiliasi multi-kanal.</p>

  <h4>Batas Cakupan</h4>
  <p>Studi kasus konseptual arsitektur data warehouse perbankan Indonesia; tidak menampilkan data nasabah nyata maupun detail internal lembaga tertentu.</p>

  <h4>Keterkaitan</h4>
  <p>Menggabungkan pola grain Bab 2, idempotensi Bab 11, dan uji rekonsiliasi Bab 13.</p>

  <h4>Kesalahan umum</h4>
  <p>Mencampur tanggal transaksi waktu lokal perangkat dengan tanggal posting server tanpa konversi zona waktu standar sehingga posisi saldo harian tidak pernah cocok.</p>

  <p><strong>Sumber:</strong> <a href="https://www.kimballgroup.com/data-warehouse-business-intelligence-resources/kimball-techniques/dimensional-modeling-techniques/">Kimball Group</a>; <a href="https://docs.snowflake.com/en/user-guide/data-availability">Snowflake: Data Availability</a>; <a href="https://docs.cloud.google.com/bigquery/docs/partitioned-tables">BigQuery: Partitioned Tables</a>.</p>

  </details>

  <details>
  <summary><h3>B. Data Mart KYC, Anti-Money Laundering (AML), dan Pemantauan Fraud</h3></summary>

  <p><strong>Brief:</strong> Data Mart KYC, Anti-Money Laundering (AML), dan Pemantauan Fraud — Menyediakan konteks historis nasabah dan agregasi perilaku transaksi untuk mendeteksi anomali pencucian uang atau penipuan.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 17B: Menyediakan konteks historis nasabah dan agregasi perilaku transaksi untuk mendeteksi anomali pencucian uang atau penipuan.</p>

  <h4>Poin bahasan</h4>
  <p>Riwayat profil KYC dengan SCD Tipe 2, agregasi velocity transaksi (harian, 7 hari, 30 hari), pencocokan daftar sanksi/PEP, dan auditabilitas alasan flag.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>KYC (Know Your Customer), AML (Anti-Money Laundering), velocity feature, SCD Tipe 2.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan sliding window SQL (`RANGE BETWEEN INTERVAL 7 DAY PRECEDING AND CURRENT ROW`) di atas tabel fakta terpartisi tanggal untuk menghitung lonjakan frekuensi dan total nominal per rekening.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Aturan pemantauan AML menandai rekening yang menerima puluhan transfer masuk kecil lalu segera meneruskannya keluar ke satu akun tujuan baru di luar profil penghasilan KYC. Latihan: tulis kueri window function deteksi pola structuring sederhana.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada analitik batch/micro-batch di data warehouse SQL; mesin scoring real-time sub-10 ms berada di luar lingkup buku ini.</p>

  <h4>Keterkaitan</h4>
  <p>Menerapkan langsung konsep SCD Tipe 2 Bab 2 dan tata kelola akses ketat Bab 14.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan SCD Tipe 1 pada profil pekerjaan/risiko KYC sehingga auditor tidak dapat melihat status risiko nasabah pada tanggal terjadinya transaksi mencurigakan.</p>

  <p><strong>Sumber:</strong> <a href="https://www.kimballgroup.com/data-warehouse-business-intelligence-resources/kimball-techniques/dimensional-modeling-techniques/">Kimball Group</a>; <a href="https://docs.snowflake.com/en/user-guide/data-availability">Snowflake: Data Availability</a>; <a href="https://docs.cloud.google.com/bigquery/docs/partitioned-tables">BigQuery: Partitioned Tables</a>.</p>

  </details>

  <details>
  <summary><h3>C. Pipeline Fitur Skor Kredit dan Pemantauan Portofolio KPR/Kredit</h3></summary>

  <p><strong>Brief:</strong> Pipeline Fitur Skor Kredit dan Pemantauan Portofolio KPR/Kredit — Menyusun tabel fitur historis yang konsisten antara tahap pelatihan model risiko dan pelaporan kualitas portofolio kredit.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 17C: Menyusun tabel fitur historis yang konsisten antara tahap pelatihan model risiko dan pelaporan kualitas portofolio kredit.</p>

  <h4>Poin bahasan</h4>
  <p>Accumulating snapshot siklus hidup pinjaman, periodic snapshot akhir bulan kolektibilitas (Lancar hingga Macet), serta pencegahan data leakage masa depan.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>DPD (Days Past Due), Kolektibilitas 1–5, NPL ratio, point-in-time join, data leakage.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pastikan seluruh fitur pelatihan pada tanggal observasi $t$ hanya mengambil data dengan `tgl_tersedia <= t` (point-in-time correctness) agar kinerja model di produksi tidak jatuh drastis.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Tim risiko menggabungkan histori DPD 24 bulan dengan tren arus kas saldo rata-rata untuk membangun skor kredit segmen UMKM yang stabil dan terdokumentasi. Latihan: rancang DDL `fact_snapshot_kredit_bulanan` beserta metrik NPL.</p>

  <h4>Batas Cakupan</h4>
  <p>Berfokus pada penyediaan fitur dan pelaporan kredit di data warehouse SQL.</p>

  <h4>Keterkaitan</h4>
  <p>Menggunakan accumulating dan periodic snapshot dari Bab 2 serta semantic layer rasio NPL dari Bab 12.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghitung fitur pelatihan memakai nilai status pembayaran akhir saat ini sehingga informasi masa depan bocor ke dalam model.</p>

  <p><strong>Sumber:</strong> <a href="https://www.kimballgroup.com/data-warehouse-business-intelligence-resources/kimball-techniques/dimensional-modeling-techniques/">Kimball Group</a>; <a href="https://docs.snowflake.com/en/user-guide/data-availability">Snowflake: Data Availability</a>; <a href="https://docs.cloud.google.com/bigquery/docs/partitioned-tables">BigQuery: Partitioned Tables</a>.</p>

  </details>

  <details>
  <summary><h3>D. Otomasi Pelaporan Regulator (OJK / Bank Indonesia)</h3></summary>

  <p><strong>Brief:</strong> Otomasi Pelaporan Regulator (OJK / Bank Indonesia) — Membangun jalur terverifikasi yang dapat diaudit dari tabel fakta inti hingga berkas pelaporan berkala regulator.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 17D: Membangun jalur terverifikasi yang dapat diaudit dari tabel fakta inti hingga berkas pelaporan berkala regulator.</p>

  <h4>Poin bahasan</h4>
  <p>Konsistensi definisi kategori sektor ekonomi, pembekuan snapshot posisi akhir bulan (month-end freeze), kontrol maker-checker, dan lineage penuh tiap baris laporan.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Month-end snapshot freeze, maker-checker approval, regulator lineage, control total.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Setiap kali laporan periode bulan $m$ disahkan, bekukan snapshot tabel sumber memakai zero-copy clone atau partisi terkunci read-only agar nilai historis pelaporan dapat direproduksi persis kapan saja.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Bank mengubah alur pelaporan manual berbasis puluhan lembar kerja spreadsheet menjadi mart regulator terstandar dengan validasi silang otomatis sebelum disetujui pejabat kepatuhan. Latihan: petakan alur kontrol 4 tahap sebelum rilis laporan bulanan.</p>

  <h4>Batas Cakupan</h4>
  <p>Uraian konseptual arsitektur pelaporan data warehouse; kewajiban detail peraturan mengacu pada dokumen resmi OJK/BI terkini.</p>

  <h4>Keterkaitan</h4>
  <p>Menerapkan prinsip Time Travel/clone Bab 6, lineage Bab 13, dan auditability Bab 14.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengirimkan laporan regulator dari kueri dinamis langsung ke tabel mutable tanpa membekukan snapshot posisi penutupan.</p>

  <p><strong>Sumber:</strong> <a href="https://www.kimballgroup.com/data-warehouse-business-intelligence-resources/kimball-techniques/dimensional-modeling-techniques/">Kimball Group</a>; <a href="https://docs.snowflake.com/en/user-guide/data-availability">Snowflake: Data Availability</a>; <a href="https://docs.cloud.google.com/bigquery/docs/partitioned-tables">BigQuery: Partitioned Tables</a>.</p>

  </details>

  <details>
  <summary><h3>E. Isolasi Data Sensitif, Residensi Cloud, dan Kepatuhan UU PDP di Bank</h3></summary>

  <p><strong>Brief:</strong> Isolasi Data Sensitif, Residensi Cloud, dan Kepatuhan UU PDP di Bank — Mengamankan seluruh siklus hidup data nasabah dalam ekosistem warehouse awan sesuai standar keamanan dan privasi nasional.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 17E: Mengamankan seluruh siklus hidup data nasabah dalam ekosistem warehouse awan sesuai standar keamanan dan privasi nasional.</p>

  <h4>Poin bahasan</h4>
  <p>Pemilihan region data lokal (mis. Jakarta), enkripsi CMEK, pemisahan akses ketat antara tim analitik umum dan pemegang kunci PII, serta pencatatan audit penuh.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Data residency, CMEK/KMS, dynamic masking, UU PDP, segregation of duties.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Terapkan aturan nol-salinan mentah: tidak ada PII terbuka di lingkungan dev/QA/sandbox; seluruh pengujian menggunakan tokenisasi atau data sintetis yang menjaga distribusi statistik.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Audit keamanan internal memastikan hanya 3 peran resmi anti-fraud yang dapat membuka atribut NIK/nomor kontak lengkap, itu pun tercatat dalam access history yang dimonitor harian. Latihan: susun matriks kontrol keamanan 5 lapis untuk warehouse perbankan.</p>

  <h4>Batas Cakupan</h4>
  <p>Berfokus pada rancangan teknis pengamanan data warehouse dan bukan opini hukum kepatuhan.</p>

  <h4>Keterkaitan</h4>
  <p>Mengintegrasikan seluruh materi keamanan Bab 14 ke dalam kasus perbankan nyata.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyimpan dump tabel produksi berisi data nasabah utuh di dataset pengujian sementara tanpa kebijakan kedaluwarsa atau masking.</p>

  <p><strong>Sumber:</strong> <a href="https://www.kimballgroup.com/data-warehouse-business-intelligence-resources/kimball-techniques/dimensional-modeling-techniques/">Kimball Group</a>; <a href="https://docs.snowflake.com/en/user-guide/data-availability">Snowflake: Data Availability</a>; <a href="https://docs.cloud.google.com/bigquery/docs/partitioned-tables">BigQuery: Partitioned Tables</a>.</p>

  </details>

</details>

<details>
<summary><h2>Bab 18: Studi Kasus Industri Indonesia: Telekomunikasi</h2></summary>

<p><strong>Catatan:</strong> Menerapkan arsitektur data warehouse modern untuk volume petabita industri telekomunikasi Indonesia: ingesti CDR, prediksi churn, KPI jaringan QoS, ARPU, dan migrasi hybrid.</p>

  <details>
  <summary><h3>A. Ingesti dan Pemodelan Call Detail Records (CDR) Skala Petabita</h3></summary>

  <p><strong>Brief:</strong> Ingesti dan Pemodelan Call Detail Records (CDR) Skala Petabita — Menangani miliaran catatan panggilan, SMS, dan sesi data harian tanpa meledakkan anggaran penyimpanan atau waktu kueri.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 18A: Menangani miliaran catatan panggilan, SMS, dan sesi data harian tanpa meledakkan anggaran penyimpanan atau waktu kueri.</p>

  <h4>Poin bahasan</h4>
  <p>Pemilihan format kolumnar terkompresi, partisi harian/bulanan berdasarkan waktu kejadian, clustering berdasarkan ID menara dan layanan, serta pemisahan data panas dan dingin.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>CDR (Call Detail Record), XDR data session, hot-warm-cold tiering, compression ratio.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Dengan volume 2–5 miliar baris CDR per hari, pemangkasan 1 kolom teks berlebih menghemat ratusan gigabita mentah per hari. Terapkan long-term storage otomatis dan agregasi rollup setelah 90 hari.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Operator seluler nasional memodelkan `fact_cdr_harian` terpartisi `tgl_kejadian` dan ter-cluster `(kode_provinsi, kode_layanan)` sehingga analitik regional tetap selesai di bawah 10 detik. Latihan: estimasi volume tahunan dan pilih kombinasi partisi-klaster.</p>

  <h4>Batas Cakupan</h4>
  <p>Berfokus pada penyimpanan dan pemodelan batch/micro-batch CDR di data warehouse SQL; bukan antrean broker streaming atau basis data NoSQL.</p>

  <h4>Keterkaitan</h4>
  <p>Mengaplikasikan encoding kolumnar Bab 3 dan partitioning/clustering Bab 8.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyimpan seluruh atribut mentah JSON panjang tanpa ekstraksi kolom kunci ke dalam struktur kolumnar sehingga pemindaian agregasi menjadi sangat mahal.</p>

  <p><strong>Sumber:</strong> <a href="https://docs.cloud.google.com/bigquery/docs/partitioned-tables">BigQuery: Partitioned Tables</a>; <a href="https://docs.cloud.google.com/bigquery/docs/clustered-tables">BigQuery: Clustered Tables</a>; <a href="https://docs.snowflake.com/en/user-guide/tables-clustering-micropartitions">Snowflake: Micro-partitions</a>; <a href="https://docs.aws.amazon.com/redshift/latest/dg/c_choosing_dist_sort.html">Redshift: Distribution Styles</a>.</p>

  </details>

  <details>
  <summary><h3>B. Data Mart Prediksi Churn dan Retensi Pelanggan Prabayar</h3></summary>

  <p><strong>Brief:</strong> Data Mart Prediksi Churn dan Retensi Pelanggan Prabayar — Menyatukan pola isi ulang, pemakaian kuota, keluhan call center, dan masa aktif nomor untuk mengidentifikasi risiko churn lebih awal.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 18B: Menyatukan pola isi ulang, pemakaian kuota, keluhan call center, dan masa aktif nomor untuk mengidentifikasi risiko churn lebih awal.</p>

  <h4>Poin bahasan</h4>
  <p>Definisi operasional churn (mis. tidak ada aktivitas berbayar 30/60/90 hari), pembuatan fitur mingguan ber-snapshot, dan penyaluran segmen ke sistem kampanye retensi.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Churn definition, RFM features (Recency, Frequency, Monetary), Reverse ETL activation.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung fitur perilaku per pelanggan dalam jendela bergulir 7, 14, dan 30 hari dibanding rata-rata sebelumnya; penurunan drastis pemakaian kuota diiringi berakhirnya masa aktif menjadi sinyal kuat.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Tabel `mart_churn_mingguan` memasok daftar prioritas pelanggan bernilai tinggi ke aplikasi CRM retensi setiap Senin pagi sehingga tim kampanye dapat menawarkan paket yang relevan. Latihan: rancang daftar 8 fitur utama prediksi churn prabayar.</p>

  <h4>Batas Cakupan</h4>
  <p>Studi kasus konseptual analitik data warehouse telco dengan data abstrak.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan periodic snapshot Bab 2, semantic layer Bab 12, dan Reverse ETL Bab 12.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyamakan definisi churn pelanggan prabayar dan pascabayar padahal pola penagihan dan siklus masa tenggang keduanya sangat berbeda.</p>

  <p><strong>Sumber:</strong> <a href="https://docs.cloud.google.com/bigquery/docs/partitioned-tables">BigQuery: Partitioned Tables</a>; <a href="https://docs.cloud.google.com/bigquery/docs/clustered-tables">BigQuery: Clustered Tables</a>; <a href="https://docs.snowflake.com/en/user-guide/tables-clustering-micropartitions">Snowflake: Micro-partitions</a>; <a href="https://docs.aws.amazon.com/redshift/latest/dg/c_choosing_dist_sort.html">Redshift: Distribution Styles</a>.</p>

  </details>

  <details>
  <summary><h3>C. Analitik Kualitas Layanan Jaringan (QoS) dan Pemetaan Menara BTS</h3></summary>

  <p><strong>Brief:</strong> Analitik Kualitas Layanan Jaringan (QoS) dan Pemetaan Menara BTS — Memproses metrik kinerja ribuan menara BTS lintas kepulauan untuk mempercepat deteksi penurunan kualitas layanan.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 18C: Memproses metrik kinerja ribuan menara BTS lintas kepulauan untuk mempercepat deteksi penurunan kualitas layanan.</p>

  <h4>Poin bahasan</h4>
  <p>Penggabungan log teknis cell-site dengan dimensi geografis hierarkis, perhitungan persentil latensi dan drop-call rate menggunakan fungsi aproksimasi.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>QoS (Quality of Service), drop-call rate, latency P95, `APPROX_QUANTILES`.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan fungsi `APPROX_QUANTILES(latency_ms, 100)[OFFSET(95)]` pada agregasi per jam per menara untuk memangkas biaya memori dibandingkan pengurutan eksak lintas ratusan juta sesi data.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Peta panas gangguan jaringan mendeteksi peningkatan lonjakan latensi di satu klaster kecamatan dalam 15 menit setelah gangguan daya listrik lokal terjadi. Latihan: susun skema agregasi rollup menara per jam dan per hari.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada pengolahan analitik KPI jaringan pada data warehouse SQL.</p>

  <h4>Keterkaitan</h4>
  <p>Menerapkan fungsi aproksimasi Bab 9 dan desain serving cepat Bab 16.</p>

  <h4>Kesalahan umum</h4>
  <p>Menampilkan rata-rata latensi saja tanpa persentil P95/P99 sehingga gangguan parah yang dialami 5% pengguna padat tertutup oleh angka rata-rata normal.</p>

  <p><strong>Sumber:</strong> <a href="https://docs.cloud.google.com/bigquery/docs/partitioned-tables">BigQuery: Partitioned Tables</a>; <a href="https://docs.cloud.google.com/bigquery/docs/clustered-tables">BigQuery: Clustered Tables</a>; <a href="https://docs.snowflake.com/en/user-guide/tables-clustering-micropartitions">Snowflake: Micro-partitions</a>; <a href="https://docs.aws.amazon.com/redshift/latest/dg/c_choosing_dist_sort.html">Redshift: Distribution Styles</a>.</p>

  </details>

  <details>
  <summary><h3>D. Perhitungan ARPU, Rekonsiliasi Billing, dan Deteksi Kebocoran Pendapatan</h3></summary>

  <p><strong>Brief:</strong> Perhitungan ARPU, Rekonsiliasi Billing, dan Deteksi Kebocoran Pendapatan — Memastikan seluruh pemakaian jaringan tercatat, ditagihkan, dan diakui sebagai pendapatan secara akurat.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 18D: Memastikan seluruh pemakaian jaringan tercatat, ditagihkan, dan diakui sebagai pendapatan secara akurat.</p>

  <h4>Poin bahasan</h4>
  <p>Pencocokan silang antara catatan pemakaian jaringan (mediation/CDR) dan sistem penagihan (billing), perhitungan ARPU/AMPU yang konsisten, serta pelacakan anomali rating.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>ARPU (Average Revenue Per User), Revenue Assurance, mediation-to-billing reconciliation.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus baku: $\text{ARPU}_m = \frac{\sum \text{Pendapatan\_Bersih}_m}{\text{Pelanggan\_Aktif\_Rata2}_m}$. Pastikan pembilang dan penyebut disatukan di semantic layer agar angka konsisten antar laporan direksi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Rekonsiliasi harian menemukan selisih rating pada satu kode paket promo baru yang belum terpetakan di sistem penagihan sehingga potensi kebocoran pendapatan berhasil dihentikan pada hari yang sama. Latihan: rancang uji rekonsiliasi CDR terhadap tagihan.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada arsitektur analitik revenue assurance di warehouse.</p>

  <h4>Keterkaitan</h4>
  <p>Menggabungkan tata kelola metrik rasio Bab 12 dan rekonsiliasi otomatis Bab 13.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghitung ARPU dengan membagi total pendapatan kotor terhadap jumlah seluruh nomor SIM yang pernah aktif tanpa mengecualikan kartu hangus.</p>

  <p><strong>Sumber:</strong> <a href="https://docs.cloud.google.com/bigquery/docs/partitioned-tables">BigQuery: Partitioned Tables</a>; <a href="https://docs.cloud.google.com/bigquery/docs/clustered-tables">BigQuery: Clustered Tables</a>; <a href="https://docs.snowflake.com/en/user-guide/tables-clustering-micropartitions">Snowflake: Micro-partitions</a>; <a href="https://docs.aws.amazon.com/redshift/latest/dg/c_choosing_dist_sort.html">Redshift: Distribution Styles</a>.</p>

  </details>

  <details>
  <summary><h3>E. Strategi Migrasi On-Premises ke Arsitektur Cloud Hybrid</h3></summary>

  <p><strong>Brief:</strong> Strategi Migrasi On-Premises ke Arsitektur Cloud Hybrid — Menjalankan perpindahan bertahap dari gudang data lokal berkapasitas besar menuju awan tanpa mengganggu operasional bisnis harian.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 18E: Menjalankan perpindahan bertahap dari gudang data lokal berkapasitas besar menuju awan tanpa mengganggu operasional bisnis harian.</p>

  <h4>Poin bahasan</h4>
  <p>Pola dual-run paralel, pengujian kesetaraan hasil (parity validation), pemindahan bertahap per data mart, manajemen bandwidth transfer awal, dan penutupan terukur sistem lama.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Strangler fig migration, dual-run parity, shadow traffic, decommissioning checklist.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kriteria perpindahan satu mart ke produksi awan: selisih nilai KPI utama terhadap sistem lama wajib 0% selama minimal 14 hari kerja berturut-turut, SLA waktu selesai terpenuhi, dan biaya komputasi harian berada dalam anggaran.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Operator migrasikan 12 data mart utama secara bertahap selama 9 bulan dimulai dari laporan manajemen risiko yang paling sedikit ketergantungannya, lalu diakhiri dengan arsip CDR historis. Latihan: susun peta jalan migrasi 4 fase beserta kriteria lulus tiap fase.</p>

  <h4>Batas Cakupan</h4>
  <p>Berfokus pada migrasi data warehouse SQL ke platform awan; migrasi aplikasi OLTP atau NoSQL di luar cakupan buku ini.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup keseluruhan buku dengan memadukan evaluasi platform Bab 1, keamanan Bab 14, dan disiplin FinOps Bab 15.</p>

  <h4>Kesalahan umum</h4>
  <p>Melakukan big-bang cutover satu malam sekaligus mematikan sistem lokal lama tanpa masa uji paralel sehingga tidak ada jalur kembali saat terjadi selisih angka.</p>

  <p><strong>Sumber:</strong> <a href="https://docs.cloud.google.com/bigquery/docs/partitioned-tables">BigQuery: Partitioned Tables</a>; <a href="https://docs.cloud.google.com/bigquery/docs/clustered-tables">BigQuery: Clustered Tables</a>; <a href="https://docs.snowflake.com/en/user-guide/tables-clustering-micropartitions">Snowflake: Micro-partitions</a>; <a href="https://docs.aws.amazon.com/redshift/latest/dg/c_choosing_dist_sort.html">Redshift: Distribution Styles</a>.</p>

  </details>

</details>
