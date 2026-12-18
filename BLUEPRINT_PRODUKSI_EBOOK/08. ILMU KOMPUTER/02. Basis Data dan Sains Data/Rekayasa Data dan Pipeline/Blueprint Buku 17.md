<h1>Data Quality: Testing dan Monitoring</h1>

<p><strong>Identitas Blueprint:</strong> Bidang <code>08. ILMU KOMPUTER</code> &rsaquo; Cabang <code>02. Basis Data dan Sains Data</code> &rsaquo; Rumpun <code>Rekayasa Data dan Pipeline</code> &rsaquo; <code>Blueprint Buku 17.md</code>.</p>
<p><strong>Batas Cakupan:</strong> Data quality (completeness, accuracy, consistency, timeliness; testing: Great Expectations, dbt tests; monitoring: data freshness, anomaly detection); aplikasi (data pipeline production); aplikasi di industri. TIDAK membahas testing perangkat lunak (dibahas di Buku 24-29, rumpun Pengujian Perangkat Lunak dan QA)</p>
<p><strong>Target Pembaca &amp; Prasyarat:</strong> Insinyur data, analytics engineer, praktisi MLOps, data steward, serta mahasiswa tingkat akhir ilmu komputer yang memahami dasar SQL, Python, dan alur kerja pipeline analitik.</p>

<h2>Daftar Bab Buku 17</h2>

<details>
<summary><h2>Bab 1: Fondasi dan Dimensi Kualitas Data Modern</h2></summary>

