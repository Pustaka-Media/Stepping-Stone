<h1>Data Lake: Hadoop dan Delta Lake</h1>

<p><strong>Identitas Blueprint:</strong> Bidang <code>08. ILMU KOMPUTER</code> &rsaquo; Cabang <code>02. Basis Data dan Sains Data</code> &rsaquo; Rumpun <code>Rekayasa Data dan Pipeline</code> &rsaquo; <code>Blueprint Buku 16.md</code>.</p>
<p><strong>Batas Cakupan:</strong> Data lake (Hadoop: HDFS, MapReduce; Hive; Delta Lake: ACID di lakehouse; Iceberg; Hudi; medallion architecture); aplikasi (big data, ML pipeline); aplikasi di industri. TIDAK membahas warehouse detail (dibahas di Buku 15)</p>
<p><strong>Target Pembaca &amp; Prasyarat:</strong> Insinyur data, arsitek big data, praktisi MLOps, serta mahasiswa tingkat akhir ilmu komputer yang memahami dasar SQL, pemrograman Python, dan konsep sistem terdistribusi.</p>

<h2>Daftar Bab Buku 16</h2>

<details>
<summary><h2>Bab 1: Fondasi dan Evolusi Data Lake ke Lakehouse</h2></summary>

<p><strong>Catatan:</strong> Memetakan posisi data lake dalam ekosistem analitik skala besar, tantangan data swamp, dan kelahiran arsitektur lakehouse modern.</p>

  <details>
  <summary><h3>A. Karakteristik Data Lake: Schema-on-Read dan Multi-Format</h3></summary>

  <p><strong>Brief:</strong> Karakteristik Data Lake: Schema-on-Read dan Multi-Format — Memahami perbedaan mendasar paradigma penyimpanan mentah fleksibel dibanding tabel relasional kaku.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 1A: Memahami perbedaan mendasar paradigma penyimpanan mentah fleksibel dibanding tabel relasional kaku.</p>

  <h4>Poin bahasan</h4>
  <p>Penyimpanan data terstruktur, semi-terstruktur, dan tidak terstruktur; schema-on-read; biaya penyimpanan objek rendah; dan beban tata kelola metadata.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Data lake, schema-on-read, object storage, raw landing zone, format terbuka.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung penghematan biaya awal: simpan 100 TB log mentah terkompresi di penyimpanan objek; tunda transformasi skema hanya untuk dataset yang terbukti dipakai analitik.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Perusahaan media menyimpan video pendek, log klik JSON, dan CSV mitra dalam satu data lake untuk keperluan analitik dan ML. Latihan: klasifikasikan 6 sumber data berdasarkan cocok tidaknya masuk ke zona mentah.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada konsep data lake dan lakehouse; pembahasan detail desain internal data warehouse SQL berada di Buku 15.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi landasan sebelum mendalami HDFS (Bab 2–3) serta format tabel terbuka (Bab 7–11).</p>

  <h4>Kesalahan umum</h4>
  <p>Membuang seluruh berkas sumber tanpa katalog, pemilik, atau konvensi folder sehingga data lake berubah menjadi data swamp.</p>

  <p><strong>Sumber:</strong> <a href="https://hadoop.apache.org/docs/current/hadoop-project-dist/hadoop-hdfs/HdfsDesign.html">Apache Hadoop HDFS Architecture</a>; <a href="https://docs.delta.io/">Delta Lake Docs</a>; <a href="https://iceberg.apache.org/docs/latest/">Apache Iceberg Docs</a>.</p>

  </details>

  <details>
  <summary><h3>B. Anatomi Kegagalan Data Lake Klasik (Data Swamp)</h3></summary>

  <p><strong>Brief:</strong> Anatomi Kegagalan Data Lake Klasik (Data Swamp) — Mengidentifikasi gejala degradasi kualitas, performa, dan tata kelola yang membuat data lake gagal memberi nilai bisnis.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 1B: Mengidentifikasi gejala degradasi kualitas, performa, dan tata kelola yang membuat data lake gagal memberi nilai bisnis.</p>

  <h4>Poin bahasan</h4>
  <p>Ketidakadaan transaksi ACID, pembacaan parsial saat job gagal, ledakan small files, duplikasi tanpa kendali, serta ketiadaan lineage dan kontrol akses.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Data swamp, partial write, small files problem, schema drift tak terkendali.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tetapkan tiga ambang kesehatan dasar lake: rata-rata ukuran berkas $\ge 128$ MB, persentase tabel memiliki pemilik $= 100\%$, dan tingkat kegagalan baca korup $= 0\%$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah job Spark terhenti di tengah penulisan direktori tanggal; tanpa transaction log, pembaca downstream tetap membaca separuh data dan menghasilkan laporan salah. Latihan: diagnosis 4 gejala data swamp.</p>

  <h4>Batas Cakupan</h4>
  <p>Membahas masalah operasional data lake batch dan objek terbuka.</p>

  <h4>Keterkaitan</h4>
  <p>Memotivasi hadirnya Delta Lake (Bab 7–8), Apache Iceberg (Bab 9), dan Apache Hudi (Bab 10).</p>

  <h4>Kesalahan umum</h4>
  <p>Menyalahkan alat komputasi atas kueri lambat padahal penyebab sebenarnya adalah jutaan berkas JSON berukuran beberapa kilobita.</p>

  <p><strong>Sumber:</strong> <a href="https://hadoop.apache.org/docs/current/hadoop-project-dist/hadoop-hdfs/HdfsDesign.html">Apache Hadoop HDFS Architecture</a>; <a href="https://docs.delta.io/">Delta Lake Docs</a>; <a href="https://iceberg.apache.org/docs/latest/">Apache Iceberg Docs</a>.</p>

  </details>

  <details>
  <summary><h3>C. Konvergensi Lakehouse: Menyatukan Fleksibilitas Lake dan Keandalan ACID</h3></summary>

  <p><strong>Brief:</strong> Konvergensi Lakehouse: Menyatukan Fleksibilitas Lake dan Keandalan ACID — Menjelaskan bagaimana lapisan metadata transaksional di atas object storage menggabungkan penyimpanan murah dengan jaminan SQL.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 1C: Menjelaskan bagaimana lapisan metadata transaksional di atas object storage menggabungkan penyimpanan murah dengan jaminan SQL.</p>

  <h4>Poin bahasan</h4>
  <p>Transaksi ACID di atas berkas Parquet terbuka, dukungan batch dan streaming seragam, dukungan langsung beban kerja BI dan ML, serta penghapusan duplikasi salinan data.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Lakehouse architecture, open table format, ACID transaction log, unified batch-streaming.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Perbandingan tumpukan: arsitektur dua lapis (lake + gudang terpisah) membutuhkan salinan ETL ganda dan rawan selisih; lakehouse menyimpan satu salinan terbuka dengan banyak mesin kueri.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Tim data menggunakan satu tabel Delta/Iceberg yang sama untuk dibaca pipeline ML berbasis Python sekaligus kueri SQL analitik harian. Latihan: petakan pengurangan salinan data pada arsitektur lakehouse.</p>

  <h4>Batas Cakupan</h4>
  <p>Berfokus pada lapisan lakehouse terbuka; tidak merinci optimasi internal Snowflake atau BigQuery (Buku 15).</p>

  <h4>Keterkaitan</h4>
  <p>Berlanjut ke perbandingan teknis tiga format tabel terbuka utama di Bab 11.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira cukup mengganti nama folder penyimpanan menjadi 'lakehouse' tanpa menambahkan format tabel transaksional dan tata kelola katalog.</p>

  <p><strong>Sumber:</strong> <a href="https://hadoop.apache.org/docs/current/hadoop-project-dist/hadoop-hdfs/HdfsDesign.html">Apache Hadoop HDFS Architecture</a>; <a href="https://docs.delta.io/">Delta Lake Docs</a>; <a href="https://iceberg.apache.org/docs/latest/">Apache Iceberg Docs</a>.</p>

  </details>

  <details>
  <summary><h3>D. Peran Penyimpanan Objek Awan vs HDFS Tradisional</h3></summary>

  <p><strong>Brief:</strong> Peran Penyimpanan Objek Awan vs HDFS Tradisional — Membandingkan trade-off operasional antara klaster disk terikat lokal (HDFS) dengan layanan penyimpanan objek awan terkelola.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 1D: Membandingkan trade-off operasional antara klaster disk terikat lokal (HDFS) dengan layanan penyimpanan objek awan terkelola.</p>

  <h4>Poin bahasan</h4>
  <p>Pemisahan komputasi dari penyimpanan, konsistensi eventual ke strong consistency, ketiadaan operasi rename atomik murah di object storage, serta model biaya.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>HDFS vs object storage (S3/GCS/ADLS), strong consistency, atomic rename overhead.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pada object storage, operasi `rename` direktori sebenarnya menyalin seluruh objek lalu menghapus aslinya ($O(N)$), sehingga commit berbasis metadata log jauh lebih efisien daripada rename folder.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Migrasi 300 TB data historis dari klaster HDFS lokal ke penyimpanan objek awan memungkinkan tim mematikan klaster komputasi di luar jam pemrosesan batch. Latihan: bandingkan 5 aspek operasional HDFS dan object storage.</p>

  <h4>Batas Cakupan</h4>
  <p>Membahas arsitektur penyimpanan data lake tanpa menyinggung detail internal gudang data tertutup.</p>

  <h4>Keterkaitan</h4>
  <p>Mendalami HDFS secara khusus pada Bab 2 dan tata letak lakehouse modern pada Bab 7–11.</p>

  <h4>Kesalahan umum</h4>
  <p>Menjalankan skema commit berbasis rename folder Hadoop lama langsung di atas object storage sehingga job lambat dan rentan inkonsistensi.</p>

  <p><strong>Sumber:</strong> <a href="https://hadoop.apache.org/docs/current/hadoop-project-dist/hadoop-hdfs/HdfsDesign.html">Apache Hadoop HDFS Architecture</a>; <a href="https://docs.delta.io/">Delta Lake Docs</a>; <a href="https://iceberg.apache.org/docs/latest/">Apache Iceberg Docs</a>.</p>

  </details>

  <details>
  <summary><h3>E. Peta Ekosistem Mesin Kueri: Batch, SQL Interaktif, dan ML</h3></summary>

  <p><strong>Brief:</strong> Peta Ekosistem Mesin Kueri: Batch, SQL Interaktif, dan ML — Memilih kombinasi mesin pemrosesan yang tepat di atas satu lapisan penyimpanan data lake terbuka.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 1E: Memilih kombinasi mesin pemrosesan yang tepat di atas satu lapisan penyimpanan data lake terbuka.</p>

  <h4>Poin bahasan</h4>
  <p>Batch terdistribusi (MapReduce historis, Spark), SQL interaktif terdistribusi (Trino/Presto, Hive), serta akses pustaka sains data Python (Arrow/PyIceberg/delta-rs).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Multi-engine interoperability, compute decoupling, Arrow/Parquet ecosystem.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prinsip arsitektur terbuka: setiap mesin harus membaca dan menulis spesifikasi format tabel yang sama agar tidak terjadi penguncian vendor tunggal (vendor lock-in).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Tim analitik menjalankan Trino untuk eksplorasi SQL cepat sementara tim rekayasa data memakai Spark untuk pemuatan batch malam pada tabel terbuka yang sama. Latihan: susun matriks kecocokan mesin untuk 4 beban kerja.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada interoperabilitas di ekosistem data lake terbuka.</p>

  <h4>Keterkaitan</h4>
  <p>Memberi gambaran menyeluruh bagi seluruh rangkaian bab teknis di buku ini.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyimpan data dalam format biner proprietari satu mesin sehingga alat analitik dan pelatihan ML lain tidak dapat membacanya langsung.</p>

  <p><strong>Sumber:</strong> <a href="https://hadoop.apache.org/docs/current/hadoop-project-dist/hadoop-hdfs/HdfsDesign.html">Apache Hadoop HDFS Architecture</a>; <a href="https://docs.delta.io/">Delta Lake Docs</a>; <a href="https://iceberg.apache.org/docs/latest/">Apache Iceberg Docs</a>.</p>

  </details>

</details>

<details>
<summary><h2>Bab 2: Arsitektur Hadoop Distributed File System (HDFS)</h2></summary>

<p><strong>Catatan:</strong> Membedah prinsip desain HDFS sebagai fondasi penyimpanan terdistribusi skala besar: asumsi kegagalan perangkat keras, NameNode, DataNode, dan replikasi blok.</p>

  <details>
  <summary><h3>A. Filosofi Desain HDFS: Toleransi Kegagalan dan Data Locality</h3></summary>

  <p><strong>Brief:</strong> Filosofi Desain HDFS: Toleransi Kegagalan dan Data Locality — Memahami alasan HDFS merelaksasi sebagian semantik POSIX demi throughput streaming tinggi dan ketahanan perangkat keras komoditas.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 2A: Memahami alasan HDFS merelaksasi sebagian semantik POSIX demi throughput streaming tinggi dan ketahanan perangkat keras komoditas.</p>

  <h4>Poin bahasan</h4>
  <p>Asumsi kegagalan perangkat keras adalah hal normal, pola akses write-once-read-many, ukuran berkas besar (GB–TB), serta prinsip memindahkan komputasi mendekati data.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Write-once-read-many, streaming data access, data locality, hardware commodity.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prinsip lokalitas: biaya jaringan lintas rak lebih tinggi dibanding baca disk lokal; penjadwal berusaha menempatkan tugas pada node yang menyimpan blok data yang sama.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Klaster 100 server menyimpan histori log web 200 TB; kegagalan 2 disk per minggu ditangani otomatis tanpa menghentikan job analitik malam. Latihan: jelaskan mengapa HDFS kurang cocok untuk ribuan berkas kecil acak.</p>

  <h4>Batas Cakupan</h4>
  <p>Merujuk langsung pada dokumentasi resmi Apache Hadoop HDFS Architecture.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi konteks wajib sebelum membahas NameNode, blok, dan MapReduce di Bab 3.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan HDFS untuk menyimpan dan memperbarui acak jutaan berkas teks berukuran beberapa kilobita seperti aplikasi web transaksional.</p>

  <p><strong>Sumber:</strong> <a href="https://hadoop.apache.org/docs/current/hadoop-project-dist/hadoop-hdfs/HdfsDesign.html">Apache Hadoop HDFS Architecture</a>.</p>

  </details>

  <details>
  <summary><h3>B. Peran NameNode, DataNode, dan Checkpoint Metadata</h3></summary>

  <p><strong>Brief:</strong> Peran NameNode, DataNode, dan Checkpoint Metadata — Memetakan pemisahan metadata namespace di memori NameNode terhadap penyimpanan blok aktual di DataNodes.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 2B: Memetakan pemisahan metadata namespace di memori NameNode terhadap penyimpanan blok aktual di DataNodes.</p>

  <h4>Poin bahasan</h4>
  <p>Struktur FsImage dan EditLog, peran Secondary/Checkpoint Node dalam merangkum log perubahan, heartbeat DataNode, dan blok laporan berkala.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>NameNode, DataNode, FsImage, EditLog, Secondary NameNode, heartbeat.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Setiap objek (berkas, direktori, blok) mengonsumsi sekitar ~150 byte memori heap NameNode; 100 juta objek kecil menghabiskan puluhan gigabita RAM hanya untuk metadata.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>NameNode menerima heartbeat berkala dari setiap DataNode; jika heartbeat berhenti melewati ambang waktu, DataNode ditandai mati dan replikasi ulang blok dimulai. Latihan: hitung estimasi RAM NameNode untuk 50 juta berkas masing-masing 2 blok.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada arsitektur inti HDFS.</p>

  <h4>Keterkaitan</h4>
  <p>Mendasari pencegahan masalah small files pada Bab 6.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyangka Secondary NameNode adalah server failover aktif yang otomatis menggantikan NameNode utama saat mati.</p>

  <p><strong>Sumber:</strong> <a href="https://hadoop.apache.org/docs/current/hadoop-project-dist/hadoop-hdfs/HdfsDesign.html">Apache Hadoop HDFS Architecture</a>.</p>

  </details>

  <details>
  <summary><h3>C. Mekanisme Blok, Replikasi, dan Rack Awareness</h3></summary>

  <p><strong>Brief:</strong> Mekanisme Blok, Replikasi, dan Rack Awareness — Merancang penempatan salinan blok lintas rak untuk menyeimbangkan keandalan bencana dan efisiensi bandwidth jaringan.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 2C: Merancang penempatan salinan blok lintas rak untuk menyeimbangkan keandalan bencana dan efisiensi bandwidth jaringan.</p>

  <h4>Poin bahasan</h4>
  <p>Ukuran blok default besar (mis. 128 MB atau 256 MB), faktor replikasi default 3, serta kebijakan rack-aware (1 lokal, 1 rak berbeda, 1 node lain di rak kedua).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>HDFS block (128 MB), replication factor ($R=3$), rack awareness, pipeline write.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Dengan faktor replikasi $R=3$, kapasitas penyimpanan efektif adalah $C_{\text{eff}} = \frac{C_{\text{raw}}}{3}$. Penempatan lintas rak melindungi data bila satu top-of-rack switch mati total.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Operasi tulis memipakan paket blok secara berantai dari klien ke DataNode 1 → DataNode 2 → DataNode 3 untuk mengurangi beban bandwidth tunggal pada klien. Latihan: gambar penempatan 3 replika untuk klaster 2 rak.</p>

  <h4>Batas Cakupan</h4>
  <p>Mengacu pada arsitektur replikasi resmi Apache Hadoop HDFS.</p>

  <h4>Keterkaitan</h4>
  <p>Berkaitan langsung dengan perhitungan kapasitas penyimpanan dan erasure coding di subbab berikutnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Memasang faktor replikasi 1 pada data produksi penting hanya demi menghemat ruang disk sehingga satu kerusakan drive menghilangkan data permanen.</p>

  <p><strong>Sumber:</strong> <a href="https://hadoop.apache.org/docs/current/hadoop-project-dist/hadoop-hdfs/HdfsDesign.html">Apache Hadoop HDFS Architecture</a>.</p>

  </details>

  <details>
  <summary><h3>D. High Availability NameNode dan Erasure Coding</h3></summary>

  <p><strong>Brief:</strong> High Availability NameNode dan Erasure Coding — Menghilangkan single point of failure pada NameNode sekaligus menekan overhead penyimpanan 3x untuk data dingin.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 2D: Menghilangkan single point of failure pada NameNode sekaligus menekan overhead penyimpanan 3x untuk data dingin.</p>

  <h4>Poin bahasan</h4>
  <p>Pasangan Active/Standby NameNode dengan Quorum Journal Manager (QJM), fencing otomatis, serta perbandingan replikasi 3x melawan Erasure Coding (mis. RS 6+3).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>NameNode HA, QJM, Standby NameNode, Erasure Coding (Reed-Solomon).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Skema Reed-Solomon $(k=6, m=3)$ menurunkan overhead penyimpanan dari $200\%$ (replikasi 3x) menjadi $\frac{3}{6} = 50\%$ sambil tetap tahan terhadap hilangnya 3 blok bersamaan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Arsip log audit berusia lebih dari 1 tahun dipindahkan ke kebijakan Erasure Coding RS(6,3) untuk menghemat separuh kapasitas rak penyimpanan. Latihan: bandingkan efisiensi ruang dan beban CPU pemulihan antara replikasi 3x dan EC(6,3).</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada fitur keandalan klaster HDFS modern.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi materi efisiensi biaya penyimpanan data lake pada Bab 16.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengaktifkan Erasure Coding pada dataset panas berukuran sangat kecil sehingga beban parity dan baca acak menurunkan performa.</p>

  <p><strong>Sumber:</strong> <a href="https://hadoop.apache.org/docs/current/hadoop-project-dist/hadoop-hdfs/HdfsDesign.html">Apache Hadoop HDFS Architecture</a>.</p>

  </details>

  <details>
  <summary><h3>E. Operasional, Balanser, Safemode, dan Diagnosa `fsck`</h3></summary>

  <p><strong>Brief:</strong> Operasional, Balanser, Safemode, dan Diagnosa `fsck` — Menjaga kesehatan harian klaster HDFS melalui pemeriksaan integritas blok dan penyeimbangan kapasitas antar node.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 2E: Menjaga kesehatan harian klaster HDFS melalui pemeriksaan integritas blok dan penyeimbangan kapasitas antar node.</p>

  <h4>Poin bahasan</h4>
  <p>Utilitas `hdfs fsck` untuk menemukan blok kurang replika/korup, `hdfs balancer` saat menambah server baru, dan fungsi `safemode` saat pemeliharaan.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>`fsck`, `balancer`, `safemode`, under-replicated blocks, corrupt blocks.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pantau metrik harian: `CorruptBlocks == 0`, `MissingBlocks == 0`, dan deviasi pemakaian disk antar DataNode $\le 10\%$ setelah penambahan node baru.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Setelah menambah 10 DataNode baru ke klaster penuh, tim menjalankan `hdfs balancer -threshold 5` di luar jam sibuk agar distribusi blok merata tanpa membanjiri jaringan. Latihan: susun prosedur pemulihan saat `fsck` menemukan blok under-replicated.</p>

  <h4>Batas Cakupan</h4>
  <p>Mencakup administrasi praktis klaster HDFS.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup blok penyimpanan fisik HDFS sebelum masuk ke pemrosesan MapReduce di Bab 3.</p>

  <h4>Kesalahan umum</h4>
  <p>Mematikan `safemode` secara paksa tanpa memahami penyebab adanya blok yang belum melapor lengkap.</p>

  <p><strong>Sumber:</strong> <a href="https://hadoop.apache.org/docs/current/hadoop-project-dist/hadoop-hdfs/HdfsDesign.html">Apache Hadoop HDFS Architecture</a>.</p>

  </details>

</details>

<details>
<summary><h2>Bab 3: Paradigma Pemrosesan MapReduce dan Evolusi ke YARN</h2></summary>

