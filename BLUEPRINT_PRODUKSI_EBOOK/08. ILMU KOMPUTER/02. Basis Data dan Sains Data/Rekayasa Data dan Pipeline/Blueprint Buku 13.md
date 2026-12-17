<h1>ETL: Extract, Transform, Load</h1>

<h2>Daftar Bab Buku 13</h2>

<p><strong>Batas Cakupan:</strong> ETL (extract: API, database, file; transform: cleaning, aggregation, join; load: warehouse; Airflow, dbt); aplikasi (data warehouse, analytics); aplikasi di industri (Tokopedia, Shopee). TIDAK membahas streaming (dibahas di Buku 14)</p>

<details>
<summary><h2>Bab 1: Peta Ekosistem Rekayasa Data Batch: ETL vs ELT, Data Warehouse, dan Batas dengan Streaming</h2></summary>
<p><strong>Catatan:</strong> Bab ini memetakan perbedaan arsitektur ETL tradisional dan ELT modern, peran 34 subsistem ETL Kimball, serta batas tegas terhadap pemrosesan streaming.</p>
  <details>
  <summary><h3>A. Paradigma ETL (Extract-Transform-Load) vs ELT (Extract-Load-Transform)</h3></summary>
  <p><strong>Catatan:</strong> Perbandingan urutan transformasi sebelum atau sesudah pemuatan ke gudang data.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memilih antara ETL dan ELT berdasarkan kapasitas komputasi gudang data serta kepatuhan privasi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>ETL mentransformasi data di server perantara sebelum dimuat ke warehouse; cocok saat target berkapasitas terbatas atau data sensitif (PII) wajib disamarkan sebelum disimpan.</li>
    <li>ELT memuat data mentah dahulu ke cloud data warehouse (BigQuery, Snowflake) lalu mentransformasikannya dengan SQL terkelola seperti dbt.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Total waktu siklus batch: <i>T<sub>siklus</sub></i> = <i>T<sub>extract</sub></i> + <i>T<sub>transform</sub></i> + <i>T<sub>load</sub></i> (pada ETL) atau <i>T<sub>extract</sub></i> + <i>T<sub>load_raw</sub></i> + <i>T<sub>transform_sql</sub></i> (pada ELT).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Evaluasi sensitivitas PII dan biaya komputasi warehouse. 2. Pilih ETL bila penyaringan/masking wajib sebelum data menyentuh cloud. 3. Pilih ELT bila warehouse elastis mendukung transformasi SQL paralel.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pipeline harian 50 GB log transaksi. Pada server Python tunggal (ETL), transformasi memakan 45 menit dan load 10 menit (total 55 menit + waktu extract 12 menit = 67 menit). Dengan ELT, load mentah ke cloud warehouse memakan 8 menit dan transformasi SQL paralel memakan 6 menit (total 26 menit, percepatan 2,58 kali). Latihan: Kapan ETL klasik tetap wajib dipilih dibanding ELT? Jawaban: Saat regulasi melarang data mentah PII (NIK/kartu kredit) masuk ke penyimpanan gudang data sebelum di-masking.</p>
  <h4>Batas Cakupan</h4>
  <p>Membahas perbandingan arsitektur batch ETL vs ELT; pemrosesan real-time streaming dibahas di Buku 14.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi fondasi pemilihan arsitektur di seluruh Bab 2–19.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap ELT selalu lebih murah padahal transformasi SQL berulang tanpa partisi di cloud warehouse dapat melambungkan biaya pemindaian.</p>
  <p><strong>Sumber:</strong> Kimball &amp; Ross (2013), <em>The Data Warehouse Toolkit</em> (ed. 3), Bab 1 &amp; 19 (<a href="https://www.kimballgroup.com/data-warehouse-business-intelligence-resources/kimball-techniques/dimensional-modeling-techniques/">kimballgroup.com</a>)</p>
  </details>
  <details>
  <summary><h3>B. Empat Tahap Utama dan 34 Subsistem ETL Menurut Kimball</h3></summary>
  <p><strong>Catatan:</strong> Kerangka kerja klasik Kimball untuk merancang pipeline gudang data yang andal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memetakan fungsi teknis ekstraksi, pembersihan, pengonforman, dan pengiriman ke dalam empat pilar arsitektur.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Extracting: membaca sumber API, RDBMS, dan berkas datar serta menuliskan ke zona staging.</li>
    <li>Cleaning &amp; Conforming: memperbaiki tipe, duplikat, serta menyamakan dimensi lintas sumber (conformed dimensions).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Arsitektur Kimball membagi pipeline menjadi 34 subsistem: Subsistem 1–3 (Extract), 4–8 (Clean &amp; Conform), 9–21 (Deliver), dan 22–34 (Manage).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Petakan setiap kebutuhan pipeline ke subsistem yang tepat. 2. Pastikan tidak ada logika bisnis yang melompati lapisan pembersihan langsung ke mart eksekutif.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Tim membangun pipeline pesanan tanpa Subsistem 18 (Audit Dimension/Lineage); saat angka omzet kuartalan berbeda Rp120 juta dari laporan keuangan, tim butuh 3 hari melacak asal baris cacat. Menambahkan kolom <code>batch_id</code> dan tabel audit memangkas pelacakan menjadi 5 menit. Latihan: Kelompokkan tugas 'menyamakan kode mata uang IDR/Rp' ke pilar Kimball yang tepat. Jawaban: Cleaning &amp; Conforming.</p>
  <h4>Batas Cakupan</h4>
  <p>Membahas kerangka konseptual 34 subsistem ETL; implementasi per tahap dibahas di Bab 2–17.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan teori gudang data dengan alat modern (Airflow dan dbt) di Bab 12–16.</p>
  <h4>Kesalahan umum</h4>
  <p>Membangun skrip ETL ad-hoc tanpa subsistem pengelolaan error, audit, dan pemulihan.</p>
  <p><strong>Sumber:</strong> Kimball &amp; Ross (2013), <em>The Data Warehouse Toolkit</em> (ed. 3), Bab 1 &amp; 19 (<a href="https://www.kimballgroup.com/data-warehouse-business-intelligence-resources/kimball-techniques/dimensional-modeling-techniques/">kimballgroup.com</a>)</p>
  </details>
  <details>
  <summary><h3>C. Batch Processing vs Stream Processing: Batas Cakupan dan Pola Lambda/Kappa</h3></summary>
  <p><strong>Catatan:</strong> Penentuan batas antara pemrosesan batch terjadwal dan aliran peristiwa kontinu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengidentifikasi batas keterlambatan (latency SLA) yang menentukan kapan pipeline batch cukup dan kapan streaming dibutuhkan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Batch memproses himpunan data berbatas waktu (bounded dataset) pada interval terjadwal (per jam, harian).</li>
    <li>Streaming memproses aliran data tak berbatas (unbounded) dalam hitungan milidetik hingga detik.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika SLA kesegaran data bisnis adalah <i>&tau;</i> = 60 menit dan siklus batch selesai dalam 18 menit (<i>T<sub>siklus</sub></i> &lt; <i>&tau;</i>), arsitektur batch memenuhi SLA dengan kompleksitas operasional jauh lebih rendah.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Ukur kebutuhan latensi bisnis sebenarnya (bukan sekadar keinginan real-time). 2. Gunakan batch terjadwal jika SLA &ge; 15–60 menit.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Tim analitik diminta membuat dasbor omzet harian yang diperbarui tiap pagi pukul 06.00 WIB (SLA = 24 jam). Memakai pipeline batch dbt + Airflow memakan biaya komputasi Rp1,5 juta/bulan, sedangkan klaster streaming 24/7 memakan Rp18 juta/bulan (12 kali lebih mahal tanpa nilai tambah bisnis). Latihan: Mengapa sistem deteksi penipuan kartu kredit di kasir tidak boleh memakai batch harian? Jawaban: Karena transaksi curang harus diblokir dalam &lt; 500 ms sebelum pembayaran disetujui (dibahas di Buku 14).</p>
  <h4>Batas Cakupan</h4>
  <p>Menegaskan batas cakupan batch ETL; arsitektur streaming penuh dibahas di Buku 14.</p>
  <h4>Keterkaitan</h4>
  <p>Mengarahkan pemilihan frekuensi eksekusi Airflow di Bab 14–16.</p>
  <h4>Kesalahan umum</h4>
  <p>Membangun pipeline streaming rumit untuk laporan eksekutif yang hanya dibaca setiap Senin pagi.</p>
  <p><strong>Sumber:</strong> Kleppmann (2017), <em>Designing Data-Intensive Applications</em>, Bab 3 &amp; Bab 9 (Batch Processing)</p>
  </details>
  <details>
  <summary><h3>D. Peran Data Warehouse vs Data Lake vs Lakehouse dalam Pipeline Batch</h3></summary>
  <p><strong>Catatan:</strong> Pemilihan tempat penyimpanan tujuan dan staging dalam ekosistem analitik modern.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membedakan struktur penyimpanan berbasis tabel kolumnar terkelola, penyimpanan objek mentah, dan format tabel terbuka.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Data Warehouse (BigQuery, Snowflake, Redshift): penyimpanan kolumnar terkelola dengan skema ketat dan optimizer SQL.</li>
    <li>Data Lake (S3, GCS): penyimpanan objek murah untuk berkas mentah (Parquet, JSONL, CSV).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kompresi kolumnar Parquet pada Data Lake/Warehouse mengecilkan berkas JSON mentah 100 GB menjadi sekitar 15–20 GB (rasio kompresi 5:1 hingga 6,7:1).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Simpan salinan mentah (immutable raw) di Data Lake/staging. 2. Muat data terstruktur ke tabel kolumnar Warehouse untuk kueri BI berkecepatan tinggi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Perusahaan menyimpan 2 TB log JSON klik bulanan di GCS sebagai arsip mentah (biaya simpan rendah) lalu memuat kolom esensial yang terkompresi Parquet (320 GB) ke BigQuery untuk kueri BI sub-detik. Latihan: Mengapa membuang salinan mentah setelah load ke warehouse berisiko? Jawaban: Jika ditemukan bug pada logika transformasi 3 bulan kemudian, tim tidak bisa melakukan backfill ulang dari sumber historis.</p>
  <h4>Batas Cakupan</h4>
  <p>Membahas peran penyimpanan tujuan batch ETL; administrasi klaster penyimpanan di luar lingkup.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi dasar desain zona staging Bab 5 dan pemuatan Bab 11.</p>
  <h4>Kesalahan umum</h4>
  <p>Menjalankan kueri analitik harian langsung ke ribuan file CSV kecil di object storage tanpa konversi ke Parquet atau warehouse.</p>
  <p><strong>Sumber:</strong> Kleppmann (2017), <em>Designing Data-Intensive Applications</em>, Bab 3 &amp; Bab 9 (Batch Processing)</p>
  </details>
  <details>
  <summary><h3>E. Prinsip Desain Utama Pipeline: Idempotensi, Reproducibility, dan Determinisme</h3></summary>
  <p><strong>Catatan:</strong> Tiga sifat matematis wajib agar pipeline aman dijalankan ulang saat gagal atau backfill.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Merancang tugas ETL agar eksekusi ulang pada partisi waktu yang sama selalu menghasilkan keluaran identik tanpa duplikat.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Idempotensi: menjalankan fungsi <i>f(x)</i> berkali-kali menghasilkan status akhir yang sama seperti menjalankannya satu kali: <i>f(f(x)) = f(x)</i>.</li>
    <li>Determinisme: input historis yang sama selalu menghasilkan output identik (hindari <code>NOW()</code> tak terikat; pakai <code>logical_date</code>).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Sifat idempoten: jika tugas pemuatan tanggal <code>2026-12-16</code> gagal di 80% proses lalu dijalankan ulang, jumlah baris akhir untuk partisi <code>2026-12-16</code> harus tepat sama dengan sekali jalan sukses (mis. 120.450 baris, bukan 216.810 baris).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Gunakan pola <em>Delete-Write</em> per partisi tanggal atau <code>MERGE</code> idempoten saat load. 2. Ganti pemanggilan <code>CURRENT_DATE</code> di dalam skrip dengan parameter tanggal eksekusi dari orkestrator.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Tugas ETL memakai <code>INSERT INTO fakta_penjualan SELECT ... WHERE tgl = CURRENT_DATE - 1</code>. Saat gagal pada 17 Desember dan dijalankan ulang pada 19 Desember, <code>CURRENT_DATE - 1</code> berubah menjadi 18 Desember sehingga tanggal 16 hilang dan tanggal 18 terduplikasi! Mengubahnya menjadi parameter eksplisit <code>WHERE tgl = '{{ ds }}'</code> + <code>DELETE WHERE tgl = '{{ ds }}'</code> menjamin idempotensi 100%. Latihan: Mengapa <code>APPEND</code> murni tanpa kunci unik atau penghapusan partisi melanggar idempotensi? Jawaban: Setiap retry menyisipkan baris yang sama berulang kali.</p>
  <h4>Batas Cakupan</h4>
  <p>Membahas prinsip desain teoretis pipeline batch.</p>
  <h4>Keterkaitan</h4>
  <p>Diterapkan langsung pada dbt incremental (Bab 12) dan Airflow backfill (Bab 15).</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan <code>CURRENT_TIMESTAMP</code> atau <code>APPEND</code> buta di dalam tugas ETL harian.</p>
  <p><strong>Sumber:</strong> Kleppmann (2017), <em>Designing Data-Intensive Applications</em>, Bab 3 &amp; Bab 9 (Batch Processing)</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Ekstraksi dari REST/GraphQL API: Paginasi, Rate Limit, Retry, dan Idempotensi</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas teknik ekstraksi tangguh dari API eksternal dan layanan SaaS dengan menangani paginasi, pembatasan kuota, backoff eksponensial, dan checkpointing.</p>
  <details>
  <summary><h3>A. Pola Paginasi API: Offset-Limit vs Keyset/Cursor-Based Pagination</h3></summary>
  <p><strong>Catatan:</strong> Perbedaan efisiensi dan akurasi penarikan ribuan halaman data dari endpoint API.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memilih <em>cursor-based pagination</em> dibanding <code>offset/limit</code> untuk mencegah duplikasi atau baris terlewat saat data sumber berubah.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li><code>Offset/limit</code> (<code>?page=50&amp;limit=100</code>) lambat di halaman dalam dan rawan menggeser baris jika ada baris baru masuk di halaman awal.</li>
    <li><code>Cursor/keyset</code> (<code>?after_id=98420&amp;limit=100</code>) menandai posisi terakhir secara stabil dan cepat.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk menarik <i>N</i> = 250.000 rekaman dengan ukuran halaman <i>P</i> = 500, jumlah panggilan HTTP adalah &lceil;250.000 / 500&rceil; = 500 permintaan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Prioritaskan cursor/next_page_token bila API menyediakannya. 2. Jika terpaksa memakai offset, kunci rentang waktu (<code>updated_at &lt; T_cutoff</code>) dan lakukan deduplikasi di staging.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Penarikan halaman 1–10 (100 baris/halaman) dengan <code>offset</code> saat 3 pesanan baru masuk di puncak daftar menyebabkan 3 baris terakhir halaman 1 bergeser ke posisi awal halaman 2 dan terekstrak dua kali. Dengan <code>cursor</code> berbasis <code>id &gt; last_id</code>, 0 baris terduplikasi. Latihan: Jika API mengembalikan 12.300 baris dengan batas maksimum 200 baris per halaman, berapa panggilan HTTP yang dibutuhkan? Jawaban: &lceil;12.300 / 200&rceil; = 62 panggilan.</p>
  <h4>Batas Cakupan</h4>
  <p>Membahas teknik paginasi ekstraksi batch dari API; tidak membahas desain REST API server.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan Bab 1A dan menjadi dasar manajemen checkpoint Bab 2E.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan <code>offset/limit</code> pada endpoint yang terus menerima penulisan baru tanpa rentang waktu atau deduplikasi.</p>
  <p><strong>Sumber:</strong> Kleppmann (2017), <em>Designing Data-Intensive Applications</em>, Bab 3 &amp; Bab 9 (Batch Processing)</p>
  </details>
  <details>
  <summary><h3>B. Penanganan Rate Limiting (HTTP 429) dan Token Bucket Throttling</h3></summary>
  <p><strong>Catatan:</strong> Menghormati batas permintaan API mitra agar kunci API tidak diblokir sementara.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menerapkan pembacaan header <code>Retry-After</code> serta pembatasan kecepatan sisi klien (client-side rate limiter).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Status HTTP <code>429 Too Many Requests</code> menandakan kuota terlampaui; header <code>Retry-After</code> memberi tahu detik tunggu wajib.</li>
    <li>Gunakan algoritma <em>Token Bucket</em> di sisi ekstraktor agar laju rata-rata tetap di bawah batas API.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika batas API adalah 120 permintaan/menit (2 req/detik), penarikan 2.400 halaman membutuhkan waktu minimal 2.400 / 2 = 1.200 detik (20 menit) pada kapasitas penuh; menyetel target aman 85% (1,7 req/detik) mencegah lonjakan 429.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pasang pembatas laju di sisi klien di bawah kuota resmi. 2. Jika <code>429</code> tetap diterima, baca header <code>Retry-After</code> dan tidur selama durasi tersebut sebelum mengulang.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Ekstraktor paralel 10 worker tanpa rate limiter langsung memicu <code>429</code> dari API payment gateway dalam 3 detik pertama. Menurunkan menjadi 4 worker dengan Token Bucket 8 req/detik (di bawah batas 10 req/detik) menyelesaikan 4.800 panggilan dalam tepat 10 menit tanpa satu pun error 429. Latihan: Mengapa menaikkan jumlah worker paralel tidak mempercepat ekstraksi jika API membatasi 10 req/detik per API key? Jawaban: Karena total throughput dibatasi oleh kuota kunci API, bukan CPU klien; menambah worker justru memicu lebih banyak error 429.</p>
  <h4>Batas Cakupan</h4>
  <p>Membahas throttling ekstraksi klien terhadap batasan HTTP API.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi Bab 2A dan berpadu dengan retry Bab 2C.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengulang permintaan seketika (tight loop) saat menerima HTTP 429 sehingga akun API terkena ban lebih lama.</p>
  <p><strong>Sumber:</strong> Kleppmann (2017), <em>Designing Data-Intensive Applications</em>, Bab 3 &amp; Bab 9 (Batch Processing)</p>
  </details>
  <details>
  <summary><h3>C. Strategi Retry: Exponential Backoff dengan Full Jitter</h3></summary>
  <p><strong>Catatan:</strong> Pemulihan otomatis dari gangguan jaringan sementara tanpa membanjiri server sumber.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membedakan error sementara (retryable: <code>429, 500, 502, 503, 504</code>) dari error permanen (<code>400, 401, 403, 404</code>) dan menerapkan backoff acak.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Error <code>4xx</code> selain <code>429</code> dan <code>408</code> umumnya cacat permintaan/otentikasi; jangan di-retry membabi buta.</li>
    <li>Exponential backoff menggandakan jeda tiap percobaan: <i>t<sub>k</sub></i> = min(<i>t<sub>max</sub></i>, <i>t<sub>base</sub></i> &times; 2<sup><i>k</i></sup>).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Dengan <i>t<sub>base</sub></i> = 2 detik dan batas <i>t<sub>max</sub></i> = 60 detik, jeda maksimum pada percobaan ke-0, 1, 2, 3 adalah 2 s, 4 s, 8 s, 16 s; dengan full jitter, jeda nyata dipilih acak seragam di rentang [0, <i>t<sub>k</sub></i>].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Klasifikasikan kode status HTTP: retry hanya pada timeout jaringan, 429, dan 5xx. 2. Terapkan maksimum percobaan (mis. 5 kali) dengan exponential backoff + jitter.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Lima puluh tugas Airflow paralel memanggil API yang sempat down 10 detik. Tanpa jitter, ke-50 tugas memukul server serentak pada detik ke-2, ke-4, dan ke-8; dengan full jitter, beban percobaan ulang tersebar merata sehingga server pulih mulus. Latihan: Jika server mengembalikan <code>401 Unauthorized</code> karena token kedaluwarsa, apa tindakan yang tepat sebelum retry? Jawaban: Segarkan token autentikasi (OAuth refresh) sekali sebelum mencoba ulang, atau hentikan jika kredensial memang dicabut.</p>
  <h4>Batas Cakupan</h4>
  <p>Membahas strategi retry ekstraksi API; retry tingkat orkestrator dibahas di Bab 15B.</p>
  <h4>Keterkaitan</h4>
  <p>Menjaga ketahanan ekstraksi dari Bab 2A–B.</p>
  <h4>Kesalahan umum</h4>
  <p>Melakukan retry 10 kali pada error <code>400 Bad Request</code> atau <code>404 Not Found</code> yang pasti gagal lagi.</p>
  <p><strong>Sumber:</strong> Kleppmann (2017), <em>Designing Data-Intensive Applications</em>, Bab 3 &amp; Bab 9 (Batch Processing)</p>
  </details>
  <details>
  <summary><h3>D. Autentikasi Aman (OAuth 2.0, API Key) dan Manajemen Rahasia di Pipeline</h3></summary>
  <p><strong>Catatan:</strong> Pengelolaan kredensial ekstraksi tanpa menaruh rahasia di dalam kode sumber.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengamankan penyegaran token OAuth 2.0 dan menyuntikkan rahasia dari Secret Manager/Connections saat runtime.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Dilarang keras menyimpan API key atau client secret di kode DAG Git.</li>
    <li>Gunakan Airflow Connections/Variables terenkripsi atau Secret Manager cloud (GCP Secret Manager, AWS Secrets Manager).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika ekstraksi API berjalan 90 menit sedangkan Access Token kedaluwarsa tiap 60 menit (3.600 detik), ekstraktor wajib memperbarui token pada menit ke-55 atau saat menerima status <code>401</code> pertama.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Simpan kredensial di Secret Manager. 2. Masking seluruh token dari log stdout. 3. Buat fungsi pembungkus sesi HTTP yang otomatis menyegarkan token OAuth bila sisa masa berlaku &lt; 300 detik.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Skrip penarikan laporan iklan berjalan 75 menit dan gagal pada menit ke-61 dengan <code>401 Token Expired</code>. Setelah menambahkan pemeriksaan sisa waktu token sebelum setiap permintaan halaman, sesi menyegarkan token secara transparan di menit ke-55 dan menyelesaikan 100% halaman. Latihan: Mengapa mencetak header permintaan HTTP lengkap ke log Airflow berbahaya? Jawaban: Karena header <code>Authorization: Bearer ...</code> akan terekam dalam teks biasa di log.</p>
  <h4>Batas Cakupan</h4>
  <p>Membahas keamanan kredensial saat ekstraksi API; keamanan infrastruktur penuh di luar lingkup.</p>
  <h4>Keterkaitan</h4>
  <p>Menunjang keandalan ekstraksi jangka panjang pada Bab 2E.</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis <code>API_KEY = 'sk_live_...'</code> langsung di file Python DAG.</p>
  <p><strong>Sumber:</strong> Apache Software Foundation, <em>Apache Airflow Documentation (stable): DAGs &amp; Operators</em> (<a href="https://airflow.apache.org/docs/apache-airflow/stable/core-concepts/operators.html">airflow.apache.org</a>)</p>
  </details>
  <details>
  <summary><h3>E. Ekstraksi Inkremental API dengan Checkpoint Cursor dan Watermark Waktu</h3></summary>
  <p><strong>Catatan:</strong> Menghindari penarikan ulang seluruh riwayat data dari awal setiap hari.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memanfaatkan parameter filter <code>updated_since</code> dan menyimpan watermark akhir secara atomik hanya setelah halaman sukses mendarat di staging.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Simpan watermark (mis. <code>last_updated_at</code>) di tabel metadata pipeline.</li>
    <li>Terapkan jendela tumpang tindih kecil (lookback 5–15 menit) untuk mengantisipasi jam server API yang sedikit meleset atau transaksi tertunda.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada toko dengan 2 juta pesanan historis dan 15.000 pesanan baru/terubah per hari, ekstraksi inkremental hanya menarik 15.000 / 2.000.000 = 0,75% volume harian (133 kali lebih ringan).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Baca watermark terakhir dari tabel metadata. 2. Kurangi dengan jendela aman (mis. 10 menit). 3. Tarik semua halaman hingga selesai, tulis ke staging, lalu simpan watermark maksimum baru.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Watermark terakhir tercatat <code>2026-12-16 23:00:00Z</code>. Run berikutnya menarik <code>updated_since = 2026-12-16 22:50:00Z</code> (lookback 10 menit) dan memperoleh 1.240 baris. Baris duplikat dari rentang 22:50–23:00 dibersihkan saat merge/deduplikasi di Bab 6D. Latihan: Apa risikonya jika watermark diperbarui per halaman sebelum seluruh halaman selesai? Jawaban: Jika gagal di halaman ke-40 lalu di-retry, watermark sudah maju ke halaman 40 dan berisiko melewatkan data halaman 1–40 bila pengurutan API berubah.</p>
  <h4>Batas Cakupan</h4>
  <p>Membahas ekstraksi inkremental API berbasis watermark; ekstraksi DB dibahas di Bab 3.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan prinsip idempotensi Bab 1E dengan deduplikasi Bab 6D.</p>
  <h4>Kesalahan umum</h4>
  <p>Memperbarui watermark memakai waktu klien (<code>now()</code> lokal) alih-alih nilai maksimum <code>updated_at</code> dari data yang benar-benar diterima.</p>
  <p><strong>Sumber:</strong> Kimball &amp; Caserta (2004), <em>Data Warehouse ETL Toolkit</em> (<a href="https://people.wou.edu/~chenz/ORACLE/Data%20Warehouse%20ETL%20Toolkit1.pdf">PDF</a>)</p>
  </details>
  <details>
  <summary><h3>F. Meratakan (Flattening) JSON Bersarang dan Ekstraksi GraphQL Batch</h3></summary>
  <p><strong>Catatan:</strong> Menangani struktur data hierarkis dari API modern sebelum masuk ke tabel relasional.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memutuskan kapan meratakan array/objek JSON di tahap ekstraksi vs menyimpannya sebagai kolom semi-terstruktur di staging.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>API REST/GraphQL sering mengembalikan array bersarang (mis. <code>order.items[]</code> di dalam objek <code>order</code>).</li>
    <li>Prinsip ELT: simpan payload JSON mentah per baris di staging agar tidak ada informasi hilang, lalu lakukan unnest/flatten di warehouse SQL.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Satu pesanan dengan 4 item yang diratakan langsung saat extract menduplikasi header pesanan 4 kali; menyimpannya sebagai 1 baris JSON mentah lalu melakukan <code>UNNEST</code> di transformasi memisahkan tabel <code>orders</code> dan <code>order_items</code> secara bersih.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Simpan respons API mentah ke JSONL terkompresi di staging. 2. Gunakan GraphQL hanya untuk field yang dibutuhkan mart. 3. Lakukan unnest array ke tabel anak terpisah di lapisan transformasi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Respons REST 10.000 pesanan berukuran 45 MB jika berisi 35 field; memakai GraphQL untuk memilih hanya 12 field yang dibutuhkan memangkas payload menjadi 14 MB (hemat 68,9%). Latihan: Mengapa menyimpan JSON mentah di Bronze lebih aman daripada membuang field yang belum dipakai saat ini? Jawaban: Karena kebutuhan analitik masa depan bisa memerlukan field tersebut tanpa harus menarik ulang seluruh riwayat API.</p>
  <h4>Batas Cakupan</h4>
  <p>Membahas penanganan struktur JSON/GraphQL di tahap extract.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan hasil extract API ke zona staging Bab 5 dan pembersihan Bab 6.</p>
  <h4>Kesalahan umum</h4>
  <p>Melakukan flatten multi-level array yang menghasilkan produk Cartesian saat satu pesanan memiliki dua array anak berbeda (mis. <code>items[]</code> dan <code>payments[]</code>).</p>
  <p><strong>Sumber:</strong> Kleppmann (2017), <em>Designing Data-Intensive Applications</em>, Bab 3 &amp; Bab 9 (Batch Processing)</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Ekstraksi dari Basis Data Relasional: Snapshot Penuh, Watermark Inkremental, dan Pengenalan CDC Batch</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas teknik penarikan data dari RDBMS operasional secara aman tanpa membebani produksi, perbandingan snapshot vs watermark vs CDC, serta penanganan penghapusan baris (hard delete).</p>
  <details>
  <summary><h3>A. Full Snapshot Extraction: Kapan Layak dan Manajemen Pembacaan Konsisten</h3></summary>
  <p><strong>Catatan:</strong> Penarikan seluruh isi tabel sumber pada tiap siklus batch.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menentukan batas ukuran tabel yang masih efisien ditarik penuh serta teknik pembacaan snapshot konsisten.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Cocok untuk tabel dimensi kecil-menengah (mis. tabel produk, cabang, kategori di bawah beberapa juta baris).</li>
    <li>Keunggulan: otomatis menangkap <code>INSERT</code>, <code>UPDATE</code>, dan <code>DELETE</code> fisik sekaligus.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika tabel berisikan 500.000 baris berukuran 120 MB dapat diekspor lewat jaringan 100 MB/s dalam ~2 detik, full snapshot jauh lebih sederhana dan bebas bug inkremental.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Bungkus kueri ekspor dalam transaksi baca-saja konsisten. 2. Gunakan koneksi berorientasi cursor/streaming (mis. <code>COPY ... TO STDOUT</code>) agar memori ekstraktor tidak meledak.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Tabel referensi <code>produk</code> (180.000 baris, 45 MB) ditarik penuh tiap malam dengan <code>COPY (SELECT * FROM produk) TO STDOUT WITH (FORMAT csv, HEADER)</code> dalam 1,4 detik. Latihan: Apa bahaya mengekspor tabel besar tanpa <code>REPEATABLE READ</code> bila ekspor dipecah beberapa kueri rentang ID? Jawaban: Baris yang berpindah atau diperbarui di tengah ekspor dapat terlewat atau terbaca ganda.</p>
  <h4>Batas Cakupan</h4>
  <p>Membahas full snapshot dari RDBMS; pemuatan di warehouse dibahas di Bab 11.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi dasar perbandingan dengan metode inkremental di Bab 3B–C.</p>
  <h4>Kesalahan umum</h4>
  <p>Menjalankan full snapshot harian pada tabel transaksi berukuran 500 GB yang memakan berjam-jam waktu baca dan jaringan.</p>
  <p><strong>Sumber:</strong> Kimball &amp; Caserta (2004), <em>Data Warehouse ETL Toolkit</em> (<a href="https://people.wou.edu/~chenz/ORACLE/Data%20Warehouse%20ETL%20Toolkit1.pdf">PDF</a>)</p>
  </details>
  <details>
  <summary><h3>B. Ekstraksi Inkremental Berbasis Watermark (Kolom updated_at atau ID Monoton)</h3></summary>
  <p><strong>Catatan:</strong> Menarik hanya baris baru atau berubah sejak penarikan terakhir.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengimplementasikan filter watermark berindeks dan mengenali celah transaksi yang belum commit serta penghapusan fisik.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Syarat wajib: kolom <code>updated_at</code> wajib selalu diperbarui (mis. lewat trigger/aplikasi) dan memiliki indeks B-Tree agar kueri tidak melakukan Sequential Scan.</li>
    <li>Celah <em>in-flight transaction</em>: transaksi dengan <code>updated_at = 09:59:58</code> yang baru <code>COMMIT</code> pukul <code>10:00:05</code> bisa terlewat oleh watermark <code>10:00:00</code>.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada tabel <code>pesanan</code> berisi 100 juta baris (50 GB) dengan 200.000 baris berubah per hari, ekstraksi watermark hanya memindai 0,2% baris (200.000 / 100.000.000) bila kolom <code>updated_at</code> terindeks.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pastikan kolom watermark terindeks di read replica. 2. Gunakan batas atas <code>now() - lookback</code> atau tumpang tindih batas bawah. 3. Lakukan deduplikasi/merge di target.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Transaksi DB dimulai pukul 09:59:55 (mengisi <code>updated_at = 09:59:55</code>) dan commit pukul 10:00:04. Ekstraktor yang berjalan pukul 10:00:00 dengan filter <code>&gt; 09:00:00 AND &lt;= 10:00:00</code> melewatkannya! Dengan memberi jeda batas atas <code>&lt;= now() - 5 menit</code> (yaitu s.d. 09:55:00), transaksi lambat sempat commit sebelum ditarik pada siklus berikutnya. Latihan: Mengapa ekstraksi berbasis <code>updated_at</code> tidak bisa mendeteksi perintah <code>DELETE FROM pesanan WHERE id = 500</code>? Jawaban: Karena baris yang dihapus fisik sudah hilang dari tabel sumber sehingga tidak punya stempel waktu untuk dibaca.</p>
  <h4>Batas Cakupan</h4>
  <p>Membahas ekstraksi inkremental berbasis kueri SQL pada RDBMS.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan strategi watermark ke CDC di Bab 3C dan soft-delete.</p>
  <h4>Kesalahan umum</h4>
  <p>Memfilter <code>WHERE updated_at &gt;= ...</code> pada tabel puluhan juta baris yang kolom <code>updated_at</code>-nya tidak diindeks.</p>
  <p><strong>Sumber:</strong> Kimball &amp; Caserta (2004), <em>Data Warehouse ETL Toolkit</em> (<a href="https://people.wou.edu/~chenz/ORACLE/Data%20Warehouse%20ETL%20Toolkit1.pdf">PDF</a>)</p>
  </details>
  <details>
  <summary><h3>C. Pengenalan Change Data Capture (CDC) Mode Batch dari Log Transaksi</h3></summary>
  <p><strong>Catatan:</strong> Menangkap INSERT, UPDATE, dan DELETE langsung dari Write-Ahead Log (WAL/Binlog) tanpa membebani tabel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memahami perbedaan CDC berbasis log dibanding kueri watermark serta cara mengonsumsi log CDC dalam batch terjadwal.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>CDC membaca catatan transaksi (WAL PostgreSQL, Binlog MySQL) sehingga menangkap operasi <code>DELETE</code> maupun banyak perubahan beruntun pada baris sama.</li>
    <li>Berbeda dengan pemrosesan streaming, file CDC (mis. mendarat di S3/GCS sebagai file Parquet/Avro per 15 menit) dapat diproses secara batch terjadwal.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika satu baris diperbarui 3 kali sebelum siklus batch berjalan, kueri watermark hanya melihat kondisi ke-3, sedangkan CDC merekam ketiganya secara berurutan sehingga riwayat mutasi lengkap dapat direkonstruksi atau diringkas per kunci.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Aktifkan replikasi logis di sumber (mis. Debezium menulis ke penyimpanan objek). 2. Pada batch ETL, baca seluruh event sejak LSN terakhir dan ambil status terakhir per primary key berdasarkan <code>(ts_ms, lsn)</code> tertinggi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Baris <code>id=42</code> mengalami <code>INSERT</code> (lsn 100), <code>UPDATE harga=9000</code> (lsn 105), lalu <code>DELETE</code> (lsn 112). Batch job yang memproses log CDC mengurutkan per <code>id=42</code>, mendapati operasi terakhir <code>op='d'</code> pada lsn 112, dan menandai/menghapus baris tersebut di warehouse. Latihan: Apa keunggulan utama CDC log-based terhadap kueri <code>SELECT ... WHERE updated_at &gt; ...</code> pada database produksi sibuk? Jawaban: CDC membaca log sekuensial tanpa menjalankan kueri scan terhadap tabel produksi serta menangkap event <code>DELETE</code>.</p>
  <h4>Batas Cakupan</h4>
  <p>Membahas konsep CDC dalam konteks pemrosesan batch terjadwal; arsitektur streaming real-time CDC/Kafka dibahas di Buku 14.</p>
  <h4>Keterkaitan</h4>
  <p>Menjawab keterbatasan deteksi <code>DELETE</code> pada Bab 3B.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai trigger di database OLTP produksi untuk mencatat tabel bayangan CDC saat beban tulis ribuan TPS (menambah beban transaksi primer).</p>
  <p><strong>Sumber:</strong> Kleppmann (2017), <em>Designing Data-Intensive Applications</em>, Bab 3 &amp; Bab 9 (Batch Processing)</p>
  </details>
  <details>
  <summary><h3>D. Strategi Menangani Penghapusan Data (Hard Delete vs Soft Delete) di Sumber</h3></summary>
  <p><strong>Catatan:</strong> Menjaga sinkronisasi baris terhapus antara sistem operasional dan data warehouse.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membandingkan empat teknik sinkronisasi penghapusan: soft-delete flag, tabel arsip penghapusan, penarikan kunci penuh, dan CDC.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Soft delete (<code>deleted_at</code>): terdeteksi mudah oleh watermark <code>updated_at</code>.</li>
    <li>Hard delete tanpa CDC: tarik daftar <code>SELECT id FROM tabel_sumber</code> secara berkala (jauh lebih ringan dari seluruh kolom) lalu bandingkan dengan tabel target untuk menandai baris yang hilang.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk tabel 5 juta baris dengan lebar rata-rata 800 byte (4 GB), menarik seluruh kolom memakan 4 GB, sedangkan menarik hanya kolom <code>id</code> 8 byte untuk rekonsiliasi penghapusan hanya memakan 5 juta &times; 8 byte = 40 MB (1% dari ukuran penuh).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Minta tim backend memakai <code>deleted_at</code> untuk entitas bisnis utama. 2. Jika hard delete terjadi dan CDC belum tersedia, jalankan tugas rekonsiliasi kunci harian/mingguan. 3. Terapkan soft-delete di warehouse daripada menghapus fakta keuangan lama.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sistem lama menghapus keras baris <code>kupon_terpakai</code>. Pipeline harian menarik 2 juta ID aktif (16 MB) ke tabel sementara warehouse lalu menjalankan <code>LEFT JOIN</code> untuk menandai 340 baris yang sudah lenyap di sumber sebagai <code>is_deleted_in_source = true</code>. Latihan: Mengapa warehouse analitik sering menandai baris terhapus dengan flag daripada melakukan <code>DELETE</code> fisik pada tabel fakta? Jawaban: Agar angka historis bulan lalu tetap dapat diaudit dan direkonsiliasi dengan laporan keuangan sebelumnya.</p>
  <h4>Batas Cakupan</h4>
  <p>Membahas sinkronisasi penghapusan data sumber ke warehouse.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi Bab 3B–C dan berhubungan dengan SCD Tipe 2 di Bab 10.</p>
  <h4>Kesalahan umum</h4>
  <p>Tidak pernah merekonsiliasi penghapusan pada tabel sumber sehingga dasbor analitik terus menghitung pesanan atau pengguna yang sudah dihapus.</p>
  <p><strong>Sumber:</strong> Kimball &amp; Caserta (2004), <em>Data Warehouse ETL Toolkit</em> (<a href="https://people.wou.edu/~chenz/ORACLE/Data%20Warehouse%20ETL%20Toolkit1.pdf">PDF</a>)</p>
  </details>
  <details>
  <summary><h3>E. Ekstraksi Paralel Berbasis Partisi Kunci (JDBC/ODBC Chunking)</h3></summary>
  <p><strong>Catatan:</strong> Mempercepat penarikan tabel RDBMS puluhan juta baris menggunakan banyak koneksi terukur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memecah pembacaan tabel besar menjadi potongan rentang kunci primer (chunk) tanpa memicu full table scan berulang.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Membagi rentang <code>[min_id, max_id]</code> menjadi <i>K</i> potongan: mis. <code>WHERE id &gt;= start AND id &lt; end</code>.</li>
    <li>Jika ID tidak seragam (punya celah besar), gunakan partisi berbasis kuantil atau <code>ntile</code> agar beban tiap worker seimbang.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Tabel 20 juta baris dibagi menjadi <i>K</i> = 8 chunk paralel (masing-masing 2,5 juta baris). Jika 1 koneksi membaca 50.000 baris/detik (400 detik serial), 8 worker yang terbatasi I/O dapat menyelesaikannya dalam ~75 detik (percepatan 5,3 kali).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Ambil <code>MIN(id), MAX(id)</code> sekali di awal. 2. Bagi menjadi rentang berukuran tetap atau kuantil merata. 3. Jalankan worker paralel terbatas dengan koneksi ke read replica.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Ekstraksi awal 16 juta baris <code>transaksi</code> memakai 1 thread memakan 52 menit. Dengan memecah menjadi 16 chunk masing-masing 1 juta ID dan mengeksekusi maksimal 4 worker serentak (<code>pool_size = 4</code>), ekstraksi selesai dalam 15 menit tanpa membuat CPU replika jenuh. Latihan: Mengapa membagi rentang berdasarkan <code>(max_id - min_id) / K</code> gagal jika 90% baris lama di rentang awal sudah dihapus? Jawaban: Karena 9 chunk pertama hampir kosong sedangkan chunk terakhir menanggung hampir seluruh data (data skew).</p>
  <h4>Batas Cakupan</h4>
  <p>Membahas paralelisme pembacaan JDBC/ODBC pada ekstraksi RDBMS batch.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan teknik chunking dengan pemuatan paralel di Bab 11A.</p>
  <h4>Kesalahan umum</h4>
  <p>Membuka 64 koneksi ekstraksi paralel sekaligus ke database sumber sehingga membuat seluruh aplikasi operasional kehabisan koneksi.</p>
  <p><strong>Sumber:</strong> Kimball &amp; Caserta (2004), <em>Data Warehouse ETL Toolkit</em> (<a href="https://people.wou.edu/~chenz/ORACLE/Data%20Warehouse%20ETL%20Toolkit1.pdf">PDF</a>)</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Ekstraksi dari Berkas Datar dan Objek Penyimpanan: CSV, JSONL, Parquet, Avro, dan Kompresi</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas pemilihan dan pembacaan berbagai format berkas datar dan biner di object storage, penentuan ukuran berkas optimal, serta penanganan berkas cacat.</p>
  <details>
  <summary><h3>A. Format Berkas Berbasis Baris vs Kolumnar: CSV, JSONL, Parquet, dan ORC</h3></summary>
  <p><strong>Catatan:</strong> Perbandingan struktur penyimpanan fisik, dukungan tipe data, dan efisiensi pemindaian.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memilih format berkas yang tepat untuk pertukaran mitra (CSV/JSONL) vs penyimpanan analitik internal (Parquet/ORC).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>CSV &amp; JSONL (row-oriented teks): mudah dibaca manusia dan didukung luas, tetapi lambat di-parse, boros ruang, dan rawan ambiguitas tipe data (CSV).</li>
    <li>Parquet &amp; ORC (columnar biner): menyimpan metadata skema, mendukung <em>column pruning</em> (hanya baca kolom yang dipakai) dan <em>predicate pushdown</em> (lewatkan row group berdasar min/max).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika tabel Parquet memiliki 40 kolom (100 GB) dan kueri hanya membaca 3 kolom (7,5% kolom), <em>column pruning</em> membaca sekitar 7,5 GB data saja (mengurangi I/O 92,5%).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Terima berkas mitra dalam format CSV/JSONL bila itu standar mereka, lalu segera konversi ke Parquet di staging/Silver. 2. Gunakan Parquet dengan tipe skema eksplisit untuk antar-tahap pipeline.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Membaca 3 kolom agregasi dari dataset 60 GB CSV memaksa parser memindai seluruh 60 GB teks dan memisahkan koma tiap baris (180 detik). Setelah dikonversi ke Parquet (11 GB), kueri serupa hanya membaca 3 kolom terkait (~900 MB) dan selesai dalam 4,5 detik (40 kali lebih cepat). Latihan: Mengapa CSV tidak disarankan untuk data teks bebas yang mengandung koma, tanda kutip, dan baris baru? Jawaban: Karena kesalahan escaping delimiter satu baris saja menggeser seluruh kolom di bawahnya.</p>
  <h4>Batas Cakupan</h4>
  <p>Membahas karakteristik format berkas pada pipeline batch.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi dasar penataan zona staging di Bab 5 dan bulk load di Bab 11.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpan data antara bervolume ratusan gigabyte dalam format CSV tidak terkompresi.</p>
  <p><strong>Sumber:</strong> Kleppmann (2017), <em>Designing Data-Intensive Applications</em>, Bab 3 &amp; Bab 9 (Batch Processing)</p>
  </details>
  <details>
  <summary><h3>B. Kompresi Berkas dalam Pipeline: Gzip, Snappy, Zstd, dan Sifat Splittable</h3></summary>
  <p><strong>Catatan:</strong> Menyeimbangkan rasio kompresi, kecepatan CPU, dan kemampuan pemrosesan paralel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memilih codec kompresi sesuai tahap pipeline: Gzip/Zstd untuk arsip hemat ruang vs Snappy/Zstd untuk pemrosesan cepat.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Gzip: rasio kompresi tinggi, tetapi lambat didekompresi dan <strong>tidak splittable</strong> (satu file Gzip 10 GB hanya bisa dibaca oleh 1 core CPU).</li>
    <li>Snappy &amp; LZ4: kompresi/dekompresi sangat cepat (ratusan MB/s), baku pada row group Parquet (menjadikannya splittable di tingkat row group).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Satu berkas CSV.gz berukuran 8 GB yang tidak dapat dipecah diproses oleh 1 worker selama 120 detik; memecahnya menjadi 32 berkas Parquet terkompresi Snappy (masing-masing ~50 MB) memungkinkan 8 worker memprosesnya dalam ~8 detik.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Untuk file teks tunggal > 256 MB, pecah menjadi beberapa bagian atau konversi ke Parquet (Snappy/Zstd). 2. Gunakan Zstd untuk arsip jangka panjang di Data Lake.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pipeline mengekspor 1 file <code>dump.csv.gz</code> 12 GB untuk dimuat ke Spark/BigQuery; satu node memakan waktu 18 menit membaca serial. Mengubah ekspor menjadi 24 berkas Parquet-Zstd (~100 MB/file) membuat loader paralel menyelesaikannya dalam 1,5 menit. Latihan: Mengapa Parquet tetap bisa diproses paralel meski memakai kompresi di dalamnya? Jawaban: Karena Parquet mengompresi secara independen per <em>page/row group</em>, bukan seluruh file sebagai satu aliran terikat.</p>
  <h4>Batas Cakupan</h4>
  <p>Membahas pemilihan kompresi berkas untuk ekstraksi dan staging batch.</p>
  <h4>Keterkaitan</h4>
  <p>Berkaitan dengan masalah small files di Bab 4C.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengunggah satu file JSON.gz raksasa 20 GB ke object storage dan berharap worker paralel dapat membaginya otomatis.</p>
  <p><strong>Sumber:</strong> Kleppmann (2017), <em>Designing Data-Intensive Applications</em>, Bab 3 &amp; Bab 9 (Batch Processing)</p>
  </details>
  <details>
  <summary><h3>C. Masalah Small Files vs File Raksasa: Penentuan Ukuran Berkas Optimal</h3></summary>
  <p><strong>Catatan:</strong> Dampak jumlah berkas terhadap overhead metadata, listing object storage, dan pembagian kerja.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menargetkan ukuran berkas optimal (128 MB–512 MB dalam Parquet) melalui pemadatan (compaction) berkala.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Terlalu banyak berkas kecil (mis. 100.000 file @ 50 KB) menyebabkan waktu listing S3/GCS, pembukaan koneksi HTTP, dan pembacaan header Parquet lebih lama daripada membaca datanya sendiri.</li>
    <li>Terlalu sedikit berkas raksasa (> 5 GB) membatasi paralelisme worker.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Membaca 5 GB data yang terpecah menjadi 100.000 berkas @ 50 KB dengan overhead buka-tutup object storage 30 ms/file (secara paralel 20 thread) memakan 100.000 / 20 &times; 0,03 s = 150 detik murni untuk overhead API, dibanding 20 file @ 250 MB yang hanya butuh 0,03 detik overhead.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Gabungkan berkas kecil hasil ekstraksi mikro-batch ke dalam berkas terkompresi 128–512 MB sebelum dimuat atau dianalisis lanjut. 2. Gunakan parameter ukuran partisi/maksimal baris per file saat menulis Parquet.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pipeline menumpuk 28.800 file kecil per hari (setiap 3 detik 1 file). Pekerjaan pemadatan malam (compaction job) menggabungkan seluruh file per partisi jam menjadi 24 file Parquet @ ~200 MB, mempercepat kueri analitik pagi dari 9 menit menjadi 14 detik. Latihan: Jika ada 2,4 GB data Parquet harian untuk partisi tanggal tertentu, berapa jumlah file target yang ideal? Jawaban: Sekitar 5 hingga 19 berkas (masing-masing ~128–500 MB).</p>
  <h4>Batas Cakupan</h4>
  <p>Membahas manajemen ukuran berkas pada tahap ekstraksi dan staging.</p>
  <h4>Keterkaitan</h4>
  <p>Menunjang efisiensi zona staging Bab 5 dan perintah <code>COPY</code> Bab 11.</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis satu file Parquet terpisah untuk setiap respons API berisi 100 baris sehingga menumpuk jutaan file kecil di bucket.</p>
  <p><strong>Sumber:</strong> Kleppmann (2017), <em>Designing Data-Intensive Applications</em>, Bab 3 &amp; Bab 9 (Batch Processing)</p>
  </details>
  <details>
  <summary><h3>D. Menangani Berkas Cacat (Malformed Rows), Skema Fleksibel, dan Dead-Letter Queue (DLQ)</h3></summary>
  <p><strong>Catatan:</strong> Menjaga pipeline tidak berhenti total hanya karena 1 dari 1 juta baris berformat rusak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menerapkan mode parser terkelola (<code>PERMISSIVE</code> + kolom korup atau DLQ) agar baris cacat terisolasi untuk investigasi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Tiga mode parser berkas: <code>FAILFAST</code> (berhenti di error pertama), <code>DROPMALFORMED</code> (buang diam-diam—berbahaya!), dan <code>PERMISSIVE</code> (alihkan baris rusak ke kolom/berkas karantina).</li>
    <li>Selalu tetapkan ambang toleransi cacat (mis. jika baris rusak > 1%, gagalkan job dan kirim alert karena kemungkinan skema file berubah total).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika berkas harian 1.000.000 baris memiliki 42 baris rusak (0,0042%) di bawah ambang toleransi 0,5%, pipeline tetap memuat 999.958 baris valid dan mengarahkan 42 baris ke tabel/bucket karantina DLQ.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Jangan pernah memakai <code>DROPMALFORMED</code> tanpa pencatatan. 2. Gunakan mode karantina/DLQ dengan batas rasio kegagalan maksimal (mis. 0,5–1%). 3. Audit isi DLQ secara berkala.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Berkas CSV mitra berisi 500.000 baris memiliki 12 baris dengan tanggal cacat <code>'2026-02-30'</code>. Loader mengarahkan 12 baris (0,0024%) ke tabel <code>dlq_mitra_penjualan</code> dengan pesan error <code>invalid date</code> dan memuat 499.988 baris valid tanpa menunda laporan pagi. Latihan: Kapan pipeline wajib langsung berhenti (fail-fast) meski memakai DLQ? Jawaban: Ketika persentase baris masuk DLQ melampaui ambang batas (mis. 50% baris gagal karena urutan kolom CSV bergeser).</p>
  <h4>Batas Cakupan</h4>
  <p>Membahas isolasi baris cacat pada pembacaan berkas batch.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan ekstraksi berkas dengan aturan pembersihan di Bab 6.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai opsi <code>ignore_errors = true</code> yang membuang ribuan baris rusak secara diam-diam tanpa jejak.</p>
  <p><strong>Sumber:</strong> Kimball &amp; Caserta (2004), <em>Data Warehouse ETL Toolkit</em> (<a href="https://people.wou.edu/~chenz/ORACLE/Data%20Warehouse%20ETL%20Toolkit1.pdf">PDF</a>)</p>
  </details>
  <details>
  <summary><h3>E. Pola File Watcher, Manifest File, dan Pengenalan Berkas yang Sudah Diproses</h3></summary>
  <p><strong>Catatan:</strong> Mencegah pembacaan berkas setengah terunggah atau pemrosesan berkas yang sama dua kali.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menggunakan berkas penanda (<code>_SUCCESS</code> / manifest) serta catatan daftar berkas terproses untuk menjamin ekstraksi atomik.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Membaca berkas CSV/Parquet saat proses unggah FTP/S3 belum selesai menyebabkan data terpotong tanpa error.</li>
    <li>Pola aman: produsen mengunggah seluruh berkas data lebih dulu, lalu mengunggah berkas manifest berisi daftar berkas dan checksum/jumlah baris (atau file penanda <code>_SUCCESS</code>).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika proses unggah berkas 2 GB memakan waktu 120 detik dan watcher membaca pada detik ke-45, hanya ~37,5% data yang terbaca; menunggu berkas manifest memastikan 100% bagian sudah utuh di penyimpanan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Konfigurasikan sensor/watcher untuk memantau kemunculan berkas manifest atau <code>_SUCCESS</code>. 2. Cocokkan jumlah berkas dan checksum dengan isi manifest. 3. Catat checksum ke <code>file_ingestion_log</code> setelah sukses load.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Mitra mengunggah 4 file transaksi harian plus <code>manifest_20261216.json</code> yang mencantumkan 4 nama file dan total 85.400 baris. Sensor Airflow menunggu <code>manifest_20261216.json</code>, memverifikasi keempat file lengkap, memprosesnya, dan mencatat status <code>DONE</code> di tabel log. Latihan: Bagaimana sistem mencegah file <code>trx_20261216.csv</code> diproses ulang jika pengirim mengunggah ulang nama file yang sama dengan perbaikan? Jawaban: Bandingkan <code>ETag</code> atau hash SHA-256; jika hash berbeda dan partisi mendukung overwrite idempoten, proses ulang partisi tersebut; jika hash identik, lewati.</p>
  <h4>Batas Cakupan</h4>
  <p>Membahas sinkronisasi penyerapan berkas batch.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan ekstraksi berkas ke Sensor Airflow di Bab 14C.</p>
  <h4>Kesalahan umum</h4>
  <p>Langsung membaca file yang muncul di direktori SFTP/S3 tanpa menunggu penanda selesai unggah atau memeriksa ukuran stabil.</p>
  <p><strong>Sumber:</strong> Kimball &amp; Caserta (2004), <em>Data Warehouse ETL Toolkit</em> (<a href="https://people.wou.edu/~chenz/ORACLE/Data%20Warehouse%20ETL%20Toolkit1.pdf">PDF</a>)</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Zona Staging (Bronze Layer), Partisi Waktu, dan Pola Data Lakehouse Awal</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas arsitektur Medallion (Bronze, Silver, Gold), perancangan zona staging yang immutable, serta strategi partisi fisik untuk efisiensi kueri dan pemrosesan ulang.</p>
  <details>
  <summary><h3>A. Arsitektur Medallion (Bronze, Silver, Gold) dan Peran Zona Staging</h3></summary>
  <p><strong>Catatan:</strong> Pemisahan lapisan data berdasarkan tingkat kematangan dan kesiapan konsumsi bisnis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Merancang lapisan Bronze (mentah terarsip), Silver (bersih &amp; terkonformasi), dan Gold (mart dimensi/fakta siap BI).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Bronze (Staging/Raw): salinan persis sumber ditambah metadata penyerapan (<code>ingested_at</code>, <code>source_file</code>, <code>batch_id</code>), bersifat append-only/immutable.</li>
    <li>Silver (Cleaned/Conformed): deduplikasi, casting tipe data, standardisasi kode, dan integrasi antar-sumber.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pemisahan 3 lapis mencegah perubahan aturan bisnis di lapisan Gold memaksa tim menarik ulang data dari API sumber karena lapisan Bronze tetap menyimpan salinan mentah historis.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Jangan lakukan agregasi atau pemfilteran baris bisnis di lapisan Bronze. 2. Gunakan Silver sebagai satu sumber kebenaran terbersih yang dipakai ulang banyak mart Gold.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Tim keuangan mengubah definisi 'omzet bersih' agar tidak menghitung biaya pengiriman. Karena lapisan Bronze dan Silver menyimpan nilai bruto dan ongkir terpisah, tim cukup memperbarui 1 model SQL di Gold dan menjalankan backfill tanpa menyentuh sistem OLTP. Latihan: Di lapisan mana seharusnya penghapusan baris duplikat akibat retry API dilakukan? Jawaban: Di lapisan Silver (atau saat memindahkan dari Bronze ke Silver), bukan di Bronze agar jejak mentah tetap lengkap.</p>
  <h4>Batas Cakupan</h4>
  <p>Membahas arsitektur berlapis Bronze-Silver-Gold pada pipeline batch.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi peta jalan untuk Bab 6–13 (Silver &amp; Gold).</p>
  <h4>Kesalahan umum</h4>
  <p>Mencampuradukkan data mentah yang belum dibersihkan dengan tabel laporan eksekutif di skema yang sama.</p>
  <p><strong>Sumber:</strong> dbt Labs, <em>dbt Developer Hub: Materializations &amp; Incremental Models</em> (<a href="https://docs.getdbt.com/docs/build/materializations">docs.getdbt.com</a>)</p>
  </details>
  <details>
  <summary><h3>B. Metadata Penyerapan Wajib pada Setiap Baris Staging</h3></summary>
  <p><strong>Catatan:</strong> Kolom pelacakan teknis untuk audit, debugging, dan deduplikasi di hilir.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyertakan kolom audit teknis standar pada setiap tabel Bronze/staging.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li><code>_ingested_at</code> (UTC timestamp kapan baris masuk ke staging).</li>
    <li><code>_source_system</code> dan <code>_source_object</code> (asal API/tabel/berkas).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Menambahkan 4 kolom metadata (~64 byte/baris sebelum kompresi) pada 10 juta baris menambah kapasitas mentah ~640 MB (~90 MB terkompresi), namun memangkas waktu investigasi insiden dari berjam-jam menjadi hitungan detik.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Gunakan prefiks konsisten (mis. <code>_meta_</code> atau <code>_</code>) agar kolom teknis mudah dibedakan dari kolom bisnis. 2. Isi kolom metadata otomatis oleh skrip ekstraktor.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Ditemukan 500 baris berharga negatif di tabel Silver. Dengan mengkueri <code>_batch_id</code> dan <code>_source_object</code> dari baris bermasalah, insinyur langsung mengetahui baris tersebut berasal dari berkas <code>promo_mitra_16des.csv</code> pada run Airflow pukul 02.00 WIB. Latihan: Bagaimana <code>_record_hash</code> mempercepat deteksi perubahan pada tabel sumber tanpa kolom <code>updated_at</code>? Jawaban: Dengan membandingkan hash seluruh kolom bisnis antara snapshot hari ini dan kemarin; hanya baris dengan hash berbeda yang diproses ulang.</p>
  <h4>Batas Cakupan</h4>
  <p>Membahas desain kolom metadata teknis pada zona staging.</p>
  <h4>Keterkaitan</h4>
  <p>Mendukung observabilitas Bab 16 dan deduplikasi Bab 6D.</p>
  <h4>Kesalahan umum</h4>
  <p>Memuat data ke staging tanpa menyertakan stempel waktu penyerapan dan ID batch sehingga mustahil melacak asal baris saat terjadi anomali.</p>
  <p><strong>Sumber:</strong> Kimball &amp; Ross (2013), <em>The Data Warehouse Toolkit</em> (ed. 3), Bab 1 &amp; 19 (<a href="https://www.kimballgroup.com/data-warehouse-business-intelligence-resources/kimball-techniques/dimensional-modeling-techniques/">kimballgroup.com</a>)</p>
  </details>
  <details>
  <summary><h3>C. Strategi Partisi Fisik di Staging dan Warehouse (Tanggal Ingesti vs Tanggal Event)</h3></summary>
  <p><strong>Catatan:</strong> Memilih kolom partisi yang meminimalkan pemindaian penuh dan menghindari masalah partisi kosong/terlalu kecil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membedakan partisi berdasarkan <code>ingested_date</code> vs <code>event_date</code> serta dampak data terlambat (late-arriving data).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Partisi di Bronze/Staging sering memakai <code>ingested_date</code> agar setiap batch harian menulis ke partisi tunggal yang terisolasi.</li>
    <li>Partisi di Silver/Gold lebih baik memakai <code>event_date</code> (tanggal transaksi bisnis) karena kueri BI selalu memfilter rentang tanggal transaksi.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Tabel berumur 5 tahun (1.825 hari): partisi harian = 1.825 partisi (aman); partisi per jam = 1.825 &times; 24 = 43.800 partisi (melebihi batas 10.000 partisi BigQuery!). Jika ukuran tabel harian 50 GB, memfilter 7 hari hanya memindai 350 GB alih-alih 91 TB (hemat 99,6% pemindaian).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Partisi Bronze per <code>ingested_date</code> untuk kemudahan retry batch. 2. Partisi Silver/Gold per <code>event_date</code> (harian atau bulanan sesuai volume). 3. Tambahkan clustering/sort key pada kolom filter sekunder (mis. <code>id_toko</code>).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Aplikasi kasir offline baru sinkron ke server setelah 3 hari mati internet, sehingga transaksi 13 Desember baru masuk staging pada 16 Desember. Di Bronze, data masuk ke partisi <code>ingested_date = 2026-12-16</code>; di Silver/Gold, transformasi inkremental menempatkannya ke partisi <code>event_date = 2026-12-13</code>. Latihan: Kapan partisi bulanan lebih baik daripada partisi harian? Jawaban: Ketika volume data harian sangat kecil (mis. &lt; 100 MB/hari) sehingga partisi harian justru menciptakan terlalu banyak blok/partisi kecil.</p>
  <h4>Batas Cakupan</h4>
  <p>Membahas pemilihan partisi waktu di staging dan warehouse.</p>
  <h4>Keterkaitan</h4>
  <p>Berhubungan langsung dengan penanganan late-arriving data di Bab 7 dan dbt incremental di Bab 12.</p>
  <h4>Kesalahan umum</h4>
  <p>Mempartisi tabel berukuran kecil 500 MB secara harian selama 10 tahun sehingga menghasilkan 3.650 partisi berukuran rata-rata 140 KB.</p>
  <p><strong>Sumber:</strong> dbt Labs, <em>dbt Developer Hub: Materializations &amp; Incremental Models</em> (<a href="https://docs.getdbt.com/docs/build/materializations">docs.getdbt.com</a>)</p>
  </details>
  <details>
  <summary><h3>D. Kebijakan Retensi Staging, Lifecycle Object Storage, dan Kepatuhan PII</h3></summary>
  <p><strong>Catatan:</strong> Mengelola biaya penyimpanan zona staging sekaligus mematuhi regulasi privasi data.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menetapkan aturan siklus hidup (lifecycle transition/expiration) serta strategi pengamanan data pribadi di staging.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Aturan lifecycle S3/GCS: pindahkan berkas Bronze > 30–90 hari ke kelas penyimpanan dingin (Coldline/Glacier) atau hapus jika tidak wajib disimpan.</li>
    <li>Data PII (email, telepon, NIK): lakukan hashing/tokenisasi deterministik atau pisahkan ke vault terenkripsi sebelum masuk lapisan analitik umum.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Memindahkan 50 TB arsip Bronze berumur &gt; 90 hari dari Standard Storage (mis. $0,020/GB = $1.000/bulan) ke Archive/Coldline ($0,004/GB = $200/bulan) menghemat biaya penyimpanan 80% ($800/bulan).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Terapkan aturan lifecycle otomatis per bucket/prefix. 2. Hash atau enkripsi kolom PII sebelum dipromosikan ke Silver/Gold. 3. Pastikan hak penghapusan (Right to Erasure) dapat menargetkan atau meng-crypto-shred data pengguna.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Regulasi PDP mewajibkan penghapusan data pelanggan yang menutup akun. Tim menyematkan kunci enkripsi per pengguna untuk kolom PII di Bronze/Silver; saat akun dihapus, penghapusan kunci membuat kolom PII historis tidak lagi dapat dibaca tanpa menulis ulang seluruh partisi Parquet. Latihan: Mengapa memberi izin baca tabel Bronze ke seluruh analis bisnis berbahaya? Jawaban: Karena tabel Bronze masih mengandung PII mentah dan data kotor sebelum disaring.</p>
  <h4>Batas Cakupan</h4>
  <p>Membahas retensi dan privasi data di lapisan staging.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi Bab 1A dan tata kelola Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Membiarkan bucket staging tumbuh tanpa kebijakan lifecycle dan terbuka untuk seluruh akun BI.</p>
  <p><strong>Sumber:</strong> Kleppmann (2017), <em>Designing Data-Intensive Applications</em>, Bab 3 &amp; Bab 9 (Batch Processing)</p>
  </details>
  <details>
  <summary><h3>E. Pola Staging Ephemeral vs Persistent Staging Area (PSA)</h3></summary>
  <p><strong>Catatan:</strong> Memilih antara staging yang dihapus tiap selesai load vs staging historis permanen.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membandingkan <em>Transient Staging</em> (dihapus setelah load) dengan <em>Persistent Staging Area</em> (menyimpan riwayat perubahan sumber).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Transient Staging: tabel/folder sementara yang di-truncate sebelum setiap siklus; hemat biaya namun tidak mendukung pembangunan ulang historis tanpa sumber.</li>
    <li>Persistent Staging Area (PSA): menyimpan seluruh snapshot/delta ber-stempel waktu sebagai arsip sumber jangka panjang.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika sistem OLTP hanya menyimpan transaksi 6 bulan terakhir lalu mengarsipkannya keluar, PSA di Data Lake menyimpan riwayat 5 tahun dengan biaya penyimpanan objek rendah untuk kebutuhan audit atau pelatihan model analitik.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Gunakan Transient Staging hanya jika sumber menjamin retensi lengkap dan dapat ditarik ulang kapan saja. 2. Gunakan PSA untuk API eksternal dan OLTP yang melakukan purge historis.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: API iklan hanya menyediakan data detail klik maksimal 30 hari ke belakang. Tim data menerapkan PSA di GCS sehingga data 2 tahun lalu tetap tersimpan utuh dan dapat di-backfill ulang saat model atribusi diperbarui. Latihan: Apa konsekuensi jika memakai Transient Staging untuk sumber API yang membatasi riwayat 7 hari? Jawaban: Data lebih tua dari 7 hari akan hilang permanen bila terjadi kegagalan transformasi atau kebutuhan hitung ulang.</p>
  <h4>Batas Cakupan</h4>
  <p>Membahas perbandingan desain staging sementara vs persisten.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup pembahasan tahap Extract &amp; Staging sebelum masuk ke tahap Transform di Bab 6.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghapus tabel staging segera setelah proses ETL harian selesai padahal sumber data tidak menyimpan riwayat perubahan.</p>
  <p><strong>Sumber:</strong> Kimball &amp; Ross (2013), <em>The Data Warehouse Toolkit</em> (ed. 3), Bab 1 &amp; 19 (<a href="https://www.kimballgroup.com/data-warehouse-business-intelligence-resources/kimball-techniques/dimensional-modeling-techniques/">kimballgroup.com</a>)</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Pembersihan Data (Data Cleaning): Null, Tipe Data, Encoding, Deduplikasi, dan Standardisasi</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas teknik pembersihan data di lapisan Silver untuk menangani nilai hilang, konversi tipe aman, deduplikasi rekaman, dan standardisasi nilai bisnis.</p>
  <details>
  <summary><h3>A. Penanganan Nilai NULL, String Kosong, dan Nilai Sentinel (N/A, -1, 1900-01-01)</h3></summary>
  <p><strong>Catatan:</strong> Membedakan ketiadaan data yang sah dengan kode sentinel bawaan sistem lama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menormalisasi variasi representasi kosong (<code>''</code>, <code>'N/A'</code>, <code>'-'</code>, <code>'null'</code>) menjadi <code>NULL</code> sejati atau nilai kunci dimensi khusus.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Gunakan <code>NULLIF(TRIM(kolom), '')</code> dan pemetaan daftar sentinel ke <code>NULL</code>.</li>
    <li>Pada tabel dimensi, petakan <code>NULL</code> kunci asing ke baris khusus <code>sk = -1</code> ('Tidak Diketahui') agar <code>INNER JOIN</code> tidak menghilangkan baris fakta.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Misalkan 4 pengukuran bernilai <code>{100, 200, NULL, 300}</code>. Rata-rata jika <code>NULL</code> dibiarkan = (100+200+300)/3 = 200; jika <code>NULL</code> diubah menjadi <code>0</code> = 600/4 = 150 (bias turun 25%).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Ubah string kosong dan sentinel teks menjadi <code>NULL</code> di Silver. 2. Petakan dimensi hilang ke kunci <code>-1</code>. 3. Biarkan metrik hilang tetap <code>NULL</code>.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Kolom <code>kota</code> berisi <code>'Jakarta'</code>, <code>''</code>, dan <code>'-'</code>. Ekspresi <code>NULLIF(NULLIF(TRIM(kota), ''), '-')</code> menormalisasi keduanya ke <code>NULL</code>, lalu <code>COALESCE(dim_kota.sk, -1)</code> menjaga baris fakta tetap tampil di laporan. Latihan: Mengapa mengganti harga produk yang kosong dengan <code>0</code> berbahaya? Jawaban: Menghasilkan rata-rata harga palsu dan memicu kesalahan analisis margin/diskon.</p>
  <h4>Batas Cakupan</h4>
  <p>Membahas pembersihan nilai kosong dan sentinel di tahap Transform.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan zona staging Bab 5 dan mendukung join Bab 7.</p>
  <h4>Kesalahan umum</h4>
  <p>Membiarkan string <code>'NULL'</code> teks atau <code>'N/A'</code> lolos sebagai nilai kategori valid di dasbor BI.</p>
  <p><strong>Sumber:</strong> Kimball &amp; Caserta (2004), <em>Data Warehouse ETL Toolkit</em> (<a href="https://people.wou.edu/~chenz/ORACLE/Data%20Warehouse%20ETL%20Toolkit1.pdf">PDF</a>)</p>
  </details>
  <details>
  <summary><h3>B. Konversi Tipe Data Aman (SAFE_CAST, Parsing Tanggal Multi-Format, dan Desimal Uang)</h3></summary>
  <p><strong>Catatan:</strong> Mencegah kegagalan seluruh batch akibat satu nilai berformat aneh.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menggunakan <code>TRY_CAST</code>/<code>SAFE_CAST</code> serta tipe presisi <code>NUMERIC/DECIMAL</code> untuk nilai moneter.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li><code>CAST('abc' AS INT)</code> meledakkan job; <code>SAFE_CAST</code> (BigQuery) atau <code>TRY_CAST</code> (Snowflake/DuckDB) mengembalikan <code>NULL</code> lalu dicatat ke audit.</li>
    <li>Nilai keuangan wajib memakai <code>NUMERIC(18,2)</code> atau integer sen, bukan <code>FLOAT/DOUBLE</code> yang mengalami galat pembulatan biner.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Dalam aritmetika floating-point IEEE 754, <code>0.1 + 0.2 = 0.30000000000000004</code>; pada 10 juta transaksi, akumulasi selisih biner menciptakan ketidakseimbangan rekonsiliasi sen.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Bungkus parsing string mentah dengan <code>SAFE_CAST</code> dan hitung rasio gagal konversi. 2. Paksa seluruh kolom rupiah/mata uang ke <code>NUMERIC(18,2)</code>.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Berkas mitra berisi harga <code>'Rp 125.000,50'</code>. Pipeline menghapus <code>'Rp '</code> dan titik ribuan, mengganti koma ke titik (<code>'125000.50'</code>), lalu menjalankan <code>SAFE_CAST(... AS NUMERIC(18,2))</code>. Latihan: Apa dampak jika kolom total transaksi disimpan sebagai <code>FLOAT64</code> saat rekonsiliasi akuntansi? Jawaban: Selisih pembulatan kecil membuat total jurnal gagal cocok persis nol.</p>
  <h4>Batas Cakupan</h4>
  <p>Membahas konversi tipe data aman di Silver.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi penanganan error parsing dari Bab 4D.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai <code>FLOAT</code> untuk menyimpan harga, pajak, dan saldo transaksi.</p>
  <p><strong>Sumber:</strong> Kimball &amp; Caserta (2004), <em>Data Warehouse ETL Toolkit</em> (<a href="https://people.wou.edu/~chenz/ORACLE/Data%20Warehouse%20ETL%20Toolkit1.pdf">PDF</a>)</p>
  </details>
  <details>
  <summary><h3>C. Pembersihan Teks, Normalisasi Unicode, dan Validasi Pola (Regex)</h3></summary>
  <p><strong>Catatan:</strong> Membersihkan spasi tersembunyi, huruf tak konsisten, dan karakter kendali.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menormalkan nama entitas, nomor telepon Indonesia (<code>+62</code>/<code>08</code>), dan format email secara deterministik.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Hapus karakter kendali/non-cetak dan spasi ganda dengan <code>TRIM</code> serta <code>REGEXP_REPLACE(s, '\s+', ' ')</code>.</li>
    <li>Normalisasi nomor telepon Indonesia: ubah awalan <code>08...</code>, <code>628...</code>, atau <code>+62 8...</code> menjadi format baku E.164 <code>+628...</code>.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika 1.000 pelanggan memiliki variasi <code>'0812-3456'</code>, <code>'+628123456'</code>, dan <code>'62 812 3456'</code>, normalisasi regex menyatukan ketiganya ke kunci kanonik tunggal <code>'+628123456'</code>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Buang tanda hubung/spasi pada nomor telepon dan terapkan aturan prefiks <code>^0 -> +62</code>. 2. Validasi struktur dengan pola regex sebelum dipakai sebagai kunci join.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pencocokan pengguna antara aplikasi (<code>'08123456789'</code>) dan CRM (<code>'+62 812-3456-789'</code>) sebelumnya gagal 18% karena beda format; setelah normalisasi kanonik ke <code>'+628123456789'</code>, tingkat kecocokan naik menjadi 99,4%. Latihan: Mengapa spasi tak terlihat (non-breaking space <code>\u00A0</code>) dari salinan Excel sering lolos dari <code>TRIM()</code> standar? Jawaban: Karena <code>TRIM()</code> baku hanya membuang spasi ASCII (0x20); perlu <code>REGEXP_REPLACE</code> karakter whitespace Unicode.</p>
  <h4>Batas Cakupan</h4>
  <p>Membahas pembersihan teks dan pola regex di tahap transformasi.</p>
  <h4>Keterkaitan</h4>
  <p>Menunjang deduplikasi di Bab 6D dan join di Bab 7.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan <code>LOWER()</code> saja tanpa <code>TRIM()</code> saat mencocokkan alamat email lintas sistem.</p>
  <p><strong>Sumber:</strong> Kimball &amp; Caserta (2004), <em>Data Warehouse ETL Toolkit</em> (<a href="https://people.wou.edu/~chenz/ORACLE/Data%20Warehouse%20ETL%20Toolkit1.pdf">PDF</a>)</p>
  </details>
  <details>
  <summary><h3>D. Deduplikasi Deterministik dengan Window Function (ROW_NUMBER / QUALIFY)</h3></summary>
  <p><strong>Catatan:</strong> Menghilangkan baris ganda akibat retry ekstraksi atau pengiriman ganda sumber.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menggunakan <code>ROW_NUMBER() OVER (PARTITION BY kunci ORDER BY urutan_prioritas DESC)</code> untuk memilih tepat satu pemenang deterministik.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Selalu sertakan tie-breaker kedua yang unik (mis. <code>_ingested_at DESC, _batch_id DESC</code>) bila <code>updated_at</code> bisa bernilai sama.</li>
    <li>Di BigQuery/Snowflake/DuckDB, klausa <code>QUALIFY ROW_NUMBER() OVER (...) = 1</code> langsung menyaring tanpa subquery berlapis.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Dari 100.000 baris di staging yang mengandung 2.500 duplikat (2,5%), <code>PARTITION BY order_id ORDER BY updated_at DESC, _ingested_at DESC</code> menghasilkan tepat 97.500 baris unik.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tentukan kunci keunikan bisnis (mis. <code>order_id</code>). 2. Urutkan berdasarkan stempel waktu terbaru lalu metadata ingesti. 3. Saring <code>rn = 1</code>.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dua event untuk <code>order_id = 881</code> memiliki <code>updated_at</code> sama persis, tetapi salah satunya masuk lebih belakangan (<code>_ingested_at</code> lebih baru). Menambahkan <code>_ingested_at DESC</code> menjamin pemenang selalu deterministik. Latihan: Apa perbedaan <code>ROW_NUMBER()</code> dan <code>RANK()</code> saat melakukan deduplikasi? Jawaban: Jika dua baris seri pada kolom pengurutan, <code>RANK()</code> memberi nilai <code>1</code> ke keduanya sehingga duplikat tetap lolos, sedangkan <code>ROW_NUMBER()</code> selalu memberi <code>1</code> dan <code>2</code>.</p>
  <h4>Batas Cakupan</h4>
  <p>Membahas deduplikasi tepat (exact deduplication) via SQL; fuzzy matching berada di luar cakupan subbab ini.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan ekstraksi lookback Bab 2E/3B dengan integritas lapisan Silver.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai <code>SELECT DISTINCT *</code> ketika baris duplikat hanya berbeda pada kolom <code>_ingested_at</code> atau status yang lebih baru.</p>
  <p><strong>Sumber:</strong> dbt Labs, <em>dbt Developer Hub: Materializations &amp; Incremental Models</em> (<a href="https://docs.getdbt.com/best-practices/materializations/4-incremental-models">docs.getdbt.com</a>)</p>
  </details>
  <details>
  <summary><h3>E. Standardisasi Referensi: Mata Uang, Satuan, dan Pemetaan Kode (Conformed Mapping)</h3></summary>
  <p><strong>Catatan:</strong> Menyamakan kode yang berbeda antar-sistem sebelum agregasi dan pelaporan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menerapkan tabel lookup terkelola untuk memetakan variasi kode wilayah, mata uang, dan satuan ukur ke standar baku.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Sistem cabang memakai <code>'IDR'</code>, <code>'Rp'</code>, dan <code>'360'</code> untuk Rupiah; semuanya dipetakan ke kode ISO 4217 <code>'IDR'</code>.</li>
    <li>Konversi satuan ukur (gram vs kilogram, lusin vs pcs) memakai faktor pengali eksplisit.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika 10 karton barang berharga Rp120.000/karton (isi 12 pcs) digabung dengan penjualan eceran 5 pcs @ Rp11.000 tanpa konversi ke satuan kanonik pcs, total volume salah terjumlah sebagai 10 + 5 = 15 alih-alih 120 + 5 = 125 pcs.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Buat tabel seed/referensi pemetaan kode kanonik. 2. Lakukan <code>LEFT JOIN</code> di Silver dan catat kode tak dikenal. 3. Terapkan konversi kurs tanggal transaksi untuk multi-mata uang.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Penjualan cabang Singapura (SGD 100 pada kurs Rp11.800/SGD) dan Jakarta (Rp500.000) dikonversi ke IDR kanonik: 100 &times; 11.800 + 500.000 = Rp1.680.000. Latihan: Mengapa memakai tabel seed/referensi lebih baik daripada menulis 50 cabang <code>CASE WHEN</code> di banyak model SQL? Jawaban: Karena satu perubahan pemetaan di tabel referensi otomatis berlaku di seluruh model hilir (prinsip DRY).</p>
  <h4>Batas Cakupan</h4>
  <p>Membahas standardisasi nilai lintas sumber di lapisan Silver.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi konsep <em>Conformed Dimensions</em> Kimball di Bab 1B dan Bab 9.</p>
  <h4>Kesalahan umum</h4>
  <p>Menjumlahkan nilai lintas mata uang atau satuan tanpa normalisasi ke unit dasar.</p>
  <p><strong>Sumber:</strong> Kimball &amp; Ross (2013), <em>The Data Warehouse Toolkit</em> (ed. 3), Bab 1 &amp; 19 (<a href="https://www.kimballgroup.com/data-warehouse-business-intelligence-resources/kimball-techniques/dimensional-modeling-techniques/">kimballgroup.com</a>)</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Transformasi Join, Enrichment, dan Penanganan Late-Arriving Dimensions</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas strategi penggabungan data bervolume besar di warehouse, pencegahan ledakan baris akibat join many-to-many, dan penanganan data dimensi yang datang terlambat.</p>
  <details>
  <summary><h3>A. Strategi Join Batch: Broadcast Join vs Shuffle Hash/Sort-Merge Join</h3></summary>
  <p><strong>Catatan:</strong> Memilih pola join efisien antara tabel fakta besar dan tabel dimensi kecil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memahami bagaimana mesin analitik mendistribusikan join serta kapan memakai broadcast join vs repartition/shuffle join.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Broadcast Join: menyalin tabel kecil (mis. dimensi toko &lt; 100 MB) ke seluruh node pemroses sehingga tabel fakta ratusan GB tidak perlu dipindah lewat jaringan (shuffle).</li>
    <li>Shuffle/Sort-Merge Join: mempartisi kedua tabel besar berdasarkan kunci join melintasi jaringan.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Menggabungkan tabel fakta 200 GB dengan dimensi 20 MB memakai broadcast pada 20 node hanya mengirim 20 &times; 20 MB = 400 MB lewat jaringan, dibanding shuffle kedua tabel sebesar 200 GB (penghematan trafik jaringan 99,8%).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Saring dan agregasikan tabel kecil sebelum join. 2. Pastikan kunci join tidak didominasi nilai <code>NULL</code> (saring atau beri salting jika perlu). 3. Partisi kedua tabel besar pada kunci join bila sering digabung.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Join <code>klik_harian</code> (500 juta baris) dengan <code>pengguna</code> (20 juta baris) macet di 99% progres karena 150 juta baris memiliki <code>user_id = -1</code> (tamu). Memisahkan baris tamu sebelum join lalu menggabungkannya dengan <code>UNION ALL</code> memangkas durasi job dari 42 menit menjadi 4 menit. Latihan: Mengapa broadcast join gagal atau menyebabkan Out-of-Memory jika dipaksakan pada tabel dimensi berukuran 25 GB? Jawaban: Karena setiap worker harus memuat seluruh salinan 25 GB ke dalam RAM.</p>
  <h4>Batas Cakupan</h4>
  <p>Membahas mekanisme join terdistribusi pada tahap transformasi warehouse/Spark.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan pembersihan kunci di Bab 6 dengan pengayaan fakta di Bab 7B.</p>
  <h4>Kesalahan umum</h4>
  <p>Melakukan join langsung memakai kolom berisi banyak nilai <code>NULL</code> atau kunci default tanpa memisahkannya terlebih dahulu.</p>
  <p><strong>Sumber:</strong> Kleppmann (2017), <em>Designing Data-Intensive Applications</em>, Bab 9 (Batch Processing)</p>
  </details>
  <details>
  <summary><h3>B. Enrichment Lintas Sumber dan Pencegahan Ledakan Baris (Fan-out Join)</h3></summary>
  <p><strong>Catatan:</strong> Memperkaya tabel fakta dengan atribut sumber lain tanpa menggandakan jumlah baris.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mendeteksi potensi relasi satu-ke-banyak tersembunyi dan memverifikasi keunikan sisi dimensi sebelum melakukan <code>LEFT JOIN</code>.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Jika tabel kanan pada <code>LEFT JOIN</code> memiliki 2 baris untuk kunci yang sama, setiap baris fakta tergandakan menjadi 2 baris dan total metrik uang berlipat ganda!</li>
    <li>Pencegahan: agregasikan atau deduplikasi sisi kanan menjadi tepat 1 baris per kunci (1-to-1 / many-to-1) di CTE sebelum join.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Faktur #101 senilai Rp500.000 di-join dengan tabel pengiriman yang memiliki 2 nomor resi untuk faktur #101; hasil join melaporkan omzet 2 &times; Rp500.000 = Rp1.000.000 (inflasi 100%).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Bungkus tabel pengaya dalam CTE yang dijamin unik per kunci join (<code>GROUP BY</code> atau <code>ROW_NUMBER() = 1</code>). 2. Pasang pengujian asersi bahwa jumlah baris tidak bertambah pasca-join.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sebelum menggabungkan <code>faktur</code> dengan <code>pembayaran</code>, CTE <code>bayar_ringkas</code> mengagregasi <code>SUM(jumlah_bayar), MAX(metode) GROUP BY id_faktur</code>. Hasilnya 10.000 baris faktur tetap menghasilkan tepat 10.000 baris setelah <code>LEFT JOIN</code>. Latihan: Bagaimana mendeteksi fan-out join secara otomatis dalam pipeline? Jawaban: Bandingkan <code>COUNT(*)</code> tabel dasar sebelum dan sesudah join, atau pasang tes keunikan pada primary key tabel hasil.</p>
  <h4>Batas Cakupan</h4>
  <p>Membahas pencegahan kesalahan metrik akibat join di pipeline ETL/dbt.</p>
  <h4>Keterkaitan</h4>
  <p>Berkaitan dengan pengujian keunikan dbt di Bab 13.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggabungkan dua tabel fakta pada level detail berbeda secara langsung tanpa pra-agregasi.</p>
  <p><strong>Sumber:</strong> Kimball &amp; Ross (2013), <em>The Data Warehouse Toolkit</em> (ed. 3), Bab 1 &amp; 19 (<a href="https://www.kimballgroup.com/data-warehouse-business-intelligence-resources/kimball-techniques/dimensional-modeling-techniques/">kimballgroup.com</a>)</p>
  </details>
  <details>
  <summary><h3>C. Point-in-Time Join (As-Of Join) untuk Mencocokkan Riwayat SCD Tipe 2</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan fakta transaksi dengan versi atribut dimensi yang berlaku tepat pada saat transaksi terjadi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menulis kondisi join berbasis rentang waktu <code>fact.event_ts &gt;= dim.valid_from AND fact.event_ts &lt; dim.valid_to</code> tanpa celah maupun tumpang tindih.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Atribut seperti tingkat komisi sales atau segmen pelanggan berubah seiring waktu.</li>
    <li>Gunakan interval setengah terbuka <code>[valid_from, valid_to)</code> dengan nilai akhir aktif <code>9999-12-31</code> agar tidak ada dua versi aktif bersamaan.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pelanggan X berstatus <code>'Silver'</code> pada 1–10 Des (<code>valid_from='2026-12-01', valid_to='2026-12-11'</code>) lalu naik ke <code>'Gold'</code> sejak 11 Des (<code>valid_from='2026-12-11', valid_to='9999-12-31'</code>). Transaksi tanggal <code>2026-12-11 00:00:00</code> tepat masuk ke <code>'Gold'</code> tanpa duplikasi karena batas bawah inklusif dan batas atas eksklusif.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pastikan tabel dimensi SCD2 memiliki interval setengah terbuka <code>[valid_from, valid_to)</code> yang saling berkesinambungan. 2. Lakukan range join pada timestamp transaksi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sales A memiliki tarif komisi 5% pada 1–30 Nov dan naik menjadi 8% per 1 Des; untuk transaksi 20 Nov senilai Rp10.000.000, As-Of Join tepat menghitung komisi 5% &times; Rp10.000.000 = Rp500.000 (bukan Rp800.000). Latihan: Mengapa memakai <code>BETWEEN valid_from AND valid_to</code> berisiko menduplikasi baris? Jawaban: Karena jika satu versi berakhir pada tanggal sama dengan mulainya versi baru, kedua kondisi <code>&lt;=</code> dan <code>&gt;=</code> terpenuhi di titik batas.</p>
  <h4>Batas Cakupan</h4>
  <p>Membahas as-of join terhadap dimensi historis; pembuatan SCD2 dibahas di Bab 10.</p>
  <h4>Keterkaitan</h4>
  <p>Menjembatani transformasi join dengan pemodelan SCD2 Bab 10B.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai <code>WHERE dim.is_current = true</code> saat memuat ulang fakta historis sehingga seluruh transaksi masa lalu memakai segmen pelanggan hari ini.</p>
  <p><strong>Sumber:</strong> Kimball &amp; Ross (2013), <em>The Data Warehouse Toolkit</em> (ed. 3), Bab 1 &amp; 19 (<a href="https://www.kimballgroup.com/data-warehouse-business-intelligence-resources/kimball-techniques/dimensional-modeling-techniques/">kimballgroup.com</a>)</p>
  </details>
  <details>
  <summary><h3>D. Penanganan Late-Arriving Dimensions dan Inferred Members (Dummy Key)</h3></summary>
  <p><strong>Catatan:</strong> Menjaga tabel fakta tetap dapat dimuat meski baris dimensinya belum tiba di warehouse.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menerapkan pola <em>Inferred Member</em> (membuat baris dimensi sementara) lalu memperbaruinya ketika data dimensi lengkap tiba.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kadang transaksi faktur masuk pukul 01.00 dari sistem kasir, sementara data master produk baru masuk pukul 03.00.</li>
    <li>Jika memakai <code>INNER JOIN</code>, transaksi tersebut hilang; jika memakai kunci <code>-1</code> selamanya, produk tidak bisa dilacak.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Dari 50.000 baris fakta harian, 120 baris (0,24%) merujuk 15 SKU baru yang belum ada di <code>dim_produk</code>; pola inferred member memastikan 100% dari 50.000 baris fakta masuk tepat waktu tanpa menunggu jam 03.00.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Deteksi natural key di fakta yang belum ada di dimensi. 2. Sisipkan baris dimensi stub bertanda <code>is_inferred = true</code> dan beri surrogate key nyata. 3. Saat dimensi asli tiba, perbarui atribut stub tanpa mengganti surrogate key-nya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: SKU baru <code>'SKU-NEW-88'</code> terjual pukul 01.15. Pipeline membuat stub di <code>dim_produk</code> (<code>sk=8801, nama='Pending', is_inferred=true</code>) sehingga fakta langsung mereferensi <code>sk=8801</code>. Pukul 03.00 master produk tiba; pipeline memperbarui <code>sk=8801</code> menjadi <code>nama='Kopi Gayo 250g', is_inferred=false</code>. Latihan: Mengapa surrogate key <code>sk=8801</code> tidak boleh diubah saat data master asli tiba? Jawaban: Karena baris fakta yang sudah dimuat telah menyimpan kunci asing <code>sk=8801</code>.</p>
  <h4>Batas Cakupan</h4>
  <p>Membahas penyelesaian late-arriving dimensions; late-arriving facts dibahas di Bab 7E.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan Bab 6A dengan mekanisme SCD Bab 10.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai <code>INNER JOIN</code> antara staging fakta dan dimensi tanpa memeriksa apakah ada baris fakta yang gugur diam-diam.</p>
  <p><strong>Sumber:</strong> Kimball &amp; Ross (2013), <em>The Data Warehouse Toolkit</em> (ed. 3), Bab 1 &amp; 19 (<a href="https://www.kimballgroup.com/data-warehouse-business-intelligence-resources/kimball-techniques/dimensional-modeling-techniques/">kimballgroup.com</a>)</p>
  </details>
  <details>
  <summary><h3>E. Penanganan Late-Arriving Facts dan Lookback Window Inkremental</h3></summary>
  <p><strong>Catatan:</strong> Menyerap fakta transaksi yang terlambat dikirim dari sistem sumber tanpa merusak angka historis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menentukan panjang <em>lookback window</em> yang optimal pada pipeline inkremental untuk menangkap fakta terlambat.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Fakta terlambat terjadi akibat perangkat offline, antrean retry, atau jeda antar-zona waktu.</li>
    <li>Jika pipeline hanya memproses <code>WHERE event_date = hari_ini</code>, fakta berumur 2–3 hari yang baru tiba tidak akan pernah masuk ke mart.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Analisis keterlambatan historis menunjukkan 99,7% transaksi tiba dalam &le; 3 hari dan 0,3% hingga 14 hari; memakai lookback 3 hari harian + full/extended lookback mingguan menangkap 100% data dengan biaya komputasi minimal.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Ukur distribusi keterlambatan data (<code>_ingested_at - event_ts</code>) di persentil ke-95 dan ke-99. 2. Setel lookback window model inkremental sedikit di atas p99. 3. Jadwalkan rekonsiliasi mingguan untuk ekor panjang.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Laporan p99 keterlambatan aplikasi kurir adalah 48 jam. Pipeline dbt inkremental dikonfigurasi memproses ulang jendela <code>event_date &gt;= CURRENT_DATE - 3</code> setiap malam menggunakan strategi <code>insert_overwrite</code> per partisi tanggal. Latihan: Mengapa lookback window terlalu panjang (mis. 180 hari tiap malam) tidak efisien? Jawaban: Karena memindai dan menulis ulang 180 partisi setiap hari melambungkan biaya komputasi dan waktu proses cloud warehouse.</p>
  <h4>Batas Cakupan</h4>
  <p>Membahas penanganan fakta terlambat pada pipeline batch; implementasi di dbt dibahas di Bab 12C.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan partisi waktu Bab 5C dan dbt incremental Bab 12C.</p>
  <h4>Kesalahan umum</h4>
  <p>Memfilter inkremental murni menggunakan <code>event_date &gt; (SELECT MAX(event_date) FROM target)</code> yang otomatis membuang semua fakta terlambat.</p>
  <p><strong>Sumber:</strong> dbt Labs, <em>dbt Developer Hub: Materializations &amp; Incremental Models</em> (<a href="https://docs.getdbt.com/best-practices/materializations/4-incremental-models">docs.getdbt.com</a>)</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Transformasi Agregasi, Windowing Batch, dan Pra-Agregasi Mart Analitik</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas perhitungan agregasi skala besar, metrik semi-aditif, analitik jendela waktu (rolling window), dan pembentukan tabel ringkasan mart.</p>
  <details>
  <summary><h3>A. Klasifikasi Fakta Aditif, Semi-Aditif, dan Non-Aditif dalam Agregasi ETL</h3></summary>
  <p><strong>Catatan:</strong> Aturan agregasi matematis agar metrik gudang data tidak salah dijumlahkan di BI.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengidentifikasi metrik yang boleh di-<code>SUM</code> di semua dimensi vs hanya dimensi tertentu vs wajib dihitung ulang dari pembilang/penyebut.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Aditif: dapat dijumlahkan di semua dimensi (mis. <code>jumlah_terjual</code>, <code>total_rupiah</code>).</li>
    <li>Semi-Aditif: boleh dijumlahkan lintas cabang/produk, tetapi <strong>tidak boleh dijumlahkan lintas waktu</strong> (mis. <code>saldo_akhir_hari</code>, <code>jumlah_stok</code>—gunakan nilai akhir periode atau <code>AVG</code>).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Stok gudang tanggal 1 = 100, tanggal 2 = 90, tanggal 3 = 85. Penjumlahan waktu 100+90+85 = 275 adalah salah (non-sensikal); metrik stok akhir periode adalah 85 dan rata-rata harian = 275/3 = 91,67.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Simpan komponen pembilang dan penyebut (mis. <code>total_margin</code> dan <code>total_penjualan</code>) di tabel ringkasan, bukan persentase margin saja. 2. Gunakan fungsi jendela atau baris akhir periode untuk metrik semi-aditif.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Mart harian menyimpan <code>total_pembeli_unik_harian</code> (500 di Senin, 600 di Selasa). Mengagregasi mart mingguan dengan <code>SUM</code> menghasilkan 1.100 (salah jika ada 300 pembeli berulang yang sama; nilai benar 800!). Solusinya hitung <code>COUNT(DISTINCT id_pembeli)</code> dari tabel Silver atau pakai HyperLogLog sketch. Latihan: Termasuk kelas apakah metrik <code>persentase_diskon</code>? Jawaban: Non-aditif; simpan <code>nominal_diskon</code> dan <code>harga_bruto</code> lalu hitung ulang rasionya di lapisan kueri.</p>
  <h4>Batas Cakupan</h4>
  <p>Membahas klasifikasi aditivitas metrik pada tahap agregasi ETL.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan desain mart analitik sebelum pemodelan bintang di Bab 9.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpan rasio atau hasil <code>COUNT(DISTINCT)</code> di tabel agregat harian lalu menjumlahkannya lagi untuk laporan bulanan.</p>
  <p><strong>Sumber:</strong> Kimball &amp; Ross (2013), <em>The Data Warehouse Toolkit</em> (ed. 3), Bab 1 &amp; 19 (<a href="https://www.kimballgroup.com/data-warehouse-business-intelligence-resources/kimball-techniques/dimensional-modeling-techniques/">kimballgroup.com</a>)</p>
  </details>
  <details>
  <summary><h3>B. Perhitungan Rolling Window, YoY/MoM, dan Sesi Pengguna dalam Batch SQL</h3></summary>
  <p><strong>Catatan:</strong> Pemanfaatan window function batch untuk metrik deret waktu dan perilaku.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung rata-rata bergerak 7/30 hari serta sesi aktivitas menggunakan batas partisi dan bingkai jendela (<code>ROWS/RANGE BETWEEN</code>).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pastikan saat memproses inkremental jendela bergulir 30 hari, pipeline membaca data historis 30 hari sebelum tanggal target (<em>lookback input</em>) sebelum menulis hasil tanggal target saja.</li>
    <li>Perbandingan <code>ROWS BETWEEN 6 PRECEDING AND CURRENT ROW</code> (tepat 7 baris) vs <code>RANGE BETWEEN INTERVAL '6 days' PRECEDING AND CURRENT ROW</code> (aman bila ada tanggal kosong tanpa transaksi!).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika toko libur pada tanggal 5 Des (0 baris pada tabel harian), <code>ROWS BETWEEN 6 PRECEDING</code> akan mundur hingga 28 Nov (8 hari kalender), sedangkan <code>RANGE BETWEEN INTERVAL '6 days'</code> tepat mencakup 7 hari kalender.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Lakukan penarikan input ekstra sebesar panjang jendela (mis. 29 hari ke belakang) sebelum menyaring output ke tanggal target. 2. Gunakan kalender tanggal padat atau <code>RANGE INTERVAL</code> bila ada hari kosong.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pipeline harian menghitung metrik <code>active_users_28d</code> untuk <code>2026-12-16</code>. Input membaca data <code>2026-11-19 s.d. 2026-12-16</code> (28 hari) dan hanya menulis 1 baris hasil untuk <code>2026-12-16</code>. Latihan: Apa akibatnya jika model inkremental lupa menarik 27 hari ke belakang saat menghitung rolling 28 hari? Jawaban: Nilai rolling 28 hari pada hari target hanya terhitung dari 1 hari saja.</p>
  <h4>Batas Cakupan</h4>
  <p>Membahas windowing batch di warehouse/Spark; windowing streaming real-time dibahas di Buku 14.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan teknik lookback Bab 7E dengan agregasi deret waktu.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai <code>ROWS BETWEEN 6 PRECEDING</code> pada data harian yang memiliki tanggal kosong tanpa melengkapinya lewat tabel kalender.</p>
  <p><strong>Sumber:</strong> Kleppmann (2017), <em>Designing Data-Intensive Applications</em>, Bab 9 (Batch Processing)</p>
  </details>
  <details>
  <summary><h3>C. Pola Pre-Aggregation (Summary Tables / Rollup) untuk Kecepatan Dasbor BI</h3></summary>
  <p><strong>Catatan:</strong> Membangun tabel ringkasan bertingkat guna memangkas waktu kueri dasbor dari menit ke sub-detik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Merancang tabel ringkasan mart (<code>agg_penjualan_harian_cabang</code>) dan menjamin konsistensinya terhadap tabel fakta dasar.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Dasbor eksekutif sering mengkueri agregasi berulang atas ratusan juta baris fakta mentah.</li>
    <li>Membuat tabel agregat terkelola di Gold memangkas jumlah baris yang dipindai 100 hingga 1.000 kali lipat.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Tabel fakta transaksi berisi 300 juta baris/tahun (90 GB); tabel agregat harian per cabang &times; kategori berisi 365 &times; 100 &times; 50 = 1,82 juta baris (~150 MB), memangkas biaya pemindaian kueri dasbor hingga 99,8%.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Identifikasi 5–10 kueri dasbor tersibuk di log BI. 2. Rancang tabel agregat di Gold dengan grain harian/bulanan. 3. Bangun model agregat di hilir langsung tabel fakta dalam DAG dbt/Airflow.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dasbor manajemen membuka grafik omzet bulanan dalam 18 detik (memindai 45 GB). Setelah diarahkan ke tabel mart pra-agregasi <code>mart_omzet_bulanan</code> (12 MB), dasbor terbuka dalam 0,4 detik dan biaya pemindaian bulanan turun drastis. Latihan: Mengapa tabel pra-agregasi tidak boleh diperbarui oleh pipeline terpisah yang tidak bergantung pada selesainya tabel fakta? Jawaban: Karena dasbor dapat menampilkan angka ringkasan yang tidak sinkron dengan tabel detailnya.</p>
  <h4>Batas Cakupan</h4>
  <p>Membahas desain tabel pra-agregasi dalam pipeline ETL; Materialized View RDBMS dibahas di Buku 06.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan lapisan Gold Bab 5A dengan orkestrasi dependensi DAG Bab 14.</p>
  <h4>Kesalahan umum</h4>
  <p>Membuat puluhan tabel agregat ad-hoc tanpa mendokumentasikan grain-nya sehingga tim analitik bingung memilih tabel yang benar.</p>
  <p><strong>Sumber:</strong> Kimball &amp; Ross (2013), <em>The Data Warehouse Toolkit</em> (ed. 3), Bab 1 &amp; 19 (<a href="https://www.kimballgroup.com/data-warehouse-business-intelligence-resources/kimball-techniques/dimensional-modeling-techniques/">kimballgroup.com</a>)</p>
  </details>
  <details>
  <summary><h3>D. Penanganan Data Skew pada Tahap Agregasi dan Pengurutan Skala Besar</h3></summary>
  <p><strong>Catatan:</strong> Mencegah satu node kehabisan memori akibat distribusi kunci yang sangat timpang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menerapkan teknik <em>two-phase aggregation</em> (salting) untuk memecah kunci panas (hot keys).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Jika 60% lalu lintas berasal dari 1 akun/merchant besar (hot key), <code>GROUP BY merchant_id</code> mengirim 60% data ke 1 worker saja.</li>
    <li>Solusi Two-Phase Aggregation: (1) Tambahkan garam acak <code>salt = FLOOR(RAND() * 10)</code> lalu <code>GROUP BY merchant_id, salt</code>; (2) Agregasikan kembali hasil antara dengan <code>GROUP BY merchant_id</code> tanpa salt.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Tanpa salting, 1 dari 10 worker memproses 60 juta baris sementara 9 worker lain masing-masing memproses 4,4 juta baris (selesai dalam 13,5 kali waktu tercepat). Dengan 10 ember salt, setiap worker memproses ~10 juta baris secara merata.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pantau durasi task paling lambat vs median pada job Spark/warehouse. 2. Terapkan salting dua tahap pada kunci agregasi berdistribusi timpang ekstrem.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Agregasi klik per <code>campaign_id</code> terhenti di 99% karena <code>campaign_id = 'ORGANIK'</code> mencakup 70 juta dari 100 juta baris. Menambahkan ember acak 0–19 memecah 70 juta baris ke 20 task paralel @ 3,5 juta baris, memangkas total waktu dari 28 menit menjadi 3,5 menit. Latihan: Mengapa teknik salting tidak bisa langsung memakai <code>COUNT(DISTINCT user_id)</code> pada tahap 1 jika hanya mengandalkan <code>SUM</code> di tahap 2? Jawaban: Karena pengguna yang sama bisa jatuh ke ember salt berbeda; untuk distinct count perlu menyertakan <code>user_id</code> di tahap 1 atau memakai aproksimasi HLL.</p>
  <h4>Batas Cakupan</h4>
  <p>Membahas mitigasi data skew pada agregasi batch terdistribusi.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi teknik optimasi join Bab 7A.</p>
  <h4>Kesalahan umum</h4>
  <p>Terus menaikkan ukuran RAM cluster secara mahal ketika masalah sebenarnya adalah skew pada satu kunci <code>NULL</code> atau hot key.</p>
  <p><strong>Sumber:</strong> Kleppmann (2017), <em>Designing Data-Intensive Applications</em>, Bab 9 (Batch Processing)</p>
  </details>
  <details>
  <summary><h3>E. Rekonsiliasi Numerik Pasca-Transformasi (Source-to-Target Balance Check)</h3></summary>
  <p><strong>Catatan:</strong> Memverifikasi bahwa tidak ada nilai uang atau jumlah transaksi yang bocor/ganda selama transformasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membangun gerbang rekonsiliasi otomatis yang membandingkan total kendali antara sumber/staging dan mart hasil.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Bandingkan 3 metrik kendali per partisi: jumlah baris/pesanan unik, total nilai moneter bruto/neto, dan jumlah kunci null.</li>
    <li>Toleransi selisih untuk nilai moneter akuntansi harus 0 (eksak).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Selisih rekonsiliasi: &Delta;<sub>total</sub> = |&Sigma;<sub>mart</sub> <i>neto</i> &minus; (&Sigma;<sub>staging</sub> <i>bruto</i> &minus; &Sigma;<sub>staging</sub> <i>batal</i>)|. Pipeline hanya meloloskan publikasi jika &Delta;<sub>total</sub> = 0.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung angka kendali dari zona Bronze yang sudah dideduplikasi. 2. Bandingkan dengan angka tabel fakta/mart Gold. 3. Hentikan pipeline dan kirim alert jika selisih melebihi toleransi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Staging mencatat 45.120 pesanan sukses senilai Rp4.512.800.000. Jika di Gold hasil join merosot menjadi Rp4.498.000.000 (selisih Rp14.800.000), gerbang rekonsiliasi memblokir pembaruan dasbor dan menemukan 120 pesanan berstatus baru belum dipetakan di filter <code>WHERE</code>. Latihan: Mengapa membandingkan total baris mentah Bronze (sebelum deduplikasi) langsung dengan Gold sering keliru? Jawaban: Karena Bronze bisa mengandung duplikat retry atau baris batal yang memang sah disaring di Silver.</p>
  <h4>Batas Cakupan</h4>
  <p>Membahas kontrol kualitas rekonsiliasi hasil transformasi.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan transformasi dengan pengujian kualitas Bab 13 dan observabilitas Bab 16.</p>
  <h4>Kesalahan umum</h4>
  <p>Memercayai pipeline hanya karena seluruh job berstatus hijau (exit code 0) tanpa memverifikasi total angka bisnis terhadap sumber.</p>
  <p><strong>Sumber:</strong> Kimball &amp; Ross (2013), <em>The Data Warehouse Toolkit</em> (ed. 3), Bab 1 &amp; 19 (<a href="https://www.kimballgroup.com/data-warehouse-business-intelligence-resources/kimball-techniques/dimensional-modeling-techniques/">kimballgroup.com</a>)</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Pemodelan Dimensi untuk Warehouse: Star Schema, Grain, dan Surrogate Key</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas perancangan tabel fakta dan dimensi sesuai metodologi Kimball untuk lapisan penyajian (Gold) data warehouse.</p>
  <details>
  <summary><h3>A. Empat Langkah Desain Dimensional Kimball dan Penetapan Grain</h3></summary>
  <p><strong>Catatan:</strong> Menentukan tingkat rincian atomik setiap baris pada tabel fakta sebelum memilih dimensi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menetapkan <em>grain</em> tabel fakta secara tegas agar seluruh pengukuran memiliki arti yang seragam.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Empat langkah Kimball: (1) Pilih proses bisnis, (2) Tetapkan <em>grain</em>, (3) Identifikasi dimensi, (4) Identifikasi fakta.</li>
    <li><em>Grain</em> menentukan apa yang diwakili oleh 1 baris (mis. '1 baris per item barang pada struk penjualan').</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika rata-rata 1 pesanan memiliki 3,5 item barang, tabel fakta ber-grain <em>order-level</em> untuk 1 juta pesanan berisi 1 juta baris, sedangkan ber-grain <em>order-line-level</em> berisi 3,5 juta baris.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tuliskan pernyataan grain dalam satu kalimat jelas sebelum menulis SQL model. 2. Alokasikan biaya header (seperti ongkos kirim atau diskon kupon global) secara proporsional ke level item atau buat tabel fakta terpisah.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika diskon kupon Rp20.000 ditaruh mentah pada setiap 4 item pesanan, penjumlahan <code>SUM(diskon)</code> menghasilkan Rp80.000 (salah 4 kali lipat!). Dengan mengalokasikan proporsional sesuai porsi harga item atau memisahkannya ke fakta header, total tetap tepat Rp20.000. Latihan: Mengapa Kimball menyarankan grain paling atomik (detail transaksi)? Jawaban: Karena data atomik dapat diagregasi ke segala arah ad-hoc yang tidak terduga di masa depan.</p>
  <h4>Batas Cakupan</h4>
  <p>Membahas pemodelan dimensi lapisan penyajian (Gold); normalisasi OLTP 3NF dibahas di Buku 05.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi fondasi Bab 9B–E dan Bab 10.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencampur baris ringkasan bulanan dan baris transaksi harian di dalam satu tabel fakta.</p>
  <p><strong>Sumber:</strong> Kimball &amp; Ross (2013), <em>The Data Warehouse Toolkit</em> (ed. 3), Bab 1 &amp; 19 (<a href="https://www.kimballgroup.com/data-warehouse-business-intelligence-resources/kimball-techniques/dimensional-modeling-techniques/">kimballgroup.com</a>)</p>
  </details>
  <details>
  <summary><h3>B. Star Schema vs Snowflake Schema dan Denormalisasi Dimensi di Warehouse</h3></summary>
  <p><strong>Catatan:</strong> Pemilihan struktur skema penyajian untuk kecepatan kueri BI dan kemudahan pemahaman analis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membandingkan kepraktisan dan kinerja <em>Star Schema</em> terhadap <em>Snowflake Schema</em> pada warehouse kolumnar modern.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Star Schema: tabel fakta di tengah terhubung langsung ke tabel dimensi yang didenormalisasi (1 lompatan join).</li>
    <li>Snowflake Schema: tabel dimensi dinormalisasi menjadi sub-dimensi (mis. <code>dim_produk</code> &rarr; <code>dim_subkategori</code> &rarr; <code>dim_kategori</code>).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada <code>dim_produk</code> berisi 500.000 baris, menormalisasi 50 nama kategori ke tabel terpisah hanya menghemat beberapa MB setelah kompresi kamus, tetapi menambah 2 operasi join di setiap kueri BI.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Ratakan hierarki dimensi (kategori, subkategori, merek) ke dalam satu <code>dim_produk</code> di lapisan Gold. 2. Gunakan Snowflake/outrigger hanya untuk dimensi mini ber-kardinalitas tinggi yang berubah cepat.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Analis BI cukup menulis <code>JOIN dim_produk USING (produk_sk)</code> untuk mengelompokkan omzet per <code>kategori</code> tanpa menelusuri 3 join bertingkat. Latihan: Kapan Snowflake/outrigger masih masuk akal dipakai di Kimball? Jawaban: Ketika sebuah dimensi besar (mis. 50 juta pelanggan) memiliki himpunan atribut demografi berulang yang sangat besar dan sering berubah (pola SCD Tipe 4 mini-dimension).</p>
  <h4>Batas Cakupan</h4>
  <p>Membahas perbandingan Star vs Snowflake khusus lapisan penyajian warehouse.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi Bab 9A dan terhubung ke dimensi bertanggal di Bab 9E.</p>
  <h4>Kesalahan umum</h4>
  <p>Membangun skema 3NF dengan 15 join berantai di lapisan mart BI sehingga dasbor lambat dan rentan bug pengguna.</p>
  <p><strong>Sumber:</strong> Kimball &amp; Ross (2013), <em>The Data Warehouse Toolkit</em> (ed. 3), Bab 1 &amp; 19 (<a href="https://www.kimballgroup.com/data-warehouse-business-intelligence-resources/kimball-techniques/dimensional-modeling-techniques/">kimballgroup.com</a>)</p>
  </details>
  <details>
  <summary><h3>C. Surrogate Key vs Natural Key (dan Hash Key Deterministik di ELT)</h3></summary>
  <p><strong>Catatan:</strong> Mengisolasi gudang data dari perubahan ID sistem sumber dan mendukung riwayat SCD.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membandingkan surrogate key sekuensial dengan surrogate key berbasis hash deterministik (<code>MD5</code>/<code>SHA-256</code>) yang populer di dbt.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Natural key (mis. <code>SKU-001</code> atau <code>user_id</code> aplikasi) bisa bentrok jika perusahaan mengakuisisi sistem lain yang memakai rentang ID sama.</li>
    <li>Pada SCD Tipe 2, satu natural key memiliki banyak baris historis sehingga tidak bisa menjadi Primary Key tabel dimensi—dibutuhkan Surrogate Key unik per versi.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kunci hash 128-bit (seperti MD5 hex 32 karakter atau integer 64-bit dari farm_fingerprint) memungkinkan setiap partisi dimuat paralel tanpa bottleneck generator urutan tunggal.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Selalu sertakan pengenal sistem asal bersama natural key saat membangkitkan surrogate key jika ada potensi multi-sumber. 2. Gunakan hash deterministik di pipeline paralel ELT, atau integer sequence bila penghematan ruang join pada fakta miliaran baris diprioritaskan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dua cabang ERP sama-sama memiliki <code>id_pelanggan = 1001</code>. Dengan membangkitkan surrogate key dari kombinasi <code>('ERP_JKT', '1001')</code> dan <code>('ERP_SBY', '1001')</code>, keduanya terpetakan ke dua surrogate key berbeda tanpa tabrakan. Latihan: Mengapa natural key tidak dapat menjadi Primary Key pada tabel dimensi SCD Tipe 2? Jawaban: Karena satu entitas (natural key sama) memiliki beberapa baris versi riwayat di tabel dimensi tersebut.</p>
  <h4>Batas Cakupan</h4>
  <p>Membahas pemilihan dan pembangkitan surrogate key di warehouse.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi syarat mutlak implementasi SCD Tipe 2 di Bab 10.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan <code>id</code> auto-increment langsung dari satu tabel OLTP sebagai primary key mart multi-sumber.</p>
  <p><strong>Sumber:</strong> Kimball &amp; Ross (2013), <em>The Data Warehouse Toolkit</em> (ed. 3), Bab 1 &amp; 19 (<a href="https://www.kimballgroup.com/data-warehouse-business-intelligence-resources/kimball-techniques/dimensional-modeling-techniques/">kimballgroup.com</a>)</p>
  </details>
  <details>
  <summary><h3>D. Conformed Dimensions dan Enterprise Data Warehouse Bus Matrix</h3></summary>
  <p><strong>Catatan:</strong> Menjaga keseragaman definisi entitas lintas departemen dalam organisasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Merancang <em>Bus Matrix</em> serta berbagi tabel <code>dim_tanggal</code>, <code>dim_pelanggan</code>, dan <code>dim_produk</code> antar-proses bisnis.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Conformed Dimension berarti tabel dimensi yang sama persis dipakai oleh mart Penjualan, Pengiriman, dan Keuangan.</li>
    <li>Memungkinkan teknik <em>Drill-Across</em>: menggabungkan metrik dari dua tabel fakta berbeda (mis. Penjualan vs Retur) melalui dimensi bersama.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika Mart Pemasaran dan Mart Keuangan memakai <code>dim_tanggal</code> yang sama (mis. kalender fiskal 2026 dimulai 1 Jan), kueri <em>drill-across</em> membandingkan belanja iklan vs omzet mingguan selalu selaras.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Buat Bus Matrix organisasi sebelum membangun mart terpisah. 2. Bangun dan kelola dimensi inti (Tanggal, Produk, Pelanggan, Wilayah) di satu folder model Silver/Shared sebelum dikonsumsi seluruh mart Gold.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Tanpa Conformed Dimension, tim Pemasaran mendefinisikan wilayah 'Jabodetabek' mencakup Karawang sementara tim Penjualan tidak, sehingga angka ROI wilayah tidak pernah cocok. Menyatukan <code>dim_wilayah</code> bersama menyelesaikan konflik definisi antar-divisi. Latihan: Apa syarat agar dua tabel fakta dapat digabungkan dengan teknik drill-across? Jawaban: Keduanya harus merujuk pada Conformed Dimension yang sama dan memiliki grain kompatibel saat diagregasi.</p>
  <h4>Batas Cakupan</h4>
  <p>Membahas Conformed Dimensions dan Bus Matrix Kimball.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan standardisasi Bab 6E dengan arsitektur mart enterprise.</p>
  <h4>Kesalahan umum</h4>
  <p>Membiarkan setiap tim departemen membuat tabel <code>dim_produk</code> versinya sendiri dengan definisi kategori berbeda.</p>
  <p><strong>Sumber:</strong> Kimball &amp; Ross (2013), <em>The Data Warehouse Toolkit</em> (ed. 3), Bab 1 &amp; 19 (<a href="https://www.kimballgroup.com/data-warehouse-business-intelligence-resources/kimball-techniques/dimensional-modeling-techniques/">kimballgroup.com</a>)</p>
  </details>
  <details>
  <summary><h3>E. Dimensi Khusus: Dimensi Tanggal (Date Dimension), Degenerate Dimension, dan Junk Dimension</h3></summary>
  <p><strong>Catatan:</strong> Menangani atribut kalender bisnis, nomor dokumen tunggal, serta kumpulan flag boolean kecil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memanfaatkan Date Dimension kaya atribut bisnis Indonesia, Degenerate Dimension (nomor faktur), dan Junk Dimension untuk merapikan tabel fakta.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Date Dimension: tabel statis (mis. 20 tahun = 7.305 baris) memuat hari libur nasional Indonesia, kuartal fiskal, hari kerja, dan akhir pekan.</li>
    <li>Degenerate Dimension: nomor transaksi/faktur disimpan langsung di tabel fakta tanpa tabel dimensi terpisah.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika ada 3 flag dengan masing-masing 2, 4, dan 3 nilai unik, Junk Dimension hanya memiliki 2 &times; 4 &times; 3 = 24 baris kombinasi alih-alih 3 kolom teks lebar berulang di ratusan juta baris fakta.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Bangkitkan tabel <code>dim_tanggal</code> lengkap beserta kalender libur nasional Indonesia. 2. Simpan nomor resi/faktur sebagai kolom langsung di fakta (Degenerate). 3. Gabungkan flag terpisah yang kecil ke Junk Dimension jika tabel fakta terlalu lebar.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Analisis penjualan ritel menanyakan perbandingan omzet 'Hari Libur Nasional vs Hari Kerja Biasa'. Berkat kolom <code>is_hari_libur_nasional</code> di <code>dim_tanggal</code>, analis cukup memfilter satu boolean tanpa menulis logika tanggal rumit di BI. Latihan: Mengapa nomor struk kasir disebut Degenerate Dimension? Jawaban: Karena ia berperan sebagai pengelompok/identitas dokumen tanpa memiliki atribut deskriptif lain yang layak dibuatkan tabel dimensi tersendiri.</p>
  <h4>Batas Cakupan</h4>
  <p>Membahas pola dimensi khusus Kimball untuk warehouse.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi desain Star Schema Bab 9A–B.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengandalkan fungsi <code>EXTRACT(DOW FROM tanggal)</code> saja di BI tanpa tabel <code>dim_tanggal</code> sehingga hari libur nasional dan kalender fiskal tidak pernah terakomodasi.</p>
  <p><strong>Sumber:</strong> Kimball &amp; Ross (2013), <em>The Data Warehouse Toolkit</em> (ed. 3), Bab 1 &amp; 19 (<a href="https://www.kimballgroup.com/data-warehouse-business-intelligence-resources/kimball-techniques/dimensional-modeling-techniques/">kimballgroup.com</a>)</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Slowly Changing Dimensions (SCD Tipe 1, 2, 3, dan 6) serta Tabel Fakta</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas strategi pelacakan perubahan atribut dimensi dari waktu ke waktu (SCD) serta tiga jenis tabel fakta utama dalam pipeline gudang data.</p>
  <details>
  <summary><h3>A. SCD Tipe 0 dan Tipe 1 (Retain Original vs Overwrite) serta Kapan Memakainya</h3></summary>
  <p><strong>Catatan:</strong> Menangani atribut statis dan atribut yang perubahannya boleh menimpa nilai lama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menentukan kapan nilai baru langsung menimpa nilai lama (SCD Tipe 1) seperti koreksi salah ketik atau perubahan nama tanpa kebutuhan sejarah.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>SCD Tipe 0 (Retain Original): nilai tidak pernah diubah setelah pertama kali masuk (mis. tanggal lahir, tanggal registrasi awal).</li>
    <li>SCD Tipe 1 (Overwrite): memperbarui atribut langsung pada baris dimensi yang ada dengan <code>MERGE ... WHEN MATCHED THEN UPDATE</code>.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika nama kategori 'Elektronick' diperbaiki menjadi 'Elektronik' dengan SCD Tipe 1, 100% baris penjualan tahun lalu otomatis terkelompok ke 'Elektronik' tanpa perlu tabel versi ganda.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Gunakan Tipe 0 untuk atribut abadi. 2. Gunakan Tipe 1 untuk perbaikan salah ketik atau atribut yang tidak butuh analisis historis.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Alamat email pelanggan diperbarui lewat Tipe 1 karena tim CRM selalu mengirim email ke alamat aktif terbaru dan tidak pernah menganalisis omzet berdasarkan email lama. Latihan: Mengapa SCD Tipe 1 salah jika dipakai untuk kolom <code>kota_cabang</code> sales yang berpindah kota tiap kuartal? Jawaban: Karena seluruh penjualan sales tersebut di kuartal lalu akan tercatat seolah-olah terjadi di kota barunya.</p>
  <h4>Batas Cakupan</h4>
  <p>Membahas SCD Tipe 0 dan 1; SCD pelacakan riwayat dibahas di Bab 10B–C.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi langkah awal sebelum SCD Tipe 2 di Bab 10B.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai SCD Tipe 1 pada seluruh kolom dimensi karena lebih mudah dikodekan, lalu kehilangan sejarah perubahan segmen pelanggan.</p>
  <p><strong>Sumber:</strong> Kimball &amp; Ross (2013), <em>The Data Warehouse Toolkit</em> (ed. 3), Bab 1 &amp; 19 (<a href="https://www.kimballgroup.com/data-warehouse-business-intelligence-resources/kimball-techniques/dimensional-modeling-techniques/">kimballgroup.com</a>)</p>
  </details>
  <details>
  <summary><h3>B. SCD Tipe 2 (Pelacakan Riwayat Penuh): valid_from, valid_to, is_current, dan Hash Diff</h3></summary>
  <p><strong>Catatan:</strong> Menyimpan versi historis lengkap setiap perubahan atribut dimensi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengimplementasikan pipeline SCD Tipe 2 secara idempoten dengan menutup versi lama (<code>valid_to</code>, <code>is_current = false</code>) dan menyisipkan versi baru.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kolom wajib SCD Tipe 2: <code>surrogate_key</code>, <code>natural_key</code>, <code>valid_from</code>, <code>valid_to</code>, <code>is_current</code>, dan <code>attr_hash</code>.</li>
    <li>Membandingkan <code>attr_hash</code> seluruh kolom terlacak mempercepat deteksi perubahan tanpa menulis puluhan klausa <code>OR col_a IS DISTINCT FROM ...</code>.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika 100.000 pelanggan mengalami rata-rata 0,5 perubahan segmen per tahun selama 4 tahun, ukuran tabel SCD Tipe 2 menjadi 100.000 &times; (1 + 4 &times; 0,5) = 300.000 baris (3 kali ukuran awal).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pisahkan daftar kolom yang memicu versi baru (Tipe 2) dari kolom yang hanya butuh overwrite (Tipe 1). 2. Tutup baris lama dengan <code>valid_to = t_ubah</code> dan sisipkan baris baru dengan <code>valid_from = t_ubah, valid_to = '9999-12-31', is_current = true</code>.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pelanggan C-10 pindah dari tier <code>'Silver'</code> ke <code>'Gold'</code> pada <code>2026-12-15</code>. Pipeline menutup baris <code>sk=501</code> (<code>valid_to='2026-12-15', is_current=false</code>) dan menyisipkan <code>sk=892</code> (<code>tier='Gold', valid_from='2026-12-15', valid_to='9999-12-31', is_current=true</code>). Latihan: Kapan strategi <code>check</code> di <code>dbt snapshot</code> lebih aman dibanding strategi <code>timestamp</code>? Jawaban: Saat tabel sumber tidak memiliki kolom <code>updated_at</code> yang andal.</p>
  <h4>Batas Cakupan</h4>
  <p>Membahas desain dan implementasi batch SCD Tipe 2.</p>
  <h4>Keterkaitan</h4>
  <p>Berkaitan erat dengan As-Of Join Bab 7C dan dbt snapshot.</p>
  <h4>Kesalahan umum</h4>
  <p>Memperbarui baris lama dan menyisipkan baris baru tanpa jaminan transaksi/atomik sehingga sejenak ada dua baris dengan <code>is_current = true</code>.</p>
  <p><strong>Sumber:</strong> dbt Labs, <em>dbt Developer Hub: Snapshots</em> (<a href="https://docs.getdbt.com/docs/build/snapshots">docs.getdbt.com</a>)</p>
  </details>
  <details>
  <summary><h3>C. SCD Tipe 3 (Kolom Sebelumnya) dan SCD Tipe 6 (Hybrid Tipe 1 + 2 + 3)</h3></summary>
  <p><strong>Catatan:</strong> Menangani kasus pelacakan nilai sebelumnya secara ringkas atau hibrida.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memilih SCD Tipe 3 untuk perbandingan 'nilai saat ini vs sebelum restrukturisasi' dan SCD Tipe 6 untuk laporan yang butuh keduanya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>SCD Tipe 3: menambahkan kolom baru <code>wilayah_sebelumnya</code> di baris yang sama; hanya menyimpan 1 perubahan terakhir (tanpa ledakan baris).</li>
    <li>SCD Tipe 6 (1 + 2 + 3 = 6): memakai struktur baris SCD Tipe 2 (berbagai versi historis) ditambah kolom <code>nilai_saat_ini</code> yang di-overwrite di semua baris versi entitas (Tipe 1) serta kolom historis (Tipe 2/3).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Dengan SCD Tipe 6 pada <code>dim_sales</code>, 1 baris fakta tahun lalu bisa dikelompokkan berdasarkan <code>tim_historis</code> (saat transaksi terjadi) atau <code>tim_saat_ini</code> (struktur organisasi hari ini) tanpa join tambahan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Gunakan Tipe 3 hanya untuk perubahan sesekali seperti reorganisasi wilayah tahunan. 2. Gunakan Tipe 6 bila manajemen sering membandingkan kinerja historis di bawah dua sudut pandang sekaligus.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Bank melakukan pemekaran wilayah cabang pada Januari 2026. Dengan kolom <code>wilayah_saat_ini</code> (Tipe 1 overwrite ke semua versi) dan <code>wilayah_historis</code> (Tipe 2), direksi dapat melaporkan omzet 2025 dengan pembagian wilayah baru maupun wilayah lama secara bersamaan. Latihan: Mengapa SCD Tipe 3 tidak cocok jika suatu atribut berubah 12 kali dalam setahun? Jawaban: Karena Tipe 3 hanya menyimpan nilai terkini dan 1 nilai sebelumnya sehingga 10 riwayat tengah hilang.</p>
  <h4>Batas Cakupan</h4>
  <p>Membahas variasi SCD Tipe 3 dan Tipe 6 menurut Kimball.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi Bab 10A–B.</p>
  <h4>Kesalahan umum</h4>
  <p>Memaksa memakai SCD Tipe 2 murni ketika manajemen sebenarnya hanya butuh satu kali perbandingan pra/pasca-restrukturisasi (Tipe 3).</p>
  <p><strong>Sumber:</strong> Kimball &amp; Ross (2013), <em>The Data Warehouse Toolkit</em> (ed. 3), Bab 1 &amp; 19 (<a href="https://www.kimballgroup.com/data-warehouse-business-intelligence-resources/kimball-techniques/dimensional-modeling-techniques/">kimballgroup.com</a>)</p>
  </details>
  <details>
  <summary><h3>D. Tiga Jenis Tabel Fakta: Transaction, Periodic Snapshot, dan Accumulating Snapshot</h3></summary>
  <p><strong>Catatan:</strong> Memilih model tabel fakta sesuai karakteristik proses bisnis dan pola pembaruan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membedakan tabel fakta transaksi (append), snapshot periodik (harian/bulanan), dan snapshot akumulatif (siklus hidup pesanan).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Transaction Fact: 1 baris per kejadian diskrit (mis. transaksi kasir); bersifat insert-only setelah selesai.</li>
    <li>Periodic Snapshot: 1 baris per entitas per interval tetap (mis. saldo rekening akhir hari tiap nasabah setiap malam); mendukung pelaporan tren meski tidak ada aktivitas.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk 100.000 pesanan dengan rata-rata waktu kirim 3 hari, Accumulating Snapshot berisi tepat 100.000 baris yang masing-masing di-update rata-rata 4 kali hingga selesai, memudahkan perhitungan SLA pengiriman <code>tgl_kirim - tgl_bayar</code> dalam satu baris.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Gunakan Transaction Fact untuk analisis event mentah. 2. Gunakan Periodic Snapshot untuk saldo/stok/retensi berkala. 3. Gunakan Accumulating Snapshot untuk pelacakan bottleneck SLA proses.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: E-commerce mengukur rata-rata durasi 'Bayar &rarr; Kemas &rarr; Kirim &rarr; Terima' dari 500.000 pesanan menggunakan <code>fct_siklus_pesanan</code> (Accumulating Snapshot) dengan satu kueri <code>AVG(tgl_kirim - tgl_bayar)</code> tanpa self-join mahal atas tabel log status. Latihan: Jenis fakta manakah yang tetap mencatat baris untuk produk bersaldo 50 unit yang sama sekali tidak terjual sepanjang hari? Jawaban: Periodic Snapshot Fact.</p>
  <h4>Batas Cakupan</h4>
  <p>Membahas tiga arsitektur tabel fakta utama dalam pipeline ETL.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan pemodelan fakta dengan strategi <code>MERGE</code> Bab 11.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencoba menghitung durasi antar-tahap pesanan langsung dari tabel log transaksi jutaan baris di dasbor BI alih-alih memakai Accumulating Snapshot.</p>
  <p><strong>Sumber:</strong> Kimball &amp; Ross (2013), <em>The Data Warehouse Toolkit</em> (ed. 3), Bab 1 &amp; 19 (<a href="https://www.kimballgroup.com/data-warehouse-business-intelligence-resources/kimball-techniques/dimensional-modeling-techniques/">kimballgroup.com</a>)</p>
  </details>
  <details>
  <summary><h3>E. Factless Fact Tables dan Bridge Tables untuk Dimensi Bernilai Jamak</h3></summary>
  <p><strong>Catatan:</strong> Menangani peristiwa tanpa ukuran numerik dan relasi banyak-ke-banyak di Star Schema.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Merancang <em>Factless Fact Table</em> (kehadiran, kelayakan promo) serta <em>Bridge Table</em> berbobot untuk menghindari penghitungan ganda.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Factless Fact Table: mencatat peristiwa yang tidak punya metrik angka (mis. absensi mahasiswa, daftar produk dalam promo) dan biasanya bernilai indikator <code>1</code>.</li>
    <li>Bridge Table: menghubungkan 1 baris fakta ke banyak anggota dimensi (mis. 1 rekening bank dimiliki 2 nasabah, atau 1 transaksi memakai 2 label kategori).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Rekening #500 bersaldo Rp10.000.000 dimiliki bersama oleh Nasabah A (bobot 0,5) dan Nasabah B (bobot 0,5). Agregasi berbobot menghasilkan total Rp5.000.000 + Rp5.000.000 = Rp10.000.000 (bebas double-counting!).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Gunakan Factless Fact untuk analisis 'apa yang tidak terjadi' (mis. produk promo yang tidak laku). 2. Gunakan Bridge Table dengan kolom <code>weighting_factor</code> untuk relasi many-to-many.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Menemukan daftar produk promo yang nol penjualan dilakukan dengan <code>fct_promo_produk LEFT JOIN fct_penjualan</code> (Factless Fact - Transaction Fact). Latihan: Apa dampak jika Bridge Table rekening-nasabah tanpa bobot langsung di-join saat menghitung total aset bank? Jawaban: Rekening milik bersama 2 orang akan terhitung dua kali lipat.</p>
  <h4>Batas Cakupan</h4>
  <p>Membahas Factless Fact dan Bridge Table dalam Star Schema.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi bab pemodelan dimensi sebelum tahap pemuatan Bab 11.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggabungkan tabel fakta langsung ke relasi many-to-many tanpa bridge table berbobot atau peringatan double-counting.</p>
  <p><strong>Sumber:</strong> Kimball &amp; Ross (2013), <em>The Data Warehouse Toolkit</em> (ed. 3), Bab 1 &amp; 19 (<a href="https://www.kimballgroup.com/data-warehouse-business-intelligence-resources/kimball-techniques/dimensional-modeling-techniques/">kimballgroup.com</a>)</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Pemuatan ke Data Warehouse: Bulk Load (COPY), MERGE/Upsert, dan Partition Swap</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas strategi pemuatan fisik data berkecepatan tinggi ke warehouse (PostgreSQL, Snowflake, BigQuery), pola MERGE deterministik, dan publikasi atomik tanpa downtime.</p>
  <details>
  <summary><h3>A. Bulk Loading via Object Storage (COPY INTO / LOAD DATA) vs INSERT Baris-per-Baris</h3></summary>
  <p><strong>Catatan:</strong> Perbedaan throughput antara pemuatan massal file terkompresi dan sisip SQL standar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menggunakan perintah bulk loader natif (<code>COPY INTO</code>, <code>bq load</code>, <code>COPY FROM</code>) dari S3/GCS dibanding <code>INSERT VALUES</code>.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li><code>INSERT INTO ... VALUES</code> lewat koneksi JDBC mengirim paket baris kecil berulang kali dengan overhead parsing dan transaksi sangat tinggi.</li>
    <li>Bulk Load membaca paralel banyak file Parquet/CSV langsung dari object storage menggunakan worker warehouse.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Memuat 10 juta baris (1,2 GB Parquet): <code>INSERT</code> batch JDBC 1.000 baris/call memakan ~45 menit, sedangkan <code>COPY INTO</code> dari S3/GCS selesai dalam ~35 detik (77 kali lebih cepat).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tulis hasil ekstraksi ke berkas Parquet/CSV terpartisi di S3/GCS. 2. Panggil perintah bulk load natif warehouse untuk menarik file secara paralel.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pipeline mengganti skrip Python <code>psycopg2.executemany</code> (38 menit untuk 5 juta baris) dengan unggah ke GCS + perintah <code>LOAD DATA</code> / <code>COPY</code> (40 detik). Latihan: Mengapa warehouse cloud seperti Snowflake dan BigQuery mengenakan biaya rendah atau nol untuk batch load dari bucket cloud dibanding streaming insert API? Jawaban: Karena pemuatan batch file besar diproses asinkron dan langsung membentuk blok kolumnar padat tanpa fragmentasi mikro.</p>
  <h4>Batas Cakupan</h4>
  <p>Membahas pemuatan batch ke warehouse; streaming insert API dibahas di Buku 14.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan ukuran file optimal Bab 4C dengan teknik pemuatan tabel.</p>
  <h4>Kesalahan umum</h4>
  <p>Memuat jutaan baris ke cloud data warehouse memakai loop <code>INSERT INTO ... VALUES</code> lewat Python.</p>
  <p><strong>Sumber:</strong> Snowflake Documentation, <em>SQL Reference: COPY INTO &lt;table&gt;</em> (<a href="https://docs.snowflake.com/en/sql-reference/sql/copy-into-table">docs.snowflake.com</a>)</p>
  </details>
  <details>
  <summary><h3>B. Pola Staging-to-Target MERGE (Upsert) dan Pencegahan Nondeterministik Error</h3></summary>
  <p><strong>Catatan:</strong> Menggabungkan data baru dan pembaruan dalam satu pernyataan SQL atomik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menulis pernyataan <code>MERGE INTO</code> yang deterministik dengan menjamin sumber staging unik per kunci pencocokan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li><code>MERGE INTO target USING source ON target.id = source.id WHEN MATCHED THEN UPDATE ... WHEN NOT MATCHED THEN INSERT ...</code>.</li>
    <li>Jika tabel <code>source</code> memiliki 2 baris dengan <code>id</code> sama yang cocok dengan 1 baris <code>target</code>, Snowflake/BigQuery melempar error nondeterministik!</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Menambahkan predikat partisi <code>ON target.event_date &gt;= CURRENT_DATE - 3 AND target.id = source.id</code> memangkas pemindaian tabel target 1.000 hari menjadi hanya 3 hari (hemat 99,7% biaya scan).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pastikan <code>source</code> tepat 1 baris per kunci match. 2. Batasi rentang partisi <code>target</code> pada kondisi <code>ON</code> atau lewat sub-seleksi <code>WHEN MATCHED</code>. 3. Tambahkan kondisi <code>IS DISTINCT FROM</code> sebelum <code>UPDATE</code> agar baris yang tidak berubah tidak ditulis ulang.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: <code>MERGE INTO fct_orders t USING stg_dedup s ON t.order_date &gt;= '2026-12-14' AND t.order_id = s.order_id WHEN MATCHED AND t.updated_at &lt; s.updated_at THEN UPDATE ... WHEN NOT MATCHED THEN INSERT ...;</code> memproses 50.000 pembaruan hanya dengan memindai 3 partisi terakhir. Latihan: Mengapa menambahkan syarat <code>t.updated_at &lt; s.updated_at</code> penting pada klausa <code>WHEN MATCHED</code>? Jawaban: Untuk mencegah penulisan ulang baris yang sama atau penimpaan oleh data lebih lama.</p>
  <h4>Batas Cakupan</h4>
  <p>Membahas pemakaian <code>MERGE</code> pada warehouse analitik.</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan deduplikasi Bab 6D dan prinsip partisi Bab 5C.</p>
  <h4>Kesalahan umum</h4>
  <p>Menjalankan <code>MERGE INTO tabel_10TB USING batch_harian ON t.id = s.id</code> tanpa filter partisi sehingga seluruh 10 TB tabel target dipindai setiap jam.</p>
  <p><strong>Sumber:</strong> Snowflake Documentation, <em>SQL Reference: MERGE</em> (<a href="https://docs.snowflake.com/en/sql-reference/sql/merge">docs.snowflake.com</a>)</p>
  </details>
  <details>
  <summary><h3>C. Strategi Delete-Write (Truncate-Partition + Insert) untuk Idempotensi Maksimal</h3></summary>
  <p><strong>Catatan:</strong> Alternatif MERGE yang lebih cepat ketika hampir seluruh isi partisi harian diperbarui.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membandingkan biaya dan kesederhanaan pola <em>Delete-Write</em> (atau <code>INSERT OVERWRITE</code>) per partisi terhadap <code>MERGE</code>.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pada tabel berpartisi waktu, jika > 20–30% baris dalam satu partisi tanggal berubah, menghapus lalu menulis ulang partisi tersebut jauh lebih cepat dan bersih daripada <code>MERGE</code>.</li>
    <li>Bungkus <code>DELETE FROM target WHERE event_date = '2026-12-16'; INSERT INTO target ...</code> dalam satu transaksi (atau pakai <code>INSERT OVERWRITE</code> / BigQuery partition decorator).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika partisi tanggal <code>2026-12-16</code> berukuran 2 GB dan 80% barisnya berubah, <code>MERGE</code> melakukan pencocokan join mahal lalu menulis ulang file kolumnar; <code>INSERT OVERWRITE</code> partisi selesai 3–4 kali lebih cepat tanpa join.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pilih <code>Delete-Write</code> per partisi bila unit pemrosesan berbatas partisi tanggal lengkap. 2. Gunakan transaksi atomik atau tabel bayangan agar pembaca BI tidak pernah melihat partisi kosong di tengah proses.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pipeline harian menghitung ulang penuh 3 hari terakhir pada <code>mart_ringkas_harian</code> dengan perintah atomik <code>DELETE WHERE tgl &gt;= '2026-12-14'; INSERT INTO mart_ringkas_harian ...;</code> di dalam <code>BEGIN ... COMMIT</code>. Latihan: Apa bahaya menjalankan <code>DELETE</code> lalu <code>INSERT</code> tanpa transaksi atomik di sistem yang sedang dibaca pengguna? Jawaban: Pengguna yang menjalankan kueri tepat di antara <code>DELETE</code> dan <code>INSERT</code> akan melihat data kosong (0 baris).</p>
  <h4>Batas Cakupan</h4>
  <p>Membahas pola Delete-Write / Insert Overwrite per partisi.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi <code>MERGE</code> (Bab 11B) dan menjadi dasar strategi dbt di Bab 12C.</p>
  <h4>Kesalahan umum</h4>
  <p>Menjalankan <code>DELETE</code> dan <code>INSERT</code> terpisah tanpa blok transaksi atau swap atomik di jam kerja analis.</p>
  <p><strong>Sumber:</strong> dbt Labs, <em>dbt Developer Hub: Materializations &amp; Incremental Models</em> (<a href="https://docs.getdbt.com/best-practices/materializations/4-incremental-models">docs.getdbt.com</a>)</p>
  </details>
  <details>
  <summary><h3>D. Publikasi Atomik: Blue-Green Table Swap, View Switch, dan Zero-Downtime Load</h3></summary>
  <p><strong>Catatan:</strong> Menyembunyikan proses pemuatan panjang dari pengguna dasbor BI.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menerapkan pola <em>Stage-Audit-Publish (WAP)</em> dengan menukar nama tabel bayangan atau mengarahkan view secara atomik setelah tes mutu lulus.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pola Write-Audit-Publish (WAP): (1) Write ke tabel sementara <code>mart_orders__staging</code>; (2) Audit semua tes keunikan, null, dan rekonsiliasi; (3) Publish lewat <code>ALTER TABLE ... SWAP WITH ...</code> (Snowflake) atau <code>CREATE OR REPLACE VIEW</code> (atomik dalam 1 ms).</li>
    <li>Jika langkah Audit gagal, tabel produksi lama tetap utuh dan tidak pernah tercemar data cacat!</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pembaruan mart memakan 12 menit, namun operasi pertukaran penunjuk (<code>SWAP</code> atau <code>VIEW</code>) selesai dalam &lt; 10 ms tanpa ada satu pun kueri BI yang membaca data setengah jadi atau data gagal audit.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Bangun hasil di tabel bayangan/staging berakhiran <code>__tmp</code> atau cabang tabel Lakehouse. 2. Jalankan gerbang uji kualitas &amp; rekonsiliasi. 3. Lakukan swap atomik hanya jika 100% tes lulus.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Model <code>mart_keuangan</code> selesai dibangun di <code>mart_keuangan__next</code>, lalu tes rekonsiliasi menemukan selisih Rp50 juta karena sumber telat. Pipeline berhenti sebelum swap sehingga dasbor direksi tetap menampilkan data kemarin yang valid sambil memicu alert. Latihan: Mengapa menimpa langsung tabel produksi lalu menjalankan tes setelahnya kurang aman dibanding pola Write-Audit-Publish? Jawaban: Karena selama jeda antara selesai load dan gagal tes, pengguna BI bisa terlanjur membaca dan mengambil keputusan dari data yang rusak.</p>
  <h4>Batas Cakupan</h4>
  <p>Membahas pola Write-Audit-Publish dan atomic swap saat pemuatan.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan pengujian Bab 13 dengan rilis aman Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Memperbarui tabel mart produksi secara langsung sebelum menjalankan uji kualitas dan rekonsiliasi.</p>
  <p><strong>Sumber:</strong> Kimball &amp; Ross (2013), <em>The Data Warehouse Toolkit</em> (ed. 3), Bab 1 &amp; 19 (<a href="https://www.kimballgroup.com/data-warehouse-business-intelligence-resources/kimball-techniques/dimensional-modeling-techniques/">kimballgroup.com</a>)</p>
  </details>
  <details>
  <summary><h3>E. Penataan Clustering, Sort Key, dan Pemeliharaan Tabel Kolumnar</h3></summary>
  <p><strong>Catatan:</strong> Mengoptimalkan tata letak mikro-partisi warehouse pasca-pemuatan agar kueri tetap kencang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memilih kolom clustering (maksimal 2–4 kolom berurutan) dan memahami degradasi kluster akibat <code>MERGE</code> berulang.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Warehouse kolumnar (Snowflake micro-partitions, BigQuery clustering) melacak nilai <code>min/max</code> tiap blok; jika baris tersimpan acak setelah banyak <code>MERGE</code>, pruning gagal.</li>
    <li>Urutkan (<code>ORDER BY</code> / <code>CLUSTER BY</code>) berdasarkan kolom yang paling sering dipakai memfilter atau <code>JOIN</code> (mis. <code>event_date, tenant_id</code>).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Menambahkan <code>CLUSTER BY (tenant_id)</code> di atas partisi harian pada tabel 5 TB membuat kueri untuk 1 tenant besar hanya memindai 120 MB blok terkait alih-alih seluruh 15 GB partisi hari tersebut (reduksi I/O 99,2%).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Urutkan data berdasarkan kolom filter paling selektif saat menyisipkan batch. 2. Batasi <code>CLUSTER BY</code> pada 1–3 kolom utama. 3. Pantau kedalaman pengelompokan (clustering depth) setelah operasi <code>MERGE</code> intensif.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dasbor SaaS memfilter berdasarkan <code>id_toko</code>; setelah menambah <code>CLUSTER BY (id_toko)</code> pada tabel fakta berpartisi tanggal, rata-rata waktu kueri dasbor toko turun dari 6,5 detik menjadi 0,7 detik. Latihan: Mengapa kolom bertipe UUID acak di posisi pertama <code>CLUSTER BY</code> tidak efektif bila analis selalu memfilter berdasarkan tanggal dan negara? Jawaban: Karena UUID acak menyebarkan tanggal dan negara secara merata ke seluruh blok sehingga min/max pruning tidak bekerja.</p>
  <h4>Batas Cakupan</h4>
  <p>Membahas optimasi tata letak fisik pasca-load di warehouse kolumnar.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi Bab 5C dan meningkatkan performa kueri BI Bab 16.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengurutkan tabel saat load berdasarkan kolom yang tidak pernah dipakai di klausa <code>WHERE</code> atau <code>JOIN</code>.</p>
  <p><strong>Sumber:</strong> Snowflake Documentation, <em>Micro-partitions &amp; Data Clustering</em> (<a href="https://docs.snowflake.com/en/user-guide/tables-clustering-micropartitions">docs.snowflake.com</a>)</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Transformasi SQL Terkelola dengan dbt: Model, Materialisasi (View, Table, Incremental, Ephemeral), dan Jinja</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas penggunaan dbt (data build tool) untuk mengelola transformasi lapisan T dalam ELT, pemilihan strategi materialisasi, serta templating Jinja/macro yang modular.</p>
  <details>
  <summary><h3>A. Arsitektur Proyek dbt: Sources, Staging, Intermediate, Marts, dan Fungsi ref()/source()</h3></summary>
  <p><strong>Catatan:</strong> Struktur direktori dan resolusi graf dependensi otomatis di dbt.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menggunakan <code>{{ source() }}</code> dan <code>{{ ref() }}</code> agar dbt membangun DAG transformasi dan memisahkan skema pengembangan vs produksi secara otomatis.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Fungsi <code>{{ source('raw', 'orders') }}</code> mengikat tabel eksternal Bronze; <code>{{ ref('stg_orders') }}</code> mengikat model dbt lain.</li>
    <li>dbt secara otomatis mengompilasi urutan eksekusi topologis berdasarkan pemanggilan <code>ref()</code>.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Dalam proyek berisi 80 model SQL yang saling terhubung lewat <code>ref()</code>, mengubah satu skema target di <code>profiles.yml</code> dari <code>prod</code> ke <code>dev_budi</code> mengarahkan seluruh 80 model ke sandbox pengembang tanpa mengubah satu baris SQL pun.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Jangan pernah menulis nama tabel skema secara hardcode (mis. <code>prod.stg_orders</code>); selalu pakai <code>ref()</code> atau <code>source()</code>. 2. Jaga model <code>staging</code> tetap 1:1 dengan sumbernya (tanpa join lintas sumber).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Model <code>fct_orders.sql</code> merujuk <code>{{ ref('int_orders_enriched') }}</code>, yang merujuk <code>{{ ref('stg_app__orders') }}</code>. Saat menjalankan <code>dbt run -s +fct_orders</code>, dbt otomatis membangun seluruh rantai hulu secara berurutan. Latihan: Apa akibatnya jika analis menulis <code>FROM analytics.stg_orders</code> secara hardcode alih-alih <code>{{ ref('stg_orders') }}</code>? Jawaban: dbt tidak mengetahui dependensi tersebut sehingga bisa mengeksekusi <code>fct_orders</code> sebelum <code>stg_orders</code> selesai, dan pengembang tak sengaja membaca data produksi saat testing di dev.</p>
  <h4>Batas Cakupan</h4>
  <p>Membahas arsitektur dan konvensi proyek dbt; pengujian dbt dibahas di Bab 13.</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan arsitektur Medallion Bab 5A ke dalam struktur proyek SQL modern.</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis nama skema dan tabel secara statis di dalam model dbt sehingga DAG lineage terputus.</p>
  <p><strong>Sumber:</strong> dbt Labs, <em>dbt Developer Hub: Materializations &amp; Incremental Models</em> (<a href="https://docs.getdbt.com/best-practices/materializations/4-incremental-models">docs.getdbt.com</a>)</p>
  </details>
  <details>
  <summary><h3>B. Empat Materialisasi Utama dbt: View, Table, Incremental, dan Ephemeral</h3></summary>
  <p><strong>Catatan:</strong> Menyeimbangkan biaya penyimpanan, waktu build, dan kecepatan kueri BI.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memilih tipe materialisasi yang tepat untuk setiap lapisan (staging, intermediate, mart).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li><code>view</code>: tidak menyimpan data fisik (menjalankan SQL saat dibaca); cocok untuk lapisan <code>staging</code> ringan agar cepat di-build.</li>
    <li><code>table</code>: membangun ulang seluruh tabel fisik (<code>CREATE TABLE AS</code>); cocok untuk <code>marts</code> berukuran kecil–menengah agar kueri BI sangat cepat.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika tabel mart ber-materialisasi <code>view</code> di atas 5 lapis join memakan 25 detik per klik dasbor (200 klik/hari = 5.000 detik komputasi), mengubahnya ke <code>table</code> (build 40 detik sekali pagi) memangkas waktu klik dasbor menjadi 0,5 detik.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Mulai dengan <code>view</code> untuk staging. 2. Gunakan <code>ephemeral</code> hanya jika model dipakai 1–2 hilir (terlalu banyak ephemeral membuat CTE raksasa sulit di-debug). 3. Pakai <code>table</code> atau <code>incremental</code> untuk mart BI.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Model <code>stg_pelanggan</code> di-set sebagai <code>view</code> (build 0,2 detik), model pembantu <code>int_pelanggan_alamat</code> di-set <code>ephemeral</code>, dan model akhir <code>dim_pelanggan</code> di-set <code>table</code> agar BI cepat membaca. Latihan: Mengapa materialisasi <code>ephemeral</code> tidak cocok untuk model berat yang dirujuk oleh 10 model hilir berbeda? Jawaban: Karena CTE akan dieksekusi ulang 10 kali terpisah pada setiap model hilir yang memakainya.</p>
  <h4>Batas Cakupan</h4>
  <p>Membahas perbandingan empat materialisasi bawaan dbt.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan strategi penyimpanan Bab 1D dengan implementasi dbt.</p>
  <h4>Kesalahan umum</h4>
  <p>Membuat seluruh model dari staging hingga mart bertipe <code>table</code> sehingga data tersalin berulang kali tanpa perlu, atau semuanya <code>view</code> sehingga BI melambat.</p>
  <p><strong>Sumber:</strong> dbt Labs, <em>dbt Developer Hub: Materializations &amp; Incremental Models</em> (<a href="https://docs.getdbt.com/best-practices/materializations/4-incremental-models">docs.getdbt.com</a>)</p>
  </details>
  <details>
  <summary><h3>C. Model Incremental dbt: is_incremental(), unique_key, dan Strategi Merge vs Insert Overwrite</h3></summary>
  <p><strong>Catatan:</strong> Membangun tabel ratusan juta baris tanpa membangun ulang dari awal setiap hari.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengonfigurasi blok <code>{% if is_incremental() %}</code>, <code>unique_key</code>, lookback window, dan kapan menjalankan <code>--full-refresh</code>.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Blok <code>{% if is_incremental() %}</code> hanya disuntikkan dbt ketika tabel target sudah ada di database dan flag <code>--full-refresh</code> tidak dipakai.</li>
    <li>Gunakan lookback window (mis. <code>&gt;= (SELECT MAX(updated_at) - INTERVAL '3 days' FROM {{ this }})</code>) untuk menangkap fakta terlambat (Bab 7E).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Model fakta 1 miliar baris (3 tahun) dengan 1 juta baris baru/hari: materialisasi <code>table</code> memindai 1 miliar baris setiap hari; <code>incremental</code> dengan partisi + lookback 3 hari hanya memindai ~3 juta baris (reduksi komputasi 99,7%).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Mulai dengan <code>table</code> sampai waktu build menjadi masalah nyata. 2. Gunakan <code>insert_overwrite</code> berbasis kolom partisi bila didukung warehouse (BigQuery/Spark). 3. Jalankan <code>dbt run --full-refresh</code> berkala atau saat logika kolom berubah.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Model <code>fct_events</code> memakai <code>config(materialized='incremental', incremental_strategy='insert_overwrite', partition_by={'field': 'event_date', 'data_type': 'date'})</code> dengan filter <code>{% if is_incremental() %} WHERE event_date &gt;= DATE_SUB(CURRENT_DATE(), INTERVAL 3 DAY) {% endif %}</code>. Setiap malam hanya 3 partisi terakhir yang dihitung ulang bersih. Latihan: Apa yang terjadi jika Anda menambah kolom baru ke model <code>incremental</code> tanpa memakai <code>--full-refresh</code> atau <code>on_schema_change</code>? Jawaban: Kolom baru tidak otomatis ditambahkan ke tabel fisik yang sudah ada sehingga <code>MERGE/INSERT</code> gagal atau mengabaikan kolom baru tersebut.</p>
  <h4>Batas Cakupan</h4>
  <p>Membahas konfigurasi model inkremental di dbt.</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan konsep lookback Bab 7E dan strategi pemuatan Bab 11B–C.</p>
  <h4>Kesalahan umum</h4>
  <p>Memfilter inkremental murni dengan <code>WHERE updated_at &gt; (SELECT MAX(updated_at) FROM {{ this }})</code> tanpa lookback window pada data yang bisa terlambat.</p>
  <p><strong>Sumber:</strong> dbt Labs, <em>dbt Developer Hub: Materializations &amp; Incremental Models</em> (<a href="https://docs.getdbt.com/best-practices/materializations/4-incremental-models">docs.getdbt.com</a>)</p>
  </details>
  <details>
  <summary><h3>D. Modularitas dengan Jinja, Macro, dan Paket Komunitas (dbt_utils)</h3></summary>
  <p><strong>Catatan:</strong> Menghilangkan duplikasi pola SQL berulang di puluhan model.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menulis macro Jinja yang dapat dipakai ulang serta memanfaatkan paket standar seperti <code>dbt_utils</code>.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Macro Jinja bertindak sebagai fungsi pembuat fragmen SQL pada waktu kompilasi (mis. konversi kurs atau normalisasi nomor telepon).</li>
    <li>Loop Jinja (<code>{% for metode in ['tunai', 'kartu', 'qris'] %}</code>) menghasilkan kolom pivot secara dinamis tanpa salah ketik.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Satu macro <code>rupiah_dari_sen('kolom')</code> menggantikan penulisan manual <code>ROUND(CAST(kolom AS NUMERIC) / 100.0, 2)</code> di 45 model berbeda, memastikan perubahan aturan pembulatan cukup di 1 file macro.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Ekstrak pola SQL yang berulang &ge; 3 kali ke folder <code>macros/</code>. 2. Manfaatkan <code>dbt_utils</code> sebelum menulis macro utilitas umum sendiri. 3. Periksa hasil kompilasi SQL murni di folder <code>target/compiled/</code>.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Macro pivot untuk 4 metode pembayaran menghasilkan 4 kolom <code>SUM(CASE WHEN metode = ... THEN total ELSE 0 END)</code> hanya dengan 5 baris perulangan Jinja. Latihan: Di mana Anda dapat memeriksa SQL asli hasil terjemahan Jinja sebelum dikirim ke warehouse? Jawaban: Di berkas hasil kompilasi pada direktori <code>target/compiled/</code> setelah menjalankan <code>dbt compile</code>.</p>
  <h4>Batas Cakupan</h4>
  <p>Membahas templating Jinja dan macro di dbt.</p>
  <h4>Keterkaitan</h4>
  <p>Menunjang standar konsistensi kode transformasi Bab 6 dan Bab 9.</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis logika Jinja yang terlalu rumit dan bersarang 5 tingkat sehingga SQL hasil kompilasinya mustahil dibaca dan di-debug tim.</p>
  <p><strong>Sumber:</strong> dbt Labs, <em>dbt Developer Hub: Materializations &amp; Incremental Models</em> (<a href="https://docs.getdbt.com/best-practices/materializations/4-incremental-models">docs.getdbt.com</a>)</p>
  </details>
  <details>
  <summary><h3>E. Hooks (pre-hook/post-hook) dan Seeds untuk Tabel Referensi Kecil</h3></summary>
  <p><strong>Catatan:</strong> Menjalankan perintah SQL tambahan sebelum/sesudah model dan mengelola file CSV statis di Git.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memanfaatkan <code>seeds</code> untuk daftar kode referensi kecil serta <code>post-hook</code> untuk pemberian hak akses atau pencatatan audit.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li><code>dbt seed</code> memuat file CSV kecil yang tersimpan di Git (mis. <code>seed_kode_bank.csv</code>, daftar hari libur) langsung menjadi tabel warehouse.</li>
    <li>Jangan gunakan <code>seed</code> untuk data bervolume besar atau berisi PII rahasia (karena tersimpan di Git!).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>File <code>seed_daftar_provinsi.csv</code> berisi 38 baris (2 KB) dikelola dengan Git PR review, sedangkan data transaksi 50 juta baris dilarang keras dimasukkan ke folder <code>seeds/</code>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Simpan tabel pemetaan kecil (&lt; beberapa ribu baris, tanpa rahasia) sebagai CSV di <code>seeds/</code>. 2. Gunakan <code>on-run-end</code> atau <code>post-hook</code> untuk memastikan izin <code>GRANT SELECT</code> role BI tidak pernah hilang setelah model <code>table</code> dibuat ulang.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Setiap kali <code>dim_produk</code> dibangun ulang dengan <code>CREATE OR REPLACE TABLE</code>, hak akses peran <code>bi_viewer</code> ter-reset di beberapa RDBMS; menambahkan <code>post-hook: "GRANT SELECT ON {{ this }} TO bi_viewer"</code> menjamin dasbor tidak pernah putus akses. Latihan: Mengapa data pelanggan tidak boleh disimpan sebagai dbt seed? Jawaban: Karena seluruh isi folder <code>seeds/</code> di-commit terbuka ke repositori Git, membahayakan privasi PII dan membengkakkan repositori.</p>
  <h4>Batas Cakupan</h4>
  <p>Membahas fitur pendukung dbt seeds dan hooks.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan tabel pemetaan Bab 6E dengan siklus eksekusi dbt.</p>
  <h4>Kesalahan umum</h4>
  <p>Memasukkan berkas dump CSV berukuran 50 MB ke direktori <code>seeds/</code> di repositori Git.</p>
  <p><strong>Sumber:</strong> dbt Labs, <em>dbt Developer Hub: Materializations &amp; Incremental Models</em> (<a href="https://docs.getdbt.com/best-practices/materializations/4-incremental-models">docs.getdbt.com</a>)</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Pengujian Mutu Data dan Kontrak di dbt: Schema Tests, Singular Tests, dan Freshness</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas gerbang kualitas data otomatis di dbt mulai dari pengujian generik, singular SQL tests, source freshness, hingga mode severity.</p>
  <details>
  <summary><h3>A. Empat Tes Generik Bawaan dbt: unique, not_null, accepted_values, relationships</h3></summary>
  <p><strong>Catatan:</strong> Pengujian deklaratif di YAML untuk menjaga integritas skema model.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menerapkan 4 tes dasar pada primary key dan foreign key setiap model dbt.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li><code>unique</code> &amp; <code>not_null</code>: wajib pada setiap primary/surrogate key.</li>
    <li><code>accepted_values</code>: membatasi nilai kategori yang sah.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Setiap tes mengembalikan 0 baris bila lulus; jika kueri tes mengembalikan <i>k</i> &gt; 0 baris pelanggaran, dbt menandai status gagal.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Daftarkan <code>unique</code> dan <code>not_null</code> di file <code>schema.yml</code>. 2. Jalankan <code>dbt build</code> agar tes langsung dieksekusi setelah model dibangun.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Model <code>fct_orders</code> memiliki 100.000 baris, tetapi 3 baris bernilai <code>status = 'UNKNOWN'</code>. Tes <code>accepted_values: ['LUNAS','BATAL','PENDING']</code> mengembalikan 3 baris gagal dan menghentikan rilis mart. Latihan: Mengapa tes <code>relationships</code> penting di cloud warehouse? Jawaban: Karena banyak warehouse analitik tidak menegakkan Foreign Key secara fisik.</p>
  <h4>Batas Cakupan</h4>
  <p>Membahas tes generik bawaan dbt; unit tes kode aplikasi di luar lingkup.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan model dbt Bab 12 dan pencegahan fan-out Bab 7B.</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya menjalankan <code>dbt run</code> tanpa <code>dbt test</code> sehingga duplikat masuk ke mart.</p>
  <p><strong>Sumber:</strong> dbt Labs, <em>dbt Developer Hub: Testing &amp; Source Freshness</em> (<a href="https://docs.getdbt.com/docs/build/data-tests">docs.getdbt.com</a>)</p>
  </details>
  <details>
  <summary><h3>B. Singular Tests dan Tes Kustom Lintas Kolom/Tabel (dbt_expectations)</h3></summary>
  <p><strong>Catatan:</strong> Menulis asersi SQL khusus untuk aturan bisnis kompleks.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuat berkas SQL di folder <code>tests/</code> dan memakai paket <code>dbt_expectations</code>.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Singular test: berkas <code>.sql</code> yang mencari baris menyimpang (0 baris = lulus).</li>
    <li>Contoh aturan: <code>total_bayar &lt; 0</code> atau <code>tgl_kirim &lt; tgl_bayar</code>.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Tes <code>assert_total_non_negatif.sql</code> memeriksa <code>SELECT id FROM {{ ref('fct_orders') }} WHERE total &lt; 0</code>; pengembalian 0 baris menyatakan 100% transaksi valid.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tulis kueri pencari anomali di <code>tests/</code>. 2. Gunakan <code>dbt_expectations</code> untuk ambang rasio null.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Tes singular mendeteksi 12 baris pengiriman dengan <code>tgl_terima &lt; tgl_kirim</code> akibat selisih jam perangkat kurir (12 baris gagal dari 50.000 baris). Latihan: Kapan tes singular lebih tepat daripada tes generik? Jawaban: Ketika aturan melibatkan perbandingan antar-kolom atau agregasi lintas tabel.</p>
  <h4>Batas Cakupan</h4>
  <p>Membahas penulisan singular test dan paket ekspektasi dbt.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi tes generik Bab 13A dan rekonsiliasi Bab 8E.</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis kueri tes yang mengembalikan baris valid alih-alih baris pelanggaran.</p>
  <p><strong>Sumber:</strong> dbt Labs, <em>dbt Developer Hub: Testing &amp; Source Freshness</em> (<a href="https://docs.getdbt.com/docs/build/data-tests">docs.getdbt.com</a>)</p>
  </details>
  <details>
  <summary><h3>C. Pemantauan Kesegaran Sumber (dbt source freshness) dan SLA Data Hulu</h3></summary>
  <p><strong>Catatan:</strong> Mendeteksi keterlambatan pengiriman data dari sistem sumber sebelum transformasi berjalan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengonfigurasi <code>loaded_at_field</code> dengan ambang <code>warn_after</code> dan <code>error_after</code>.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li><code>dbt source freshness</code> memeriksa <code>MAX(loaded_at_field)</code> dibanding waktu saat ini.</li>
    <li>Dua ambang: <code>warn_after</code> (peringatan dini) dan <code>error_after</code> (gagal keras).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika <code>warn_after: {count: 6, period: hour}</code> dan <code>error_after: {count: 12, period: hour}</code>, keterlambatan 8 jam menghasilkan <code>WARN</code> sedangkan 14 jam menghasilkan <code>ERROR</code>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tambahkan blok <code>freshness:</code> pada konfigurasi <code>sources</code> YAML. 2. Jalankan <code>dbt source freshness</code> di awal DAG Airflow.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pukul 06.00 WIB data transaksi terakhir masih bertanggal kemarin pukul 17.00 WIB (jeda 13 jam &gt; 12 jam); <code>dbt source freshness</code> memicu status <code>ERROR</code> dan mengirim alert ke tim ekstraksi. Latihan: Mengapa memakai kolom <code>_ingested_at</code> lebih disarankan untuk <code>loaded_at_field</code> daripada <code>created_at</code> transaksi? Jawaban: Karena saat hari libur tanpa transaksi bisnis, <code>_ingested_at</code> tetap membuktikan loader berjalan normal.</p>
  <h4>Batas Cakupan</h4>
  <p>Membahas pemeriksaan kesegaran sumber di dbt.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan metadata ingesti Bab 5B dengan SLA Bab 16.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan pemeriksaan kesegaran sumber sehingga dasbor terus menampilkan angka kemarin dengan cap tanggal hari ini.</p>
  <p><strong>Sumber:</strong> dbt Labs, <em>dbt Developer Hub: Testing &amp; Source Freshness</em> (<a href="https://docs.getdbt.com/docs/build/data-tests">docs.getdbt.com</a>)</p>
  </details>
  <details>
  <summary><h3>D. Tingkat Keparahan (WARN vs ERROR) dan Pola Store Failures untuk Investigasi</h3></summary>
  <p><strong>Catatan:</strong> Mengatur tes mana yang wajib memblokir pipeline dan mana yang sekadar memberi peringatan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengonfigurasi <code>severity: warn/error</code>, <code>error_if</code>, serta <code>store_failures: true</code>.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Gunakan <code>severity: error</code> untuk kunci utama, keunikan, dan saldo keuangan.</li>
    <li>Gunakan <code>severity: warn</code> (atau <code>error_if: '&gt;100'</code>) untuk anomali minor yang sedang diperbaiki tim hulu.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Dengan <code>warn_if: '&gt;0'</code> dan <code>error_if: '&gt;50'</code> pada 500.000 baris, 8 baris gagal memicu <code>WARN</code> (0,0016%), sedangkan 60 baris gagal memicu <code>ERROR</code> dan menghentikan pipeline.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pisahkan tes kritikal (bloker) dari tes pemantauan lunak. 2. Aktifkan <code>store_failures</code> hanya pada tes penting dengan kolom aman PII.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Tes keunikan kode pos mitra diberi <code>severity: warn</code> dan <code>store_failures: true</code>; 4 baris gagal tersimpan ke <code>audit.test_accepted_kodepos</code> tanpa menunda laporan penjualan pagi. Latihan: Mengapa <code>store_failures</code> tidak boleh diaktifkan sembarangan pada tabel berisi NIK/email sensitif? Jawaban: Karena tabel hasil tes gagal dapat terbaca oleh pengembang yang tidak berhak melihat PII.</p>
  <h4>Batas Cakupan</h4>
  <p>Membahas konfigurasi severity dan penyimpanan kegagalan tes dbt.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan pengujian dbt dengan isolasi DLQ Bab 4D.</p>
  <h4>Kesalahan umum</h4>
  <p>Membuat semua tes bertipe <code>warn</code> sehingga tidak ada satu pun pelanggaran kualitas yang menghentikan publikasi data rusak.</p>
  <p><strong>Sumber:</strong> dbt Labs, <em>dbt Developer Hub: Testing &amp; Source Freshness</em> (<a href="https://docs.getdbt.com/docs/build/sources">docs.getdbt.com</a>)</p>
  </details>
  <details>
  <summary><h3>E. Model Contracts di dbt dan Pengujian Unit Transformasi (dbt Unit Tests)</h3></summary>
  <p><strong>Catatan:</strong> Memastikan skema kolom keluaran dan logika SQL terverifikasi sebelum menyentuh data produksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menerapkan <code>contract: {enforced: true}</code> serta unit test berbasis data tiruan (mock rows) di dbt.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Model contract memverifikasi nama dan tipe data seluruh kolom keluaran pada waktu kompilasi/build.</li>
    <li>Unit test (dbt v1.8+) menguji logika <code>CASE WHEN</code> atau perhitungan pajak menggunakan input mock kecil tanpa memindai tabel terabyte.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Menguji 5 skenario pajak di unit test memakan waktu &lt; 1 detik dengan 5 baris mock alih-alih memindai tabel fakta 100 GB.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Aktifkan <code>contract: enforced</code> pada model Gold yang dikonsumsi aplikasi/BI eksternal. 2. Tulis unit test YAML untuk rumus bisnis kritis.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Perubahan tipe kolom <code>total_omzet</code> dari <code>NUMERIC</code> ke <code>STRING</code> otomatis ditolak oleh model contract sebelum merusak dasbor BI. Latihan: Apa perbedaan unit test dan data test di dbt? Jawaban: Unit test memverifikasi logika SQL atas input simulasi sebelum rilis, sedangkan data test memverifikasi kebenaran data nyata di warehouse.</p>
  <h4>Batas Cakupan</h4>
  <p>Membahas model contract dan unit testing bawaan dbt.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi praktik materialisasi Bab 12A dan CI/CD Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengandalkan tes pada data produksi saja tanpa menguji kasus tepi logika SQL lewat unit test.</p>
  <p><strong>Sumber:</strong> dbt Labs, <em>dbt Developer Hub: Testing &amp; Source Freshness</em> (<a href="https://docs.getdbt.com/docs/build/data-tests">docs.getdbt.com</a>)</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Orkestrasi Pipeline dengan Apache Airflow: DAG, Operator, Sensor, dan TaskFlow API</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas konsep orkestrator DAG di Apache Airflow, pemilihan Operator/Hook, mekanisme Sensor vs Deferrable, serta pola TaskFlow API modern.</p>
  <details>
  <summary><h3>A. Arsitektur Apache Airflow: Scheduler, Worker, Metadata DB, dan Konsep DAG</h3></summary>
  <p><strong>Catatan:</strong> Pemisahan peran penjadwal, eksekutor tugas, dan penyimpanan status di Airflow.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memahami bagaimana <em>DAG (Directed Acyclic Graph)</em> menjadwalkan urutan tugas tanpa siklus.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>DAG mendefinisikan ketergantungan antar-task dengan operator <code>&gt;&gt;</code> dan <code>chain()</code>.</li>
    <li>Scheduler memantau waktu dan memicu task; Executor/Worker menjalankan kode; Metadata DB menyimpan riwayat status.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika 1 DAG memiliki 3 tugas serial berdurasi 4 menit, 8 menit, dan 3 menit, total waktu eksekusi jalur kritis = 4 + 8 + 3 = 15 menit.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Rancang file DAG tetap ringan tanpa kueri berat di level atas modul Python. 2. Delegasikan pemrosesan berat ke warehouse/Spark lewat operator.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Skrip DAG awal menjalankan <code>pd.read_sql()</code> di top-level file sehingga Scheduler kehabisan RAM tiap 30 detik saat mem-parse DAG. Memindahkan eksekusi ke dalam task dan mendorong agregasi ke SQL warehouse menstabilkan Scheduler. Latihan: Mengapa siklus (A &rarr; B &rarr; A) dilarang di DAG Airflow? Jawaban: Karena ketergantungan melingkar membuat urutan eksekusi topologis tidak pernah berakhir.</p>
  <h4>Batas Cakupan</h4>
  <p>Membahas arsitektur inti Airflow dan desain DAG; instalasi infrastruktur di luar lingkup.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi fondasi Bab 14B–E dan Bab 15.</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis koneksi database atau panggilan API di luar fungsi task (di level global file DAG).</p>
  <p><strong>Sumber:</strong> Apache Airflow Docs, <em>DAGs</em> (<a href="https://airflow.apache.org/docs/apache-airflow/stable/core-concepts/dags.html">airflow.apache.org</a>)</p>
  </details>
  <details>
  <summary><h3>B. Operator, Hooks, dan TaskFlow API (@dag, @task, XCom)</h3></summary>
  <p><strong>Catatan:</strong> Memilih abstraksi kode terbaik untuk mengeksekusi tugas di Airflow.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membandingkan Operator klasik (<code>BashOperator</code>, <code>SQLExecuteQueryOperator</code>) dengan dekorator TaskFlow <code>@task</code> dan batas XCom.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Operator membungkus templat tugas siap pakai; Hook mengelola koneksi terautentikasi.</li>
    <li><code>@dag</code> dan <code>@task</code> (TaskFlow API) menyederhanakan penulisan tugas Python dan passing nilai kecil lewat XCom.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Batas ukuran XCom bawaan di metadata database berkisar KB hingga beberapa MB; mengirim 500 MB data antar-task lewat XCom akan membuat Metadata DB macet, sedangkan mengirim string path <code>'s3://bucket/part1.parquet'</code> hanya 32 byte.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Gunakan Operator standar untuk perintah SQL/Bash/Cloud. 2. Gunakan <code>@task</code> untuk logika Python ringkas. 3. Oper lokasi file/tabel antar-task via XCom, bukan isi datanya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Task <code>extract_api()</code> menulis hasil ke GCS lalu mengembalikan <code>{'gcs_uri': 'gs://raw/20261216.parquet', 'rows': 42000}</code> via XCom ke task <code>load_bq(meta)</code>. Latihan: Kapan <code>BashOperator</code> atau <code>SQLExecuteQueryOperator</code> lebih cocok daripada <code>@task</code> Python? Jawaban: Saat menjalankan perintah CLI eksternal seperti <code>dbt build</code> atau eksekusi SQL langsung di warehouse.</p>
  <h4>Batas Cakupan</h4>
  <p>Membahas Operator, Hook, dan TaskFlow API di Airflow.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi Bab 14A dan terhubung ke Sensor di Bab 14C.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengembalikan DataFrame pandas berisi 1 juta baris dari fungsi <code>@task</code> ke XCom.</p>
  <p><strong>Sumber:</strong> Apache Airflow Docs, <em>Operators</em> (<a href="https://airflow.apache.org/docs/apache-airflow/stable/core-concepts/operators.html">airflow.apache.org</a>)</p>
  </details>
  <details>
  <summary><h3>C. Sensor Tradisional vs Deferrable Operators (Triggers) dan Branching</h3></summary>
  <p><strong>Catatan:</strong> Menunggu kesiapan data hulu tanpa memboroskan slot worker.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memilih mode sensor <code>reschedule</code> atau <code>deferrable</code> serta percabangan kondisional dengan <code>@task.branch</code>.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Sensor mode <code>poke</code> (baku) menahan 1 slot worker terus-menerus saat tidur menunggu berkas tiba.</li>
    <li>Mode <code>reschedule</code> melepas slot worker di antara pengecekan; <em>Deferrable Operator</em> menyerahkan penungguan ke proses ringan <em>Triggerer</em> berbasis asyncio.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika 20 sensor menunggu rata-rata 2 jam dengan <code>mode='poke'</code> pada klaster berkapasitas 20 slot worker, 100% slot worker lumpuh menganggur; dengan <code>deferrable=True</code>, pemakaian slot worker = 0 selama menunggu.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Selalu setel <code>mode='reschedule'</code> atau pakai Deferrable Operator pada semua sensor &gt; 5 menit. 2. Pasang <code>timeout</code> dan <code>soft_fail</code> sesuai SLA.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sensor menunggu file manifest mitra pukul 01.00–04.00 memakai <code>S3KeySensor(..., deferrable=True, timeout=14400)</code> sehingga worker bebas mengerjakan DAG lain selama menunggu. Latihan: Apa dampak bila <code>@task.branch</code> mengembalikan task ID yang keliru ejaannya? Jawaban: Tugas downstream tidak terpanggil atau ter-skip seluruhnya dan memicu error validasi task ID.</p>
  <h4>Batas Cakupan</h4>
  <p>Membahas Sensor, Deferrable Operator, dan percabangan DAG di Airflow.</p>
  <h4>Keterkaitan</h4>
  <p>Menjawab pola menunggu manifest berkas dari Bab 4E.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai sensor <code>mode='poke'</code> dengan timeout 6 jam di lingkungan produksi berkapasitas terbatas.</p>
  <p><strong>Sumber:</strong> Apache Airflow Docs, <em>DAGs</em> (<a href="https://airflow.apache.org/docs/apache-airflow/stable/core-concepts/dags.html">airflow.apache.org</a>)</p>
  </details>
  <details>
  <summary><h3>D. Dynamic Task Mapping (.expand) dan TaskGroup untuk Pipeline Paralel</h3></summary>
  <p><strong>Catatan:</strong> Menghasilkan jumlah task paralel secara dinamis saat runtime berdasarkan daftar sumber.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menggunakan <code>expand()</code> untuk memproses puluhan tabel/endpoint secara paralel tanpa menduplikasi kode DAG.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li><code>Dynamic Task Mapping</code> membuat N instance task paralel berdasarkan output list task sebelumnya (mis. daftar 15 tabel aktif dari config).</li>
    <li><code>TaskGroup</code> mengelompokkan sub-alur berulang secara visual di UI tanpa beban overhead <code>SubDagOperator</code> lama.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Satu definisi <code>extract_table.expand(table_name=get_tables())</code> menggantikan 25 blok kode berulang; jika 5 tabel baru ditambahkan ke daftar, DAG otomatis menskalakan dari 25 ke 30 task paralel.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Gunakan <code>TaskGroup</code> untuk keterbacaan UI DAG. 2. Pakai <code>.expand()</code> untuk daftar tabel/partisi yang berubah dinamis.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Task pertama membaca daftar 12 cabang aktif hari ini, lalu <code>process_branch.expand(branch_id=branch_list)</code> memicu tepat 12 task paralel secara otomatis. Latihan: Bagaimana mencegah 100 mapped task memukul API mitra bersamaan? Jawaban: Tambahkan argumen <code>max_active_tis_per_dag=4</code> atau ikat ke Airflow Pool berkapasitas 4.</p>
  <h4>Batas Cakupan</h4>
  <p>Membahas Dynamic Task Mapping dan TaskGroup Airflow 2.3+/3.x.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan ekstraksi paralel Bab 3E dengan kontrol Airflow.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan loop <code>for</code> Python saat parse file DAG untuk kueri dinamis ke DB produksi setiap detik.</p>
  <p><strong>Sumber:</strong> Apache Airflow Docs, <em>DAGs</em> (<a href="https://airflow.apache.org/docs/apache-airflow/stable/core-concepts/dags.html">airflow.apache.org</a>)</p>
  </details>
  <details>
  <summary><h3>E. Dataset/Asset-Aware Scheduling dan Integrasi Airflow + dbt</h3></summary>
  <p><strong>Catatan:</strong> Memicu pipeline hilir berdasarkan selesainya pembaruan data alih-alih tebakan jadwal jam.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menggabungkan penjadwalan berbasis <em>Asset/Dataset</em> dan orkestrator dbt (seperti Cosmos atau <code>BashOperator</code> bergranularitas model).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Daripada menebak 'DAG Mart jalan jam 03.00 karena DAG Extract biasanya selesai jam 02.45', deklarasikan ketergantungan pada <code>Asset/Dataset</code>.</li>
    <li>Integrasi Airflow + dbt: jalankan <code>dbt build</code> per lapisan (staging &rarr; marts) atau petakan tiap model dbt ke task Airflow terpisah agar retry granular lebih mudah.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika DAG Extract melambat 30 menit karena lonjakan volume, penjadwalan berbasis jam akan memicu DAG Mart di atas data basi, sedangkan Asset-Aware Scheduling otomatis menunggu hingga Extract menerbitkan Asset terbaru.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Definisikan <code>Asset('s3://staging/orders')</code> sebagai <code>outlets</code> di DAG Extract dan <code>schedule=[asset]</code> di DAG Transform. 2. Jalankan <code>dbt build</code> di dalam kontainer/virtual-env terisolasi dari dependensi Airflow.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Tiga DAG ekstraksi (Pesanan, Pembayaran, Produk) masing-masing memperbarui Asset-nya; DAG dbt Gold hanya terpicu setelah ketiga Asset selesai diperbarui pada siklus tersebut. Latihan: Mengapa disarankan memisahkan environment Python dbt dari environment inti Airflow? Jawaban: Untuk menghindari konflik versi library (seperti protobuf atau jinja2) antara Airflow dan dbt-adapter.</p>
  <h4>Batas Cakupan</h4>
  <p>Membahas Asset-aware scheduling dan pola integrasi Airflow dengan dbt.</p>
  <h4>Keterkaitan</h4>
  <p>Menyatukan seluruh langkah Extract (Bab 2–5) dan Transform dbt (Bab 12–14).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengandalkan selisih waktu cron 15 menit antar-DAG terpisah tanpa sensor atau Asset dependency.</p>
  <p><strong>Sumber:</strong> Apache Airflow Docs, <em>DAGs</em> (<a href="https://airflow.apache.org/docs/apache-airflow/stable/core-concepts/dags.html">airflow.apache.org</a>)</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Manajemen Jadwal, Backfill, Idempotensi, dan Penanganan Kegagalan di Airflow</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas model interval data Airflow, strategi backfill historis yang aman, pengaturan retry/SLA, serta pola pemulihan insiden.</p>
  <details>
  <summary><h3>A. Memahami Data Interval (data_interval_start, logical_date, ds) dan Catchup</h3></summary>
  <p><strong>Catatan:</strong> Logika penjadwalan berbasis akhir interval di Airflow yang sering membingungkan pemula.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menggunakan variabel konteks <code>{{ ds }}</code> dan <code>{{ data_interval_start }}</code> dengan benar agar tidak salah tanggal transaksi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>DAG harian (<code>@daily</code>) untuk hari <code>2026-12-16</code> baru dieksekusi setelah <code>2026-12-16 23:59:59</code> berakhir (yaitu pukul <code>2026-12-17 00:00</code>) agar seluruh data tanggal 16 sudah lengkap.</li>
    <li>Selama run tersebut, <code>{{ ds }}</code> bernilai <code>'2026-12-16'</code>.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk <code>start_date = 2026-01-01</code> dan tanggal aktif <code>2026-12-17</code>, membiarkan <code>catchup=True</code> secara tak sengaja langsung mengantrekan 350 DAG runs sekaligus!</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Selalu setel <code>catchup=False</code> sebagai standar aman. 2. Gunakan <code>{{ ds }}</code> untuk memfilter partisi tanggal transaksi harian.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Penjadwalan berjalan pukul <code>2026-12-17 00:05 UTC</code> mengekstrak pesanan dengan filter <code>WHERE order_date = '{{ ds }}'</code>, yang tepat menarik seluruh transaksi <code>2026-12-16</code>. Latihan: Mengapa memakai <code>datetime.today()</code> di dalam fungsi Python task merusak kemampuan backfill? Jawaban: Karena saat menjalankan ulang tanggal 10 Desember pada 17 Desember, <code>today()</code> mengembalikan 17 Desember, bukan 10 Desember.</p>
  <h4>Batas Cakupan</h4>
  <p>Membahas semantik interval waktu dan parameter <code>catchup</code> Airflow.</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan prinsip determinisme Bab 1E langsung di Airflow.</p>
  <h4>Kesalahan umum</h4>
  <p>Membiarkan <code>catchup=True</code> dengan <code>start_date</code> dua tahun lalu saat merilis DAG baru ke produksi.</p>
  <p><strong>Sumber:</strong> Apache Airflow Docs, <em>DAGs</em> (<a href="https://airflow.apache.org/docs/apache-airflow/stable/core-concepts/dags.html">airflow.apache.org</a>)</p>
  </details>
  <details>
  <summary><h3>B. Menjalankan Backfill Historis Tanpa Membebani Sistem Produksi</h3></summary>
  <p><strong>Catatan:</strong> Teknik memproses ulang puluhan atau ratusan hari data masa lalu secara terkendali.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengatur <code>max_active_runs</code>, urutan eksekusi, dan Airflow Pools selama backfill.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Backfill 90 hari secara serentak dapat membanjiri API sumber, replika DB, dan kuota warehouse.</li>
    <li>Batasi <code>max_active_runs=2</code> atau <code>3</code> pada konfigurasi DAG agar hanya sedikit tanggal historis yang berjalan bersamaan.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Backfill 90 hari yang masing-masing run memakan 5 menit: berjalan serial (<code>max_active_runs=1</code>) butuh 450 menit (7,5 jam); dengan <code>max_active_runs=3</code> selesai dalam 150 menit (2,5 jam) sambil menjaga beban sistem tetap terkendali.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Uji backfill pada 1–2 hari terlebih dahulu untuk memastikan idempotensi (1E). 2. Tetapkan <code>max_active_runs</code> sebelum memicu backfill massal. 3. Pastikan task tidak bergantung pada urutan hari kemarin jika dijalankan paralel.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Model <code>mart_harian</code> ber-bug selama minggu pertama Desember. Tim memperbarui SQL, lalu memicu backfill <code>2026-12-01</code> s.d. <code>2026-12-07</code> dengan <code>max_active_runs=2</code> dan pola <code>insert_overwrite</code> sehingga ketujuh partisi terisi bersih dalam 12 menit. Latihan: Kapan backfill wajib memakai <code>max_active_runs=1</code> (serial ketat)? Jawaban: Ketika model hari ke-<i>t</i> bergantung pada hasil akhir hari ke-(<i>t</i>-1), seperti tabel saldo kumulatif harian.</p>
  <h4>Batas Cakupan</h4>
  <p>Membahas prosedur dan pengamanan backfill di Airflow.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi pemahaman interval di Bab 15A.</p>
  <h4>Kesalahan umum</h4>
  <p>Memicu backfill 365 hari dengan <code>max_active_runs=16</code> pada tabel mart kumulatif yang bergantung pada hari sebelumnya.</p>
  <p><strong>Sumber:</strong> Apache Airflow Docs, <em>DAGs</em> (<a href="https://airflow.apache.org/docs/apache-airflow/stable/core-concepts/dags.html">airflow.apache.org</a>)</p>
  </details>
  <details>
  <summary><h3>C. Konfigurasi Retries, Retry Exponential Backoff, dan Execution Timeout</h3></summary>
  <p><strong>Catatan:</strong> Melindungi pipeline dari tugas macet (zombie/hang) dan kegagalan sementara.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menentukan <code>retries</code>, <code>retry_exponential_backoff</code>, dan <code>execution_timeout</code> pada level default_args DAG.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Setel <code>retries=2</code> atau <code>3</code> dengan <code>retry_exponential_backoff=True</code> untuk tugas jaringan/cloud.</li>
    <li>Wajib pasang <code>execution_timeout=timedelta(minutes=60)</code> agar tugas yang hang tidak menggantung selamanya dan menyandera slot worker.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Tanpa <code>execution_timeout</code>, 1 kueri deadlock yang menggantung 48 jam menahan slot worker dan mencegah jadwal hari berikutnya berjalan jika <code>max_active_runs=1</code>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Definisikan <code>default_args</code> standar di level organisasi (<code>retries</code>, <code>retry_delay</code>, <code>execution_timeout</code>, <code>on_failure_callback</code>). 2. Sesuaikan timeout per task berat.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Task sinkronisasi API diberi <code>retries=3, retry_delay=timedelta(minutes=2), retry_exponential_backoff=True, execution_timeout=timedelta(minutes=30)</code>; gangguan jaringan 4 menit otomatis pulih pada percobaan ulang kedua tanpa membangunkan insinyur on-call pukul 03.00 pagi. Latihan: Mengapa task dengan <code>retries=5</code> pada error sintaks SQL tetap sia-sia? Jawaban: Karena error sintaks bersifat deterministik; lebih baik batasi retry wajar dan pisahkan alert.</p>
  <h4>Batas Cakupan</h4>
  <p>Membahas konfigurasi ketahanan eksekusi task di Airflow.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan retry jaringan Bab 2C ke level orkestrator.</p>
  <h4>Kesalahan umum</h4>
  <p>Membiarkan <code>execution_timeout=None</code> pada seluruh task produksi sehingga task macet tidak pernah terdeteksi.</p>
  <p><strong>Sumber:</strong> Apache Airflow Docs, <em>Operators</em> (<a href="https://airflow.apache.org/docs/apache-airflow/stable/core-concepts/operators.html">airflow.apache.org</a>)</p>
  </details>
  <details>
  <summary><h3>D. SLA Misses, Pool Management, dan Priority Weights</h3></summary>
  <p><strong>Catatan:</strong> Mengelola prioritas eksekusi ketika sumber daya komputasi terbatas pada jam puncak pagi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menggunakan <code>Pools</code> untuk membatasi akses ke sistem sensitif serta <code>priority_weight</code> agar dasbor eksekutif didahulukan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li><code>Pools</code> membatasi total task paralel lintas banyak DAG yang menyentuh satu sumber (mis. maksimal 4 koneksi ke DB ERP).</li>
    <li><code>priority_weight</code> mengurutkan antrean task saat slot pool penuh: pipeline Tier-1 (keuangan/eksekutif) diberi bobot lebih tinggi daripada pipeline eksplorasi.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada jam sibuk 02.00 WIB terdapat 25 task mengantre pada Pool berkapasitas 5 slot: memberi <code>priority_weight=100</code> ke mart keuangan memastikan ia selalu dieksekusi di 5 slot pertama dibanding laporan mingguan berbobot <code>10</code>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Buat Airflow Pool per sistem hulu sensitif dan per tabel target kritikal. 2. Tetapkan tier prioritas (Tier 1, 2, 3) pada DAG. 3. Pasang alert SLA sebelum jam buka kantor.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Tim membuat Pool <code>erp_read_replica</code> (4 slot). Meski 12 DAG harian mulai serentak pukul 01.00, tidak pernah lebih dari 4 kueri menarik data dari replika ERP secara bersamaan. Latihan: Apa perbedaan <code>pool_slots=2</code> dibanding baku <code>pool_slots=1</code>? Jawaban: Satu task berat dapat dikonfigurasi memakan 2 slot sekaligus agar mendapat jatah kapasitas lebih besar dan membatasi paralelisme task berat lain.</p>
  <h4>Batas Cakupan</h4>
  <p>Membahas manajemen Pool, prioritas, dan SLA di Airflow.</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan pembatasan konkurensi load Bab 3E dan Bab 11A di tingkat orkestrator.</p>
  <h4>Kesalahan umum</h4>
  <p>Membiarkan 30 DAG pagi bersaing tanpa Pool dan prioritas sehingga laporan direksi kalah antrean dari job riset ad-hoc.</p>
  <p><strong>Sumber:</strong> Apache Airflow Docs, <em>DAGs</em> (<a href="https://airflow.apache.org/docs/apache-airflow/stable/core-concepts/dags.html">airflow.apache.org</a>)</p>
  </details>
  <details>
  <summary><h3>E. Pola Circuit Breaker, Kill Switch, dan Pemulihan Pasca-Insiden</h3></summary>
  <p><strong>Catatan:</strong> Mekanisme pengaman otomatis saat sumber data mengalami kerusakan massal atau insiden beruntun.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengimplementasikan pengecekan anomali awal (ShortCircuitOperator) untuk menghentikan eksekusi hilir sebelum merusak mart.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Jika volume ekstraksi harian jatuh &gt; 80% atau meledak &gt; 500% tanpa penjelasan, <code>ShortCircuitOperator</code> menghentikan seluruh task hilir.</li>
    <li>Sediakan variabel konfigurasi global (kill switch) untuk menjeda pemuatan mart berisiko selama investigasi insiden hulu.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Rata-rata volume harian = 100.000 &plusmn; 10.000 baris. Jika suatu pagi hanya masuk 1.200 baris (turun 98,8%), Circuit Breaker langsung menghentikan <code>Insert Overwrite</code> agar tidak menimpa mart bersih kemarin dengan data pincang.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tambahkan task penjaga volume (anomaly check) sebelum langkah pemuatan ke Gold. 2. Gunakan fitur <em>Clear downstream</em> di UI Airflow setelah akar masalah diperbaiki.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Gangguan parser vendor membuat file harian hanya berisi header (0 baris). Task Circuit Breaker mendeteksi <code>row_count == 0</code> dan melemparkan sinyal berhenti/fail sebelum <code>DELETE + INSERT</code> sempat mengosongkan tabel mart produksi. Latihan: Apa beda <code>ShortCircuitOperator</code> yang mengembalikan <code>False</code> dengan melempar exception gagal? Jawaban: Mengembalikan <code>False</code> menandai task hilir sebagai <code>skipped</code> (status hijau/kuning tanpa retry), sedangkan exception menandai task <code>failed</code> dan memicu alert kegagalan.</p>
  <h4>Batas Cakupan</h4>
  <p>Membahas pola circuit breaker dan pemulihan insiden di Airflow.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup pembahasan Airflow sebelum observabilitas lintas-stack Bab 16.</p>
  <h4>Kesalahan umum</h4>
  <p>Membiarkan pipeline tetap menjalankan <code>INSERT OVERWRITE</code> dengan 0 baris saat ekstraksi sumber mengembalikan respons kosong.</p>
  <p><strong>Sumber:</strong> Apache Airflow Docs, <em>DAGs</em> (<a href="https://airflow.apache.org/docs/apache-airflow/stable/core-concepts/dags.html">airflow.apache.org</a>)</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Observabilitas, Data Lineage, Biaya Komputasi Cloud Warehouse, dan SLA Pipeline</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas pemantauan kesehatan pipeline secara end-to-end, pelacakan silsilah data (lineage), pengendalian biaya warehouse cloud, dan manajemen SLA.</p>
  <details>
  <summary><h3>A. Lima Pilar Observabilitas Data: Freshness, Volume, Schema, Distribution, dan Lineage</h3></summary>
  <p><strong>Catatan:</strong> Mendeteksi 'silent data failure' ketika pipeline sukses hijau tetapi datanya salah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memantau lima dimensi kesehatan data secara otomatis di sepanjang tahap Extract, Transform, dan Load.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Freshness: kapan tabel terakhir diperbarui? Volume: apakah jumlah baris dalam rentang wajar?</li>
    <li>Schema: apakah ada kolom hilang/berubah tipe? Distribution: apakah rata-rata atau persentase null melonjak?</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika rata-rata harian 7 hari terakhir adalah 50.000 baris dengan simpangan baku 2.500 baris, skor-Z untuk hari dengan 12.000 baris adalah (12.000 &minus; 50.000) / 2.500 = &minus;15,2 (anomali ekstrem yang memicu alert otomatis).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Catat metrik volume dan null-rate setiap kali partisi selesai dimuat. 2. Terapkan deteksi anomali berbasis rata-rata bergerak 14 hari.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Bug kode aplikasi membuat kolom <code>kode_promo</code> kosong 100% sejak rilis semalam. Semua job ETL hijau, tetapi monitor distribusi mendeteksi lonjakan null dari 15% menjadi 100% dalam 10 menit dan memperingatkan tim. Latihan: Mengapa status hijau pada orkestrator Airflow saja belum menjamin data layak pakai? Jawaban: Karena Airflow hanya memeriksa apakah skrip keluar dengan kode 0, bukan apakah isi datanya masuk akal secara bisnis.</p>
  <h4>Batas Cakupan</h4>
  <p>Membahas lima pilar observabilitas data pada pipeline batch.</p>
  <h4>Keterkaitan</h4>
  <p>Memperluas pengujian dbt Bab 13 ke pemantauan tren historis.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengukur keandalan tim data hanya dari jumlah DAG yang sukses tanpa melacak anomali distribusi nilai.</p>
  <p><strong>Sumber:</strong> Kimball &amp; Ross (2013), <em>The Data Warehouse Toolkit</em> (ed. 3), Bab 18 (<a href="https://www.kimballgroup.com/data-warehouse-business-intelligence-resources/kimball-techniques/dimensional-modeling-techniques/">kimballgroup.com</a>)</p>
  </details>
  <details>
  <summary><h3>B. Column-Level Data Lineage dan Analisis Dampak Perubahan (Impact Analysis)</h3></summary>
  <p><strong>Catatan:</strong> Melacak perjalanan data dari tabel sumber hulu hingga dasbor hilir.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memanfaatkan metadata lineage (seperti dbt Docs / OpenLineage) untuk mengetahui dasbor mana yang terdampak sebelum mengubah skema.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Table-level lineage menunjukkan graf antar-tabel; Column-level lineage melacak hingga asal tiap kolom.</li>
    <li>Impact analysis menjawab: 'Jika kolom X di PostgreSQL dihapus, berapa model dbt dan dasbor BI yang akan rusak?'.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Sebelum menghapus 1 kolom usang di tabel Silver, pemeriksaan lineage menemukan 4 model Gold dan 2 dasbor aktif masih merujuk kolom tersebut, mencegah 2 jam pemadaman dasbor.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Bangkitkan dokumentasi &amp; graf lineage dbt (<code>dbt docs generate</code>) di setiap rilis CI/CD. 2. Hubungkan metadata BI ke katalog data untuk visibilitas ujung-ke-ujung.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Tim mencari penyebab angka <code>margin_kotor</code> salah di dasbor; graf column-level lineage langsung menunjuk 3 lompatan hulu ke model <code>int_biaya_kirim</code> tempat rumus PPN berubah. Latihan: Apa manfaat utama OpenLineage dibanding hanya mengandalkan graf internal dbt? Jawaban: OpenLineage menyatukan jejak lintas alat (dari ekstraksi Python/Airflow hingga Spark, dbt, dan warehouse) dalam satu peta utuh.</p>
  <h4>Batas Cakupan</h4>
  <p>Membahas lineage dan analisis dampak pada rekayasa data batch.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan <code>ref()/source()</code> Bab 12A dengan tata kelola Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Melakukan refactoring nama kolom di Silver tanpa memeriksa graf ketergantungan hilir terlebih dahulu.</p>
  <p><strong>Sumber:</strong> dbt Labs, <em>dbt Developer Hub: Testing &amp; Source Freshness</em> (<a href="https://docs.getdbt.com/docs/build/data-tests">docs.getdbt.com</a>)</p>
  </details>
  <details>
  <summary><h3>C. Optimasi Biaya Komputasi Cloud Warehouse (BigQuery &amp; Snowflake) dalam ETL</h3></summary>
  <p><strong>Catatan:</strong> Mengendalikan tagihan pemindaian dan slot komputasi pada transformasi SQL harian.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengidentifikasi kueri boros biaya di model ETL dan menerapkan partisi, clustering, serta auto-suspend.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Di sistem bayar-per-scan (BigQuery on-demand), menghindari <code>SELECT *</code> dan memfilter kolom partisi memangkas tagihan langsung.</li>
    <li>Di sistem bayar-per-komputasi (Snowflake credits), atur <code>AUTO_SUSPEND = 60</code> detik dan ukur ukuran virtual warehouse tepat guna (XS/S vs XL).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Model berjalan tiap jam (720 kali/bulan) yang memindai 500 GB penuh (360 TB/bulan @ $6,25/TB = $2.250/bulan); setelah diberi filter partisi 2 hari (10 GB/run = 7,2 TB/bulan), biaya turun menjadi $45/bulan (penghematan 98% atau $2.205/bulan!).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pasang label tag biaya (query tags: nama model, DAG, tim) pada setiap job SQL. 2. Tinjau 10 model termahal setiap minggu. 3. Wajibkan filter partisi dan hindari <code>SELECT *</code> pada tabel besar.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Audit tagihan menemukan satu view BI yang memicu CTE <code>ephemeral</code> raksasa setiap kali pengguna mengganti filter; mengubah model tersebut menjadi <code>table</code> terjadwal 1x/hari memangkas 85% kredit komputasi mingguannya. Latihan: Mengapa menaikkan ukuran Snowflake Warehouse dari Small ke X-Large tidak selalu menurunkan biaya jika kueri tidak cukup paralel? Jawaban: Biaya per detik naik 8 kali lipat (16 kredit/jam vs 2 kredit/jam), sehingga jika durasi hanya turun 2 kali lipat, total biaya justru naik 4 kali lipat!</p>
  <h4>Batas Cakupan</h4>
  <p>Membahas pengendalian biaya komputasi ETL di cloud warehouse.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan materialisasi Bab 12B–C dan partisi Bab 5C dengan efisiensi finansial (FinOps).</p>
  <h4>Kesalahan umum</h4>
  <p>Menjalankan model SQL berat dengan <code>SELECT *</code> setiap 15 menit tanpa memantau tagihan pemindaian.</p>
  <p><strong>Sumber:</strong> Snowflake Documentation, <em>Virtual Warehouses Overview</em> (<a href="https://docs.snowflake.com/en/user-guide/warehouses-overview">docs.snowflake.com</a>)</p>
  </details>
  <details>
  <summary><h3>D. Manajemen SLA, Alerting Terarah, dan Runbook Insiden</h3></summary>
  <p><strong>Catatan:</strong> Mengubah kegagalan pipeline menjadi tindakan pemulihan cepat tanpa kelelahan alert (alert fatigue).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Merancang kebijakan alert berjenjang (kritis vs informasi) beserta tautan runbook pada setiap pesan kegagalan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Alert Fatigue: mengirim ratusan pesan Slack untuk error sementara yang sebenarnya pulih saat retry membuat tim mengabaikan alert kritis nyata.</li>
    <li>Kirim alert ke saluran darurat hanya setelah seluruh <code>retries</code> habis atau jika SLA waktu tiba terancam.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Tim yang menyaring alert hanya pada kegagalan final (pasca-retry) memangkas notifikasi Slack dari 140 pesan/minggu menjadi 9 pesan/minggu (reduksi noise 93,6%) dengan waktu respons insiden nyata 3 kali lebih cepat.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Gunakan <code>on_failure_callback</code> hanya setelah retry terakhir gagal. 2. Kelompokkan alert per tingkat keparahan bisnis (Tier-1: Pager/Slack segera; Tier-3: ringkasan pagi). 3. Tulis runbook 5 langkah untuk 10 error tersering.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pesan alert menyertakan tombol langsung ke log Airflow dan instruksi runbook 'Jika 429 API Mitra, tunggu 15 menit lalu Clear task extract_mitra'; insinyur on-call menyelesaikan insiden dalam 4 menit. Latihan: Mengapa mengirim alert pada percobaan retry ke-0 tidak disarankan? Jawaban: Gangguan jaringan sesaat selama 10 detik akan sembuh otomatis di retry ke-1, sehingga alert awal hanya menciptakan kebisingan.</p>
  <h4>Batas Cakupan</h4>
  <p>Membahas desain alerting dan runbook operasional pipeline.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi konfigurasi timeout dan SLA di Bab 15C–D.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengirim email/Slack setiap kali satu percobaan sementara gagal di dalam siklus retry otomatis.</p>
  <p><strong>Sumber:</strong> Apache Airflow Docs, <em>DAGs</em> (<a href="https://airflow.apache.org/docs/apache-airflow/stable/core-concepts/dags.html">airflow.apache.org</a>)</p>
  </details>
  <details>
  <summary><h3>E. Audit Jejak Eksekusi (ETL Run Metadata) dan Metrik Kesehatan Tim Data</h3></summary>
  <p><strong>Catatan:</strong> Mengukur keandalan pipeline dari waktu ke waktu menggunakan data operasional.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyimpan log eksekusi pipeline terstruktur untuk memantau MTTR, tingkat keberhasilan SLA, dan tren durasi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Metrik kunci tim data: tingkat ketepatan waktu SLA (% hari laporan siap sebelum 07.00), MTTR (Mean Time To Recovery), dan tren waktu eksekusi.</li>
    <li>Tren durasi yang naik perlahan (mis. +5% tiap minggu) menandakan perlunya optimasi atau konversi model <code>table</code> ke <code>incremental</code> sebelum melewati batas SLA.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika target kesiapan laporan pagi adalah pukul 07.00 WIB dengan tingkat keberhasilan SLA bulanan &ge; 99% (maksimal 1 keterlambatan dalam 100 hari kerja), pelacakan tren durasi memberi peringatan dini saat durasi mendekati 85% jendela waktu.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Kumpulkan metadata eksekusi Airflow/dbt ke tabel metrik internal. 2. Tinjau metrik keandalan dan biaya setiap akhir sprint.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dasbor kesehatan pipeline menunjukkan durasi <code>fct_transaksi</code> naik dari 18 menit ke 44 menit dalam 6 minggu seiring promo besar; tim mengonversinya ke model incremental sebelum melanggar batas SLA 60 menit. Latihan: Apa kegunaan metrik MTTR (Mean Time To Recovery)? Jawaban: Mengukur rata-rata waktu dari deteksi kegagalan pipeline hingga data kembali pulih dan terbit bersih di produksi.</p>
  <h4>Batas Cakupan</h4>
  <p>Membahas metrik tata kelola operasional pipeline.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi jembatan ke studi kasus nyata Bab 17 dan daftar periksa Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Baru bereaksi mengoptimasi pipeline setelah laporan pagi direksi telat beberapa jam.</p>
  <p><strong>Sumber:</strong> Kimball &amp; Ross (2013), <em>The Data Warehouse Toolkit</em> (ed. 3), Bab 18 (<a href="https://www.kimballgroup.com/data-warehouse-business-intelligence-resources/kimball-techniques/dimensional-modeling-techniques/">kimballgroup.com</a>)</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Studi Kasus Industri E-Commerce Indonesia: Pipeline Analitik di Tokopedia dan Shopee</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengintegrasikan seluruh konsep Extract, Transform, Load, Airflow, dan dbt ke dalam arsitektur studi kasus e-commerce skala besar Indonesia seperti Tokopedia dan Shopee.</p>
  <details>
  <summary><h3>A. Arsitektur Pipeline Analitik E-Commerce Skala Jutaan Pesanan Harian</h3></summary>
  <p><strong>Catatan:</strong> Gambaran menyeluruh alur data batch dari aplikasi transaksi dan iklan ke mart analitik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memetakan sumber hulu, zona staging object storage, transformasi Silver/Gold dbt, dan orkestrasi Airflow pada skala puluhan juta transaksi harian.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Sumber beragam: OLTP pesanan/pembayaran (CDC batch &amp; replika), log klik aplikasi (JSONL/Parquet per jam), serta API kurir &amp; payment gateway.</li>
    <li>Skala lonjakan kampanye (Harbolnas 12.12 / Gajian Sale): volume harian dapat melonjak 5 hingga 15 kali lipat dibanding hari biasa!</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Hari biasa memproses 4 juta pesanan/hari; saat kampanye tanggal kembar (12.12) melonjak 8 kali lipat menjadi 32 juta pesanan/hari (~120 juta item pesanan). Pipeline berpartisi dan incremental dbt wajib mampu menyerap lonjakan tanpa kehabisan memori.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pisahkan orkestrasi berdasarkan prioritas bisnis (Tier-1 keuangan vs Tier-2 perilaku klik). 2. Gunakan ekstraksi berbasis partisi waktu dan bulk load Parquet.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada malam 12.12, log klik melonjak dari 80 GB/hari ke 640 GB/hari. Berkat pemisahan DAG Tier-1 (GMV pesanan, selesai 22 menit) dari DAG Tier-2 (klik rekomendasi), angka GMV manajemen tetap terbit tepat waktu pukul 05.30 WIB. Latihan: Mengapa desain full-refresh harian model klik tidak akan bertahan saat kampanye 12.12? Jawaban: Karena memindai ulang riwayat ratusan terabyte saat lonjakan 8x menyebabkan timeout dan ledakan biaya komputasi.</p>
  <h4>Batas Cakupan</h4>
  <p>Membahas arsitektur batch analitik e-commerce; pemrosesan real-time flash-sale streaming dibahas di Buku 14.</p>
  <h4>Keterkaitan</h4>
  <p>Mengintegrasikan Bab 1–16 ke skenario e-commerce Indonesia.</p>
  <h4>Kesalahan umum</h4>
  <p>Menaruh seluruh transformasi GMV keuangan dan analitik klik non-kritis dalam satu DAG serial yang saling memblokir.</p>
  <p><strong>Sumber:</strong> Kimball &amp; Ross (2013), <em>The Data Warehouse Toolkit</em> (ed. 3), Bab 18 (<a href="https://www.kimballgroup.com/data-warehouse-business-intelligence-resources/kimball-techniques/dimensional-modeling-techniques/">kimballgroup.com</a>)</p>
  </details>
  <details>
  <summary><h3>B. Penanganan Siklus Hidup Pesanan Multi-Tahap dan Retur (Accumulating Snapshot)</h3></summary>
  <p><strong>Catatan:</strong> Menghitung GMV bruto, net GMV, pembatalan, dan SLA logistik secara akurat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menerapkan <em>Accumulating Snapshot</em> dan <code>MERGE</code> inkremental untuk melacak pesanan yang statusnya terus berubah lintas hari.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Satu pesanan dibuat tanggal 10 Des, dibayar tanggal 10 Des, dikirim tanggal 11 Des, diterima tanggal 14 Des, atau diretur sebagian pada 16 Des.</li>
    <li>Model <code>fct_order_lifecycle</code> menggunakan <code>MERGE</code> berbasis <code>order_id</code> dan lookback 30 hari status terbuka untuk memperbarui milestone tanpa menggandakan baris.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Dari 1.000.000 pesanan bernilai bruto Rp250 miliar: 60.000 pesanan dibatalkan (Rp15 miliar) dan 12.000 diretur (Rp3 miliar), sehingga Net Sales = 250 &minus; 15 &minus; 3 = Rp232 miliar.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Gunakan <code>MERGE</code> inkremental dengan filter partisi <code>order_date &gt;= CURRENT_DATE - 30</code> untuk memperbarui pesanan yang masih aktif. 2. Kunci pesanan yang sudah final (selesai &gt; 30 hari) agar tidak dipindai lagi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pesanan tanggal 1 Des baru selesai diklaim retur tanggal 15 Des. Lookback 30 hari pada <code>fct_order_lifecycle</code> menangkap perubahan status tersebut, memperbarui <code>returned_amount</code> dan <code>net_amount</code> secara atomik dalam satu baris. Latihan: Mengapa memfilter incremental hanya berdasarkan <code>order_date &gt;= CURRENT_DATE - 1</code> salah untuk status pengiriman? Jawaban: Karena pesanan dari 4–7 hari lalu masih terus berganti status dari 'Dikirim' ke 'Selesai' atau 'Dibatalkan'.</p>
  <h4>Batas Cakupan</h4>
  <p>Membahas pemodelan fakta siklus pesanan e-commerce.</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan Bab 10D dan Bab 11B.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung total pendapatan bersih hanya dari pesanan yang dibuat dan selesai pada hari yang sama.</p>
  <p><strong>Sumber:</strong> Kimball &amp; Ross (2013), <em>The Data Warehouse Toolkit</em> (ed. 3), Bab 18 (<a href="https://www.kimballgroup.com/data-warehouse-business-intelligence-resources/kimball-techniques/dimensional-modeling-techniques/">kimballgroup.com</a>)</p>
  </details>
  <details>
  <summary><h3>C. Integrasi Logistik (Resi Kurir) dan Rekonsiliasi Pembayaran Multi-Kanal (QRIS, VA, COD)</h3></summary>
  <p><strong>Catatan:</strong> Menyatukan data dari belasan API mitra pembayaran dan ekspedisi ke dalam mart keuangan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menangani perbedaan format, keterlambatan settlement, dan kode status antar-mitra pembayaran serta kurir.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Sumber eksternal: API/SFTP settlement bank (Virtual Account, QRIS, e-wallet), sistem COD kurir, dan pelacakan resi.</li>
    <li>Settlement bank sering datang T+1 hingga T+3 hari kerja (terlambat saat akhir pekan/libur nasional).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Rekonsiliasi harian memeriksa selisih antara catatan pembayaran sistem e-commerce (Rp100,00 miliar) dan berkas settlement mitra (Rp99,85 miliar pada T+1; selisih Rp150 juta tertunda berstatus <code>IN_SETTLEMENT_QUEUE</code> yang lunas di T+2).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Normalisasi seluruh kode status kurir/bank ke kamus kanonik di Silver. 2. Gunakan lookback window T+5 untuk mencocokkan settlement tertunda.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Tiga ekspedisi memakai kode <code>'DELIVERED'</code>, <code>'POD_OK'</code>, dan <code>'200_SELESAI'</code>; model Silver memetakan ketiganya ke <code>'DELIVERED'</code> agar dasbor SLA kurir seragam lintas vendor. Latihan: Mengapa pipeline rekonsiliasi COD perlu melacak tanggal serah-terima uang kurir secara terpisah dari tanggal barang diterima pembeli? Jawaban: Karena uang tunai COD sering disetorkan kurir 1–3 hari setelah paket diterima pembeli.</p>
  <h4>Batas Cakupan</h4>
  <p>Membahas integrasi multi-mitra pembayaran dan logistik secara batch.</p>
  <h4>Keterkaitan</h4>
  <p>Menggabungkan ekstraksi API/berkas (Bab 2 &amp; 5), standardisasi (Bab 6E), dan rekonsiliasi (Bab 8E).</p>
  <h4>Kesalahan umum</h4>
  <p>Membandingkan laporan pembayaran T+0 langsung dengan berkas bank tanpa memperhitungkan jeda settlement hari libur.</p>
  <p><strong>Sumber:</strong> Kimball &amp; Caserta (2004), <em>Data Warehouse ETL Toolkit</em> (<a href="https://people.wou.edu/~chenz/ORACLE/Data%20Warehouse%20ETL%20Toolkit1.pdf">PDF</a>)</p>
  </details>
  <details>
  <summary><h3>D. Mart Performa Kampanye Iklan, Voucher Promo, dan Atribusi Penjualan</h3></summary>
  <p><strong>Catatan:</strong> Menggabungkan data biaya iklan internal/eksternal dengan konversi pesanan untuk analisis ROI.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mencegah pembagian ganda nilai voucher lintas item dan menyatukan biaya iklan harian dengan atribusi transaksi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Aturan alokasi voucher keranjang (Bab 9A): diskon keranjang Rp50.000 pada 2 item seharga Rp150.000 dan Rp50.000 dialokasikan proporsional Rp37.500 (75%) dan Rp12.500 (25%).</li>
    <li>Menggabungkan biaya kampanye dari API iklan eksternal (harian) dengan konversi pesanan di level <code>campaign_id &times; tanggal</code>.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Biaya iklan kampanye A = Rp20.000.000; pesanan terhubung menghasilkan Net GMV = Rp140.000.000. ROAS = 140.000.000 / 20.000.000 = 7,0x (atau rasio biaya iklan = 14,3%).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Agregasikan biaya iklan per <code>(campaign_id, date)</code> dan GMV per <code>(campaign_id, date)</code> di CTE terpisah sebelum digabung (mencegah many-to-many join!). 2. Alokasikan diskon keranjang proporsional ke tiap item.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Menggabungkan tabel <code>biaya_iklan_harian</code> (10 baris per kampanye) langsung ke <code>pesanan_teratribusi</code> (5.000 baris) akan menggandakan total biaya iklan 500 kali lipat. Pra-agregasi kedua sisi per <code>(campaign_id, tanggal)</code> sebelum join menjaga total tetap persis Rp20.000.000. Latihan: Apa syarat agar ROAS antar-kategori produk tetap adil? Jawaban: Gunakan Net GMV (setelah pembatalan dan diskon penjual) sebagai pembilang, bukan Gross GMV sebelum batal.</p>
  <h4>Batas Cakupan</h4>
  <p>Membahas pemodelan mart promo dan atribusi iklan batch e-commerce.</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan pencegahan fan-out join Bab 7B dan grain Bab 9A.</p>
  <h4>Kesalahan umum</h4>
  <p>Melakukan <code>JOIN</code> langsung tabel biaya iklan harian dengan tabel detail item pesanan.</p>
  <p><strong>Sumber:</strong> Kimball &amp; Ross (2013), <em>The Data Warehouse Toolkit</em> (ed. 3), Bab 18 (<a href="https://www.kimballgroup.com/data-warehouse-business-intelligence-resources/kimball-techniques/dimensional-modeling-techniques/">kimballgroup.com</a>)</p>
  </details>
  <details>
  <summary><h3>E. Pelajaran Arsitektur: Skalabilitas, Isolasi Kegagalan, dan Biaya di Skala Besar</h3></summary>
  <p><strong>Catatan:</strong> Ringkasan praktik terbaik yang menjaga pipeline e-commerce tetap andal saat lalu lintas ekstrem.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menerapkan isolasi blast radius, partisi ketat, dan Write-Audit-Publish untuk ketahanan operasional puncak.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Isolasi Blast Radius: pecah DAG besar menjadi modul domain (Orders, Payments, Logistics, Ads) yang terhubung via Asset.</li>
    <li>Uji beban (stress test) 3x–5x volume harian sebelum kampanye puncak (11.11 / 12.12).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Memecah 1 DAG monolit berisi 120 model (durasi 110 menit) menjadi 4 DAG domain paralel berprioritas memangkas waktu terbit mart keuangan menjadi 22 menit (5 kali lebih cepat).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pecah DAG monolitik berdasarkan SLA bisnis. 2. Lakukan uji kapasitas worker dan kuota warehouse sebelum musim kampanye besar.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Saat modul API kurir C mengalami gangguan pada puncak 12.12, isolasi domain membuat mart pembayaran dan Seller Center tetap terbit normal, sementara mart logistik hanya menandai keterlambatan untuk kurir C saja. Latihan: Mengapa DAG monolitik tunggal berbahaya di perusahaan e-commerce besar? Jawaban: Satu kegagalan kecil di sumber non-kritis dapat memblokir atau memperlambat pembaruan seluruh metrik bisnis inti.</p>
  <h4>Batas Cakupan</h4>
  <p>Membahas pelajaran skalabilitas dan ketahanan arsitektur batch e-commerce.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan seluruh materi ke tata kelola Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Menumpuk seluruh domain bisnis ke dalam satu DAG raksasa yang berjalan di satu waktu bersamaan tanpa prioritas.</p>
  <p><strong>Sumber:</strong> Kleppmann (2017), <em>Designing Data-Intensive Applications</em>, Bab 9 (Batch Processing)</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Tata Kelola Pipeline Produksi, CI/CD Data, dan Daftar Periksa Siap Produksi</h2></summary>