<p><strong>Catatan:</strong> Memetakan mengapa kegagalan data merusak kepercayaan analitik, enam dimensi inti kualitas data, serta posisi buku ini dibanding pengujian perangkat lunak.</p>

  <details>
  <summary><h3>A. Dampak Bisnis dan Biaya Data Buruk pada Organisasi</h3></summary>

  <p><strong>Brief:</strong> Dampak Bisnis dan Biaya Data Buruk pada Organisasi — Menghitung konsekuensi finansial dan operasional akibat data korup yang mengalir hingga dasbor eksekutif dan model prediksi.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 1A: Menghitung konsekuensi finansial dan operasional akibat data korup yang mengalir hingga dasbor eksekutif dan model prediksi.</p>

  <h4>Poin bahasan</h4>
  <p>Biaya koreksi ulang, keputusan bisnis keliru, insiden kepatuhan regulasi, erosi kepercayaan pemangku kepentingan, dan waktu insinyur yang habis untuk pemadaman darurat.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Data defect, downstream blast radius, data downtime, aturan 1-10-100 kualitas data.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Model estimasi downtime: Biaya = Durasi(jam) x (Biaya_SDM + Kerugian_Keputusan/jam). Misal 6 jam keterlambatan laporan tagihan dengan dampak Rp45 juta/jam menghasilkan kerugian Rp270 juta.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Perusahaan ritel meluncurkan promosi diskon ganda karena kolom mata uang tercampur antara IDR dan USD di tabel fakta penjualan. Latihan: taksir kerugian 4 skenario insiden data nyata di tempat kerja.</p>

  <h4>Batas Cakupan</h4>
  <p>Membahas dampak kualitas data pada pipeline analitik; tidak membahas pengujian kode aplikasi seperti unit test UI (Buku 24–29).</p>

  <h4>Keterkaitan</h4>
  <p>Mengawali landasan sebelum mendalami enam dimensi kualitas data pada subbab 1B–1E.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap isu kualitas data hanya urusan tim analitik akhir tanpa keterlibatan produser data hulu.</p>

  <p><strong>Sumber:</strong> <a href="https://www.getdbt.com/blog/getting-started-data-quality-management">dbt Data Quality Management</a>; <a href="https://www.getdbt.com/blog/data-quality-testing">dbt Data Quality Testing</a>.</p>

  </details>

  <details>
  <summary><h3>B. Dimensi Completeness (Kelengkapan) dan Akuntansi Nilai Null</h3></summary>

  <p><strong>Brief:</strong> Dimensi Completeness (Kelengkapan) dan Akuntansi Nilai Null — Merancang pengukuran kelengkapan pada tingkat baris, kolom, dan partisi waktu agar celah data terdeteksi lebih awal.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 1B: Merancang pengukuran kelengkapan pada tingkat baris, kolom, dan partisi waktu agar celah data terdeteksi lebih awal.</p>

  <h4>Poin bahasan</h4>
  <p>Null eksplisit, sentinel tersembunyi (&#x27;N/A&#x27;, -1, string kosong), kelengkapan baris per jendela harian, serta ambang toleransi kolom opsional vs wajib.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Completeness_col = (N_total - N_null_or_blank) / N_total; completeness rate, mandatory field.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung rasio kelengkapan: dari 1.200.000 baris transaksi, terdapat 8.400 nilai NULL dan 1.200 string kosong pada email_pelanggan, sehingga rasio = (1.200.000 - 9.600) / 1.200.000 = 99,20%.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Audit tabel pelanggan menemukan 14% kolom kota bernilai &#x27;unknown&#x27; akibat form registrasi lama. Latihan: tulis kueri SQL untuk mendeteksi nilai sentinel pada 5 kolom teks.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada deteksi kelengkapan data di gudang dan lakehouse; imputasi statistik untuk ML dibahas di buku sains data.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan dimensi kelengkapan ke penulisan ekspektasi `not_null` di Great Expectations (Bab 5) dan dbt (Bab 7).</p>

  <h4>Kesalahan umum</h4>
  <p>Hanya memeriksa `IS NULL` tanpa memindai nilai kosong `&#x27;&#x27;`, spasi tunggal, atau kode dummy seperti `0000-00-00`.</p>

  <p><strong>Sumber:</strong> <a href="https://www.getdbt.com/blog/data-quality-testing">dbt Data Quality Testing</a>; <a href="https://docs.soda.io/">Soda Data Quality Documentation</a>.</p>

  </details>

  <details>
  <summary><h3>C. Dimensi Accuracy (Akurasi) dan Validasi Kebenaran Faktual</h3></summary>

  <p><strong>Brief:</strong> Dimensi Accuracy (Akurasi) dan Validasi Kebenaran Faktual — Memverifikasi sejauh mana nilai dalam tabel mencerminkan kondisi dunia nyata dan sumber otoritatif.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 1C: Memverifikasi sejauh mana nilai dalam tabel mencerminkan kondisi dunia nyata dan sumber otoritatif.</p>

  <h4>Poin bahasan</h4>
  <p>Rekonsiliasi silang terhadap sistem sumber (OLTP/ERP), batas domain fisik dan bisnis, toleransi pembulatan moneter, serta audit sampel manual berkala.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Accuracy_rate = N_sesuai_ground_truth / N_sampel; tolerance epsilon, source-to-target reconciliation.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rekonsiliasi pendapatan harian: selisih absolut |sum(dwh.amount) - sum(erp.amount)| / sum(erp.amount) &lt;= 0,0001 (0,01%). Jika ERP Rp10.000.000.000 dan DWH Rp9.985.000.000, selisih 0,15% memicu alert.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Tabel kurs mencatat nilai tukar USD/IDR sebesar 1.550 karena kehilangan satu angka nol pada parser CSV. Latihan: susun 4 aturan batas kewajaran bisnis untuk tabel pembayaran e-commerce.</p>

  <h4>Batas Cakupan</h4>
  <p>Berfokus pada verifikasi data hasil ekstraksi dan transformasi; tidak membahas audit akuntansi keuangan eksternal.</p>

  <h4>Keterkaitan</h4>
  <p>Berdampingan erat dengan rekonsiliasi saldo pada Bab 8 dan deteksi anomali statistik pada Bab 11.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira data yang tidak null dan bertipe benar otomatis akurat tanpa mencocokkannya dengan sumber otoritatif.</p>

  <p><strong>Sumber:</strong> <a href="https://www.getdbt.com/blog/data-quality-testing">dbt Data Quality Testing</a>; <a href="https://www.conduktor.io/glossary/great-expectations-data-testing-framework">Great Expectations Testing Framework</a>.</p>

  </details>

  <details>
  <summary><h3>D. Dimensi Consistency (Konsistensi) dan Integritas Lintas Sistem</h3></summary>

  <p><strong>Brief:</strong> Dimensi Consistency (Konsistensi) dan Integritas Lintas Sistem — Menjamin satu entitas bisnis memiliki nilai, satuan, format, dan relasi yang seragam di seluruh tabel dan zona analitik.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 1D: Menjamin satu entitas bisnis memiliki nilai, satuan, format, dan relasi yang seragam di seluruh tabel dan zona analitik.</p>

  <h4>Poin bahasan</h4>
  <p>Standarisasi format ISO-8601 dan kode mata uang, integritas referensial antar tabel fakta dan dimensi, aturan lintas kolom, serta keselarasan definisi KPI.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Referential integrity, cross-column rule, semantic consistency, orphan record.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Cek orphan key: SELECT COUNT(*) FROM fact_orders f LEFT JOIN dim_users u ON f.user_id = u.id WHERE u.id IS NULL. Target konsistensi = 0 baris yatim (100% cocok).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dua laporan dashboard menunjukkan jumlah pengguna aktif berbeda 12% karena satu kueri memakai zona waktu UTC dan lainnya WIB. Latihan: temukan 3 potensi inkonsistensi satuan pada pipeline logistik.</p>

  <h4>Batas Cakupan</h4>
  <p>Membahas konsistensi data analitik; konsistensi transaksi basis data ACID dijelaskan pada buku basis data terkait.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi dasar uji `relationships` di dbt (Bab 7) dan tata kelola kontrak data (Bab 14).</p>

  <h4>Kesalahan umum</h4>
  <p>Membiarkan definisi metrik yang sama dihitung ulang secara terpisah di tiap tim BI tanpa satu lapisan semantik.</p>

  <p><strong>Sumber:</strong> <a href="https://www.getdbt.com/blog/getting-started-data-quality-management">dbt Data Quality Management</a>; <a href="https://www.conduktor.io/glossary/dbt-tests-and-data-quality-checks">dbt Tests and Data Quality Checks</a>.</p>

  </details>

  <details>
  <summary><h3>E. Dimensi Timeliness, Freshness, Uniqueness, dan Validity</h3></summary>

  <p><strong>Brief:</strong> Dimensi Timeliness, Freshness, Uniqueness, dan Validity — Melengkapi enam dimensi kualitas data dengan ketepatan waktu kedatangan, keunikan kunci bisnis, dan kepatuhan format.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 1E: Melengkapi enam dimensi kualitas data dengan ketepatan waktu kedatangan, keunikan kunci bisnis, dan kepatuhan format.</p>

  <h4>Poin bahasan</h4>
  <p>Latensi end-to-end ingestion, age of latest record, deduplikasi kunci primer dan komposit, regex/enum validity, serta prioritas dimensi per kasus penggunaan.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Data freshness lag = t_now - max(event_time); uniqueness_ratio = count(distinct pk) / count(pk).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jika SLA freshness adalah &lt;= 30 menit dan max(updated_at) tertinggal 52 menit dari waktu sekarang, maka lag = 52 menit (pelanggaran SLA sebesar 22 menit).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pipeline pesanan mengalami retry ganda sehingga 4.500 baris order_id terduplikasi dan menggembungkan GMV harian. Latihan: petakan matriks prioritas 6 dimensi untuk 3 domain: fintech, ritel, log IoT.</p>

  <h4>Batas Cakupan</h4>
  <p>Ringkasan operasional dimensi waktu dan validitas; monitoring freshness otomatis dibahas mendalam pada Bab 10.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup peta konseptual Bab 1 sebelum masuk ke arsitektur data observability pada Bab 2.</p>

  <h4>Kesalahan umum</h4>
  <p>Menerapkan aturan keunikan pada surrogate key acak namun lupa memeriksa kunci alami transaksi bisnis.</p>

  <p><strong>Sumber:</strong> <a href="https://www.getdbt.com/blog/data-quality-testing">dbt Data Quality Testing</a>; <a href="https://docs.soda.io/">Soda Data Quality Documentation</a>.</p>

  </details>

</details>

<details>
<summary><h2>Bab 2: Kerangka Kerja Data Quality Management dan Observability</h2></summary>

<p><strong>Catatan:</strong> Membedakan pengujian reaktif vs pemantauan proaktif serta merancang lima pilar observability pada platform data produksi.</p>

  <details>
  <summary><h3>A. Perbedaan Data Testing dan Data Observability</h3></summary>

  <p><strong>Brief:</strong> Perbedaan Data Testing dan Data Observability — Memahami kapan assert deterministik cukup dan kapan pemantauan berbasis sinyal statistik diperlukan.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 2A: Memahami kapan assert deterministik cukup dan kapan pemantauan berbasis sinyal statistik diperlukan.</p>

  <h4>Poin bahasan</h4>
  <p>Testing untuk kegagalan yang diketahui (known unknowns) vs observability untuk kegagalan tak terduga (unknown unknowns), cakupan siklus hidup, dan integrasi keduanya.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Known unknowns (rule-based assertion), unknown unknowns (telemetry &amp; anomaly monitoring).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rancang rasio cakupan: wajibkan 100% tabel tier-1 memiliki minimal 4 tes deterministik (unique, not_null, accepted_values, freshness) ditambah pemantauan volume otomatis.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Tabel log perangkat tiba-tiba hanya memuat 30% baris dari rata-rata harian meskipun seluruh tes not_null lulus. Latihan: klasifikasikan 8 insiden data ke ranah testing atau observability.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada observability data; observability infrastruktur seperti CPU/RAM server berada di luar buku ini.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan enam dimensi Bab 1 ke implementasi teknis Bab 5–12.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengandalkan tes manual saja sehingga perubahan distribusi diam-diam tidak pernah tertangkap.</p>

  <p><strong>Sumber:</strong> <a href="https://www.getdbt.com/blog/getting-started-data-quality-management">dbt Data Quality Management</a>; <a href="https://www.conduktor.io/glossary/dbt-tests-and-data-quality-checks">dbt Tests and Data Quality Checks</a>.</p>

  </details>

  <details>
  <summary><h3>B. Lima Pilar Data Observability dalam Produksi</h3></summary>

  <p><strong>Brief:</strong> Lima Pilar Data Observability dalam Produksi — Menerapkan pemantauan terstruktur pada freshness, volume, distribution, schema, dan lineage.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 2B: Menerapkan pemantauan terstruktur pada freshness, volume, distribution, schema, dan lineage.</p>

  <h4>Poin bahasan</h4>
  <p>Definisi operasional tiap pilar, telemetri metadata yang dikumpulkan, frekuensi pengambilan sampel, serta biaya kueri pemantauan.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Freshness, Volume (row count/byte size), Distribution (null%, distinct%, mean), Schema drift, Lineage graph.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pengecekan metadata volume per jam: SELECT table_name, row_count, bytes FROM information_schema.tables; hemat biaya karena tidak memindai isi seluruh baris.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Perubahan tipe kolom `harga` dari INTEGER menjadi STRING menyebabkan metrik rata-rata berhenti tanpa error eksplisit pada pipeline hulu. Latihan: buat checklist sinyal untuk 5 pilar pada satu tabel fakta.</p>

  <h4>Batas Cakupan</h4>
  <p>Pembahasan arsitektural lima pilar; implementasi lineage standar OpenLineage diperinci di Bab 12.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi kerangka kerja monitoring sepanjang paruh kedua buku (Bab 10–16).</p>

  <h4>Kesalahan umum</h4>
  <p>Menyalakan pemindai statistik berat di seluruh tabel staging setiap 5 menit hingga membengkakkan biaya komputasi warehouse.</p>

  <p><strong>Sumber:</strong> <a href="https://www.getdbt.com/blog/getting-started-data-quality-management">dbt Data Quality Management</a>; <a href="https://openlineage.io/docs/">OpenLineage Specification Docs</a>.</p>

  </details>

  <details>
  <summary><h3>C. Piramida Pengujian Data di Pipeline Analitik</h3></summary>

  <p><strong>Brief:</strong> Piramida Pengujian Data di Pipeline Analitik — Menyusun urutan lapisan tes dari uji unit transformasi, uji integrasi antar model, hingga uji kualitas data produksi.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 2C: Menyusun urutan lapisan tes dari uji unit transformasi, uji integrasi antar model, hingga uji kualitas data produksi.</p>

  <h4>Poin bahasan</h4>
  <p>Unit test SQL dengan data mock, tes data generik pada staging dan mart, tes rekonsiliasi end-to-end, serta keseimbangan kecepatan vs keandalan.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Unit test (mock input), Data test (production rows), Integration/Reconciliation test.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Alokasi waktu CI: 70% unit test cepat (&lt; 30 detik), 20% tes integrasi pada sampel cabang PR (&lt; 3 menit), 10% rekonsiliasi menyeluruh pasca-deploy.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Perubahan logika CASE WHEN pada model pajak diuji menggunakan data tiruan 5 baris sebelum menyentuh tabel 200 juta baris di produksi. Latihan: rancang piramida tes untuk pipeline ETL pesanan.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada pengujian transformasi data; tidak membahas pengujian UI atau beban HTTP aplikasi (Buku 24–29).</p>

  <h4>Keterkaitan</h4>
  <p>Mempersiapkan pembaca untuk praktik unit test dbt v1.8+ di Bab 7.</p>

  <h4>Kesalahan umum</h4>
  <p>Menjalankan semua tes langsung pada data produksi berukuran penuh untuk memvalidasi logika SQL sederhana.</p>

  <p><strong>Sumber:</strong> <a href="https://www.conduktor.io/glossary/dbt-tests-and-data-quality-checks">dbt Tests and Data Quality Checks</a>; <a href="https://www.getdbt.com/blog/data-quality-testing">dbt Data Quality Testing</a>.</p>

  </details>

  <details>
  <summary><h3>D. Menentukan Titik Pasang Uji: Source, Staging, Mart, dan Reverse ETL</h3></summary>

  <p><strong>Brief:</strong> Menentukan Titik Pasang Uji: Source, Staging, Mart, dan Reverse ETL — Memilih gerbang validasi strategis di setiap tahap alur data agar cacat terhenti sedekat mungkin dengan sumbernya.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 2D: Memilih gerbang validasi strategis di setiap tahap alur data agar cacat terhenti sedekat mungkin dengan sumbernya.</p>

  <h4>Poin bahasan</h4>
  <p>Pola circuit breaker di ingestion, isolasi baris gagal (quarantine/DLQ), validasi pasca-join, dan gate sebelum sinkronisasi ke CRM/iklan.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Shift-left testing, circuit breaker, quarantine table, dead-letter queue (DLQ).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur gerbang: jika critical_check_fail_rate &gt; 0% di zona staging, hentikan promosi ke zona mart dan alihkan baris melanggar ke tabel `quarantine_orders` untuk investigasi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Kegagalan validasi email di gerbang Reverse ETL mencegah 15.000 kontak rusak terkirim ke platform kampanye email. Latihan: tandai 4 titik uji wajib pada diagram arsitektur ELT sederhana.</p>

  <h4>Batas Cakupan</h4>
  <p>Membahas penempatan gate kualitas data pada pipeline analitik dan operasional.</p>

  <h4>Keterkaitan</h4>
  <p>Berkaitan erat dengan orkestrasi Airflow/CI pada Bab 9 dan pola insiden Bab 13.</p>

  <h4>Kesalahan umum</h4>
  <p>Menempatkan seluruh tes hanya di tabel mart akhir sehingga masalah hulu sulit dilacak dan mahal diperbaiki.</p>

  <p><strong>Sumber:</strong> <a href="https://www.getdbt.com/blog/data-quality-testing">dbt Data Quality Testing</a>; <a href="https://docs.greatexpectations.io/docs/0.18/oss/guides/validation/validate_data_overview/">Great Expectations Validation Workflow</a>.</p>

  </details>

  <details>
  <summary><h3>E. Prioritisasi Tabel Kritis (Tiering) dan Tata Kelola Kepemilikan</h3></summary>

  <p><strong>Brief:</strong> Prioritisasi Tabel Kritis (Tiering) dan Tata Kelola Kepemilikan — Mengelompokkan aset data berdasarkan dampak bisnis agar upaya kualitas terfokus pada tabel bernilai tinggi.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 2E: Mengelompokkan aset data berdasarkan dampak bisnis agar upaya kualitas terfokus pada tabel bernilai tinggi.</p>

  <h4>Poin bahasan</h4>
  <p>Kriteria Tier-0/1/2/3, penetapan data owner dan data steward, matriks RACI penanganan insiden, serta target cakupan uji per tier.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Tier-0 (regulasi/finansial), Tier-1 (eksekutif/ML inti), Tier-2 (analitik tim), Tier-3 (eksplorasi ad-hoc).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Aturan cakupan: Tier-0 wajib &gt;= 95% kolom kunci teruji dan SLA freshness &lt;= 15 menit; Tier-3 cukup pemantauan schema drift dasar.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah perusahaan SaaS memangkas 60% alert palsu dengan menghentikan notifikasi PagerDuty pada tabel sandbox Tier-3. Latihan: klasifikasikan 10 tabel contoh ke dalam 4 tier.</p>

  <h4>Batas Cakupan</h4>
  <p>Berfokus pada prioritas operasional kualitas data, bukan kerangka hukum kepatuhan korporat penuh.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi masukan langsung untuk perancangan SLA/SLO pada Bab 14.</p>

  <h4>Kesalahan umum</h4>
  <p>Memperlakukan tabel eksperimen sementara sama kritisnya dengan tabel laporan keuangan sehingga tim mengalami kelelahan alert.</p>

  <p><strong>Sumber:</strong> <a href="https://www.getdbt.com/blog/getting-started-data-quality-management">dbt Data Quality Management</a>; <a href="https://docs.soda.io/">Soda Data Quality Documentation</a>.</p>

  </details>

</details>

<details>
<summary><h2>Bab 3: Data Profiling dan Pemetaan Kondisi Awal</h2></summary>

<p><strong>Catatan:</strong> Menggunakan teknik profiling statistik dan struktural untuk mengenali anomali tersembunyi sebelum menulis aturan validasi.</p>

  <details>
  <summary><h3>A. Statistik Ringkasan untuk Profiling Kolom Numerik</h3></summary>

  <p><strong>Brief:</strong> Statistik Ringkasan untuk Profiling Kolom Numerik — Mengukur sebaran nilai numerik guna menetapkan ambang batas validasi berbasis bukti empiris.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 3A: Mengukur sebaran nilai numerik guna menetapkan ambang batas validasi berbasis bukti empiris.</p>

  <h4>Poin bahasan</h4>
  <p>Minimum, maksimum, mean, median, kuartil (Q1/Q3), standar deviasi, persentase nol/negatif, dan distribusi ekor panjang.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>IQR = Q3 - Q1; batas pencar Tukey = [Q1 - 1,5*IQR, Q3 + 1,5*IQR].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pada kolom nominal transaksi dengan Q1=50.000 dan Q3=250.000 (IQR=200.000), batas atas wajar = 250.000 + 300.000 = 550.000 sebagai titik inspeksi awal outlier.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Profiling kolom umur pengguna menemukan nilai maksimum 214 dan minimum -5 dari bug input tanggal lahir. Latihan: susun kueri SQL profil numerik lengkap dalam satu scan tabel.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada profiling kualitas data; teori statistika deskriptif mendalam dibahas pada Buku 18.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi langkah awal sebelum menyusun Expectation Suite di Bab 5.</p>

  <h4>Kesalahan umum</h4>
  <p>Menetapkan batas aturan secara tebakan tanpa memotret distribusi historis data terlebih dahulu.</p>

  <p><strong>Sumber:</strong> <a href="https://www.conduktor.io/glossary/great-expectations-data-testing-framework">Great Expectations Testing Framework</a>; <a href="https://docs.soda.io/">Soda Data Quality Documentation</a>.</p>

  </details>

  <details>
  <summary><h3>B. Profiling Kolom Kategorikal, Kardinalitas, dan Teks</h3></summary>

  <p><strong>Brief:</strong> Profiling Kolom Kategorikal, Kardinalitas, dan Teks — Mendeteksi ledakan kategori tak terduga, salah ketik, variasi huruf besar-kecil, dan karakter tak terlihat.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 3B: Mendeteksi ledakan kategori tak terduga, salah ketik, variasi huruf besar-kecil, dan karakter tak terlihat.</p>

  <h4>Poin bahasan</h4>
  <p>Jumlah nilai unik (cardinality), frekuensi top-N, panjang string min/maks, deteksi pola regex, spasi berlebih, serta encoding UTF-8.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Cardinality ratio = distinct_count / total_rows; dominasi kategori, pattern histogram.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jika kolom `kode_provinsi` yang seharusnya berjumlah 38 nilai unik tiba-tiba memiliki 64 nilai unik, selisih 26 kategori menandakan spasi ganda, huruf kecil, atau kode usang.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Kolom metode pembayaran menyimpan &#x27;QRIS&#x27;, &#x27;qris&#x27;, dan &#x27;QRIS &#x27; sebagai tiga nilai berbeda sehingga laporan terpecah. Latihan: buat aturan normalisasi untuk 5 contoh string kotor.</p>

  <h4>Batas Cakupan</h4>
  <p>Membahas pemindaian kualitas kolom teks dan kategorikal; tidak membahas pemrosesan NLP.</p>

  <h4>Keterkaitan</h4>
  <p>Mendukung pembuatan uji `accepted_values` di Bab 7 dan aturan SodaCL di Bab 8.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan `distinct_count` eksak pada kolom ratusan juta baris tanpa estimasi `APPROX_COUNT_DISTINCT` saat profiling rutin.</p>

  <p><strong>Sumber:</strong> <a href="https://www.getdbt.com/blog/data-quality-testing">dbt Data Quality Testing</a>; <a href="https://docs.soda.io/">Soda Data Quality Documentation</a>.</p>

  </details>

  <details>
  <summary><h3>C. Deteksi Pola Format, Regex, dan Validasi Sintaksis</h3></summary>

  <p><strong>Brief:</strong> Deteksi Pola Format, Regex, dan Validasi Sintaksis — Menyusun pola ekspresi reguler yang presisi dan aman terhadap backtracking untuk memvalidasi email, telepon, dan kode identifikasi.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 3C: Menyusun pola ekspresi reguler yang presisi dan aman terhadap backtracking untuk memvalidasi email, telepon, dan kode identifikasi.</p>

  <h4>Poin bahasan</h4>
  <p>Struktur regex untuk format ISO tanggal, UUID, kode pos, nomor telepon E.164, serta risiko performa catastrophic backtracking.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pola E.164: ^\+[1-9]\d{1,14}$; panjang karakter terbatas, anchored pattern (^...$).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Uji format email dasar di SQL/Python: r&#x27;^[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}$&#x27;. Hitung rasio baris yang gagal cocok untuk menentukan tingkat keparahan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Parser nomor telepon gagal membedakan format lokal `0812...` dan internasional `+62812...`. Latihan: uji 6 sampel string terhadap pola regex dan identifikasi false negative.</p>

  <h4>Batas Cakupan</h4>
  <p>Membahas validasi sintaksis tingkat kolom; verifikasi kepemilikan email/OTP berada di lapisan aplikasi.</p>

  <h4>Keterkaitan</h4>
  <p>Dipakai langsung pada `expect_column_values_to_match_regex` di Great Expectations (Bab 5).</p>

  <h4>Kesalahan umum</h4>
  <p>Menulis regex yang terlalu ketat sehingga menolak alamat email valid dengan subdomain atau tanda tambah (+).</p>

  <p><strong>Sumber:</strong> <a href="https://www.conduktor.io/glossary/great-expectations-data-testing-framework">Great Expectations Testing Framework</a>; <a href="https://docs.soda.io/">Soda Data Quality Documentation</a>.</p>

  </details>

  <details>
  <summary><h3>D. Profiling Relasi Lintas Kolom dan Dependensi Fungsional</h3></summary>

  <p><strong>Brief:</strong> Profiling Relasi Lintas Kolom dan Dependensi Fungsional — Menemukan ketidaksesuaian logis antara dua kolom atau lebih dalam satu baris transaksi.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 3D: Menemukan ketidaksesuaian logis antara dua kolom atau lebih dalam satu baris transaksi.</p>

  <h4>Poin bahasan</h4>
  <p>Urutan kronologis (created_at &lt;= updated_at &lt;= shipped_at), persamaan aritmatika (subtotal + pajak - diskon = total), serta ketergantungan bersyarat.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Invarian baris: total == subtotal + tax - discount; temporal ordering invariant.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung jumlah pelanggaran: SELECT COUNT(*) FROM orders WHERE shipped_at &lt; paid_at. Nilai normal harus 0 kecuali ada bukti pencatatan backdating yang sah.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dataset pengembalian dana menunjukkan nilai `refund_amount` lebih besar daripada `gross_amount` pada 1,2% kasus akibat konversi kurs ganda. Latihan: rumuskan 5 aturan lintas kolom untuk tabel reservasi hotel.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada verifikasi logika antar kolom dalam satu tabel analitik.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi profiling kolom tunggal menuju aturan bisnis kompleks di Bab 6 dan 7.</p>

  <h4>Kesalahan umum</h4>
  <p>Hanya memvalidasi setiap kolom secara terisolasi sehingga kesalahan hubungan antar kolom lolos tanpa peringatan.</p>

  <p><strong>Sumber:</strong> <a href="https://www.getdbt.com/blog/data-quality-testing">dbt Data Quality Testing</a>; <a href="https://docs.greatexpectations.io/docs/0.18/oss/guides/validation/validate_data_overview/">Great Expectations Validation Workflow</a>.</p>

  </details>

  <details>
  <summary><h3>E. Strategi Sampling Cerdas untuk Profiling Dataset Besar</h3></summary>

  <p><strong>Brief:</strong> Strategi Sampling Cerdas untuk Profiling Dataset Besar — Menjalankan profiling pada tabel bermiliar baris secara cepat dan hemat biaya tanpa kehilangan sinyal anomali penting.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 3E: Menjalankan profiling pada tabel bermiliar baris secara cepat dan hemat biaya tanpa kehilangan sinyal anomali penting.</p>

  <h4>Poin bahasan</h4>
  <p>Sampling acak seragam, stratified sampling per tanggal/region, window scan terbaru (N hari terakhir), dan estimasi hiperloglog.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Ukuran sampel margin error e: n = (z^2 * p * (1-p)) / e^2. Untuk z=1,96, p=0,5, e=0,01 diperoleh n ≈ 9.604 baris.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk tabel 5 miliar baris, lakukan `TABLESAMPLE BERNOULLI (0.1)` pada partisi 7 hari terakhir guna memangkas biaya scan &gt; 95% saat eksplorasi awal.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Profiling awal pada tabel log klik menggunakan sampel acak melewatkan kode negara langka; beralih ke stratified sampling mengungkap masalah format pada negara kecil. Latihan: pilih strategi sampling untuk 3 skenario beban data.</p>

  <h4>Batas Cakupan</h4>
  <p>Membahas teknik sampling operasional untuk profiling; teori penarikan sampel survei dibahas pada buku statistika.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi jembatan efisiensi biaya sebelum menjalankan pipeline validasi otomatis di Bab 4.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghitung kelengkapan dan keunikan kunci primer hanya dari sampel kecil karena duplikat global dapat tersembunyi antar partisi.</p>

  <p><strong>Sumber:</strong> <a href="https://www.conduktor.io/glossary/great-expectations-data-testing-framework">Great Expectations Testing Framework</a>; <a href="https://www.getdbt.com/blog/getting-started-data-quality-management">dbt Data Quality Management</a>.</p>

  </details>

</details>

<details>
<summary><h2>Bab 4: Desain Strategi Validasi Batch dan Streaming</h2></summary>

<p><strong>Catatan:</strong> Merancang arsitektur pengujian yang selaras dengan ritme pemrosesan data, baik pemuatan batch harian maupun aliran kejadian real-time.</p>

  <details>
  <summary><h3>A. Validasi Data Batch: Full Scan vs Incremental Window</h3></summary>

  <p><strong>Brief:</strong> Validasi Data Batch: Full Scan vs Incremental Window — Memilih cakupan pemeriksaan yang seimbang antara akurasi deteksi historis dan biaya komputasi harian.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 4A: Memilih cakupan pemeriksaan yang seimbang antara akurasi deteksi historis dan biaya komputasi harian.</p>

  <h4>Poin bahasan</h4>
  <p>Full-table validation untuk tabel dimensi kecil, incremental partition validation untuk tabel fakta besar, serta pemindaian ulang periodik untuk koreksi telat (late-arriving data).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Biaya scan inkremental ≈ ukuran_partisi_harian * biaya_per_TB; lookback window W hari.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pada tabel 10 TB berpartisi harian (15 GB/hari), validasi lookback 3 hari hanya memindai 45 GB (0,45% ukuran tabel) dengan penghematan &gt; 99%.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Tim data menurunkan tagihan warehouse bulanan sebesar 48% setelah membatasi uji unik harian hanya pada partisi 7 hari terakhir untuk tabel event. Latihan: tentukan mode scan untuk 5 tabel tipikal.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada efisiensi validasi batch di gudang data dan lakehouse.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi pertimbangan konfigurasi Batch Request di Great Expectations (Bab 5) dan filter `where` di dbt (Bab 7).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengevaluasi ulang data 5 tahun lalu setiap jam meskipun partisi historis tersebut bersifat immutable.</p>

  <p><strong>Sumber:</strong> <a href="https://docs.greatexpectations.io/docs/0.18/oss/guides/validation/validate_data_overview/">Great Expectations Validation Workflow</a>; <a href="https://www.getdbt.com/blog/data-quality-testing">dbt Data Quality Testing</a>.</p>

  </details>

  <details>
  <summary><h3>B. Validasi Data Streaming dengan Micro-Batch dan Sampling</h3></summary>

  <p><strong>Brief:</strong> Validasi Data Streaming dengan Micro-Batch dan Sampling — Menerapkan pengecekan kualitas pada aliran data Kafka/Flink tanpa menambah latensi tinggi di jalur utama.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 4B: Menerapkan pengecekan kualitas pada aliran data Kafka/Flink tanpa menambah latensi tinggi di jalur utama.</p>

  <h4>Poin bahasan</h4>
  <p>Validasi per jendela waktu (10–60 detik), validasi skema di tepi produser, sampling setiap pesan ke-N, dan validasi adaptif saat anomali naik.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Throughput overhead = (t_validate / window_size); dead-letter topic untuk pesan gagal.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jika aliran memproses 20.000 pesan/detik dan validasi penuh memakan 0,5 ms/pesan, gunakan validasi skema ringan 100% + validasi bisnis mendalam pada sampel 5% (1.000 pesan/detik).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Validator streaming mengarahkan payload JSON dengan field wajib hilang ke topic DLQ sehingga konsumen analitik tidak pernah crash. Latihan: rancang alur penanganan pesan cacat tanpa memblokir consumer group.</p>

  <h4>Batas Cakupan</h4>
  <p>Membahas validasi kualitas aliran data; arsitektur internal broker Kafka dan Flink dibahas di Buku 14.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi strategi batch subbab 4A menuju deteksi anomali real-time di Bab 11.</p>

  <h4>Kesalahan umum</h4>
  <p>Menempatkan kueri lookup eksternal sinkron di setiap pesan stream hingga menyebabkan backpressure dan lag melonjak.</p>

  <p><strong>Sumber:</strong> <a href="https://www.conduktor.io/glossary/great-expectations-data-testing-framework">Great Expectations Testing Framework</a>; <a href="https://www.conduktor.io/glossary/dbt-tests-and-data-quality-checks">dbt Tests and Data Quality Checks</a>.</p>

  </details>

  <details>
  <summary><h3>C. Pola Circuit Breaker: Stop, Warn, atau Quarantine</h3></summary>

  <p><strong>Brief:</strong> Pola Circuit Breaker: Stop, Warn, atau Quarantine — Menentukan tindakan otomatis yang tepat ketika suatu aturan kualitas data gagal pada pipeline produksi.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 4C: Menentukan tindakan otomatis yang tepat ketika suatu aturan kualitas data gagal pada pipeline produksi.</p>

  <h4>Poin bahasan</h4>
  <p>Fail-fast (hentikan pipeline), soft-fail/warn (lanjutkan dengan notifikasi), dan quarantine/write-audit-publish (isolasi baris rusak sambil meloloskan baris bersih).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Severity levels: ERROR (halt/block), WARN (alert &amp; pass), QUARANTINE (split output).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Terapkan kebijakan berlapis: jika pelanggaran primary key &gt; 0 → ERROR (halt); jika nilai null kolom opsional naik dari 2% ke 5% → WARN; jika format telepon salah &lt; 1% → QUARANTINE.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Penerapan pola Write-Audit-Publish (WAP) memastikan dashboard direksi selalu menyajikan snapshot kemarin yang valid sampai data hari ini lulus audit. Latihan: tetapkan kebijakan aksi untuk 6 skenario kegagalan.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada penanganan kegagalan kualitas data; tidak membahas mekanisme retry jaringan orkestrator.</p>

  <h4>Keterkaitan</h4>
  <p>Dipakai saat mengonfigurasi severity dbt (Bab 7) dan Actions Great Expectations (Bab 6).</p>

  <h4>Kesalahan umum</h4>
  <p>Menghentikan seluruh pipeline bisnis karena satu kolom teks opsional bernilai tidak standar di 0,01% baris.</p>

  <p><strong>Sumber:</strong> <a href="https://docs.greatexpectations.io/docs/0.18/oss/guides/validation/validate_data_overview/">Great Expectations Validation Workflow</a>; <a href="https://www.conduktor.io/glossary/dbt-tests-and-data-quality-checks">dbt Tests and Data Quality Checks</a>.</p>

  </details>

  <details>
  <summary><h3>D. Mengelola False Positive dan False Negative pada Aturan Uji</h3></summary>

  <p><strong>Brief:</strong> Mengelola False Positive dan False Negative pada Aturan Uji — Menyeimbangkan sensitivitas aturan agar tidak membombardir tim dengan alarm palsu maupun melewatkan kerusakan nyata.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 4D: Menyeimbangkan sensitivitas aturan agar tidak membombardir tim dengan alarm palsu maupun melewatkan kerusakan nyata.</p>

  <h4>Poin bahasan</h4>
  <p>Presisi dan recall sistem deteksi kualitas, kalibrasi ambang batas berbasis musiman (weekend vs weekday), serta mekanisme pengecualian terjadwal.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Precision = TP / (TP + FP); Recall = TP / (TP + FN); F1 = 2*(P*R)/(P+R).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jika selama sebulan muncul 40 peringatan kualitas dan hanya 10 yang merupakan insiden nyata, presisi = 10/40 = 25% (sinyal kelelahan alert tinggi).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Aturan ambang statis &#x27;row_count &gt; 100.000&#x27; memicu alarm palsu setiap hari Minggu karena trafik B2B turun alami 70%. Latihan: ubah 3 aturan statis menjadi aturan sadar hari kerja.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada kalibrasi aturan validasi data; evaluasi model ML umum dibahas pada buku machine learning.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi jembatan penting ke algoritma deteksi anomali adaptif di Bab 11.</p>

  <h4>Kesalahan umum</h4>
  <p>Menonaktifkan aturan yang sering berbunyi alih-alih memperbaiki ambang batas atau akar masalah datanya.</p>

  <p><strong>Sumber:</strong> <a href="https://www.getdbt.com/blog/getting-started-data-quality-management">dbt Data Quality Management</a>; <a href="https://docs.soda.io/">Soda Data Quality Documentation</a>.</p>

  </details>

  <details>
  <summary><h3>E. Dokumentasi Hasil Uji sebagai Bukti Kepatuhan dan Audit</h3></summary>

  <p><strong>Brief:</strong> Dokumentasi Hasil Uji sebagai Bukti Kepatuhan dan Audit — Menyimpan riwayat hasil validasi, jumlah baris gagal, dan versi aturan agar dapat diaudit di kemudian hari.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 4E: Menyimpan riwayat hasil validasi, jumlah baris gagal, dan versi aturan agar dapat diaudit di kemudian hari.</p>

  <h4>Poin bahasan</h4>
  <p>Penyimpanan tabel hasil uji (store failures), retensi log audit, pelabelan versi aturan dalam Git, serta dasbor tren kesehatan data.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Tabel riwayat: run_id, table_name, check_name, status, failing_count, executed_at, git_sha.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung MTTR (Mean Time To Resolution) dan tingkat keberhasilan harian: Pass Rate = jumlah_cek_lulus / total_cek * 100% per domain data.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Saat audit kepatuhan tahunan, tim data mengekspor log Data Docs selama 12 bulan untuk membuktikan keutuhan rekonsiliasi saldo. Latihan: rancang skema tabel metadata penyimpanan hasil uji.</p>

  <h4>Batas Cakupan</h4>
  <p>Membahas dokumentasi teknis hasil validasi data; prosedur hukum audit eksternal berada di luar cakupan.</p>

  <h4>Keterkaitan</h4>
  <p>Berkaitan dengan Data Docs Great Expectations (Bab 6) dan pelaporan SLA/SLO (Bab 14).</p>

  <h4>Kesalahan umum</h4>
  <p>Hanya menyimpan output konsol sementara sehingga tim tidak bisa menganalisis tren degradasi kualitas antar bulan.</p>

  <p><strong>Sumber:</strong> <a href="https://docs.greatexpectations.io/docs/0.18/oss/guides/validation/validate_data_overview/">Great Expectations Validation Workflow</a>; <a href="https://www.conduktor.io/glossary/dbt-tests-and-data-quality-checks">dbt Tests and Data Quality Checks</a>.</p>

  </details>

</details>

<details>
<summary><h2>Bab 5: Great Expectations (GX) — Arsitektur dan Expectations</h2></summary>

<p><strong>Catatan:</strong> Menguasai konsep inti Great Expectations untuk membangun pengujian kualitas data yang deklaratif, modular, dan dapat dijalankan ulang di Python.</p>

  <details>
  <summary><h3>A. Arsitektur Inti GX: Data Context, Data Source, dan Batch</h3></summary>

  <p><strong>Brief:</strong> Arsitektur Inti GX: Data Context, Data Source, dan Batch — Menyiapkan fondasi proyek Great Expectations dengan pemisahan bersih antara konfigurasi lingkungan, koneksi sumber, dan irisan data.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 5A: Menyiapkan fondasi proyek Great Expectations dengan pemisahan bersih antara konfigurasi lingkungan, koneksi sumber, dan irisan data.</p>

  <h4>Poin bahasan</h4>
  <p>Data Context (file-backed vs ephemeral), Data Source (Pandas, Spark, SQL fluent API), Data Asset, dan Batch Definition.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Hirarki GX: Context -&gt; Data Source -&gt; Data Asset -&gt; Batch Definition -&gt; Batch.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Inisialisasi cepat di Python: `context = gx.get_context()`, daftarkan `data_source = context.data_sources.add_postgres(...)`, lalu definisikan asset tabel dan batch harian.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Menghubungkan GX ke dua sumber sekaligus (staging PostgreSQL dan lakehouse Parquet) dalam satu konfigurasi terpusat. Latihan: petakan objek GX untuk pipeline CSV-ke-Warehouse.</p>

  <h4>Batas Cakupan</h4>
  <p>Mengacu pada alur kerja GX modern dan perbedaan konseptual dari seri 0.18 ke 1.0+.</p>

  <h4>Keterkaitan</h4>
  <p>Prasyarat langsung sebelum menulis Expectation Suite (5B) dan Checkpoints (Bab 6).</p>

  <h4>Kesalahan umum</h4>
  <p>Menaruh kredensial koneksi database langsung sebagai string mentah di dalam skrip repositori Git.</p>

  <p><strong>Sumber:</strong> <a href="https://docs.greatexpectations.io/docs/0.18/oss/guides/validation/validate_data_overview/">Great Expectations Validation Workflow</a>; <a href="https://www.conduktor.io/glossary/great-expectations-data-testing-framework">Great Expectations Testing Framework</a>.</p>

  </details>

  <details>
  <summary><h3>B. Menyusun Expectation Suite dengan Built-in Expectations</h3></summary>

  <p><strong>Brief:</strong> Menyusun Expectation Suite dengan Built-in Expectations — Menerjemahkan persyaratan bisnis ke dalam daftar asersi terverifikasi menggunakan pustaka lebih dari 300 ekspektasi bawaan GX.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 5B: Menerjemahkan persyaratan bisnis ke dalam daftar asersi terverifikasi menggunakan pustaka lebih dari 300 ekspektasi bawaan GX.</p>

  <h4>Poin bahasan</h4>
  <p>Ekspektasi tingkat tabel (jumlah baris, urutan kolom), tingkat kolom (not_null, unique, values_in_set, between), dan parameter `mostly` untuk toleransi.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Assertion parameter: `mostly=0.99` mengizinkan maksimal 1% baris gagal sebelum status ekspektasi menjadi False.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Contoh aturan: `expect_column_values_to_be_between(column=&#x27;harga&#x27;, min_value=0, max_value=100_000_000, mostly=0.999)` untuk menoleransi pengecualian langka namun tetap mencatat barisnya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Membangun suite validasi untuk tabel `transaksi_harian` yang memadukan uji kunci unik, enumerasi status bayar, dan rentang tanggal. Latihan: terjemahkan 6 syarat bisnis ke nama ekspektasi GX.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada penggunaan ekspektasi bawaan; pembuatan ekspektasi kustom dibahas pada subbab 5D.</p>

  <h4>Keterkaitan</h4>
  <p>Dijalankan oleh Validation Definitions dan Checkpoints pada Bab 6.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghapus parameter `mostly` tanpa menyadari 0,05% data historis memiliki pengecualian sah, atau sebaliknya menyetel `mostly` terlalu rendah.</p>

  <p><strong>Sumber:</strong> <a href="https://docs.greatexpectations.io/docs/0.18/oss/guides/validation/validate_data_overview/">Great Expectations Validation Workflow</a>; <a href="https://www.conduktor.io/glossary/great-expectations-data-testing-framework">Great Expectations Testing Framework</a>.</p>

  </details>

  <details>
  <summary><h3>C. Validasi Tingkat Tabel, Agregasi, dan Multi-Kolom</h3></summary>

  <p><strong>Brief:</strong> Validasi Tingkat Tabel, Agregasi, dan Multi-Kolom — Menulis ekspektasi yang membandingkan properti agregat tabel dan hubungan antar dua kolom.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 5C: Menulis ekspektasi yang membandingkan properti agregat tabel dan hubungan antar dua kolom.</p>

  <h4>Poin bahasan</h4>
  <p>Ekspektasi `row_count_to_be_between`, `column_mean_to_be_between`, `column_pair_values_A_to_be_greater_than_B`, serta keunikan komposit.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Komposit unik: `expect_compound_columns_to_be_unique(column_list=[&#x27;order_id&#x27;, &#x27;line_number&#x27;])`.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Cek urutan waktu: `expect_column_pair_values_a_to_be_greater_than_b(column_A=&#x27;updated_at&#x27;, column_B=&#x27;created_at&#x27;, or_equal=True)`.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Deteksi bug kalkulasi diskon di mana `harga_akhir` melebihi `harga_awal` pada batch promosi akhir pekan. Latihan: pilih 4 ekspektasi multi-kolom untuk dataset pengiriman paket.</p>

  <h4>Batas Cakupan</h4>
  <p>Membahas validasi bawaan lintas kolom di GX; rekonsiliasi lintas dua database berbeda dibahas pada Bab 8.</p>

  <h4>Keterkaitan</h4>
  <p>Memperkaya suite validasi dasar subbab 5B dengan pengaman logika bisnis.</p>

  <h4>Kesalahan umum</h4>
  <p>Menguji keunikan hanya pada satu kolom ketika tabel transaksi secara alami menggunakan kunci komposit.</p>

  <p><strong>Sumber:</strong> <a href="https://www.conduktor.io/glossary/great-expectations-data-testing-framework">Great Expectations Testing Framework</a>; <a href="https://docs.greatexpectations.io/docs/0.18/oss/guides/validation/validate_data_overview/">Great Expectations Validation Workflow</a>.</p>

  </details>

  <details>
  <summary><h3>D. Membangun Custom Expectations untuk Logika Domain Khusus</h3></summary>

  <p><strong>Brief:</strong> Membangun Custom Expectations untuk Logika Domain Khusus — Memperluas GX dengan kelas ekspektasi kustom ketika aturan bisnis atau format lokal tidak tersedia di pustaka bawaan.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 5D: Memperluas GX dengan kelas ekspektasi kustom ketika aturan bisnis atau format lokal tidak tersedia di pustaka bawaan.</p>

  <h4>Poin bahasan</h4>
  <p>Subclassing metrik kolom (`ColumnMapExpectation`), fungsi validasi vektorisasi, dukungan multi-backend (Pandas/SQLAlchemy/Spark), dan pengujian ekspektasi itu sendiri.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Validasi lokal: algoritma checksum (misal Luhn untuk nomor kartu atau format panjang NIK 16 digit).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung digit uji Luhn pada string angka sebelum membandingkan dengan digit terakhir; tandai seluruh nilai yang tidak lolos checksum sebagai unexpected_values.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Membuat `ExpectColumnValuesToMatchValidChecksum` untuk menyaring nomor rekening atau referensi virtual account sebelum rekonsiliasi bank. Latihan: rancang spesifikasi input/output satu custom expectation.</p>

  <h4>Batas Cakupan</h4>
  <p>Konsep desain ekstensi Python di GX; sintaks internal dapat menyesuaikan rilis minor GX yang digunakan.</p>

  <h4>Keterkaitan</h4>
  <p>Berguna bagi organisasi dengan standar domain khusus yang tidak terakomodasi ekspektasi bawaan.</p>

  <h4>Kesalahan umum</h4>
  <p>Menulis custom expectation dengan loop baris-demi-baris Python pada dataset SQL besar alih-alih mendorong ekspresi ke mesin SQL.</p>

  <p><strong>Sumber:</strong> <a href="https://www.conduktor.io/glossary/great-expectations-data-testing-framework">Great Expectations Testing Framework</a>; <a href="https://docs.greatexpectations.io/docs/0.18/oss/guides/validation/validate_data_overview/">Great Expectations Validation Workflow</a>.</p>

  </details>

  <details>
  <summary><h3>E. Data Assistants dan Automasi Pembuatan Suite Awal</h3></summary>

  <p><strong>Brief:</strong> Data Assistants dan Automasi Pembuatan Suite Awal — Mempercepat onboarding tabel baru dengan profiling otomatis yang menghasilkan draf ekspektasi awal untuk ditinjau manusia.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 5E: Mempercepat onboarding tabel baru dengan profiling otomatis yang menghasilkan draf ekspektasi awal untuk ditinjau manusia.</p>

  <h4>Poin bahasan</h4>
  <p>Prinsip auto-profiling, batasan aturan otomatis hasil observasi data historis, serta alur review manusia sebelum masuk ke produksi.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Bootstrap workflow: Profile batch historis -&gt; Generate draft suite -&gt; Kurasi insinyur -&gt; Commit ke Git.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Ambil 30 hari data bersih sebagai baseline profiling; hapus ekspektasi yang terlalu overfitting (seperti `min_value` tepat sama dengan transaksi terendah minggu ini).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Tim data berhasil mengonboard 40 tabel staging dalam 2 hari menggunakan draf otomatis lalu mengetatkan hanya 8 kolom bisnis paling kritis. Latihan: audit 5 aturan hasil auto-profiling dan tentukan mana yang perlu dilonggarkan.</p>

  <h4>Batas Cakupan</h4>
  <p>Membahas percepatan pembuatan draf aturan awal; tidak menggantikan pemahaman domain bisnis.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan Bab 3 (Profiling) ke operasional Checkpoints pada Bab 6.</p>

  <h4>Kesalahan umum</h4>
  <p>Langsung mempromosikan seluruh aturan hasil generator otomatis ke produksi tanpa peninjauan sehingga memicu banjir alarm palsu.</p>

  <p><strong>Sumber:</strong> <a href="https://www.conduktor.io/glossary/great-expectations-data-testing-framework">Great Expectations Testing Framework</a>; <a href="https://docs.greatexpectations.io/docs/0.18/oss/guides/validation/validate_data_overview/">Great Expectations Validation Workflow</a>.</p>

  </details>

</details>

<details>
<summary><h2>Bab 6: Great Expectations — Checkpoints, Actions, dan Data Docs</h2></summary>

<p><strong>Catatan:</strong> Mengotomatiskan eksekusi validasi, distribusi notifikasi insiden, serta penerbitan dokumentasi kualitas data HTML yang hidup.</p>

  <details>
  <summary><h3>A. Konfigurasi Checkpoint dan Validation Definitions</h3></summary>

  <p><strong>Brief:</strong> Konfigurasi Checkpoint dan Validation Definitions — Membungkus pasangan batch data dan Expectation Suite ke dalam Checkpoint yang dapat dipakai ulang pada jadwal produksi.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 6A: Membungkus pasangan batch data dan Expectation Suite ke dalam Checkpoint yang dapat dipakai ulang pada jadwal produksi.</p>

  <h4>Poin bahasan</h4>
  <p>Struktur Checkpoint, parameter runtime (tanggal partisi/env), Validation Result format, serta opsi `result_format` (`BOOLEAN_ONLY`, `BASIC`, `SUMMARY`, `COMPLETE`).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Mode ringkas `SUMMARY` membatasi daftar contoh baris gagal (`partial_unexpected_list`) agar tidak membebani memori.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Eksekusi Checkpoint mengembalikan objek dengan flag boolean `checkpoint_result.success` untuk mengontrol langkah pipeline berikutnya (lanjut atau stop).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu Checkpoint tunggal dijalankan ulang tiap pagi dengan parameter `batch_date` dinamis dari Airflow DAG. Latihan: pilih `result_format` yang tepat untuk lingkungan dev vs produksi berisi data PII.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada konfigurasi operasional GX; orkestrasi jadwal DAG Airflow diperinci di Bab 9.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan Expectation Suite dari Bab 5 menuju otomatisasi aksi subbab 6B.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan `result_format=&#x27;COMPLETE&#x27;` pada kolom PII produksi sehingga seluruh nilai sensitif tersimpan di berkas log validasi.</p>

  <p><strong>Sumber:</strong> <a href="https://docs.greatexpectations.io/docs/0.18/oss/guides/validation/validate_data_overview/">Great Expectations Validation Workflow</a>; <a href="https://www.conduktor.io/glossary/great-expectations-data-testing-framework">Great Expectations Testing Framework</a>.</p>

  </details>

  <details>
  <summary><h3>B. Validation Actions: Notifikasi, Webhook, dan Update Docs</h3></summary>

  <p><strong>Brief:</strong> Validation Actions: Notifikasi, Webhook, dan Update Docs — Mengonfigurasi rantai tindakan pasca-validasi untuk mengirim peringatan tepat sasaran ke tim pemilik data.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 6B: Mengonfigurasi rantai tindakan pasca-validasi untuk mengirim peringatan tepat sasaran ke tim pemilik data.</p>

  <h4>Poin bahasan</h4>
  <p>StoreValidationResultAction, UpdateDataDocsAction, Slack/Email notification action, custom Python Action untuk PagerDuty/Jira.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Aksi kondisional: `notify_on: failure` mencegah kebisingan saat seluruh validasi sukses.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Susun payload alert ringkas berisi: nama tabel, batch ID, jumlah aturan gagal, rasio baris gagal, pemilik data, dan tautan langsung ke halaman Data Docs.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Ketika Checkpoint gagal pada tabel `pembayaran`, Action mengirim pesan Slack berisi 3 metrik kunci dan membuka tiket insiden otomatis. Latihan: rancang template pesan notifikasi yang mudah ditindaklanjuti.</p>

  <h4>Batas Cakupan</h4>
  <p>Membahas aksi bawaan dan kustom GX; tata kelola eskalasi on-call dibahas di Bab 13.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan hasil validasi ke alur respons insiden operasional.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengirim pesan gagal generik (&#x27;Validation failed&#x27;) tanpa tautan log atau nama kolom yang bermasalah.</p>

  <p><strong>Sumber:</strong> <a href="https://docs.greatexpectations.io/docs/0.18/oss/guides/validation/validate_data_overview/">Great Expectations Validation Workflow</a>; <a href="https://www.conduktor.io/glossary/great-expectations-data-testing-framework">Great Expectations Testing Framework</a>.</p>

  </details>

  <details>
  <summary><h3>C. Membangun dan Men-host Data Docs sebagai Katalog Kualitas</h3></summary>

  <p><strong>Brief:</strong> Membangun dan Men-host Data Docs sebagai Katalog Kualitas — Menerbitkan situs dokumentasi statis berisi daftar ekspektasi, riwayat validasi, dan tren lulus/gagal.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 6C: Menerbitkan situs dokumentasi statis berisi daftar ekspektasi, riwayat validasi, dan tren lulus/gagal.</p>

  <h4>Poin bahasan</h4>
  <p>Struktur HTML Data Docs, penyimpanan di S3/GCS/Azure Blob, kontrol akses tim, dan pembatasan jumlah riwayat yang dirender agar situs tetap cepat.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Kebijakan retensi tampilan: simpan 90 hari terakhir di halaman Data Docs aktif, arsipkan metadata lebih lama di penyimpanan dingin.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung ukuran render: jika 50 Checkpoint berjalan per hari, batasi tampilan UI ke 20 run terbaru per suite untuk menjaga waktu pembaruan HTML di bawah 10 detik.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Tim bisnis meninjau tautan Data Docs setiap Senin untuk memeriksa apakah tabel pemasaran sudah memenuhi kriteria kelengkapan sebelum kampanye. Latihan: tentukan audiens dan izin akses Data Docs.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada penerbitan Data Docs GX; tidak membahas pembangunan portal katalog enterprise penuh.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi strategi dokumentasi audit dari Bab 4E.</p>

  <h4>Kesalahan umum</h4>
  <p>Membiarkan seluruh berkas riwayat validasi selama bertahun-tahun terus dirender ulang setiap kali Checkpoint selesai.</p>

  <p><strong>Sumber:</strong> <a href="https://docs.greatexpectations.io/docs/0.18/oss/guides/validation/validate_data_overview/">Great Expectations Validation Workflow</a>; <a href="https://www.conduktor.io/glossary/great-expectations-data-testing-framework">Great Expectations Testing Framework</a>.</p>

  </details>

  <details>
  <summary><h3>D. Menyimpan Hasil Validasi pada Backend Cloud (Store)</h3></summary>

  <p><strong>Brief:</strong> Menyimpan Hasil Validasi pada Backend Cloud (Store) — Memisahkan penyimpanan definisi ekspektasi, hasil validasi, dan artefak situs agar aman dan kolaboratif antar insinyur.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 6D: Memisahkan penyimpanan definisi ekspektasi, hasil validasi, dan artefak situs agar aman dan kolaboratif antar insinyur.</p>

  <h4>Poin bahasan</h4>
  <p>Expectation Store, Validation Results Store, Checkpoint Store, backend S3/GCS/PostgreSQL, serta manajemen rahasia lewat environment variables.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Konfigurasi backend eksternal: pisahkan environment `dev`, `staging`, dan `prod` melalui prefix path berbeda.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Struktur prefix S3: `s3://dq-artifacts/prod/expectations/`, `s3://dq-artifacts/prod/validations/`, `s3://dq-artifacts/prod/data_docs/`.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Migrasi dari penyimpanan lokal laptop ke backend S3 bersama memungkinkan seluruh runner CI/CD dan orkestrator menulis ke satu sumber kebenaran. Latihan: gambar arsitektur penyimpanan backend GX untuk 3 lingkungan.</p>

  <h4>Batas Cakupan</h4>
  <p>Membahas konfigurasi store GX; kebijakan IAM cloud dasar diasumsikan sudah dikuasai pembaca.</p>

  <h4>Keterkaitan</h4>
  <p>Mendukung eksekusi terdistribusi di CI/CD dan orkestrator (Bab 9).</p>

  <h4>Kesalahan umum</h4>
  <p>Menyimpan hasil validasi produksi di folder lokal runner sementara sehingga hilang saat container dimatikan.</p>

  <p><strong>Sumber:</strong> <a href="https://docs.greatexpectations.io/docs/0.18/oss/guides/validation/validate_data_overview/">Great Expectations Validation Workflow</a>; <a href="https://www.conduktor.io/glossary/great-expectations-data-testing-framework">Great Expectations Testing Framework</a>.</p>

  </details>

  <details>
  <summary><h3>E. Migrasi dan Pemeliharaan Versi Great Expectations</h3></summary>

  <p><strong>Brief:</strong> Migrasi dan Pemeliharaan Versi Great Expectations — Mengelola perubahan API antarrilis mayor Great Expectations secara aman tanpa menghentikan validasi produksi.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 6E: Mengelola perubahan API antarrilis mayor Great Expectations secara aman tanpa menghentikan validasi produksi.</p>

  <h4>Poin bahasan</h4>
  <p>Perubahan konseptual dari v0.x (BatchRequest) ke v1.x (Validation Definitions &amp; Fluent API), penguncian versi dependency, dan uji regresi suite.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Strategi migrasi bertahap: pin versi di `requirements.txt`/`pyproject.toml`, jalankan mode shadow paralel, bandingkan hasil v0 vs v1.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Verifikasi paritas: jalankan kedua suite pada 7 batch historis; pastikan 100% status pass/fail per ekspektasi identik sebelum memutus jalur lama.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Tim rekayasa data memigrasikan 25 suite kritis secara bertahap per domain tanpa satu hari pun kekosongan monitoring. Latihan: susun daftar periksa uji pra-upgrade untuk pustaka validasi data.</p>

  <h4>Batas Cakupan</h4>
  <p>Membahas manajemen versi dan migrasi GX; tidak membahas migrasi framework selain kualitas data.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup pembahasan GX sebelum beralih ke pengujian berbasis SQL dengan dbt di Bab 7.</p>

  <h4>Kesalahan umum</h4>
  <p>Melakukan upgrade mayor langsung di pipeline produksi tanpa membandingkan paritas hasil ekspektasi pada data historis.</p>

  <p><strong>Sumber:</strong> <a href="https://docs.greatexpectations.io/docs/0.18/oss/guides/validation/validate_data_overview/">Great Expectations Validation Workflow</a>; <a href="https://www.conduktor.io/glossary/great-expectations-data-testing-framework">Great Expectations Testing Framework</a>.</p>

  </details>

</details>

<details>
<summary><h2>Bab 7: Pengujian Kualitas Data dengan dbt (data build tool)</h2></summary>

<p><strong>Catatan:</strong> Memperlakukan kualitas data sebagai kode SQL yang terintegrasi langsung dengan transformasi, versi Git, dan dokumentasi model.</p>

  <details>
  <summary><h3>A. Empat Generic Tests Bawaan dbt: unique, not_null, accepted_values, relationships</h3></summary>

  <p><strong>Brief:</strong> Empat Generic Tests Bawaan dbt: unique, not_null, accepted_values, relationships — Menerapkan empat uji deklaratif utama langsung pada berkas YAML skema model dbt.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 7A: Menerapkan empat uji deklaratif utama langsung pada berkas YAML skema model dbt.</p>

  <h4>Poin bahasan</h4>
  <p>Cara kerja tes dbt (kueri SELECT yang mengembalikan baris gagal; 0 baris = lulus), konfigurasi YAML per kolom, dan pengujian integritas referensial.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Kondisi lulus dbt test: count(failing_rows) == 0.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Contoh YAML: kolom `order_id` diberi `unique` dan `not_null`; kolom `status` diberi `accepted_values: [&#x27;pending&#x27;, &#x27;paid&#x27;, &#x27;shipped&#x27;, &#x27;cancelled&#x27;]`; `customer_id` diberi `relationships` ke `dim_customers`.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Menambahkan 4 generic tests pada model `fct_orders` langsung menangkap 18 baris dengan `customer_id` yatim pasca perubahan ETL. Latihan: tulis definisi YAML pengujian untuk 3 tabel star schema.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada fitur pengujian dbt; pemodelan SQL dimensional penuh dibahas di Buku 15.</p>

  <h4>Keterkaitan</h4>
  <p>Dasar bagi penulisan singular tests (7B) dan unit tests dbt v1.8+ (7D).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira tes `unique` di dbt juga otomatis memblokir nilai NULL (padahal NULL harus diuji terpisah dengan `not_null`).</p>

  <p><strong>Sumber:</strong> <a href="https://www.getdbt.com/blog/data-quality-testing">dbt Data Quality Testing</a>; <a href="https://www.conduktor.io/glossary/dbt-tests-and-data-quality-checks">dbt Tests and Data Quality Checks</a>.</p>

  </details>

  <details>
  <summary><h3>B. Singular Tests dan Custom Generic Tests untuk Aturan Bisnis</h3></summary>

  <p><strong>Brief:</strong> Singular Tests dan Custom Generic Tests untuk Aturan Bisnis — Mengekspresikan logika bisnis kompleks dalam berkas SQL khusus maupun makro Jinja yang dapat dipakai ulang lintas model.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 7B: Mengekspresikan logika bisnis kompleks dalam berkas SQL khusus maupun makro Jinja yang dapat dipakai ulang lintas model.</p>

  <h4>Poin bahasan</h4>
  <p>Singular test di folder `tests/`, makro `{% test nama_tes(model, column_name) %}`, serta komposisi paket komunitas seperti `dbt_utils` dan `dbt_expectations`.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Struktur singular test: SELECT * FROM {{ ref(&#x27;fct_orders&#x27;) }} WHERE total_amount != subtotal + tax - discount.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Buat custom generic test `positive_value(model, column_name)`: mengembalikan baris dengan `{{ column_name }} &lt; 0`, lalu terapkan pada 12 kolom moneter di berbagai model.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu singular test rekonsiliasi pajak menghentikan deployment saat tarif PPN baru tidak sengaja diterapkan dua kali pada invoice korporat. Latihan: ubah satu singular test menjadi custom generic test yang reusable.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada logika SQL uji dbt; tidak membahas sintaks Jinja kompleks untuk generasi DDL.</p>

  <h4>Keterkaitan</h4>
  <p>Memperluas cakupan aturan bisnis melampaui 4 tes bawaan subbab 7A.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyalin-tempel singular test identik ke 10 berkas berbeda alih-alih menjadikannya satu custom generic test berparameter.</p>

  <p><strong>Sumber:</strong> <a href="https://www.conduktor.io/glossary/dbt-tests-and-data-quality-checks">dbt Tests and Data Quality Checks</a>; <a href="https://www.getdbt.com/blog/data-quality-testing">dbt Data Quality Testing</a>.</p>

  </details>

  <details>
  <summary><h3>C. Konfigurasi Severity, Threshold, Where Clause, dan Store Failures</h3></summary>

  <p><strong>Brief:</strong> Konfigurasi Severity, Threshold, Where Clause, dan Store Failures — Mengatur sensitivitas kegagalan tes, membatasi beban scan pada partisi terbaru, serta menyimpan baris gagal untuk debugging cepat.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 7C: Mengatur sensitivitas kegagalan tes, membatasi beban scan pada partisi terbaru, serta menyimpan baris gagal untuk debugging cepat.</p>

  <h4>Poin bahasan</h4>
  <p>Parameter `severity: warn | error`, `error_if`, `warn_if`, filter `where`, dan opsi `store_failures: true`.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Aturan ambang: `warn_if: &#x27;&gt;5&#x27;`, `error_if: &#x27;&gt;100&#x27;` memisahkan anomali minor dari insiden besar.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tambahkan `config: { where: &quot;order_date &gt;= current_date - interval &#x27;7 day&#x27;&quot; }` untuk menekan biaya scan tes harian hingga &gt; 90% pada tabel historis besar.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dengan `store_failures: true`, analis langsung membuka tabel `dbt_test__audit` untuk melihat 12 ID transaksi gagal tanpa menulis ulang kueri investigasi. Latihan: rancang konfigurasi bertingkat untuk 4 tes.</p>

  <h4>Batas Cakupan</h4>
  <p>Berlaku pada ekosistem dbt Core dan dbt Cloud dengan adaptasi sintaks tanggal tiap warehouse.</p>

  <h4>Keterkaitan</h4>
  <p>Selaras dengan pola Circuit Breaker (Bab 4C) dan penghematan biaya warehouse.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengaktifkan `store_failures: true` pada tabel berisi jutaan baris gagal tanpa kebijakan retensi/pembersihan tabel audit.</p>

  <p><strong>Sumber:</strong> <a href="https://www.conduktor.io/glossary/dbt-tests-and-data-quality-checks">dbt Tests and Data Quality Checks</a>; <a href="https://www.getdbt.com/blog/getting-started-data-quality-management">dbt Data Quality Management</a>.</p>

  </details>

  <details>
  <summary><h3>D. Unit Testing Model SQL di dbt (v1.8+)</h3></summary>

  <p><strong>Brief:</strong> Unit Testing Model SQL di dbt (v1.8+) — Memvalidasi logika transformasi SQL terhadap kasus tepi (edge cases) menggunakan data mock tanpa menyentuh tabel produksi.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 7D: Memvalidasi logika transformasi SQL terhadap kasus tepi (edge cases) menggunakan data mock tanpa menyentuh tabel produksi.</p>

  <h4>Poin bahasan</h4>
  <p>Perbedaan data test vs unit test, blok `unit_tests:` pada YAML, input mock baris sintetis, pengujian NULL/nol/negatif/pembulatan, dan regression testing.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Unit test memverifikasi: f(mock_input) == expected_output (deterministik &amp; instan).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Uji model perhitungan diskon dengan 3 kasus mock: (1) harga 0, (2) diskon 100%, (3) nilai promo NULL; pastikan hasil tidak pernah memicu pembagian dengan nol atau angka negatif.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Saat merefaktor kueri SQL 300 baris dengan CTE baru, unit test memverifikasi paritas output dalam 4 detik di lingkungan CI. Latihan: susun spesifikasi 1 unit test untuk logika deduplikasi `ROW_NUMBER()`.</p>

  <h4>Batas Cakupan</h4>
  <p>Membahas pengujian unit logika transformasi SQL di dbt; tidak menggantikan data test terhadap data nyata.</p>

  <h4>Keterkaitan</h4>
  <p>Mewujudkan lapisan dasar piramida pengujian data pada Bab 2C.</p>

  <h4>Kesalahan umum</h4>
  <p>Menulis unit test hanya untuk kasus bahagia (happy path) dan melewatkan NULL, string kosong, atau duplikat kunci.</p>

  <p><strong>Sumber:</strong> <a href="https://www.conduktor.io/glossary/dbt-tests-and-data-quality-checks">dbt Tests and Data Quality Checks</a>.</p>

  </details>

  <details>
  <summary><h3>E. Source Freshness dan Slim CI (`state:modified+`)</h3></summary>

  <p><strong>Brief:</strong> Source Freshness dan Slim CI (`state:modified+`) — Memantau keterlambatan tabel sumber serta mempercepat pengujian di Pull Request dengan menjalankan hanya model yang berubah.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 7E: Memantau keterlambatan tabel sumber serta mempercepat pengujian di Pull Request dengan menjalankan hanya model yang berubah.</p>

  <h4>Poin bahasan</h4>
  <p>Konfigurasi `freshness:` (`warn_after`, `error_if`/`error_after`), perintah `dbt source freshness`, serta selektor graf `dbt test --select state:modified+`.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Lag sumber = `current_timestamp - max(loaded_at_field)`; Slim CI membandingkan `manifest.json` produksi vs cabang PR.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tetapkan `warn_after: {count: 6, period: hour}` dan `error_after: {count: 12, period: hour}` pada tabel pesanan CRM; jalankan pemeriksaan tiap jam.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Slim CI memangkas durasi uji Pull Request dari 28 menit menjadi 3 menit dan menghemat biaya komputasi warehouse secara signifikan. Latihan: rancang perintah selektor dbt untuk pengujian pasca-perubahan satu model staging.</p>

  <h4>Batas Cakupan</h4>
  <p>Berfokus pada fitur freshness dan seleksi eksekusi tes dbt; otomasi CI/CD penuh dibahas di Bab 9.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan pengujian dbt ke pemantauan kesegaran data pada Bab 10.</p>

  <h4>Kesalahan umum</h4>
  <p>Melupakan pengisian `loaded_at_field` yang benar (misal memakai tanggal transaksi bisnis alih-alih waktu muat ETL) sehingga tabel sepi dikira macet.</p>

  <p><strong>Sumber:</strong> <a href="https://www.getdbt.com/blog/data-quality-testing">dbt Data Quality Testing</a>; <a href="https://www.conduktor.io/glossary/dbt-tests-and-data-quality-checks">dbt Tests and Data Quality Checks</a>.</p>

  </details>

</details>

<details>
<summary><h2>Bab 8: Soda, SodaCL, dan Rekonsiliasi Lintas Sistem</h2></summary>

<p><strong>Catatan:</strong> Menggunakan bahasa deklaratif berbasis YAML (SodaCL) untuk validasi ringan SQL dan rekonsiliasi data saat migrasi atau sinkronisasi.</p>

  <details>
  <summary><h3>A. Pengenalan Soda dan Sintaks Deklaratif SodaCL</h3></summary>

  <p><strong>Brief:</strong> Pengenalan Soda dan Sintaks Deklaratif SodaCL — Menulis aturan kualitas data yang mudah dibaca baik oleh insinyur data maupun analis bisnis menggunakan berkas YAML SodaCL.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 8A: Menulis aturan kualitas data yang mudah dibaca baik oleh insinyur data maupun analis bisnis menggunakan berkas YAML SodaCL.</p>

  <h4>Poin bahasan</h4>
  <p>Konfigurasi koneksi `soda.yml`, berkas aturan `checks.yml`, pemeriksaan metrik bawaan (`row_count`, `missing_count`, `duplicate_count`, `invalid_count`), dan output JSON.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Format aturan: `- missing_count(&quot;email&quot;) = 0`, `- duplicate_count(&quot;user_id&quot;) = 0`, `- min(&quot;amount&quot;) &gt;= 0`.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Contoh aturan KYC: validasi `invalid_count(&quot;email&quot;) = 0` dengan `valid format: email` dan validasi rentang numerik `min(&quot;amount&quot;) &gt;= 0` untuk menolak nominal transaksi negatif.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Membandingkan kecepatan pembuatan aturan sederhana antara YAML SodaCL dan skrip Python untuk kebutuhan validasi ad-hoc tim risiko keuangan. Latihan: tulis 6 aturan SodaCL untuk tabel pengguna.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada penggunaan Soda Core/SodaCL; perbandingan umum ekosistem disajikan pada Bab 15.</p>

  <h4>Keterkaitan</h4>
  <p>Alternatif ringan selain GX (Bab 5–6) dan dbt tests (Bab 7).</p>

  <h4>Kesalahan umum</h4>
  <p>Menumpuk seluruh aturan dari puluhan tabel dalam satu berkas YAML raksasa sehingga sulit dikelola dan ditinjau di Git.</p>

  <p><strong>Sumber:</strong> <a href="https://docs.soda.io/">Soda Data Quality Documentation</a>.</p>

  </details>

  <details>
  <summary><h3>B. Validasi Nilai Tidak Valid, Format, dan Distribusi dengan SodaCL</h3></summary>

  <p><strong>Brief:</strong> Validasi Nilai Tidak Valid, Format, dan Distribusi dengan SodaCL — Memeriksa kepatuhan enum, ekspresi reguler, persentase kosong, serta ambang peringatan bertingkat.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 8B: Memeriksa kepatuhan enum, ekspresi reguler, persentase kosong, serta ambang peringatan bertingkat.</p>

  <h4>Poin bahasan</h4>
  <p>Sintaks `valid values`, `valid regex`, `missing_percent`, ambang `warn`/`fail`, dan filter baris per segmen bisnis.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Contoh persentase: `- missing_percent(&quot;phone&quot;) &lt;= 5%` atau batas ganda `when between 2% and 5% -&gt; warn, when &gt; 5% -&gt; fail`.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Cek enumerasi status transaksi: pastikan `invalid_count(&quot;type&quot;) = 0` terhadap daftar `[&quot;CASH-IN&quot;, &quot;CASH-OUT&quot;, &quot;DEBIT&quot;, &quot;PAYMENT&quot;, &quot;TRANSFER&quot;]`.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Tim kepatuhan mendeteksi 7 alamat email duplikat pada dataset pelanggan yang berpotensi menandakan penyalahgunaan akun ganda. Latihan: buat aturan warn/fail bertingkat untuk kolom nomor telepon.</p>

  <h4>Batas Cakupan</h4>
  <p>Membahas ekspresi kualitas standar SodaCL pada tabel SQL.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi pola validasi aturan domain pada Bab 3 dan Bab 7.</p>

  <h4>Kesalahan umum</h4>
  <p>Memeriksa format teks tanpa mengecualikan NULL secara sadar sehingga dua aturan saling tumpang tindih menghitung baris yang sama.</p>

  <p><strong>Sumber:</strong> <a href="https://docs.soda.io/">Soda Data Quality Documentation</a>.</p>

  </details>

  <details>
  <summary><h3>C. Uji Rekonsiliasi Data Lintas Database dan Migrasi</h3></summary>

  <p><strong>Brief:</strong> Uji Rekonsiliasi Data Lintas Database dan Migrasi — Membuktikan kesetaraan isi, jumlah baris, dan agregat metrik antara sistem sumber lama dan target cloud baru.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 8C: Membuktikan kesetaraan isi, jumlah baris, dan agregat metrik antara sistem sumber lama dan target cloud baru.</p>

  <h4>Poin bahasan</h4>
  <p>Perbandingan `row_count_diff`, `metric_diff` (sum/avg/min/max), validasi schema diff, dan strategi pembanding berbasis checksum hash baris.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Aturan rekonsiliasi: `row_count_diff(source: legacy) &lt; 1` dan `|sum(src.amount) - sum(tgt.amount)| &lt;= 0,01`.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Saat migrasi MySQL ke Snowflake, lakukan pencocokan berlapis: (1) jumlah baris per partisi harian, (2) jumlah nilai agregat kolom numerik, (3) hash MD5/SHA-256 pada sampel kunci primer.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Rekonsiliasi migrasi ERP menemukan selisih 14 baris karena perbedaan zona waktu saat konversi tipe TIMESTAMP. Latihan: rancang checklist rekonsiliasi 4 tahap untuk proyek migrasi warehouse.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada verifikasi data hasil migrasi/sinkronisasi; alat replikasi CDC dibahas pada buku rekayasa pipeline lain.</p>

  <h4>Keterkaitan</h4>
  <p>Memperkuat dimensi Accuracy dan Consistency dari Bab 1.</p>

  <h4>Kesalahan umum</h4>
  <p>Hanya membandingkan total jumlah baris tanpa memeriksa jumlah nilai agregat atau isi kolom sehingga baris korup tidak terlihat.</p>

  <p><strong>Sumber:</strong> <a href="https://docs.soda.io/">Soda Data Quality Documentation</a>; <a href="https://www.getdbt.com/blog/data-quality-testing">dbt Data Quality Testing</a>.</p>

  </details>

  <details>
  <summary><h3>D. Deteksi Schema Drift dan Perubahan Struktur Tabel</h3></summary>

  <p><strong>Brief:</strong> Deteksi Schema Drift dan Perubahan Struktur Tabel — Mendeteksi penambahan kolom tak terduga, penghapusan kolom kritis, atau perubahan tipe data sebelum merusak pipeline hilir.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 8D: Mendeteksi penambahan kolom tak terduga, penghapusan kolom kritis, atau perubahan tipe data sebelum merusak pipeline hilir.</p>

  <h4>Poin bahasan</h4>
  <p>Kontrak skema YAML, perbandingan snapshot `information_schema`, klasifikasi perubahan breaking vs non-breaking, dan alur persetujuan schema evolution.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Breaking change: kolom dihapus, diubah tipe secara tak kompatibel, atau nama diubah; Non-breaking: penambahan kolom nullable baru.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Aturan skema: wajibkan keberadaan kolom `[order_id, user_id, amount, created_at]` dengan tipe eksak dan larang penghapusan kolom tanpa versi skema baru.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah tim backend mengganti nama kolom `price_usd` menjadi `unit_price` tanpa pemberitahuan; uji skema gagal seketika di staging sebelum merusak 15 dashboard BI. Latihan: klasifikasikan 6 perubahan skema sebagai breaking atau non-breaking.</p>

  <h4>Batas Cakupan</h4>
  <p>Membahas pemantauan skema tabel analitik; manajemen schema registry Avro/Protobuf Kafka dibahas pada Buku 14.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi pilar penting Data Observability (Bab 2B) dan Data Contracts (Bab 14).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengizinkan `SELECT *` di model staging sehingga penambahan kolom dari sumber diam-diam merusak urutan kolom target.</p>

  <p><strong>Sumber:</strong> <a href="https://docs.soda.io/">Soda Data Quality Documentation</a>; <a href="https://www.getdbt.com/blog/getting-started-data-quality-management">dbt Data Quality Management</a>.</p>

  </details>

  <details>
  <summary><h3>E. Integrasi Hasil Scan Soda ke CI/CD dan Pelacakan Insiden</h3></summary>

  <p><strong>Brief:</strong> Integrasi Hasil Scan Soda ke CI/CD dan Pelacakan Insiden — Menjalankan scan Soda secara otomatis melalui CLI atau Python API dengan keluaran terstruktur untuk otomasi pipeline.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 8E: Menjalankan scan Soda secara otomatis melalui CLI atau Python API dengan keluaran terstruktur untuk otomasi pipeline.</p>

  <h4>Poin bahasan</h4>
  <p>Exit code CLI (`0` lulus, `&gt;0` gagal/warn), ekspor hasil JSON, pemetaan gagal ke webhook Slack/Jira, dan pengujian cabang Pull Request.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Alur CLI: `soda scan -d prod_dw -c soda.yml checks/orders.yml`; periksa exit code untuk menghentikan tahap berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tambahkan langkah verifikasi di pipeline CI yang mengurai berkas JSON hasil scan, menghitung jumlah check gagal, dan memblokir merge apabila check kritis berstatus `fail`.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Setiap perubahan aturan YAML di repositori diuji otomatis di lingkungan staging sebelum aktif memantau tabel produksi. Latihan: rancang langkah YAML CI minimal untuk menjalankan scan kualitas data.</p>

  <h4>Batas Cakupan</h4>
  <p>Berfokus pada integrasi CLI/API Soda; pola orkestrasi penuh dijelaskan di Bab 9.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup blok pengenalan tiga tool utama (GX, dbt, Soda) menuju integrasi produksi.</p>

  <h4>Kesalahan umum</h4>
  <p>Menjalankan scan kualitas tanpa menyimpan artefak log JSON atau memanfaatkan exit code untuk gating proses.</p>

  <p><strong>Sumber:</strong> <a href="https://docs.soda.io/">Soda Data Quality Documentation</a>.</p>

  </details>

</details>

<details>
<summary><h2>Bab 9: Integrasi Pengujian dalam Orkestrator dan CI/CD</h2></summary>

<p><strong>Catatan:</strong> Menanamkan seluruh rangkaian tes kualitas data ke dalam siklus hidup pengembangan kode (CI/CD) dan orkestrasi produksi harian.</p>

  <details>
  <summary><h3>A. Pengujian Otomatis di Pipeline CI (GitHub Actions / GitLab CI)</h3></summary>

  <p><strong>Brief:</strong> Pengujian Otomatis di Pipeline CI (GitHub Actions / GitLab CI) — Memastikan setiap Pull Request yang mengubah SQL atau aturan kualitas diuji secara konsisten sebelum masuk ke cabang utama.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 9A: Memastikan setiap Pull Request yang mengubah SQL atau aturan kualitas diuji secara konsisten sebelum masuk ke cabang utama.</p>

  <h4>Poin bahasan</h4>
  <p>Trigger PR, isolasi schema pengujian sementara (ephemeral schema), eksekusi linter SQL + unit test + slim data test, dan pembersihan schema otomatis.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Penamaan schema sementara: `pr_{{ pr_number }}_{{ commit_short_sha }}` agar antar PR tidak saling menimpa.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Urutan tahap CI: (1) validasi sintaks YAML &amp; SQL (&lt; 15 dtk), (2) unit test mock (&lt; 30 dtk), (3) `dbt build --select state:modified+` pada data sampel (&lt; 3 mnt), (4) drop schema PR.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah tim mencegah bug join duplikat masuk produksi karena job CI otomatis gagal dengan selisih row count 2x lipat. Latihan: susun alur 5 langkah workflow CI untuk repositori transformasi data.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada CI pipeline data; praktik CI/CD aplikasi umum berada di buku rekayasa perangkat lunak.</p>

  <h4>Keterkaitan</h4>
  <p>Menggabungkan Slim CI dbt (Bab 7E) dan Soda/GX CLI (Bab 6 &amp; 8).</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan satu schema `staging` bersama untuk semua PR sehingga pengujian dua pengembang saling bertabrakan.</p>

  <p><strong>Sumber:</strong> <a href="https://www.getdbt.com/blog/getting-started-data-quality-management">dbt Data Quality Management</a>; <a href="https://www.conduktor.io/glossary/dbt-tests-and-data-quality-checks">dbt Tests and Data Quality Checks</a>.</p>

  </details>

  <details>
  <summary><h3>B. Menanamkan Quality Gate di Apache Airflow / Orkestrator DAG</h3></summary>

  <p><strong>Brief:</strong> Menanamkan Quality Gate di Apache Airflow / Orkestrator DAG — Menyusun dependensi tugas eksplisit agar pemuatan tabel mart tidak berjalan apabila validasi staging gagal.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 9B: Menyusun dependensi tugas eksplisit agar pemuatan tabel mart tidak berjalan apabila validasi staging gagal.</p>

  <h4>Poin bahasan</h4>
  <p>Operator Python/Bash/dbt, pola branch berdasarkan hasil tes, sensor freshness sebelum transformasi, dan konfigurasi retry yang aman.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Topologi DAG: `ingest_raw &gt;&gt; validate_staging &gt;&gt; transform_mart &gt;&gt; validate_mart &gt;&gt; publish_bi`.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan callback `on_failure_callback` yang menyertakan `dag_id`, `task_id`, `execution_date`, dan tautan log sehingga tim on-call langsung menemukan titik gagal.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sensor freshness menahan jalannya DAG laporan pagi hingga berkas ekspor mitra selesai masuk, mencegah laporan terbit setengah kosong. Latihan: gambar DAG dengan 1 gerbang kualitas keras dan 1 peringatan lunak.</p>

  <h4>Batas Cakupan</h4>
  <p>Membahas pola kualitas data di dalam orkestrator; arsitektur internal Airflow tidak dirinci ulang.</p>

  <h4>Keterkaitan</h4>
  <p>Mengoperasionalkan pola Circuit Breaker (Bab 4C) pada jadwal produksi nyata.</p>

  <h4>Kesalahan umum</h4>
  <p>Memasang `retries=5` pada tugas validasi data yang gagal karena cacat logika atau duplikasi sehingga hanya membuang waktu dan biaya kueri.</p>

  <p><strong>Sumber:</strong> <a href="https://docs.greatexpectations.io/docs/0.18/oss/guides/validation/validate_data_overview/">Great Expectations Validation Workflow</a>; <a href="https://www.getdbt.com/blog/getting-started-data-quality-management">dbt Data Quality Management</a>.</p>

  </details>

  <details>
  <summary><h3>C. Pola Write-Audit-Publish (WAP) untuk Rilis Data Aman</h3></summary>

  <p><strong>Brief:</strong> Pola Write-Audit-Publish (WAP) untuk Rilis Data Aman — Menulis hasil transformasi ke cabang atau tabel bayangan, mengauditnya secara penuh, lalu mempublikasikannya secara atomik.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 9C: Menulis hasil transformasi ke cabang atau tabel bayangan, mengauditnya secara penuh, lalu mempublikasikannya secara atomik.</p>

  <h4>Poin bahasan</h4>
  <p>Cabang tabel Iceberg/Delta, swap nama tabel atomik, isolasi konsumen dari data setengah matang, dan rollback cepat bila audit gagal.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Langkah WAP: (1) Write ke `orders_stage`, (2) Audit suite DQ pada `orders_stage`, (3) Publish atomik via swap/merge ke `orders_prod`.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jika audit tahap 2 gagal, `orders_prod` tetap utuh menyajikan versi terakhir yang terverifikasi; tidak ada baris korup yang pernah terbaca pengguna BI.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Perusahaan fintech menghilangkan insiden laporan transaksi setengah terisi setelah mengadopsi WAP pada tabel penyelesaian harian. Latihan: bandingkan risiko publish langsung vs WAP pada tabel dimensi besar.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada pola kualitas WAP; mekanisme internal snapshot Delta/Iceberg dibahas di Buku 16.</p>

  <h4>Keterkaitan</h4>
  <p>Sangat relevan untuk tabel Tier-0 dan Tier-1 hasil prioritisasi Bab 2E.</p>

  <h4>Kesalahan umum</h4>
  <p>Melakukan operasi `TRUNCATE` lalu `INSERT` langsung pada tabel produksi sebelum aturan validasi selesai diperiksa.</p>

  <p><strong>Sumber:</strong> <a href="https://docs.greatexpectations.io/docs/0.18/oss/guides/validation/validate_data_overview/">Great Expectations Validation Workflow</a>; <a href="https://www.getdbt.com/blog/data-quality-testing">dbt Data Quality Testing</a>.</p>

  </details>

  <details>
  <summary><h3>D. Manajemen Lingkungan: Dev, Staging, dan Production</h3></summary>

  <p><strong>Brief:</strong> Manajemen Lingkungan: Dev, Staging, dan Production — Menjaga paritas konfigurasi aturan kualitas di seluruh lingkungan tanpa membahayakan data produksi atau biaya cloud.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 9D: Menjaga paritas konfigurasi aturan kualitas di seluruh lingkungan tanpa membahayakan data produksi atau biaya cloud.</p>

  <h4>Poin bahasan</h4>
  <p>Isolasi kredensial, masking data PII di staging, skala sampel proporsional, serta promosi kode aturan kualitas melalui Pull Request.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Aturan lingkungan: aturan DQ di `dev` == `staging` == `prod`, hanya dataset dan target notifikasi yang berbeda.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan konfigurasi berbasis variabel lingkungan (`DQ_ENV=staging`) agar peringatan pengujian PR masuk ke kanal `#dq-dev-alerts` dan bukan membangunkan tim on-call produksi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Penonaktifan aturan ketat di staging pernah membuat perubahan yang lolos review langsung gagal saat hari pertama di produksi. Latihan: buat matriks perbedaan konfigurasi antar 3 lingkungan.</p>

  <h4>Batas Cakupan</h4>
  <p>Membahas tata kelola lingkungan pengujian data; infrastruktur Terraform/Kubernetes berada di luar cakupan.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi manajemen backend store GX pada Bab 6D.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyalin data produksi berisi informasi pribadi mentah ke lingkungan pengujian pengembang tanpa proses anonimisasi.</p>

  <p><strong>Sumber:</strong> <a href="https://www.getdbt.com/blog/getting-started-data-quality-management">dbt Data Quality Management</a>; <a href="https://www.conduktor.io/glossary/great-expectations-data-testing-framework">Great Expectations Testing Framework</a>.</p>

  </details>

  <details>
  <summary><h3>E. Optimasi Biaya dan Waktu Eksekusi Suite Uji Harian</h3></summary>

  <p><strong>Brief:</strong> Optimasi Biaya dan Waktu Eksekusi Suite Uji Harian — Menjaga eksekusi ratusan aturan kualitas tetap cepat dan terjangkau seiring pertumbuhan volume data.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 9E: Menjaga eksekusi ratusan aturan kualitas tetap cepat dan terjangkau seiring pertumbuhan volume data.</p>

  <h4>Poin bahasan</h4>
  <p>Penggabungan kueri metrik (single-scan profiling), pengelompokan partisi, caching metadata, dan penjadwalan bertingkat berdasarkan kekritisan.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Penghematan scan: menggabungkan 10 aturan kolom dalam 1 kueri agregasi `SELECT COUNT(*), SUM(...), MIN(...), MAX(...)` memangkas I/O hingga 10x dibanding 10 kueri terpisah.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Ukur waktu eksekusi per tes; pindah tes berat dengan durasi &gt; 5 menit ke jadwal off-peak atau ubah menjadi validasi inkremental harian.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Konsolidasi aturan kualitas satu tabel besar menurunkan durasi DAG dari 42 menit menjadi 9 menit sekaligus memangkas kredit gudang data. Latihan: identifikasi 3 potensi pemborosan komputasi dari daftar tes contoh.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada efisiensi pengujian di gudang data/lakehouse; tuning indeks OLTP dibahas di buku basis data.</p>

  <h4>Keterkaitan</h4>
  <p>Mempersiapkan fondasi operasional sebelum memasuki pemantauan produksi Bab 10–12.</p>

  <h4>Kesalahan umum</h4>
  <p>Menjalankan ratusan tes independen tanpa memanfaatkan pengelompokan partisi maupun deduplikasi kueri.</p>

  <p><strong>Sumber:</strong> <a href="https://www.conduktor.io/glossary/dbt-tests-and-data-quality-checks">dbt Tests and Data Quality Checks</a>; <a href="https://docs.soda.io/">Soda Data Quality Documentation</a>.</p>

  </details>

</details>

<details>
<summary><h2>Bab 10: Pemantauan Data Freshness, Volume, dan Kelangsungan Pipeline</h2></summary>

<p><strong>Catatan:</strong> Merancang mekanisme deteksi dini keterlambatan data, penurunan volume mendadak, dan pipeline macet sebelum pengguna menyadarinya.</p>

  <details>
  <summary><h3>A. Pengukuran Data Freshness: Event Time vs Ingestion Time</h3></summary>

  <p><strong>Brief:</strong> Pengukuran Data Freshness: Event Time vs Ingestion Time — Memilih stempel waktu yang tepat agar pemantauan keterlambatan mencerminkan kebaruan data yang sebenarnya.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 10A: Memilih stempel waktu yang tepat agar pemantauan keterlambatan mencerminkan kebaruan data yang sebenarnya.</p>

  <h4>Poin bahasan</h4>
  <p>Perbedaan event_time, processing_time, dan loaded_at_time; lag end-to-end; dampak zona waktu dan jam perangkat klien (clock skew).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Freshness_lag = t_check - max(loaded_at_time); Business_lag = t_check - max(event_time).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jika pipeline memuat data tepat waktu tiap 15 menit (Freshness_lag = 10 menit), namun API mitra mengirim ulang transaksi 2 hari lalu, Business_lag membedakan apakah sumber berhenti mengirim data baru.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Tim analitik sempat mengira pipeline Kafka mati karena `event_time` tertinggal akibat perangkat IoT luring saat akhir pekan. Latihan: pilih kolom timestamp utama untuk 4 tabel berbeda.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada metrik freshness di pipeline analitik; protokol sinkronisasi waktu NTP tidak dibahas.</p>

  <h4>Keterkaitan</h4>
  <p>Memperluas konsep freshness dasar dari Bab 1E dan dbt source freshness Bab 7E.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan `max(event_time)` pada tabel bisnis bertrafik rendah saat malam hari sehingga selalu memicu alarm palsu.</p>

  <p><strong>Sumber:</strong> <a href="https://www.getdbt.com/blog/data-quality-testing">dbt Data Quality Testing</a>; <a href="https://www.getdbt.com/blog/getting-started-data-quality-management">dbt Data Quality Management</a>.</p>

  </details>

  <details>
  <summary><h3>B. Pemantauan Volume Data dan Laju Pertumbuhan Tabel</h3></summary>

  <p><strong>Brief:</strong> Pemantauan Volume Data dan Laju Pertumbuhan Tabel — Mendeteksi drop volume, lonjakan duplikasi, maupun tabel yang berhenti bertumbuh melalui metadata murah.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 10B: Mendeteksi drop volume, lonjakan duplikasi, maupun tabel yang berhenti bertumbuh melalui metadata murah.</p>

  <h4>Poin bahasan</h4>
  <p>Delta baris harian/per jam, pertumbuhan ukuran byte, rasio perubahan terhadap rata-rata 7/28 hari, dan pemindaian metadata `INFORMATION_SCHEMA`.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Delta_volume = (rows_t - rows_{t-1}) / rows_{t-1} * 100%; batas statis awal vs pita dinamis.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Misal rata-rata pemuatan harian 1.000.000 baris ± 12%. Penurunan menjadi 450.000 baris (-55%) segera memicu alert P1 karena mengindikasikan job ekstraksi terpotong.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah perubahan pagination API menyebabkan pipeline hanya mengambil 100 baris pertama alih-alih seluruh halaman; monitor volume menangkap drop 98% dalam 15 menit. Latihan: tulis kueri SQL selisih baris harian.</p>

  <h4>Batas Cakupan</h4>
  <p>Membahas pemantauan volume tabel batch dan lakehouse.</p>

  <h4>Keterkaitan</h4>
  <p>Salah satu pilar utama Data Observability dari Bab 2B.</p>

  <h4>Kesalahan umum</h4>
  <p>Hanya mengecek apakah `row_count &gt; 0` sehingga kehilangan 80% baris data tetap dianggap sukses.</p>

  <p><strong>Sumber:</strong> <a href="https://www.getdbt.com/blog/getting-started-data-quality-management">dbt Data Quality Management</a>; <a href="https://openlineage.io/docs/">OpenLineage Specification Docs</a>.</p>

  </details>

  <details>
  <summary><h3>C. Pemantauan Pipeline Macet (Silent Failures) dan Deadman Switch</h3></summary>

  <p><strong>Brief:</strong> Pemantauan Pipeline Macet (Silent Failures) dan Deadman Switch — Menangkap kegagalan senyap di mana job tidak pernah berjalan, tidak mengirim error, tetapi juga tidak menghasilkan data baru.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 10C: Menangkap kegagalan senyap di mana job tidak pernah berjalan, tidak mengirim error, tetapi juga tidak menghasilkan data baru.</p>

  <h4>Poin bahasan</h4>
  <p>Pola heartbeat/deadman switch, jadwal ekspektasi kedatangan (expected arrival window), dan perbedaan status task sukses vs isi tabel kosong.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Heartbeat check: jika tidak ada rekaman sukses baru dalam `T_interval + grace_period`, picu peringatan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk job laporan jam 06.00 WIB dengan durasi normal 20 menit, set deadman switch pada pukul 06.45 WIB agar keterlambatan scheduler langsung terdeteksi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Akibat kesalahan cron expression saat pergantian DST, DAG penagihan tidak pernah terpicu selama 2 hari; deadman switch baru menangkapnya pada menit ke-45. Latihan: rancang aturan deadman switch untuk 3 jadwal berbeda.</p>

  <h4>Batas Cakupan</h4>
  <p>Berfokus pada deteksi kegagalan senyap di lapisan jadwal/data.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi notifikasi error aktif pada orkestrator (Bab 9B).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengandalkan hanya alert `on_failure` task karena tidak pernah berbunyi apabila scheduler sendiri tidak memicu task tersebut.</p>

  <p><strong>Sumber:</strong> <a href="https://www.getdbt.com/blog/getting-started-data-quality-management">dbt Data Quality Management</a>; <a href="https://docs.greatexpectations.io/docs/0.18/oss/guides/validation/validate_data_overview/">Great Expectations Validation Workflow</a>.</p>

  </details>

  <details>
  <summary><h3>D. Strategi Backfill dan Penanganan Late-Arriving Data</h3></summary>

  <p><strong>Brief:</strong> Strategi Backfill dan Penanganan Late-Arriving Data — Mengatur ulang metrik monitoring agar operasi backfill atau data terlambat tidak memicu kebingungan maupun menimpa tren normal.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 10D: Mengatur ulang metrik monitoring agar operasi backfill atau data terlambat tidak memicu kebingungan maupun menimpa tren normal.</p>

  <h4>Poin bahasan</h4>
  <p>Pemisahan label backfill vs run reguler, jendela rekalkulasi lookback (misal 3–7 hari), dan validasi idempotensi saat partisi diulang.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Idempotensi: f(f(x)) = f(x) — memuat ulang partisi tanggal `D` harus menghasilkan jumlah baris dan agregat identik.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Saat melakukan backfill 30 hari lalu, matikan sementara alert freshness untuk rentang historis tetapi tetap jalankan uji `unique`, `not_null`, dan rekonsiliasi saldo.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Aplikasi mobile mengunggah transaksi luring setelah 48 jam; jendela lookback 3 hari di pipeline transformasi menyerapnya tanpa meninggalkan selisih permanen. Latihan: susun prosedur aman sebelum menjalankan backfill.</p>

  <h4>Batas Cakupan</h4>
  <p>Membahas interaksi backfill terhadap monitoring kualitas data.</p>

  <h4>Keterkaitan</h4>
  <p>Menjaga akurasi jangka panjang setelah peringatan volume/freshness di Bab 10A–10B.</p>

  <h4>Kesalahan umum</h4>
  <p>Menjalankan `INSERT` ulang tanpa menghapus atau melakukan `MERGE` pada partisi target sehingga menggandakan volume historis.</p>

  <p><strong>Sumber:</strong> <a href="https://www.getdbt.com/blog/data-quality-testing">dbt Data Quality Testing</a>; <a href="https://docs.soda.io/">Soda Data Quality Documentation</a>.</p>

  </details>

  <details>
  <summary><h3>E. Merancang Dasbor Kesehatan Pipeline Berbasis SLI</h3></summary>

  <p><strong>Brief:</strong> Merancang Dasbor Kesehatan Pipeline Berbasis SLI — Menyajikan indikator kesegaran, kelengkapan, dan keberhasilan uji dalam satu layar ringkas bagi tim data dan pemangku kepentingan.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 10E: Menyajikan indikator kesegaran, kelengkapan, dan keberhasilan uji dalam satu layar ringkas bagi tim data dan pemangku kepentingan.</p>

  <h4>Poin bahasan</h4>
  <p>Tiga tampilan dasbor: ringkasan eksekutif (status hijau/merah per domain), operasional tim data (MTTR, alert aktif), dan tren kualitas mingguan.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>SLI Freshness = (jumlah_interval_memenuhi_target / total_interval) * 100%.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jika selama 30 hari terdapat 720 pemeriksaan per jam dan 714 memenuhi target freshness &lt;= 30 menit, maka SLI Freshness = 714/720 = 99,17%.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dasbor mingguan membantu VP Data melihat bahwa 70% insiden berasal dari satu sistem CRM lama sehingga prioritas perbaikan anggaran tepat sasaran. Latihan: rancang 5 panel utama dasbor kualitas data.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada visualisasi metrik kualitas data operasional; perancangan UI dashboard bisnis umum berada di buku BI.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi dasar pelaporan formal SLA/SLO pada Bab 14.</p>

  <h4>Kesalahan umum</h4>
  <p>Memenuhi dasbor dengan puluhan grafik mentah tanpa indikator warna status yang jelas sehingga eksekutif kesulitan mengambil keputusan.</p>

  <p><strong>Sumber:</strong> <a href="https://www.getdbt.com/blog/getting-started-data-quality-management">dbt Data Quality Management</a>; <a href="https://docs.greatexpectations.io/docs/0.18/oss/guides/validation/validate_data_overview/">Great Expectations Validation Workflow</a>.</p>

  </details>

</details>

<details>
<summary><h2>Bab 11: Deteksi Anomali Statistik untuk Kualitas Data</h2></summary>

<p><strong>Catatan:</strong> Menerapkan metode statistik praktis untuk menangkap penyimpangan volume, rasio null, dan pergeseran distribusi secara otomatis.</p>

  <details>
  <summary><h3>A. Metode Z-Score dan Modifikasi MAD untuk Metrik Stabil</h3></summary>

  <p><strong>Brief:</strong> Metode Z-Score dan Modifikasi MAD untuk Metrik Stabil — Menggunakan ukuran penyimpangan standar yang tahan terhadap outlier ekstrem guna menandai lonjakan atau penurunan tidak wajar.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 11A: Menggunakan ukuran penyimpangan standar yang tahan terhadap outlier ekstrem guna menandai lonjakan atau penurunan tidak wajar.</p>

  <h4>Poin bahasan</h4>
  <p>Z-score klasik (mean &amp; SD), keterbatasan Z-score saat baseline tercemar outlier, serta Modified Z-score berbasis median dan MAD.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Z = (x - mu) / sigma; MAD = median(|x_i - median(x)|); M_i = 0,6745 * (x_i - median) / MAD.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jika rata-rata harian 500.000 baris dengan SD 25.000, lalu hari ini masuk 380.000 baris, maka Z = (380.000 - 500.000)/25.000 = -4,8 (anomali kuat karena |Z| &gt; 3).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Setelah satu insiden lonjakan 10x lipat mencemari rata-rata historis, Z-score gagal menangkap drop kecil berikutnya; beralih ke MAD menjaga ketajaman deteksi. Latihan: hitung Z dan Modified Z untuk deret 7 angka.</p>

  <h4>Batas Cakupan</h4>
  <p>Membahas penerapan statistik praktis pada deret metrik kualitas data; penurunan matematis distribusi normal dibahas di Buku 18.</p>

  <h4>Keterkaitan</h4>
  <p>Meningkatkan ketepatan ambang dinamis melampaui aturan statis Bab 4D.</p>

  <h4>Kesalahan umum</h4>
  <p>Memasukkan nilai hari anomali ke dalam jendela perhitungan baseline berikutnya sehingga menggeser batas kewajaran.</p>

  <p><strong>Sumber:</strong> <a href="https://www.conduktor.io/glossary/dbt-tests-and-data-quality-checks">dbt Tests and Data Quality Checks</a>; <a href="https://docs.soda.io/">Soda Data Quality Documentation</a>.</p>

  </details>

  <details>
  <summary><h3>B. Batas Interquartile Range (IQR) dan Moving Average</h3></summary>

  <p><strong>Brief:</strong> Batas Interquartile Range (IQR) dan Moving Average — Membangun pita kewajaran non-parametrik sederhana untuk data yang memiliki distribusi miring (skewed).</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 11B: Membangun pita kewajaran non-parametrik sederhana untuk data yang memiliki distribusi miring (skewed).</p>

  <h4>Poin bahasan</h4>
  <p>Pagar Tukey berbasis Q1/Q3/IQR, Simple Moving Average (SMA), Exponentially Weighted Moving Average (EWMA), dan pemilihan panjang jendela.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Batas bawah = Q1 - k*IQR; Batas atas = Q3 + k*IQR (k=1,5 untuk peringatan, k=3,0 untuk anomali ekstrem).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>EWMA dengan faktor peluruhan alpha=0,2: S_t = 0,2*x_t + 0,8*S_{t-1}. Memberi bobot lebih tinggi pada perubahan terbaru namun tetap halus terhadap fluktuasi acak.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada rasio null kolom kode kupon yang biasanya 15%–22%, pagar IQR menandai lonjakan ke 41% tanpa menganggap sebaran harus berbentuk kurva lonceng. Latihan: bandingkan sensitivitas SMA-7 vs SMA-28.</p>

  <h4>Batas Cakupan</h4>
  <p>Berfokus pada pemantauan metrik kualitas univariat.</p>

  <h4>Keterkaitan</h4>
  <p>Berdampingan dengan metode Z-score/MAD (11A) dan musiman (11C).</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan panjang jendela terlalu pendek (misal 3 hari) sehingga fluktuasi wajar satu akhir pekan langsung memicu peringatan.</p>

  <p><strong>Sumber:</strong> <a href="https://www.conduktor.io/glossary/dbt-tests-and-data-quality-checks">dbt Tests and Data Quality Checks</a>; <a href="https://www.conduktor.io/glossary/great-expectations-data-testing-framework">Great Expectations Testing Framework</a>.</p>

  </details>

  <details>
  <summary><h3>C. Menangani Musiman Harian, Mingguan, dan Event Khusus</h3></summary>

  <p><strong>Brief:</strong> Menangani Musiman Harian, Mingguan, dan Event Khusus — Mencegah gelombang alarm palsu saat trafik bisnis alami naik pada jam sibuk, tanggal gajian, atau hari libur nasional.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 11C: Mencegah gelombang alarm palsu saat trafik bisnis alami naik pada jam sibuk, tanggal gajian, atau hari libur nasional.</p>

  <h4>Poin bahasan</h4>
  <p>Baseline terpisah per hari-dalam-minggu (weekday vs weekend), dekomposisi musiman aditif/multiplikatif, dan daftar kalender blackout/promo.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Seasonal baseline: bandingkan hari Senin jam 09.00 dengan rata-rata 4 hari Senin jam 09.00 sebelumnya (lag 7 hari).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Ritel e-commerce menaikkan pita toleransi volume sebesar 3x pada tanggal 11.11 dan 12.12 agar lonjakan pesanan sah tidak memicu gangguan P1.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Memisahkan baseline akhir pekan memangkas false positive mingguan dari 14 alert menjadi 1 alert relevan per bulan. Latihan: rancang strategi baseline untuk aplikasi transportasi online.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada penanganan pola musiman dalam pemantauan kualitas data.</p>

  <h4>Keterkaitan</h4>
  <p>Menyempurnakan masalah false positive dari Bab 4D dan 11A.</p>

  <h4>Kesalahan umum</h4>
  <p>Membandingkan trafik hari Minggu pagi secara langsung dengan rata-rata gabungan Senin–Jumat.</p>

  <p><strong>Sumber:</strong> <a href="https://www.getdbt.com/blog/getting-started-data-quality-management">dbt Data Quality Management</a>; <a href="https://docs.soda.io/">Soda Data Quality Documentation</a>.</p>

  </details>

  <details>
  <summary><h3>D. Deteksi Pergeseran Distribusi (Data Drift) dengan PSI dan KS</h3></summary>

  <p><strong>Brief:</strong> Deteksi Pergeseran Distribusi (Data Drift) dengan PSI dan KS — Menangkap perubahan halus pada sebaran nilai fitur atau kolom bisnis meskipun tidak ada NULL maupun error skema.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 11D: Menangkap perubahan halus pada sebaran nilai fitur atau kolom bisnis meskipun tidak ada NULL maupun error skema.</p>

  <h4>Poin bahasan</h4>
  <p>Population Stability Index (PSI) untuk data binned, uji Kolmogorov-Smirnov (KS) untuk variabel kontinu, dan Jensen-Shannon divergence.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>PSI = sum((Actual_i - Expected_i) * ln(Actual_i / Expected_i)). Ambang umum: &lt; 0,1 stabil, 0,1–0,25 perubahan sedang, &gt; 0,25 drift signifikan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jika proporsi transaksi pada kategori A turun dari 40% (0,40) menjadi 20% (0,20), kontribusi bin A terhadap PSI = (0,20 - 0,40) * ln(0,20/0,40) = (-0,20)*(-0,693) = 0,1386.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Model skor kredit mulai menurun akurasinya karena PSI kolom pendapatan bulanan menembus 0,31 pasca perubahan formulir registrasi. Latihan: hitung kontribusi PSI untuk tabel 4 bin sederhana.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada deteksi drift distribusi untuk kualitas data dan input ML; retraining model ML dibahas pada buku MLOps.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi jembatan penting ke kualitas data untuk Machine Learning pada Bab 16.</p>

  <h4>Kesalahan umum</h4>
  <p>Membagi bin dengan frekuensi nol tanpa smoothing epsilon kecil sehingga memicu error pembagian atau log(0).</p>

  <p><strong>Sumber:</strong> <a href="https://www.conduktor.io/glossary/great-expectations-data-testing-framework">Great Expectations Testing Framework</a>; <a href="https://www.conduktor.io/glossary/dbt-tests-and-data-quality-checks">dbt Tests and Data Quality Checks</a>.</p>

  </details>

  <details>
  <summary><h3>E. Evaluasi Kualitas Sistem Deteksi Anomali dan Umpan Balik</h3></summary>

  <p><strong>Brief:</strong> Evaluasi Kualitas Sistem Deteksi Anomali dan Umpan Balik — Mengukur apakah detektor anomali benar-benar membantu tim atau justru menimbulkan gangguan berlebih melalui loop umpan balik.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 11E: Mengukur apakah detektor anomali benar-benar membantu tim atau justru menimbulkan gangguan berlebih melalui loop umpan balik.</p>

  <h4>Poin bahasan</h4>
  <p>Pelabelan alert (true incident, benign change, false alarm), kurva presisi-recall, penyesuaian sensitivitas per tier tabel, dan peninjauan berkala.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Alert Signal-to-Noise Ratio = True_Incidents / Total_Alerts; target operasional &gt;= 60–70%.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jika dalam 1 bulan detektor volume mengirim 20 alert dan 15 di antaranya memang gangguan nyata, SNR = 75% (layak dipertahankan di kanal P1).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Menambahkan tombol &#x27;Tandai Normal/Benar&#x27; pada pesan Slack memungkinkan insinyur melatih ulang ambang sensitivitas tiap kuartal. Latihan: buat prosedur evaluasi bulanan untuk aturan anomali.</p>

  <h4>Batas Cakupan</h4>
  <p>Membahas tata kelola metrik detektor anomali data.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan pemodelan statistik (11A–11D) ke proses respons insiden Bab 13.</p>

  <h4>Kesalahan umum</h4>
  <p>Memasang detektor otomatis tanpa pernah mencatat apakah alert yang muncul benar-benar berguna atau hanya diabaikan.</p>

  <p><strong>Sumber:</strong> <a href="https://www.getdbt.com/blog/getting-started-data-quality-management">dbt Data Quality Management</a>; <a href="https://www.conduktor.io/glossary/dbt-tests-and-data-quality-checks">dbt Tests and Data Quality Checks</a>.</p>

  </details>

  <details>
  <summary><h3>F. Integrasi Anomaly Detection dengan Pipeline Alerting dan Auto-Suppression</h3></summary>

  <p><strong>Brief:</strong> Integrasi Anomaly Detection dengan Pipeline Alerting dan Auto-Suppression — Merangkai keluaran detektor statistik ke sistem deduplikasi alert agar satu gangguan hulu tidak menghasilkan badai notifikasi.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 11F: Merangkai keluaran detektor statistik ke sistem deduplikasi alert agar satu gangguan hulu tidak menghasilkan badai notifikasi.</p>

  <h4>Poin bahasan</h4>
  <p>Grouping alert berbasis akar masalah lineage, jendela cooldown (suppression window), prioritisasi skor keparahan, serta eskalasi bertahap.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Logika suppression: bila tabel induk `raw_orders` memicu anomali volume, redam alert volume serupa pada 10 tabel turunan selama jendela 60 menit.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Skor keparahan gabungan: Severity = bobot_tier * skor_deviasi * jumlah_konsumen_hilir. Hanya alert di atas ambang tertentu yang memanggil pager on-call.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Saat ekstraksi ERP terhenti, auto-suppression memangkas 47 pesan Slack duplikat menjadi 1 insiden utama yang menunjuk tepat ke tabel sumber. Latihan: rancang aturan pengelompokan alert untuk satu rantai 5 tabel.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada deduplikasi dan peredaman sinyal anomali kualitas data.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi transisi mulus menuju pelacakan lineage OpenLineage pada Bab 12.</p>

  <h4>Kesalahan umum</h4>
  <p>Membiarkan setiap tabel turunan menembakkan notifikasi terpisah saat akar gangguan berada pada satu tabel hulu yang sama.</p>

  <p><strong>Sumber:</strong> <a href="https://openlineage.io/docs/">OpenLineage Specification Docs</a>; <a href="https://www.getdbt.com/blog/getting-started-data-quality-management">dbt Data Quality Management</a>.</p>

  </details>

</details>

<details>
<summary><h2>Bab 12: Data Lineage dan Analisis Dampak dengan OpenLineage</h2></summary>

<p><strong>Catatan:</strong> Memetakan alur asal-usul data dari sumber hingga dasbor akhir agar akar masalah dan radius dampak insiden dapat ditemukan dalam hitungan menit.</p>

  <details>
  <summary><h3>A. Konsep Core Model OpenLineage: Dataset, Job, dan Run</h3></summary>

  <p><strong>Brief:</strong> Konsep Core Model OpenLineage: Dataset, Job, dan Run — Memahami standar terbuka OpenLineage untuk mencatat metadata eksekusi pipeline lintas alat secara seragam.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 12A: Memahami standar terbuka OpenLineage untuk mencatat metadata eksekusi pipeline lintas alat secara seragam.</p>

  <h4>Poin bahasan</h4>
  <p>Entitas inti Dataset, Job, dan Run; penamaan namespace unik; event siklus hidup (`START`, `RUNNING`, `COMPLETE`, `FAIL`, `ABORT`); serta ekstensi facets.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Struktur event: `{eventType, eventTime, run: {runId, facets}, job: {namespace, name}, inputs: [...], outputs: [...]}`.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Setiap kali tugas Airflow atau job Spark selesai, sistem memancarkan event JSON OpenLineage yang menghubungkan dataset input ke dataset output secara otomatis.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Organisasi yang memadukan Airflow, Spark, dan dbt menyatukan seluruh metadata eksekusi dalam satu graf lineage tanpa skrip parser kustom. Latihan: petakan entity Dataset/Job/Run untuk satu job ETL harian.</p>

  <h4>Batas Cakupan</h4>
  <p>Mengacu pada spesifikasi resmi OpenLineage; implementasi vendor katalog komersial tidak dibandingkan rinci di sini.</p>

  <h4>Keterkaitan</h4>
  <p>Mengoperasionalkan pilar kelima Data Observability (Bab 2B).</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan nama dataset tidak konsisten antar alat (misal dengan/tanpa nama database) sehingga graf lineage terputus.</p>

  <p><strong>Sumber:</strong> <a href="https://openlineage.io/docs/">OpenLineage Specification Docs</a>.</p>

  </details>

  <details>
  <summary><h3>B. Table-Level Lineage vs Column-Level Lineage</h3></summary>

  <p><strong>Brief:</strong> Table-Level Lineage vs Column-Level Lineage — Membandingkan tingkat kedalaman pelacakan relasi antar tabel dan antar kolom untuk keperluan debugging dan kepatuhan PII.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 12B: Membandingkan tingkat kedalaman pelacakan relasi antar tabel dan antar kolom untuk keperluan debugging dan kepatuhan PII.</p>

  <h4>Poin bahasan</h4>
  <p>Graf ketergantungan tabel (DAG), pemetaan ekspresi SQL ke kolom asal (column lineage), serta biaya pemeliharaan parsing SQL.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Contoh kolom: `mart_sales.net_revenue &lt;- stg_orders.gross_amount - stg_orders.discount_amount`.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan table-level lineage untuk mempercepat analisis dampak gangguan freshness, dan aktifkan column-level lineage pada tabel Tier-0 serta kolom PII/finansial.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Saat kolom `email` di sumber ditandai sebagai PII, column-level lineage langsung menemukan 14 kolom turunan yang ikut memerlukan enkripsi atau masking. Latihan: telusuri asal 1 KPI pendapatan melalui 3 lapis SQL.</p>

  <h4>Batas Cakupan</h4>
  <p>Membahas konsep pemetaan lineage analitik dan penggunaannya untuk kualitas data.</p>

  <h4>Keterkaitan</h4>
  <p>Mendukung penanganan insiden cepat di Bab 13 dan kepatuhan privasi.</p>

  <h4>Kesalahan umum</h4>
  <p>Mencoba membangun pelacakan kolom manual di spreadsheet yang langsung usang begitu SQL diperbarui.</p>

  <p><strong>Sumber:</strong> <a href="https://openlineage.io/docs/">OpenLineage Specification Docs</a>; <a href="https://www.getdbt.com/blog/getting-started-data-quality-management">dbt Data Quality Management</a>.</p>

  </details>

  <details>
  <summary><h3>C. Analisis Akar Masalah (Root Cause Analysis) Berbasis Graf</h3></summary>

  <p><strong>Brief:</strong> Analisis Akar Masalah (Root Cause Analysis) Berbasis Graf — Menggunakan penelusuran hulu (upstream traversal) untuk memisahkan penyebab utama dari gejala hilir saat insiden terjadi.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 12C: Menggunakan penelusuran hulu (upstream traversal) untuk memisahkan penyebab utama dari gejala hilir saat insiden terjadi.</p>

  <h4>Poin bahasan</h4>
  <p>Algoritma penelusuran BFS/DFS hulu, korelasi stempel waktu kegagalan dengan commit Git terbaru, dan identifikasi job terakhir yang mengubah data.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Prosedur RCA: Mulai dari tabel gagal -&gt; Telusuri input upstream -&gt; Filter node dengan status `FAIL` atau anomali paling awal -&gt; Cek perubahan kode/skema.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jika `mart_exec_revenue` menunjukkan drop 40% pada pukul 07.00, telusuri ke `int_orders` (06.40) lalu `stg_payments` (06.15); temukan commit parser yang berubah pukul 05.50.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Insinyur memangkas waktu investigasi insiden dari 3 jam menjadi 12 menit dengan langsung melihat node merah paling hulu pada graf lineage. Latihan: tentukan akar masalah dari skenario 6 tabel berantai.</p>

  <h4>Batas Cakupan</h4>
  <p>Berfokus pada penelusuran akar masalah teknis data; metodologi postmortem blameless dibahas pada Bab 13.</p>

  <h4>Keterkaitan</h4>
  <p>Berdampingan erat dengan fitur auto-suppression Bab 11F.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghabiskan waktu memperbaiki kueri di tabel mart hilir padahal kerusakan berasal dari data sumber mentah dua lapis di atas.</p>

  <p><strong>Sumber:</strong> <a href="https://openlineage.io/docs/">OpenLineage Specification Docs</a>; <a href="https://www.getdbt.com/blog/getting-started-data-quality-management">dbt Data Quality Management</a>.</p>

  </details>

  <details>
  <summary><h3>D. Analisis Radius Dampak (Blast Radius) Sebelum Perubahan</h3></summary>

  <p><strong>Brief:</strong> Analisis Radius Dampak (Blast Radius) Sebelum Perubahan — Memeriksa konsumen hilir (downstream traversal) sebelum mengubah kolom, mengganti logika SQL, atau memensiunkan tabel.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 12D: Memeriksa konsumen hilir (downstream traversal) sebelum mengubah kolom, mengganti logika SQL, atau memensiunkan tabel.</p>

  <h4>Poin bahasan</h4>
  <p>Identifikasi dashboard BI, model ML, ekspor Reverse ETL, dan tim pemilik yang bergantung pada tabel tertentu; komunikasi perubahan terjadwal.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Blast radius count = jumlah tabel mart + jumlah dashboard + jumlah model ML + jumlah ekspor aktif yang terhubung downstream.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Sebelum menghapus kolom `legacy_user_tier`, jalankan traversal hilir: jika blast radius = 0 selama 90 hari, aman untuk di-deprecate setelah masa pemberitahuan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pengecekan blast radius pada Pull Request memperingatkan analis bahwa mengganti satuan kolom `durasi_detik` menjadi menit akan memengaruhi 9 dashboard SLA. Latihan: susun daftar notifikasi perubahan untuk satu skema inti.</p>

  <h4>Batas Cakupan</h4>
  <p>Membahas analisis dampak perubahan skema/data menggunakan graf lineage.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi praktik wajib sebelum memodifikasi kontrak data pada Bab 14.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengubah tipe data atau menghapus kolom sumber secara sepihak tanpa memberi tahu pemilik dashboard dan model ML hilir.</p>

  <p><strong>Sumber:</strong> <a href="https://openlineage.io/docs/">OpenLineage Specification Docs</a>; <a href="https://www.getdbt.com/blog/data-quality-testing">dbt Data Quality Testing</a>.</p>

  </details>

  <details>
  <summary><h3>E. Integrasi OpenLineage dengan Airflow, Spark, dbt, dan GX</h3></summary>

  <p><strong>Brief:</strong> Integrasi OpenLineage dengan Airflow, Spark, dbt, dan GX — Menghubungkan emisi metadata dari berbagai mesin eksekusi populer ke satu backend pengumpul seperti Marquez.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 12E: Menghubungkan emisi metadata dari berbagai mesin eksekusi populer ke satu backend pengumpul seperti Marquez.</p>

  <h4>Poin bahasan</h4>
  <p>Listener/plugin bawaan (`openlineage-airflow`, `openlineage-spark`, `openlineage-dbt`), konfigurasi endpoint HTTP `OPENLINEAGE_URL`, dan validasi event terkirim.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Arsitektur: `[Airflow, Spark, dbt, GX] --(HTTP JSON events)--&gt; Marquez / Lineage Backend --(UI &amp; API)--&gt; Tim Data`.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Uji integrasi satu pipeline kecil: verifikasi kemunculan dataset input, output, serta status `COMPLETE` dan facet `DataQualityAssertions` dari GX.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Menghubungkan facet hasil uji GX langsung ke node tabel pada graf lineage memungkinkan pengguna BI melihat status kesehatan data sebelum membaca grafik. Latihan: rancang daftar integrasi bertahap untuk 4 alat utama.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada pola integrasi arsitektural ekosistem OpenLineage.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup bab pemantauan teknis sebelum masuk ke manajemen insiden dan tata kelola (Bab 13–14).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengaktifkan plugin lineage di seluruh cluster produksi sekaligus tanpa menguji beban jaringan dan kapasitas penyimpanan backend.</p>

  <p><strong>Sumber:</strong> <a href="https://openlineage.io/docs/">OpenLineage Specification Docs</a>; <a href="https://docs.greatexpectations.io/docs/0.18/oss/guides/validation/validate_data_overview/">Great Expectations Validation Workflow</a>.</p>

  </details>

</details>

<details>
<summary><h2>Bab 13: Manajemen Insiden, Runbook, dan Budaya Kualitas Data</h2></summary>

<p><strong>Catatan:</strong> Mengubah respons insiden data dari kepanikan ad-hoc menjadi proses yang tenang, terukur, dan menghasilkan perbaikan permanen.</p>

  <details>
  <summary><h3>A. Siklus Hidup Insiden Data: Detect, Triage, Resolve, Review</h3></summary>

  <p><strong>Brief:</strong> Siklus Hidup Insiden Data: Detect, Triage, Resolve, Review — Menstandarkan alur penanganan mulai dari bunyi peringatan pertama hingga penutupan insiden dan tindakan pencegahan.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 13A: Menstandarkan alur penanganan mulai dari bunyi peringatan pertama hingga penutupan insiden dan tindakan pencegahan.</p>

  <h4>Poin bahasan</h4>
  <p>Empat fase penanganan, klasifikasi keparahan (SEV-1 s.d. SEV-3), komunikasi status transparan ke pengguna bisnis, dan penunjukan Incident Commander.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Target respons SEV-1: Acknowledge &lt;= 15 menit, update status tiap 30 menit, resolusi atau mitigasi &lt;= 4 jam.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Buat satu kanal insiden khusus per kejadian SEV-1 agar riwayat temuan, kueri diagnostik, dan keputusan perbaikan terkumpul rapi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Komunikasi proaktif (&#x27;Laporan penjualan pagi sedang tertunda akibat isu sumber pembayaran, estimasi pulih 09.30&#x27;) menjaga kepercayaan direksi dibanding diam. Latihan: susun template pesan status insiden.</p>

  <h4>Batas Cakupan</h4>
  <p>Berfokus pada manajemen insiden data; protokol keamanan siber khusus dibahas pada buku keamanan informasi.</p>

  <h4>Keterkaitan</h4>
  <p>Menindaklanjuti peringatan otomatis dari Bab 6, 9, 10, dan 11.</p>

  <h4>Kesalahan umum</h4>
  <p>Membiarkan beberapa insinyur memperbaiki tabel yang sama secara bersamaan tanpa koordinasi satu komandan insiden.</p>

  <p><strong>Sumber:</strong> <a href="https://www.getdbt.com/blog/getting-started-data-quality-management">dbt Data Quality Management</a>; <a href="https://docs.soda.io/">Soda Data Quality Documentation</a>.</p>

  </details>

  <details>
  <summary><h3>B. Menyusun Runbook Investigasi Kualitas Data yang Praktis</h3></summary>

  <p><strong>Brief:</strong> Menyusun Runbook Investigasi Kualitas Data yang Praktis — Menyediakan panduan langkah demi langkah bagi insinyur on-call untuk mendiagnosis dan memulihkan kegagalan uji umum.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 13B: Menyediakan panduan langkah demi langkah bagi insinyur on-call untuk mendiagnosis dan memulihkan kegagalan uji umum.</p>

  <h4>Poin bahasan</h4>
  <p>Struktur runbook (gejala, kueri diagnostik siap salin, jalur eskalasi pemilik sumber, langkah mitigasi/backfill, dan kriteria selesai).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Komponen wajib runbook: 1) Dampak tabel, 2) 3 kueri cek awal, 3) Kontak pemilik, 4) Prosedur pemulihan, 5) Checklist verifikasi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk alert `duplicate_count &gt; 0` pada `fct_orders`, runbook mencantumkan kueri cek duplikat berdasarkan `order_id` dan perintah pemulihan partisi via `MERGE`.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Runbook lengkap memungkinkan insinyur baru menyelesaikan insiden freshness jam 02.00 tanpa harus membangunkan arsitek senior. Latihan: tulis 1 runbook ringkas untuk kegagalan `accepted_values`.</p>

  <h4>Batas Cakupan</h4>
  <p>Membahas dokumentasi operasional insiden data.</p>

  <h4>Keterkaitan</h4>
  <p>Mempersingkat MTTR yang dipantau pada dasbor SLI Bab 10E.</p>

  <h4>Kesalahan umum</h4>
  <p>Menulis runbook berupa teori umum yang tidak mencantumkan kueri diagnostik nyata maupun tautan kontak pemilik sistem.</p>

  <p><strong>Sumber:</strong> <a href="https://www.getdbt.com/blog/getting-started-data-quality-management">dbt Data Quality Management</a>; <a href="https://docs.greatexpectations.io/docs/0.18/oss/guides/validation/validate_data_overview/">Great Expectations Validation Workflow</a>.</p>

  </details>

  <details>
  <summary><h3>C. Strategi Triage dan Prioritisasi Saat Banyak Alert Bersamaan</h3></summary>

  <p><strong>Brief:</strong> Strategi Triage dan Prioritisasi Saat Banyak Alert Bersamaan — Menilai insiden mana yang harus ditangani terlebih dahulu berdasarkan dampak bisnis, jumlah konsumen, dan urgensi waktu.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 13C: Menilai insiden mana yang harus ditangani terlebih dahulu berdasarkan dampak bisnis, jumlah konsumen, dan urgensi waktu.</p>

  <h4>Poin bahasan</h4>
  <p>Matriks triage (Tier tabel x tingkat kerusakan x urgensi SLA), penundaan alert non-kritis, serta pemisahan mitigasi cepat vs perbaikan akar.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Urutan prioritas: SEV-1 (Tier-0 finansial/regulasi) &gt; SEV-2 (Tier-1 eksekutif/ML) &gt; SEV-3 (Tier-2 internal).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jika laporan keuangan harian dan tabel riset pemasaran gagal bersamaan, alokasikan 100% upaya awal ke pemulihan laporan keuangan sebelum jam rapat direksi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Tim data berhasil mencegah keterlambatan laporan harian bank karena langsung mengesampingkan 3 alert tabel sandbox saat pagi sibuk. Latihan: urutkan 5 skenario alert simultan berdasarkan prioritas triage.</p>

  <h4>Batas Cakupan</h4>
  <p>Berfokus pada keputusan operasional tim data saat tekanan waktu.</p>

  <h4>Keterkaitan</h4>
  <p>Memanfaatkan label tiering dari Bab 2E dan blast radius Bab 12D.</p>

  <h4>Kesalahan umum</h4>
  <p>Menangani alert berdasarkan urutan waktu masuk (FIFO) alih-alih tingkat dampak bisnisnya.</p>

  <p><strong>Sumber:</strong> <a href="https://www.getdbt.com/blog/getting-started-data-quality-management">dbt Data Quality Management</a>; <a href="https://docs.soda.io/">Soda Data Quality Documentation</a>.</p>

  </details>

  <details>
  <summary><h3>D. Blameless Postmortem dan Pencegahan Pengulangan Insiden</h3></summary>

  <p><strong>Brief:</strong> Blameless Postmortem dan Pencegahan Pengulangan Insiden — Menganalisis akar masalah secara objektif tanpa menyalahkan individu agar tim menghasilkan pengaman sistemik baru.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 13D: Menganalisis akar masalah secara objektif tanpa menyalahkan individu agar tim menghasilkan pengaman sistemik baru.</p>

  <h4>Poin bahasan</h4>
  <p>Format dokumen postmortem (ringkasan, linimasa UTC/WIB, akar masalah 5-Whys, hal yang berjalan baik, action items dengan pemilik &amp; tenggat).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Aturan emas: setiap insiden SEV-1/SEV-2 harus melahirkan minimal 1 tes otomatis baru atau perbaikan kontrak data untuk mencegah terulang.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan teknik 5-Whys hingga menemukan celah proses/sistem, bukan berhenti pada &#x27;insinyur lupa mengecek kolom&#x27;.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Postmortem insiden duplikasi transaksi menghasilkan unit test baru di CI dan pembatasan kunci komposit yang menutup celah tersebut selamanya. Latihan: susun analisis 5-Whys untuk satu insiden fiktif.</p>

  <h4>Batas Cakupan</h4>
  <p>Membahas budaya perbaikan berkelanjutan kualitas data.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan pelajaran operasional kembali ke penguatan suite uji CI (Bab 9A).</p>

  <h4>Kesalahan umum</h4>
  <p>Menjadikan postmortem sebagai rapat mencari kambing hitam sehingga tim enggan melaporkan anomali sejak dini.</p>

  <p><strong>Sumber:</strong> <a href="https://www.getdbt.com/blog/getting-started-data-quality-management">dbt Data Quality Management</a>; <a href="https://www.getdbt.com/blog/data-quality-testing">dbt Data Quality Testing</a>.</p>

  </details>

  <details>
  <summary><h3>E. Mengukur Kematangan Kualitas Data di Organisasi</h3></summary>

  <p><strong>Brief:</strong> Mengukur Kematangan Kualitas Data di Organisasi — Menilai kemajuan program kualitas data dari waktu ke waktu menggunakan metrik operasional yang objektif.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 13E: Menilai kemajuan program kualitas data dari waktu ke waktu menggunakan metrik operasional yang objektif.</p>

  <h4>Poin bahasan</h4>
  <p>Empat tahap kematangan (Reaktif -&gt; Terdeteksi -&gt; Terkendali -&gt; Otomatis/Proaktif), metrik tren kuartalan (MTTD, MTTR, jumlah insiden, % cakupan uji).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Target kuartalan: turunkan MTTD (Mean Time To Detect) dari &gt;24 jam menjadi &lt;30 menit, dan naikkan cakupan uji Tier-1 menuju &gt;90%.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan tren insiden yang ditemukan oleh sistem monitoring vs dilaporkan pengguna bisnis: target rasio deteksi internal &gt;= 80%.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dalam 6 bulan, proporsi insiden yang pertama kali dilaporkan eksekutif turun dari 65% menjadi 12% berkat pemantauan otomatis. Latihan: nilai posisi kematangan kualitas data tim Anda pada 4 aspek.</p>

  <h4>Batas Cakupan</h4>
  <p>Membahas evaluasi program kualitas data tingkat tim/organisasi.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi fondasi penetapan komitmen formal SLA dan kontrak data pada Bab 14.</p>

  <h4>Kesalahan umum</h4>
  <p>Hanya mengukur jumlah tes yang ditulis (vanity metric) tanpa memantau apakah insiden yang dirasakan pengguna benar-benar turun.</p>

  <p><strong>Sumber:</strong> <a href="https://www.getdbt.com/blog/getting-started-data-quality-management">dbt Data Quality Management</a>; <a href="https://docs.greatexpectations.io/docs/0.18/oss/guides/validation/validate_data_overview/">Great Expectations Validation Workflow</a>.</p>

  </details>

</details>

<details>
<summary><h2>Bab 14: Data Contracts, SLA, SLI, dan SLO</h2></summary>

<p><strong>Catatan:</strong> Membangun perjanjian teknis yang mengikat antara produser dan konsumen data untuk mencegah perubahan merusak sebelum terjadi.</p>

  <details>
  <summary><h3>A. Merancang Data Contract yang Dapat Dieksekusi Mesin</h3></summary>

  <p><strong>Brief:</strong> Merancang Data Contract yang Dapat Dieksekusi Mesin — Mendefinisikan skema, tipe data, semantik bisnis, aturan kualitas, dan pemilik dalam format terstruktur YAML/JSON yang divalidasi otomatis.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 14A: Mendefinisikan skema, tipe data, semantik bisnis, aturan kualitas, dan pemilik dalam format terstruktur YAML/JSON yang divalidasi otomatis.</p>

  <h4>Poin bahasan</h4>
  <p>Komponen kontrak data (identitas, skema, semantik, SLA, kualitas, versi), penyimpanan di repositori produser, serta validasi di CI.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Aturan versi semantik (SemVer): `MAJOR` untuk perubahan breaking, `MINOR` untuk kolom baru opsional, `PATCH` untuk perbaikan dokumentasi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Spesifikasi minimal kontrak: `dataset: billing.invoices`, `version: 2.1.0`, `owner: team-billing`, `fields: [{name: amount_idr, type: integer, nullable: false, min: 0}]`.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Ketika tim backend mengubah tipe `amount_idr` menjadi string di cabang PR mereka, validator kontrak otomatis menggagalkan build sebelum perubahan rilis ke produksi. Latihan: tulis draf kontrak YAML untuk 1 tabel pesanan.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada kontrak data untuk pipeline analitik; kontrak API REST/gRPC umum dibahas pada buku rekayasa backend.</p>

  <h4>Keterkaitan</h4>
  <p>Menggeser tanggung jawab kualitas ke kiri (shift-left) melengkapi pengujian Bab 7–8.</p>

  <h4>Kesalahan umum</h4>
  <p>Menulis kontrak data hanya sebagai dokumen Word/Confluence statis yang tidak pernah divalidasi otomatis oleh pipeline.</p>

  <p><strong>Sumber:</strong> <a href="https://docs.soda.io/">Soda Data Quality Documentation</a>; <a href="https://www.getdbt.com/blog/getting-started-data-quality-management">dbt Data Quality Management</a>.</p>

  </details>

  <details>
  <summary><h3>B. Membedakan dan Menentukan SLI, SLO, dan SLA Data</h3></summary>

  <p><strong>Brief:</strong> Membedakan dan Menentukan SLI, SLO, dan SLA Data — Menetapkan target keandalan data yang realistis, terukur, dan disepakati bersama pengguna bisnis.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 14B: Menetapkan target keandalan data yang realistis, terukur, dan disepakati bersama pengguna bisnis.</p>

  <h4>Poin bahasan</h4>
  <p>SLI (indikator terukur), SLO (target internal tim), SLA (komitmen eksternal/formal beserta konsekuensi), serta konsep error budget.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Contoh berantai: SLI = % hari tabel siap &lt;= 07.00 WIB; SLO = 99,5% per bulan (~3,6 jam error budget); SLA = 99,0%.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung anggaran keterlambatan: untuk target 99,5% selama 30 hari (43.200 menit), total waktu terlambat yang masih diizinkan = 0,005 * 43.200 = 216 menit/bulan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Kesepakatan SLO 99,5% menghindarkan tim dari janji mustahil &#x27;100% tanpa pernah terlambat&#x27; yang memicu stres dan biaya infrastruktur berlebihan. Latihan: hitung error budget untuk 3 target ketersediaan berbeda.</p>

  <h4>Batas Cakupan</h4>
  <p>Berfokus pada target layanan data analitik; tidak membahas kontrak hukum komersial eksternal.</p>

  <h4>Keterkaitan</h4>
  <p>Memformalkan metrik dasbor kesehatan pipeline dari Bab 10E.</p>

  <h4>Kesalahan umum</h4>
  <p>Menetapkan target SLA tanpa pernah mengukur SLI baseline historis sehingga target langsung dilanggar pada minggu pertama.</p>

  <p><strong>Sumber:</strong> <a href="https://www.getdbt.com/blog/getting-started-data-quality-management">dbt Data Quality Management</a>; <a href="https://docs.soda.io/">Soda Data Quality Documentation</a>.</p>

  </details>

  <details>
  <summary><h3>C. Negosiasi dan Kolaborasi Produser vs Konsumen Data</h3></summary>

  <p><strong>Brief:</strong> Negosiasi dan Kolaborasi Produser vs Konsumen Data — Membangun kesepahaman bersama mengenai biaya, jadwal, dan prioritas ketika produser dan konsumen memiliki kebutuhan berbeda.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 14C: Membangun kesepahaman bersama mengenai biaya, jadwal, dan prioritas ketika produser dan konsumen memiliki kebutuhan berbeda.</p>

  <h4>Poin bahasan</h4>
  <p>Mekanisme feedback loop lintas tim, masa tenggang deprecate kolom (deprecation window), dan kesepakatan dukungan saat rilis fitur baru.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Prosedur perubahan breaking: beri tahu konsumen minimal 30 hari sebelumnya, sediakan kolom lama dan baru berdampingan selama masa transisi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Dual-column migration: tambahkan `total_amount_v2` (MINOR) selama 1 bulan sambil memantau penggunaan `total_amount_v1` sebelum menghapus versi lama (MAJOR).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Kolaborasi awal antara tim produk dan tim data mencegah terhapusnya kolom `referral_source` yang dipakai kampanye akuisisi kuartalan. Latihan: susun agenda rapat kesepakatan kontrak data 30 menit.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada tata kelola teknis lintas tim produk dan data.</p>

  <h4>Keterkaitan</h4>
  <p>Menunjang kepatuhan blast radius Bab 12D.</p>

  <h4>Kesalahan umum</h4>
  <p>Memaksa tim produser menerapkan kontrak ketat pada puluhan tabel tanpa dukungan perkakas validasi otomatis dari tim platform data.</p>

  <p><strong>Sumber:</strong> <a href="https://www.getdbt.com/blog/getting-started-data-quality-management">dbt Data Quality Management</a>; <a href="https://openlineage.io/docs/">OpenLineage Specification Docs</a>.</p>

  </details>

  <details>
  <summary><h3>D. Integrasi Enforcement Kontrak ke Pipeline CI/CD Produser</h3></summary>

  <p><strong>Brief:</strong> Integrasi Enforcement Kontrak ke Pipeline CI/CD Produser — Menjadikan pengecekan kontrak data sebagai bagian dari gerbang rilis layanan backend sebelum masuk ke produksi.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 14D: Menjadikan pengecekan kontrak data sebagai bagian dari gerbang rilis layanan backend sebelum masuk ke produksi.</p>

  <h4>Poin bahasan</h4>
  <p>Validasi kompatibilitas skema di CI, pengujian sampel payload CDC/API, serta pelaporan pelanggaran kontrak kepada pemilik layanan.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Gate CI: bandingkan skema PR vs skema kontrak `main`; tolak merge bila terdapat penghapusan kolom atau perubahan tipe tak kompatibel.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan check otomatis pada repositori microservices yang memeriksa berkas migrasi database (Flyway/Liquibase) terhadap daftar kolom yang terikat kontrak analitik.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu langkah CI 10 detik pada repositori pembayaran menghentikan 90% kerusakan skema yang biasanya baru ditemukan keesokan paginya di warehouse. Latihan: petakan alur enforcement kontrak pada siklus PR backend.</p>

  <h4>Batas Cakupan</h4>
  <p>Membahas penegakan kontrak di titik produksi data.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi CI analitik Bab 9A dengan pengaman di hulu.</p>

  <h4>Kesalahan umum</h4>
  <p>Menaruh validator kontrak hanya setelah data tiba di warehouse sehingga insiden tetap terjadi di sisi konsumen.</p>

  <p><strong>Sumber:</strong> <a href="https://docs.soda.io/">Soda Data Quality Documentation</a>; <a href="https://www.conduktor.io/glossary/great-expectations-data-testing-framework">Great Expectations Testing Framework</a>.</p>

  </details>

  <details>
  <summary><h3>E. Pemantauan Kepatuhan Kontrak dan Peninjauan Berkala</h3></summary>

  <p><strong>Brief:</strong> Pemantauan Kepatuhan Kontrak dan Peninjauan Berkala — Menjaga agar kontrak data tetap relevan seiring perubahan model bisnis dan kebutuhan analitik.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 14E: Menjaga agar kontrak data tetap relevan seiring perubahan model bisnis dan kebutuhan analitik.</p>

  <h4>Poin bahasan</h4>
  <p>Dasbor kepatuhan SLA per produser, audit triwulanan kontrak yang tidak lagi aktif, serta pembaruan pemilik bila terjadi rotasi tim.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Metrik kesehatan kontrak: % kontrak aktif teruji otomatis, jumlah pelanggaran per bulan, dan waktu rata-rata penyelesaian pelanggaran.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Setiap kuartal, tinjau seluruh kontrak yang mencatat 0 pembaca hilir selama 90 hari untuk dirampingkan agar beban pemeliharaan tetap kecil.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Laporan kepatuhan bulanan memperlihatkan penurunan pelanggaran kontrak sebesar 75% dalam dua kuartal setelah penegakan CI aktif. Latihan: buat agenda review kontrak data triwulanan.</p>

  <h4>Batas Cakupan</h4>
  <p>Menutup bab kontrak dan SLA sebelum membandingkan pilihan ekosistem alat pada Bab 15.</p>

  <h4>Keterkaitan</h4>
  <p>Mengaitkan seluruh bab tata kelola dengan kebutuhan keberlanjutan jangka panjang.</p>

  <h4>Kesalahan umum</h4>
  <p>Melupakan pembaruan kolom `owner` ketika seorang insinyur pindah tim sehingga notifikasi kontrak tidak ada yang menerima.</p>

  <p><strong>Sumber:</strong> <a href="https://www.getdbt.com/blog/getting-started-data-quality-management">dbt Data Quality Management</a>; <a href="https://docs.soda.io/">Soda Data Quality Documentation</a>.</p>

  </details>

</details>

<details>
<summary><h2>Bab 15: Perbandingan Ekosistem Alat Kualitas Data</h2></summary>

<p><strong>Catatan:</strong> Membandingkan secara objektif Great Expectations, dbt tests, Soda, dan platform observability untuk memilih kombinasi yang paling tepat.</p>

  <details>
  <summary><h3>A. Matriks Perbandingan: GX vs dbt Tests vs Soda</h3></summary>

  <p><strong>Brief:</strong> Matriks Perbandingan: GX vs dbt Tests vs Soda — Menimbang kelebihan, keterbatasan, dan bahasa konfigurasi ketiga kerangka kerja pengujian data populer.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 15A: Menimbang kelebihan, keterbatasan, dan bahasa konfigurasi ketiga kerangka kerja pengujian data populer.</p>

  <h4>Poin bahasan</h4>
  <p>Paradigma kode (Python vs SQL vs YAML), target pengguna, dukungan sumber data (batch/streaming/SQL/Spark), kurva belajar, dan lisensi open-source.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Skoring terbobot 4 kriteria: Kesesuaian Stack (30%), Kemudahan Pemeliharaan (25%), Kekayaan Aturan (25%), Biaya Eksekusi (20%).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Contoh profil tim: tim analitik SQL murni → dbt tests unggul; tim Python/Spark multi-sumber → GX kuat; tim lintas bisnis/risiko → SodaCL mudah dibaca.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Startup fintech memadukan dbt tests untuk lapisan transformasi SQL dan SodaCL untuk aturan rekonsiliasi tim risiko tanpa menduplikasi upaya. Latihan: nilai 3 alat menggunakan matriks bobot sesuai kebutuhan tim Anda.</p>

  <h4>Batas Cakupan</h4>
  <p>Perbandingan teknis berdasar dokumentasi resmi; harga lisensi komersial dapat berubah mengikuti kebijakan vendor.</p>

  <h4>Keterkaitan</h4>
  <p>Menyintesiskan pembahasan mendalam Bab 5–8.</p>

  <h4>Kesalahan umum</h4>
  <p>Mencari satu alat tunggal untuk memaksa seluruh kasus penggunaan padahal kombinasi ramping sering lebih efektif.</p>

  <p><strong>Sumber:</strong> <a href="https://www.conduktor.io/glossary/great-expectations-data-testing-framework">Great Expectations Testing Framework</a>; <a href="https://www.conduktor.io/glossary/dbt-tests-and-data-quality-checks">dbt Tests and Data Quality Checks</a>; <a href="https://docs.soda.io/">Soda Data Quality Documentation</a>.</p>

  </details>

  <details>
  <summary><h3>B. Open-Source Mandiri vs Platform Data Observability Terkelola</h3></summary>

  <p><strong>Brief:</strong> Open-Source Mandiri vs Platform Data Observability Terkelola — Mengevaluasi pertimbangan biaya bangun sendiri (build) dibanding berlangganan solusi terkelola (buy).</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 15B: Mengevaluasi pertimbangan biaya bangun sendiri (build) dibanding berlangganan solusi terkelola (buy).</p>

  <h4>Poin bahasan</h4>
  <p>Biaya infrastruktur &amp; waktu pemeliharaan insinyur vs biaya lisensi langganan, fitur deteksi anomali otomatis, dan integrasi lineage siap pakai.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Model TCO tahunan: TCO_OSS = Jam_Maintenance * Tarif_Insinyur + Biaya_Cloud; TCO_SaaS = Biaya_Lisensi + Jam_Integrasi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jika tim kecil (2 insinyur) menghabiskan 15 jam/minggu hanya merawat skrip detektor anomali dan alerting kustom, biaya SDM dapat melampaui manfaat membangun sendiri.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Perusahaan skala menengah memilih dbt tests + Great Expectations di awal, lalu menambah lapisan observability otomatis saat jumlah tabel kritis menembus 500 tabel. Latihan: susun estimasi TCO sederhana 1 tahun.</p>

  <h4>Batas Cakupan</h4>
  <p>Membahas kerangka pengambilan keputusan arsitektural secara netral tanpa promosi vendor tertentu.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan strategi efisiensi biaya Bab 9E dengan keputusan investasi platform.</p>

  <h4>Kesalahan umum</h4>
  <p>Hanya membandingkan harga lisensi SaaS terhadap &#x27;$0&#x27; untuk open-source tanpa menghitung biaya waktu rekayasa dan perawatan.</p>

  <p><strong>Sumber:</strong> <a href="https://www.getdbt.com/blog/getting-started-data-quality-management">dbt Data Quality Management</a>; <a href="https://www.conduktor.io/glossary/great-expectations-data-testing-framework">Great Expectations Testing Framework</a>.</p>

  </details>

  <details>
  <summary><h3>C. Pola Arsitektur Hibrida untuk Skala Menengah dan Besar</h3></summary>

  <p><strong>Brief:</strong> Pola Arsitektur Hibrida untuk Skala Menengah dan Besar — Menggabungkan pengujian deterministik deklaratif dengan pemantauan anomali dan lineage tanpa menciptakan duplikasi aturan.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 15C: Menggabungkan pengujian deterministik deklaratif dengan pemantauan anomali dan lineage tanpa menciptakan duplikasi aturan.</p>

  <h4>Poin bahasan</h4>
  <p>Pembagian tanggung jawab antar lapisan: kontrak di hulu (producer CI), dbt tests di transformasi SQL, GX/Soda pada gerbang lintas sistem, OpenLineage di orkestrator.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Prinsip satu sumber kebenaran aturan: setiap pemeriksaan kritis memiliki tepat satu pemilik dan satu tempat eksekusi utama.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pastikan aturan `unique` dan `not_null` pada tabel mart tidak dijalankan ganda oleh dbt sekaligus GX kecuali untuk kebutuhan audit silang khusus.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Menyatukan aturan dalam pembagian lapisan memangkas waktu komputasi harian 35% dan menghilangkan konflik definisi antar tim. Latihan: gambar arsitektur hibrida 4 lapis untuk organisasi 100 karyawan.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada interoperabilitas antar alat kualitas data.</p>

  <h4>Keterkaitan</h4>
  <p>Menyempurnakan konsep titik pasang uji dari Bab 2D.</p>

  <h4>Kesalahan umum</h4>
  <p>Membiarkan tiga tim berbeda memasang tiga alat validasi berbeda pada tabel yang sama sehingga saling bertabrakan dan memboroskan kredit cloud.</p>

  <p><strong>Sumber:</strong> <a href="https://openlineage.io/docs/">OpenLineage Specification Docs</a>; <a href="https://www.conduktor.io/glossary/dbt-tests-and-data-quality-checks">dbt Tests and Data Quality Checks</a>; <a href="https://docs.soda.io/">Soda Data Quality Documentation</a>.</p>

  </details>

  <details>
  <summary><h3>D. Strategi Adopsi Bertahap (Roadmap 30-60-90 Hari)</h3></summary>

  <p><strong>Brief:</strong> Strategi Adopsi Bertahap (Roadmap 30-60-90 Hari) — Merencanakan penerapan program kualitas data secara pragmatis mulai dari tabel paling kritis hingga cakupan menyeluruh.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 15D: Merencanakan penerapan program kualitas data secara pragmatis mulai dari tabel paling kritis hingga cakupan menyeluruh.</p>

  <h4>Poin bahasan</h4>
  <p>Hari 1–30 (inventarisasi Tier-0/1, pasang freshness &amp; not_null/unique), Hari 31–60 (integrasi CI/CD &amp; alerting/runbook), Hari 61–90 (anomali, lineage, kontrak data).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Metrik keberhasilan 90 hari: 100% tabel Tier-0 terpantau otomatis, MTTD &lt; 1 jam, minimal 1 kontrak aktif bersama tim produser.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Mulai dari 5 tabel yang paling sering dikeluhkan pengguna bisnis agar tim langsung melihat nilai nyata dalam bulan pertama.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pendekatan bertahap menghindarkan proyek kualitas data dari kelumpuhan analisis karena mencoba membenahi ratusan tabel sekaligus. Latihan: sesuaikan roadmap 30-60-90 untuk ukuran tim Anda.</p>

  <h4>Batas Cakupan</h4>
  <p>Panduan implementasi praktis lintas industri.</p>

  <h4>Keterkaitan</h4>
  <p>Mempersiapkan penerapan khusus untuk ML dan regulasi pada Bab 16–17.</p>

  <h4>Kesalahan umum</h4>
  <p>Membekukan pengembangan fitur analitik baru selama berbulan-bulan demi membangun framework sempurna sebelum satu tes pun berjalan.</p>

  <p><strong>Sumber:</strong> <a href="https://www.getdbt.com/blog/getting-started-data-quality-management">dbt Data Quality Management</a>; <a href="https://docs.greatexpectations.io/docs/0.18/oss/guides/validation/validate_data_overview/">Great Expectations Validation Workflow</a>.</p>

  </details>

  <details>
  <summary><h3>E. Menghindari Over-Engineering pada Sistem Kualitas Data</h3></summary>

  <p><strong>Brief:</strong> Menghindari Over-Engineering pada Sistem Kualitas Data — Menjaga kesederhanaan, keterbacaan, dan daya tahan aturan uji agar tetap mudah diwariskan kepada anggota tim baru.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 15E: Menjaga kesederhanaan, keterbacaan, dan daya tahan aturan uji agar tetap mudah diwariskan kepada anggota tim baru.</p>

  <h4>Poin bahasan</h4>
  <p>Prinsip YAGNI (You Aren&#x27;t Gonna Need It), menjaga rasio sinyal-ke-kebisingan tinggi, pembersihan rutin tes usang, dan dokumentasi singkat di samping kode.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Aturan kebersihan suite: setiap kuartal audit dan hapus tes yang terus-menerus di-mute atau memeriksa kolom yang sudah tidak digunakan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Satu aturan SQL jernih yang dipahami seluruh tim jauh lebih berharga dibanding kerangka abstraksi berlapis yang hanya dipahami satu pembuatnya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Menyederhanakan 120 aturan rumit menjadi 45 pemeriksaan berprioritas tinggi meningkatkan kepercayaan tim terhadap setiap peringatan yang muncul. Latihan: identifikasi 3 tanda over-engineering pada contoh kode tes.</p>

  <h4>Batas Cakupan</h4>
  <p>Berfokus pada kesederhanaan operasional kualitas data.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup bab evaluasi ekosistem sebelum masuk ke studi kasus khusus ML dan industri.</p>

  <h4>Kesalahan umum</h4>
  <p>Menambahkan terlalu banyak lapisan orkestrasi kustom sehingga tim lebih sering memperbaiki alat pemantau daripada memperbaiki data.</p>

  <p><strong>Sumber:</strong> <a href="https://www.getdbt.com/blog/data-quality-testing">dbt Data Quality Testing</a>; <a href="https://docs.soda.io/">Soda Data Quality Documentation</a>.</p>

  </details>

</details>

<details>
<summary><h2>Bab 16: Kualitas Data untuk Pipeline Machine Learning</h2></summary>

<p><strong>Catatan:</strong> Menjamin keandalan fitur, label, dan distribusi input agar model machine learning tidak mengalami degradasi diam-diam di produksi.</p>

  <details>
  <summary><h3>A. Training-Serving Skew dan Validasi Konsistensi Fitur</h3></summary>

  <p><strong>Brief:</strong> Training-Serving Skew dan Validasi Konsistensi Fitur — Mendeteksi perbedaan perhitungan atau distribusi fitur antara lingkungan pelatihan historis dan layanan prediksi real-time.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 16A: Mendeteksi perbedaan perhitungan atau distribusi fitur antara lingkungan pelatihan historis dan layanan prediksi real-time.</p>

  <h4>Poin bahasan</h4>
  <p>Penyebab skew (logika transformasi ganda, perbedaan zona waktu, data leakage), pengujian paritas fitur batch vs streaming, dan feature store checks.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Paritas fitur: |f_offline(x) - f_online(x)| &lt;= epsilon (misal 1e-6 untuk numerik) pada sampel entitas identik.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Uji regresi 100 pengguna acak dengan membandingkan nilai fitur di tabel pelatihan dan API inferensi; setiap selisih &gt; 0,01% wajib menggagalkan rilis model.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Model rekomendasi e-commerce turun CTR 18% karena nilai fitur `rata_rata_belanja_30h` di produksi dihitung memakai jam UTC sedangkan saat training memakai WIB. Latihan: daftar 4 potensi skew pada model churn.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada aspek kualitas data input ML; arsitektur serving model dibahas pada buku MLOps.</p>

  <h4>Keterkaitan</h4>
  <p>Memanfaatkan deteksi drift PSI dari Bab 11D.</p>

  <h4>Kesalahan umum</h4>
  <p>Melakukan pra-pemrosesan fitur dengan skrip Python terpisah di produksi tanpa pengujian paritas terhadap pipeline pelatihan.</p>

  <p><strong>Sumber:</strong> <a href="https://www.conduktor.io/glossary/great-expectations-data-testing-framework">Great Expectations Testing Framework</a>; <a href="https://www.conduktor.io/glossary/dbt-tests-and-data-quality-checks">dbt Tests and Data Quality Checks</a>.</p>

  </details>

  <details>
  <summary><h3>B. Deteksi Data Leakage pada Dataset Pelatihan</h3></summary>

  <p><strong>Brief:</strong> Deteksi Data Leakage pada Dataset Pelatihan — Mencegah masuknya informasi masa depan atau variabel target ke dalam fitur pelatihan yang membuat akurasi evaluasi menipu.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 16B: Mencegah masuknya informasi masa depan atau variabel target ke dalam fitur pelatihan yang membuat akurasi evaluasi menipu.</p>

  <h4>Poin bahasan</h4>
  <p>Temporal leakage, target leakage, duplikasi entitas antara train/validation/test split, dan aturan validasi batas waktu (`feature_time &lt;= label_time`).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Invarian anti-leakage: `max(feature_event_timestamp) &lt;= prediction_cutoff_timestamp` untuk seluruh baris pelatihan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jalankan kueri SQL/GX untuk memastikan irisan `user_id` atau `transaction_id` antar split train dan test bernilai tepat 0 pada evaluasi berbasis entitas.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah model deteksi penipuan meraih AUC 0,99 saat eksperimen namun gagal di produksi karena kolom `alasan_blokir` ikut masuk sebagai fitur. Latihan: tulis 3 aturan uji otomatis untuk mencegah leakage.</p>

  <h4>Batas Cakupan</h4>
  <p>Membahas pengujian kualitas dataset ML sebelum pelatihan.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi aturan lintas kolom Bab 3D untuk kasus khusus ML.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan random split biasa pada data deret waktu (time-series) sehingga informasi masa depan bocor ke set pelatihan.</p>

  <p><strong>Sumber:</strong> <a href="https://www.conduktor.io/glossary/great-expectations-data-testing-framework">Great Expectations Testing Framework</a>; <a href="https://www.getdbt.com/blog/data-quality-testing">dbt Data Quality Testing</a>.</p>

  </details>

  <details>
  <summary><h3>C. Kualitas Label, Ketidakseimbangan Kelas, dan Missing Features</h3></summary>

  <p><strong>Brief:</strong> Kualitas Label, Ketidakseimbangan Kelas, dan Missing Features — Memantau keterlambatan label (label delay), rasio kelas target, serta dampaknya terhadap pembaruan model otomatis.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 16C: Memantau keterlambatan label (label delay), rasio kelas target, serta dampaknya terhadap pembaruan model otomatis.</p>

  <h4>Poin bahasan</h4>
  <p>Perubahan class balance (target drift), noisy labels, batas maksimum nilai NULL fitur sebelum fallback ke prediksi default, dan audit label manusia.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Rasio kelas: `pos_rate = count(y=1) / count(y)`. Beri peringatan jika `pos_rate` bergeser &gt; 25% dari baseline historis.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jika model deteksi spam biasanya memprediksi 4% pesan sebagai spam namun tiba-tiba rasio fitur kosong melonjak 30%, aktifkan fallback aman alih-alih memblokir pengguna.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pemantauan label mengungkap 12% label churn palsu akibat kegagalan webhook pencatatan perpanjangan langganan. Latihan: rancang checklist 5 pemeriksaan kualitas label sebelum retraining otomatis.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada validasi data label dan input fitur.</p>

  <h4>Keterkaitan</h4>
  <p>Menjaga kesehatan siklus umpan balik data ML di produksi.</p>

  <h4>Kesalahan umum</h4>
  <p>Menjalankan retraining model terjadwal secara membabi buta pada data yang sedang mengalami insiden kualitas hulu.</p>

  <p><strong>Sumber:</strong> <a href="https://www.conduktor.io/glossary/great-expectations-data-testing-framework">Great Expectations Testing Framework</a>; <a href="https://docs.soda.io/">Soda Data Quality Documentation</a>.</p>

  </details>

  <details>
  <summary><h3>D. Validasi Payload Inferensi Real-Time dan Fallback Aman</h3></summary>

  <p><strong>Brief:</strong> Validasi Payload Inferensi Real-Time dan Fallback Aman — Memeriksa kelengkapan, tipe, dan rentang nilai input sebelum masuk ke fungsi inferensi model tanpa menambah latensi berlebih.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 16D: Memeriksa kelengkapan, tipe, dan rentang nilai input sebelum masuk ke fungsi inferensi model tanpa menambah latensi berlebih.</p>

  <h4>Poin bahasan</h4>
  <p>Validasi skema ringan di edge API, clipping nilai ekstrem sesuai domain training, metrik tingkat penolakan input, dan pencatatan sampel anomali asinkron.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Target overhead validasi inferensi &lt; 2–5 ms per request; catat metrik `missing_feature_rate` dan `out_of_range_rate` ke monitoring.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan aturan clipping atau imputasi eksplisit tercatat: bila fitur `usia` bernilai negatif atau &gt; 120, tandai flag anomali dan arahkan ke jalur fallback aman.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Validasi input di gateway API mencegah exception pembagian nol yang sempat mematikan layanan estimasi waktu pengiriman saat aplikasi klien lama mengirim null. Latihan: susun kebijakan fallback untuk 3 fitur utama.</p>

  <h4>Batas Cakupan</h4>
  <p>Berfokus pada pengamanan kualitas data saat inferensi real-time.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi strategi validasi streaming pada Bab 4B.</p>

  <h4>Kesalahan umum</h4>
  <p>Membiarkan nilai NaN atau kategori baru tak dikenal langsung masuk ke model linear/neural hingga menghasilkan prediksi tak masuk akal.</p>

  <p><strong>Sumber:</strong> <a href="https://www.conduktor.io/glossary/great-expectations-data-testing-framework">Great Expectations Testing Framework</a>; <a href="https://www.conduktor.io/glossary/dbt-tests-and-data-quality-checks">dbt Tests and Data Quality Checks</a>.</p>

  </details>

  <details>
  <summary><h3>E. Reprodusibilitas Dataset dan Versioning untuk Audit ML</h3></summary>

  <p><strong>Brief:</strong> Reprodusibilitas Dataset dan Versioning untuk Audit ML — Mengaitkan setiap model produksi dengan versi dataset, snapshot fitur, dan hasil laporan validasi kualitas yang tepat.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 16E: Mengaitkan setiap model produksi dengan versi dataset, snapshot fitur, dan hasil laporan validasi kualitas yang tepat.</p>

  <h4>Poin bahasan</h4>
  <p>Penguncian snapshot tabel (time travel), metadata hash dataset, pelacakan garis keturunan fitur ke model, dan penyimpanan laporan validasi bersama registry model.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Identitas artefak ML: `(model_version, dataset_snapshot_id, validation_suite_sha, validation_passed: true)`.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Sebelum mempromosikan model baru ke produksi, wajibkan lampiran hasil `checkpoint_result.success == true` pada metadata rilis model.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Saat regulator meminta penjelasan keputusan kredit enam bulan lalu, tim ML langsung merekonstruksi data input persis seperti saat pelatihan berlangsung. Latihan: rancang metadata audit untuk satu rilis model.</p>

  <h4>Batas Cakupan</h4>
  <p>Membahas integrasi kualitas data dalam tata kelola audit ML.</p>

  <h4>Keterkaitan</h4>
  <p>Memanfaatkan penyimpanan riwayat validasi Bab 4E dan konsep snapshot lakehouse.</p>

  <h4>Kesalahan umum</h4>
  <p>Menimpa tabel fitur pelatihan secara destruktif sehingga eksperimen model bulan lalu tidak pernah dapat diulang.</p>

  <p><strong>Sumber:</strong> <a href="https://openlineage.io/docs/">OpenLineage Specification Docs</a>; <a href="https://docs.greatexpectations.io/docs/0.18/oss/guides/validation/validate_data_overview/">Great Expectations Validation Workflow</a>.</p>

  </details>

</details>

<details>
<summary><h2>Bab 17: Studi Kasus Penerapan Kualitas Data di Industri</h2></summary>

<p><strong>Catatan:</strong> Menelaah penerapan nyata pengujian dan pemantauan data pada sektor keuangan, e-commerce, kesehatan, dan telekomunikasi.</p>

  <details>
  <summary><h3>A. Sektor Keuangan &amp; Fintech: Rekonsiliasi Ledger dan KYC</h3></summary>

  <p><strong>Brief:</strong> Sektor Keuangan &amp; Fintech: Rekonsiliasi Ledger dan KYC — Memastikan akurasi mutlak pada catatan saldo ganda (double-entry ledger), kepatuhan pelaporan regulator, dan validasi identitas nasabah.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 17A: Memastikan akurasi mutlak pada catatan saldo ganda (double-entry ledger), kepatuhan pelaporan regulator, dan validasi identitas nasabah.</p>

  <h4>Poin bahasan</h4>
  <p>Invarian debit = kredit, deteksi duplikasi transaksi pembayaran, validasi format NIK/NPWP/email KYC, serta bukti audit harian.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Aturan ledger wajib: `SUM(debit_amount) - SUM(credit_amount) == 0` untuk setiap `journal_id` dan setiap akhir hari kerja.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jika selisih ledger &gt; Rp0, hentikan penutupan buku otomatis, isolasi `journal_id` bermasalah, dan kirim eskalasi SEV-1 ke tim rekonsiliasi keuangan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Bank digital menghilangkan selisih rekonsiliasi harian antar gateway pembayaran dengan memasang uji SodaCL dan dbt singular test sebelum laporan regulator terbit. Latihan: susun 6 aturan kualitas utama untuk tabel transfer dana.</p>

  <h4>Batas Cakupan</h4>
  <p>Contoh skenario industri fungsional; regulasi spesifik per negara wajib dirujuk ke ketentuan otoritas keuangan setempat.</p>

  <h4>Keterkaitan</h4>
  <p>Menerapkan konsep akurasi (Bab 1C), rekonsiliasi (Bab 8C), dan SLA ketat (Bab 14B).</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan ambang toleransi pembulatan longgar pada transaksi keuangan bernilai besar tanpa melacak selisih sen/rupiah.</p>

  <p><strong>Sumber:</strong> <a href="https://docs.soda.io/">Soda Data Quality Documentation</a>; <a href="https://www.getdbt.com/blog/data-quality-testing">dbt Data Quality Testing</a>.</p>

  </details>

  <details>
  <summary><h3>B. E-Commerce &amp; Ritel: Inventori, Harga, dan Analitik Funnel</h3></summary>

  <p><strong>Brief:</strong> E-Commerce &amp; Ritel: Inventori, Harga, dan Analitik Funnel — Melindungi pengalaman belanja pelanggan dan ketepatan laporan GMV dari kesalahan sinkronisasi katalog, stok negatif, dan bot klik.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 17B: Melindungi pengalaman belanja pelanggan dan ketepatan laporan GMV dari kesalahan sinkronisasi katalog, stok negatif, dan bot klik.</p>

  <h4>Poin bahasan</h4>
  <p>Validasi stok &gt;= 0, konsistensi harga lintas mata uang, deteksi lonjakan trafik bot pada log klik, serta freshness laporan penjualan flash sale.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Konsistensi funnel: `count(purchase) &lt;= count(add_to_cart) &lt;= count(view_item)` pada sesi valid yang sama.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pantau rasio konversi tiap 15 menit saat promosi besar; penurunan konversi tajam tanpa penurunan trafik sering menandakan error pencatatan event checkout.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Ritel omnichannel mencegah penjualan berlebih (overselling) dengan menambahkan alert freshness 5 menit pada pipeline sinkronisasi stok gudang. Latihan: rancang 5 pemeriksaan kualitas untuk tabel pesanan ritel.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada kualitas data operasional dan analitik ritel.</p>

  <h4>Keterkaitan</h4>
  <p>Menggabungkan pemantauan musiman (Bab 11C) dengan pola circuit breaker (Bab 4C).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengabaikan pemfilteran trafik bot dari log klik sehingga metrik konversi dan rekomendasi produk terdistorsi.</p>

  <p><strong>Sumber:</strong> <a href="https://www.getdbt.com/blog/data-quality-testing">dbt Data Quality Testing</a>; <a href="https://docs.greatexpectations.io/docs/0.18/oss/guides/validation/validate_data_overview/">Great Expectations Validation Workflow</a>.</p>

  </details>

  <details>
  <summary><h3>C. Kesehatan &amp; Riset Klinis: Integritas Rekam Medis dan Privasi</h3></summary>

  <p><strong>Brief:</strong> Kesehatan &amp; Riset Klinis: Integritas Rekam Medis dan Privasi — Menjaga keutuhan data pasien, validasi satuan pengukuran klinis, serta pengamanan kolom sensitif dalam laporan validasi.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 17C: Menjaga keutuhan data pasien, validasi satuan pengukuran klinis, serta pengamanan kolom sensitif dalam laporan validasi.</p>

  <h4>Poin bahasan</h4>
  <p>Validasi rentang fisiologis wajar, konsistensi kode diagnosis standar (ICD-10), masking PII/PHI pada Data Docs dan tabel `store_failures`, serta audit akses.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Gunakan mode `result_format=&#x27;BOOLEAN_ONLY&#x27;` atau masking hash untuk kolom identitas pasien pada setiap log pengujian.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa bahwa tanggal pulang rawat inap tidak mendahului tanggal masuk, serta berat/tinggi badan berada dalam rentang biologis wajar untuk usia pasien.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Rumah sakit meningkatkan keandalan riset klinis setelah menertibkan pencampuran satuan suhu Celsius/Fahrenheit dan mg/dL vs mmol/L melalui validasi otomatis. Latihan: tentukan aturan pengamanan privasi untuk log validasi data medis.</p>

  <h4>Batas Cakupan</h4>
  <p>Berfokus pada kualitas data teknis; keputusan medis klinis dan kepatuhan hukum penuh berada di luar lingkup buku ini.</p>

  <h4>Keterkaitan</h4>
  <p>Menyoroti kehati-hatian penyimpanan log hasil uji dari Bab 6A dan 7C.</p>

  <h4>Kesalahan umum</h4>
  <p>Mencetak nama lengkap dan hasil tes pasien secara mentah ke pesan Slack atau log CI saat uji format gagal.</p>

  <p><strong>Sumber:</strong> <a href="https://docs.greatexpectations.io/docs/0.18/oss/guides/validation/validate_data_overview/">Great Expectations Validation Workflow</a>; <a href="https://www.getdbt.com/blog/getting-started-data-quality-management">dbt Data Quality Management</a>.</p>

  </details>

  <details>
  <summary><h3>D. Telekomunikasi &amp; IoT: Volume Masif dan Sensor Rusak</h3></summary>

  <p><strong>Brief:</strong> Telekomunikasi &amp; IoT: Volume Masif dan Sensor Rusak — Mengelola kualitas data miliaran rekaman per hari dari menara jaringan atau perangkat sensor dengan gangguan koneksi lapangan.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 17D: Mengelola kualitas data miliaran rekaman per hari dari menara jaringan atau perangkat sensor dengan gangguan koneksi lapangan.</p>

  <h4>Poin bahasan</h4>
  <p>Validasi streaming sampling (5%), deteksi sensor beku (stuck-at-constant value), penanganan data terlambat, dan kontrol biaya scan partisi.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Deteksi sensor beku: `stddev(value_over_last_24_hours) == 0` dan `count &gt; 0` menandakan sensor terus mengirim angka identik akibat gangguan perangkat.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gabungkan validasi skema 100% di ingestion dengan pemantauan agregat per perangkat per jam agar biaya komputasi tetap proporsional.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Operator jaringan mendeteksi 180 sensor suhu ruang server macet karena uji varians nol berjalan otomatis tiap jam. Latihan: pilih strategi sampling dan windowing untuk 10 juta event IoT/menit.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada penanganan kualitas data volume tinggi di industri IoT/telko.</p>

  <h4>Keterkaitan</h4>
  <p>Menerapkan teknik streaming (Bab 4B) dan sampling cerdas (Bab 3E).</p>

  <h4>Kesalahan umum</h4>
  <p>Hanya memantau apakah sensor aktif mengirim pesan tanpa memeriksa apakah nilai yang dikirim selalu statis atau tidak masuk akal.</p>

  <p><strong>Sumber:</strong> <a href="https://www.conduktor.io/glossary/great-expectations-data-testing-framework">Great Expectations Testing Framework</a>; <a href="https://openlineage.io/docs/">OpenLineage Specification Docs</a>.</p>

  </details>

  <details>
  <summary><h3>E. Ringkasan Pelajaran Lintas Industri dan Pola Sukses Bersama</h3></summary>

  <p><strong>Brief:</strong> Ringkasan Pelajaran Lintas Industri dan Pola Sukses Bersama — Menarik prinsip universal yang konsisten muncul pada seluruh implementasi kualitas data yang berhasil.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 17E: Menarik prinsip universal yang konsisten muncul pada seluruh implementasi kualitas data yang berhasil.</p>

  <h4>Poin bahasan</h4>
  <p>Mulai dari dampak bisnis tertinggi, integrasi shift-left dengan produser, visibilitas lineage, komunikasi insiden manusiawi, dan kesederhanaan aturan.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Tiga metrik universal: cakupan tabel Tier-0/1, MTTD/MTTR insiden, dan rasio deteksi internal vs keluhan pengguna.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Susun evaluasi setengah halaman per domain yang menyandingkan 3 masalah kualitas paling sering terjadi dengan 3 pengaman otomatis yang telah terpasang.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Organisasi di berbagai industri menunjukkan pola serupa: investasi kecil pada deteksi dini selalu jauh lebih murah daripada pemadaman darurat di akhir bulan. Latihan: rangkum 3 prinsip prioritas untuk organisasi Anda.</p>

  <h4>Batas Cakupan</h4>
  <p>Sintesis studi kasus sebelum masuk ke proyek akhir terpadu di Bab 18.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan seluruh teori dan praktik Bab 1–17.</p>

  <h4>Kesalahan umum</h4>
  <p>Meniru mentah-mentah arsitektur kompleks perusahaan raksasa tanpa menyesuaikannya dengan skala tim dan kebutuhan bisnis sendiri.</p>

  <p><strong>Sumber:</strong> <a href="https://www.getdbt.com/blog/getting-started-data-quality-management">dbt Data Quality Management</a>; <a href="https://www.conduktor.io/glossary/great-expectations-data-testing-framework">Great Expectations Testing Framework</a>.</p>

  </details>

</details>

<details>
<summary><h2>Bab 18: Proyek Akhir Terpadu — Membangun Pipeline Kualitas Data End-to-End</h2></summary>

<p><strong>Catatan:</strong> Merangkai seluruh komponen dari profiling, penulisan aturan, integrasi CI/CD, pemantauan anomali, lineage, hingga runbook menjadi satu sistem produksi utuh.</p>

  <details>
  <summary><h3>A. Spesifikasi Kasus Proyek dan Pemetaan Tier Tabel</h3></summary>

  <p><strong>Brief:</strong> Spesifikasi Kasus Proyek dan Pemetaan Tier Tabel — Merumuskan skenario pipeline e-commerce mini (raw -&gt; staging -&gt; mart) lengkap dengan target SLA dan matriks prioritas.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 18A: Merumuskan skenario pipeline e-commerce mini (raw -&gt; staging -&gt; mart) lengkap dengan target SLA dan matriks prioritas.</p>

  <h4>Poin bahasan</h4>
  <p>Skema tabel `raw_orders`, `raw_customers`, `stg_orders`, `dim_customers`, dan `fct_daily_sales`; definisi pemilik dan target freshness.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Target proyek: Tier-1 `fct_daily_sales` memiliki SLA freshness &lt;= 30 menit, kelengkapan PK 100%, akurasi rekonsiliasi selisih &lt;= 0,01%.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Susun tabel spesifikasi mencakup: nama tabel, tier, kolom kunci, frekuensi muat, aturan kualitas wajib, serta kontak pemilik data.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dataset simulasi berisi 5 cacat sengaja (duplikat order_id, NULL email, harga negatif, status typo, keterlambatan 4 jam) untuk menguji ketangguhan sistem. Latihan: siapkan spesifikasi 1 halaman proyek Anda.</p>

  <h4>Batas Cakupan</h4>
  <p>Proyek terpadu berskala produksi ringan yang dapat dijalankan di laptop atau sandbox cloud.</p>

  <h4>Keterkaitan</h4>
  <p>Mewujudkan teori prioritisasi Bab 2E dan SLA Bab 14B.</p>

  <h4>Kesalahan umum</h4>
  <p>Langsung menulis skrip tes tanpa mendokumentasikan skema target, pemilik, dan kriteria lulus yang jelas.</p>

  <p><strong>Sumber:</strong> <a href="https://www.getdbt.com/blog/getting-started-data-quality-management">dbt Data Quality Management</a>; <a href="https://docs.greatexpectations.io/docs/0.18/oss/guides/validation/validate_data_overview/">Great Expectations Validation Workflow</a>.</p>

  </details>

  <details>
  <summary><h3>B. Tahap 1: Data Profiling dan Penyusunan Suite Validasi</h3></summary>

  <p><strong>Brief:</strong> Tahap 1: Data Profiling dan Penyusunan Suite Validasi — Menjalankan profiling awal pada data mentah lalu menulis kombinasi aturan dbt tests, Great Expectations, atau SodaCL.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 18B: Menjalankan profiling awal pada data mentah lalu menulis kombinasi aturan dbt tests, Great Expectations, atau SodaCL.</p>

  <h4>Poin bahasan</h4>
  <p>Eksplorasi distribusi numerik/kategorikal, penulisan generic tests, 2 singular tests rekonsiliasi, 1 unit test SQL mock, dan aturan format email/nominal.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Cakupan minimal proyek: &gt;= 15 pemeriksaan aktif di seluruh lapisan staging hingga mart dengan pemisahan severity `warn` vs `error`.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pastikan kelima cacat sengaja pada dataset simulasi tertangkap tepat oleh aturan yang dirancang tanpa menghasilkan alarm palsu pada data bersih.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Laporan profiling awal mengungkap 2,3% nilai sentinel `&#x27;unknown&#x27;` pada kolom kota sebelum aturan `accepted_values` dikunci. Latihan: jalankan suite lengkap dan catat rasio keberhasilan tiap aturan.</p>

  <h4>Batas Cakupan</h4>
  <p>Berfokus pada tahap implementasi aturan kualitas proyek akhir.</p>

  <h4>Keterkaitan</h4>
  <p>Mengintegrasikan praktik langsung Bab 3, Bab 5, Bab 7, dan Bab 8.</p>

  <h4>Kesalahan umum</h4>
  <p>Melewatkan tahap profiling sehingga ambang validasi tidak sesuai dengan karakteristik data sampel sebenarnya.</p>

  <p><strong>Sumber:</strong> <a href="https://docs.greatexpectations.io/docs/0.18/oss/guides/validation/validate_data_overview/">Great Expectations Validation Workflow</a>; <a href="https://www.conduktor.io/glossary/dbt-tests-and-data-quality-checks">dbt Tests and Data Quality Checks</a>; <a href="https://docs.soda.io/">Soda Data Quality Documentation</a>.</p>

  </details>

  <details>
  <summary><h3>C. Tahap 2: Integrasi Quality Gate CI/CD dan Pola WAP</h3></summary>

  <p><strong>Brief:</strong> Tahap 2: Integrasi Quality Gate CI/CD dan Pola WAP — Menghubungkan seluruh rangkaian uji ke alur Pull Request CI dan orkestrasi pipeline harian dengan mekanisme quarantine.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 18C: Menghubungkan seluruh rangkaian uji ke alur Pull Request CI dan orkestrasi pipeline harian dengan mekanisme quarantine.</p>

  <h4>Poin bahasan</h4>
  <p>Workflow CI pada PR (sintaks, unit test, slim test), DAG terjadwal dengan circuit breaker, serta pemisahan baris gagal ke tabel `quarantine_orders`.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Verifikasi gate: sengaja masukkan 1 bug duplikasi join pada cabang uji dan pastikan job CI otomatis gagal dengan pesan error yang jelas.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Konfigurasi langkah WAP: bangun `fct_daily_sales_stage`, jalankan suite validasi penuh, baru publikasikan ke `fct_daily_sales` bila seluruh check `error` lulus.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Uji simulasi membuktikan pengguna BI tetap melihat snapshot bersih kemarin ketika batch cacat dikirim ke pipeline hari ini. Latihan: dokumentasikan screenshot/log kegagalan CI dan pemulihan.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada integrasi otomatis proyek akhir.</p>

  <h4>Keterkaitan</h4>
  <p>Menggabungkan Bab 4C, Bab 9A, dan Bab 9C.</p>

  <h4>Kesalahan umum</h4>
  <p>Membiarkan pipeline tetap mempublikasikan tabel produksi meskipun validasi tahap audit berstatus gagal.</p>

  <p><strong>Sumber:</strong> <a href="https://www.conduktor.io/glossary/dbt-tests-and-data-quality-checks">dbt Tests and Data Quality Checks</a>; <a href="https://docs.greatexpectations.io/docs/0.18/oss/guides/validation/validate_data_overview/">Great Expectations Validation Workflow</a>.</p>

  </details>

  <details>
  <summary><h3>D. Tahap 3: Monitoring Freshness, Anomali, dan Lineage</h3></summary>

  <p><strong>Brief:</strong> Tahap 3: Monitoring Freshness, Anomali, dan Lineage — Menambahkan pemantauan volume/freshness otomatis, satu detektor anomali berbasis Z-score/IQR, serta pelacakan lineage OpenLineage.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 18D: Menambahkan pemantauan volume/freshness otomatis, satu detektor anomali berbasis Z-score/IQR, serta pelacakan lineage OpenLineage.</p>

  <h4>Poin bahasan</h4>
  <p>Jadwal cek freshness per jam, skrip pembanding volume terhadap baseline 7 hari, emisi event lineage dasar, dan deduplikasi pesan notifikasi.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Hasil monitoring: dasbor sederhana menampilkan status terkini tabel, nilai lag terakhir, dan riwayat 7 hari pass rate suite uji.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Simulasikan penurunan volume 60% pada satu batch harian; verifikasi sistem membunyikan alert beserta informasi node hulu paling mungkin terdampak.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Kombinasi pengujian deterministik + detektor anomali + lineage menutup celah kegagalan baik yang diketahui maupun tak terduga. Latihan: uji skenario keterlambatan data 2 jam.</p>

  <h4>Batas Cakupan</h4>
  <p>Menutup komponen teknis operasional proyek akhir.</p>

  <h4>Keterkaitan</h4>
  <p>Mengoperasionalkan Bab 10, Bab 11, dan Bab 12 secara terpadu.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengaktifkan monitoring tanpa menguji simulasi alert sehingga format pesan dan kanal tujuan baru ketahuan salah saat insiden nyata.</p>

  <p><strong>Sumber:</strong> <a href="https://openlineage.io/docs/">OpenLineage Specification Docs</a>; <a href="https://www.getdbt.com/blog/getting-started-data-quality-management">dbt Data Quality Management</a>.</p>

  </details>

  <details>
  <summary><h3>E. Tahap 4: Penulisan Kontrak Data, Runbook, dan Presentasi Akhir</h3></summary>

  <p><strong>Brief:</strong> Tahap 4: Penulisan Kontrak Data, Runbook, dan Presentasi Akhir — Melengkapi proyek teknis dengan kontrak data YAML, satu runbook pemulihan insiden, dan ringkasan metrik nilai bisnis.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 18E: Melengkapi proyek teknis dengan kontrak data YAML, satu runbook pemulihan insiden, dan ringkasan metrik nilai bisnis.</p>

  <h4>Poin bahasan</h4>
  <p>Berkas `contract_orders.yml` berversi SemVer, runbook 1 halaman dengan kueri diagnostik, ringkasan hasil postmortem simulasi, dan checklist serah terima.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Checklist selesai proyek: 1) Profiling terdokumentasi, 2) Suite uji 100% lulus di data bersih, 3) CI &amp; WAP aktif, 4) Alert &amp; lineage teruji, 5) Kontrak &amp; runbook tersedia.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Susun ringkasan eksekutif setengah halaman yang menunjukkan berapa jenis cacat data yang kini terblokir otomatis beserta estimasi penghematan jam kerja.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Serah terima proyek lengkap memudahkan tim lain mengadopsi arsitektur kualitas data yang sama untuk domain berikutnya. Latihan: lakukan simulasi tabletop insiden 20 menit menggunakan runbook Anda.</p>

  <h4>Batas Cakupan</h4>
  <p>Penutup seluruh buku *Data Quality: Testing dan Monitoring*. Pengujian perangkat lunak aplikasi dibahas terpisah pada Buku 24–29.</p>

  <h4>Keterkaitan</h4>
  <p>Menyatukan Bab 1–17 menjadi portofolio dan acuan implementasi nyata.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengakhiri proyek tepat setelah skrip berjalan tanpa menyusun kontrak data dan panduan pemulihan operasional bagi tim.</p>

  <p><strong>Sumber:</strong> <a href="https://www.getdbt.com/blog/getting-started-data-quality-management">dbt Data Quality Management</a>; <a href="https://docs.soda.io/">Soda Data Quality Documentation</a>; <a href="https://openlineage.io/docs/">OpenLineage Specification Docs</a>.</p>

  </details>

</details>