<p><strong>Catatan:</strong> Memahami cara kerja klasik MapReduce (Map, Shuffle, Sort, Reduce) beserta perannya dalam sejarah big data dan manajemen sumber daya klaster.</p>

  <details>
  <summary><h3>A. Model Komputasi Map, Combine, dan Reduce</h3></summary>

  <p><strong>Brief:</strong> Model Komputasi Map, Combine, dan Reduce — Menguraikan pemecahan komputasi besar menjadi fungsi murni transformasi pasangan kunci-nilai yang berjalan paralel.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 3A: Menguraikan pemecahan komputasi besar menjadi fungsi murni transformasi pasangan kunci-nilai yang berjalan paralel.</p>

  <h4>Poin bahasan</h4>
  <p>InputSplit dan RecordReader, fungsi `map(k1, v1) -> list(k2, v2)`, peran opsional Combiner lokal, serta fungsi `reduce(k2, list(v2)) -> list(k3, v3)`.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>InputSplit, Mapper, Combiner, Reducer, key-value pairs.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Combiner hanya sah dipakai bila operasi bersifat asosiatif dan komutatif (mis. `SUM`, `MAX`, `MIN`, `COUNT`), tetapi tidak sah untuk rata-rata langsung tanpa menyimpan pasangan `(sum, count)`.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Penghitungan frekuensi klik per domain URL dari 10 TB log memakai Combiner lokal di tiap node mengurangi lalu lintas data shuffle jaringan hingga lebih dari 80%. Latihan: rancang alur Map-Combine-Reduce untuk menghitung rata-rata nominal transaksi per kota.</p>

  <h4>Batas Cakupan</h4>
  <p>Merujuk langsung pada tutorial resmi Apache Hadoop MapReduce.</p>

  <h4>Keterkaitan</h4>
  <p>Membantu memahami mengapa mesin modern (Spark/Tez) mempertahankan konsep shuffle & partition.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai fungsi rata-rata langsung sebagai Combiner sehingga menghasilkan rata-rata dari rata-rata yang keliru secara matematis.</p>

  <p><strong>Sumber:</strong> <a href="https://hadoop.apache.org/docs/r1.2.1/mapred_tutorial.html">Apache Hadoop MapReduce Tutorial</a>; <a href="https://hadoop.apache.org/docs/current/hadoop-project-dist/hadoop-hdfs/HdfsDesign.html">Apache Hadoop HDFS Architecture</a>.</p>

  </details>

  <details>
  <summary><h3>B. Fase Shuffle, Sort, dan Partitioner sebagai Bottleneck Utama</h3></summary>

  <p><strong>Brief:</strong> Fase Shuffle, Sort, dan Partitioner sebagai Bottleneck Utama — Menganalisis pertukaran data antar node yang sering mendominasi waktu eksekusi job pemrosesan batch.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 3B: Menganalisis pertukaran data antar node yang sering mendominasi waktu eksekusi job pemrosesan batch.</p>

  <h4>Poin bahasan</h4>
  <p>Fungsi hash Partitioner default, pengurutan kunci per partisi, tumpahan buffer memori ke disk lokal (spill), dan transfer HTTP ke Reducer.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Shuffle, Sort, Partitioner, spill to disk, data skew.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jika satu kunci bernilai dominan (mis. `id_pelanggan = NULL`), seluruh barisnya dikirim ke satu Reducer yang sama sehingga satu tugas memakan waktu jauh lebih lama dari lainnya (straggler).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Job agregasi log gagal selesai tepat waktu karena 1 dari 200 Reducer menangani 45% data akibat kunci kosong; menambahkan salting key atau filter awal menyeimbangkan beban. Latihan: uraikan 3 langkah mitigasi straggler pada fase shuffle.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada mekanika internal shuffle MapReduce.</p>

  <h4>Keterkaitan</h4>
  <p>Konsep data skew yang sama muncul kembali saat mengoptimalkan Spark dan format tabel terbuka di Bab 6 & 14.</p>

  <h4>Kesalahan umum</h4>
  <p>Menambah jumlah Reducer secara ekstrem pada data kecil sehingga tercipta ribuan berkas keluaran berukuran sangat kecil.</p>

  <p><strong>Sumber:</strong> <a href="https://hadoop.apache.org/docs/r1.2.1/mapred_tutorial.html">Apache Hadoop MapReduce Tutorial</a>; <a href="https://hadoop.apache.org/docs/current/hadoop-project-dist/hadoop-hdfs/HdfsDesign.html">Apache Hadoop HDFS Architecture</a>.</p>

  </details>

  <details>
  <summary><h3>C. Toleransi Kegagalan Tugas dan Speculative Execution</h3></summary>

  <p><strong>Brief:</strong> Toleransi Kegagalan Tugas dan Speculative Execution — Menjelaskan bagaimana kerangka batch bertahan dari kegagalan node di tengah pemrosesan tanpa kehilangan hasil akhir.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 3C: Menjelaskan bagaimana kerangka batch bertahan dari kegagalan node di tengah pemrosesan tanpa kehilangan hasil akhir.</p>

  <h4>Poin bahasan</h4>
  <p>Retry otomatis task gagal pada node sehat lain, isolasi keluaran sementara lewat OutputCommitter, dan speculative execution untuk tugas lambat.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Task retry, speculative execution, OutputCommitter, task straggler.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pada speculative execution, jika satu task berjalan jauh lebih lambat dari median rekan sejawatnya, salinan duplikat dijalankan di node lain; hasil pertama yang selesai dipakai dan sisanya dibatalkan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu DataNode mengalami degradasi disk sehingga tugas map di sana 5x lebih lambat; speculative execution menyelesaikan salinan tugas di node sehat tanpa menunda seluruh job. Latihan: sebutkan syarat agar speculative execution aman dijalankan.</p>

  <h4>Batas Cakupan</h4>
  <p>Berfokus pada ketahanan job batch terdistribusi.</p>

  <h4>Keterkaitan</h4>
  <p>Mendasari evolusi jaminan atomisitas yang lebih kuat pada transaction log Delta Lake (Bab 7).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengaktifkan speculative execution pada tugas yang memiliki efek samping eksternal non-idempotent seperti menulis langsung ke API pembayaran.</p>

  <p><strong>Sumber:</strong> <a href="https://hadoop.apache.org/docs/r1.2.1/mapred_tutorial.html">Apache Hadoop MapReduce Tutorial</a>; <a href="https://hadoop.apache.org/docs/current/hadoop-project-dist/hadoop-hdfs/HdfsDesign.html">Apache Hadoop HDFS Architecture</a>.</p>

  </details>

  <details>
  <summary><h3>D. Keterbatasan I/O Disk MapReduce dan Kelahiran Eksekusi DAG</h3></summary>

  <p><strong>Brief:</strong> Keterbatasan I/O Disk MapReduce dan Kelahiran Eksekusi DAG — Menjelaskan mengapa industri beralih dari MapReduce multi-tahap berbasis disk menuju mesin DAG in-memory seperti Apache Tez dan Spark.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 3D: Menjelaskan mengapa industri beralih dari MapReduce multi-tahap berbasis disk menuju mesin DAG in-memory seperti Apache Tez dan Spark.</p>

  <h4>Poin bahasan</h4>
  <p>Overhead penulisan hasil antara ke HDFS di setiap pergantian tahap Map-Reduce, latensi start-up kontainer tinggi, serta ketidaksesuaian untuk algoritma iteratif ML.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Disk I/O barrier, DAG execution, Apache Tez, Apache Spark.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk algoritma iteratif 20 putaran seperti pelatihan regresi logistik, MapReduce membaca dan menulis ulang dataset ke disk 20 kali, sedangkan mesin DAG in-memory menyimpan state aktif di RAM.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pipeline ETL 6 tahap yang dulunya berjalan 4 jam di MapReduce menyusut menjadi 22 menit setelah dipindahkan ke eksekusi DAG teroptimasi. Latihan: identifikasi 3 ciri beban kerja yang paling terdampak oleh penulisan disk berulang.</p>

  <h4>Batas Cakupan</h4>
  <p>Uraian historis dan arsitektural di lingkup pemrosesan batch data lake.</p>

  <h4>Keterkaitan</h4>
  <p>Mengantar langsung ke penggunaan Hive/Spark modern pada Bab 4–5 dan format tabel Bab 7–11.</p>

  <h4>Kesalahan umum</h4>
  <p>Membangun pipeline iteratif dan eksplorasi SQL interaktif baru menggunakan MapReduce murni yang sudah tertinggal secara efisiensi.</p>

  <p><strong>Sumber:</strong> <a href="https://hadoop.apache.org/docs/r1.2.1/mapred_tutorial.html">Apache Hadoop MapReduce Tutorial</a>; <a href="https://hadoop.apache.org/docs/current/hadoop-project-dist/hadoop-hdfs/HdfsDesign.html">Apache Hadoop HDFS Architecture</a>.</p>

  </details>

  <details>
  <summary><h3>E. Arsitektur YARN dan Isolasi Sumber Daya Multi-Tenant</h3></summary>

  <p><strong>Brief:</strong> Arsitektur YARN dan Isolasi Sumber Daya Multi-Tenant — Memahami pemisahan lapisan penjadwalan klaster (ResourceManager/NodeManager) dari lapisan pemrosesan data.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 3E: Memahami pemisahan lapisan penjadwalan klaster (ResourceManager/NodeManager) dari lapisan pemrosesan data.</p>

  <h4>Poin bahasan</h4>
  <p>Peran ApplicationMaster per aplikasi, kontainer terisolasi memori/vCore, serta antrean Capacity/Fair Scheduler untuk tim berbeda.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>YARN, ResourceManager, NodeManager, ApplicationMaster, Capacity Scheduler.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Alokasi antrean: pisahkan kapasitas klaster misalnya 50% untuk job ETL produksi terjamin, 30% untuk analitik SQL interaktif, dan 20% untuk eksperimen tim ML dengan elastisitas pinjam kapasitas menganggur.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu kueri eksperimen tim sains data tidak lagi mampu menghabiskan seluruh memori klaster dan menggagalkan job penutupan batch keuangan berkat batas antrean Capacity Scheduler. Latihan: rancang pembagian 3 antrean untuk klaster 1 TB RAM.</p>

  <h4>Batas Cakupan</h4>
  <p>Membahas manajemen sumber daya klaster on-premises/Hadoop klasik.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi gambaran arsitektur klaster sebelum membahas ekosistem SQL Hive di Bab 4.</p>

  <h4>Kesalahan umum</h4>
  <p>Menjalankan seluruh job produksi dan eksperimen dalam satu antrean `default` tanpa batas memori per aplikasi.</p>

  <p><strong>Sumber:</strong> <a href="https://hadoop.apache.org/docs/r1.2.1/mapred_tutorial.html">Apache Hadoop MapReduce Tutorial</a>; <a href="https://hadoop.apache.org/docs/current/hadoop-project-dist/hadoop-hdfs/HdfsDesign.html">Apache Hadoop HDFS Architecture</a>.</p>

  </details>

</details>

<details>
<summary><h2>Bab 4: Apache Hive: Data Lakehouse Generasi Awal dan Metastore</h2></summary>

<p><strong>Catatan:</strong> Mempelajari bagaimana Apache Hive membawa antarmuka SQL dan katalog metadata terpusat ke atas HDFS/object storage.</p>

  <details>
  <summary><h3>A. Arsitektur Apache Hive: Driver, Compiler, Optimizer, dan Metastore</h3></summary>

  <p><strong>Brief:</strong> Arsitektur Apache Hive: Driver, Compiler, Optimizer, dan Metastore — Memahami alur penerjemahan kueri HiveQL menjadi rencana eksekusi DAG terdistribusi.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 4A: Memahami alur penerjemahan kueri HiveQL menjadi rencana eksekusi DAG terdistribusi.</p>

  <h4>Poin bahasan</h4>
  <p>Peran antarmuka klien/Beeline, Driver pengelola sesi, Compiler pembentuk operator tree, Optimizer pemangkas partisi, dan Execution Engine.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>HiveServer2, HiveQL, Compiler, DAG execution plan, SerDe.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Setiap tabel menyimpan referensi SerDe (Serializer/Deserializer) yang menerjemahkan byte berkas fisik (CSV, JSON, Parquet, ORC) menjadi baris relasional saat dibaca.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Analis bisnis menulis SQL agregasi standar melalui koneksi JDBC HiveServer2 tanpa perlu menulis satu baris kode Java MapReduce pun. Latihan: telusuri perjalanan satu kueri `SELECT ... WHERE ... GROUP BY` melalui 5 komponen Hive.</p>

  <h4>Batas Cakupan</h4>
  <p>Merujuk pada dokumentasi desain resmi Apache Hive; bukan perbandingan fitur Snowflake/BigQuery.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi fondasi pemahaman katalog metadata yang kemudian berevolusi menjadi Unity Catalog / Iceberg REST Catalog.</p>

  <h4>Kesalahan umum</h4>
  <p>Menempatkan logika bisnis transaksional berlatensi milidetik ke Hive yang memang dirancang khusus untuk beban analitik batch.</p>

  <p><strong>Sumber:</strong> <a href="https://hive.apache.org/development/designdocs/design/">Apache Hive Design</a>; <a href="https://hive.apache.org/docs/latest/user/tutorial/">Apache Hive Tutorial</a>.</p>

  </details>

  <details>
  <summary><h3>B. Hive Metastore (HMS) sebagai Katalog Metadata Terpusat</h3></summary>

  <p><strong>Brief:</strong> Hive Metastore (HMS) sebagai Katalog Metadata Terpusat — Mengelola pemetaan nama tabel, kolom, tipe data, lokasi penyimpanan fisik, dan daftar partisi.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 4B: Mengelola pemetaan nama tabel, kolom, tipe data, lokasi penyimpanan fisik, dan daftar partisi.</p>

  <h4>Poin bahasan</h4>
  <p>Mode embedded versus remote Thrift service, basis data relasional penyimpan metadata (mis. PostgreSQL/MySQL), serta interoperabilitas HMS dengan Spark dan Trino.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Hive Metastore (HMS), Thrift API, metadata database, partition registration.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pisahkan penyimpanan metadata di RDBMS yang dicadangkan rutin; hindari mode embedded untuk lingkungan multi-pengguna produksi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Spark menulis tabel Parquet baru dan mendaftarkan partisinya ke Hive Metastore sehingga Trino dan alat BI langsung melihat tabel tersebut dalam hitungan detik. Latihan: jelaskan risiko bila metadata HMS dan berkas fisik di object storage tidak sinkron.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada peran konseptual dan operasional Hive Metastore.</p>

  <h4>Keterkaitan</h4>
  <p>Berlanjut langsung ke keterbatasan HMS dalam mengelola ribuan partisi dibanding metadata berbasis file di Iceberg/Delta (Bab 7 & 9).</p>

  <h4>Kesalahan umum</h4>
  <p>Menghapus folder fisik di penyimpanan secara manual tanpa memperbarui Hive Metastore sehingga kueri gagal dengan error berkas hilang.</p>

  <p><strong>Sumber:</strong> <a href="https://hive.apache.org/development/designdocs/design/">Apache Hive Design</a>; <a href="https://hive.apache.org/docs/latest/user/tutorial/">Apache Hive Tutorial</a>.</p>

  </details>

  <details>
  <summary><h3>C. Managed Table vs External Table dan Risiko Penghapusan Data</h3></summary>

  <p><strong>Brief:</strong> Managed Table vs External Table dan Risiko Penghapusan Data — Membedakan kepemilikan siklus hidup berkas fisik antara tabel terkelola dan tabel eksternal.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 4C: Membedakan kepemilikan siklus hidup berkas fisik antara tabel terkelola dan tabel eksternal.</p>

  <h4>Poin bahasan</h4>
  <p>Dampak perintah `DROP TABLE` pada managed table (menghapus metadata sekaligus data fisik) terhadap external table (hanya menghapus metadata katalog).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Managed table, external table, `DROP TABLE`, data lifecycle safety.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan `EXTERNAL TABLE` untuk zona mentah (Bronze) atau data berbagi pakai lintas sistem agar kesalahan `DROP TABLE` tidak memusnahkan sumber asli permanen.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Tim memulihkan definisi tabel eksternal dalam 2 detik hanya dengan menjalankan ulang `CREATE EXTERNAL TABLE` setelah seseorang tidak sengaja menghapus definisi katalognya. Latihan: tentukan tipe tabel tepat untuk 4 zona data lake.</p>

  <h4>Batas Cakupan</h4>
  <p>Berfokus pada manajemen tabel SQL di ekosistem Hive/Spark.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi tata kelola keamanan dan perlindungan data di Bab 15.</p>

  <h4>Kesalahan umum</h4>
  <p>Membuat tabel zona mentah bersama sebagai managed table tanpa proteksi sehingga satu perintah `DROP` menghapus data bertahun-tahun.</p>

  <p><strong>Sumber:</strong> <a href="https://hive.apache.org/development/designdocs/design/">Apache Hive Design</a>; <a href="https://hive.apache.org/docs/latest/user/tutorial/">Apache Hive Tutorial</a>.</p>

  </details>

  <details>
  <summary><h3>D. Partisi Direktori, Bucketing, dan Pemangkasan Partisi Hive</h3></summary>

  <p><strong>Brief:</strong> Partisi Direktori, Bucketing, dan Pemangkasan Partisi Hive — Mempercepat pembacaan data lake berbasis berkas dengan mengelompokkan data ke dalam struktur subdirektori dan hash bucket.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 4D: Mempercepat pembacaan data lake berbasis berkas dengan mengelompokkan data ke dalam struktur subdirektori dan hash bucket.</p>

  <h4>Poin bahasan</h4>
  <p>Pola folder `key=value` (mis. `tgl=2026-12-01/`), risiko over-partitioning yang membebani Metastore, dan bucketing untuk join/sampling efisien.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Hive-style partitioning, `PARTITIONED BY`, `CLUSTERED BY` (bucketing), partition pruning.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Batasi jumlah partisi aktif per tabel dengan memilih granularitas wajar (tanggal atau bulan, bukan menit); hindari membuat kolom kardinalitas sangat tinggi seperti `user_id` sebagai partisi direktori.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Menambahkan `PARTITIONED BY (tgl_transaksi)` membuat kueri laporan 7 hari hanya memindai 7 subfolder alih-alih ribuan folder tahunan. Latihan: hitung jumlah folder yang tercipta jika mempartisi 3 tahun berdasarkan `(tgl, jam, kota)`.</p>

  <h4>Batas Cakupan</h4>
  <p>Berfokus pada tata letak partisi fisik Hive klasik.</p>

  <h4>Keterkaitan</h4>
  <p>Menunjukkan akar masalah yang kemudian diselesaikan oleh Hidden Partitioning Apache Iceberg (Bab 9).</p>

  <h4>Kesalahan umum</h4>
  <p>Melakukan dynamic partitioning tanpa batas ketat sehingga satu job menulis ratusan ribu folder kecil dan melumpuhkan Hive Metastore.</p>

  <p><strong>Sumber:</strong> <a href="https://hive.apache.org/development/designdocs/design/">Apache Hive Design</a>; <a href="https://hive.apache.org/docs/latest/user/tutorial/">Apache Hive Tutorial</a>.</p>

  </details>

  <details>
  <summary><h3>E. Keterbatasan Hive Klasik pada Transaksi ACID dan Pembaruan Baris</h3></summary>

  <p><strong>Brief:</strong> Keterbatasan Hive Klasik pada Transaksi ACID dan Pembaruan Baris — Memahami mengapa Hive tradisional kesulitan menangani `UPDATE`, `DELETE`, dan konkurensi tulis modern di atas object storage.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 4E: Memahami mengapa Hive tradisional kesulitan menangani `UPDATE`, `DELETE`, dan konkurensi tulis modern di atas object storage.</p>

  <h4>Poin bahasan</h4>
  <p>Ketergantungan pada daftar partisi direktori, overhead `LIST` berkas lambat di object storage, serta keterbatasan isolasi pembaca-penulis simultan.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Directory listing bottleneck, eventual inconsistency historis, lack of row-level ACID.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk memperbaiki 1 baris salah pada tabel Hive biasa, seluruh partisi tanggal tersebut sering kali harus ditulis ulang sambil berisiko menampilkan data setengah jadi kepada pembaca aktif.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pengalaman lambatnya koreksi data GDPR/UU PDP pada tabel Hive klasik mendorong organisasi bermigrasi ke Delta Lake, Iceberg, atau Hudi. Latihan: sebutkan 4 kelemahan utama Hive klasik yang diselesaikan format tabel lakehouse.</p>

  <h4>Batas Cakupan</h4>
  <p>Membahas motivasi pergeseran teknologi dari Hive klasik ke format tabel terbuka modern.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi jembatan langsung ke Bab 5 (format file) dan Bab 7–11 (format tabel ACID).</p>

  <h4>Kesalahan umum</h4>
  <p>Memaksakan operasi upsert dan CDC frekuensi tinggi ke tabel Hive CSV/Parquet polos tanpa lapisan transaction log.</p>

  <p><strong>Sumber:</strong> <a href="https://hive.apache.org/development/designdocs/design/">Apache Hive Design</a>; <a href="https://hive.apache.org/docs/latest/user/tutorial/">Apache Hive Tutorial</a>.</p>

  </details>

</details>

<details>
<summary><h2>Bab 5: Format Berkas Analitik Data Lake: Parquet, ORC, dan Avro</h2></summary>