<p><strong>Catatan:</strong> Bab penutup ini membahas alur CI/CD untuk Airflow dan dbt (Slim CI), manajemen lingkungan dev/staging/prod, serta daftar periksa audit siap produksi.</p>
  <details>
  <summary><h3>A. Lingkungan Terisolasi (Dev, Staging, Prod) dan Zero-Copy Cloning di Warehouse</h3></summary>
  <p><strong>Catatan:</strong> Menguji perubahan pipeline secara realistis tanpa menyalin terabyte data produksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memanfaatkan skema sandbox per pengembang serta fitur cloning instan warehouse sebelum rilis ke produksi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Setiap pengembang dbt menulis ke skema pribadinya (<code>dev_nama</code>), bukan skema bersama.</li>
    <li>Pada warehouse modern (Snowflake Zero-Copy Clone, Iceberg branching), membuat salinan staging dari tabel produksi 10 TB selesai dalam detik tanpa biaya duplikasi penyimpanan dasar.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Membuat salinan fisik tabel 10 TB memakan waktu berjam-jam dan biaya ganda; Zero-Copy Clone hanya menyalin penunjuk metadata (~0 KB tambahan awal) hingga ada baris yang diubah.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Konfigurasikan target <code>dev</code> per pengembang di dbt. 2. Gunakan clone atau sampel partisi 7 hari terakhir untuk pengujian PR di CI.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pengembang menguji perubahan <code>fct_orders</code> di skema <code>pr_104</code> atas clone tabel produksi 14 hari terakhir, memverifikasi hasil tanpa risiko menyentuh tabel <code>prod</code>. Latihan: Mengapa memberi akses tulis ke skema <code>prod</code> dari laptop lokal pengembang dilarang keras? Jawaban: Satu kesalahan perintah <code>dbt run --full-refresh</code> lokal dapat menimpa atau mengosongkan tabel produksi yang sedang dibaca seluruh perusahaan.</p>
  <h4>Batas Cakupan</h4>
  <p>Membahas isolasi lingkungan pengembangan dan staging pipeline data.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi dasar proses CI/CD di Bab 18B.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengembangkan dan menguji perubahan model ETL langsung pada skema database produksi.</p>
  <p><strong>Sumber:</strong> Snowflake Documentation, <em>Zero-Copy Cloning &amp; Environment Isolation</em> (<a href="https://docs.snowflake.com/en/user-guide/object-clone">docs.snowflake.com</a>)</p>
  </details>
  <details>
  <summary><h3>B. CI/CD Pipeline Data: Linting SQL (SQLFluff), Slim CI dbt, dan Validasi DAG Airflow</h3></summary>
  <p><strong>Catatan:</strong> Otomasi pemeriksaan mutu kode dan eksekusi terarah pada setiap Pull Request.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menerapkan <code>dbt build --select state:modified+</code> (Slim CI) serta uji parse DAG Airflow di GitHub Actions.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Linting: <code>SQLFluff</code> menjaga gaya penulisan SQL seragam; uji import Python memastikan semua file DAG bebas syntax error atau siklus.</li>
    <li>Slim CI dbt: membandingkan <code>manifest.json</code> produksi sehingga CI hanya membangun dan menguji model yang diubah beserta turunannya (<code>state:modified+</code>).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Dalam proyek berisi 200 model dbt, PR yang mengubah 2 model dan berdampak pada 5 model hilir hanya menjalankan 7/200 model di Slim CI (penghematan komputasi CI 96,5%).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Simpan artefak <code>manifest.json</code> produksi terbaru untuk pembanding Slim CI. 2. Wajibkan lulus linting, uji parse DAG, dan Slim CI sebelum merge ke <code>main</code>.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: PR menambahkan koma berlebih (trailing comma) atau kesalahan sintaks di DAG Python; GitHub Actions langsung menolak PR dalam 20 detik sebelum DAG sempat masuk ke Scheduler produksi. Latihan: Apa syarat mutlak agar mode <code>state:modified+</code> pada Slim CI dbt berfungsi? Jawaban: Tersedia berkas <code>manifest.json</code> dari eksekusi produksi terkini sebagai baseline perbandingan.</p>
  <h4>Batas Cakupan</h4>
  <p>Membahas praktik CI/CD khusus Airflow dan dbt.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi pengujian Bab 13 dan tata kelola Bab 18A.</p>
  <h4>Kesalahan umum</h4>
  <p>Menjalankan ulang seluruh 200 model <code>full-refresh</code> di setiap commit Pull Request kecil.</p>
  <p><strong>Sumber:</strong> dbt Labs, <em>dbt Developer Hub: Testing &amp; Source Freshness</em> (<a href="https://docs.getdbt.com/docs/build/data-tests">docs.getdbt.com</a>)</p>
  </details>
  <details>
  <summary><h3>C. Manajemen Perubahan Skema Berkelanjutan (Backwards-Compatible Schema Evolution)</h3></summary>
  <p><strong>Catatan:</strong> Merilis perubahan tabel mart Gold tanpa mematahkan dasbor BI dan pengguna hilir.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menerapkan pola <em>Expand-and-Contract</em> serta periode depresiasi kolom sebelum menghapus kolom lama.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Jangan langsung mengganti nama atau menghapus kolom aktif di mart Gold.</li>
    <li>Langkah aman: (1) Tambahkan kolom baru berdampingan dengan kolom lama; (2) Umumkan masa transisi (mis. 14–30 hari) dan pantau penggunaan lewat log kueri BI; (3) Hapus kolom lama setelah 0 pembaca aktif.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Menghapus kolom lama tanpa masa transisi mematahkan dasbor eksekutif seketika; mempertahankan kolom ganda selama 21 hari memberi waktu migrasi bagi 12 pemilik dasbor BI tanpa insiden.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tambah kolom baru sebagai fase Expand. 2. Beri label <code>[DEPRECATED]</code> pada deskripsi katalog kolom lama. 3. Hapus pada fase Contract hanya setelah query log mengonfirmasi nol pemakaian.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Kolom <code>total_harga</code> diganti menjadi <code>gross_amount_idr</code>. Keduanya dipertahankan selama 3 minggu di <code>fct_orders</code>, semua dasbor Looker/Tableau dimigrasikan, baru <code>total_harga</code> dihapus. Latihan: Kapan perubahan kolom di model dbt aman dilakukan tanpa fase transisi? Jawaban: Saat kolom tersebut baru saja dibuat atau graf lineage &amp; log kueri BI membuktikan belum ada konsumen hilir.</p>
  <h4>Batas Cakupan</h4>
  <p>Membahas evolusi skema aman pada lapisan penyajian mart.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan analisis dampak lineage Bab 16B dengan rilis produksi.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengganti nama kolom langsung pada mart Gold tanpa memeriksa dasbor BI yang terhubung.</p>
  <p><strong>Sumber:</strong> Kimball &amp; Ross (2013), <em>The Data Warehouse Toolkit</em> (ed. 3), Bab 18 (<a href="https://www.kimballgroup.com/data-warehouse-business-intelligence-resources/kimball-techniques/dimensional-modeling-techniques/">kimballgroup.com</a>)</p>
  </details>
  <details>
  <summary><h3>D. Dokumentasi Pipeline, Kamus Data Terpusat, dan Serah Terima Operasional</h3></summary>
  <p><strong>Catatan:</strong> Menjadikan pengetahuan pipeline mudah ditemukan oleh analis bisnis maupun insinyur baru.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memanfaatkan deskripsi YAML dbt, kamus metrik, dan dokumentasi arsitektur DAG yang selalu mutakhir.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Dokumentasikan definisi bisnis tiap kolom dan model di YAML dbt (muncul otomatis di <code>dbt docs</code>).</li>
    <li>Tetapkan pemilik (<code>owner</code>) di level metadata model dan DAG agar selalu jelas siapa penanggung jawab domain.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Proyek dengan 100% cakupan deskripsi model mart dan pemilik domain memangkas pertanyaan ad-hoc analis ke tim insinyur data hingga separuhnya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Wajibkan deskripsi pada setiap tabel dan kolom mart Gold di PR review. 2. Isi atribut <code>doc_md</code> pada setiap DAG Airflow.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Analis baru ragu apakah <code>net_revenue</code> sudah dikurangi biaya voucher penjual; deskripsi YAML di katalog dbt menjelaskan definisi rumus dan link model asalnya secara eksplisit. Latihan: Apa manfaat menyematkan <code>owner</code> pada metadata model dan DAG? Jawaban: Otomatis merutekan alert kegagalan serta mempermudah peninjauan PR ke tim pemilik domain yang tepat.</p>
  <h4>Batas Cakupan</h4>
  <p>Membahas dokumentasi katalog dan kepemilikan pipeline.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi tata kelola lineage Bab 16B.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpan definisi metrik perusahaan hanya di kepala pembuat skrip tanpa dokumentasi YAML.</p>
  <p><strong>Sumber:</strong> dbt Labs, <em>dbt Developer Hub: Testing &amp; Source Freshness</em> (<a href="https://docs.getdbt.com/docs/build/data-tests">docs.getdbt.com</a>)</p>
  </details>
  <details>
  <summary><h3>E. Daftar Periksa Audit Siap Produksi Pipeline ETL (Production Readiness Checklist)</h3></summary>
  <p><strong>Catatan:</strong> Verifikasi akhir sebelum mempromosikan pipeline batch baru ke jadwal produksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengaudit pipeline terhadap 6 pilar: idempotensi, kualitas, keamanan, performa, observabilitas, dan CI/CD.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pilar Idempotensi: memakai <code>{{ ds }}</code>, aman di-retry/backfill tanpa duplikasi.</li>
    <li>Pilar Kualitas &amp; Keamanan: tes <code>unique/not_null/freshness</code> aktif, rekonsiliasi angka cocok, rahasia di Secret Manager, PII terproteksi.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Daftar periksa berjumlah 12 butir kendali (2 butir per pilar dari 6 pilar utama); rilis produksi dinyatakan layak hanya apabila skor kepatuhan mencapai 12/12 (100%).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Lakukan tinjauan 12 butir pada setiap DAG dan model mart baru. 2. Pastikan uji coba backfill 3 hari sukses bersih di staging sebelum mengaktifkan jadwal produksi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Audit pra-rilis DAG baru menemukan skor 11/12 (sensor masih memakai <code>mode='poke'</code> berdurasi 3 jam); setelah diubah ke <code>deferrable=True</code> menjadi 12/12, DAG diaktifkan ke produksi dengan aman. Latihan: Mengapa uji coba backfill beberapa hari wajib dilakukan sebelum rilis? Jawaban: Untuk membuktikan pipeline benar-benar deterministik, idempoten, dan tidak melebihi batas kuota atau waktu SLA.</p>
  <h4>Batas Cakupan</h4>
  <p>Membahas daftar periksa kesiapan produksi seluruh materi Buku 13.</p>
  <h4>Keterkaitan</h4>
  <p>Merangkum seluruh Buku 13 dari Bab 1 hingga Bab 18D.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengaktifkan jadwal produksi DAG baru segera setelah satu kali uji manual sukses tanpa mengecek idempotensi, timeout, alert, dan proteksi PII.</p>
  <p><strong>Sumber:</strong> Apache Airflow Docs, <em>DAGs</em> (<a href="https://airflow.apache.org/docs/apache-airflow/stable/core-concepts/dags.html">airflow.apache.org</a>)</p>
  </details>
</details>