<p><strong>Catatan:</strong> Memilih format berkas fisik yang tepat di setiap lapisan data lake untuk menyeimbangkan kecepatan baca kolumnar, efisiensi tulis baris, dan evolusi skema.</p>

  <details>
  <summary><h3>A. Perbandingan Arsitektur Format Baris (Avro) vs Kolom (Parquet, ORC)</h3></summary>

  <p><strong>Brief:</strong> Perbandingan Arsitektur Format Baris (Avro) vs Kolom (Parquet, ORC) — Menyesuaikan format berkas dengan pola akses utama pada zona ingestion, transformasi, dan penyajian analitik.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 5A: Menyesuaikan format berkas dengan pola akses utama pada zona ingestion, transformasi, dan penyajian analitik.</p>

  <h4>Poin bahasan</h4>
  <p>Avro untuk penyimpanan berorientasi baris cepat dan perubahan skema mulus; Parquet dan ORC untuk kompresi tinggi dan pemindaian analitik kolumnar.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Apache Avro, Apache Parquet, Apache ORC, row-group, stripe.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan aturan praktis: simpan aliran pesan mentah atau log delta pembaruan dalam Avro; simpan seluruh tabel analitik Silver dan Gold dalam Parquet (atau ORC di ekosistem Hive berat).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah tabel Hudi Merge-on-Read memadukan berkas dasar Parquet untuk analitik cepat dan berkas delta log Avro untuk penulisan perubahan berkecepatan tinggi. Latihan: pilih format berkas optimal untuk 5 skenario pipeline.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada format berkas terbuka di data lake.</p>

  <h4>Keterkaitan</h4>
  <p>Diterapkan pada desain zona Medallion Bab 12 dan arsitektur Hudi Bab 10.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyimpan data lake analitik utama dalam format teks CSV atau JSON tak terkompresi yang 5–10x lebih besar dan lambat dipindai.</p>

  <p><strong>Sumber:</strong> <a href="https://hadoop.apache.org/docs/current/hadoop-project-dist/hadoop-hdfs/HdfsDesign.html">Apache Hadoop HDFS Architecture</a>; <a href="https://hive.apache.org/docs/latest/user/tutorial/">Apache Hive Tutorial</a>; <a href="https://hudi.apache.org/docs/table_types/">Apache Hudi Table & Query Types</a>.</p>

  </details>

  <details>
  <summary><h3>B. Anatomi Internal Apache Parquet: Row Groups, Column Chunks, dan Footer</h3></summary>

  <p><strong>Brief:</strong> Anatomi Internal Apache Parquet: Row Groups, Column Chunks, dan Footer — Memanfaatkan metadata statistik di footer Parquet untuk mempercepat filter predikat tanpa membaca seluruh berkas.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 5B: Memanfaatkan metadata statistik di footer Parquet untuk mempercepat filter predikat tanpa membaca seluruh berkas.</p>

  <h4>Poin bahasan</h4>
  <p>Struktur berjenjang File → Row Group (~128 MB) → Column Chunk → Page, dictionary encoding, RLE/Bit-packing, serta ringkasan `min`/`max` per kolom.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Parquet footer, row group, column chunk, predicate pushdown, statistics.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kueri pembaca selalu membaca footer terlebih dahulu untuk memilih hanya row group yang rentang `[min, max]`-nya cocok dengan predikat `WHERE` serta hanya byte kolom yang diminta `SELECT`.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dengan row group 128 MB dan kompresi Snappy/Zstd, pemindaian 2 dari 50 kolom pada berkas 1 GB hanya mentransfer beberapa megabita data. Latihan: jelaskan mengapa mengurutkan data sebelum menulis Parquet meningkatkan efektivitas statistik min/max.</p>

  <h4>Batas Cakupan</h4>
  <p>Membahas struktur fisik format terbuka Apache Parquet.</p>

  <h4>Keterkaitan</h4>
  <p>Berkaitan erat dengan data skipping di Delta Lake (Bab 8) dan Iceberg (Bab 9).</p>

  <h4>Kesalahan umum</h4>
  <p>Menyimpan Parquet dengan ukuran row group terlalu kecil (mis. 2 MB) sehingga rasio kompresi turun dan overhead metadata membesar.</p>

  <p><strong>Sumber:</strong> <a href="https://hadoop.apache.org/docs/current/hadoop-project-dist/hadoop-hdfs/HdfsDesign.html">Apache Hadoop HDFS Architecture</a>; <a href="https://hive.apache.org/docs/latest/user/tutorial/">Apache Hive Tutorial</a>; <a href="https://hudi.apache.org/docs/table_types/">Apache Hudi Table & Query Types</a>.</p>

  </details>

  <details>
  <summary><h3>C. Apache ORC: Stripes, Indeks Internal, dan Kompresi Zlib/Zstd</h3></summary>

  <p><strong>Brief:</strong> Apache ORC: Stripes, Indeks Internal, dan Kompresi Zlib/Zstd — Memahami keunggulan desain Apache ORC terutama pada beban kerja ekosistem Hive/Trino dan pemanfaatan Bloom filter.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 5C: Memahami keunggulan desain Apache ORC terutama pada beban kerja ekosistem Hive/Trino dan pemanfaatan Bloom filter.</p>

  <h4>Poin bahasan</h4>
  <p>Struktur stripe (default ~64–256 MB), row index tiap 10.000 baris, statistik terperinci, dan dukungan bawaan tipe ACID Hive.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>ORC stripe, lightweight index, Bloom filter, Zlib vs Zstd.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bloom filter di dalam stripe memungkinkan mesin kueri langsung memastikan suatu nilai ID tidak mungkin ada di dalam blok meskipun berada dalam rentang `[min, max]`.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pencarian satu `id_pelanggan` acak di ratusan berkas arsip ORC berhasil melewati lebih dari 90% stripe berkat indeks Bloom filter bawaan. Latihan: bandingkan trade-off Parquet dan ORC untuk tim yang memakai ekosistem Spark dan Trino.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada format berkas terbuka ORC.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi pembahasan Parquet pada ekosistem lakehouse multi-mesin.</p>

  <h4>Kesalahan umum</h4>
  <p>Mencampur format Parquet dan ORC secara acak di dalam satu data mart tanpa alasan teknis sehingga menambah kompleksitas pemeliharaan.</p>

  <p><strong>Sumber:</strong> <a href="https://hadoop.apache.org/docs/current/hadoop-project-dist/hadoop-hdfs/HdfsDesign.html">Apache Hadoop HDFS Architecture</a>; <a href="https://hive.apache.org/docs/latest/user/tutorial/">Apache Hive Tutorial</a>; <a href="https://hudi.apache.org/docs/table_types/">Apache Hudi Table & Query Types</a>.</p>

  </details>

  <details>
  <summary><h3>D. Kompresi Codec: Snappy, Zstd, Gzip, dan LZO</h3></summary>

  <p><strong>Brief:</strong> Kompresi Codec: Snappy, Zstd, Gzip, dan LZO — Menyeimbangkan rasio kompresi penyimpanan terhadap konsumsi CPU saat dekompresi pada eksekusi kueri paralel.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 5D: Menyeimbangkan rasio kompresi penyimpanan terhadap konsumsi CPU saat dekompresi pada eksekusi kueri paralel.</p>

  <h4>Poin bahasan</h4>
  <p>Snappy (sangat cepat, rasio moderat), Zstd (rasio tinggi dengan kecepatan dekompresi sangat baik), Gzip (rasio tinggi tapi CPU berat dan tidak splittable untuk teks mentah).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Snappy, Zstd (Zstandard), Gzip, splittable file, CPU-I/O trade-off.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rekomendasi umum modern: gunakan `Zstd` untuk tabel arsip/analitik berskala besar karena memangkas biaya penyimpanan signifikan dibanding Snappy dengan performa baca tetap responsif.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Mengganti codec kompresi Parquet dari Snappy ke Zstd level 3 pada tabel 500 TB memangkas ukuran fisik sebesar 28% sambil menjaga waktu kueri tetap setara. Latihan: pilih codec ideal untuk zona panas, hangat, dan dingin.</p>

  <h4>Batas Cakupan</h4>
  <p>Berfokus pada pemilihan kompresi berkas terbuka data lake.</p>

  <h4>Keterkaitan</h4>
  <p>Berpengaruh langsung pada biaya penyimpanan dan bandwidth jaringan Bab 16.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan berkas teks CSV terkompresi Gzip raksasa (50 GB satu berkas) yang tidak splittable sehingga hanya bisa dibaca satu inti CPU tunggal.</p>

  <p><strong>Sumber:</strong> <a href="https://hadoop.apache.org/docs/current/hadoop-project-dist/hadoop-hdfs/HdfsDesign.html">Apache Hadoop HDFS Architecture</a>; <a href="https://hive.apache.org/docs/latest/user/tutorial/">Apache Hive Tutorial</a>; <a href="https://hudi.apache.org/docs/table_types/">Apache Hudi Table & Query Types</a>.</p>

  </details>

  <details>
  <summary><h3>E. Strategi Evolusi Skema pada Berkas Terbuka</h3></summary>

  <p><strong>Brief:</strong> Strategi Evolusi Skema pada Berkas Terbuka — Menangani penambahan kolom baru atau perubahan tipe numerik aman tanpa merusak pembacaan partisi historis.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 5E: Menangani penambahan kolom baru atau perubahan tipe numerik aman tanpa merusak pembacaan partisi historis.</p>

  <h4>Poin bahasan</h4>
  <p>Masalah resolusi kolom berdasarkan nama versus posisi indeks, promosi tipe aman (`int -> long`, `float -> double`), serta perbedaan penanganan di Avro, Parquet, dan Iceberg.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Schema evolution, column ID tracking, type widening, backward/forward compatibility.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hindari mengubah nama atau menghapus kolom secara langsung pada berkas Parquet polos; gunakan ID kolom unik persisten melalui format tabel Iceberg atau Delta untuk keamanan penuh.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Penambahan kolom `kode_promo` pada berkas baru tetap terbaca sebagai `NULL` untuk partisi tahun lalu ketika schema merging/evolution dikelola oleh lapisan format tabel. Latihan: identifikasi 3 perubahan tipe data yang tidak aman.</p>

  <h4>Batas Cakupan</h4>
  <p>Membahas evolusi skema di tingkat berkas data lake.</p>

  <h4>Keterkaitan</h4>
  <p>Ditelusuri lebih mendalam dengan jaminan metadata di Bab 7 (Delta) dan Bab 9 (Iceberg).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengubah urutan kolom atau tipe `string` menjadi `int` langsung di berkas baru sehingga pembacaan gabungan seluruh histori langsung gagal.</p>

  <p><strong>Sumber:</strong> <a href="https://hadoop.apache.org/docs/current/hadoop-project-dist/hadoop-hdfs/HdfsDesign.html">Apache Hadoop HDFS Architecture</a>; <a href="https://hive.apache.org/docs/latest/user/tutorial/">Apache Hive Tutorial</a>; <a href="https://hudi.apache.org/docs/table_types/">Apache Hudi Table & Query Types</a>.</p>

  </details>

</details>

<details>
<summary><h2>Bab 6: Optimasi Tata Letak Fisik Data Lake: Small Files, Compaction, dan Skew</h2></summary>

<p><strong>Catatan:</strong> Mengatasi masalah klasik performa data lake melalui pemadatan berkas, penataan ukuran target, pengurutan spasial, dan mitigasi data skew.</p>

  <details>
  <summary><h3>A. Masalah Small Files dan Dampak Latensi Metadata/I/O</h3></summary>

  <p><strong>Brief:</strong> Masalah Small Files dan Dampak Latensi Metadata/I/O — Mengukur mengapa ribuan berkas kecil melumpuhkan throughput pembacaan object storage maupun mesin kueri terdistribusi.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 6A: Mengukur mengapa ribuan berkas kecil melumpuhkan throughput pembacaan object storage maupun mesin kueri terdistribusi.</p>

  <h4>Poin bahasan</h4>
  <p>Overhead permintaan HTTP `GET`/`LIST` per berkas, pemborosan jadwal tugas Spark/Trino, serta fragmentasi statistik min/max.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Small files problem, target file size (128 MB–1 GB), task scheduling overhead.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Aturan praktis: usahakan rata-rata ukuran berkas Parquet antara 128 MB hingga 512 MB (hingga 1 GB untuk tabel sangat besar). Untuk tabel 1 TB, targetkan sekitar ~2.000–4.000 berkas, bukan 500.000 berkas.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pipeline streaming menulis 1 berkas 200 KB setiap menit per partisi; dalam sebulan tercipta ratusan ribu berkas kecil yang membuat kueri 30 hari berjalan 12 menit. Latihan: hitung rasio pengurangan tugas setelah pemadatan ke 256 MB.</p>

  <h4>Batas Cakupan</h4>
  <p>Berfokus pada tata letak berkas fisik data lake terbuka.</p>

  <h4>Keterkaitan</h4>
  <p>Langsung diterapkan pada operasi `OPTIMIZE` Delta (Bab 8) dan compaction Iceberg/Hudi (Bab 9–10).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengabaikan pemadatan berkas kecil hasil micro-batch streaming hingga kueri BI kehabisan waktu tunggu (timeout).</p>

  <p><strong>Sumber:</strong> <a href="https://docs.delta.io/">Delta Lake Docs</a>; <a href="https://iceberg.apache.org/docs/latest/">Apache Iceberg Docs</a>; <a href="https://hudi.apache.org/docs/table_types/">Apache Hudi Table & Query Types</a>.</p>

  </details>

  <details>
  <summary><h3>B. Strategi Compaction (Bin-Packing) dan Penjadwalan Aman</h3></summary>

  <p><strong>Brief:</strong> Strategi Compaction (Bin-Packing) dan Penjadwalan Aman — Menggabungkan berkas-berkas kecil secara atomik menjadi berkas besar teroptimasi tanpa mengganggu pembaca aktif.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 6B: Menggabungkan berkas-berkas kecil secara atomik menjadi berkas besar teroptimasi tanpa mengganggu pembaca aktif.</p>

  <h4>Poin bahasan</h4>
  <p>Perbedaan bin-packing (gabung cepat tanpa pengurutan penuh) terhadap sort-based compaction, penjadwalan luar jam sibuk, serta batas partisi yang dipadatkan.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Bin-packing, rewrite data files, asynchronous compaction, idempotent job.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prioritaskan pemadatan pada partisi terbaru (panas) dan partisi yang rasio berkas kecilnya melampaui ambang tertentu; jangan menulis ulang partisi arsip dingin yang sudah optimal.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Penjadwalan job compaction harian untuk partisi H-1 dan H-0 menurunkan waktu baca dashboard mingguan dari 48 detik menjadi 4 detik. Latihan: rancang kebijakan compaction 2 tingkat (panas vs dingin).</p>

  <h4>Batas Cakupan</h4>
  <p>Berlaku pada operasi pemeliharaan format tabel terbuka.</p>

  <h4>Keterkaitan</h4>
  <p>Mendasari pengelolaan biaya komputasi pemeliharaan pada Bab 16.</p>

  <h4>Kesalahan umum</h4>
  <p>Menjalankan full-table compaction setiap malam pada tabel 200 TB padahal hanya 200 GB data hari ini yang berubah.</p>

  <p><strong>Sumber:</strong> <a href="https://docs.delta.io/">Delta Lake Docs</a>; <a href="https://iceberg.apache.org/docs/latest/">Apache Iceberg Docs</a>; <a href="https://hudi.apache.org/docs/table_types/">Apache Hudi Table & Query Types</a>.</p>

  </details>

  <details>
  <summary><h3>C. Z-Ordering, Liquid Clustering, dan Pengurutan Multi-Dimensi</h3></summary>

  <p><strong>Brief:</strong> Z-Ordering, Liquid Clustering, dan Pengurutan Multi-Dimensi — Mengelompokkan nilai dari beberapa kolom filter populer secara bersamaan di dalam berkas fisik untuk mempercepat data skipping.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 6C: Mengelompokkan nilai dari beberapa kolom filter populer secara bersamaan di dalam berkas fisik untuk mempercepat data skipping.</p>

  <h4>Poin bahasan</h4>
  <p>Keterbatasan pengurutan linear satu kolom, konsep kurva pengisi ruang Z-order, evolusi menuju Liquid Clustering inkremental tanpa tulis ulang besar.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Z-Order curve, multi-dimensional clustering, data skipping, Liquid Clustering.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Letakkan maksimal 2–4 kolom yang sering muncul di klausa `WHERE` dan memiliki kardinalitas sedang-tinggi (seperti `tenant_id`, `kode_toko`, `tgl_trx`) pada kunci pengelompokan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Menerapkan Z-Order pada `(kode_region, id_merchant)` memungkinkan kueri deteksi penipuan melewati lebih dari 92% berkas Parquet dalam partisi bulanan. Latihan: pilih kolom terbaik untuk Z-Order pada tabel transaksi ritel.</p>

  <h4>Batas Cakupan</h4>
  <p>Membahas pengelompokan spasial di format tabel terbuka lakehouse.</p>

  <h4>Keterkaitan</h4>
  <p>Analog langsung dari teknik clustering gudang data di Buku 15.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengurutkan tabel menggunakan terlalu banyak kolom (>5) sehingga efektivitas pemangkasan tiap kolom justru melemah drastis.</p>

  <p><strong>Sumber:</strong> <a href="https://docs.delta.io/">Delta Lake Docs</a>; <a href="https://iceberg.apache.org/docs/latest/">Apache Iceberg Docs</a>; <a href="https://hudi.apache.org/docs/table_types/">Apache Hudi Table & Query Types</a>.</p>

  </details>

  <details>
  <summary><h3>D. Deteksi dan Penanganan Data Skew pada Pipeline Spark/SQL</h3></summary>

  <p><strong>Brief:</strong> Deteksi dan Penanganan Data Skew pada Pipeline Spark/SQL — Menghilangkan task straggler yang menahan seluruh tahap komputasi ketika distribusi kunci join atau partisi timpang.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 6D: Menghilangkan task straggler yang menahan seluruh tahap komputasi ketika distribusi kunci join atau partisi timpang.</p>

  <h4>Poin bahasan</h4>
  <p>Identifikasi task P99 jauh di atas median, teknik key salting, broadcast hash join untuk dimensi kecil, dan adaptive query execution (AQE).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Data skew, salting key, Broadcast Join, AQE (Adaptive Query Execution).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Saat menggabungkan fakta raksasa dengan dimensi < 100 MB, aktifkan broadcast join agar tidak terjadi shuffle sama sekali. Untuk kunci skew tertentu, tambahkan akhiran acak `0..k-1` lalu agregasikan ulang.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Join antara `fact_klik` 2 miliar baris dan `dim_kampanye` 2 MB selesai 10x lebih cepat setelah diubah ke broadcast join tanpa shuffle jaringan. Latihan: tulis pola SQL key salting sederhana untuk agregasi kunci timpang.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada optimasi pemrosesan batch SQL/Spark di atas data lake.</p>

  <h4>Keterkaitan</h4>
  <p>Berlanjut langsung ke praktik pipeline ML dan ETL di Bab 13.</p>

  <h4>Kesalahan umum</h4>
  <p>Menaikkan jumlah node klaster secara terus-menerus untuk mengatasi job yang sebenarnya terhambat oleh satu kunci skew tunggal.</p>

  <p><strong>Sumber:</strong> <a href="https://docs.delta.io/">Delta Lake Docs</a>; <a href="https://iceberg.apache.org/docs/latest/">Apache Iceberg Docs</a>; <a href="https://hudi.apache.org/docs/table_types/">Apache Hudi Table & Query Types</a>.</p>

  </details>

  <details>
  <summary><h3>E. Pembersihan Berkas Yatim (Vacuum/Orphan Cleanup) dan Retensi</h3></summary>

  <p><strong>Brief:</strong> Pembersihan Berkas Yatim (Vacuum/Orphan Cleanup) dan Retensi — Menghapus berkas versi lama atau sisa job gagal agar biaya penyimpanan objek tidak terus membengkak tanpa guna.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 6E: Menghapus berkas versi lama atau sisa job gagal agar biaya penyimpanan objek tidak terus membengkak tanpa guna.</p>

  <h4>Poin bahasan</h4>
  <p>Peran retention window (mis. minimal 7 hari) demi melindungi pembaca aktif dan kapabilitas Time Travel sebelum penghapusan fisik permanen.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>`VACUUM`, orphan file cleanup, retention threshold, Time Travel trade-off.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tetapkan jendela retensi aman minimal melebihi durasi job batch terpanjang dan kebutuhan audit jangka pendek (umumnya 7–30 hari); jangan memaksa `retention = 0` di produksi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Penjadwalan pembersihan mingguan untuk berkas berumur di atas 14 hari pada tabel yang sering di-update menghemat 42% ruang penyimpanan objek tanpa memutus kueri aktif. Latihan: hitung keseimbangan retensi Time Travel terhadap biaya storage.</p>

  <h4>Batas Cakupan</h4>
  <p>Membahas kebersihan penyimpanan fisik format tabel terbuka.</p>

  <h4>Keterkaitan</h4>
  <p>Ditelusuri rinci per format pada Bab 8 (Delta), Bab 9 (Iceberg), dan Bab 10 (Hudi).</p>

  <h4>Kesalahan umum</h4>
  <p>Menjalankan penghapusan fisik paksa tanpa masa retensi saat pembaca sedang aktif sehingga kueri pengguna gagal dengan error file-not-found.</p>

  <p><strong>Sumber:</strong> <a href="https://docs.delta.io/">Delta Lake Docs</a>; <a href="https://iceberg.apache.org/docs/latest/">Apache Iceberg Docs</a>; <a href="https://hudi.apache.org/docs/table_types/">Apache Hudi Table & Query Types</a>.</p>

  </details>

</details>

<details>
<summary><h2>Bab 7: Delta Lake: Arsitektur Transaction Log dan Jaminan ACID</h2></summary>

<p><strong>Catatan:</strong> Membedah jantung Delta Lake yaitu `_delta_log`, protokol JSON/checkpoint, kontrol konkurensi optimistik, dan jaminan isolasi serializable.</p>

  <details>
  <summary><h3>A. Anatomi `_delta_log`: Commit JSON dan Parquet Checkpoint</h3></summary>

  <p><strong>Brief:</strong> Anatomi `_delta_log`: Commit JSON dan Parquet Checkpoint — Memahami bagaimana satu folder metadata berbasis berkas memberikan jaminan transaksi atomik di atas object storage.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 7A: Memahami bagaimana satu folder metadata berbasis berkas memberikan jaminan transaksi atomik di atas object storage.</p>

  <h4>Poin bahasan</h4>
  <p>Urutan berkas commit bernomor (`000000.json`, `000001.json`, ...), aksi `add`/`remove`/`metaData`/`protocol`, serta berkas checkpoint Parquet periodik tiap kelipatan commit.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>`_delta_log`, atomic commit, `add`/`remove` action, Parquet checkpoint.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Status tabel pada versi $v$ diperoleh dengan membaca checkpoint terakhir $\le v$ lalu memutar ulang (replay) delta JSON kecil sisanya hingga versi $v$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Setiap kali operasi `DELETE` atau `UPDATE` dijalankan, Delta Lake tidak langsung menghapus berkas fisik lama melainkan mencatat aksi `remove` dan `add` baru secara atomik di satu berkas JSON berikutnya. Latihan: gambarkan isi logika 3 commit berurutan (INSERT, UPDATE, DELETE).</p>

  <h4>Batas Cakupan</h4>
  <p>Merujuk langsung pada spesifikasi resmi Delta Lake Transaction Log Protocol.</p>

  <h4>Keterkaitan</h4>
  <p>Mendasari fitur Time Travel, DML, dan CDC di Bab 8.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghapus atau menyunting langsung berkas di dalam folder `_delta_log` secara manual sehingga seluruh riwayat konsistensi tabel rusak.</p>

  <p><strong>Sumber:</strong> <a href="https://docs.delta.io/">Delta Lake Docs</a>; <a href="https://delta.io/blog/2023-07-07-delta-lake-transaction-log-protocol/">Delta Lake Transaction Log Protocol</a>.</p>

  </details>

  <details>
  <summary><h3>B. Protokol Jaminan ACID dan Isolasi Snapshot/Serializable</h3></summary>

  <p><strong>Brief:</strong> Protokol Jaminan ACID dan Isolasi Snapshot/Serializable — Menjelaskan bagaimana pembaca selalu melihat tampilan konsisten meskipun banyak job menulis secara bersamaan.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 7B: Menjelaskan bagaimana pembaca selalu melihat tampilan konsisten meskipun banyak job menulis secara bersamaan.</p>

  <h4>Poin bahasan</h4>
  <p>Snapshot isolation untuk pembaca, optimis concurrency control (OCC) bagi penulis bersamaan, serta pencegahan pembacaan kotor (dirty reads).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>ACID, Snapshot Isolation, Optimistic Concurrency Control (OCC), WriteSerializable.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Saat dua penulis mencoba commit versi yang sama $v+1$, penulis kedua otomatis memeriksa konflik aksi `add`/`remove` terhadap commit pemenang; bila memodifikasi berkas disjoint (mis. partisi berbeda), retry otomatis berhasil.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Job streaming menambahkan partisi jam berjalan sementara job koreksi memperbarui data bulan lalu secara serentak tanpa saling menggagalkan berkat OCC pada tingkat partisi. Latihan: jelaskan kapan konflik konkuren menghasilkan error `ConcurrentAppendException`.</p>

  <h4>Batas Cakupan</h4>
  <p>Berfokus pada model transaksi resmi Delta Lake.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi perbandingan model konkurensi terhadap Iceberg dan Hudi di Bab 11.</p>

  <h4>Kesalahan umum</h4>
  <p>Membiarkan dua job batch yang berbeda menulis ke partisi dan rentang data persis sama secara paralel tanpa koordinasi.</p>

  <p><strong>Sumber:</strong> <a href="https://docs.delta.io/">Delta Lake Docs</a>; <a href="https://delta.io/blog/2023-07-07-delta-lake-transaction-log-protocol/">Delta Lake Transaction Log Protocol</a>.</p>

  </details>

  <details>
  <summary><h3>C. Unifikasi Pemrosesan Batch dan Streaming pada Satu Tabel</h3></summary>

  <p><strong>Brief:</strong> Unifikasi Pemrosesan Batch dan Streaming pada Satu Tabel — Menggunakan satu tabel Delta Lake yang sama sebagai sumber (source) sekaligus tujuan (sink) bagi pipeline batch maupun streaming.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 7C: Menggunakan satu tabel Delta Lake yang sama sebagai sumber (source) sekaligus tujuan (sink) bagi pipeline batch maupun streaming.</p>

  <h4>Poin bahasan</h4>
  <p>Pembacaan log commit secara berurutan sebagai aliran perubahan, jaminan exactly-once pada sink menggunakan checkpoint, serta penyederhanaan arsitektur Lambda.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Unified batch & streaming, checkpoint location, exactly-once sink, Lambda simplification.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pelacak streaming menyimpan nomor versi terakhir `_delta_log` yang sudah diproses; saat job dimulai ulang setelah gangguan, pembacaan dilanjutkan tepat dari versi berikutnya tanpa duplikat.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Tim mengganti dua pipeline terpisah (real-time dan koreksi malam) menjadi satu pipeline streaming Delta yang mampu dibaca SQL BI maupun job ML kapan saja. Latihan: petakan alur data masuk-keluar 1 tabel Delta terpadu.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada integrasi batch/streaming di lapisan penyimpanan Delta Lake.</p>

  <h4>Keterkaitan</h4>
  <p>Mendukung arsitektur Medallion modern pada Bab 12.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghapus direktori checkpoint streaming tanpa sengaja sehingga pipeline membaca ulang seluruh sejarah tabel dari versi 0.</p>

  <p><strong>Sumber:</strong> <a href="https://docs.delta.io/">Delta Lake Docs</a>; <a href="https://delta.io/blog/2023-07-07-delta-lake-transaction-log-protocol/">Delta Lake Transaction Log Protocol</a>.</p>

  </details>

  <details>
  <summary><h3>D. Protokol Pembaca/Penulis dan Table Features Modern</h3></summary>

  <p><strong>Brief:</strong> Protokol Pembaca/Penulis dan Table Features Modern — Mengelola kompatibilitas versi klien saat mengaktifkan fitur baru seperti Deletion Vectors atau Column Mapping.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 7D: Mengelola kompatibilitas versi klien saat mengaktifkan fitur baru seperti Deletion Vectors atau Column Mapping.</p>

  <h4>Poin bahasan</h4>
  <p>Konsep `minReaderVersion` dan `minWriterVersion`, evolusi menuju Table Features modular di protokol penulis modern, serta keselarasan multi-mesin.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Reader/Writer protocol version, Table Features, `delta-rs`, interoperability.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Sebelum mengaktifkan fitur baru pada tabel produksi, verifikasi bahwa seluruh mesin pembaca hilir (Spark, Trino, `delta-rs`, Flink) telah mendukung versi protokol atau Table Feature tersebut.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah organisasi mengaktifkan `Deletion Vectors` untuk mempercepat `DELETE`, lalu terlebih dahulu memutakhirkan konektor Trino agar pembaca SQL tetap berjalan mulus. Latihan: buat checklist verifikasi kompatibilitas sebelum upgrade protokol tabel.</p>

  <h4>Batas Cakupan</h4>
  <p>Merujuk langsung pada dokumentasi protokol transaksi Delta Lake.</p>

  <h4>Keterkaitan</h4>
  <p>Memastikan interoperabilitas ekosistem terbuka di Bab 11.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengaktifkan fitur penulis terbaru secara sepihak tanpa menguji apakah pembaca Python atau BI hilir sudah mendukungnya.</p>

  <p><strong>Sumber:</strong> <a href="https://docs.delta.io/">Delta Lake Docs</a>; <a href="https://delta.io/blog/2023-07-07-delta-lake-transaction-log-protocol/">Delta Lake Transaction Log Protocol</a>.</p>

  </details>

  <details>
  <summary><h3>E. Schema Enforcement dan Schema Evolution Terkontrol</h3></summary>

  <p><strong>Brief:</strong> Schema Enforcement dan Schema Evolution Terkontrol — Melindungi kualitas tabel dengan menolak data rusak secara default sekaligus memberi jalur aman saat skema memang harus berkembang.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 7E: Melindungi kualitas tabel dengan menolak data rusak secara default sekaligus memberi jalur aman saat skema memang harus berkembang.</p>

  <h4>Poin bahasan</h4>
  <p>Validasi tipe data dan nama kolom saat tulis (fail-fast), opsi eksplisit `mergeSchema` untuk penambahan kolom aman, serta risiko `overwriteSchema`.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Schema enforcement, `mergeSchema`, `overwriteSchema`, fail-fast validation.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Secara default, setiap penulisan dengan kolom tambahan tak dikenal atau ketidakcocokan tipe data ditolak sebelum satu pun berkas di-commit ke `_delta_log`.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Bug di aplikasi hulu keliru mengirim nominal transaksi bertipe teks; schema enforcement langsung menghentikan job sehingga data rusak tidak pernah masuk ke tabel produksi. Latihan: bedakan penggunaan aman `mergeSchema` vs `overwriteSchema`.</p>

  <h4>Batas Cakupan</h4>
  <p>Berfokus pada perlindungan skema di Delta Lake.</p>

  <h4>Keterkaitan</h4>
  <p>Berkaitan langsung dengan pengujian mutu dan kontrak data pada Bab 14.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengaktifkan `overwriteSchema` secara permanen pada pipeline otomatis harian sehingga perubahan tak sengaja memusnahkan kolom historis.</p>

  <p><strong>Sumber:</strong> <a href="https://docs.delta.io/">Delta Lake Docs</a>; <a href="https://delta.io/blog/2023-07-07-delta-lake-transaction-log-protocol/">Delta Lake Transaction Log Protocol</a>.</p>

  </details>

</details>

<details>
<summary><h2>Bab 8: Fitur Lanjutan Delta Lake: Time Travel, MERGE, CDC, dan OPTIMIZE</h2></summary>

<p><strong>Catatan:</strong> Mengoperasikan fitur produksi sehari-hari Delta Lake untuk audit historis, pembaruan upserts skala besar, Change Data Feed, dan pemeliharaan fisik.</p>

  <details>
  <summary><h3>A. Time Travel, Audit Versi, dan Pemulihan (`RESTORE`)</h3></summary>

  <p><strong>Brief:</strong> Time Travel, Audit Versi, dan Pemulihan (`RESTORE`) — Menjelajahi status historis tabel berdasarkan nomor versi atau timestamp untuk audit, reproduksibilitas ML, dan pemulihan cepat.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 8A: Menjelajahi status historis tabel berdasarkan nomor versi atau timestamp untuk audit, reproduksibilitas ML, dan pemulihan cepat.</p>

  <h4>Poin bahasan</h4>
  <p>Sintaks `VERSION AS OF` / `TIMESTAMP AS OF`, perintah `DESCRIBE HISTORY`, serta `RESTORE TABLE` untuk membatalkan kesalahan tulis tanpa pemulihan backup manual.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Time Travel, `DESCRIBE HISTORY`, `RESTORE TABLE`, ML reproducibility.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Setiap pelatihan model ML mencatat nomor versi Delta tabel fitur (`delta_version = 142`) sehingga eksperimen dapat direproduksi persis kapan saja selama berada dalam masa retensi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Kesalahan filter pada job `DELETE` menghapus 5% baris pelanggan aktif; operator mengembalikan keadaan bersih dalam hitungan detik menggunakan `RESTORE TABLE dim_pelanggan TO VERSION AS OF 87`. Latihan: tulis kueri membandingkan selisih baris antar 2 versi.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada kemampuan bawaan Time Travel Delta Lake.</p>

  <h4>Keterkaitan</h4>
  <p>Sangat berguna untuk tata kelola reproduksibilitas ML pada Bab 13.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengharapkan Time Travel tetap bekerja untuk versi 6 bulan lalu padahal job `VACUUM` sudah menghapus berkas fisiknya setiap 7 hari.</p>

  <p><strong>Sumber:</strong> <a href="https://docs.delta.io/">Delta Lake Docs</a>; <a href="https://delta.io/blog/2023-07-07-delta-lake-transaction-log-protocol/">Delta Lake Transaction Log Protocol</a>.</p>

  </details>

  <details>
  <summary><h3>B. Operasi DML: `MERGE INTO` untuk Upsert dan SCD Tipe 2</h3></summary>

  <p><strong>Brief:</strong> Operasi DML: `MERGE INTO` untuk Upsert dan SCD Tipe 2 — Menjalankan pembaruan, penyisipan, dan penghapusan bersyarat dalam satu transaksi atomik yang aman diulang.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 8B: Menjalankan pembaruan, penyisipan, dan penghapusan bersyarat dalam satu transaksi atomik yang aman diulang.</p>

  <h4>Poin bahasan</h4>
  <p>Pola `WHEN MATCHED THEN UPDATE`, `WHEN NOT MATCHED THEN INSERT`, `WHEN NOT MATCHED BY SOURCE`, dan strategi memangkas pindaian dengan kondisi partisi eksplisit.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>`MERGE INTO`, upsert, SCD Tipe 2, partition pruning predicate.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Selalu tambahkan kondisi filter partisi pada klausa `ON` (mis. `target.tgl >= current_date() - 7`) agar Delta Lake tidak memindai seluruh sejarah tabel saat melakukan upsert data terbaru.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Proses pemuatan harian 5 juta perubahan profil pelanggan menggunakan satu perintah `MERGE` atomik sehingga tidak ada status setengah diperbarui yang terlihat oleh analis. Latihan: tulis pernyataan `MERGE` untuk menangani insert, update, dan soft-delete.</p>

  <h4>Batas Cakupan</h4>
  <p>Membahas sintaks dan optimasi DML SQL pada Delta Lake.</p>

  <h4>Keterkaitan</h4>
  <p>Berpasangan erat dengan pola ELT idempotent dan SCD pada Bab 12.</p>

  <h4>Kesalahan umum</h4>
  <p>Menjalankan `MERGE` tanpa filter tanggal pada target tabel terpartisi puluhan terabita sehingga seluruh berkas fisik dipindai dan ditulis ulang.</p>

  <p><strong>Sumber:</strong> <a href="https://docs.delta.io/">Delta Lake Docs</a>; <a href="https://delta.io/blog/2023-07-07-delta-lake-transaction-log-protocol/">Delta Lake Transaction Log Protocol</a>.</p>

  </details>

  <details>
  <summary><h3>C. Change Data Feed (CDF) untuk Propagasi Perubahan Inkremental</h3></summary>

  <p><strong>Brief:</strong> Change Data Feed (CDF) untuk Propagasi Perubahan Inkremental — Menangkap baris mana saja yang disisipkan, diperbarui (nilai sebelum dan sesudah), atau dihapus sejak versi tertentu.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 8C: Menangkap baris mana saja yang disisipkan, diperbarui (nilai sebelum dan sesudah), atau dihapus sejak versi tertentu.</p>

  <h4>Poin bahasan</h4>
  <p>Pengaktifan `delta.enableChangeDataFeed`, pembacaan kolom metadata (`_change_type`, `_commit_version`, `_commit_timestamp`), dan pembangunan pipeline hilir hemat biaya.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Change Data Feed (CDF), `_change_type` (`insert`, `update_preimage`, `update_postimage`, `delete`).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Daripada memindai ulang seluruh tabel Silver setiap jam untuk memperbarui tabel Gold, baca hanya keluaran CDF antara `last_version + 1` dan versi terbaru.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Alur pembaruan skor risiko dan indeks pencarian internal membaca CDF tabel nasabah sehingga pemrosesan turun dari 40 menit menjadi di bawah 2 menit. Latihan: petakan perubahan CDF ke pembaruan tabel agregat.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada kapabilitas CDC bawaan Delta Lake.</p>

  <h4>Keterkaitan</h4>
  <p>Mengurangi beban pemrosesan lapisan Silver-to-Gold di arsitektur Medallion Bab 12.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa memperhitungkan nilai `update_preimage` sehingga kueri pemrosesan hilir keliru menghitung perubahan sebagai baris duplikat baru.</p>

  <p><strong>Sumber:</strong> <a href="https://docs.delta.io/">Delta Lake Docs</a>; <a href="https://delta.io/blog/2023-07-07-delta-lake-transaction-log-protocol/">Delta Lake Transaction Log Protocol</a>.</p>

  </details>

  <details>
  <summary><h3>D. Deletion Vectors untuk Penghapusan dan Pembaruan Cepat</h3></summary>

  <p><strong>Brief:</strong> Deletion Vectors untuk Penghapusan dan Pembaruan Cepat — Mengurangi amplifikasi tulis dengan menandai baris terhapus pada berkas bitmap ringan alih-alih langsung menulis ulang berkas Parquet penuh.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 8D: Mengurangi amplifikasi tulis dengan menandai baris terhapus pada berkas bitmap ringan alih-alih langsung menulis ulang berkas Parquet penuh.</p>

  <h4>Poin bahasan</h4>
  <p>Cara kerja write-on-delete ringan (Roaring Bitmap), penerapan saat baca (merge-on-read), dan pemadatan kembali saat `OPTIMIZE` dijalankan.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Deletion Vectors, write amplification, merge-on-read, background cleanup.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bila penghapusan hanya menyentuh 0,5% baris dari berkas Parquet 500 MB, Deletion Vector cukup menulis bitmap kecil alih-alih menggandakan 500 MB berkas baru.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Permintaan penghapusan data pribadi sporadis harian (UU PDP) menjadi jauh lebih cepat dan hemat komputasi berkat Deletion Vectors. Latihan: bandingkan jumlah byte yang ditulis dengan dan tanpa Deletion Vectors.</p>

  <h4>Batas Cakupan</h4>
  <p>Berfokus pada fitur modern Delta Lake protocol.</p>

  <h4>Keterkaitan</h4>
  <p>Menyederhanakan perbandingan mekanisme MoR Delta terhadap Hudi (Bab 10) dan Iceberg (Bab 9).</p>

  <h4>Kesalahan umum</h4>
  <p>Membiarkan bitmap penghapusan menumpuk sangat banyak tanpa pernah menjalankan `OPTIMIZE` berkala untuk memadatkan ulang berkas dasar.</p>

  <p><strong>Sumber:</strong> <a href="https://docs.delta.io/">Delta Lake Docs</a>; <a href="https://delta.io/blog/2023-07-07-delta-lake-transaction-log-protocol/">Delta Lake Transaction Log Protocol</a>.</p>

  </details>

  <details>
  <summary><h3>E. Pemeliharaan Terjadwal: `OPTIMIZE`, `ZORDER`, dan `VACUUM`</h3></summary>

  <p><strong>Brief:</strong> Pemeliharaan Terjadwal: `OPTIMIZE`, `ZORDER`, dan `VACUUM` — Menyusun runbook operasional rutin agar performa baca dan biaya penyimpanan Delta Lake tetap optimal jangka panjang.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 8E: Menyusun runbook operasional rutin agar performa baca dan biaya penyimpanan Delta Lake tetap optimal jangka panjang.</p>

  <h4>Poin bahasan</h4>
  <p>Ritme harian/mingguan pemadatan berkas, pengecekan `DRY RUN` sebelum `VACUUM`, serta pemantauan ukuran rata-rata berkas dan jumlah commit sejak checkpoint terakhir.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>`OPTIMIZE`, `ZORDER BY`, `VACUUM DRY RUN`, maintenance SLA.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Selalu jalankan `VACUUM nama_tabel RETAIN 168 HOURS DRY RUN` terlebih dahulu pada saat menguji aturan retensi baru untuk melihat daftar berkas yang akan dihapus.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Runbook produksi memadatkan partisi H-0 setiap malam, menerapkan Z-Order mingguan pada partisi panas, dan menjalankan `VACUUM` 7 hari setiap Minggu dini hari. Latihan: susun jadwal pemeliharaan 3 tingkat untuk tabel transaksi harian.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada operasional pemeliharaan produksi Delta Lake.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi tata kelola biaya penyimpanan dan komputasi pada Bab 16.</p>

  <h4>Kesalahan umum</h4>
  <p>Menjalankan `VACUUM` berulang kali dengan retensi terlalu pendek saat pipeline backfill panjang masih membaca snapshot versi lama.</p>

  <p><strong>Sumber:</strong> <a href="https://docs.delta.io/">Delta Lake Docs</a>; <a href="https://delta.io/blog/2023-07-07-delta-lake-transaction-log-protocol/">Delta Lake Transaction Log Protocol</a>.</p>

  </details>

</details>

<details>
<summary><h2>Bab 9: Apache Iceberg: Open Table Format Multi-Mesin</h2></summary>

<p><strong>Catatan:</strong> Membedah arsitektur metadata berlapis Apache Iceberg yang dirancang untuk skala petabita, hidden partitioning, dan interoperabilitas lintas mesin SQL.</p>

  <details>
  <summary><h3>A. Hierarki Metadata Iceberg: Catalog, Metadata File, Manifest List, Manifest</h3></summary>

  <p><strong>Brief:</strong> Hierarki Metadata Iceberg: Catalog, Metadata File, Manifest List, Manifest — Memahami arsitektur pohon metadata bertingkat yang mengeliminasi kebutuhan operasi `LIST` direktori lambat di object storage.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 9A: Memahami arsitektur pohon metadata bertingkat yang mengeliminasi kebutuhan operasi `LIST` direktori lambat di object storage.</p>

  <h4>Poin bahasan</h4>
  <p>Peran pointer atomik di Catalog (REST/Hive/Glue/Nessie), JSON metadata file, Avro manifest list (rentang partisi), dan manifest file (daftar data file + statistik per kolom).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Iceberg Catalog, metadata.json, manifest list, manifest file, atomic pointer swap.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Saat kueri memfilter tanggal, mesin cukup membaca metadata JSON → manifest list → hanya manifest yang cocok → hanya berkas Parquet relevan. Total I/O pemangkasan tidak tergantung pada ukuran total tabel.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Tabel klik berskala 5 petabita di Iceberg tetap dapat merencanakan kueri 1 hari dalam hitungan milidetik tanpa memindai jutaan daftar berkas. Latihan: gambar pohon 4 lapis metadata Iceberg untuk 2 snapshot berurutan.</p>

  <h4>Batas Cakupan</h4>
  <p>Merujuk langsung pada dokumentasi resmi Apache Iceberg.</p>

  <h4>Keterkaitan</h4>
  <p>Dibandingkan langsung terhadap arsitektur `_delta_log` Delta (Bab 7) dan timeline Hudi (Bab 10).</p>

  <h4>Kesalahan umum</h4>
  <p>Memilih catalog tanpa dukungan compare-and-swap atomik sehingga dua penulis bersamaan berisiko menimpa pointer snapshot.</p>

  <p><strong>Sumber:</strong> <a href="https://iceberg.apache.org/docs/latest/">Apache Iceberg Docs</a>.</p>

  </details>

  <details>
  <summary><h3>B. Hidden Partitioning dan Partition Evolution Tanpa Tulis Ulang</h3></summary>

  <p><strong>Brief:</strong> Hidden Partitioning dan Partition Evolution Tanpa Tulis Ulang — Membebaskan pengguna SQL dari kewajiban menambahkan kolom turunan partisi atau filter khusus di setiap kueri.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 9B: Membebaskan pengguna SQL dari kewajiban menambahkan kolom turunan partisi atau filter khusus di setiap kueri.</p>

  <h4>Poin bahasan</h4>
  <p>Transformasi partisi deklaratif (`year`, `month`, `day`, `hour`, `bucket`, `truncate`), serta kemampuan mengubah aturan partisi tabel seiring pertumbuhan data tanpa memindahkan berkas lama.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Hidden partitioning, partition transform, partition evolution, query simplicity.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pengguna cukup menulis `WHERE event_ts >= '2026-01-01'`; Iceberg otomatis menerapkan transformasi partisi dan memangkas berkas tanpa membutuhkan kolom tambahan `event_date`.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Tabel yang awalnya dipartisi bulanan berkembang 20x lipat; tim mengubah spesifikasi partisi menjadi harian mulai bulan depan sementara data lama tetap terbaca utuh tanpa migrasi ulang. Latihan: tentukan transformasi partisi optimal untuk 3 jenis kolom.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada fitur unggulan Apache Iceberg.</p>

  <h4>Keterkaitan</h4>
  <p>Menyelesaikan langsung keterbatasan partisi direktori Hive di Bab 4.</p>

  <h4>Kesalahan umum</h4>
  <p>Membuat kolom string tanggal manual terpisah seperti di Hive sehingga analis yang lupa memfilter kolom tersebut memicu full scan mahal.</p>

  <p><strong>Sumber:</strong> <a href="https://iceberg.apache.org/docs/latest/">Apache Iceberg Docs</a>.</p>

  </details>

  <details>
  <summary><h3>C. Schema Evolution Aman Berbasis Field ID Unik</h3></summary>

  <p><strong>Brief:</strong> Schema Evolution Aman Berbasis Field ID Unik — Memastikan operasi rename, tambah, hapus, dan reorder kolom berlangsung murni di level metadata tanpa menyentuh berkas data fisik.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 9C: Memastikan operasi rename, tambah, hapus, dan reorder kolom berlangsung murni di level metadata tanpa menyentuh berkas data fisik.</p>

  <h4>Poin bahasan</h4>
  <p>Penggunaan integer ID persisten per kolom (bukan nama teks atau indeks posisi), mencegah kolom zombie muncul kembali saat nama lama dipakai ulang.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Field ID tracking, safe rename, column reorder, zombie column prevention.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jika kolom `a` (ID 1) dihapus lalu kolom baru bernama `a` (ID 4) ditambahkan, data lama ID 1 tidak pernah tertukar dengan kolom baru ID 4.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Tim produk mengganti nama `cust_id` menjadi `customer_id` di tabel produksi 80 TB secara instan tanpa menulis ulang satu megabita pun berkas Parquet. Latihan: jelaskan perbedaan pelacakan kolom berbasis nama vs Field ID.</p>

  <h4>Batas Cakupan</h4>
  <p>Berfokus pada spesifikasi evolusi skema Apache Iceberg.</p>

  <h4>Keterkaitan</h4>
  <p>Mengatasi risiko skema yang diidentifikasi di Bab 5.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghindari evolusi skema Iceberg dan malah menulis ulang seluruh tabel setiap kali ada perubahan nama kolom kecil.</p>

  <p><strong>Sumber:</strong> <a href="https://iceberg.apache.org/docs/latest/">Apache Iceberg Docs</a>.</p>

  </details>

  <details>
  <summary><h3>D. Copy-on-Write vs Merge-on-Read (Position & Equality Deletes)</h3></summary>

  <p><strong>Brief:</strong> Copy-on-Write vs Merge-on-Read (Position & Equality Deletes) — Memilih strategi pembaruan baris di Iceberg sesuai rasio frekuensi baca analitik terhadap frekuensi update/CDC.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 9D: Memilih strategi pembaruan baris di Iceberg sesuai rasio frekuensi baca analitik terhadap frekuensi update/CDC.</p>

  <h4>Poin bahasan</h4>
  <p>Copy-on-Write (tulis ulang berkas cepat baca), Position Delete Files (tandai nomor baris+path), dan Equality Delete Files (tandai nilai kunci tanpa baca awal).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>CoW vs MoR, position delete file, equality delete file, read amplification.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan Equality Delete untuk ingesti streaming CDC berkecepatan tinggi, lalu padatkan secara berkala menjadi berkas dasar bersih agar pembaca BI tidak menanggung beban merge besar.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pipeline Flink menulis pembaruan status pesanan ke Iceberg memakai equality delete agar latensi tulis tetap rendah, sementara compaction tiap jam menjaga performa Trino. Latihan: pilih mode hapus terbaik untuk batch malam vs streaming.</p>

  <h4>Batas Cakupan</h4>
  <p>Mengacu pada arsitektur pembaruan baris Iceberg v2.</p>

  <h4>Keterkaitan</h4>
  <p>Dibandingkan langsung dengan mekanisme CoW/MoR Hudi pada Bab 10.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengakumulasi ribuan equality delete files tanpa jadwal compaction sehingga kueri SQL analitik melambat drastis.</p>

  <p><strong>Sumber:</strong> <a href="https://iceberg.apache.org/docs/latest/">Apache Iceberg Docs</a>.</p>

  </details>

  <details>
  <summary><h3>E. Branching, Tagging, dan Pemeliharaan Snapshot Iceberg</h3></summary>

  <p><strong>Brief:</strong> Branching, Tagging, dan Pemeliharaan Snapshot Iceberg — Menerapkan alur kerja mirip Git (Write-Audit-Publish) pada data lake untuk memastikan hanya data teruji yang terlihat oleh pengguna bisnis.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 9E: Menerapkan alur kerja mirip Git (Write-Audit-Publish) pada data lake untuk memastikan hanya data teruji yang terlihat oleh pengguna bisnis.</p>

  <h4>Poin bahasan</h4>
  <p>Pembuatan branch pengujian sementara, tagging rilis akhir bulan untuk audit, kedaluwarsa snapshot (`expire_snapshots`), dan pembersihan berkas yatim.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Branching & tagging, Write-Audit-Publish (WAP), `expire_snapshots`, orphan files.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Alur WAP: (1) tulis data baru ke branch `staging`; (2) jalankan uji kualitas otomatis; (3) hanya bila seluruh uji `PASS`, lakukan fast-forward merge ke branch `main`.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Laporan penutupan akhir tahun diberi tag `fy-2026-final` agar tetap terlindungi dari pembersihan rutin sementara branch harian dibersihkan otomatis tiap minggu. Latihan: rancang SOP rilis tabel bulanan berbasis WAP.</p>

  <h4>Batas Cakupan</h4>
  <p>Berfokus pada fitur tata kelola snapshot Iceberg.</p>

  <h4>Keterkaitan</h4>
  <p>Menunjang pengujian mutu otomatis pada Bab 14.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa menjalankan `expire_snapshots` secara rutin sehingga tumpukan manifest dan berkas lama memenuhi kapasitas object storage.</p>

  <p><strong>Sumber:</strong> <a href="https://iceberg.apache.org/docs/latest/">Apache Iceberg Docs</a>.</p>

  </details>

</details>

<details>
<summary><h2>Bab 10: Apache Hudi: Upsert Cepat, Record Index, dan Mode CoW/MoR</h2></summary>

<p><strong>Catatan:</strong> Mempelajari kekuatan unik Apache Hudi untuk ingesti CDC frekuensi tinggi, pembacaan inkremental, dan kontrol pemeliharaan terpadu.</p>

  <details>
  <summary><h3>A. Arsitektur Timeline Hudi, File Groups, dan Indeks Kunci</h3></summary>

  <p><strong>Brief:</strong> Arsitektur Timeline Hudi, File Groups, dan Indeks Kunci — Memahami bagaimana Hudi melacak setiap aksi commit, compaction, dan rollback beserta penempatan pembaruan langsung ke file group.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 10A: Memahami bagaimana Hudi melacak setiap aksi commit, compaction, dan rollback beserta penempatan pembaruan langsung ke file group.</p>

  <h4>Poin bahasan</h4>
  <p>Timeline instan berstempel waktu, konsep file group dan file slice, serta peran record key dan index (Bloom, Bucket, Record Level Index) untuk menemukan berkas target.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Hudi timeline, file group, file slice, record key, Bloom/Bucket Index.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Saat menerima update pada `order_id`, indeks Hudi langsung memetakan ID tersebut ke file group spesifik sehingga tidak perlu memindai seluruh partisi untuk mencari baris lama.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pengolahan ulang mutasi status pengiriman logistik 10 juta baris per jam selesai jauh lebih cepat berkat Bucket Index deterministik tanpa shuffle pencari berkas. Latihan: jelaskan perbedaan file group dan file slice.</p>

  <h4>Batas Cakupan</h4>
  <p>Merujuk langsung pada dokumentasi resmi Apache Hudi Table & Query Types.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi pembahasan Delta (Bab 7–8) dan Iceberg (Bab 9).</p>

  <h4>Kesalahan umum</h4>
  <p>Memilih record key yang tidak unik atau berubah-ubah seiring waktu sehingga operasi upsert gagal menggabungkan catatan yang sama.</p>

  <p><strong>Sumber:</strong> <a href="https://hudi.apache.org/docs/table_types/">Apache Hudi Table & Query Types</a>.</p>

  </details>

  <details>
  <summary><h3>B. Copy-on-Write (CoW) vs Merge-on-Read (MoR) di Hudi</h3></summary>

  <p><strong>Brief:</strong> Copy-on-Write (CoW) vs Merge-on-Read (MoR) di Hudi — Menentukan tipe tabel Hudi terbaik berdasarkan kompromi latensi tulis, write amplification, dan kecepatan baca analitik.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 10B: Menentukan tipe tabel Hudi terbaik berdasarkan kompromi latensi tulis, write amplification, dan kecepatan baca analitik.</p>

  <h4>Poin bahasan</h4>
  <p>CoW (hanya Parquet, tulis ulang sinkron, baca paling cepat) terhadap MoR (base Parquet + delta Avro, tulis sangat cepat, memerlukan compaction berkala).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Copy-on-Write (CoW), Merge-on-Read (MoR), delta log Avro, write amplification.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan CoW untuk tabel dimensi/referensi atau batch harian yang dominan dibaca; gunakan MoR untuk tabel yang menerima update/CDC tiap menit agar biaya tulis tetap rendah.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Skenario e-commerce yang memperbarui jutaan status keranjang belanja memilih MoR untuk menekan amplifikasi tulis, lalu menjalankan compaction asinkron agar pembaca SQL tetap cepat. Latihan: bandingkan CoW vs MoR pada 4 metrik operasional.</p>

  <h4>Batas Cakupan</h4>
  <p>Mengacu langsung pada dokumentasi tipe tabel Apache Hudi.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi dasar evaluasi pemilihan format tabel di Bab 11.</p>

  <h4>Kesalahan umum</h4>
  <p>Memilih tipe CoW untuk ingesti upsert tiap 30 detik sehingga job terus menulis ulang berkas Parquet penuh dan tertinggal jauh.</p>

  <p><strong>Sumber:</strong> <a href="https://hudi.apache.org/docs/table_types/">Apache Hudi Table & Query Types</a>.</p>

  </details>

  <details>
  <summary><h3>C. Tiga Jenis Kueri Hudi: Snapshot, Read-Optimized, dan Incremental</h3></summary>

  <p><strong>Brief:</strong> Tiga Jenis Kueri Hudi: Snapshot, Read-Optimized, dan Incremental — Memilih mode baca yang sesuai dengan kebutuhan kesegaran data dan anggaran latensi tiap konsumen hilir.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 10C: Memilih mode baca yang sesuai dengan kebutuhan kesegaran data dan anggaran latensi tiap konsumen hilir.</p>

  <h4>Poin bahasan</h4>
  <p>Snapshot query (paling segar, gabung base + log di MoR), Read-Optimized query (hanya base Parquet tercepat), dan Incremental/CDC query (hanya perubahan sejak instan tertentu).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Snapshot query, Read-Optimized query, Incremental query, CDC before/after image.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk pelatihan ML massal yang tidak butuh data menit terakhir, gunakan Read-Optimized query di tabel MoR guna menghindari beban penggabungan log Avro saat baca.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pipeline hilir menarik hanya catatan yang berubah sejak commit `20261217120000` menggunakan Incremental Query sehingga tidak perlu memindai seluruh isi tabel. Latihan: pasangkan 3 mode kueri Hudi dengan 3 jenis pengguna data.</p>

  <h4>Batas Cakupan</h4>
  <p>Berfokus pada antarmuka pembacaan resmi Apache Hudi.</p>

  <h4>Keterkaitan</h4>
  <p>Berkaitan langsung dengan efisiensi pipeline fitur ML di Bab 13.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira kueri Read-Optimized pada tabel MoR menampilkan pembaruan delta terbaru yang belum melalui proses compaction.</p>

  <p><strong>Sumber:</strong> <a href="https://hudi.apache.org/docs/table_types/">Apache Hudi Table & Query Types</a>.</p>

  </details>

  <details>
  <summary><h3>D. Layanan Tabel Hudi: Compaction, Clustering, dan Cleaning</h3></summary>

  <p><strong>Brief:</strong> Layanan Tabel Hudi: Compaction, Clustering, dan Cleaning — Menjaga kesehatan penyimpanan dan performa baca Hudi melalui konfigurasi layanan tabel sinkron maupun asinkron.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 10D: Menjaga kesehatan penyimpanan dan performa baca Hudi melalui konfigurasi layanan tabel sinkron maupun asinkron.</p>

  <h4>Poin bahasan</h4>
  <p>Compaction (gabung delta Avro ke Parquet baru di MoR), Clustering (optimasi ukuran berkas dan pengurutan), serta Cleaning (hapus file slice lama di luar kebijakan retensi).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Compaction plan, async table service, clustering, cleaner policy.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pisahkan job penulisan streaming dari job compaction/clustering asinkron agar lonjakan pemadatan tidak mengganggu SLA latensi ingesti data masuk.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Strategi compaction agresif hanya pada 24 jam terakhir memastikan kueri Read-Optimized tetap segar sekaligus menghemat komputasi untuk partisi historis lama. Latihan: rancang kebijakan cleaning untuk menyimpan maksimal 10 commit terakhir.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada layanan tabel bawaan Apache Hudi.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi pembahasan pemeliharaan data lake Bab 6.</p>

  <h4>Kesalahan umum</h4>
  <p>Menonaktifkan layanan cleaning sehingga puluhan versi file slice lama menumpuk dan melipatgandakan tagihan penyimpanan objek.</p>

  <p><strong>Sumber:</strong> <a href="https://hudi.apache.org/docs/table_types/">Apache Hudi Table & Query Types</a>.</p>

  </details>

  <details>
  <summary><h3>E. Time Travel dan Savepoints untuk Perlindungan Audit</h3></summary>

  <p><strong>Brief:</strong> Time Travel dan Savepoints untuk Perlindungan Audit — Menjaga titik pemulihan permanen bagi laporan penting atau dataset pelatihan agar tidak terhapus oleh pembersihan rutin.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 10E: Menjaga titik pemulihan permanen bagi laporan penting atau dataset pelatihan agar tidak terhapus oleh pembersihan rutin.</p>

  <h4>Poin bahasan</h4>
  <p>Pemanfaatan instant timestamp historis, mekanisme Savepoint untuk mengunci snapshot spesifik dari cleaner, dan prosedur rollback commit gagal.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Savepoint, timeline rollback, Time Travel query.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Sebelum menjalankan migrasi skema besar pada tabel inti, buat Savepoint agar seluruh berkas pendukung kondisi saat itu terlindungi dari kebijakan cleaner otomatis.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Tim sains data mengunci savepoint dataset akhir kuartal sehingga evaluasi ulang audit model risiko 6 bulan kemudian tetap mengakses baris identik. Latihan: susun prosedur pembuatan savepoint dan rollback darurat.</p>

  <h4>Batas Cakupan</h4>
  <p>Berfokus pada mekanisme keamanan snapshot Apache Hudi.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup blok pembahasan tiga format tabel terbuka sebelum perbandingan menyeluruh di Bab 11.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengandalkan retention timeline default untuk audit tahunan tanpa memasang savepoint eksplisit.</p>

  <p><strong>Sumber:</strong> <a href="https://hudi.apache.org/docs/table_types/">Apache Hudi Table & Query Types</a>.</p>

  </details>

</details>

<details>
<summary><h2>Bab 11: Perbandingan Teknis: Delta Lake vs Apache Iceberg vs Apache Hudi</h2></summary>

<p><strong>Catatan:</strong> Menyintesis kelebihan, keterbatasan, dan kesesuaian ekosistem dari tiga format tabel lakehouse terbuka terkemuka sebagai dasar keputusan arsitektur.</p>

  <details>
  <summary><h3>A. Perbandingan Arsitektur Metadata dan Kontrol Konkurensi</h3></summary>

  <p><strong>Brief:</strong> Perbandingan Arsitektur Metadata dan Kontrol Konkurensi — Membandingkan rancangan log transaksi JSON Delta, pohon manifest Iceberg, dan timeline file-group Hudi secara objektif.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 11A: Membandingkan rancangan log transaksi JSON Delta, pohon manifest Iceberg, dan timeline file-group Hudi secara objektif.</p>

  <h4>Poin bahasan</h4>
  <p>Kompleksitas perencanaan kueri pada skala ekstrem, kebutuhan catalog eksternal, perilaku optimis concurrency control, dan ketahanan terhadap banyak penulis paralel.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Transaction log vs manifest tree vs timeline; OCC conflict granularity.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Evaluasi pada tiga ukuran: kecepatan perencanaan kueri jutaan berkas, kemudahan inspeksi manual log metadata, serta perilaku retry saat banyak job menulis bersamaan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Perusahaan dengan ribuan kueri Trino lintas jutaan berkas condong pada pohon manifest Iceberg, sementara ekosistem Spark intensif sering nyaman dengan `_delta_log` Delta Lake. Latihan: buat ringkasan perbandingan 3 arsitektur metadata.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada perbandingan arsitektural objektif tanpa bias vendor tunggal.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan materi teknis spesifik dari Bab 7–10.</p>

  <h4>Kesalahan umum</h4>
  <p>Memilih format tabel semata karena tren populer tanpa menguji kesesuaian dukungan baca/tulis pada seluruh mesin di organisasi.</p>

  <p><strong>Sumber:</strong> <a href="https://docs.delta.io/">Delta Lake Docs</a>; <a href="https://iceberg.apache.org/docs/latest/">Apache Iceberg Docs</a>; <a href="https://hudi.apache.org/docs/table_types/">Apache Hudi Table & Query Types</a>.</p>

  </details>

  <details>
  <summary><h3>B. Perbandingan Kinerja Ingesti CDC, Upsert, dan Compaction</h3></summary>

  <p><strong>Brief:</strong> Perbandingan Kinerja Ingesti CDC, Upsert, dan Compaction — Menilai kecocokan tiap format untuk beban kerja pembaruan intensif versus analitik baca dominan.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 11B: Menilai kecocokan tiap format untuk beban kerja pembaruan intensif versus analitik baca dominan.</p>

  <h4>Poin bahasan</h4>
  <p>Keunggulan indeks tulis dan MoR bawaan Hudi, fleksibilitas Deletion Vectors Delta, serta posisi/equality deletes Iceberg.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Write latency, read latency, index lookup, compaction overhead.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Uji benchmark internal memakai rasio baca:tulis nyata (mis. 80:20 untuk analitik, 20:80 untuk CDC cepat) di atas sampel volume representatif.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Tim yang menyerap CDC database operasional tiap 1 menit membandingkan Hudi MoR terhadap Delta Deletion Vectors dan Iceberg equality deletes sebelum menetapkan standar. Latihan: susun skenario uji benchmark 4 kasus.</p>

  <h4>Batas Cakupan</h4>
  <p>Membahas evaluasi teknis format tabel lakehouse.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi pedoman langsung pemilihan format pada proyek industri Bab 17–18.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengambil angka benchmark vendor di internet sebagai kebenaran mutlak tanpa menguji pola data dan ukuran berkas milik sendiri.</p>

  <p><strong>Sumber:</strong> <a href="https://docs.delta.io/">Delta Lake Docs</a>; <a href="https://iceberg.apache.org/docs/latest/">Apache Iceberg Docs</a>; <a href="https://hudi.apache.org/docs/table_types/">Apache Hudi Table & Query Types</a>.</p>

  </details>

  <details>
  <summary><h3>C. Interoperabilitas Multi-Mesin dan Ekosistem Katalog</h3></summary>

  <p><strong>Brief:</strong> Interoperabilitas Multi-Mesin dan Ekosistem Katalog — Memeriksa kematangan dukungan baca-tulis di Spark, Flink, Trino, Presto, DuckDB, dan ekosistem Python.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 11C: Memeriksa kematangan dukungan baca-tulis di Spark, Flink, Trino, Presto, DuckDB, dan ekosistem Python.</p>

  <h4>Poin bahasan</h4>
  <p>Kesesuaian spesifikasi terbuka, peran katalog terpadu (Iceberg REST Catalog, Unity Catalog, AWS Glue), serta risiko fitur vendor tertutup.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Multi-engine support, REST Catalog, vendor lock-in avoidance.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pastikan seluruh fitur kritis (Time Travel, DML, schema evolution) bekerja pada versi stabil semua mesin konsumen utama, bukan hanya pada satu mesin penulis.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Organisasi dengan kombinasi Spark (ETL), Flink (streaming), dan Trino (BI) memprioritaskan format dengan interoperabilitas baca-tulis paling seragam di ketiga mesin tersebut. Latihan: isi matriks kompatibilitas untuk stack tim Anda.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada keterbukaan ekosistem data lakehouse.</p>

  <h4>Keterkaitan</h4>
  <p>Berpasangan dengan strategi tata kelola akses Bab 15.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengaktifkan fitur khusus vendor tunggal yang mengunci tabel sehingga mesin sumber terbuka lain gagal membacanya.</p>

  <p><strong>Sumber:</strong> <a href="https://docs.delta.io/">Delta Lake Docs</a>; <a href="https://iceberg.apache.org/docs/latest/">Apache Iceberg Docs</a>; <a href="https://hudi.apache.org/docs/table_types/">Apache Hudi Table & Query Types</a>.</p>

  </details>

  <details>
  <summary><h3>D. Strategi Konversi dan Migrasi Antar Format Tabel Terbuka</h3></summary>

  <p><strong>Brief:</strong> Strategi Konversi dan Migrasi Antar Format Tabel Terbuka — Mengurangi risiko salah pilih arsitektur di awal melalui teknik migrasi metadata in-place dan lapisan kompatibilitas.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 11D: Mengurangi risiko salah pilih arsitektur di awal melalui teknik migrasi metadata in-place dan lapisan kompatibilitas.</p>

  <h4>Poin bahasan</h4>
  <p>Konversi Parquet polos ke Iceberg/Delta tanpa menyalin ulang data fisik, dukungan metadata lintas format (seperti UniForm/XTable), dan pengujian paritas hasil.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>In-place migration, metadata translation layer, zero-copy conversion.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah aman: (1) daftarkan metadata format target menunjuk ke berkas Parquet yang sudah ada; (2) jalankan perbandingan jumlah baris dan checksum; (3) alihkan pembaca satu per satu.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Tim berhasil memigrasikan tabel Parquet Hive 150 TB ke Iceberg hanya dengan membangun pohon metadata baru dalam hitungan menit tanpa menyalin data fisik. Latihan: susun rencana migrasi 4 langkah dari Hive ke lakehouse.</p>

  <h4>Batas Cakupan</h4>
  <p>Membahas migrasi antar format tabel terbuka di penyimpanan objek.</p>

  <h4>Keterkaitan</h4>
  <p>Mengurangi risiko perubahan teknologi jangka panjang pada Bab 16.</p>

  <h4>Kesalahan umum</h4>
  <p>Melakukan salinan fisik penuh ratusan terabita hanya untuk berganti lapisan metadata tabel padahal format berkas dasarnya sama-sama Parquet.</p>

  <p><strong>Sumber:</strong> <a href="https://docs.delta.io/">Delta Lake Docs</a>; <a href="https://iceberg.apache.org/docs/latest/">Apache Iceberg Docs</a>; <a href="https://hudi.apache.org/docs/table_types/">Apache Hudi Table & Query Types</a>.</p>

  </details>

  <details>
  <summary><h3>E. Kerangka Keputusan Pemilihan Format untuk Tim Data</h3></summary>

  <p><strong>Brief:</strong> Kerangka Keputusan Pemilihan Format untuk Tim Data — Menyediakan panduan pengambilan keputusan praktis berdasarkan ukuran tim, pola beban kerja, dan ekosistem cloud.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 11E: Menyediakan panduan pengambilan keputusan praktis berdasarkan ukuran tim, pola beban kerja, dan ekosistem cloud.</p>

  <h4>Poin bahasan</h4>
  <p>Bobot faktor: dominasi Spark vs multi-engine, frekuensi CDC/upsert, kematangan tata kelola cloud, dan beban operasional pemeliharaan.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Decision matrix, weighted scoring, TCO & team skill fit.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan skor terbobot sederhana $S = \sum w_i s_i$ lintas 5 kriteria: kecocokan beban kerja, interoperabilitas, kematangan operasional, keamanan katalog, dan biaya pemeliharaan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Tim kecil yang berfokus di Databricks/Spark umumnya efisien dengan Delta Lake; organisasi besar multi-mesin dengan cloud heterogen sering memilih Iceberg; pipeline CDC upsert masif cocok mempertimbangkan Hudi. Latihan: tulis rekomendasi satu halaman untuk kasus fiktif.</p>

  <h4>Batas Cakupan</h4>
  <p>Panduan arsitektur objektif berbasis dokumentasi terbuka.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup blok perbandingan format tabel sebelum masuk ke penerapan Medallion Bab 12.</p>

  <h4>Kesalahan umum</h4>
  <p>Menjalankan ketiga format tabel berbeda secara bersamaan untuk tim kecil sehingga beban keahlian dan pemeliharaan terpecah tiga.</p>

  <p><strong>Sumber:</strong> <a href="https://docs.delta.io/">Delta Lake Docs</a>; <a href="https://iceberg.apache.org/docs/latest/">Apache Iceberg Docs</a>; <a href="https://hudi.apache.org/docs/table_types/">Apache Hudi Table & Query Types</a>.</p>

  </details>

  <details>
  <summary><h3>F. Interaksi Format Tabel Terbuka dengan Gudang Data Cloud (External Tables)</h3></summary>

  <p><strong>Brief:</strong> Interaksi Format Tabel Terbuka dengan Gudang Data Cloud (External Tables) — Menjembatani tabel lakehouse terbuka dengan mesin SQL eksternal tanpa harus menduplikasi penyimpanan.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 11F: Menjembatani tabel lakehouse terbuka dengan mesin SQL eksternal tanpa harus menduplikasi penyimpanan.</p>

  <h4>Poin bahasan</h4>
  <p>Dukungan pembacaan eksternal tabel Iceberg/Delta dari layanan kueri terkelola, kompromi latensi metadata eksternal, serta konsistensi katalog lintas platform.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>External table integration, zero-copy interoperability, cross-platform read.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Ukur latensi perencanaan metadata eksternal terhadap salinan native: gunakan akses eksternal untuk dataset besar bersama dan pertahankan tabel native hanya bagi dashboard ultra-kritis bila diperlukan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Tim analitik membaca langsung tabel Gold Iceberg dari mesin BI terkelola tanpa membangun pipeline salinan tambahan. Latihan: identifikasi 2 keuntungan dan 2 batasan tabel eksternal lakehouse.</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya menyentuh titik temu akses eksternal dari sisi lakehouse; detail internal warehouse tetap di Buku 15.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi evaluasi ekosistem multi-mesin pada Bab 11.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggandakan tabel secara rutin ke tiga sistem berbeda padahal akses baca eksternal terbuka sudah memenuhi SLA.</p>

  <p><strong>Sumber:</strong> <a href="https://docs.delta.io/">Delta Lake Docs</a>; <a href="https://iceberg.apache.org/docs/latest/">Apache Iceberg Docs</a>; <a href="https://hudi.apache.org/docs/table_types/">Apache Hudi Table & Query Types</a>.</p>

  </details>

</details>

<details>
<summary><h2>Bab 12: Arsitektur Medallion (Bronze, Silver, Gold) di Lakehouse</h2></summary>

<p><strong>Catatan:</strong> Menerapkan pola desain berlapis yang rapi di atas format tabel terbuka untuk menjamin jejak audit penuh, pemrosesan ulang mudah, dan produk data siap pakai.</p>

  <details>
  <summary><h3>A. Zona Bronze (Raw): Penyimpanan Asli Tak Diubah dan Jejak Audit</h3></summary>

  <p><strong>Brief:</strong> Zona Bronze (Raw): Penyimpanan Asli Tak Diubah dan Jejak Audit — Menjaga salinan setia data sumber sebagai sumber kebenaran historis yang memungkinkan pembangunan ulang seluruh lapisan hilir.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 12A: Menjaga salinan setia data sumber sebagai sumber kebenaran historis yang memungkinkan pembangunan ulang seluruh lapisan hilir.</p>

  <h4>Poin bahasan</h4>
  <p>Append-only, penanda metadata ingesti (`ingested_at`, `source_file`, `batch_id`), format fleksibel/JSON/Avro/Parquet, dan pembatasan akses baca ketat.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Bronze layer, raw immutable history, ingestion metadata, replayability.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jangan pernah menghapus atau menimpa baris sumber asli di Bronze saat ada bug logika bisnis; simpan sebagai riwayat append-only dan lakukan perbaikan di lapisan Silver.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Ketika ditemukan bug konversi mata uang yang telah berjalan 2 minggu, tim cukup memproses ulang dari Bronze ke Silver dan Gold tanpa meminta ekstraksi ulang dari vendor eksternal. Latihan: susun skema kolom metadata wajib untuk tabel Bronze.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada pola lapisan mentah di arsitektur lakehouse terbuka.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi titik awal bagi pipeline kualitas data Bab 14 dan fitur ML Bab 13.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyaring atau membuang kolom penting langsung di proses ingesti sebelum masuk Bronze sehingga data hilang selamanya saat dibutuhkan nanti.</p>

  <p><strong>Sumber:</strong> <a href="https://docs.delta.io/">Delta Lake Docs</a>; <a href="https://iceberg.apache.org/docs/latest/">Apache Iceberg Docs</a>; <a href="https://hadoop.apache.org/docs/current/hadoop-project-dist/hadoop-hdfs/HdfsDesign.html">Apache Hadoop HDFS Architecture</a>.</p>

  </details>

  <details>
  <summary><h3>B. Zona Silver (Cleaned & Conformed): Deduplikasi dan Standarisasi</h3></summary>

  <p><strong>Brief:</strong> Zona Silver (Cleaned & Conformed): Deduplikasi dan Standarisasi — Mengubah data mentah beragam sumber menjadi tabel entitas bersih, tervalidasi tipe data, terintegrasi, dan bebas duplikat.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 12B: Mengubah data mentah beragam sumber menjadi tabel entitas bersih, tervalidasi tipe data, terintegrasi, dan bebas duplikat.</p>

  <h4>Poin bahasan</h4>
  <p>Parsing JSON/teks menjadi kolom bertipe kuat, deduplikasi kunci bisnis, penyatuan zona waktu ke UTC/WIB, penanganan NULL, dan penerapan SCD Tipe 2 bila diperlukan.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Silver layer, deduplication, schema conformance, data cleansing.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Aturan verifikasi promosi Bronze→Silver: simpan catatan yang gagal validasi ke tabel karantina (`silver_quarantine`) lengkap dengan alasan error agar tidak hilang diam-diam.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Catatan transaksi yang dikirim ulang tiga kali oleh gateway pembayaran dibersihkan menjadi satu baris valid di `silver_transaksi` memakai jendela deduplikasi deterministik. Latihan: rancang aturan transformasi dari 1 tabel Bronze JSON ke Silver terstruktur.</p>

  <h4>Batas Cakupan</h4>
  <p>Membahas transformasi kualitas data di lapisan Silver lakehouse.</p>

  <h4>Keterkaitan</h4>
  <p>Berpasangan erat dengan kontrol kualitas Bab 14.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghapus baris gagal parsing secara diam-diam tanpa mencatatnya ke tabel karantina sehingga angka total berbeda dari sumber tanpa jejak.</p>

  <p><strong>Sumber:</strong> <a href="https://docs.delta.io/">Delta Lake Docs</a>; <a href="https://iceberg.apache.org/docs/latest/">Apache Iceberg Docs</a>; <a href="https://hadoop.apache.org/docs/current/hadoop-project-dist/hadoop-hdfs/HdfsDesign.html">Apache Hadoop HDFS Architecture</a>.</p>

  </details>

  <details>
  <summary><h3>C. Zona Gold (Curated): Tabel Siap Konsumsi BI dan Feature Mart</h3></summary>

  <p><strong>Brief:</strong> Zona Gold (Curated): Tabel Siap Konsumsi BI dan Feature Mart — Menyediakan agregat bisnis, tabel dimensional ringkas, serta dataset fitur terkurasi berkinerja baca paling tinggi.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 12C: Menyediakan agregat bisnis, tabel dimensional ringkas, serta dataset fitur terkurasi berkinerja baca paling tinggi.</p>

  <h4>Poin bahasan</h4>
  <p>Penyesuaian skema dengan pertanyaan bisnis utama, penerapan clustering/Z-Order pada kolom filter dashboard, dan kontrol akses ramah pengguna akhir.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Gold layer, curated data product, SLA serving, business metrics.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Setiap tabel Gold wajib disertai dokumentasi pemilik, definisi KPI resmi, dan jadwal SLA keterbaruan (mis. tersedia sebelum pukul 07.00 WIB).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Divisi operasi membaca tabel `gold_kinerja_pengiriman_harian` yang sudah dikompresi, di-compact, dan di-Z-Order sehingga seluruh grafik BI merespons dalam hitungan detik. Latihan: tentukan batas antara tabel Silver dan Gold untuk 4 kasus bisnis.</p>

  <h4>Batas Cakupan</h4>
  <p>Berfokus pada lapisan penyajian lakehouse terbuka; desain mendalam dimensional SQL warehouse dibahas di Buku 15.</p>

  <h4>Keterkaitan</h4>
  <p>Langsung melayani integrasi ML (Bab 13) dan pelaporan industri (Bab 17–18).</p>

  <h4>Kesalahan umum</h4>
  <p>Membiarkan pengguna BI membaca langsung tabel Bronze mentah yang belum dideduplikasi atau masih berformat bersarang rumit.</p>

  <p><strong>Sumber:</strong> <a href="https://docs.delta.io/">Delta Lake Docs</a>; <a href="https://iceberg.apache.org/docs/latest/">Apache Iceberg Docs</a>; <a href="https://hadoop.apache.org/docs/current/hadoop-project-dist/hadoop-hdfs/HdfsDesign.html">Apache Hadoop HDFS Architecture</a>.</p>

  </details>

  <details>
  <summary><h3>D. Pola Inkremental Lintas Lapisan (Bronze -> Silver -> Gold)</h3></summary>

  <p><strong>Brief:</strong> Pola Inkremental Lintas Lapisan (Bronze -> Silver -> Gold) — Menghindari pemrosesan ulang seluruh sejarah setiap hari melalui pelacakan watermark, CDF, dan transaksi idempotent.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 12D: Menghindari pemrosesan ulang seluruh sejarah setiap hari melalui pelacakan watermark, CDF, dan transaksi idempotent.</p>

  <h4>Poin bahasan</h4>
  <p>Penggabungan pemrosesan mikro-batch (streaming trigger availableNow) dengan logika `MERGE` idempotent agar biaya komputasi tetap proporsional terhadap volume data baru.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Incremental medallion, trigger availableNow, watermark, backfill safety.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan pola `Bronze (stream append) -> Silver (incremental MERGE) -> Gold (incremental agg/CDF)` dengan tombol parameter `full_refresh` hanya untuk backfill terencana.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pemrosesan harian 20 GB data baru di atas tabel historis 50 TB selesai dalam 3 menit dengan pemakaian komputasi minimal berkat alur inkremental penuh. Latihan: identifikasi bagian pipeline yang masih melakukan pemindaian ulang penuh.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada efisiensi transformasi Medallion pada format tabel terbuka.</p>

  <h4>Keterkaitan</h4>
  <p>Mempengaruhi langsung optimasi biaya komputasi pada Bab 16.</p>

  <h4>Kesalahan umum</h4>
  <p>Menjalankan overwrite seluruh tabel Gold setiap jam padahal hanya beberapa ribu baris terbaru yang berubah.</p>

  <p><strong>Sumber:</strong> <a href="https://docs.delta.io/">Delta Lake Docs</a>; <a href="https://iceberg.apache.org/docs/latest/">Apache Iceberg Docs</a>; <a href="https://hadoop.apache.org/docs/current/hadoop-project-dist/hadoop-hdfs/HdfsDesign.html">Apache Hadoop HDFS Architecture</a>.</p>

  </details>

  <details>
  <summary><h3>E. Manajemen Karantina Data, Backfill, dan Reprocessing Aman</h3></summary>

  <p><strong>Brief:</strong> Manajemen Karantina Data, Backfill, dan Reprocessing Aman — Membangun prosedur pemulihan ketika ditemukan cacat logika historis atau perubahan definisi metrik lintas bulan.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 12E: Membangun prosedur pemulihan ketika ditemukan cacat logika historis atau perubahan definisi metrik lintas bulan.</p>

  <h4>Poin bahasan</h4>
  <p>Pemisahan tabel karantina error, penggunaan clone/branch sementara untuk menguji backfill, dan validasi kesetaraan angka sebelum mengganti tabel produksi.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Quarantine pattern, safe backfill, shadow table swap, audit trail.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah backfill aman: jalankan perbaikan pada branch atau salinan tabel sementara, bandingkan metrik kunci terhadap versi lama untuk menjelaskan selisih yang sah, lalu promosikan secara atomik.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Setelah menemukan kesalahan zona waktu pada data 3 bulan terakhir, tim memproses ulang partisi terdampak secara terisolasi, memvalidasi laporan, lalu menukar snapshot secara atomik. Latihan: susun checklist backfill 5 langkah.</p>

  <h4>Batas Cakupan</h4>
  <p>Berfokus pada keandalan operasional arsitektur Medallion.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan keandalan data dengan kualitas Bab 14 dan tata kelola Bab 15.</p>

  <h4>Kesalahan umum</h4>
  <p>Menimpa langsung partisi produksi saat backfill tanpa menguji hasilnya di lingkungan terisolasi terlebih dahulu.</p>

  <p><strong>Sumber:</strong> <a href="https://docs.delta.io/">Delta Lake Docs</a>; <a href="https://iceberg.apache.org/docs/latest/">Apache Iceberg Docs</a>; <a href="https://hadoop.apache.org/docs/current/hadoop-project-dist/hadoop-hdfs/HdfsDesign.html">Apache Hadoop HDFS Architecture</a>.</p>

  </details>

</details>

<details>
<summary><h2>Bab 13: Data Lakehouse untuk Pipeline Machine Learning dan AI</h2></summary>

<p><strong>Catatan:</strong> Memanfaatkan keunggulan format tabel terbuka, Time Travel, dan penyimpanan multi-modal untuk membangun pipeline pelatihan dan evaluasi model ML yang andal.</p>

  <details>
  <summary><h3>A. Reproduksibilitas Dataset Pelatihan dengan Snapshot & Time Travel</h3></summary>

  <p><strong>Brief:</strong> Reproduksibilitas Dataset Pelatihan dengan Snapshot & Time Travel — Menjamin setiap model yang dirilis ke produksi dapat dilacak kembali ke baris data pelatihan yang persis sama.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 13A: Menjamin setiap model yang dirilis ke produksi dapat dilacak kembali ke baris data pelatihan yang persis sama.</p>

  <h4>Poin bahasan</h4>
  <p>Pencatatan versi tabel Delta/Iceberg atau tag snapshot di pelacak eksperimen ML, pencegahan perubahan diam-diam pada dataset historis.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Dataset versioning, reproducible ML, snapshot pinning, lineage model-ke-data.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Simpan pasangan metadata `(table_uri, snapshot_id/version)` pada setiap run pelatihan agar evaluasi audit model dapat diulang kapan pun.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Regulator atau tim risiko meminta bukti fitur apa yang melatih model deteksi penipuan versi 2.1 enam bulan lalu; tag snapshot lakehouse langsung mengembalikan data asli tanpa duplikasi salinan CSV. Latihan: rancang metadata manifest dataset ML.</p>

  <h4>Batas Cakupan</h4>
  <p>Berfokus pada peran data lakehouse untuk siklus hidup ML.</p>

  <h4>Keterkaitan</h4>
  <p>Menerapkan langsung fitur Time Travel Bab 8–10.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyalin dataset pelatihan ke folder lokal bernama `train_final_revisi2.parquet` yang cepat usang dan tidak terlacak.</p>

  <p><strong>Sumber:</strong> <a href="https://docs.delta.io/">Delta Lake Docs</a>; <a href="https://iceberg.apache.org/docs/latest/">Apache Iceberg Docs</a>; <a href="https://hudi.apache.org/docs/table_types/">Apache Hudi Table & Query Types</a>.</p>

  </details>

  <details>
  <summary><h3>B. Offline Feature Store di Atas Tabel Terbuka Lakehouse</h3></summary>

  <p><strong>Brief:</strong> Offline Feature Store di Atas Tabel Terbuka Lakehouse — Menyatukan penyimpanan fitur historis untuk pelatihan dengan mencegah kebocoran informasi masa depan (data leakage).</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 13B: Menyatukan penyimpanan fitur historis untuk pelatihan dengan mencegah kebocoran informasi masa depan (data leakage).</p>

  <h4>Poin bahasan</h4>
  <p>Desain tabel fitur bertanda waktu (`entity_id`, `feature_ts`, nilai fitur), point-in-time ASOF join, dan berbagi fitur lintas tim data science.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Offline feature store, point-in-time join (ASOF), data leakage prevention.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk setiap label kejadian pada waktu $t$, ambil nilai fitur terbaru yang memenuhi `feature_ts <= t` (bukan nilai paling mutakhir hari ini).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Model prediksi gagal bayar menggunakan fitur saldo 30 hari sebelumnya yang dihitung akurat pada saat tanggal pengajuan pinjaman, bukan saldo pasca-gagal bayar. Latihan: tulis logika point-in-time join untuk tabel fitur pelanggan.</p>

  <h4>Batas Cakupan</h4>
  <p>Membahas offline feature store berbasis SQL/Spark di lakehouse terbuka.</p>

  <h4>Keterkaitan</h4>
  <p>Menyediakan data pelatihan bersih bagi kasus industri pada Bab 17 dan Bab 18.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggabungkan tabel label historis dengan tabel profil terbaru tanpa filter waktu sehingga akurasi validasi tinggi semu namun gagal di produksi.</p>

  <p><strong>Sumber:</strong> <a href="https://docs.delta.io/">Delta Lake Docs</a>; <a href="https://iceberg.apache.org/docs/latest/">Apache Iceberg Docs</a>; <a href="https://hudi.apache.org/docs/table_types/">Apache Hudi Table & Query Types</a>.</p>

  </details>

  <details>
  <summary><h3>C. Menangani Data Tidak Terstruktur: Gambar, Audio, Teks, dan Metadata</h3></summary>

  <p><strong>Brief:</strong> Menangani Data Tidak Terstruktur: Gambar, Audio, Teks, dan Metadata — Menggabungkan objek biner mentah dengan tabel metadata terstruktur di satu ekosistem lakehouse terpadu.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 13C: Menggabungkan objek biner mentah dengan tabel metadata terstruktur di satu ekosistem lakehouse terpadu.</p>

  <h4>Poin bahasan</h4>
  <p>Menyimpan berkas biner besar di object storage sambil mencatat URI, label, checksum, dan embedding vektor terstruktur dalam tabel Parquet/Delta/Iceberg.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Unstructured data, multimodal lakehouse, metadata catalog, object URI.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hindari menumpuk berkas gambar/video ratusan megabita langsung sebagai BLOB di dalam kolom Parquet; simpan berkas di penyimpanan objek dan referensikan path + metadata teknisnya di tabel terbuka.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Tim computer vision manufaktur menyimpan foto inspeksi di object storage dan indeks metadata hasil pelabelan di Iceberg sehingga pencarian 50.000 gambar cacat berjalan cepat. Latihan: desain skema tabel katalog metadata multimodal.</p>

  <h4>Batas Cakupan</h4>
  <p>Berfokus pada tata letak metadata multimodal di data lakehouse.</p>

  <h4>Keterkaitan</h4>
  <p>Menunjukkan keunggulan fleksibilitas lakehouse dibanding tabel SQL kaku.</p>

  <h4>Kesalahan umum</h4>
  <p>Memasukkan ribuan berkas biner besar langsung ke dalam row group Parquet sehingga pembacaan kolom metadata ikut melambat drastis.</p>

  <p><strong>Sumber:</strong> <a href="https://docs.delta.io/">Delta Lake Docs</a>; <a href="https://iceberg.apache.org/docs/latest/">Apache Iceberg Docs</a>; <a href="https://hudi.apache.org/docs/table_types/">Apache Hudi Table & Query Types</a>.</p>

  </details>

  <details>
  <summary><h3>D. Batch Inference Skala Besar dan Umpan Balik Prediksi</h3></summary>

  <p><strong>Brief:</strong> Batch Inference Skala Besar dan Umpan Balik Prediksi — Menjalankan prediksi model secara paralel di atas jutaan baris lakehouse dan menyimpan hasilnya kembali secara terstruktur.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 13D: Menjalankan prediksi model secara paralel di atas jutaan baris lakehouse dan menyimpan hasilnya kembali secara terstruktur.</p>

  <h4>Poin bahasan</h4>
  <p>Penggunaan UDF terkomputasi vektor (Pandas/Arrow UDF), penulisan partisi hasil skor lengkap dengan versi model, serta pemantauan drift prediksi.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Batch inference, vectorized UDF, prediction table, model version tagging.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Setiap tabel hasil prediksi wajib menyertakan `model_version`, `inference_ts`, dan `input_snapshot_id` agar penurunan kualitas skor mudah ditelusuri.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Penilaian risiko churn mingguan untuk 40 juta pelanggan selesai dalam 18 menit memakai eksekusi paralel Spark Pandas UDF dan langsung disimpan ke zona Gold. Latihan: rancang kolom tabel hasil batch inference beserta metrik monitoringnya.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada pola inferensi batch skala besar di atas data lakehouse.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi siklus analitik menuju aplikasi industri Bab 17 dan Bab 18.</p>

  <h4>Kesalahan umum</h4>
  <p>Menjalankan inferensi model di dalam loop Python satu-per-satu pada satu mesin tunggal sehingga memakan waktu belasan jam.</p>

  <p><strong>Sumber:</strong> <a href="https://docs.delta.io/">Delta Lake Docs</a>; <a href="https://iceberg.apache.org/docs/latest/">Apache Iceberg Docs</a>; <a href="https://hudi.apache.org/docs/table_types/">Apache Hudi Table & Query Types</a>.</p>

  </details>

  <details>
  <summary><h3>E. Pemantauan Data Drift dan Kualitas Fitur Pra-Pelatihan</h3></summary>

  <p><strong>Brief:</strong> Pemantauan Data Drift dan Kualitas Fitur Pra-Pelatihan — Mendeteksi pergeseran distribusi data produksi sejak dini sebelum menurunkan performa model bisnis.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 13E: Mendeteksi pergeseran distribusi data produksi sejak dini sebelum menurunkan performa model bisnis.</p>

  <h4>Poin bahasan</h4>
  <p>Perbandingan statistik distribusi (PSI, persentil, rasio NULL) antara jendela pelatihan dasar dan data produksi harian terbaru.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Data drift, covariate shift, PSI (Population Stability Index), feature monitoring.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan Population Stability Index $\text{PSI} = \sum (p_i - q_i) \ln\frac{p_i}{q_i}$: nilai $<0{,}1$ stabil, $0{,}1\text{–}0{,}25$ perlu pemantauan, dan $>0{,}25$ menandakan pergeseran signifikan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Perubahan alur UI aplikasi mengubah arti kode kosong pada kolom usia; peringatan drift otomatis langsung menangkap lonjakan rasio NULL sebelum retraining mingguan berjalan. Latihan: pilih 4 metrik drift untuk fitur numerik dan kategorikal.</p>

  <h4>Batas Cakupan</h4>
  <p>Berfokus pada observabilitas fitur ML berbasis data lakehouse.</p>

  <h4>Keterkaitan</h4>
  <p>Terhubung langsung dengan pengujian kualitas data pada Bab 14.</p>

  <h4>Kesalahan umum</h4>
  <p>Melatih ulang model secara otomatis setiap minggu tanpa memeriksa apakah distribusi data masukan masih sehat.</p>

  <p><strong>Sumber:</strong> <a href="https://docs.delta.io/">Delta Lake Docs</a>; <a href="https://iceberg.apache.org/docs/latest/">Apache Iceberg Docs</a>; <a href="https://hudi.apache.org/docs/table_types/">Apache Hudi Table & Query Types</a>.</p>

  </details>

</details>

<details>
<summary><h2>Bab 14: Kualitas Data, Pengujian Otomatis, dan Data Lineage di Lakehouse</h2></summary>

<p><strong>Catatan:</strong> Membangun pagar pengaman kualitas data yang bekerja langsung di batas antar zona Bronze, Silver, dan Gold.</p>

  <details>
  <summary><h3>A. Aturan Validasi Skema, Constraint, dan Ekspektasi Otomatis</h3></summary>

  <p><strong>Brief:</strong> Aturan Validasi Skema, Constraint, dan Ekspektasi Otomatis — Mencegah data tidak valid masuk ke tabel produksi melalui pemeriksaan deklaratif di tingkat format tabel dan pipeline.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 14A: Mencegah data tidak valid masuk ke tabel produksi melalui pemeriksaan deklaratif di tingkat format tabel dan pipeline.</p>

  <h4>Poin bahasan</h4>
  <p>CHECK constraints (mis. `nominal >= 0`), aturan `NOT NULL`, keunikan kunci bisnis, serta pemisahan kebijakan fail, drop, atau quarantine.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>CHECK constraint, data quality expectation, fail vs quarantine vs drop.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pasang constraint keras (`FAIL`) pada pelanggaran fatal seperti `trx_id IS NULL`; gunakan mode karantina (`QUARANTINE`) untuk catatan cacat parsial agar pipeline utama tetap berjalan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Tabel `silver_pesanan` menolak baris dengan nilai kuantitas negatif melalui constraint tabel otomatis sehingga kesalahan aplikasi sumber langsung tertangkap di batas masuk. Latihan: tulis 5 aturan validasi deklaratif untuk tabel log pembayaran.</p>

  <h4>Batas Cakupan</h4>
  <p>Berfokus pada penegakan kualitas data di lingkungan data lakehouse terbuka.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi pola karantina Medallion pada Bab 12.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengandalkan pemeriksaan manual sesekali di notebook setelah pemangku kepentingan mengeluhkan angka janggal di laporan.</p>

  <p><strong>Sumber:</strong> <a href="https://docs.delta.io/">Delta Lake Docs</a>; <a href="https://iceberg.apache.org/docs/latest/">Apache Iceberg Docs</a>; <a href="https://hadoop.apache.org/docs/current/hadoop-project-dist/hadoop-hdfs/HdfsDesign.html">Apache Hadoop HDFS Architecture</a>.</p>

  </details>

  <details>
  <summary><h3>B. Pola Write-Audit-Publish (WAP) di Data Lakehouse</h3></summary>

  <p><strong>Brief:</strong> Pola Write-Audit-Publish (WAP) di Data Lakehouse — Memisahkan penulisan data mentah, verifikasi kualitas otomatis, dan publikasi ke konsumen produksi.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 14B: Memisahkan penulisan data mentah, verifikasi kualitas otomatis, dan publikasi ke konsumen produksi.</p>

  <h4>Poin bahasan</h4>
  <p>Penerapan branch sementara di Iceberg atau tabel/versi pratinjau di Delta, eksekusi rangkaian uji mutu, dan promosi atomik hanya saat seluruh uji lulus.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Write-Audit-Publish (WAP), staging branch, atomic promotion, zero bad data.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jika satu uji kritis gagal pada tahap Audit, branch/versi pratinjau tidak pernah dipromosikan ke `main` sehingga pengguna BI tetap membaca snapshot bersih sebelumnya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Saat jumlah baris pemuatan harian turun 60% karena gangguan API sumber, gerbang WAP otomatis menahan publikasi dan mengirim alarm ke tim rekayasa data. Latihan: petakan 3 tahap WAP untuk satu job ETL malam.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada pola keandalan rilis data lakehouse.</p>

  <h4>Keterkaitan</h4>
  <p>Menerapkan kapabilitas snapshot/branching dari Bab 8 dan Bab 9.</p>

  <h4>Kesalahan umum</h4>
  <p>Menulis langsung ke tabel produksi terlebih dahulu lalu baru menjalankan skrip cek kualitas setelah data sudah terbaca dashboard.</p>

  <p><strong>Sumber:</strong> <a href="https://docs.delta.io/">Delta Lake Docs</a>; <a href="https://iceberg.apache.org/docs/latest/">Apache Iceberg Docs</a>; <a href="https://hadoop.apache.org/docs/current/hadoop-project-dist/hadoop-hdfs/HdfsDesign.html">Apache Hadoop HDFS Architecture</a>.</p>

  </details>

  <details>
  <summary><h3>C. Pemantauan Volume, Freshness, dan Deteksi Anomali Statistik</h3></summary>

  <p><strong>Brief:</strong> Pemantauan Volume, Freshness, dan Deteksi Anomali Statistik — Menangkap kegagalan senyap seperti sumber data yang berhenti mengirim catatan atau nilai metrik yang bergeser ekstrem.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 14C: Menangkap kegagalan senyap seperti sumber data yang berhenti mengirim catatan atau nilai metrik yang bergeser ekstrem.</p>

  <h4>Poin bahasan</h4>
  <p>Pemantauan timestamp update terakhir, tren jumlah berkas dan baris harian dibanding baseline 28 hari, serta rasio nilai unik kolom kunci.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Freshness SLA, volume anomaly, baseline rolling window, alert noise reduction.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan perbandingan hari sejenis (mis. Senin dibandingkan rata-rata 4 Senin sebelumnya) agar pola musiman akhir pekan tidak memicu alarm palsu.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Job ekstraksi sukses tanpa error sintaks namun sumber hanya mengirim 12 baris akibat filter tanggal salah; monitor volume langsung memberi alarm dalam 5 menit. Latihan: susun ambang alert untuk 3 tabel kritis.</p>

  <h4>Batas Cakupan</h4>
  <p>Berfokus pada observabilitas operasional data lakehouse.</p>

  <h4>Keterkaitan</h4>
  <p>Menjaga keandalan lapisan Gold dan feature store ML Bab 13.</p>

  <h4>Kesalahan umum</h4>
  <p>Hanya memantau status keberhasilan hijau/merah job orkestrator tanpa memantau isi dan keterbaruan data hasilnya.</p>

  <p><strong>Sumber:</strong> <a href="https://docs.delta.io/">Delta Lake Docs</a>; <a href="https://iceberg.apache.org/docs/latest/">Apache Iceberg Docs</a>; <a href="https://hadoop.apache.org/docs/current/hadoop-project-dist/hadoop-hdfs/HdfsDesign.html">Apache Hadoop HDFS Architecture</a>.</p>

  </details>

  <details>
  <summary><h3>D. Data Lineage Lintas Zona dan Lintas Mesin</h3></summary>

  <p><strong>Brief:</strong> Data Lineage Lintas Zona dan Lintas Mesin — Menelusuri asal-usul kolom mulai dari berkas sumber mentah Bronze hingga tabel Gold, dashboard BI, dan model ML.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 14D: Menelusuri asal-usul kolom mulai dari berkas sumber mentah Bronze hingga tabel Gold, dashboard BI, dan model ML.</p>

  <h4>Poin bahasan</h4>
  <p>Ekstraksi lineage otomatis dari event orkestrator dan log eksekusi Spark/Trino/SQL, analisis dampak perubahan skema, dan audit kepatuhan.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>OpenLineage, table lineage, column lineage, impact analysis.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Setiap kali terjadi usulan perubahan kolom di Silver, jalankan pemeriksaan graf lineage ke hilir untuk mengidentifikasi seluruh job dan model ML yang akan terdampak.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Ketika regulator menanyakan sumber definisi kolom skor risiko, tim menelusuri lineage otomatis kembali ke 3 berkas sumber asli di zona Bronze dalam beberapa menit. Latihan: gambar graf lineage 4 tingkat untuk satu fitur ML.</p>

  <h4>Batas Cakupan</h4>
  <p>Membahas pelacakan lineage dalam ekosistem terbuka data lakehouse.</p>

  <h4>Keterkaitan</h4>
  <p>Sangat penting bagi kepatuhan industri teregulasi pada Bab 15 dan Bab 17.</p>

  <h4>Kesalahan umum</h4>
  <p>Memelihara dokumentasi lineage secara manual di wiki statis yang selalu tertinggal dari perubahan kode pipeline.</p>

  <p><strong>Sumber:</strong> <a href="https://docs.delta.io/">Delta Lake Docs</a>; <a href="https://iceberg.apache.org/docs/latest/">Apache Iceberg Docs</a>; <a href="https://hadoop.apache.org/docs/current/hadoop-project-dist/hadoop-hdfs/HdfsDesign.html">Apache Hadoop HDFS Architecture</a>.</p>

  </details>

  <details>
  <summary><h3>E. Rekonsiliasi Akhir-ke-Akhir antara Sumber dan Lakehouse</h3></summary>

  <p><strong>Brief:</strong> Rekonsiliasi Akhir-ke-Akhir antara Sumber dan Lakehouse — Membuktikan integritas lengkap pemrosesan data dengan mencocokkan metrik kontrol antara sistem asal dan zona Gold.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 14E: Membuktikan integritas lengkap pemrosesan data dengan mencocokkan metrik kontrol antara sistem asal dan zona Gold.</p>

  <h4>Poin bahasan</h4>
  <p>Perbandingan count, sum numerik, min/max timestamp, serta hash sampel antar sumber operasional dan tabel lakehouse.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>End-to-end reconciliation, control total, checksum parity, tolerance threshold.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk data keuangan/penagihan, tetapkan toleransi selisih mutlak $\Delta = 0$; untuk telemetri log tak kritis, toleransi kecil (mis. $<0{,}01\%$) dapat didokumentasikan eksplisit.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Rekonsiliasi akhir hari menemukan selisih 250 baris akibat truncating nilai string berkarakter khusus pada satu partisi; perbaikan dilakukan sebelum laporan pagi dibuka. Latihan: tulis kueri rekonsiliasi 3 metrik kontrol.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada verifikasi silang integritas data di lakehouse.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup aspek mutu sebelum membahas keamanan dan tata kelola akses pada Bab 15.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengabaikan rekonsiliasi total nominal sehingga kesalahan pembulatan atau kehilangan baris kecil terakumulasi selama berbulan-bulan.</p>

  <p><strong>Sumber:</strong> <a href="https://docs.delta.io/">Delta Lake Docs</a>; <a href="https://iceberg.apache.org/docs/latest/">Apache Iceberg Docs</a>; <a href="https://hadoop.apache.org/docs/current/hadoop-project-dist/hadoop-hdfs/HdfsDesign.html">Apache Hadoop HDFS Architecture</a>.</p>

  </details>

</details>

<details>
<summary><h2>Bab 15: Keamanan, Katalog Terpadu, Kontrol Akses, dan Tata Kelola</h2></summary>

<p><strong>Catatan:</strong> Mengamankan data lake berskala besar dengan akses terpusat, kebijakan baris/kolom, enkripsi objek, penyamaran PII, dan kepatuhan privasi.</p>

  <details>
  <summary><h3>A. Pemisahan Keamanan Objek Fisik dari Tata Kelola Katalog</h3></summary>

  <p><strong>Brief:</strong> Pemisahan Keamanan Objek Fisik dari Tata Kelola Katalog — Mencegah kebocoran akses langsung ke berkas mentah dengan mewajibkan akses melalui katalog dan engine yang menerapkan kebijakan.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 15A: Mencegah kebocoran akses langsung ke berkas mentah dengan mewajibkan akses melalui katalog dan engine yang menerapkan kebijakan.</p>

  <h4>Poin bahasan</h4>
  <p>Kredensial berumur pendek (credential vending), larangan memberi hak baca S3/GCS langsung kepada analis umum, dan audit akses terpusat.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Credential vending, unified catalog, centralized authorization, storage isolation.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Katalog memverifikasi izin RBAC/ABAC terlebih dahulu, lalu mengeluarkan token akses sementara terbatas hanya pada berkas spesifik yang dibutuhkan kueri tersebut.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Analis dapat menjalankan kueri SQL pada tabel `gold_penjualan` melalui katalog terpadu tanpa pernah memegang kunci akses penuh bucket penyimpanan objek. Latihan: bandingkan risiko akses bucket langsung vs credential vending.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada pola keamanan modern data lakehouse terbuka.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi tata kelola multi-mesin dari Bab 11.</p>

  <h4>Kesalahan umum</h4>
  <p>Memberikan izin baca penuh ke seluruh bucket `s3://company-datalake/*` bagi semua tim sehingga aturan akses tabel tidak berarti.</p>

  <p><strong>Sumber:</strong> <a href="https://hadoop.apache.org/docs/current/hadoop-project-dist/hadoop-hdfs/HdfsDesign.html">Apache Hadoop HDFS Architecture</a>; <a href="https://docs.delta.io/">Delta Lake Docs</a>; <a href="https://iceberg.apache.org/docs/latest/">Apache Iceberg Docs</a>.</p>

  </details>

  <details>
  <summary><h3>B. RBAC, ABAC, Row Filters, dan Column Masks di Lakehouse</h3></summary>

  <p><strong>Brief:</strong> RBAC, ABAC, Row Filters, dan Column Masks di Lakehouse — Menegakkan kontrol akses halus langsung di lapisan katalog agar satu salinan tabel melayani berbagai peran secara aman.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 15B: Menegakkan kontrol akses halus langsung di lapisan katalog agar satu salinan tabel melayani berbagai peran secara aman.</p>

  <h4>Poin bahasan</h4>
  <p>Role-Based Access Control (RBAC), Attribute-Based Access Control (ABAC) berbasis tag sensitivitas, filter baris regional, dan masking dinamis kolom PII.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>RBAC, ABAC, governance tag, row filter, column mask.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan tag klasifikasi (`pii:high`, `region:jawa`) agar kebijakan masking otomatis berlaku pada setiap tabel baru yang ditandai tanpa menulis ulang kebijakan per tabel satu per satu.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pengguna dari tim pemasaran hanya melihat email tersamarkan sementara auditor resmi melihat nilai penuh sesuai mandat perannya. Latihan: rancang 3 aturan ABAC berbasis tag sensitivitas untuk data lake enterprise.</p>

  <h4>Batas Cakupan</h4>
  <p>Membahas kontrol akses halus di ekosistem katalog lakehouse terbuka.</p>

  <h4>Keterkaitan</h4>
  <p>Terhubung erat dengan studi kasus kepatuhan perbankan dan e-commerce Bab 17–18.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggandakan tabel secara fisik menjadi puluhan salinan berbeda hanya untuk menyembunyikan beberapa kolom dari tim tertentu.</p>

  <p><strong>Sumber:</strong> <a href="https://hadoop.apache.org/docs/current/hadoop-project-dist/hadoop-hdfs/HdfsDesign.html">Apache Hadoop HDFS Architecture</a>; <a href="https://docs.delta.io/">Delta Lake Docs</a>; <a href="https://iceberg.apache.org/docs/latest/">Apache Iceberg Docs</a>.</p>

  </details>

  <details>
  <summary><h3>C. Enkripsi Penyimpanan Objek, KMS, dan Keamanan Jaringan</h3></summary>

  <p><strong>Brief:</strong> Enkripsi Penyimpanan Objek, KMS, dan Keamanan Jaringan — Melindungi kerahasiaan data dalam keadaan diam dan saat ditransfer antar layanan klaster pemrosesan.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 15C: Melindungi kerahasiaan data dalam keadaan diam dan saat ditransfer antar layanan klaster pemrosesan.</p>

  <h4>Poin bahasan</h4>
  <p>Enkripsi sisi server dengan kunci terkelola pelanggan (SSE-KMS/CMEK), protokol TLS, private endpoint agar trafik tidak melewati internet publik.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>SSE-KMS, CMEK, TLS in-transit, VPC/private endpoint.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Aktifkan kebijakan bucket yang menolak seluruh koneksi non-TLS (`aws:SecureTransport = false`) dan batasi akses hanya dari jaringan privat terotorisasi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Institusi keuangan mensyaratkan kunci enkripsi KMS terpisah yang dikelola sendiri sehingga penyedia penyimpanan pun tidak dapat membaca isi berkas tanpa izin kunci. Latihan: susun daftar 4 lapis pengamanan infrastruktur penyimpanan objek.</p>

  <h4>Batas Cakupan</h4>
  <p>Berfokus pada keamanan penyimpanan data lake awan/on-premises.</p>

  <h4>Keterkaitan</h4>
  <p>Menunjang kepatuhan regulasi keamanan nasional.</p>

  <h4>Kesalahan umum</h4>
  <p>Membiarkan bucket penyimpanan data lake terbuka publik atau mengirim trafik antar node tanpa enkripsi TLS.</p>

  <p><strong>Sumber:</strong> <a href="https://hadoop.apache.org/docs/current/hadoop-project-dist/hadoop-hdfs/HdfsDesign.html">Apache Hadoop HDFS Architecture</a>; <a href="https://docs.delta.io/">Delta Lake Docs</a>; <a href="https://iceberg.apache.org/docs/latest/">Apache Iceberg Docs</a>.</p>

  </details>

  <details>
  <summary><h3>D. Hak Penghapusan Data Pribadi (UU PDP) dan Tokenisasi PII</h3></summary>

  <p><strong>Brief:</strong> Hak Penghapusan Data Pribadi (UU PDP) dan Tokenisasi PII — Menyediakan mekanisme praktis dan efisien untuk memenuhi permintaan penghapusan data pribadi di atas berkas Parquet immutable.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 15D: Menyediakan mekanisme praktis dan efisien untuk memenuhi permintaan penghapusan data pribadi di atas berkas Parquet immutable.</p>

  <h4>Poin bahasan</h4>
  <p>Pemisahan tabel PII terpusat dengan kunci tokenisasi, penggunaan Deletion Vectors / Equality Deletes untuk pembersihan cepat, serta `VACUUM` terencana.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>UU No. 27 Tahun 2022 (UU PDP), PII vault, crypto-shredding, targeted delete.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Alih-alih menyalin email dan NIK ke puluhan tabel Bronze/Silver/Gold, simpan identitas mentah di satu PII vault terenkripsi dan gunakan `user_token` anonim di seluruh tabel analitik.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Saat nasabah mengajukan hak penghapusan sah, tim cukup menghapus/memutus kunci pada PII vault dan membersihkan catatan terkait secara terjadwal tanpa merusak integritas statistik agregat historis. Latihan: rancang alur penghapusan PII 4 langkah.</p>

  <h4>Batas Cakupan</h4>
  <p>Uraian arsitektur teknis data lakehouse dan bukan nasihat hukum formal.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi tata kelola siklus hidup retensi di Bab 16.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyebar atribut sensitif mentah ke puluhan tabel historis sehingga satu permintaan penghapusan memaksa penulisan ulang petabita data.</p>

  <p><strong>Sumber:</strong> <a href="https://hadoop.apache.org/docs/current/hadoop-project-dist/hadoop-hdfs/HdfsDesign.html">Apache Hadoop HDFS Architecture</a>; <a href="https://docs.delta.io/">Delta Lake Docs</a>; <a href="https://iceberg.apache.org/docs/latest/">Apache Iceberg Docs</a>.</p>

  </details>

  <details>
  <summary><h3>E. Audit Trail, Logging Akses, dan Deteksi Eksfiltrasi Data</h3></summary>

  <p><strong>Brief:</strong> Audit Trail, Logging Akses, dan Deteksi Eksfiltrasi Data — Merekam jejak lengkap siapa membaca, menulis, mengubah skema, atau mengunduh data sensitif untuk kebutuhan forensik keamanan.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 15E: Merekam jejak lengkap siapa membaca, menulis, mengubah skema, atau mengunduh data sensitif untuk kebutuhan forensik keamanan.</p>

  <h4>Poin bahasan</h4>
  <p>Penyimpanan log akses append-only di akun terisolasi, korelasi identitas pengguna dengan kueri SQL, serta peringatan untuk pola ekspor tidak wajar.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Audit log, access history, anomaly detection, append-only log storage.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Buat alarm otomatis bila ada satu akun yang membaca lebih dari ambang baris sensitif di luar jam kerja atau mengakses tabel kritis yang jarang dibukanya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Tinjauan audit triwulanan membuktikan seluruh akses ke tabel identitas pelanggan di zona Silver selalu berasal dari peran resmi yang disetujui. Latihan: tentukan 4 metrik keamanan wajib di dashboard audit.</p>

  <h4>Batas Cakupan</h4>
  <p>Berfokus pada auditabilitas operasional data lakehouse.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi prasyarat bagi penerapan industri teregulasi pada Bab 17–18.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyimpan log audit di direktori yang sama dengan tempat pengembang memiliki hak hapus atau tulis bebas.</p>

  <p><strong>Sumber:</strong> <a href="https://hadoop.apache.org/docs/current/hadoop-project-dist/hadoop-hdfs/HdfsDesign.html">Apache Hadoop HDFS Architecture</a>; <a href="https://docs.delta.io/">Delta Lake Docs</a>; <a href="https://iceberg.apache.org/docs/latest/">Apache Iceberg Docs</a>.</p>

  </details>

</details>

<details>
<summary><h2>Bab 16: Manajemen Biaya, Tiering Penyimpanan, dan Efisiensi Klaster</h2></summary>

<p><strong>Catatan:</strong> Mengoptimalkan TCO data lakehouse melalui penyimpanan bertingkat, pembersihan versi usang, autoscaling komputasi, dan transparansi biaya tim.</p>

  <details>
  <summary><h3>A. Strategi Storage Tiering (Hot, Warm, Cold, Archive)</h3></summary>

  <p><strong>Brief:</strong> Strategi Storage Tiering (Hot, Warm, Cold, Archive) — Menurunkan biaya penyimpanan jangka panjang secara drastis dengan memindahkan data jarang diakses ke kelas penyimpanan murah.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 16A: Menurunkan biaya penyimpanan jangka panjang secara drastis dengan memindahkan data jarang diakses ke kelas penyimpanan murah.</p>

  <h4>Poin bahasan</h4>
  <p>Pemisahan data aktif (<90 hari), hangat (90–365 hari), dingin (1–3 tahun), dan arsip kepatuhan (>3 tahun), serta aturan transisi siklus hidup otomatis.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Hot/warm/cold tiering, lifecycle policy, retrieval latency trade-off.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jika biaya arsip 4x–8x lebih murah dari kelas panas, memindahkan 80% histori lama yang tidak pernah dibaca harian langsung memangkas lebih dari separuh tagihan penyimpanan objek.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Perusahaan logistik menyimpan log mentah Bronze >180 hari di kelas arsip sambil tetap menjaga tabel agregat harian Gold di kelas panas untuk dashboard cepat. Latihan: buat peta kebijakan tiering 4 kelas untuk 500 TB data.</p>

  <h4>Batas Cakupan</h4>
  <p>Membahas efisiensi penyimpanan objek pada data lake terbuka.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi tata kelola retensi snapshot pada Bab 8–10.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyimpan seluruh data mentah 7 tahun terakhir di kelas penyimpanan akses panas termahal padahal jarang sekali dibaca.</p>

  <p><strong>Sumber:</strong> <a href="https://hadoop.apache.org/docs/current/hadoop-project-dist/hadoop-hdfs/HdfsDesign.html">Apache Hadoop HDFS Architecture</a>; <a href="https://docs.delta.io/">Delta Lake Docs</a>; <a href="https://iceberg.apache.org/docs/latest/">Apache Iceberg Docs</a>.</p>

  </details>

  <details>
  <summary><h3>B. Mengendalikan Biaya Tersembunyi: API Calls, Egress, dan Versi Lama</h3></summary>

  <p><strong>Brief:</strong> Mengendalikan Biaya Tersembunyi: API Calls, Egress, dan Versi Lama — Mengidentifikasi pos tagihan tak terduga di luar ukuran fisik aktif tabel data lakehouse.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 16B: Mengidentifikasi pos tagihan tak terduga di luar ukuran fisik aktif tabel data lakehouse.</p>

  <h4>Poin bahasan</h4>
  <p>Biaya permintaan `LIST`/`PUT`/`GET` akibat small files, penumpukan versi non-current di object storage, serta biaya transfer data lintas region/cloud.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>API request cost, non-current version cost, cross-region egress.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung total ukuran fisik sebenarnya termasuk versi historis dan berkas yatim: $\text{Faktor\_Overhead} = \frac{S_{\text{bucket\_total}}}{S_{\text{tabel\_aktif}}}$. Target ideal umumnya $<1{,}3\times$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Audit menemukan 300 TB tagihan bucket sebenarnya terdiri dari 180 TB berkas usang yang belum terhapus oleh aturan lifecycle setelah `VACUUM`. Latihan: identifikasi 3 sumber kebocoran biaya API dan storage di lake Anda.</p>

  <h4>Batas Cakupan</h4>
  <p>Berfokus pada aspek FinOps penyimpanan data lake terbuka.</p>

  <h4>Keterkaitan</h4>
  <p>Berpasangan erat dengan pemeliharaan compaction Bab 6.</p>

  <h4>Kesalahan umum</h4>
  <p>Menempatkan klaster komputasi di region berbeda dengan bucket penyimpanan sehingga setiap kueri membayar biaya transfer lintas region.</p>

  <p><strong>Sumber:</strong> <a href="https://hadoop.apache.org/docs/current/hadoop-project-dist/hadoop-hdfs/HdfsDesign.html">Apache Hadoop HDFS Architecture</a>; <a href="https://docs.delta.io/">Delta Lake Docs</a>; <a href="https://iceberg.apache.org/docs/latest/">Apache Iceberg Docs</a>.</p>

  </details>

  <details>
  <summary><h3>C. Efisiensi Komputasi: Autoscaling, Spot Instances, dan Right-Sizing</h3></summary>

  <p><strong>Brief:</strong> Efisiensi Komputasi: Autoscaling, Spot Instances, dan Right-Sizing — Menyesuaikan kapasitas klaster Spark/Trino/Flink terhadap beban kerja agar tidak membayar node menganggur.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 16C: Menyesuaikan kapasitas klaster Spark/Trino/Flink terhadap beban kerja agar tidak membayar node menganggur.</p>

  <h4>Poin bahasan</h4>
  <p>Pemakaian spot/preemptible instances untuk worker batch tahan gagal, auto-termination saat menganggur, dan pemisahan klaster ETL batch dari klaster SQL interaktif.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Spot/preemptible worker, auto-terminate, right-sizing, driver reliability.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Selalu tempatkan node driver/koordinator di instans on-demand stabil dan gunakan instans spot hanya untuk node pekerja (worker) yang dapat dijadwalkan ulang otomatis jika ditarik penyedia cloud.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Memindahkan 70% worker job ETL malam ke instans spot menurunkan biaya komputasi bulanan sebesar 45% dengan dampak retry minimal. Latihan: rancang komposisi klaster campuran untuk job batch 2 jam.</p>

  <h4>Batas Cakupan</h4>
  <p>Membahas optimasi biaya komputasi data lakehouse.</p>

  <h4>Keterkaitan</h4>
  <p>Membantu menjaga anggaran operasional proyek big data skala besar.</p>

  <h4>Kesalahan umum</h4>
  <p>Membiarkan klaster pengembangan dan notebook sains data tetap menyala sepanjang akhir pekan tanpa aturan auto-shutdown.</p>

  <p><strong>Sumber:</strong> <a href="https://hadoop.apache.org/docs/current/hadoop-project-dist/hadoop-hdfs/HdfsDesign.html">Apache Hadoop HDFS Architecture</a>; <a href="https://docs.delta.io/">Delta Lake Docs</a>; <a href="https://iceberg.apache.org/docs/latest/">Apache Iceberg Docs</a>.</p>

  </details>

  <details>
  <summary><h3>D. FinOps Compaction: Menyeimbangkan Biaya Tulis Ulang vs Biaya Baca</h3></summary>

  <p><strong>Brief:</strong> FinOps Compaction: Menyeimbangkan Biaya Tulis Ulang vs Biaya Baca — Menetapkan frekuensi pemeliharaan yang ekonomis agar biaya komputasi compaction tidak melampaui penghematan kueri baca.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 16D: Menetapkan frekuensi pemeliharaan yang ekonomis agar biaya komputasi compaction tidak melampaui penghematan kueri baca.</p>

  <h4>Poin bahasan</h4>
  <p>Pengukuran ROI compaction, penargetan hanya pada partisi berfragmentasi tinggi, dan pemakaian bin-packing murah versus sort/Z-Order mahal.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Compaction ROI, selective optimization, cost per TB processed.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jalankan pemeliharaan mahal seperti Z-Order hanya ketika frekuensi kueri baca pada partisi tersebut cukup tinggi untuk menutup biaya komputasi penataan ulang.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Mengubah Z-Order penuh mingguan menjadi hanya untuk 30 hari terakhir memangkas 70% biaya komputasi pemeliharaan tanpa menurunkan kecepatan dashboard operasional. Latihan: hitung titik impas compaction untuk satu tabel panas.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada efisiensi pemeliharaan format tabel terbuka.</p>

  <h4>Keterkaitan</h4>
  <p>Menyempurnakan operasional `OPTIMIZE` (Bab 8) dan layanan tabel Hudi (Bab 10).</p>

  <h4>Kesalahan umum</h4>
  <p>Menjalankan pemeliharaan ulang agresif setiap jam pada tabel arsip yang hanya dibaca sebulan sekali.</p>

  <p><strong>Sumber:</strong> <a href="https://hadoop.apache.org/docs/current/hadoop-project-dist/hadoop-hdfs/HdfsDesign.html">Apache Hadoop HDFS Architecture</a>; <a href="https://docs.delta.io/">Delta Lake Docs</a>; <a href="https://iceberg.apache.org/docs/latest/">Apache Iceberg Docs</a>.</p>

  </details>

  <details>
  <summary><h3>E. Showback, Tagging Klaster, dan Tata Kelola Anggaran Data Lake</h3></summary>

  <p><strong>Brief:</strong> Showback, Tagging Klaster, dan Tata Kelola Anggaran Data Lake — Mendorong akuntabilitas biaya di seluruh tim analitik, rekayasa data, dan ML melalui pelaporan pemakaian transparan.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 16E: Mendorong akuntabilitas biaya di seluruh tim analitik, rekayasa data, dan ML melalui pelaporan pemakaian transparan.</p>

  <h4>Poin bahasan</h4>
  <p>Pemberian tag pemilik/proyek pada setiap klaster dan job, dasbor biaya per pipeline, serta peringatan anggaran otomatis saat pemakaian melonjak.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Cluster tagging, showback, cost per pipeline, budget alert.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Terapkan aturan wajib: tidak ada job atau klaster terjadwal yang boleh berjalan di produksi tanpa tag `owner_team`, `environment`, dan `cost_center`.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Laporan showback bulanan mengungkap satu eksperimen ML terlupakan yang menyumbang 25% biaya klaster; penghentian segera mengembalikan anggaran tim ke jalur aman. Latihan: susun daftar 4 metrik mingguan FinOps lakehouse.</p>

  <h4>Batas Cakupan</h4>
  <p>Berfokus pada tata kelola anggaran data lakehouse organisasi.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup blok fondasi teknis sebelum masuk ke dua studi kasus industri (Bab 17–18).</p>

  <h4>Kesalahan umum</h4>
  <p>Menyalahkan kenaikan biaya pada pertumbuhan data semata tanpa melacak job boros mana yang menjadi penyebab utamanya.</p>

  <p><strong>Sumber:</strong> <a href="https://hadoop.apache.org/docs/current/hadoop-project-dist/hadoop-hdfs/HdfsDesign.html">Apache Hadoop HDFS Architecture</a>; <a href="https://docs.delta.io/">Delta Lake Docs</a>; <a href="https://iceberg.apache.org/docs/latest/">Apache Iceberg Docs</a>.</p>

  </details>

</details>

<details>
<summary><h2>Bab 17: Studi Kasus Industri: Big Data Log, Clickstream, dan E-Commerce</h2></summary>

<p><strong>Catatan:</strong> Menerapkan seluruh arsitektur lakehouse untuk menyerap miliaran event perilaku pengguna, menganalisis funnel konversi, dan melatih sistem rekomendasi.</p>

  <details>
  <summary><h3>A. Ingesti Clickstream Skala Miliaran Event per Hari</h3></summary>

  <p><strong>Brief:</strong> Ingesti Clickstream Skala Miliaran Event per Hari — Menampung aliran klik web dan aplikasi seluler secara andal ke zona Bronze lalu memadatkannya ke Silver tanpa small files.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 17A: Menampung aliran klik web dan aplikasi seluler secara andal ke zona Bronze lalu memadatkannya ke Silver tanpa small files.</p>

  <h4>Poin bahasan</h4>
  <p>Skema event terstandar dengan envelope metadata, penanganan event duplikat akibat retry jaringan ponsel, serta pengelompokan partisi harian dan jam.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Clickstream ingestion, event envelope, mobile retry dedup, micro-batch landing.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Lakukan validasi skema ringan saat mendarat di Bronze; pisahkan event cacat ke tabel karantina lalu jalankan deduplikasi berbasis `event_id` dalam jendela lookback 24 jam di Silver.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Platform e-commerce memproses 4 miliar event per hari (~1,5 TB/hari) ke format tabel terbuka dengan ukuran berkas terkompaksi stabil ~256 MB sehingga analitik produk tetap cepat. Latihan: rancang skema tabel `silver_clickstream`.</p>

  <h4>Batas Cakupan</h4>
  <p>Studi kasus konseptual arsitektur data lakehouse e-commerce.</p>

  <h4>Keterkaitan</h4>
  <p>Menggabungkan ingesti zona Bronze/Silver Bab 12 dan pencegahan small files Bab 6.</p>

  <h4>Kesalahan umum</h4>
  <p>Membiarkan jutaan event kecil ditulis langsung per detik tanpa lapisan micro-batch atau compaction terjadwal.</p>

  <p><strong>Sumber:</strong> <a href="https://docs.delta.io/">Delta Lake Docs</a>; <a href="https://iceberg.apache.org/docs/latest/">Apache Iceberg Docs</a>; <a href="https://hudi.apache.org/docs/table_types/">Apache Hudi Table & Query Types</a>.</p>

  </details>

  <details>
  <summary><h3>B. Sessionization dan Funnel Konversi Produk di Zona Gold</h3></summary>

  <p><strong>Brief:</strong> Sessionization dan Funnel Konversi Produk di Zona Gold — Mengubah jejak klik mentah menjadi sesi kunjungan terstruktur dan metrik corong belanja (lihat → keranjang → checkout → bayar).</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 17B: Mengubah jejak klik mentah menjadi sesi kunjungan terstruktur dan metrik corong belanja (lihat → keranjang → checkout → bayar).</p>

  <h4>Poin bahasan</h4>
  <p>Pembentukan `session_id` berbasis jeda ketidakaktifan 30 menit memakai window function (`LAG`), atribusi kanal pemasaran, dan agregat funnel harian.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Sessionization, inactivity timeout (30 min), conversion funnel, attribution.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tandai awal sesi baru bila `event_ts - LAG(event_ts) > 30 menit`, lalu gunakan `SUM(...) OVER (PARTITION BY user_id ORDER BY event_ts)` untuk memberi nomor sesi unik.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Tim produk menemukan lonjakan drop-off 14% pada langkah pembayaran QRIS hanya di perangkat tertentu dalam 2 jam setelah rilis aplikasi baru. Latihan: tulis logika SQL pembentukan sesi dari tabel klik.</p>

  <h4>Batas Cakupan</h4>
  <p>Berfokus pada transformasi analitik batch/micro-batch di data lakehouse.</p>

  <h4>Keterkaitan</h4>
  <p>Mengisi zona Gold untuk konsumsi dashboard bisnis dan eksperimen A/B.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghitung sesi lintas tengah malam secara keliru akibat tidak memasukkan jendela lookback hari sebelumnya saat memproses partisi harian.</p>

  <p><strong>Sumber:</strong> <a href="https://docs.delta.io/">Delta Lake Docs</a>; <a href="https://iceberg.apache.org/docs/latest/">Apache Iceberg Docs</a>; <a href="https://hudi.apache.org/docs/table_types/">Apache Hudi Table & Query Types</a>.</p>

  </details>

  <details>
  <summary><h3>C. Katalog Produk Dinamis, Stok, dan Upsert Harga Real-Time</h3></summary>

  <p><strong>Brief:</strong> Katalog Produk Dinamis, Stok, dan Upsert Harga Real-Time — Menjaga kesegaran informasi harga, diskon, dan status pesanan yang terus berubah menggunakan tipe tabel upsert efisien.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 17C: Menjaga kesegaran informasi harga, diskon, dan status pesanan yang terus berubah menggunakan tipe tabel upsert efisien.</p>

  <h4>Poin bahasan</h4>
  <p>Pemilihan Hudi MoR atau Delta Deletion Vectors untuk menyerap CDC operasional tanpa amplifikasi tulis berlebihan, serta compaction terpisah.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Catalog CDC, dynamic pricing update, MoR compaction, read freshness.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gabungkan perubahan harga dan stok ke tabel Silver memakai kunci produk unik dan timestamp sumber terbaru untuk mencegah pembaruan lama menimpa pembaruan baru.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Saat festival belanja 11.11, lonjakan pembaruan status pesanan ditangani stabil melalui lapisan log delta tanpa memperlambat laporan monitoring operasional. Latihan: pilih format dan mode tabel terbaik untuk katalog dinamis.</p>

  <h4>Batas Cakupan</h4>
  <p>Studi kasus arsitektur pembaruan baris intensif di lakehouse.</p>

  <h4>Keterkaitan</h4>
  <p>Menerapkan langsung materi Hudi MoR (Bab 10) dan Delta Deletion Vectors (Bab 8).</p>

  <h4>Kesalahan umum</h4>
  <p>Menulis ulang seluruh partisi katalog produk setiap kali satu penjual mengubah harga barangnya.</p>

  <p><strong>Sumber:</strong> <a href="https://docs.delta.io/">Delta Lake Docs</a>; <a href="https://iceberg.apache.org/docs/latest/">Apache Iceberg Docs</a>; <a href="https://hudi.apache.org/docs/table_types/">Apache Hudi Table & Query Types</a>.</p>

  </details>

  <details>
  <summary><h3>D. Pipeline Pelatihan Sistem Rekomendasi dari Data Lakehouse</h3></summary>

  <p><strong>Brief:</strong> Pipeline Pelatihan Sistem Rekomendasi dari Data Lakehouse — Memasok dataset interaksi historis yang versi dan waktunya terjamin ke model rekomendasi produk terpersonalisasi.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 17D: Memasok dataset interaksi historis yang versi dan waktunya terjamin ke model rekomendasi produk terpersonalisasi.</p>

  <h4>Poin bahasan</h4>
  <p>Pembuatan matriks interaksi implisit (klik, tambah keranjang, beli), snapshot dataset mingguan dengan Time Travel, dan penulisan skor batch inference.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Implicit feedback, recommendation training set, snapshot pinning, batch scoring.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pisahkan jendela waktu pelatihan (mis. 90 hari ke belakang) dan jendela evaluasi (7 hari berikutnya) memakai filter timestamp ketat untuk mencegah data leakage.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Tim ML membandingkan performa 2 versi model rekomendasi di atas snapshot Iceberg yang persis sama sehingga hasil evaluasi adil dan dapat diaudit. Latihan: rancang tabel fitur pasangan pengguna-kategori.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada integrasi lakehouse dengan alur pelatihan rekomendasi.</p>

  <h4>Keterkaitan</h4>
  <p>Mengaplikasikan pola reproduksibilitas dan feature store dari Bab 13.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggabungkan riwayat interaksi uji coba internal tim penguji/bot crawler ke dalam data pelatihan rekomendasi tanpa penyaringan.</p>

  <p><strong>Sumber:</strong> <a href="https://docs.delta.io/">Delta Lake Docs</a>; <a href="https://iceberg.apache.org/docs/latest/">Apache Iceberg Docs</a>; <a href="https://hudi.apache.org/docs/table_types/">Apache Hudi Table & Query Types</a>.</p>

  </details>

  <details>
  <summary><h3>E. Retensi Log Mentah, Arsip Biaya Rendah, dan Kepatuhan Privasi</h3></summary>

  <p><strong>Brief:</strong> Retensi Log Mentah, Arsip Biaya Rendah, dan Kepatuhan Privasi — Menjaga pertumbuhan biaya petabita log klik tetap terkendali sekaligus mematuhi kebijakan perlindungan data pengguna.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 17E: Menjaga pertumbuhan biaya petabita log klik tetap terkendali sekaligus mematuhi kebijakan perlindungan data pengguna.</p>

  <h4>Poin bahasan</h4>
  <p>Penghapusan otomatis log klik rinci >180 hari atau perpindahan ke arsip, penyimpanan agregat anonim jangka panjang, serta pemisahan PII pengguna.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Log retention policy, cold archive, anonymization, UU PDP compliance.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pisahkan `user_id` asli di PII vault; tabel klik jangka panjang hanya menyimpan token terenkripsi atau metrik agregat harian bebas identitas pribadi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Penerapan kebijakan retensi otomatis 180 hari untuk log mentah memangkas tagihan penyimpanan tahunan hampir separuhnya tanpa menghilangkan kemampuan analisis tren musiman tahunan. Latihan: susun jadwal retensi 3 zona untuk e-commerce.</p>

  <h4>Batas Cakupan</h4>
  <p>Berfokus pada tata kelola siklus hidup data lakehouse e-commerce.</p>

  <h4>Keterkaitan</h4>
  <p>Mengintegrasikan prinsip privasi Bab 15 dan efisiensi biaya Bab 16.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyimpan seluruh log mentah beserta alamat IP dan ID perangkat pengguna tanpa batas waktu di penyimpanan kelas panas.</p>

  <p><strong>Sumber:</strong> <a href="https://docs.delta.io/">Delta Lake Docs</a>; <a href="https://iceberg.apache.org/docs/latest/">Apache Iceberg Docs</a>; <a href="https://hudi.apache.org/docs/table_types/">Apache Hudi Table & Query Types</a>.</p>

  </details>

</details>

<details>
<summary><h2>Bab 18: Studi Kasus Industri: Keuangan, Logistik, dan Arsitektur Hybrid</h2></summary>

<p><strong>Catatan:</strong> Menerapkan lakehouse terbuka untuk kepatuhan audit keuangan, telemetri IoT logistik, serta strategi migrasi bertahap dari klaster Hadoop lokal ke cloud.</p>

  <details>
  <summary><h3>A. Arsitektur Audit & Anti-Fraud Lintas Sumber di Sektor Keuangan</h3></summary>

  <p><strong>Brief:</strong> Arsitektur Audit & Anti-Fraud Lintas Sumber di Sektor Keuangan — Menyatukan log aplikasi, transaksi pembayaran, dan catatan perangkat dalam satu lakehouse berkeamanan tinggi dengan jejak audit tak terbantahkan.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 18A: Menyatukan log aplikasi, transaksi pembayaran, dan catatan perangkat dalam satu lakehouse berkeamanan tinggi dengan jejak audit tak terbantahkan.</p>

  <h4>Poin bahasan</h4>
  <p>Immutabilitas zona Bronze, penandaan lineage penuh, snapshot pembekuan bulanan untuk audit, serta kontrol akses ketat ABAC berbasis tag sensitivitas.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Immutable audit trail, cross-source fraud lake, tag-based access, snapshot freeze.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Setiap penutupan periode audit dikunci dengan tag snapshot resmi sehingga pemeriksaan regulator 1–3 tahun kemudian selalu menghasilkan angka yang dapat direproduksi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Tim investigasi fraud menggabungkan histori transaksi dan log login perangkat 18 bulan untuk mengungkap pola jaringan akun palsu terorganisir. Latihan: susun diagram kontrol keamanan 4 lapis untuk lakehouse keuangan.</p>

  <h4>Batas Cakupan</h4>
  <p>Studi kasus konseptual arsitektur data lakehouse keuangan; tidak memuat data nasabah nyata maupun detail internal lembaga tertentu.</p>

  <h4>Keterkaitan</h4>
  <p>Memadukan keamanan Bab 15 dengan kemampuan Time Travel Bab 8–9.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengizinkan tim pengembang mengubah langsung catatan historis zona Bronze saat ada selisih alih-alih menulis catatan koreksi berjejak audit.</p>

  <p><strong>Sumber:</strong> <a href="https://hadoop.apache.org/docs/current/hadoop-project-dist/hadoop-hdfs/HdfsDesign.html">Apache Hadoop HDFS Architecture</a>; <a href="https://docs.delta.io/">Delta Lake Docs</a>; <a href="https://iceberg.apache.org/docs/latest/">Apache Iceberg Docs</a>.</p>

  </details>

  <details>
  <summary><h3>B. Telemetri IoT Armada dan Analitik Rute Logistik</h3></summary>

  <p><strong>Brief:</strong> Telemetri IoT Armada dan Analitik Rute Logistik — Menangani aliran data sensor GPS, suhu rantai dingin, dan status kendaraan dari puluhan ribu armada secara efisien.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 18B: Menangani aliran data sensor GPS, suhu rantai dingin, dan status kendaraan dari puluhan ribu armada secara efisien.</p>

  <h4>Poin bahasan</h4>
  <p>Partisi berbasis waktu dan regional, kompresi tinggi Parquet Zstd untuk deret waktu berulang, serta agregasi deteksi penyimpangan suhu atau keterlambatan.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Fleet telemetry, cold-chain monitoring, time-series Parquet, geofencing aggregation.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Urutkan penulisan berkas menurut `(id_kendaraan, event_ts)` agar kompresi delta/RLE sangat efektif dan pelacakan riwayat satu armada hanya menyentuh sedikit berkas.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pemantauan suhu truk vaksin memicu peringatan otomatis saat sensor melampaui ambang aman selama lebih dari 10 menit berturut-turut. Latihan: estimasi ukuran penyimpanan tahunan terkompresi untuk 50.000 sensor GPS tiap 15 detik.</p>

  <h4>Batas Cakupan</h4>
  <p>Berfokus pada penyimpanan batch/micro-batch telemetri IoT di data lakehouse.</p>

  <h4>Keterkaitan</h4>
  <p>Menerapkan encoding kolumnar Bab 5 dan pengurutan Z-Order Bab 6.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyimpan payload JSON teks berulang penuh tanpa mengekstrak koordinat dan suhu ke kolom numerik bertipe kuat.</p>

  <p><strong>Sumber:</strong> <a href="https://hadoop.apache.org/docs/current/hadoop-project-dist/hadoop-hdfs/HdfsDesign.html">Apache Hadoop HDFS Architecture</a>; <a href="https://docs.delta.io/">Delta Lake Docs</a>; <a href="https://iceberg.apache.org/docs/latest/">Apache Iceberg Docs</a>.</p>

  </details>

  <details>
  <summary><h3>C. Arsitektur Data Mesh Terfederasi di Atas Lakehouse Terbuka</h3></summary>

  <p><strong>Brief:</strong> Arsitektur Data Mesh Terfederasi di Atas Lakehouse Terbuka — Membagi kepemilikan produk data antar domain bisnis (Keuangan, Risiko, Logistik, Produk) tanpa menciptakan silo teknis baru.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 18C: Membagi kepemilikan produk data antar domain bisnis (Keuangan, Risiko, Logistik, Produk) tanpa menciptakan silo teknis baru.</p>

  <h4>Poin bahasan</h4>
  <p>Platform infrastruktur swalayan terpadu, standar format tabel terbuka seragam, katalog terpusat, dan kontrak SLA antar domain.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Data mesh, domain-oriented ownership, federated governance, data product contract.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Setiap domain bebas merancang logika internalnya di Silver, tetapi produk data Gold yang dibagikan lintas domain wajib mematuhi kontrak skema, standar kualitas, dan akses katalog bersama.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Empat unit bisnis perusahaan konglomerasi menerbitkan produk data masing-masing di atas satu katalog Iceberg/Delta terpusat sehingga kolaborasi analitik lintas divisi berjalan tanpa duplikasi pipeline. Latihan: susun 4 syarat agar satu tabel sah disebut data product.</p>

  <h4>Batas Cakupan</h4>
  <p>Membahas pola organisasi tata kelola di atas platform data lakehouse terbuka.</p>

  <h4>Keterkaitan</h4>
  <p>Menyatukan prinsip kepemilikan kualitas Bab 14 dan keamanan Bab 15.</p>

  <h4>Kesalahan umum</h4>
  <p>Menerapkan desentralisasi domain tanpa standar format, katalog, atau keamanan bersama sehingga malah menciptakan puluhan silo data swamp baru.</p>

  <p><strong>Sumber:</strong> <a href="https://hadoop.apache.org/docs/current/hadoop-project-dist/hadoop-hdfs/HdfsDesign.html">Apache Hadoop HDFS Architecture</a>; <a href="https://docs.delta.io/">Delta Lake Docs</a>; <a href="https://iceberg.apache.org/docs/latest/">Apache Iceberg Docs</a>.</p>

  </details>

  <details>
  <summary><h3>D. Strategi Migrasi Bertahap dari Hadoop/Hive On-Premises ke Cloud Lakehouse</h3></summary>

  <p><strong>Brief:</strong> Strategi Migrasi Bertahap dari Hadoop/Hive On-Premises ke Cloud Lakehouse — Memindahkan ratusan terabita beban kerja lama secara terkendali tanpa downtime operasional atau kehilangan integritas.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 18D: Memindahkan ratusan terabita beban kerja lama secara terkendali tanpa downtime operasional atau kehilangan integritas.</p>

  <h4>Poin bahasan</h4>
  <p>Tahapan inventarisasi tabel aktif, replikasi data bertahap, konversi metadata ke format terbuka (Delta/Iceberg), dual-run parity check, dan dekomisi terukur.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Hadoop migration, active workload inventory, dual-run parity, phased decommission.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Audit dulu tabel mana yang benar-benar masih dibaca dalam 90 hari terakhir; umumnya 30–50% tabel Hadoop lama sudah tidak terpakai dan cukup diarsipkan dingin tanpa perlu migrasi logika ETL.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Migrasi 400 TB klaster lokal dilakukan bertahap dalam 4 gelombang per domain dengan syarat paritas 0% selisih selama 14 hari sebelum klaster lama dimatikan. Latihan: susun peta jalan migrasi 4 gelombang beserta kriteria lulusnya.</p>

  <h4>Batas Cakupan</h4>
  <p>Berfokus pada migrasi data lake/Hadoop ke lakehouse awan terbuka.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup keterkaitan antara fondasi HDFS (Bab 2–4) dan arsitektur lakehouse modern (Bab 7–16).</p>

  <h4>Kesalahan umum</h4>
  <p>Memindahkan seluruh kode MapReduce/Hive lama secara membabi buta beserta semua tabel mati sehingga biaya awan membengkak sejak hari pertama.</p>

  <p><strong>Sumber:</strong> <a href="https://hadoop.apache.org/docs/current/hadoop-project-dist/hadoop-hdfs/HdfsDesign.html">Apache Hadoop HDFS Architecture</a>; <a href="https://docs.delta.io/">Delta Lake Docs</a>; <a href="https://iceberg.apache.org/docs/latest/">Apache Iceberg Docs</a>.</p>

  </details>

  <details>
  <summary><h3>E. Evaluasi Kematangan Data Lakehouse dan Peta Jalan Jangka Panjang</h3></summary>

  <p><strong>Brief:</strong> Evaluasi Kematangan Data Lakehouse dan Peta Jalan Jangka Panjang — Menilai kesiapan organisasi saat ini di bidang arsitektur, kualitas, keamanan, ML, dan FinOps untuk menentukan prioritas perbaikan berikutnya.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 18E: Menilai kesiapan organisasi saat ini di bidang arsitektur, kualitas, keamanan, ML, dan FinOps untuk menentukan prioritas perbaikan berikutnya.</p>

  <h4>Poin bahasan</h4>
  <p>Rubrik kematangan 5 tingkat (awal, terkelola, terstandar, terukur, optimal) lintas 5 pilar utama serta penentuan quick wins 90 hari.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Maturity model, 5 pillars assessment, 90-day quick wins, continuous governance.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Ukur setiap pilar dengan indikator objektif (contoh: % tabel Gold dengan uji kualitas otomatis, % biaya ter-tag, rata-rata ukuran berkas Parquet, dan % tabel memakai format transaksional terbuka).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Hasil evaluasi mengungkap bahwa format tabel sudah modern namun belum memiliki pemantauan drift maupun tagging biaya; tim memprioritaskan dua quick win tersebut di kuartal berikutnya. Latihan: nilai sendiri 5 pilar data lakehouse dengan skala 1–5 beserta aksi prioritasnya.</p>

  <h4>Batas Cakupan</h4>
  <p>Penutup buku yang memadukan seluruh konsep data lakehouse terbuka dari Bab 1 hingga Bab 17.</p>

  <h4>Keterkaitan</h4>
  <p>Mengikat kembali seluruh pilar buku sebagai pedoman implementasi berkesinambungan.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengejar fitur canggih terbaru ketika dasar kebersihan file, uji kualitas, dan pembatasan akses katalog belum berjalan konsisten.</p>

  <p><strong>Sumber:</strong> <a href="https://hadoop.apache.org/docs/current/hadoop-project-dist/hadoop-hdfs/HdfsDesign.html">Apache Hadoop HDFS Architecture</a>; <a href="https://docs.delta.io/">Delta Lake Docs</a>; <a href="https://iceberg.apache.org/docs/latest/">Apache Iceberg Docs</a>.</p>

  </details>

</details>
